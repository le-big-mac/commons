# rb75.py -- referee z20ba, second look: Statement 11 (vii), (viii), (ix) of Z20b recounted with my counter (zcore.py).
import numpy as np
from zcore import *
M = [("(vii)", [0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 15, 25, 30, 45, 50, 60]),
     ("(viii)", [0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 15, 25, 30, 30, 30, 45, 50, 60]),
     ("(ix)", [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 51, 51, 51, 51, 52, 52, 52, 52, 53, 53])]
n = 75
for name, C in M:
    R = zsets(n, C)
    sz3 = tuple(len(c) for c in R['classes']); cl5 = {}
    for b in C: cl5[b % 5] = cl5.get(b % 5, 0) + 1
    divs = R['divs']; mask = R['mask']; sig = R['sig']
    line = f"{name} {C} on Z_75: 3-split {sz3} (split level {R['j1']}), sizes modulo 5 {sorted(cl5.values(), reverse=True)}, |Z(C)| = {int(R['Z'].sum())}"
    if 'Y' in R:
        Y = np.flatnonzero(R['Y'])
        w = {(j, e): int(x[Y].sum()) for (j, e), x in R['wit'].items() if x[Y].any()}
        cs = R['cs']
        trip = {}
        for c in Y:
            t = (int(cs[0][c]), int(cs[1][c]), int(cs[2][c])); trip[t] = trip.get(t, 0) + 1
        line += f", |Y(C)| = {len(Y)}, signings of Y(C) by witness (j, e): {w}, |E(C)| = {int(R['E'].sum())}, |Z_III| = {int(R['ZIII'].sum())}; class sums of the signings of Y(C) (triple: number): {sorted(trip.items())}"
    def cnt(d):
        k = divs.index(d); return int((((mask >> np.uint64(k)) & np.uint64(1)).astype(bool) & (sig != 0)).sum())
    line += f"; signings with sum != 0 bad at 5: {cnt(5)}, at 25: {cnt(25)}; |N'(C)| = {int(R['Np'].sum())}; divisors of 75 greater than 1 and prime to 15: {[d for d in divs if d > 1 and d % 3 and d % 5]}"
    if name == '(ix)':
        Np = np.flatnonzero(R['Np']); sums = {}
        for c in Np: sums[int(sig[c])] = sums.get(int(sig[c]), 0) + 1
        line += f"; sums of the signings of N'(C): {sorted(sums.items())}"
    print(line, flush=True)
