"""Pixel art 16x16: retratos dos tutores (um por idioma) e ícones dos tópicos. Uso: python sprites.py <pasta>."""

import sys
from pathlib import Path

SHORT = [
    "................",
    ".....HHHHHH.....",
    "....HHHHHHHH....",
    "...HHHHHHHHHH...",
    "...HHssssssHH...",
    "...HssssssssH...",
    "...HsKssssKsH...",
    "...HspssssspH...",
    "....ssskksss....",
    ".....ssssss.....",
    "......ssss......",
    "....CCCssCCC....",
    "...CCCCCCCCCC...",
    "..CCCCCCCCCCCC..",
    "..CCCCCCCCCCCC..",
    "..CCCCCCCCCCCC..",
]


def paint(rows: list[str], cells: list[tuple[int, int]], ch: str, over: str = ".") -> list[str]:
    grid = [list(r) for r in rows]
    for y, x in cells:
        if grid[y][x] in over:
            grid[y][x] = ch
    return ["".join(r) for r in grid]


def sides(ys: range, xs: list[int]) -> list[tuple[int, int]]:
    return [(y, x) for y in ys for x in xs]


def bob(rows: list[str]) -> list[str]:
    return paint(rows, sides(range(7, 10), [2, 3, 4, 11, 12, 13]), "H")


def long(rows: list[str]) -> list[str]:
    rows = paint(rows, sides(range(7, 11), [2, 3, 4, 11, 12, 13]), "H")
    return paint(rows, sides(range(11, 13), [2, 3, 12, 13]), "H", over=".C")


def bangs(rows: list[str]) -> list[str]:
    return paint(rows, [(4, x) for x in range(5, 11)], "H", over="s")


def volume(rows: list[str]) -> list[str]:
    rows = paint(rows, [(2, 3), (2, 12), (3, 2), (3, 13)], "H")
    rows = paint(rows, sides(range(4, 12), [1, 14]), "H")
    return paint(rows, [(4, 0), (6, 15), (8, 0), (10, 15)], "H")


def masculine(rows: list[str]) -> list[str]:
    """Sobrancelhas, sem blush, maxilar e pescoço mais largos."""
    rows = paint(rows, [(5, 5), (5, 6), (5, 9), (5, 10)], "H", over="s")
    rows = [row.replace("p", "s") for row in rows]
    rows = paint(rows, [(9, 4), (9, 11), (10, 5), (10, 10)], "s")
    return paint(rows, [(11, 6), (11, 9)], "s", over="C")


def fringe(rows: list[str]) -> list[str]:
    """Franja caindo de lado."""
    return paint(rows, [(4, 5), (4, 6), (4, 7), (5, 4)], "H", over="s")


def curls(rows: list[str]) -> list[str]:
    """Cabelo cacheado com volume em cima."""
    return paint(rows, [(0, 5), (0, 6), (0, 9), (0, 10), (1, 4), (1, 11), (2, 3), (2, 12)], "H")


def stubble(rows: list[str]) -> list[str]:
    """Barba por fazer no queixo."""
    return paint(rows, [(8, 4), (8, 5), (8, 6), (8, 9), (8, 10), (8, 11), (9, 5), (9, 6), (9, 7), (9, 8), (9, 9), (9, 10)], "b", over="s")


SKIN = {"K": "#12372F", "k": "#8E3B2A"}

