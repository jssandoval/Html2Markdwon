#!/usr/bin/env python3
"""
web_to_markdown.py
Descarga páginas web y las convierte a Markdown, con traducción opcional vía Claude AI.

Instalación de dependencias:
    pip install requests beautifulsoup4 markdownify anthropic

── MODOS DE USO ──────────────────────────────────────────────────────────────

1. URL recursiva (crawl completo de subpáginas):
       python web_to_markdown.py https://ejemplo.com

2. JSON con URLs exactas (sin seguir subpáginas):
       python web_to_markdown.py --json urls.json

3. Combinar ambos:
       python web_to_markdown.py https://ejemplo.com --json urls.json

4. Con traducción inglés → español:
       python web_to_markdown.py https://ejemplo.com --translate
       python web_to_markdown.py --json urls.json --translate --api-key sk-ant-...

── FORMATO DEL JSON ──────────────────────────────────────────────────────────

    ["https://sitio-a.com/pagina1", "https://sitio-b.com/otro"]

   O con metadatos opcionales:

    [
      {"url": "https://sitio-a.com/pagina1"},
      {"url": "https://sitio-b.com/otro", "label": "Referencia B"}
    ]

── OPCIONES ──────────────────────────────────────────────────────────────────

    --output    -o   Carpeta de salida           (default: sitio_descargado)
    --max-pages -m   Máx. páginas en modo crawl  (default: 100)
    --delay     -d   Segundos entre requests     (default: 0.5)
    --translate      Activa traducción EN → ES via Claude API
    --api-key        API key de Anthropic (o usa ANTHROPIC_API_KEY en el entorno)
    --include-query-strings  Incluye query strings en el crawl

──────────────────────────────────────────────────────────────────────────────
"""

import json
import os
import re
import sys
import time
import hashlib
import argparse
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag
from collections import deque

import requests
from bs4 import BeautifulSoup

try:
    from markdownify import markdownify as md
except ImportError:
    print("ERROR: Instala las dependencias:\n  pip install requests beautifulsoup4 markdownify anthropic")
    sys.exit(1)


# ──────────────────────────────────────────────
#  Configuración
# ──────────────────────────────────────────────

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; WebToMarkdown/1.0; "
        "+https://github.com/tu-usuario/web-to-markdown)"
    )
}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".ico", ".bmp"}
IGNORED_EXTENSIONS = {
    ".pdf", ".zip", ".gz", ".tar", ".exe", ".dmg",
    ".mp4", ".mp3", ".avi", ".mov", ".css", ".js"
}


# ──────────────────────────────────────────────
#  Utilidades
# ──────────────────────────────────────────────

def normalize_url(url: str) -> str:
    """Elimina fragmentos (#) y trailing slashes para evitar duplicados."""
    url, _ = urldefrag(url)
    return url.rstrip("/")


def is_internal(url: str, base_domain: str) -> bool:
    """Verifica si la URL pertenece al mismo dominio."""
    parsed = urlparse(url)
    return parsed.netloc == base_domain or parsed.netloc == ""


def url_to_filename(url: str, base_url: str) -> str:
    """Convierte una URL a un nombre de archivo .md legible."""
    parsed = urlparse(url)
    path = parsed.path.strip("/")

    if not path:
        return "index.md"

    # Elimina extensiones .html/.htm
    path = re.sub(r"\.(html?|php|asp|aspx)$", "", path)

    # Reemplaza separadores de path por guiones
    slug = path.replace("/", "__").replace(" ", "-")
    slug = re.sub(r"[^\w\-_.]", "_", slug)

    return f"{slug}.md"


def get_image_filename(img_url: str) -> str:
    """Genera un nombre de archivo único para una imagen."""
    parsed = urlparse(img_url)
    original_name = Path(parsed.path).name

    # Obtén la extensión; si no tiene, asigna .jpg
    ext = Path(original_name).suffix.lower()
    if ext not in IMAGE_EXTENSIONS:
        ext = ".jpg"

    # Hash corto para evitar colisiones
    hash_prefix = hashlib.md5(img_url.encode()).hexdigest()[:8]
    stem = re.sub(r"[^\w\-]", "_", Path(original_name).stem)[:30]

    return f"{stem}_{hash_prefix}{ext}"


