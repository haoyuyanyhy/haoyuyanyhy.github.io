"""Crop the original photo into the 4:5 portrait used on the home page.

Usage (from the site folder):
    python tools/make_portrait.py [left top width]

The height is always width * 5/4.
Reads  assets/img/portrait-original.jpg  (kept out of git by .gitignore)
Writes assets/img/portrait.jpg           (560x700, no EXIF, so no GPS location)
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

site = Path(__file__).resolve().parent.parent
src = site / "assets" / "img" / "portrait-original.jpg"
dst = site / "assets" / "img" / "portrait.jpg"

img = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
w, h = img.size

if len(sys.argv) == 4:
    left, top, width = (int(v) for v in sys.argv[1:])
else:
    # Default for the current photo (1706x1279): head and shoulders, the
    # mountain ridge and a band of sky above. Scaled if the photo is resized.
    s = w / 1706
    left, top, width = int(270 * s), int(150 * s), int(760 * s)

height = round(width * 5 / 4)
box = (left, top, min(left + width, w), min(top + height, h))
out = img.crop(box).resize((560, 700), Image.LANCZOS)
out.save(dst, "JPEG", quality=86, optimize=True, progressive=True)  # no exif= → metadata dropped
print(f"source {w}x{h}, crop {box} -> {dst.name} 560x700")
