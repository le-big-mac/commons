"""agent3, 5 Dec 2026.  From the month pages of the Ephemerides (the left-hand page of a month: day, Sun, Moon and
planets) cuts, for one new or full Moon, the rows of four noons: the day before the printed day, the printed day
and the two days after, with nearly two rows to spare above and below (the rows sit a little higher or lower from
leaf to leaf); where the four run over the end of a month the next month's first rows are set under them (or the
month before's last rows above).  Only the day's number and the first columns are kept.  One picture a Moon.
usage: rows4.py OUT.jpg LABEL LEAF:DAY_FROM:DAY_TO [LEAF:DAY_FROM:DAY_TO]"""
import sys
from PIL import Image, ImageDraw
parts = []
for a in sys.argv[3:]:
    leaf, d0, d1 = [int(v) for v in a.split(':')]
    im = Image.open('/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg' % leaf).convert('L'); W, H = im.size
    y0 = max(0, int(1471 + 110 * (d0 - 1) - 210)); y1 = min(H, int(1471 + 110 * d1 + 210))
    s = im.crop((int(0.08 * W), y0, int(0.62 * W), y1)); s = s.resize((1100, round(s.size[1] * 1100 / s.size[0])), Image.LANCZOS)
    parts.append(('leaf %d, days %d to %d' % (leaf, d0, d1), s))
assert parts, 'no rows named'
Ht = sum(s.size[1] + 26 for _, s in parts) + 26; m = Image.new('L', (1100, Ht), 255); dr = ImageDraw.Draw(m); dr.text((6, 6), sys.argv[2], fill=0); y = 26
for lab, s in parts:
    dr.text((6, y + 6), lab, fill=0); m.paste(s, (0, y + 26)); y += s.size[1] + 26
m.save(sys.argv[1], quality=85); print(sys.argv[1], m.size)
