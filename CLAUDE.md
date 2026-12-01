# CLAUDE.md

GitHub profile README for MyBROSKICicada3301. The repo name matches the
username, which is what makes GitHub show `README.md` on the profile page.

## Layout

- `README.md` — the profile page itself.
- `art/generate_sheet.py` — the 416x146 banner scene (workbench, scope,
  sensor board, mug, window) across 24 frames.
- `art/scenes.py` — the four 416x44 section strips (rover, space, dies,
  terminal) and `ALL`, the registry every scene is read from.
- `art/wrap.py` — packs each sheet into a standalone SVG.
- `art/build.sh` — one-command rebuild.
- `assets/<name>.svg` and `assets/<name>-still.svg` — the published art.
- `art/build/` — generated sheets, gitignored.

## Rebuilding

Needs Python 3.11+ with Pillow.

```
bash art/build.sh          # macOS, Linux, WSL, Git Bash
cd art; python wrap.py     # PowerShell — build.sh is bash
```

`wrap.py` regenerates every sheet and both SVGs for every scene in
`scenes.ALL`. Edit a draw function, rerun it, commit the SVGs.

## How the animation works

Each SVG embeds its PNG sprite sheet as a `data:` URI and steps through it
with `step-end` `@keyframes` behind a `clipPath`, with
`image-rendering: pixelated` and a `viewBox` in art pixels. GitHub can
scale it to any column width and every pixel stays a hard square.

An SVG loaded through `<img>` runs in secure animated mode: no scripts, no
external files, but declarative animation plays. This was verified in
headless Chrome by screenshotting the same SVG at several virtual times and
diffing the frames.

**Do not convert this to GIF.** Some tooling claims CSS animation freezes
on the first frame in a README and renders to GIF instead. That claim is
wrong, and GIF is what blurs when GitHub scales the image.

Conventions that keep it working:

- Everything inline. An `<img>`-loaded SVG cannot fetch other files.
- `prefers-reduced-motion` does not reach inside the SVG, so every scene
  ships a motionless twin and `README.md` picks between them with
  `<picture>`.
- Frame 0 is what visitors see first. Keep it worth seeing.
- Section names are SVG `<text>`, never baked into the pixels, so they stay
  sharp. Each strip keeps its left third clear for its label.
- Describe the scene in the `<img>` alt text; screen readers get that.

## Art rules

All art here is original and drawn in code. Nothing depicts a character,
ship, droid, prop or logo from another franchise. The section names
(Missions logged, Campaigns, Infinity Stones, Imperial Records) and the
closing line are the author's own writing and stay. The Infinity Stones
slot is six silicon dies coloured from the author's own stack, chosen
deliberately so it is not the Marvel props. Keep it that way.

## Prose

Short. The long-form detail lives in the collapsed "The longer version"
block rather than above the fold. Avoid the em dash as a default connector
between a name and its description; these bullets use a colon.

## Loose ends

- `ascii-portrait.png` is in the repo but nothing references it.
- The streak-stats card uses custom colours that have never been seen
  rendered. Worth checking against the strips on the live profile.
