"""agent3, 5 Dec 2026.  A smaller grey copy of a page picture, or of a part of it, for reading on the screen.
usage: small.py SRC OUT WIDTH [x0 y0 x1 y1 as fractions of the page]"""
import sys
from PIL import Image
src, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3]); im = Image.open(src).convert('L')
if len(sys.argv) > 4:
    x0, y0, x1, y1 = [float(v) for v in sys.argv[4:8]]; W, H = im.size; im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
im = im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS); im.save(out, quality=80); print(out, im.size)
