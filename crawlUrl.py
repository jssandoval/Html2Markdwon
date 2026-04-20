#!/usr/bin/env python3
"""
Crawl a base URL and all sub-URLs beneath it, then save to a JSON file.

Usage:
    python crawl_urls.py <url> [--output <filename>] [--label-prefix <prefix>]

Examples:
    python crawl_urls.py https://nextjs.org/learn/seo
    python crawl_urls.py https://nextjs.org/learn/seo --output seo.json --label-prefix Cap
"""

import argparse
import json
import re
import sys
import time
from collections import deque
from urllib.parse import urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Missing dependencies. Installing...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests", "beautifulsoup4", "-q"])
    import requests
    from bs4 import BeautifulSoup


def normalize_url(url: str) -> str:
    """Remove trailing slash and fragments for consistent comparison."""
    parsed = urlparse(url)
    path = parsed.path.rstrip("/") or "/"
    return parsed._replace(path=path, fragment="", query="").geturl()


def is_sub_url(base: str, candidate: str) -> bool:
    """Check if candidate is the base URL or a sub-path of it."""
    base_norm = normalize_url(base)
    cand_norm = normalize_url(candidate)
    base_parsed = urlparse(base_norm)
    cand_parsed = urlparse(cand_norm)

    if base_parsed.netloc != cand_parsed.netloc:
        return False

    base_path = base_parsed.path.rstrip("/")
    cand_path = cand_parsed.path.rstrip("/")

    return cand_path == base_path or cand_path.startswith(base_path + "/")


def get_links(url: str, session: requests.Session) -> list[str]:
    """Fetch a page and return all href links found."""
    try:
        resp = session.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        links = []
        for tag in soup.find_all("a", href=True):
            href = tag["href"].strip()
            if href.startswith("#") or href.startswith("mailto:") or href.startswith("javascript:"):
                continue
            full_url = urljoin(url, href)
            links.append(full_url)
        return links
    except Exception as e:
        print(f"  [WARN] Could not fetch {url}: {e}")
        return []


def crawl(base_url: str, delay: float = 0.5) -> list[str]:
    """BFS crawl starting at base_url, collecting all sub-URLs."""
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (compatible; url-crawler/1.0)"
    })

    visited: set[str] = set()
    queue: deque[str] = deque()

    start = normalize_url(base_url)
    queue.append(start)
    visited.add(start)

    print(f"Starting crawl at: {start}")

    while queue:
        current = queue.popleft()
        print(f"  Crawling: {current}")
        links = get_links(current, session)

        for link in links:
            norm = normalize_url(link)
            if norm not in visited and is_sub_url(base_url, norm):
                visited.add(norm)
                queue.append(norm)

        time.sleep(delay)

    # Sort: base URL first, then alphabetically
    result = sorted(visited, key=lambda u: (u != start, u))
    return result


def make_label(url: str, base_url: str, index: int, prefix: str) -> str:
    """Generate a label like Cap01, Cap02, etc."""
    return f"{prefix}{index:02d}"


def build_json(urls: list[str], base_url: str, prefix: str) -> list[dict]:
    """Build the list of {url, label} dicts."""
    entries = []
    for i, url in enumerate(urls, start=1):
        entries.append({
            "url": url,
            "label": make_label(url, base_url, i, prefix)
        })
    return entries


def derive_output_name(url: str) -> str:
    """Derive a filename from the last path segment of the URL."""
    path = urlparse(url).path.rstrip("/")
    slug = path.split("/")[-1] if path else "output"
    slug = re.sub(r"[^a-zA-Z0-9_-]", "_", slug)
    return f"{slug}.json"


def main():
    parser = argparse.ArgumentParser(
        description="Crawl a URL and its sub-URLs and output a JSON file."
    )
    parser.add_argument("url", help="Base URL to crawl (e.g. https://nextjs.org/learn/seo)")
    parser.add_argument("--output", "-o", help="Output JSON filename (default: derived from URL)")
    parser.add_argument("--label-prefix", "-p", default="Cap", help="Prefix for labels (default: Cap)")
    parser.add_argument("--delay", "-d", type=float, default=0.5, help="Delay in seconds between requests (default: 0.5)")
    args = parser.parse_args()

    base_url = args.url.rstrip("/")
    output_file = args.output or derive_output_name(base_url)
    prefix = args.label_prefix

    print(f"\n{'='*60}")
    print(f"  URL Crawler")
    print(f"{'='*60}")
    print(f"  Base URL     : {base_url}")
    print(f"  Output file  : {output_file}")
    print(f"  Label prefix : {prefix}")
    print(f"  Request delay: {args.delay}s")
    print(f"{'='*60}\n")

    urls = crawl(base_url, delay=args.delay)

    print(f"\nFound {len(urls)} URL(s) total.\n")

    entries = build_json(urls, base_url, prefix)

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)

    print(f"Saved to: {output_file}\n")
    print("Preview (first 5 entries):")
    for entry in entries[:5]:
        print(f"  {json.dumps(entry, ensure_ascii=False)}")
    if len(entries) > 5:
        print(f"  ... and {len(entries) - 5} more.")


if __name__ == "__main__":
    main()