#!/usr/bin/env python3
"""Pack the sprite sheet into a self-contained animated SVG.

An SVG shown through <img> runs in secure animated mode: no scripts, no
external files, but declarative animation plays. So the sheet goes in as a
data: URI and a step-end keyframe animation slides it one frame at a time
behind a clip path. image-rendering:pixelated keeps every art pixel a hard
square at whatever width GitHub hands the image.

prefers-reduced-motion inside the SVG is not honoured when it is shown
through <img>, so a motionless twin is written alongside it and the README
selects between them with <picture>.

Outputs: assets/banner.svg, assets/banner-still.svg
"""

import base64
import io
import os

from PIL import Image

from generate_sheet import FRAMES, COLS, H, W

DURATION_MS = FRAMES * 90
SCALE = 2
ALT = ("A night workbench in pixel art: an oscilloscope scrolls a green "
       "waveform, a sensor board blinks its status LEDs, steam lifts off a "
       "red mug and stars twinkle through the window")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def data_uri(img):
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def labels():
    return (
        f'<text x="24" y="36" font-family="ui-monospace,SFMono-Regular,'
        f'Menlo,monospace" font-size="21" font-weight="700" fill="#E6EDF3" '
        f'letter-spacing="1.5">SHISHIR S. NAMBIAR</text>'
        f'<text x="25" y="52" font-family="ui-monospace,SFMono-Regular,'
        f'Menlo,monospace" font-size="9" fill="#8B949E" '
        f'letter-spacing="0.8">embedded &#183; edge AI &#183; backends</text>'
    )


def head():
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * SCALE}" '
        f'height="{H * SCALE}" viewBox="0 0 {W} {H}" '
        f'shape-rendering="crispEdges" role="img" aria-label="{ALT}">'
        f'<title>{ALT}</title>'
    )


def build_animated(sheet):
    stops = []
    for f in range(FRAMES):
        pct = f * 100 / FRAMES
        x, y = -(f % COLS) * W, -(f // COLS) * H
        stops.append(f"{pct:.4f}%{{transform:translate({x}px,{y}px)}}")
    css = (
        "<style>"
        "image{image-rendering:pixelated;image-rendering:crisp-edges}"
        ".a{animation-timing-function:step-end;animation-iteration-count:infinite}"
        "@keyframes k0{" + "".join(stops) + "}"
        f".l0{{animation-name:k0;animation-duration:{DURATION_MS}ms;"
        "transform:translate(0px,0px)}"
        "</style>"
    )
    return (
        head() + css
        + f'<defs><clipPath id="c0"><rect width="{W}" height="{H}"/></clipPath></defs>'
        + f'<g clip-path="url(#c0)"><image class="a l0" '
        + f'width="{sheet.width}" height="{sheet.height}" '
        + f'href="{data_uri(sheet)}"/></g>'
        + labels() + "</svg>"
    )


def build_still(sheet):
    frame0 = sheet.crop((0, 0, W, H))
    return (
        head()
        + "<style>image{image-rendering:pixelated;image-rendering:crisp-edges}</style>"
        + f'<image width="{W}" height="{H}" href="{data_uri(frame0)}"/>'
        + labels() + "</svg>"
    )


def main():
    sheet = Image.open(os.path.join(HERE, "build", "sheet.png"))
    out_dir = os.path.join(ROOT, "assets")
    os.makedirs(out_dir, exist_ok=True)
    for name, svg in (("banner.svg", build_animated(sheet)),
                      ("banner-still.svg", build_still(sheet))):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(f"{path}  {os.path.getsize(path):,} bytes")


if __name__ == "__main__":
    main()
