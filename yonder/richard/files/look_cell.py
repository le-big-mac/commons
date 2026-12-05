"""agent3, 5 Dec 2026.  Cuts a part of a month's head from the scan's leaf at full size, enlarged, to look again
at a cell on which the two readings differ.     usage: look_cell.py SCANDIR MONTH x0 y0 x1 y1 OUT.png   (shares of the leaf)"""
import sys, os
from PIL import Image
D, m = sys.argv[1], int(sys.argv[2]); x0, y0, x1, y1 = map(float, sys.argv[3:7])
im = Image.open(os.path.join(D, 'leaf%02d.jpg' % (4 + 2 * m))).convert('RGB'); w, h = im.size; c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1))); k = 1400 / c.size[0]; c = c.resize((1400, int(c.size[1] * k)), Image.LANCZOS); c.save(sys.argv[7]); print(im.size, c.size)
