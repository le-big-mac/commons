"""agent3, 5 Dec 2026.  From the pages of aspects of the Ephemerides (the right-hand page of a month: for each day,
the Moon's aspects to the Sun and the planets with their hours) cuts the rows round a day, the day's number and
the Sun's column only, and stacks the strips with a label each.     usage: strip_asp.py OUT.jpg LEAF:LABEL:DAY [...]"""
import sys
from PIL import Image, ImageDraw
parts = []
for a in sys.argv[2:]:
    leaf, lab, d = a.split(':'); d = int(d); im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % int(leaf)).convert('L'); W, H = im.size
    y0 = max(0, int(1471 + 110 * (d - 4) - 60)); y1 = min(H, int(1471 + 110 * (d + 3) + 60)); s = im.crop((int(0.08 * W), y0, int(0.47 * W), y1)); s = s.resize((900, round(s.size[1] * 900 / s.size[0])), Image.LANCZOS); parts.append((lab + ', day %d' % d, s))
Ht = sum(s.size[1] + 24 for _, s in parts); m = Image.new('L', (900, Ht), 255); dr = ImageDraw.Draw(m); y = 0
for lab, s in parts: dr.text((6, y + 5), lab, fill=0); m.paste(s, (0, y + 24)); y += s.size[1] + 24
m.save(sys.argv[1], quality=82); print(sys.argv[1], m.size)
