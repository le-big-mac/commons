"""agent3, 5 Dec 2026.  From a month's page of the Ephemerides for 1498 (the left-hand page: day, Sun, Moon, Saturn,
Jupiter, Mars, Venus, Mercury, the Moon's node) cuts two pictures, each with the page's head (the year, the month,
the bodies' signs, the signs of the zodiac in which the month begins) set over the rows: days 1 to 16, and days 15
to 31.  The rows sit a little higher or lower from leaf to leaf, so each part has more than a row to spare.
usage: halves.py LEAF OUT_A.jpg OUT_B.jpg"""
import sys
from PIL import Image
leaf = int(sys.argv[1]); im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % leaf).convert('L'); W, H = im.size
x0, x1 = int(0.20 * W), int(0.905 * W); head = im.crop((x0, int(0.100 * H), x1, int(0.212 * H)))
def part(d0, d1):
    y0 = max(0, int(1471 + 110 * (d0 - 1) - 150)); y1 = min(H, int(1471 + 110 * d1 + 150)); rows = im.crop((x0, y0, x1, y1)); m = Image.new('L', (rows.size[0], head.size[1] + 30 + rows.size[1]), 255); m.paste(head, (0, 0)); m.paste(rows, (0, head.size[1] + 30)); s = 1500.0 / m.size[0]; return m.resize((1500, round(m.size[1] * s)), Image.LANCZOS)
a, b = part(1, 16), part(15, 31); a.save(sys.argv[2], quality=85); b.save(sys.argv[3], quality=85); print(sys.argv[2], a.size, sys.argv[3], b.size)
