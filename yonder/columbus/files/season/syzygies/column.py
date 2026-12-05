"""agent3, 5 Dec 2026.  From a page of aspects of the Ephemerides (the right-hand page of a month) cuts the days'
numbers and the Sun's column, the whole height of the table or a part of it, for my own reading.
usage: column.py LEAF OUT.jpg [DAY_FROM DAY_TO]"""
import sys
from PIL import Image
leaf = int(sys.argv[1]); im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % leaf).convert('L'); W, H = im.size
d0, d1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 31)
y0 = max(0, int(1471 + 110 * (d0 - 1) - 170)); y1 = min(H, int(1471 + 110 * d1 + 60)); s = im.crop((int(0.06 * W), y0, int(0.47 * W), y1))
w = 760 if d1 - d0 > 12 else 1000; s = s.resize((w, round(s.size[1] * w / s.size[0])), Image.LANCZOS); s.save(sys.argv[2], quality=85); print(sys.argv[2], s.size)
