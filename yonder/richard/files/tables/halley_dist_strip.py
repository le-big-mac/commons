"""agent3, 5 Dec 2026.  From leaves of Halley's "Logarithmi distantiarum ... a Sole": the head with the first rows,
and the last rows with the foot, one above the other.   usage: halley_dist_strip.py OUT.png LEAF.jpg [LEAF.jpg ...]"""
import sys
from PIL import Image
parts = []
for f in sys.argv[2:]:
    im = Image.open(f).convert('L'); w, h = im.size
    for y0, y1 in ((0.03, 0.29), (0.80, 0.955)):
        c = im.crop((int(w * 0.05), int(h * y0), int(w * 0.97), int(h * y1))); parts.append(c.resize((1400, int(c.size[1] * 1400 / c.size[0])), Image.LANCZOS))
o = Image.new('L', (1400, sum(p.size[1] for p in parts) + 8 * len(parts)), 255); y = 0
for p in parts: o.paste(p, (0, y)); y += p.size[1] + 8
o.save(sys.argv[1]); print(o.size)
