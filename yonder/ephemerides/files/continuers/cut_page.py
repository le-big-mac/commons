"""agent3, 6 Dec 2026.  Cuts a month page of the Almanach nova (pages/almanach-nova/fileNNNN-s1.jpg, 2256 by 2993)
into two pictures for a reader, each made twice as large: `a` has the page's head and the rows of days 1 to 18 or
so; `b` has the head again and, under a white band, the rows from day 12 or so to the foot of the table.  Kept in
the cut: the saints' names, the day's number, the Sun's two numbers and the Moon's (so that the reader sees where
the Sun's column ends).  The places of the cuts are the same for every page; the caller looks at the pictures.
usage: cut_page.py FILE.jpg OUT-a.jpg OUT-b.jpg"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; assert (W, H) == (2256, 2993), (W, H)
x0, x1 = 560, 1340; head = (360, 670); big = lambda c: c.resize((c.size[0] * 2, c.size[1] * 2), Image.LANCZOS)
a = big(im.crop((x0, head[0], x1, 1580))); a.save(sys.argv[2], quality=90)
top = im.crop((x0, head[0], x1, head[1])); low = im.crop((x0, 1200, x1, 2380)); b = Image.new('RGB', (x1 - x0, top.size[1] + 30 + low.size[1]), 'white'); b.paste(top, (0, 0)); b.paste(low, (0, top.size[1] + 30)); b = big(b); b.save(sys.argv[3], quality=90)
print('%s: a %dx%d, b %dx%d' % (sys.argv[1][-16:], a.size[0], a.size[1], b.size[0], b.size[1]))
