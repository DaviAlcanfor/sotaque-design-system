"""Mascote em pixel art: cada caractere do mapa é um pixel. Gera SVG nítido (crispEdges)."""

import sys
from pathlib import Path

OUT = Path(sys.argv[1])

PALETTE = {
    "G": "#3E9B5C",  # folha
    "D": "#2A7246",  # asa
    "Y": "#F4B331",  # rosto mostarda
    "A": "#F4B331",  # penacho (acento)
    "W": "#FFFDF7",  # olho
    "K": "#12372F",  # pupila, bico, pés
    "S": "#8FB3A6",  # bico de baixo
    "B": "#2E7BB8",  # testa azul do papagaio-verdadeiro
    "P": "#12372F",  # bico
}

TICO = [
    "..........AA....",
    ".........AA.....",
    "......BBBB......",
    ".....BGGGGG.....",
    "....GGGYYYYG....",
    "...GGGYWWYYPP...",
    "...GGGYWKYYPPP..",
    "...GGGYYYYPPPPP.",
    "...GGGGYYYPP.PP.",
    "..GGGGGGGSSP.P..",
    "..GDDGGGGGSS....",
    "..GDDDGGGGG.....",
    "..GDDDDGGGG.....",
    "...GDDDGGG......",
    "....GG.GG.......",
    "....KK.KK.......",
]


def svg(rows: list[str], scale: int = 1, beak: str = "#12372F") -> str:
    colors = {**PALETTE, "P": beak}
    w, h = len(rows[0]), len(rows)
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{colors[c]}"/>'
        for y, row in enumerate(rows)
        for x, c in enumerate(row)
        if c != "."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * scale}" '
        f'height="{h * scale}" shape-rendering="crispEdges" role="img" aria-label="Tico">{rects}</svg>'
    )


(OUT / "tico.svg").write_text(svg(TICO) + "\n", encoding="utf8")
(OUT / "tico-reverse.svg").write_text(svg(TICO, beak="#EEF4EC") + "\n", encoding="utf8")
(OUT / "pixel.html").write_text(
    "<html><body style='margin:0;display:flex;gap:40px;padding:30px;background:#EEF4EC'>"
    + svg(TICO, 16)
    + svg(TICO, 4)
    + "<div style='background:#12372F;padding:20px'>" + svg(TICO, 10, "#EEF4EC") + "</div></body></html>",
    encoding="utf8",
)
print("ok")
