# Para ejecutar

### python -m venv .venv

### source .venv/bin/activate
### pip install -r requirements.txt



## web_to_markdown.py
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




## Crawl a base URL and all sub-URLs beneath it, then save to a JSON file.

Usage:
    python crawl_urls.py <url> [--output <filename>] [--label-prefix <prefix>]

Examples:
    python crawl_urls.py https://nextjs.org/learn/seo
    python crawl_urls.py https://nextjs.org/learn/seo --output seo.json --label-prefix Cap