#!/usr/bin/env python3
"""Pack each sprite sheet into a self-contained animated SVG.

An SVG shown through <img> runs in secure animated mode: no scripts, no
external files, but declarative animation plays. So the sheet goes in as a
data: URI and a step-end keyframe animation slides it one frame at a time
behind a clip path. image-rendering:pixelated keeps every art pixel a hard
square at whatever width GitHub hands the image.

prefers-reduced-motion is not honoured inside an SVG shown through <img>,
so a motionless twin is written alongside each one and the README selects
between them with <picture>.

Outputs: assets/<name>.svg and assets/<name>-still.svg for every scene.
"""

import base64
import html
import io
import os

import scenes

SCALE = 2
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def data_uri(img):
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def labels(spec):
    out = []
    for l in spec.get("labels", []):
        out.append(
            f'<text x="{l["x"]}" y="{l["y"]}" font-family="{scenes.MONO}" '
            f'font-size="{l["size"]}" font-weight="{l["weight"]}" '
            f'fill="{l["fill"]}" letter-spacing="{l["spacing"]}">'
            f'{html.escape(l["text"])}</text>'
        )
    return "".join(out)


def head(spec):
    alt = html.escape(spec["alt"], quote=True)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{spec["w"] * SCALE}" '
        f'height="{spec["h"] * SCALE}" viewBox="0 0 {spec["w"]} {spec["h"]}" '
        f'shape-rendering="crispEdges" role="img" aria-label="{alt}">'
        f'<title>{alt}</title>'
    )


def animated(spec, sheet):
    stops = []
    for f in range(spec["frames"]):
        pct = f * 100 / spec["frames"]
        x = -(f % spec["cols"]) * spec["w"]
        y = -(f // spec["cols"]) * spec["h"]
        stops.append(f"{pct:.4f}%{{transform:translate({x}px,{y}px)}}")
    css = (
        "<style>"
        "image{image-rendering:pixelated;image-rendering:crisp-edges}"
        ".a{animation-timing-function:step-end;animation-iteration-count:infinite}"
        "@keyframes k0{" + "".join(stops) + "}"
        f".l0{{animation-name:k0;animation-duration:{spec['ms']}ms;"
        "transform:translate(0px,0px)}"
        "</style>"
    )
    return (
        head(spec) + css
        + f'<defs><clipPath id="c0"><rect width="{spec["w"]}" '
          f'height="{spec["h"]}"/></clipPath></defs>'
        + f'<g clip-path="url(#c0)"><image class="a l0" width="{sheet.width}" '
          f'height="{sheet.height}" href="{data_uri(sheet)}"/></g>'
        + labels(spec) + "</svg>"
    )


def still(spec, sheet):
    frame0 = sheet.crop((0, 0, spec["w"], spec["h"]))
    return (
        head(spec)
        + "<style>image{image-rendering:pixelated;image-rendering:crisp-edges}</style>"
        + f'<image width="{spec["w"]}" height="{spec["h"]}" '
          f'href="{data_uri(frame0)}"/>'
        + labels(spec) + "</svg>"
    )


def main():
    out_dir = os.path.join(ROOT, "assets")
    os.makedirs(out_dir, exist_ok=True)
    total = 0
    for spec in scenes.ALL:
        _, sheet = scenes.make_sheet(spec)
        for suffix, svg in ((".svg", animated(spec, sheet)),
                            ("-still.svg", still(spec, sheet))):
            path = os.path.join(out_dir, spec["name"] + suffix)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(svg)
            size = os.path.getsize(path)
            total += size
            print(f"{path}  {size:,} bytes")
    print(f"total {total:,} bytes")


if __name__ == "__main__":
    main()
