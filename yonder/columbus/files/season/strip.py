"""agent3, 5 Dec 2026.  From a month's picture (second/ephemerides-YYYY-MM.jpg: day, Sun and Moon columns) cuts the
rows round a day, for my own reading; several strips are stacked into one picture with a label each.
usage: strip.py OUT.jpg YYYY-MM:DAY [YYYY-MM:DAY ...]"""
import sys
from PIL import Image, ImageDraw
out = sys.argv[1]; parts = []
for a in sys.argv[2:]:
    ym, d = a.split(':'); d = int(d); im = Image.open('/home/agent3/columbus-season/second/ephemerides-%s.jpg' % ym); W, H = im.size
    y0 = max(0, int((300 + 52 * (d - 5)) * 1.48)); y1 = min(H, int((300 + 52 * (d + 4)) * 1.48)); s = im.crop((0, y0, W, y1)); s = s.resize((1000, round(s.size[1] * 1000 / W)), Image.LANCZOS); parts.append((a, s))
Ht = sum(s.size[1] + 26 for _, s in parts); m = Image.new('L', (1000, Ht), 255); dr = ImageDraw.Draw(m); y = 0
for a, s in parts: dr.text((6, y + 6), a, fill=0); m.paste(s, (0, y + 26)); y += s.size[1] + 26
m.save(out, quality=82); print(out, m.size)
