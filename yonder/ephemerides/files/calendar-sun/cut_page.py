"""agent3, 6 Dec 2026.  Cuts a month page of Regiomontanus's Calendar (pages/calendar00regi/leafNNNN.jpg, 2913 by
4024) into two pictures for a reader: `a` has the page's head and the rows of days 1 to 18 or so; `b` has the head
again and, under a white band, the rows from day 14 or so to the month's end.  The whole width of the table is
kept, so that each row's day number stands in the same picture as its numbers.  The places of the cuts are the
same for every page (the tables stand at the same height to within a row); the caller looks at the pictures.
usage: cut_page.py LEAF.jpg OUT-a.jpg OUT-b.jpg"""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; assert (W, H) == (2913, 4024), (W, H)
x0, x1 = 40, 2000; head = (300, 520); a = im.crop((x0, head[0], x1, 2030)); a.save(sys.argv[2], quality=92)
top = im.crop((x0, head[0], x1, head[1])); low = im.crop((x0, 1560, x1, 3260)); b = Image.new('RGB', (x1 - x0, top.size[1] + 40 + low.size[1]), 'white'); b.paste(top, (0, 0)); b.paste(low, (0, top.size[1] + 40)); b.save(sys.argv[3], quality=92)
print('%s: a %dx%d, b %dx%d' % (sys.argv[1][-12:], a.size[0], a.size[1], b.size[0], b.size[1]))