# Metade homens, metade mulheres (issue #1): Sam, Lin e Luca; Camille, Lucía e Layla.
TUTORS = {
    "sam": (masculine(SHORT), {"H": "#6B3E1F", "s": "#E8B48A", "p": "#E39A7A", "C": "#2457C5"}),
    "camille": (paint(bob(SHORT), [(3, 11)], "Y", over="H"), {"H": "#3B2418", "s": "#F2CDA8", "p": "#EBA48A", "C": "#4A3FB8"}),
    "lucia": (paint(long(SHORT), [(9, 4), (9, 11)], "Y", over="H"), {"H": "#2B1A12", "s": "#C68A5E", "p": "#B87050", "C": "#B4501A"}),
    "luca": (stubble(curls(masculine(SHORT))), {"H": "#3A2514", "s": "#E9B98F", "p": "#E39A7A", "b": "#C99A72", "C": "#1E7A45"}),
    "lin": (fringe(masculine(SHORT)), {"H": "#121212", "s": "#EFC9A2", "p": "#E6A487", "C": "#B02840"}),
    "layla": (volume(long(SHORT)), {"H": "#1B120D", "s": "#A86B45", "p": "#94573A", "C": "#0F6E62"}),
}

ICON_COLORS = {
    "K": "#12372F", "Y": "#F4B331", "G": "#3E9B5C", "W": "#FFFDF7", "S": "#8FB3A6",
    "n": "#E2A25E", "N": "#A8652F", "c": "#B87436",
}

ICONS = {
    "conversa": [
        "................",
        ".KKKKKKKKK......",
        ".KYYYYYYYK......",
        ".KYKYKYKYK......",
        ".KYYYYYYYK......",
        ".KKKKKKKKK......",
        "...KK...........",
        "......KKKKKKKKK.",
        "......KGGGGGGGK.",
        "......KGWGWGWGK.",
        "......KGGGGGGGK.",
        "......KKKKKKKKK.",
        "............KK..",
        "................",
        "................",
        "................",
    ],
    "padaria": [
        "................",
        "................",
        "................",
        "................",
        ".....KKKKKK.....",
        "...KKnnnnnnKK...",
        "..KnnnNnnNnnnK..",
        ".KnnnNnnNnnNnnK.",
        ".KnnNnnNnnNnnnK.",
        ".KnnnnnnnnnnnnK.",
        ".KccccccccccccK.",
        "..KKKKKKKKKKKK..",
        "................",
        "................",
        "................",
        "................",
    ],
    "metro": [
        "................",
        "....KKKKKKKK....",
        "...KGGGGGGGGK...",
        "..KGGGGGGGGGGK..",
        "..KGWWWWWWWWGK..",
        "..KGWWWWWWWWGK..",
        "..KGWWWWWWWWGK..",
        "..KGGGGGGGGGGK..",
        "..KGYGGGGGGYGK..",
        "..KGGGGGGGGGGK..",
        "..KKKKKKKKKKKK..",
        "...KK......KK...",
        "..KK........KK..",
        ".SSSSSSSSSSSSSS.",
        "................",
        "................",
    ],
    "cafe": [
        "................",
        "......S..S......",
        ".....S..S.......",
        "......S..S......",
        "................",
        "...KKKKKKKKK....",
        "...KWWWWWWWKKK..",
        "...KNNNNNNNK.K..",
        "...KYYYYYYYK.K..",
        "...KYYYYYYYKKK..",
        "...KYYYYYYYK....",
        "....KYYYYYK.....",
        "..KKKKKKKKKKK...",
        "...KSSSSSSSK....",
        "....KKKKKKK.....",
        "................",
    ],
}


CULTURE_COLORS = {
    **ICON_COLORS,
    "R": "#D0533A",  # vermelho (lanterna, pepperoni)
    "T": "#D9C08A",  # pedra do Big Ben
    "O": "#C98A12",  # dourado escuro
}