def load_json_urls(json_path: str) -> list[str]:
    """
    Carga URLs desde un archivo JSON.
    Acepta dos formatos:
      - Lista de strings:  ["https://...", "https://..."]
      - Lista de objetos:  [{"url": "https://..."}, ...]
    """
    path = Path(json_path)
    if not path.exists():
        print(f"ERROR: No se encontró el archivo JSON: {json_path}")
        sys.exit(1)

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: JSON inválido en {json_path}: {e}")
        sys.exit(1)

    if not isinstance(data, list):
        print("ERROR: El JSON debe ser una lista de URLs o de objetos {url: ...}")
        sys.exit(1)

    urls = []
    for item in data:
        if isinstance(item, str):
            urls.append({"url": item.strip(), "label": None})
        elif isinstance(item, dict) and "url" in item:
            urls.append({
                "url": item["url"].strip(),
                "label": item.get("label")
            })
        else:
            print(f"  ⚠️  Entrada ignorada en JSON (formato inválido): {item}")

    # valid = [u for u in urls if urlparse(u).scheme and urlparse(u).netloc]
    valid = [
        u for u in urls
        if urlparse(u["url"]).scheme and urlparse(u["url"]).netloc
    ]
    skipped = len(urls) - len(valid)
    if skipped:
        print(f"  ⚠️  {skipped} URL(s) ignoradas por formato inválido")

    print(f"  📋 {len(valid)} URL(s) cargadas desde {json_path}")
    return valid

def clean_markdown(content: str) -> str:
    """Limpia el Markdown generado: elimina espacios excesivos."""
    # Múltiples líneas en blanco → máximo dos
    content = re.sub(r"\n{3,}", "\n\n", content)
    # Espacios al final de línea
    content = re.sub(r"[ \t]+\n", "\n", content)
    return content.strip()


# ──────────────────────────────────────────────
#  Traducción vía Claude API
# ──────────────────────────────────────────────

TRANSLATE_SYSTEM_PROMPT = """Eres un traductor técnico experto de inglés a español.

REGLAS ESTRICTAS:
1. Traduce SOLO el texto en prosa. NO traduzcas:
   - Bloques de código (entre ``` o `)
   - URLs y enlaces
   - Nombres de variables, funciones, clases
   - Metadatos del encabezado (líneas que empiezan con >)
   - Nombres propios de productos/marcas
2. Conserva EXACTAMENTE el formato Markdown: headings (#), listas (-), negritas (**), etc.
3. Responde ÚNICAMENTE con el Markdown traducido, sin explicaciones ni comentarios.
4. Si el contenido ya está en español, devuélvelo sin cambios."""


def translate_markdown(content: str, api_key: str) -> str:
    """
    Traduce un bloque de Markdown de inglés a español usando Claude API.
    Preserva bloques de código, URLs y formato Markdown intactos.
    """
    try:
        resp = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json={
                "model": "claude-haiku-4-5-20251001",
                "max_tokens": 8192,
                "system": TRANSLATE_SYSTEM_PROMPT,
                "messages": [
                    {
                        "role": "user",
                        "content": f"Traduce el siguiente Markdown de inglés a español:\n\n{content}",
                    }
                ],
            },
            timeout=60,
        )
        resp.raise_for_status()
        data = resp.json()
        translated = data["content"][0]["text"].strip()
        return translated

    except requests.RequestException as e:
        print(f"  ⚠️  Error en traducción API: {e} — se guardará en inglés")
        return content
    except (KeyError, IndexError) as e:
        print(f"  ⚠️  Respuesta inesperada de API: {e} — se guardará en inglés")
        return content


# ──────────────────────────────────────────────
#  Descargador
# ──────────────────────────────────────────────

