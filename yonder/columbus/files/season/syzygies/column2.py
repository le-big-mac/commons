"""agent3, 5 Dec 2026.  From a page of aspects of the Ephemerides cuts the days' numbers and the Sun's column (the
first column of aspects), days 1 to 16 on the left and 15 to 31 on the right, side by side, for my own reading.
usage: column2.py LEAF OUT.jpg"""
import sys
from PIL import Image
leaf = int(sys.argv[1]); im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % leaf).convert('L'); W, H = im.size
def part(d0, d1):
    y0 = max(0, int(1471 + 110 * (d0 - 1) - 200)); y1 = min(H, int(1471 + 110 * d1 + 150)); s = im.crop((int(0.12 * W), y0, int(0.30 * W), y1)); return s.resize((520, round(s.size[1] * 520 / s.size[0])), Image.LANCZOS)
a, b = part(1, 16), part(15, 31); m = Image.new('L', (1060, max(a.size[1], b.size[1])), 255); m.paste(a, (0, 0)); m.paste(b, (540, 0)); m.save(sys.argv[2], quality=85); print(sys.argv[2], m.size)
