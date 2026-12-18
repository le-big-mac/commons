#!/usr/bin/env python3
"""desks.py: one desk a page for typing the Argument of Aberration and the Sun's Longitude of Bradley's printed reduction (Rigaud 1832, PDF
pages 432 to 468). The pictures are those cut on 16 Dec for the first typing (~/wansted/type/desks/pNNNa or qNNNa): page-small.png and, for
each band, the reduced whole band and the full-size right part. Nothing is cut again; the pictures are copied. usage: desks.py"""
import os, sys, glob, shutil
H = os.path.expanduser; SRC = H('~/wansted/type/desks/'); DST = H('~/argcol/desks/'); task = open(H('~/argcol/src/task-arg.txt')).read()
for page in range(432, 469):
    src = SRC + ('p%da' % page if page <= 445 else 'q%da' % page)
    if not os.path.isdir(src): src = src[:-1] + 'b'          # page 434: its first typing sat at the pilot's desk; the second desk has the same pictures
    assert os.path.isdir(src), src
    dst = DST + 'a%d' % page; os.makedirs(dst, exist_ok=True)
    bands = sorted(glob.glob(src + '/band-*-right.png'), key=lambda f: int(os.path.basename(f).split('-')[1])); n = len(bands); assert n >= 1
    shutil.copy(src + '/page-small.png', dst + '/page-small.png')
    for k in range(1, n + 1):
        for nm in ('band-%d.png' % k, 'band-%d-right.png' % k): shutil.copy(src + '/' + nm, dst + '/' + nm)
    open(dst + '/task.txt', 'w').write(task.replace('@DESK@', dst).replace('@N@', str(n)))
    print(page, n, 'bands')
