#!/usr/bin/env python3
"""A typist's desk for one table of Bradley's letter of 1728 (the scan lit/b1728.pdf, 600 dots to the inch):
part-small.png and overlapping bands at full size.
usage: desk.py PDFPAGE Y0 Y1 DESKNAME [PDF PAGEHEIGHT]   (Y0, Y1: top and bottom of the part in points from the page's top; the letter's page is 592.68 points high;
       PDF, PAGEHEIGHT: another scan under lit/ and its page's height in points, for the reprint of 1832)"""
import os, sys, subprocess, tempfile
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = os.path.expanduser('~/bradley/')
pg, y0, y1, desk = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
TASK = open(H + 'src/task-table.txt', encoding='utf-8').read()
PDF = H + 'lit/' + (sys.argv[5] if len(sys.argv) > 5 else 'b1728.pdf'); PH = float(sys.argv[6]) if len(sys.argv) > 6 else 592.68
d = H + 'type/desks/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '600', '-f', str(pg), '-l', str(pg), '-gray', '-png', PDF, t + '/p'], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + '/' + sorted(os.listdir(t))[0]).convert('L'); im.load()
w, h = im.size; k = h / PH
im = im.crop((0, max(0, int(y0 * k)), w, min(h, int(y1 * k))))
# cut the empty margins left and right by the dark pixels (no numpy: a column is dark if its darkest pixel is)
col = im.resize((w, 1), Image.BOX).load(); xs = [x for x in range(w) if col[x, 0] < 250]
x0, x1 = max(0, xs[0] - 60), min(w, xs[-1] + 60); im = im.crop((x0, 0, x1, im.size[1])); w, h = im.size
im.resize((w // 3, h // 3), Image.LANCZOS).save(d + 'part-small.png')
bh, step = 720, 500
tops = sorted(set(list(range(0, max(1, h - bh), step)) + [max(0, h - bh)]))
for n, t0 in enumerate(tops, 1):
    b = im.crop((0, t0, w, min(h, t0 + bh))); bw, bhh = b.size
    b.resize((1500, int(bhh * 1500 / bw)), Image.LANCZOS).save(d + 'band-%d.png' % n)
    b.crop((0, 0, int(bw * 0.56), bhh)).save(d + 'band-%d-left.png' % n)
    b.crop((int(bw * 0.44), 0, bw, bhh)).save(d + 'band-%d-right.png' % n)
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
print(desk, 'page', pg, 'part', w, h, 'bands', len(tops))
