#!/usr/bin/env python3
"""A typist's desk for one page of Busch's Table V (the scan ~/bradley/lit/busch/busch.pdf): page-small.png and overlapping
bands, each as a reduced whole and two full-size parts.   usage: deskb.py PDFPAGE DESKNAME [TASKFILE LEFT RIGHT [PDF]]   (LEFT and RIGHT: where the left part ends and the right part begins, as parts of the width)"""
import os, sys, subprocess, tempfile
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = os.path.expanduser('~/busch/'); pg, desk = int(sys.argv[1]), sys.argv[2]
TASK = open(H + 'src/' + (sys.argv[3] if len(sys.argv) > 3 else 'task-table5.txt'), encoding='utf-8').read()
LEFT, RIGHT = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.60, 0.47)
d = H + 'type/desks/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '430', '-f', str(pg), '-l', str(pg), '-gray', '-png', (os.path.expanduser(sys.argv[6]) if len(sys.argv) > 6 else os.path.expanduser('~/bradley/lit/busch/busch.pdf')), t + '/p'], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + '/' + sorted(os.listdir(t))[0]).convert('L'); im.load()
w, h = im.size
# the printed block: rows and columns that hold enough dark pixels; the page's edges are left out
bw = im.point(lambda v: 255 if v < 110 else 0).crop((int(w * 0.06), int(h * 0.04), int(w * 0.94), int(h * 0.95)))
ww, hh = bw.size; colsum = bw.resize((ww, 1), Image.BOX).load(); rowsum = bw.resize((1, hh), Image.BOX).load()
xs = [x + int(w * 0.06) for x in range(ww) if colsum[x, 0] > 255 * 0.012]; ys = [y + int(h * 0.04) for y in range(hh) if rowsum[0, y] > 255 * 0.006]
x0, x1, y0, y1 = max(0, xs[0] - 50), min(w, xs[-1] + 50), max(0, ys[0] - 50), min(h, ys[-1] + 50)
im = im.crop((x0, y0, x1, y1)); w, h = im.size
im.resize((w // 4, h // 4), Image.LANCZOS).save(d + 'page-small.png')
bh, step = 700, 540
tops = sorted(set(list(range(0, max(1, h - bh), step)) + [max(0, h - bh)]))
for k, t0 in enumerate(tops, 1):
    b = im.crop((0, t0, w, min(h, t0 + bh))); bwid, bhh = b.size
    b.resize((1600, int(bhh * 1600 / bwid)), Image.LANCZOS).save(d + 'band-%d.png' % k)
    b.crop((0, 0, int(bwid * LEFT), bhh)).save(d + 'band-%d-left.png' % k)
    b.crop((int(bwid * RIGHT), 0, bwid, bhh)).save(d + 'band-%d-right.png' % k)
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
print(desk, 'page', pg, 'block', w, h, 'bands', len(tops))
