#!/usr/bin/env python3
"""Draw the profile banner as a pixel-art sprite sheet.

Scene: a night bench. An oscilloscope scrolls a waveform, a sensor board
blinks its status LEDs, steam lifts off a mug, and stars twinkle through
the window. Every frame is one cell of a single PNG sheet; art/wrap.py
turns that sheet into the animated SVG the README embeds.

Output: art/build/sheet.png
"""

import math
import os
import random

from PIL import Image, ImageDraw

W, H = 416, 146          # one frame, in art pixels
FRAMES = 24
COLS, ROWS = 6, 4

C = {
    "wall":       (13, 17, 23),
    "wall_lit":   (22, 27, 34),
    "sky":        (7, 11, 20),
    "frame":      (48, 54, 61),
    "frame_lit":  (72, 79, 88),
    "star":       (230, 237, 243),
    "star_dim":   (110, 118, 129),
    "desk":       (74, 54, 39),
    "desk_edge":  (92, 68, 49),
    "desk_front": (46, 32, 25),
    "bezel":      (33, 38, 45),
    "bezel_hi":   (55, 62, 70),
    "screen":     (5, 20, 12),
    "grid":       (14, 42, 25),
    "trace":      (63, 185, 80),
    "trace_hot":  (150, 240, 160),
    "pcb":        (20, 83, 45),
    "pcb_dark":   (11, 46, 26),
    "pin":        (210, 153, 34),
    "led_off":    (28, 45, 34),
    "led_g":      (63, 185, 80),
    "led_a":      (210, 153, 34),
    "led_r":      (248, 81, 73),
    "mug":        (226, 49, 64),
    "mug_dark":   (160, 32, 44),
    "steam":      (88, 100, 112),
    "steam_hi":   (130, 143, 156),
}

# Window
WX0, WY0, WX1, WY1 = 312, 14, 404, 86
# Desk
DESK_TOP = 124
DESK_EDGE = 132
# Scope
SX0, SY0, SX1, SY1 = 24, 66, 150, 124
SCR = (SX0 + 6, SY0 + 6, SX1 - 6, SY1 - 8)
# Board
BX0, BY0, BX1, BY1 = 162, 104, 268, 124
# Mug
MX0, MY0, MX1, MY1 = 280, 102, 306, 124

random.seed(7)
STARS = [(random.randint(WX0 + 4, WX1 - 5), random.randint(WY0 + 4, WY1 - 5),
          random.randint(0, 5)) for _ in range(22)]


def box(d, x0, y0, x1, y1, fill):
    d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=fill)


BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
GLOW_TONES = [C["wall"], C["wall_lit"], (30, 36, 45)]
GLOW_CX, GLOW_CY, GLOW_R = 87, 95, 190


def glow(img):
    """Dithered falloff from the scope across the back wall."""
    px = img.load()
    for y in range(DESK_TOP):
        for x in range(W):
            dist = math.hypot(x - GLOW_CX, (y - GLOW_CY) * 1.35)
            t = max(0.0, 1.0 - dist / GLOW_R) * 2.0
            lo = int(t)
            frac = t - lo
            if lo >= len(GLOW_TONES) - 1:
                px[x, y] = GLOW_TONES[-1]
                continue
            hi = GLOW_TONES[lo + 1] if frac * 16 > BAYER[y % 4][x % 4] else None
            px[x, y] = hi if hi else GLOW_TONES[lo]


