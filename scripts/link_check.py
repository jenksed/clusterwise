#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from lib.project import ROOT


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.references: list[tuple[str, str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: value for name, value in attrs if value is not None}
        if "id" in values:
            self.ids.add(values["id"])
        if tag in {"a", "link"} and "href" in values:
            self.references.append((tag, "href", values["href"]))
        if tag in {"img", "script", "source", "iframe"} and "src" in values:
            self.references.append((tag, "src", values["src"]))


def parse_pages(site: Path) -> tuple[dict[Path, PageParser], list[str]]:
    pages: dict[Path, PageParser] = {}
    errors: list[str] = []
    for path in sorted(site.rglob("*.html")):
        parser = PageParser()
        try:
            parser.feed(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            errors.append(f"{path.relative_to(site)}: cannot parse HTML: {exc}")
        pages[path.resolve()] = parser
    return pages, errors


def check_site(site: Path) -> tuple[list[str], list[str]]:
    site = site.resolve()
    pages, errors = parse_pages(site)
    external: set[str] = set()
    required_asset_tags = {"link", "img", "script", "source", "iframe"}
    for page, parser in pages.items():
        relative_page = page.relative_to(site)
        for tag, attr, raw in parser.references:
            if raw.startswith(("mailto:", "tel:")):
                continue
            parsed = urlsplit(raw)
            if parsed.scheme in {"http", "https"} or raw.startswith("//"):
                if tag in required_asset_tags and not (tag == "a"):
                    errors.append(f"{relative_page}: remote required asset in {tag}[{attr}]: {raw}")
                else:
                    external.add(raw)
                continue
            if parsed.scheme:
                errors.append(f"{relative_page}: unsupported URL scheme in {raw!r}")
                continue
            path_part = unquote(parsed.path)
            target = page if path_part == "" else (page.parent / path_part).resolve()
            try:
                target.relative_to(site)
            except ValueError:
                errors.append(f"{relative_page}: local link escapes site root: {raw}")
                continue
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{relative_page}: missing local target {raw} -> {target.relative_to(site)}")
                continue
            if parsed.fragment:
                target_parser = pages.get(target.resolve())
                if target_parser is None and target.suffix == ".html":
                    errors.append(f"{relative_page}: fragment target is not parsed HTML: {raw}")
                elif target_parser and unquote(parsed.fragment) not in target_parser.ids:
                    errors.append(f"{relative_page}: missing fragment #{parsed.fragment} in {target.relative_to(site)}")

    for css in sorted(site.rglob("*.css")):
        text = css.read_text(encoding="utf-8")
        if re.search(r"@import\s+(?:url\()?\s*['\"]?https?://", text, re.IGNORECASE):
            errors.append(f"{css.relative_to(site)}: remote CSS import")
        for match in re.finditer(r"url\(\s*['\"]?(https?://|//)", text, re.IGNORECASE):
            errors.append(f"{css.relative_to(site)}: remote CSS asset near offset {match.start()}")
    for svg in sorted(site.rglob("*.svg")):
        text = svg.read_text(encoding="utf-8")
        if re.search(r"(?:href|src)\s*=\s*['\"]https?://", text, re.IGNORECASE):
            errors.append(f"{svg.relative_to(site)}: remote SVG dependency")
        if re.search(r"<script\b", text, re.IGNORECASE):
            errors.append(f"{svg.relative_to(site)}: script is not allowed in SVG assets")
    return errors, sorted(external)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Clusterwise local links, fragments, and offline assets.")
    parser.add_argument("site", nargs="?", type=Path, default=ROOT / "site")
    args = parser.parse_args()
    errors, external = check_site(args.site)
    if errors:
        print(f"Link check failed with {len(errors)} error(s):", file=sys.stderr)
        for item in errors:
            print(f"  ERROR {item}", file=sys.stderr)
    else:
        print(f"Link check passed for {len(list(args.site.rglob('*.html')))} HTML pages.")
    print(f"External references inventoried without fetching: {len(external)}")
    for item in external:
        print(f"  EXTERNAL {item}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
