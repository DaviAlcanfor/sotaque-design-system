"""Logo, monograma e mascote a partir do banner original (docs/assets/banner.svg)."""

import re
import sys
from pathlib import Path

BANNER, OUT = Path(sys.argv[1]), Path(sys.argv[2])
svg = BANNER.read_text(encoding="utf8")

FLORESTA = "#12372F"
CREME = "#EEF4EC"
MOSTARDA = "#F4B331"
SALVIA = "#8FB3A6"
FOLHA = "#3E9B5C"
FOLHA_ESCURA = "#2A7246"
BRANCO = "#FFFDF7"

wordmark_d = re.search(r'<path fill="#EEF4EC" d="([^"]+)"', svg).group(1)
accents_d = re.findall(r'<path class="m"[^>]* d="([^"]+)"', svg)
assert len(accents_d) == 4

NUM = re.compile(r"-?\d+(?:\.\d+)?")


def subpaths(d: str) -> list[str]:
    return ["M" + part for part in d.split("M") if part.strip()]


def bbox(d: str) -> tuple[float, float, float, float]:
    """Caixa aproximada pelos pontos (o path usa só coordenadas absolutas: M, L, Q, H, V, Z)."""
    xs: list[float] = []
    ys: list[float] = []
    for cmd, args in re.findall(r"([MLQHVZ])([^MLQHVZ]*)", d):
        nums = [float(n) for n in NUM.findall(args)]
        if cmd in "MLQ":
            xs += nums[0::2]
            ys += nums[1::2]
        elif cmd == "H":
            xs += nums
        elif cmd == "V":
            ys += nums
    return min(xs), min(ys), max(xs), max(ys)


def write(name: str, body: str) -> None:
    (OUT / name).write_text(body.strip() + "\n", encoding="utf8")


# ---------- wordmark (logo) ----------

# Caixa do wordmark nas coordenadas do banner, já com o translate(56.8 0) do grupo.
VIEW = "140 118 624 196"


def logo(ink: str) -> str:
    accents = "".join(f'<path d="{d}"/>' for d in accents_d)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VIEW}" role="img" aria-label="Sotaque">'
        f'<g transform="translate(56.8 0)"><path fill="{ink}" d="{wordmark_d}"/>'
        f'<g fill="{MOSTARDA}">{accents}</g></g></svg>'
    )


write("sotaque-logo.svg", logo(FLORESTA))
write("sotaque-logo-reverse.svg", logo(CREME))


# ---------- monograma ã ----------

tilde_d = accents_d[1]  # o til sobre o "a"
tx0, ty0, tx1, ty1 = bbox(tilde_d)
letter = [
    p for p in subpaths(wordmark_d) if tx0 - 15 <= (bbox(p)[0] + bbox(p)[2]) / 2 <= tx1 + 15
]
lx0 = min(bbox(p)[0] for p in letter)
lx1 = max(bbox(p)[2] for p in letter)
ly1 = max(bbox(p)[3] for p in letter)

x0, y0 = min(lx0, tx0), ty0
w, h = max(lx1, tx1) - x0, ly1 - y0
size = 1024
scale = 0.6 * size / max(w, h)
dx = (size - w * scale) / 2 - x0 * scale
dy = (size - h * scale) / 2 - y0 * scale
letter_d = "".join(letter)

for name, ground, ink in (
    ("sotaque-app-icon.svg", FLORESTA, CREME),
    ("sotaque-monogram.svg", CREME, FLORESTA),
):
    write(
        name,
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" role="img" aria-label="Sotaque">'
        f'<rect width="{size}" height="{size}" rx="228" fill="{ground}"/>'
        f'<g transform="translate({dx:.1f} {dy:.1f}) scale({scale:.4f})">'
        f'<path fill="{ink}" d="{letter_d}"/><path fill="{MOSTARDA}" d="{tilde_d}"/></g></svg>',
    )


# ---------- mascote: Tico, papagaio-verdadeiro ----------

TICO = f"""
  <rect fill="{FLORESTA}" x="34" y="104" width="16" height="22" rx="6" transform="rotate(12 42 115)"/>
  <ellipse fill="{FOLHA}" cx="50" cy="84" rx="30" ry="34"/>
  <rect fill="{MOSTARDA}" x="58" y="8" width="11" height="28" rx="5.5" transform="rotate(24 63.5 22)"/>
  <circle fill="{FOLHA}" cx="58" cy="50" r="30"/>
  <ellipse fill="{FOLHA_ESCURA}" cx="40" cy="90" rx="17" ry="26" transform="rotate(18 40 90)"/>
  <circle fill="{MOSTARDA}" cx="66" cy="48" r="16"/>
  <circle fill="{BRANCO}" cx="67" cy="45" r="8"/>
  <circle fill="{FLORESTA}" cx="68.5" cy="45" r="4.6"/>
  <circle fill="{BRANCO}" cx="70.3" cy="43.2" r="1.7"/>
  <path fill="{FLORESTA}" d="M73 45Q73 37 82 36c15-1 24 11 22 26c-1 6-5 9-9 8c2-8-1-14-9-15l-8 1Q72 53 73 45z"/>
  <path fill="{SALVIA}" d="M79 57c7-1 11 4 9 11c-4 0-8-3-10-7z"/>
  <ellipse fill="{FLORESTA}" cx="44" cy="119" rx="7" ry="4"/>
  <ellipse fill="{FLORESTA}" cx="58" cy="119" rx="7" ry="4"/>"""

write(
    "tico.svg",
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 126" role="img" aria-label="Tico, o papagaio do Sotaque">{TICO}</svg>',
)

print("ok", len(letter), "subpaths no a")
