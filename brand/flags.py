"""Bandeiras simplificadas (32x32, o círculo vem do CSS) e troca dos discos FR/EN/... pelas bandeiras."""

import math
import re
import sys
from pathlib import Path


def star(cx: float, cy: float, r: float, fill: str, rot: float = -90) -> str:
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * 0.38
        a = math.radians(rot + i * 36)
        pts.append(f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def bands(colors: list[str], vertical: bool, weights: list[int] | None = None) -> str:
    weights = weights or [1] * len(colors)
    total, pos, out = sum(weights), 0.0, []
    for c, w in zip(colors, weights):
        size = 32 * w / total
        x, y, wd, ht = (pos, 0, size, 32) if vertical else (0, pos, 32, size)
        out.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{wd:.2f}" height="{ht:.2f}" fill="{c}"/>')
        pos += size
    return "".join(out)


def china() -> str:
    small = [(15, 5, 25), (18, 8.5, 45), (18, 13, 70), (15, 16.5, 90)]
    return '<rect width="32" height="32" fill="#EE1C25"/>' + star(9, 10.5, 5.2, "#FFDE00") + "".join(
        star(x, y, 1.7, "#FFDE00", rot) for x, y, rot in small
    )


def uk() -> str:
    return (
        '<rect width="32" height="32" fill="#012169"/>'
        '<path d="M0 0L32 32M32 0L0 32" stroke="#fff" stroke-width="6"/>'
        '<path d="M0 0L32 32M32 0L0 32" stroke="#C8102E" stroke-width="2"/>'
        '<path d="M16 0V32M0 16H32" stroke="#fff" stroke-width="10"/>'
        '<path d="M16 0V32M0 16H32" stroke="#C8102E" stroke-width="6"/>'
    )


def saudi() -> str:
    script = '<path d="M7 13q2-3 4 0t4 0 4 0 4 0 4 0" stroke="#fff" stroke-width="1.6" fill="none"/>'
    sword = '<path d="M8 19.5h15l2.5-1.2" stroke="#fff" stroke-width="1.4" fill="none"/>'
    return '<rect width="32" height="32" fill="#006C35"/>' + script + sword


# Mesmas bandeiras de domain/languages.py (EN 🇬🇧, AR 🇸🇦).
FLAGS = {
    "fr": bands(["#0055A4", "#FFFFFF", "#EF4135"], vertical=True),
    "en": uk(),
    "zh": china(),
    "ar": saudi(),
    "es": bands(["#AA151B", "#F1BF00", "#AA151B"], vertical=False, weights=[1, 2, 1]),
    "it": bands(["#009246", "#FFFFFF", "#CE2B37"], vertical=True),
}


def svg(code: str) -> str:
    return f'<svg viewBox="0 0 32 32" aria-hidden="true">{FLAGS[code]}</svg>'


SPAN = re.compile(r'<span class="sq-lang__code" style="background: ?var\(--lang-(\w+)\)">(\w+)</span>')


FLAG = re.compile(r'<span class="sq-lang__code sq-lang__code--flag" role="img" aria-label="(\w+)"><svg .*?</svg></span>')


def reflag(m: re.Match[str]) -> str:
    return f'<span class="sq-lang__code sq-lang__code--flag" role="img" aria-label="{m[1]}">{svg(m[1].lower())}</span>'


def swap(m: re.Match[str]) -> str:
    return f'<span class="sq-lang__code sq-lang__code--flag" role="img" aria-label="{m[2]}">{svg(m[1])}</span>'


out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for code in FLAGS:
    (out / f"{code}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">{FLAGS[code]}</svg>\n', encoding="utf8"
    )

for page in sys.argv[2:]:
    p = Path(page)
    text, n = SPAN.subn(swap, p.read_text(encoding="utf8"))
    text, m = FLAG.subn(reflag, text)
    n += m
    p.write_text(text, encoding="utf8")
    print(p.name, n)