def draw_frame(f):
    img = Image.new("RGB", (W, H), C["wall"])
    d = ImageDraw.Draw(img)

    # Light from the scope spills onto the wall. Three flat tones with an
    # ordered dither between them, so it stays pixel art instead of a ramp.
    glow(img)

    # ---- window ----------------------------------------------------
    box(d, WX0, WY0, WX1, WY1, C["sky"])
    for i, (sx, sy, phase) in enumerate(STARS):
        cycle = (f + phase * 4) % 24
        if cycle < 3:
            col = C["star"]
        elif cycle < 7:
            col = C["star_dim"]
        else:
            col = C["star"] if i % 3 == 0 else C["star_dim"]
        d.point((sx, sy), fill=col)
    for t in range(2):
        d.rectangle([WX0 - 2 + t, WY0 - 2 + t, WX1 + 1 - t, WY1 + 1 - t],
                    outline=C["frame"] if t else C["frame_lit"])
    box(d, (WX0 + WX1) // 2 - 1, WY0, (WX0 + WX1) // 2 + 1, WY1, C["frame"])
    box(d, WX0, (WY0 + WY1) // 2 - 1, WX1, (WY0 + WY1) // 2 + 1, C["frame"])

    # ---- desk ------------------------------------------------------
    box(d, 0, DESK_TOP, W, DESK_EDGE, C["desk"])
    box(d, 0, DESK_TOP, W, DESK_TOP + 2, C["desk_edge"])
    box(d, 0, DESK_EDGE, W, H, C["desk_front"])

    # ---- oscilloscope ----------------------------------------------
    box(d, SX0, SY0, SX1, SY1, C["bezel"])
    box(d, SX0, SY0, SX1, SY0 + 2, C["bezel_hi"])
    box(d, *SCR, C["screen"])
    sx0, sy0, sx1, sy1 = SCR
    for gx in range(sx0 + 8, sx1, 16):
        box(d, gx, sy0, gx + 1, sy1, C["grid"])
    for gy in range(sy0 + 8, sy1, 10):
        box(d, sx0, gy, sx1, gy + 1, C["grid"])
    mid = (sy0 + sy1) // 2
    amp = (sy1 - sy0) / 2 - 3
    phase = (f / FRAMES) * math.tau
    for px in range(sx0, sx1):
        u = (px - sx0) * 0.11
        v = math.sin(u + phase) * 0.72 + math.sin(u * 2.3 - phase * 1.5) * 0.28
        py = int(mid - v * amp)
        py = max(sy0, min(sy1 - 2, py))
        d.point((px, py), fill=C["trace_hot"])
        d.point((px, py + 1), fill=C["trace"])
    # little power lamp on the bezel
    d.point((SX1 - 6, SY1 - 5), fill=C["led_g"] if f % 24 < 18 else C["led_off"])

    # ---- sensor board ----------------------------------------------
    box(d, BX0, BY0, BX1, BY1, C["pcb"])
    box(d, BX0, BY0, BX1, BY0 + 2, (26, 102, 56))
    for tx in range(BX0 + 6, BX1 - 4, 9):          # copper traces
        box(d, tx, BY0 + 6, tx + 1, BY1 - 3, C["pcb_dark"])
    box(d, BX0 + 46, BY0 + 5, BX0 + 74, BY0 + 16, C["pcb_dark"])   # the MCU
    for pin in range(BX0 + 48, BX0 + 74, 4):
        d.point((pin, BY0 + 4), fill=C["pin"])
        d.point((pin, BY0 + 16), fill=C["pin"])
    leds = [
        (BX0 + 10, C["led_g"], f % 6 < 3),
        (BX0 + 20, C["led_a"], f % 8 < 2),
        (BX0 + 30, C["led_r"], f % 12 < 7),
    ]
    for lx, col, on in leds:
        box(d, lx, BY0 + 7, lx + 4, BY0 + 11, col if on else C["led_off"])

    # ---- mug and steam ---------------------------------------------
    box(d, MX0, MY0, MX1, MY1, C["mug"])
    box(d, MX0, MY0, MX1, MY0 + 3, C["mug_dark"])
    box(d, MX1, MY0 + 6, MX1 + 5, MY0 + 8, C["mug"])
    box(d, MX1 + 3, MY0 + 8, MX1 + 5, MY0 + 15, C["mug"])
    box(d, MX1, MY0 + 15, MX1 + 5, MY0 + 17, C["mug"])
    for i in range(3):
        t = (f + i * 8) % 24
        sy = MY0 - 3 - t
        if sy < MY0 - 26:
            continue
        drift = int(math.sin(t * 0.4 + i) * 3)
        cx = MX0 + 7 + i * 6 + drift
        col = C["steam_hi"] if t < 10 else C["steam"]
        d.point((cx, sy), fill=col)
        if t < 16:
            d.point((cx + 1, sy + 1), fill=C["steam"])

    return img


def main():
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
    os.makedirs(out_dir, exist_ok=True)
    sheet = Image.new("RGB", (W * COLS, H * ROWS), C["wall"])
    for f in range(FRAMES):
        sheet.paste(draw_frame(f), ((f % COLS) * W, (f // COLS) * H))
    path = os.path.join(out_dir, "sheet.png")
    sheet.save(path, optimize=True)
    print(f"{path}  {sheet.size[0]}x{sheet.size[1]}  "
          f"{os.path.getsize(path):,} bytes  {FRAMES} frames")


if __name__ == "__main__":
    main()
