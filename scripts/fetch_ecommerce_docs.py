"""Fetch public e-commerce business docs for the local Chroma index.

The downloader keeps only HTML body text from business/API reference pages and
stores the source URL in each generated Markdown document.
"""

from __future__ import annotations

import html
import re
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "api_docs" / "external" / "ecommerce"
SITEMAPS = (
    "https://docs.saleor.io/sitemap.xml",
    "https://docs.medusajs.com/sitemap.xml",
    "https://developer.woocommerce.com/docs/sitemap.xml",
)
KEYWORDS = re.compile(
    r"product|catalog|category|collection|order|checkout|cart|payment|customer|channel|"
    r"warehouse|stock|inventory|shipping|fulfillment|refund|return|discount|promotion|"
    r"tax|gift|user|permission|webhook|price|variant|address|delivery|invoice",
    re.I,
)
EXCLUDED = re.compile(r"/search(?:/|$)|/tags(?:/|$)|/changelog(?:/|$)", re.I)


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self.skip = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"script", "style", "noscript", "svg", "nav", "footer", "header"}:
            self.skip += 1
        if not self.skip and tag in {"h1", "h2", "h3", "h4", "p", "li", "pre", "code", "td", "th"}:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "noscript", "svg", "nav", "footer", "header"} and self.skip:
            self.skip -= 1
        if not self.skip and tag in {"h1", "h2", "h3", "h4", "p", "li", "pre", "code", "td", "th"}:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.skip:
            self.parts.append(data)

    def text(self) -> str:
        value = html.unescape("".join(self.parts))
        value = re.sub(r"[ \t]+", " ", value)
        value = re.sub(r" +\n", "\n", value)
        value = re.sub(r"\n{3,}", "\n\n", value)
        return value.strip()


def fetch(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "business-assistant-doc-index/1.0"})
    with urlopen(request, timeout=30) as response:
        return response.read()


def sitemap_urls(sitemap: str) -> list[str]:
    content = fetch(sitemap).decode("utf-8", errors="ignore")
    return re.findall(r"<loc>(.*?)</loc>", content, flags=re.I | re.S)


def safe_name(url: str, index: int) -> str:
    parsed = urlparse(url)
    path = parsed.path.strip("/").replace("/", "_") or "index"
    path = re.sub(r"[^a-zA-Z0-9._-]+", "_", path)[:150]
    return f"{index:04d}_{path}.md"


def main() -> None:
    candidates: list[str] = []
    seen: set[str] = set()
    for sitemap in SITEMAPS:
        try:
            urls = sitemap_urls(sitemap)
        except Exception as exc:
            print(f"sitemap unavailable: {sitemap}: {exc}")
            continue
        for url in urls:
            normalized = url.split("#", 1)[0].rstrip("/")
            if normalized in seen or EXCLUDED.search(normalized) or not KEYWORDS.search(normalized):
                continue
            seen.add(normalized)
            candidates.append(normalized)

    OUTPUT.mkdir(parents=True, exist_ok=True)
    saved = 0
    failed = 0
    for url in candidates:
        if saved >= 500:
            break
        try:
            body = fetch(url).decode("utf-8", errors="ignore")
            parser = TextExtractor()
            parser.feed(body)
            text = parser.text()
            if len(text) < 240:
                continue
            title_match = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
            title = re.sub(r"\s+", " ", html.unescape(title_match.group(1))).strip() if title_match else url
            target = OUTPUT / safe_name(url, saved + 1)
            target.write_text(
                f"# {title}\n\nSource URL: {url}\nDocument type: ecommerce-business\n\n{text}\n",
                encoding="utf-8",
            )
            saved += 1
            if saved % 25 == 0:
                print(f"saved {saved}/500")
            time.sleep(0.15)
        except Exception as exc:
            failed += 1
            print(f"skip {url}: {exc}")
    print(f"completed: candidates={len(candidates)} saved={saved} failed={failed} output={OUTPUT}")


if __name__ == "__main__":
    main()
