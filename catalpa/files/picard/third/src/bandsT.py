#!/usr/bin/env python3
"""A typist's desk for one page of Cassini de Thury's book of 1744 (the scan under after/lit/c1744): page-small.png
and overlapping bands at full size. usage: bandsT.py PDFPAGE DESKNAME list|suite"""
import os, sys, subprocess, tempfile
from PIL import Image
P0 = os.path.expanduser('~/picard/'); H = P0 + 'third/'
pg, desk, kind = int(sys.argv[1]), sys.argv[2], sys.argv[3]
TASK = open(H + 'src/task-%s.txt' % kind, encoding='utf-8').read()
d = H + 'type/desks/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '330', '-f', str(pg), '-l', str(pg), '-gray', '-png', P0 + 'after/lit/c1744/c1744.pdf', t + '/p'], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + '/' + sorted(os.listdir(t))[0]).convert('L'); im.load()
w, h = im.size
# the print fills the upper two thirds of the scan's page: cut the empty margins by the dark pixels
import numpy as np
a = np.asarray(im) < 128; rows = np.where(a.sum(axis=1) > 3)[0]; cols = np.where(a.sum(axis=0) > 3)[0]
x0, x1, y0, y1 = max(0, cols[0] - 40), min(w, cols[-1] + 40), max(0, rows[0] - 40), min(h, rows[-1] + 40)
im = im.crop((x0, y0, x1, y1)); w, h = im.size
im.resize((w // 4, h // 4), Image.LANCZOS).save(d + 'page-small.png')
bh, step = 800, 640
tops = sorted(set(list(range(0, max(1, h - bh), step)) + [max(0, h - bh)]))
for k, t0 in enumerate(tops, 1):
    b = im.crop((0, t0, w, min(h, t0 + bh))); bw, bhh = b.size
    b.resize((1800, int(bhh * 1800 / bw)), Image.LANCZOS).save(d + 'band-%d.png' % k)
    b.crop((0, 0, int(bw * 0.56), bhh)).save(d + 'band-%d-left.png' % k)
    b.crop((int(bw * 0.44), 0, bw, bhh)).save(d + 'band-%d-right.png' % k)
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
print(desk, 'page', pg, w, h, 'bands', len(tops))
