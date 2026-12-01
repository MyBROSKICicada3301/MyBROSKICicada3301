#!/usr/bin/env python3
"""Every pixel-art scene in the README, as sprite sheets.

Each scene is a dict: size in art pixels, a frame count, a draw function
returning one frame, and the labels drawn over it. make_sheet packs the
frames into one PNG; art/wrap.py turns each sheet into a standalone SVG.

Labels are SVG <text>, never baked into the pixels, so they stay sharp at
any width. Each scene's left third is kept clear for its label.

All art here is original. Nothing depicts a character, ship, droid or
prop from someone else's franchise.
"""

import math
import os
import random

from PIL import Image, ImageDraw

from generate_sheet import C, W as BW, H as BH, FRAMES as BF, COLS as BC
from generate_sheet import draw_frame as draw_banner

P = dict(C)
P.update({
    "ground":     (122, 62, 44),
    "ground_dk":  (86, 42, 30),
    "ground_lt":  (150, 82, 58),
    "hull":       (139, 148, 158),
    "hull_dark":  (88, 96, 105),
    "hull_lit":   (190, 197, 204),
    "glass":      (56, 139, 253),
    "ring":       (139, 110, 180),
    "planet":     (88, 66, 140),
    "planet_lit": (124, 98, 180),
    "ion":        (88, 166, 255),
    "node":       (33, 38, 45),
    "node_on":    (63, 185, 80),
    "edge":       (28, 52, 38),
    "edge_on":    (86, 211, 100),
    "crt":        (6, 22, 14),
    "crt_text":   (46, 160, 67),
    "crt_hi":     (126, 231, 135),
    "scan":       (16, 46, 28),
    "night":      (10, 13, 19),
})

SW, SH, SF, SC = 416, 44, 16, 4     # strip width, height, frames, columns
MONO = "ui-monospace,SFMono-Regular,Menlo,monospace"


def box(d, x0, y0, x1, y1, fill):
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=fill)


def heading(text, x=16, y=27, size=13, fill="#E6EDF3"):
    return dict(text=text, x=x, y=y, size=size, weight=700,
                fill=fill, spacing=1.4)


# --------------------------------------------------------------- rover
random.seed(19)
_ROCKS = [(random.randint(0, SW - 1), random.randint(34, 41),
           random.randint(1, 3)) for _ in range(44)]
_SKY = [(random.randint(0, SW - 1), random.randint(2, 24)) for _ in range(30)]


