#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""WCAG contrast gate for the colour tokens in _layouts/styles.css.

The tokens are the handbook theme's (gallery vocabulary: --bg,
--surface, --ink, --accent, --line, ...); the theme repository gates
the same pairs and its Display P3 block.

The luminance and ratio formulas are those of scripts/contrast.py in
github.com/sebastienrousseau/ssg-themes.github.io (MIT). Every pair below
is checked in the light block and in both dark blocks (the
prefers-color-scheme one and the explicit [data-theme="dark"] toggle),
and the two dark blocks must declare the same values.

Floors: text 7:1 (WCAG 1.4.6, AAA); non-text UI 3:1 (WCAG 1.4.11).

Usage: python3 scripts/contrast.py [path/to/styles.css]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CSS = Path(__file__).resolve().parent.parent / "_layouts" / "styles.css"
TEXT = 7.0
NON_TEXT = 3.0
GROUNDS = ("--bg", "--bg-soft", "--surface", "--surface-soft")
TEXT_PAIRS = [
    (ink, ground)
    for ink in ("--ink", "--ink-soft", "--ink-muted", "--accent", "--accent-hover")
    for ground in GROUNDS
] + [
    ("--accent-ink", "--accent"),
    ("--accent-ink", "--accent-hover"),
    ("--on-accent-soft", "--accent-soft"),
]
UI_PAIRS = [(ui, ground) for ui in ("--line", "--focus") for ground in GROUNDS]
# The light block opens the handbook theme's token section; the
# prefers-color-scheme dark block and the explicit toggle follow it.
BLOCKS = {
    "light": ':root,\n:root[data-theme="light"] {',
    "dark (media)": ':root:not([data-theme="light"]) {',
    "dark (toggle)": ':root[data-theme="dark"] {',
}
TOKEN = re.compile(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})\s*;")


def _linear(channel: int) -> float:
    c = channel / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _linear(r) + 0.7152 * _linear(g) + 0.0722 * _linear(b)


def ratio(fg: str, bg: str) -> float:
    hi, lo = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def tokens(css: str, opener: str) -> dict[str, str]:
    start = css.find(opener)
    if start == -1:
        sys.exit(f"contrast: block {opener!r} not found")
    return dict(TOKEN.findall(css[start : css.find("}", start)]))


def failures(name: str, values: dict[str, str]) -> list[str]:
    bad = []
    for pairs, floor in ((TEXT_PAIRS, TEXT), (UI_PAIRS, NON_TEXT)):
        for fg, bg in pairs:
            if fg not in values or bg not in values:
                bad.append(f"{name}: {fg} or {bg} is not declared")
                continue
            r = ratio(values[fg], values[bg])
            if r < floor:
                bad.append(f"{name}: {fg} on {bg} is {r:.2f}:1, needs {floor}:1")
    return bad


def main(argv: list[str]) -> int:
    css = Path(argv[1] if len(argv) > 1 else CSS).read_text(encoding="utf-8")
    light = tokens(css, BLOCKS["light"])
    sets = {name: {**light, **tokens(css, opener)} for name, opener in BLOCKS.items()}
    bad = [
        problem for name, values in sets.items() for problem in failures(name, values)
    ]
    if sets["dark (media)"] != sets["dark (toggle)"]:
        bad.append("the two dark blocks declare different values")
    for problem in bad:
        print(problem, file=sys.stderr)
    checked = len(TEXT_PAIRS) + len(UI_PAIRS)
    print(f"contrast: {checked} pairs x {len(sets)} palettes, {len(bad)} failure(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
