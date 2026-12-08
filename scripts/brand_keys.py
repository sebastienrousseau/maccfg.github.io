#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Write the site's brand keys into the front matter of every page.

The layouts come from an anonymous theme: the site name, links, labels,
images and software facts are front matter, and ssg gives a layout no
site-wide variables and no nested front matter. So every page carries the
same flat keys, kept once in brand.yml (one `key: "value"` line each) and
copied in by this script. A page that sets a brand key itself keeps its
own value when the key is listed in the page's `brand_keep` line.

    python3 scripts/brand_keys.py            # rewrite the pages in place
    python3 scripts/brand_keys.py --check    # fail if any page is stale

Idempotent: a second run changes nothing.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KEY = re.compile(r"^([A-Za-z0-9_]+):(.*)$")


def read_brand(path: Path) -> list[tuple[str, str]]:
    """The `key: value` lines of the brand file, in order."""
    pairs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = KEY.match(line)
        if not m:
            raise SystemExit(f"{path}: not a flat `key: value` line: {line!r}")
        pairs.append((m.group(1), line))
    return pairs


def split(text: str, name: str) -> tuple[list[str], list[str]]:
    """Front matter lines and the rest (closing fence onwards)."""
    lines = text.split("\n")
    if lines[0] != "---":
        raise SystemExit(f"{name}: no front matter")
    end = lines.index("---", 1)
    head = lines[1:end]
    if any(line.startswith((" ", "\t")) for line in head):
        raise SystemExit(f"{name}: multi-line front matter values are not supported")
    return head, lines[end:]


def key_of(line: str) -> str | None:
    """The key of a `key: value` line, or None."""
    m = KEY.match(line)
    return m.group(1) if m else None


def kept_keys(head: list[str]) -> set[str]:
    """Brand keys this page overrides, from its `brand_keep` line."""
    for line in head:
        m = KEY.match(line)
        if m and m.group(1) == "brand_keep":
            return set(m.group(2).strip().strip('"').split())
    return set()


def rewrite(text: str, brand: list[tuple[str, str]], name: str) -> str:
    head, body = split(text, name)
    keep = kept_keys(head)
    owned = {k for k, _ in brand} - keep
    kept = [line for line in head if key_of(line) not in owned]
    out = [line for k, line in brand if k in owned]
    return "\n".join(["---", *kept, *out, *body])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", default="_posts")
    ap.add_argument("--brand", default="brand.yml")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    brand = read_brand(Path(args.brand))
    stale = []
    for md in sorted(Path(args.content).rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        new = rewrite(text, brand, str(md))
        if new == text:
            continue
        stale.append(str(md))
        if not args.check:
            md.write_text(new, encoding="utf-8")
    if args.check and stale:
        print("brand keys out of date (run make brand):", *stale, sep="\n  ")
        return 1
    print(f"brand keys: {len(stale)} page(s) {'stale' if args.check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