def draw_rover(f):
    """A six-wheeled rover on rocky ground, dish antenna pinging home."""
    img = Image.new("RGB", (SW, SH), P["night"])
    d = ImageDraw.Draw(img)
    for i, (sx, sy) in enumerate(_SKY):
        if (f + i) % 16 > 4 or i % 2 == 0:
            d.point((sx, sy), fill=P["star"] if i % 4 else P["star_dim"])

    box(d, 0, 32, SW, SH, P["ground_dk"])
    box(d, 0, 32, SW, 34, P["ground"])
    shift = (f * 2) % SW
    for rx, ry, rr in _ROCKS:
        x = (rx - shift) % SW
        box(d, x, ry, x + rr, ry + 1, P["ground_lt"] if rr > 2 else P["ground"])

    bx, by = 236, 16
    box(d, bx, by, bx + 62, by + 12, P["hull_dark"])
    box(d, bx, by, bx + 62, by + 3, P["hull"])
    box(d, bx + 6, by + 5, bx + 18, by + 9, P["glass"])
    box(d, bx + 22, by + 5, bx + 56, by + 9, P["pcb"])
    for wx in (bx + 3, bx + 26, bx + 49):
        box(d, wx, by + 12, wx + 10, by + 15, P["hull"])
        d.point((wx + 2 + ((f // 2 + wx) % 3) * 3, by + 13), fill=P["hull_dark"])

    mx = bx + 58
    box(d, mx, by - 10, mx + 2, by, P["hull"])
    box(d, mx - 4, by - 14, mx + 6, by - 10, P["hull_lit"])
    for ring in range(3):
        t = (f - ring * 5) % SF
        if t < 8:
            r = 3 + t * 2
            d.arc([mx + 1 - r, by - 12 - r, mx + 1 + r, by - 12 + r],
                  250, 290, fill=P["node_on"] if t < 4 else P["edge_on"])
    return img


# --------------------------------------------------------------- space
random.seed(5)
_FAR = [(random.randint(0, SW - 1), random.randint(0, SH - 1)) for _ in range(44)]
_NEAR = [(random.randint(0, SW - 1), random.randint(0, SH - 1)) for _ in range(16)]


def draw_space(f):
    """Deep space: a ringed world, drifting stars, a small survey craft."""
    img = Image.new("RGB", (SW, SH), (6, 9, 16))
    d = ImageDraw.Draw(img)
    for sx, sy in _FAR:
        d.point(((sx - f) % SW, sy), fill=P["star_dim"])
    for i, (sx, sy) in enumerate(_NEAR):
        d.point(((sx - f * 2) % SW, sy),
                fill=P["star"] if (f + i) % 8 else P["star_dim"])

    px, py, pr = 356, 22, 14
    for rw, rh in ((25, 7), (20, 5)):                # rings passing behind
        d.ellipse([px - rw, py - rh, px + rw, py + rh], outline=P["ring"])
    d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=P["planet"])
    d.ellipse([px - pr, py - pr, px + pr - 8, py + pr - 6], fill=P["planet_lit"])
    for rw, rh in ((25, 7), (20, 5)):                # and crossing in front
        d.arc([px - rw, py - rh, px + rw, py + rh], 0, 180, fill=P["ring"])

    sx0 = 232 + int(math.sin(f / SF * math.tau) * 10)
    sy0 = 19
    box(d, sx0, sy0, sx0 + 26, sy0 + 6, P["hull_dark"])
    box(d, sx0 + 4, sy0, sx0 + 22, sy0 + 2, P["hull"])
    box(d, sx0 + 18, sy0 + 1, sx0 + 24, sy0 + 4, P["glass"])
    box(d, sx0 + 2, sy0 - 4, sx0 + 12, sy0, P["hull_dark"])
    box(d, sx0 + 2, sy0 + 6, sx0 + 12, sy0 + 10, P["hull_dark"])
    flame = 3 + (f % 4)
    box(d, sx0 - flame, sy0 + 2, sx0, sy0 + 4, P["ion"])
    box(d, sx0 - flame // 2, sy0 + 2, sx0, sy0 + 4, P["star"])
    return img


# -------------------------------------------------------------- neural
_LAYERS = [(192, 3), (262, 4), (332, 4), (392, 2)]


def _nodes(layer):
    x, count = layer
    gap = SH // (count + 1)
    return [(x, gap * (i + 1)) for i in range(count)]


def draw_neural(f):
    """A small network with one pulse of activation crossing it."""
    img = Image.new("RGB", (SW, SH), P["night"])
    d = ImageDraw.Draw(img)
    cols = [_nodes(l) for l in _LAYERS]
    front = (f / SF) * (len(cols) + 1) - 1

    for li in range(len(cols) - 1):
        lit = front > li
        for i, (x0, y0) in enumerate(cols[li]):
            for j, (x1, y1) in enumerate(cols[li + 1]):
                if (i + j) % 2:                      # thin it out to stay legible
                    continue
                d.line([x0, y0, x1, y1],
                       fill=P["edge_on"] if lit else P["edge"])
    for li, layer in enumerate(cols):
        for (x, y) in layer:
            on = front >= li - 0.3
            box(d, x - 3, y - 3, x + 4, y + 4, P["node_on"] if on else P["node"])
            if on:
                d.point((x - 1, y - 1), fill=P["trace_hot"])
    return img


# ------------------------------------------------------------ terminal
def draw_terminal(f):
    """A CRT whose screen holds the section name, cursor blinking."""
    img = Image.new("RGB", (SW, SH), P["night"])
    d = ImageDraw.Draw(img)
    box(d, 4, 2, SW - 4, SH - 2, P["bezel"])
    box(d, 4, 2, SW - 4, 4, P["bezel_hi"])
    box(d, 10, 6, SW - 10, SH - 6, P["crt"])
    if f % 4 < 2:
        box(d, 232, 18, 240, 28, P["crt_hi"])        # cursor after the label
    box(d, SW - 14, SH - 5, SW - 11, SH - 3,         # power lamp on the bezel
        P["node_on"] if f % SF < 12 else P["led_off"])
    scan = 7 + (f * 2) % (SH - 14)
    box(d, 10, scan, SW - 10, scan + 1, P["scan"])
    return img


# ----------------------------------------------------------------- all
ALL = [
    dict(name="banner", w=BW, h=BH, frames=BF, cols=BC, draw=draw_banner,
         ms=BF * 90,
         labels=[dict(text="SHISHIR S. NAMBIAR", x=24, y=36, size=21,
                      weight=700, fill="#E6EDF3", spacing=1.5),
                 dict(text="embedded · edge AI · backends", x=25,
                      y=52, size=9, weight=400, fill="#8B949E", spacing=0.8)],
         alt="A night workbench in pixel art: an oscilloscope scrolls a green "
             "waveform, a sensor board blinks its status LEDs, steam lifts "
             "off a red mug and stars twinkle through the window"),
    dict(name="rover", w=SW, h=SH, frames=SF, cols=SC, draw=draw_rover,
         ms=SF * 110, labels=[heading("MISSIONS LOGGED")],
         alt="Section heading, Missions logged, over pixel art of a "
             "six-wheeled rover crossing rocky ground under a starfield, its "
             "dish antenna sending out a pulse"),
    dict(name="space", w=SW, h=SH, frames=SF, cols=SC, draw=draw_space,
         ms=SF * 110, labels=[heading("CAMPAIGNS")],
         alt="Section heading, Campaigns, over pixel art of a small survey "
             "craft drifting past a ringed planet through moving stars"),
    dict(name="neural", w=SW, h=SH, frames=SF, cols=SC, draw=draw_neural,
         ms=SF * 110, labels=[heading("INFINITY STONES")],
         alt="Section heading, Infinity Stones, over pixel art of a "
             "four-layer neural network with a pulse crossing it"),
    dict(name="terminal", w=SW, h=SH, frames=SF, cols=SC, draw=draw_terminal,
         ms=SF * 110,
         labels=[heading("> IMPERIAL RECORDS", x=24, y=28, fill="#7EE787")],
         alt="Section heading, Imperial Records, shown as output on a pixel "
             "art CRT terminal with a blinking cursor and a drifting "
             "scanline"),
]


def make_sheet(spec):
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
    os.makedirs(out_dir, exist_ok=True)
    rows = -(-spec["frames"] // spec["cols"])
    sheet = Image.new("RGB", (spec["w"] * spec["cols"], spec["h"] * rows))
    for f in range(spec["frames"]):
        sheet.paste(spec["draw"](f),
                    ((f % spec["cols"]) * spec["w"],
                     (f // spec["cols"]) * spec["h"]))
    path = os.path.join(out_dir, f"{spec['name']}.png")
    sheet.save(path, optimize=True)
    return path, sheet


if __name__ == "__main__":
    for s in ALL:
        p, sh = make_sheet(s)
        print(f"{p}  {sh.size[0]}x{sh.size[1]}  {os.path.getsize(p):,} bytes")


# ----------------------------------------------------------------- dies
# Six silicon dies, coloured from Shishir's own stack, waking in sequence.
_DIES = [
    ("C",          (101, 154, 210)),
    ("Python",     (255, 212, 59)),
    ("Java",       (237, 139, 0)),
    ("Vue",        (65, 184, 131)),
    ("Figma",      (162, 89, 255)),
    ("Signature",  (226, 49, 64)),
]
_DIE_X0, _DIE_W, _DIE_GAP = 180, 24, 10


def _dim(rgb, k=0.22):
    return tuple(int(c * k) for c in rgb)


def draw_dies(f):
    """A power rail waking six dies left to right, one per frame pair."""
    img = Image.new("RGB", (SW, SH), P["night"])
    d = ImageDraw.Draw(img)
    front = (f / SF) * (len(_DIES) + 1) - 0.5

    rail_x1 = _DIE_X0 + len(_DIES) * _DIE_W + (len(_DIES) - 1) * _DIE_GAP
    box(d, 170, 20, rail_x1 + 8, 26, P["pcb_dark"])          # board
    box(d, 170, 20, rail_x1 + 8, 21, P["pcb"])

    for i, (_, col) in enumerate(_DIES):
        dx = _DIE_X0 + i * (_DIE_W + _DIE_GAP)
        on = front >= i
        if i:                                                # trace in
            tx = dx - _DIE_GAP
            box(d, tx, 22, dx, 24,
                P["edge_on"] if front >= i - 0.5 else P["edge"])
        box(d, dx, 13, dx + _DIE_W, 33, P["bezel"])          # package
        box(d, dx, 13, dx + _DIE_W, 15, P["bezel_hi"])
        for pin in range(dx + 3, dx + _DIE_W - 2, 4):        # legs
            box(d, pin, 10, pin + 2, 13, P["pin"])
            box(d, pin, 33, pin + 2, 36, P["pin"])
        face = col if on else _dim(col)
        box(d, dx + 5, 18, dx + _DIE_W - 5, 29, face)        # the die itself
        if on:
            box(d, dx + 6, 19, dx + 9, 21, tuple(min(255, c + 60) for c in col))
            for g in range(1, 3):                            # glow onto board
                d.point((dx + _DIE_W // 2, 33 + g), fill=_dim(col, 0.5 / g))
    return img


ALL = [s for s in ALL if s["name"] != "neural"] + [
    dict(name="dies", w=SW, h=SH, frames=SF, cols=SC, draw=draw_dies,
         ms=SF * 110, labels=[heading("INFINITY STONES")],
         alt="Section heading, Infinity Stones, over pixel art of six "
             "silicon chip dies on a circuit board, each a different colour, "
             "lighting up one after another along a copper trace"),
]
