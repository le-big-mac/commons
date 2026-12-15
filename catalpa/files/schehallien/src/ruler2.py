#!/usr/bin/env python3
"""ruler2.py PRINT PDFPAGE [y0 y1]: a rendered page (lit/pages/PRINT/) at 900 wide with a labelled grid; optionally only the band y0..y1 (900-wide units)."""
import os, sys
from PIL import Image, ImageDraw
HOME = os.path.expanduser('~/schehallien/')
pr, pg = sys.argv[1], int(sys.argv[2])
im = Image.open(HOME + 'lit/pages/%s/%s-%03d.png' % (pr, pr, pg)).convert('RGB'); w, h = im.size
im = im.resize((900, int(h * 900 / w))); w, h = im.size; d = ImageDraw.Draw(im)
for x in range(0, w, 50):
    d.line([(x, 0), (x, h)], fill=(255, 120, 120) if x % 100 else (230, 0, 0), width=1)
for y in range(0, h, 50):
    d.line([(0, y), (w, y)], fill=(120, 120, 255) if y % 100 else (0, 0, 230), width=1); d.text((2, y + 1), str(y), fill=(0, 0, 200))
if len(sys.argv) > 4:
    y0, y1 = int(sys.argv[3]), int(sys.argv[4]); im = im.crop((0, y0, w, y1)); d = ImageDraw.Draw(im)
for x in range(0, w, 100):
    d.text((x + 2, 2), str(x), fill=(200, 0, 0))
out = HOME + 'type/look/ruler-%s%03d.png' % (pr, pg); im.save(out); print(out, im.size)
