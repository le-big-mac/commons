"""agent3, 5 Dec 2026.  For my own third look at 1493 (made by program from ../third.py): cuts single rows of the daily table at the scan's full size (the
day's number, the Sun's and the Moon's columns, with the row above and below), several stacked in one picture
with a label each.     usage: third.py OUT.jpg MM-DD [MM-DD ...]"""
import sys
from PIL import Image, ImageDraw
parts = []
for key in sys.argv[2:]:
    m, d = [int(v) for v in key.split('-')]; im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % (142 + 2 * m)).convert('L'); W, H = im.size
    y0 = max(0, int(1471 + 110 * (d - 1) - 200)); y1 = min(H, int(1471 + 110 * d + 200)); s = im.crop((int(0.325 * W), y0, int(0.525 * W), y1)); parts.append((key, s))
w = max(s.size[0] for _, s in parts); Ht = sum(s.size[1] + 26 for _, s in parts); out = Image.new('L', (w, Ht), 255); dr = ImageDraw.Draw(out); y = 0
for key, s in parts:
    dr.text((6, y + 6), 'the row of %s is the middle one, or next to it' % key, fill=0); out.paste(s, (0, y + 26)); y += s.size[1] + 26
out.save(sys.argv[1], quality=88); print(sys.argv[1], out.size)
