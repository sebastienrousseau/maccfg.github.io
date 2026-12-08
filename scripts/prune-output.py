#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reduce the built site to what the host should serve.

- ssg writes sitemap.xml, rss.xml, news-sitemap.xml, robots.txt and
  manifest.json into every page directory as well as the root; pages
  link only the root copies, so the nested ones are removed, and the
  news sitemap (which lists every page, the 404 page included, as news)
  is removed everywhere. So is the empty CNAME ssg writes, a file
  only GitHub Pages read, and the build's own state (.meta/,
  .ssg-cache/, .ssg-plugin-cache.json), a _headers file (the zone sets
  the headers) and an empty humans.txt.
- The site is one guide page, so the RSS, Atom and JSON feeds have no
  items; they are removed rather than published empty.
- The 404 page is published only as the root 404.html, marked noindex,
  so /404/ is not a 200 page that search engines report as a soft 404.
  Its hreflang
  alternate is removed too: it would name /404/, which no longer exists.
- Writes the IndexNow key file that scripts/indexnow.py submits with.

Usage: prune-output.py <output-dir>
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

NESTED_COPIES = (
    "sitemap.xml",
    "rss.xml",
    "news-sitemap.xml",
    "robots.txt",
    "manifest.json",
)
DROPPED = (
    "news-sitemap.xml",
    "CNAME",
    ".ssg-plugin-cache.json",
    "_headers",
    "rss.xml",
    "atom.xml",
    "feed.json",
)
DROPPED_DIRS = (".meta", ".ssg-cache")
NOT_FOUND = "404"
INDEXNOW_KEY = "d36aa101dd378d9569f8f9f0901bcbc8"
ROBOTS_META = re.compile(r'<meta name="robots" content="[^"]*">')
HREFLANG_LINK = re.compile(
    r'\s*<link rel="alternate" href="[^"]*" hreflang="[^"]*"\s*/?>'
)


def drop_nested_copies(out: Path) -> int:
    removed = 0
    for page in out.rglob("index.html"):
        if page.parent == out:
            continue
        for name in NESTED_COPIES:
            copy = page.parent / name
            if copy.is_file():
                copy.unlink()
                removed += 1
    for name in DROPPED:
        (out / name).unlink(missing_ok=True)
    for name in DROPPED_DIRS:
        shutil.rmtree(out / name, ignore_errors=True)
    humans = out / "humans.txt"
    if humans.is_file() and not humans.read_text(encoding="utf-8").strip():
        humans.unlink()
    return removed


def publish_not_found(out: Path) -> None:
    page = out / "404.html"
    text = page.read_text(encoding="utf-8")
    text, count = ROBOTS_META.subn(
        '<meta name="robots" content="noindex, follow">', text
    )
    if count != 1:
        sys.exit(f"prune-output: expected one robots meta in {page}, found {count}")
    text = HREFLANG_LINK.sub("", text)
    page.write_text(text, encoding="utf-8")
    shutil.rmtree(out / NOT_FOUND, ignore_errors=True)


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        sys.exit(__doc__.strip().splitlines()[-1])
    out = Path(argv[1])
    removed = drop_nested_copies(out)
    publish_not_found(out)
    (out / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    print(
        f"prune-output: removed {removed} nested copies; 404 published as 404.html only"
    )


if __name__ == "__main__":
    main(sys.argv)
