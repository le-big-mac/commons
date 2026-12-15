#!/usr/bin/env python3
"""Cut a rendered page of either print into overlapping bands at full size and make a typist's desk.
usage: bands.py PRINT(a|b) PDFPAGE DESKNAME KIND(alt|sum)
The desk holds: page-small.png (layout only), band-1.png .. band-n.png, task.txt. Nothing else."""
import os, sys
from PIL import Image

HOME = os.path.expanduser('~/schehallien/')
TASK = open(HOME + 'src/task-typist.txt', encoding='utf-8').read()


def main():
    pr, pg, desk, kind = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    src = HOME + 'lit/pages/%s/%s-%03d.png' % (pr, pr, pg)
    d = HOME + 'type/desks/' + desk + '/'
    os.makedirs(d, exist_ok=False)
    im = Image.open(src).convert('L'); w, h = im.size
    im.resize((900, int(h * 900 / w))).save(d + 'page-small.png')
    bh, step = 640, 470
    tops = list(range(0, max(1, h - bh), step)) + [h - bh]
    tops = sorted(set(tops))
    for k, t in enumerate(tops, 1):
        im.crop((0, t, w, t + bh)).save(d + 'band-%d.png' % k)
    open(d + 'task.txt', 'w', encoding='utf-8').write(TASK.replace('@DESK@', d).replace('@N@', str(len(tops))).replace('@KIND@', 'altitudes or depressions' if kind == 'alt' else 'sums'))
    print(desk, 'bands', len(tops), 'page', w, h)


if __name__ == '__main__':
    main()
