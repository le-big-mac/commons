#!/usr/bin/env python3
"""Make a typist's desk for one page of the 1740 reprint: page.png (150 dpi), half-1.png, half-2.png (300 dpi).
usage: bands40.py PDFPAGE DESKNAME"""
import os, sys, subprocess, tempfile
from PIL import Image
HOME = os.path.expanduser('~/picard/')
TASK = open(HOME + 'src/task-typist40.txt', encoding='utf-8').read()
pg, desk = int(sys.argv[1]), sys.argv[2]
d = HOME + 'type/desks40/' + desk + '/'; os.makedirs(d, exist_ok=False)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '300', '-f', str(pg), '-l', str(pg), '-gray', '-png', HOME + 'lit/p1740/p1740.pdf', t + '/p'], check=True, stderr=subprocess.DEVNULL)
    fs = sorted(os.listdir(t)); assert len(fs) == 1, fs
    im = Image.open(t + '/' + fs[0]).convert('L'); im.load()
w, h = im.size
im.resize((w // 2, h // 2), Image.LANCZOS).save(d + 'page.png')
cut = int(h * 0.56)
im.crop((0, 0, w, cut)).save(d + 'half-1.png'); im.crop((0, h - cut, w, h)).save(d + 'half-2.png')
open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d))
print(desk, 'page', pg, w, h, 'half', w, cut)
