"""cut-print.py LEAF.jpg PAGE-WIDTH PAGE-HEIGHT LEFT TOP RIGHT BOTTOM OUT.png [WIDTH] -- cut a box out of a leaf's picture; the box is given in
the units of the Archive's search inside the scan (its page_width by page_height), and the cut is brought to WIDTH pixels across (650)."""
import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = 500_000_000
f, PW, PH, L, T, R, B, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7]), sys.argv[8]
W = int(sys.argv[9]) if len(sys.argv) > 9 else 650
im = Image.open(f).convert('L'); w, h = im.size; sx, sy = w / PW, h / PH
c = im.crop((int(L * sx), int(T * sy), int(R * sx), int(B * sy))); k = W / c.size[0]; c = c.resize((W, int(c.size[1] * k)), Image.LANCZOS)
c.save(out, optimize=True); print(out, c.size, 'from a leaf of', (w, h))
