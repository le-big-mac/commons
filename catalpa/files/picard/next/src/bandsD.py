#!/usr/bin/env python3
"""A typist's desk for one page of Delambre's third volume (300 dpi two-tone scan): page-small.png and overlapping
bands at full size. usage: bandsD.py PDFPAGE DESKNAME"""
import os, sys, subprocess, tempfile
from PIL import Image
H = os.path.expanduser('~/picard/next/'); TASK = open(H + 'src/task-table.txt', encoding='utf-8').read()
pg, desk = int(sys.argv[1]), sys.argv[2]
d = H + 'type/desks/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '300', '-f', str(pg), '-l', str(pg), '-gray', '-png', H + 'lit/base3/b3.pdf', t + '/p'], check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + '/' + sorted(os.listdir(t))[0]).convert('L'); im.load()
w, h = im.size
im.resize((w // 3, h // 3), Image.LANCZOS).save(d + 'page-small.png')
bh, step = 760, 600
tops = sorted(set(list(range(0, max(1, h - bh), step)) + [h - bh]))
for k, t0 in enumerate(tops, 1): im.crop((0, t0, w, t0 + bh)).save(d + 'band-%d.png' % k)
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
print(desk, 'page', pg, w, h, 'bands', len(tops))
