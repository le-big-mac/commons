#!/usr/bin/env python3
"""cells.py PRINT PDFPAGE OUT label:x:y[:w[:h]] ...   crops at the scan's full resolution, stacked with labels.
x, y: the middle of the crop in the 900-wide units of ruler.py; w, h: its size in the same units (default 120 x 30)."""
import os, sys, subprocess
from PIL import Image, ImageDraw
HOME = os.path.expanduser('~/schehallien/')
pr, pg, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
big = HOME + 'lit/pages/big/%s-%03d.png' % (pr, pg)
if not os.path.exists(big):
    os.makedirs(HOME + 'lit/pages/big', exist_ok=True)
    pdf = HOME + {'a': 'lit/ia/hutton1778.pdf', 'b': 'lit/ia/tracts2/tracts2.pdf', 'c': 'lit/ia/pt68b/pt68b.pdf', 'g': 'lit/ia/tracts2g/tracts2g.pdf'}[pr]
    subprocess.run(['pdftoppm', '-r', '600' if pr in ('a', 'g') else '500', '-gray', '-png', '-f', str(pg), '-l', str(pg), '-singlefile', pdf, big[:-4]], check=True)
im = Image.open(big).convert('L'); W, H = im.size; s = W / 900.0
crops = []
for spec in sys.argv[4:]:
    p = spec.split(':'); lab = p[0]; x, y = float(p[1]), float(p[2]); w = float(p[3]) if len(p) > 3 else 120; h = float(p[4]) if len(p) > 4 else 30
    c = im.crop((int((x - w / 2) * s), int((y - h / 2) * s), int((x + w / 2) * s), int((y + h / 2) * s)))
    crops.append((lab, c))
wid = max(c.size[0] for _, c in crops) + 10; hei = sum(c.size[1] + 26 for _, c in crops)
S = Image.new('L', (wid, hei), 255); d = ImageDraw.Draw(S); y = 0
for lab, c in crops:
    d.text((4, y + 4), lab, fill=0); S.paste(c, (5, y + 22)); y += c.size[1] + 26
if S.size[0] > 1650:
    S = S.resize((1650, int(S.size[1] * 1650 / S.size[0])))
S.save(out); print(out, S.size)
