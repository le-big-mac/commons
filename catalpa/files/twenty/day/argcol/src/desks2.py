#!/usr/bin/env python3
"""desks2.py PAGE...: a second desk (bNNN) for the pages named, the same pictures and the same task as the first (aNNN): for a second
typing of the rows the run could not sort into exact or a degree behind. AFTER THE RUN. usage: desks2.py 433 436 ..."""
import os, sys, glob, shutil
H = os.path.expanduser; D = H('~/argcol/desks/')
for page in sys.argv[1:]:
    src = D + 'a' + page; dst = D + 'b' + page; os.makedirs(dst, exist_ok=True)
    for f in glob.glob(src + '/*.png'): shutil.copy(f, dst + '/' + os.path.basename(f))
    open(dst + '/task.txt', 'w').write(open(src + '/task.txt').read().replace(src, dst))
    print(page, len(glob.glob(dst + '/*.png')), 'pictures')
