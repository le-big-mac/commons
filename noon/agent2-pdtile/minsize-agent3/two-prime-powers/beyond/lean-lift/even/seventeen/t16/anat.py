import sys
from t16lib import *
B = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]; n = 945
r = analyse(B, n)
print({k: v for k, v in r.items() if k != 'masks'})
A, s, bm, N, II, III = r['masks']
F0 = s == 0
import numpy as np
for name, m in (('N', N), ('II', II), ('III', III)):
    mm = m & ~F0
    print(name, 2 * int(mm.sum()), 'by |sum|:', sorted(Counter(np.abs(s[mm]).astype(int).tolist()).items()))
print('II minus N', 2 * int((II & ~F0 & ~N).sum()), 'III minus N minus II', 2 * int((III & ~F0 & ~N & ~II).sum()), 'II and III outside F0', 2*int((II & III & ~F0).sum()), 'N and II', 2*int((N & II & ~F0).sum()), 'N and III', 2*int((N&III&~F0).sum()))
for d in sorted(bm):
    print(d, 'bad at d outside F0:', 2 * int((bm[d] & ~F0).sum()), ' in N\'', 2 * int((bm[d] & ~F0 & N).sum()))
for p in (3, 5, 7): print(p, live_levels(B, n, p))
for k in (3, 9, 27): print(k, sorted(Counter(b % k for b in B).items()))
