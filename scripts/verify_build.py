#!/usr/bin/env python3
"""Post-build SEO, structured data, asset, and word-count gate for ./dist."""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


class HtmlAuditParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.in_ld = False
        self.in_main = False
        self.skip_depth = 0
        self.title_parts: list[str] = []
        self.description: str | None = None
        self.canonical: str | None = None
        self.ld_blocks: list[str] = []
        self.current_ld: list[str] = []
        self.img_srcs: list[str] = []
        self.main_words_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta" and (attr_map.get("name") or "").lower() == "description":
            self.description = (attr_map.get("content") or "").strip()
        elif tag == "link" and (attr_map.get("rel") or "").lower() == "canonical":
            self.canonical = (attr_map.get("href") or "").strip()
        elif tag == "script" and (attr_map.get("type") or "").lower() == "application/ld+json":
            self.in_ld = True
            self.current_ld = []
        elif tag == "img" and attr_map.get("src"):
            self.img_srcs.append(attr_map["src"] or "")
        elif tag == "main":
            self.in_main = True
        elif tag in {"script", "style"}:
            self.skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self.in_ld:
            self.in_ld = False
            self.ld_blocks.append("".join(self.current_ld).strip())
        elif tag == "main":
            self.in_main = False
        elif tag in {"script", "style"} and self.skip_depth > 0:
            self.skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_ld:
            self.current_ld.append(data)
        if self.in_main and self.skip_depth == 0:
            self.main_words_parts.append(data)

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()

    @property
    def visible_word_count(self) -> int:
        return len(re.findall(r"\b[\w'-]+\b", " ".join(self.main_words_parts)))


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    dist_dir = repo_root / "dist"
    if not dist_dir.is_dir():
        print(f"FAIL: dist/ directory not found at {dist_dir}", file=sys.stderr)
        return 1

    html_files = sorted(dist_dir.rglob("*.html"))
    if not html_files:
        print("FAIL: No HTML files found in dist/", file=sys.stderr)
        return 1

    rows: list[tuple[str, str, str, str, str, str]] = []
    any_failure = False

    for html_path in html_files:
        rel = html_path.relative_to(dist_dir).as_posix()
        parser = HtmlAuditParser()
        parser.feed(html_path.read_text(encoding="utf-8"))

        is_tool_page = rel.startswith("tool/") and rel != "tool/index.html"
        is_compare_page = rel.startswith("compare/") and rel != "compare/index.html"

        meta_ok = bool(parser.title and parser.description)
        canon_ok = bool(parser.canonical and urlparse(parser.canonical).path.endswith("/"))

        ld_ok = True
        if is_tool_page or is_compare_page:
            if not parser.ld_blocks:
                ld_ok = False
            else:
                for block in parser.ld_blocks:
                    try:
                        json.loads(block)
                    except json.JSONDecodeError:
                        ld_ok = False
        else:
            for block in parser.ld_blocks:
                try:
                    json.loads(block)
                except json.JSONDecodeError:
                    ld_ok = False

        imgs_ok = True
        for src in parser.img_srcs:
            if src.startswith("/screenshots/") and not (dist_dir / src.lstrip("/")).is_file():
                imgs_ok = False

        wc = parser.visible_word_count
        words_ok = True
        if is_tool_page and wc < 900:
            words_ok = False
        if is_compare_page and wc < 1100:
            words_ok = False

        page_pass = meta_ok and canon_ok and ld_ok and imgs_ok and words_ok
        if not page_pass:
            any_failure = True

        rows.append(
            (
                rel,
                "PASS" if meta_ok else "FAIL",
                "PASS" if canon_ok else "FAIL",
                "PASS" if ld_ok else "FAIL",
                "PASS" if imgs_ok else "FAIL",
                f"{wc} ({'PASS' if words_ok else 'FAIL'})",
            )
        )

    # Required global artifacts
    artifacts = [
        ("dist/sitemap-index.xml", (dist_dir / "sitemap-index.xml").is_file()),
        ("dist/rss.xml", (dist_dir / "rss.xml").is_file()),
        ("dist/robots.txt", (dist_dir / "robots.txt").is_file()),
        ("dist/pagefind/", (dist_dir / "pagefind").is_dir()),
    ]
    for _, exists in artifacts:
        if not exists:
            any_failure = True

    # Print formatted audit table
    col_w = max(len(r[0]) for r in rows)
    header = f"{'Page':<{col_w}} | Meta | Canon | JSON-LD | Images | Words"
    sep = "-" * len(header)
    print("\n=== MCP Launchpad Build Verification Scorecard ===")
    print(header)
    print(sep)
    for page, meta_s, canon_s, ld_s, img_s, word_s in rows:
        print(f"{page:<{col_w}} | {meta_s:<4} | {canon_s:<5} | {ld_s:<7} | {img_s:<6} | {word_s}")
    print(sep)
    for name, ok in artifacts:
        print(f"Artifact check: {name:<26} -> {'PASS' if ok else 'FAIL'}")

    if any_failure:
        print("\nOVERALL STATUS: FAIL")
        return 1

    print(f"\nOVERALL STATUS: PASS ({len(rows)} HTML pages + {len(artifacts)} artifacts verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
