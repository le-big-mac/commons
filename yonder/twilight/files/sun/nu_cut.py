"""agent3, 5 Dec 2026.  Nunes's four tables of the Sun (Tratado da sphera, 1537) stand sideways on their pages.
Turns a leaf upright and writes two pictures for reading: the column of days with January to March, and the
column of days with August to November (the days' column is set beside the months each time).  The months' heads
stay in the pictures, so that a reader can see which column is which.  The table's left edge and its top and
bottom on the turned picture are given by hand (found by looking); its width is the same on the four leaves.
usage: nu_cut.py OUTDIR LEAF.jpg X0 Y0 Y1"""
import sys, os, re
from PIL import Image, ImageOps
out, p, x0, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); W = 3025
n = re.search(r'leaf(\d+)', p).group(1); im = Image.open(p).convert('L').rotate(-90, expand=True)
dias = im.crop((x0 - 20, y0 - 20, x0 + int(0.05 * W), y1 + 20))
for name, f0, f1 in (('jan-mar', 0.03, 0.30), ('aug-nov', 0.585, 0.94)):
    b = im.crop((x0 + int(f0 * W), y0 - 20, x0 + int(f1 * W), y1 + 20)); o = Image.new('L', (dias.size[0] + b.size[0] + 8, dias.size[1]), 255); o.paste(dias, (0, 0)); o.paste(b, (dias.size[0] + 8, 0))
    H = 1850; o = ImageOps.autocontrast(o.resize((int(o.size[0] * H / o.size[1]), H), Image.LANCZOS), cutoff=1); q = os.path.join(out, 'nu-%s-%s.png' % (n, name)); o.save(q); print(q, o.size)
