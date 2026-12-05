#!/usr/bin/env python3
"""Make the small story and part covers this site loads, from the full-size ones in ../lucu/ai.

Only pictures are copied. The book text is not (it stays out of this public repo).
Run from anywhere:  python3 tools/make_images.py   (needs Pillow)
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
SRC = HERE.parent / "lucu" / "ai"
WIDTH = 560          # px; the page shows covers at about 300 px, so this stays sharp on retina
QUALITY = 76

JOBS = [
    (SRC / "story-cover" / "web", HERE / "ai" / "story-cover" / "web", "[0-9]*.jpg"),
    (SRC / "section-cover" / "web", HERE / "ai" / "section-cover" / "web", "s[0-9]*.jpg"),
]

total_in = total_out = n = 0
for src, dst, pattern in JOBS:
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob(pattern)):
        im = Image.open(f).convert("RGB")
        h = round(im.height * WIDTH / im.width)
        im = im.resize((WIDTH, h), Image.LANCZOS)
        out = dst / f.name
        im.save(out, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        total_in += f.stat().st_size
        total_out += out.stat().st_size
        n += 1

print(f"{n} pictures: {total_in/1e6:.1f} MB -> {total_out/1e6:.1f} MB")
