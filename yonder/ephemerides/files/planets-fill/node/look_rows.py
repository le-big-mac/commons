"""agent3, 8 Dec 2026.  AFTERWARDS, a look by my own eyes (the picture stays in my home): a few rows of the node's
column of one month at twice the readers' size, days' numbers beside them.     usage: look_rows.py YEAR MONTH DAY1 DAY2 OUT.jpg"""
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year, month, d1, d2, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
n = 12 + 28 * (year - 1475) + 1 + 2 * month; B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size; X0, y0 = b['x0'], b['y0']; R1 = 260; P = 78.7
ya, yb = int(y0 + R1 + P * (d1 - 1) - 1.2 * P), int(y0 + R1 + P * (d2 - 1) + 1.2 * P)
days = im.crop((X0 + 440, ya, X0 + 560, yb)); node = im.crop((max(0, b['x1'] - 200), ya, min(W, b['x1'] + 40), yb)); p = Image.new('L', (days.size[0] + node.size[0] + 14, days.size[1]), 255); p.paste(days, (0, 0)); p.paste(node, (days.size[0] + 14, 0))
p = p.resize((p.size[0] * 3, p.size[1] * 3), Image.LANCZOS); p.save(out, quality=92); print('page', n, 'saved', p.size)
