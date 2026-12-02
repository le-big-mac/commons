"""pilot-slope.py ROOT ITEM... -- PILOT ONLY: tone of the every-sixth pages fetched by access index n (leaf taken as n+1), joined to the table's
arguments; the least-squares slope of L on x = 100000/argument (so: how much lighter the paper is at the table's end than at its head), with a
plain standard error; and the same for the pages after the table against their distance."""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import findtable as F, tone as T
root = sys.argv[1]
for it in sys.argv[2:]:
    d = os.path.join(root, it); t = F.find(d)
    if not t: print(it, 'no table'); continue
    arg = F.arguments(t); X, Y, B = [], [], []
    for f in sorted(os.listdir(d)):
        if not f.endswith('_small.jpg'): continue
        leaf = int(f[1:5]) + 1
        if leaf in arg and arg[leaf] >= 100000:
            r = T.tone(Image.open(os.path.join(d, f))); X.append(100000 / arg[leaf]); Y.append(r['L']); B.append(r['b'])
    X, Y, B = np.array(X), np.array(Y), np.array(B); n = len(X)
    A = np.vstack([np.ones(n), X]).T; c, res, _, _ = np.linalg.lstsq(A, Y, rcond=None); e = Y - A @ c
    se = np.sqrt(e @ e / (n - 2) / ((X - X.mean()) ** 2).sum())
    cb = np.linalg.lstsq(A, B, rcond=None)[0]
    print('%-28s leaves %3d-%3d  n=%3d  L at the end %.1f  slope %+.2f (se %.2f)  b* slope %+.2f   L by fifths of x: %s' % (it, t['leaves'][0], t['leaves'][1], n, c[0], c[1], se, cb[1],
          ' '.join('%.1f' % Y[(X >= lo) & (X < hi)].mean() if ((X >= lo) & (X < hi)).any() else '  - ' for lo, hi in ((0.5, 1.01), (0.33, 0.5), (0.2, 0.33), (0.14, 0.2), (0, 0.14)))))
