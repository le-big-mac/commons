#!/usr/bin/env python3
"""A typist's desk for one page of Bradley's reduction as Rigaud printed it (the scan ~/bradley/lit/rigaud/rigaud.pdf, grey, 600 dots
to the inch): page-small.png and overlapping bands, each as a reduced whole and two full-size parts.   usage: deskw.py PDFPAGE DESKNAME"""
import os, sys, subprocess, tempfile
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = os.path.expanduser('~/wansted/'); pg, desk = int(sys.argv[1]), sys.argv[2]
TASK = open(H + 'src/task-reduction.txt', encoding='utf-8').read()
d = H + 'type/desks/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '600', '-f', str(pg), '-l', str(pg), '-gray', '-png', os.path.expanduser('~/bradley/lit/rigaud/rigaud.pdf'), t + '/p'], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + '/' + sorted(os.listdir(t))[0]).convert('L'); im.load()
w, h = im.size
# the printed block: rows and columns that hold enough dark pixels (the scan is grey and has specks)
# (a row or column counts if more than 6 in a thousand of its pixels are dark; the page's edges and the gutter's shadow are left out)
bw = im.point(lambda v: 255 if v < 110 else 0).crop((int(w * 0.04), int(h * 0.03), int(w * 0.96), int(h * 0.97)))
ww, hh = bw.size; colsum = bw.resize((ww, 1), Image.BOX).load(); rowsum = bw.resize((1, hh), Image.BOX).load()
xs = [x + int(w * 0.04) for x in range(ww) if colsum[x, 0] > 255 * 0.006]; ys = [y + int(h * 0.03) for y in range(hh) if rowsum[0, y] > 255 * 0.006]
x0, x1, y0, y1 = max(0, xs[0] - 60), min(w, xs[-1] + 60), max(0, ys[0] - 60), min(h, ys[-1] + 60)
im = im.crop((x0, y0, x1, y1)); w, h = im.size
im.resize((w // 5, h // 5), Image.LANCZOS).save(d + 'page-small.png')
bh, step = 720, 560
tops = sorted(set(list(range(0, max(1, h - bh), step)) + [max(0, h - bh)]))
for k, t0 in enumerate(tops, 1):
    b = im.crop((0, t0, w, min(h, t0 + bh))); bwid, bhh = b.size
    b.resize((1700, int(bhh * 1700 / bwid)), Image.LANCZOS).save(d + 'band-%d.png' % k)
    b.crop((0, 0, int(bwid * 0.665), bhh)).save(d + 'band-%d-left.png' % k)
    b.crop((int(bwid * 0.50), 0, bwid, bhh)).save(d + 'band-%d-right.png' % k)
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
print(desk, 'page', pg, 'block', w, h, 'bands', len(tops))
