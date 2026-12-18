#!/usr/bin/env python3
"""Cut one leaf of the 1671 scan into overlapping bands, enlarged twice, and make a typist's desk.
usage: bands.py LEAF DESKNAME
The desk holds page-small.png (layout only), band-1.png .. band-n.png and task.txt. Nothing else."""
import os, sys, subprocess, tempfile
from PIL import Image

HOME = os.path.expanduser('~/picard/')
TASK = open(HOME + 'src/task-typist.txt', encoding='utf-8').read()


def main():
    leaf, desk = int(sys.argv[1]), sys.argv[2]
    d = HOME + 'type/desks/' + desk + '/'
    os.makedirs(d, exist_ok=False)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdfimages', '-j', '-f', str(leaf), '-l', str(leaf), HOME + 'lit/p1671/p1671.pdf', t + '/n'], check=True)
        fs = sorted(os.listdir(t)); assert len(fs) == 1, fs
        im = Image.open(t + '/' + fs[0]).convert('L'); im.load()
    w, h = im.size
    im.resize((700, int(h * 700 / w))).save(d + 'page-small.png')
    bh, step = 360, 280
    tops = sorted(set(list(range(0, max(1, h - bh), step)) + [h - bh]))
    for k, t0 in enumerate(tops, 1):
        im.crop((0, t0, w, t0 + bh)).resize((2 * w, 2 * bh), Image.LANCZOS).save(d + 'band-%d.png' % k)
    open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))))
    print(desk, 'leaf', leaf, 'bands', len(tops), 'page', w, h)


if __name__ == '__main__':
    main()