class WebToMarkdown:
    def __init__(
        self,
        base_url: str | None = None,
        output_dir: str = "sitio_descargado",
        max_pages: int = 100,
        delay: float = 0.5,
        ignore_query_strings: bool = True,
        fixed_urls: list[str] | None = None,
        translate: bool = False,
        api_key: str | None = None,
    ):
        """
        base_url    → si se provee, hace crawl recursivo desde esa URL.
        fixed_urls  → lista de URLs exactas a descargar SIN seguir subpáginas.
        translate   → si True, traduce cada página EN → ES vía Claude API.
        api_key     → Anthropic API key (o variable de entorno ANTHROPIC_API_KEY).
        """
        self.base_url = normalize_url(base_url) if base_url else None
        self.base_domain = urlparse(base_url).netloc if base_url else None
        # self.fixed_urls = [normalize_url(u) for u in (fixed_urls or [])]
        self.fixed_urls = fixed_urls or []
        self.output_dir = Path(output_dir)
        self.images_dir = self.output_dir / "imagenes"
        self.max_pages = max_pages
        self.delay = delay
        self.ignore_query_strings = ignore_query_strings
        self.translate = translate
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        self.translated_count = 0
        self.translation_failed: list[str] = []

        if self.translate and not self.api_key:
            print("ERROR: --translate requiere una API key.")
            print("  Pásala con --api-key o define la variable ANTHROPIC_API_KEY.")
            sys.exit(1)

        self.session = requests.Session()
        self.session.headers.update(HEADERS)

        self.visited: set[str] = set()
        self.failed: list[str] = []
        self.downloaded_images: dict[str, str] = {}  # img_url → local_path
        self.sitemap: list[dict] = []  # [{url, filename, title}]

        # Crea directorios de salida
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)

        if self.base_url:
            print(f"\n🌐  Crawl recursivo  : {self.base_domain}")
        if self.fixed_urls:
            print(f"\n📋  URLs desde JSON  : {len(self.fixed_urls)} URLs (sin subpáginas)")
        print(f"📁  Directorio salida: {self.output_dir.resolve()}")
        if self.base_url:
            print(f"📄  Máx. páginas    : {self.max_pages}")
        if self.translate:
            print(f"🌎  Traducción       : EN → ES (claude-haiku)")
        print(f"⏱️   Delay entre req : {self.delay}s\n")

    # ── HTTP ──────────────────────────────────

    def fetch(self, url: str, stream: bool = False) -> requests.Response | None:
        try:
            resp = self.session.get(url, timeout=15, stream=stream)
            resp.raise_for_status()
            return resp
        except requests.RequestException as e:
            print(f"  ⚠️  Error al descargar {url}: {e}")
            self.failed.append(url)
            return None

    # ── Imágenes ──────────────────────────────

    def download_image(self, img_url: str) -> str | None:
        """Descarga una imagen y retorna la ruta relativa local."""
        if img_url in self.downloaded_images:
            return self.downloaded_images[img_url]

        resp = self.fetch(img_url, stream=True)
        if not resp:
            return None

        filename = get_image_filename(img_url)
        local_path = self.images_dir / filename

        with open(local_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)

        relative = f"imagenes/{filename}"
        self.downloaded_images[img_url] = relative
        print(f"  🖼️  Imagen: {filename}")
        return relative

    # ── Procesamiento de página ───────────────

    def extract_links(self, soup: BeautifulSoup, page_url: str) -> list[str]:
        """Extrae links internos de una página."""
        links = []
        for tag in soup.find_all("a", href=True):
            href = tag["href"].strip()
            if not href or href.startswith(("mailto:", "tel:", "javascript:")):
                continue

            absolute = urljoin(page_url, href)
            absolute = normalize_url(absolute)

            if self.ignore_query_strings:
                absolute = absolute.split("?")[0]

            if not is_internal(absolute, self.base_domain):
                continue

            parsed = urlparse(absolute)
            ext = Path(parsed.path).suffix.lower()
            if ext in IGNORED_EXTENSIONS or ext in IMAGE_EXTENSIONS:
                continue

            if absolute not in self.visited:
                links.append(absolute)

        return links

    def process_images(self, soup: BeautifulSoup, page_url: str) -> BeautifulSoup:
        """Descarga imágenes y reemplaza sus src con rutas locales."""
        for img in soup.find_all("img", src=True):
            src = img["src"].strip()
            if src.startswith("data:"):
                continue
            absolute_src = urljoin(page_url, src)
            local = self.download_image(absolute_src)
            if local:
                img["src"] = local
        return soup

    def html_to_markdown(self, soup: BeautifulSoup, page_url: str) -> tuple[str, str]:
        """Convierte el contenido principal de la página a Markdown."""

        # Intenta encontrar el contenido principal
        main = (
            soup.find("main")
            or soup.find("article")
            or soup.find(id=re.compile(r"content|main|body", re.I))
            or soup.find(class_=re.compile(r"content|main|body", re.I))
            or soup.find("body")
        )

        title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else page_url

        # Elimina elementos de navegación/footer/scripts del bloque principal
        if main:
            for tag in main.find_all(["script", "style", "nav", "footer", "header", "aside"]):
                tag.decompose()

        content_html = str(main) if main else str(soup.find("body") or soup)

        markdown = md(
            content_html,
            heading_style="ATX",
            bullets="-",
            strip=["script", "style"],
        )

        return title, clean_markdown(markdown)

    def page_to_file(self, url: str, recursive: bool = True, label: str | None = None):
        """
        Descarga una página y la guarda como .md.
        recursive=True  → retorna links encontrados (para crawl)
        recursive=False → no retorna links (modo JSON puntual)
        """
        print(f"\n📄 [{len(self.visited)+1}] {url}")

        resp = self.fetch(url)
        if not resp:
            return []

        content_type = resp.headers.get("Content-Type", "")
        if "text/html" not in content_type:
            print(f"  ⏩ Omitido (content-type: {content_type})")
            return []

        soup = BeautifulSoup(resp.text, "html.parser")

        # Extrae links ANTES de modificar el soup (solo si hace falta)
        links = self.extract_links(soup, url) if recursive else []

        # Descarga imágenes y actualiza el soup
        soup = self.process_images(soup, url)

        # Convierte a Markdown
        title, markdown_content = self.html_to_markdown(soup, url)

        # Traducción EN → ES (opcional)
        if self.translate:
            print(f"  🌎 Traduciendo...")
            markdown_content = translate_markdown(markdown_content, self.api_key)
            if markdown_content:
                self.translated_count += 1
            else:
                self.translation_failed.append(url)

        # Construye el archivo
        # filename = url_to_filename(url, self.base_url or url)
        # filename = f"{label}.md" if label else url_to_filename(url, self.base_url or url)
        base_name = url_to_filename(url, self.base_url or url).replace(".md", "")
        filename = f"{label}-{base_name}.md" if label else f"{base_name}.md"
        filepath = self.output_dir / filename

        mode_label = "crawl" if recursive else "json"
        lang_label = "ES (traducido)" if self.translate else "EN (original)"
        header = (
            f"# {title}\n\n"
            f"> **URL original:** {url}  \n"
            f"> **Modo:** {mode_label}  \n"
            f"> **Idioma:** {lang_label}\n\n"
            f"---\n\n"
        )
        full_content = header + markdown_content

        filepath.write_text(full_content, encoding="utf-8")
        print(f"  ✅ Guardado: {filename} ({len(markdown_content)} chars)")

        self.sitemap.append({"url": url, "filename": filename, "title": title, "mode": mode_label})
        return links

    # ── Crawl principal (recursivo) ───────────

    def crawl_recursive(self):
        """Recorre el sitio en BFS desde base_url siguiendo subpáginas."""
        if not self.base_url:
            return

        print(f"\n{'═'*50}")
        print(f"🔄  MODO CRAWL RECURSIVO: {self.base_url}")
        print(f"{'═'*50}")

        queue = deque([self.base_url])

        while queue and len(self.visited) < self.max_pages:
            url = queue.popleft()

            if url in self.visited:
                continue
            self.visited.add(url)

            new_links = self.page_to_file(url, recursive=True)

            for link in new_links:
                if link not in self.visited and len(self.visited) < self.max_pages:
                    queue.append(link)

            if self.delay > 0:
                time.sleep(self.delay)

    # ── Descarga puntual (desde JSON) ─────────

    def crawl_fixed(self):
        """Descarga exactamente las URLs del JSON, sin seguir subpáginas."""
        if not self.fixed_urls:
            return

        print(f"\n{'═'*50}")
        print(f"📋  MODO JSON (sin subpáginas): {len(self.fixed_urls)} URLs")
        print(f"{'═'*50}")

        # for url in self.fixed_urls:
        for item in self.fixed_urls:
            url = item["url"]
            label = item.get("label")            
            if url in self.visited:
                print(f"\n  ⏩ Ya descargada (crawl): {url}")
                continue
            self.visited.add(url)
            self.page_to_file(url, recursive=False, label=label)

            if self.delay > 0:
                time.sleep(self.delay)

    # ── Orquestador principal ─────────────────

    def crawl(self):
        """Ejecuta crawl recursivo y/o descarga JSON según configuración."""
        self.crawl_recursive()   # Si hay base_url, hace crawl
        self.crawl_fixed()       # Si hay fixed_urls, descarga exactas
        self.generate_index()
        self.print_summary()

    # ── Index y resumen ───────────────────────

    def generate_index(self):
        """Genera un index.md con el mapa completo del sitio."""
        crawl_pages = [e for e in self.sitemap if e.get("mode") == "crawl"]
        json_pages  = [e for e in self.sitemap if e.get("mode") == "json"]

        lines = [
            f"# Índice del sitio descargado\n",
            f"> Descargado el: {time.strftime('%Y-%m-%d %H:%M:%S')}\n",
            f"> Total de páginas : {len(self.sitemap)}\n",
            f"> Total de imágenes: {len(self.downloaded_images)}\n\n",
            "---\n",
        ]

        if crawl_pages:
            lines.append(f"\n## 🔄 Páginas (crawl recursivo desde `{self.base_url}`)\n")
            for entry in crawl_pages:
                lines.append(f"- [{entry['title']}]({entry['filename']})")
                lines.append(f"  - `{entry['url']}`")

        if json_pages:
            lines.append(f"\n## 📋 Páginas (URLs desde JSON — sin subpáginas)\n")
            for entry in json_pages:
                lines.append(f"- [{entry['title']}]({entry['filename']})")
                lines.append(f"  - `{entry['url']}`")

        if self.failed:
            lines.append("\n\n---\n\n## ⚠️ URLs con error\n")
            for f_url in self.failed:
                lines.append(f"- `{f_url}`")

        index_path = self.output_dir / "index.md"
        index_path.write_text("\n".join(lines), encoding="utf-8")
        print(f"\n📋 Índice generado: {index_path}")

    def print_summary(self):
        print("\n" + "═" * 50)
        print("✅  DESCARGA COMPLETADA")
        print("═" * 50)
        print(f"  Páginas descargadas : {len(self.sitemap)}")
        print(f"  Imágenes descargadas: {len(self.downloaded_images)}")
        if self.translate:
            print(f"  Páginas traducidas  : {self.translated_count}")
            if self.translation_failed:
                print(f"  Fallos de traducción: {len(self.translation_failed)}")
        print(f"  URLs con error      : {len(self.failed)}")
        print(f"  Directorio de salida: {self.output_dir.resolve()}")
        print("═" * 50 + "\n")


