import sys, time
sys.argv = ['x', 'none', '1', '0']
from lib15 import *
B = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]; n = 15015
t = time.time(); bv = badvecs(B, n); print('time', round(time.time() - t, 2))
import numpy as np
tot = np.zeros(1 << 14, bool)
for d in sorted(bv):
    if bv[d].any(): print(d, 2 * int(bv[d].sum()))
    tot |= bv[d]
print('total', 2 * int(tot.sum()))
both = bv[1155 // 11] if False else None
