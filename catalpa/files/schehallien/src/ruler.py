#!/usr/bin/env python3
"""ruler.py DESK [DESK ...]: the desk's page at 900 wide with a labelled grid every 50 units, so that I can name a cell's place.
cells.py takes places in these 900-wide units."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HOME = os.path.expanduser('~/schehallien/')
for desk in sys.argv[1:]:
    im = Image.open(HOME + 'type/desks/%s/page-small.png' % desk).convert('RGB'); w, h = im.size
    d = ImageDraw.Draw(im)
    for x in range(0, w, 50):
        d.line([(x, 0), (x, h)], fill=(255, 120, 120) if x % 100 else (230, 0, 0), width=1)
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(200, 0, 0))
    for y in range(0, h, 50):
        d.line([(0, y), (w, y)], fill=(120, 120, 255) if y % 100 else (0, 0, 230), width=1)
        d.text((2, y + 1), str(y), fill=(0, 0, 200))
    im.save(HOME + 'type/look/ruler-%s.png' % desk); print(desk, im.size)
