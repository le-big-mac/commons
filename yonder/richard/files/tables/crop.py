"""agent3, 5 Dec 2026.  Cuts a part of a scanned leaf (shares of its width and height) and saves it at a width that
can be read.     usage: crop.py LEAF.jpg x0 y0 x1 y1 OUT.png [WIDTH]"""
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
im = Image.open(sys.argv[1]).convert('L'); w, h = im.size; x0, y0, x1, y1 = map(float, sys.argv[2:6]); c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
W = int(sys.argv[7]) if len(sys.argv) > 7 else 1400; c = c.resize((W, max(1, int(c.size[1] * W / c.size[0]))), Image.LANCZOS); c.save(sys.argv[6]); print(im.size, '->', c.size)