# ──────────────────────────────────────────────
#  Entry point
# ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description=(
            "Descarga páginas web y las convierte a Markdown.\n\n"
            "Ejemplos:\n"
            "  python web_to_markdown.py https://ejemplo.com\n"
            "  python web_to_markdown.py --json urls.json\n"
            "  python web_to_markdown.py https://ejemplo.com --json urls.json"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "url",
        nargs="?",
        default=None,
        help="URL base para crawl recursivo (opcional si se usa --json)",
    )
    parser.add_argument(
        "--json", "-j",
        metavar="ARCHIVO.json",
        dest="json_file",
        default=None,
        help=(
            "Archivo JSON con lista de URLs a descargar SIN seguir subpáginas.\n"
            'Formatos: ["url1","url2"] o [{"url":"url1"},...]'
        ),
    )
    parser.add_argument(
        "--output", "-o",
        default="sitio_descargado",
        help="Carpeta de salida (default: sitio_descargado)",
    )
    parser.add_argument(
        "--max-pages", "-m",
        type=int,
        default=100,
        help="Número máximo de páginas en modo crawl (default: 100)",
    )
    parser.add_argument(
        "--delay", "-d",
        type=float,
        default=0.5,
        help="Segundos entre requests (default: 0.5)",
    )
    parser.add_argument(
        "--translate", "-t",
        action="store_true",
        help="Traduce el contenido de inglés a español usando Claude API",
    )
    parser.add_argument(
        "--api-key",
        metavar="SK-ANT-...",
        default=None,
        help="Anthropic API key (alternativa: variable de entorno ANTHROPIC_API_KEY)",
    )
    parser.add_argument(
        "--include-query-strings",
        action="store_true",
        help="Incluye query strings en el crawl (default: las ignora)",
    )

    args = parser.parse_args()

    # Validaciones
    if not args.url and not args.json_file:
        parser.print_help()
        print("\nERROR: Debes proveer una URL, un --json, o ambos.")
        sys.exit(1)

    if args.url:
        parsed = urlparse(args.url)
        if not parsed.scheme or not parsed.netloc:
            print(f"ERROR: URL inválida: {args.url}")
            sys.exit(1)

    # Carga URLs del JSON si se proporcionó
    fixed_urls: list[str] = []
    if args.json_file:
        fixed_urls = load_json_urls(args.json_file)

    scraper = WebToMarkdown(
        base_url=args.url,
        output_dir=args.output,
        max_pages=args.max_pages,
        delay=args.delay,
        ignore_query_strings=not args.include_query_strings,
        fixed_urls=fixed_urls,
        translate=args.translate,
        api_key=args.api_key,
    )
    scraper.crawl()


if __name__ == "__main__":
    main()