# Um objeto por país do idioma, para enfeitar a landing (nunca no lugar da bandeira).
CULTURE = {
    "fr-croissant": [
        "................", "................", "................", "................",
        "................", "......KKKK......", "....KKnnnnKK....", "...KnnNnnNnnK...",
        "..KnNnnNnnNnnK..", ".KnNnK....KnNnK.", ".KnnK......KnnK.", ".KKK........KKK.",
        "................", "................", "................", "................",
    ],
    "en-bigben": [
        ".......KK.......", ".......KK.......", "......KYYK......", ".....KYYYYK.....",
        ".....KKKKKK.....", ".....KWWWWK.....", ".....KWKKWK.....", ".....KWWWWK.....",
        ".....KKKKKK.....", ".....KTTTTK.....", ".....KTKKTK.....", ".....KTTTTK.....",
        ".....KTKKTK.....", ".....KTTTTK.....", "....KKKKKKKK....", "................",
    ],
    "es-guitarra": [
        ".......KK.......", ".......KK.......", ".......NN.......", ".......NN.......",
        ".......NN.......", ".......NN.......", ".....KKNNKK.....", "....KnnNNnnK....",
        "....KnnnnnnK....", ".....KnnnnK.....", "....KnnKKnnK....", "...KnnnKKnnnK...",
        "...KnnnnnnnnK...", "...KnnnNNnnnK...", "....KnnnnnnK....", ".....KKKKKK.....",
    ],
    "it-pizza": [
        "................", "................", ".KKKKKKKKKKKKKK.", ".KccccccccccccK.",
        "..KYYRRYYYYRYK..", "..KYYRRYYYYYYK..", "...KYYYYRRYYK...", "...KYYYYRRYYK...",
        "....KYRYYYYK....", "....KYYYYYYK....", ".....KYYYYK.....", ".....KYRYYK.....",
        "......KYYK......", ".......KK.......", "................", "................",
    ],
    "zh-lanterna": [
        ".......KK.......", "......KYYK......", "....KKKKKKKK....", "...KRRRRRRRRK...",
        "..KRRYRRRRYRRK..", "..KRRYRRRRYRRK..", "..KRRYRRRRYRRK..", "..KRRYRRRRYRRK..",
        "...KRRRRRRRRK...", "....KKKKKKKK....", "......KYYK......", ".......YY.......",
        ".......YY.......", "......Y..Y......", "................", "................",
    ],
    "ar-dallah": [
        "................", ".......KK.......", "......KYYK......", ".....KYYYYK.....",
        "......KYYK......", "......KYYK.KK...", ".....KYYYYKYK...", "..K.KYYYYYYK....",
        "..KKYYYYYYYOK...", "..K.KYYYYYYOK...", "...KKYYYYYYOK...", "....KYYYYYOK....",
        ".....KKKKKK.....", "....KYYYYYOK....", "....KKKKKKKK....", "................",
    ],
}


def svg(rows: list[str], colors: dict[str, str], label: str) -> str:
    assert all(len(r) == 16 for r in rows) and len(rows) == 16, label
    rects = "".join(
        f'<rect x="{x}" y="{y}" width="1" height="1" fill="{colors[c]}"/>'
        for y, row in enumerate(rows)
        for x, c in enumerate(row)
        if c != "."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges" '
        f'role="img" aria-label="{label}">{rects}</svg>\n'
    )


out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
for name, (rows, colors) in TUTORS.items():
    (out / f"tutor-{name}.svg").write_text(svg(rows, {**SKIN, "Y": "#F4B331", **colors}, name), encoding="utf8")
for name, rows in ICONS.items():
    (out / f"topic-{name}.svg").write_text(svg(rows, ICON_COLORS, name), encoding="utf8")
for name, rows in CULTURE.items():
    (out / f"culture-{name}.svg").write_text(svg(rows, CULTURE_COLORS, name), encoding="utf8")

preview = "".join(
    f'<figure style="margin:0;text-align:center"><img src="{p.name}" width="128" height="128" '
    f'style="image-rendering:pixelated;background:#FBE3A6;border-radius:999px"><figcaption>{p.stem}</figcaption></figure>'
    for p in sorted(out.glob("*.svg"))
)
(out / "preview.html").write_text(
    f"<html><body style='display:flex;flex-wrap:wrap;gap:24px;padding:24px;background:#EEF4EC;font:14px sans-serif'>{preview}</body></html>",
    encoding="utf8",
)
print("ok")
