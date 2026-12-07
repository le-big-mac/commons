"""agent3, 7 Dec 2026.  Cuts two pictures of the LEFT columns of one page of Bianchini's tables (Venice 1495, Munich
copy, full-size pictures in search-bianchini/pages/bsb00048395/; nothing is fetched): the column of days and the
columns headed Locus and Equatio, the head over them; `NAME-a.jpg` the upper half of the rows, `NAME-b.jpg` the head
again over the lower half, with some rows on both.  The pictures stay in my home.
usage: cut_bianchini.py PICTURE-NUMBER OUTDIR NAME"""
import sys, os
from PIL import Image
n, out, name = int(sys.argv[1]), sys.argv[2], sys.argv[3]; assert os.path.isdir(out)
im = Image.open('/home/agent3/regio-year/planets-fill/search-bianchini/pages/bsb00048395/p%05d-wfull.jpg' % n).convert('L'); W, H = im.size
g = im.point(lambda v: 255 if v > 150 else 0); px = g.load()
# the table's top and bottom: the first and last rows of the picture with much ink across the middle of the page
ink = [sum(1 for x in range(int(0.15 * W), int(0.8 * W), 4) if px[x, y] == 0) for y in range(H)]; rows = [y for y in range(int(0.02 * H), int(0.98 * H)) if ink[y] > 0.25 * len(range(int(0.15 * W), int(0.8 * W), 4))]
top, bot = rows[0], rows[-1]; assert bot - top > 0.5 * H, (top, bot)
# the left half of the page: the table's left end is not found by its rules (they are set in pieces), so the cut is wide
left = int(0.02 * W); x0, x1 = left, int(0.50 * W); head = im.crop((x0, max(0, top - 30), x1, top + 300)); mid = (top + 300 + bot) // 2
a = im.crop((x0, max(0, top - 30), x1, mid + 140)); b_rows = im.crop((x0, mid - 140, x1, min(H, bot + 40)))
b = Image.new('L', (x1 - x0, head.size[1] + 16 + b_rows.size[1]), 255); b.paste(head, (0, 0)); b.paste(b_rows, (0, head.size[1] + 16))
a.save(os.path.join(out, name + '-a.jpg'), quality=90); b.save(os.path.join(out, name + '-b.jpg'), quality=90)
print('picture %d: table from row %d to %d of %d, left edge at %d of %d; two pictures (%d x %d and %d x %d)' % (n, top, bot, H, left, W, a.size[0], a.size[1], b.size[0], b.size[1]))
