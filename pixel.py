#!/usr/bin/env python3
"""Evening workshop pixel banner for Awesome Craft Monday. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )



F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "101", "101", "101"],
    "O": ["111", "101", "101", "101", "111"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}


style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool evening workshop, wooden floor, no brand marks
sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT MONDAY"
tx, ty = 26, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Window
r(6, 8, 16, 12, "#1c2228")
r(7, 9, 14, 10, "#7ec8c0", "glow")
r(13, 9, 1, 10, "#1c2228")
r(7, 13, 14, 1, "#1c2228")

# Board with status columns (generic cards, no logo)
r(26, 11, 50, 13, "#1a1814")
r(26, 11, 50, 1, "#c4b070")
# three columns
for i, (x, cap) in enumerate(((28, "#7ec8c0"), (43, "#d4a574"), (58, "#8fbf90"))):
    r(x, 13, 13, 10, "#221c18")
    r(x, 13, 13, 1, cap)
    r(x + 1, 15, 11, 2, cap, ["glow", "glow2", "glow3"][i])
    r(x + 1, 18, 11, 2, "#3a3028")
    r(x + 1, 21, 8, 1, "#5a4a38", "led")
# small lamp
r(80, 12, 3, 1, "#d4a574", "led2")
r(81, 13, 1, 5, "#3a3020")
r(79, 18, 5, 5, "#2a2018")
r(80, 19, 3, 3, "#4a3828")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c6d4c8">workshop board</text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "\n".join(out)
    + "</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-monday.svg"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "bytes", dest.stat().st_size)
