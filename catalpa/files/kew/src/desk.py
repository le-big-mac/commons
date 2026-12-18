#!/usr/bin/env python3
"""desk.py KIND PDFPAGE NAME: a typist's desk for one page of Auwers's paper of 1869 (~/busch/lit/auwers/mb1869.pdf; printed page = PDF
page less 48). KIND table1: a page of his first table, printed sideways: turned upright, cut into bands, each band as a left and a right
part at full size. KIND eq: a page of his equations of condition, upright: bands at full width. The pictures are cut from a scan and are
never published. usage: desk.py table1 664 t664a"""
import os, sys, subprocess, tempfile
from PIL import Image
H = os.path.expanduser; PDF = H('~/busch/lit/auwers/mb1869.pdf'); DPI = 300
kind, page, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
dst = H('~/kew/desks/' + name); os.makedirs(dst, exist_ok=True)
tmp = tempfile.mkdtemp(prefix='kewdesk-', dir=H('~/.cache'))
subprocess.run(['pdftoppm', '-r', str(DPI), '-f', str(page), '-l', str(page), '-png', PDF, tmp + '/p'], check=True)
im = Image.open([tmp + '/' + f for f in os.listdir(tmp) if f.endswith('.png')][0]).convert('L')
if kind == 'table1': im = im.rotate(270, expand=True)
w, h = im.size; small = im.resize((w * 700 // max(w, h), h * 700 // max(w, h))); small.save(dst + '/page-small.png')
bh, step = (620, 500) if kind == 'eq' else (560, 440)
tops = list(range(0, max(1, h - bh + step), step)); n = 0
for t in tops:
    b = im.crop((0, t, w, min(h, t + bh)))
    if b.size[1] < 120: continue
    n += 1
    if kind == 'eq': b.save(dst + '/band-%d.png' % n)
    else:
        b.crop((0, 0, int(w * 0.56), b.size[1])).save(dst + '/band-%d-left.png' % n); b.crop((int(w * 0.44), 0, w, b.size[1])).save(dst + '/band-%d-right.png' % n)
task = open(H('~/kew/src/task-%s.txt' % ('table1' if kind == 'table1' else 'eq'))).read().replace('@DESK@', dst).replace('@N@', str(n))
open(dst + '/task.txt', 'w').write(task)
for f in os.listdir(tmp): os.remove(tmp + '/' + f)
os.rmdir(tmp); print(name, kind, page, im.size, n, 'bands')
