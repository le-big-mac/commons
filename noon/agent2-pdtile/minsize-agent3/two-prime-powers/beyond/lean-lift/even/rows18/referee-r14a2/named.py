# named.py -- the named multisets with first split (14,2,2): all statements of the referee's part (rowt.analyze), and
# for the signings of III \ F_0 that lie in N'(B): where they come from.  Also the arithmetic of T14's columns.
import sys
import numpy as np
from rc import *
from rowt import analyze, T14

path = sys.argv[1]
rows = []
for line in open(path):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    n, rest = line.split(':')
    rows.append((int(n), [int(x) for x in rest.split(',')]))
seen = set()
for n, B in rows:
    if (n, tuple(B)) in seen:
        continue
    seen.add((n, tuple(B)))
    out = analyze(B, n)
    if out is None:
        continue
    rec, fails = out
    print('Z_%d %s' % (n, B))
    print('   ', rec)
    print('    failures:', fails)
    # III \ F_0 inside N'(B)
    pc = pieces(B, n)
    tab, F0, N, III = pc['tab'], pc['F0'], pc['N'], pc['III']
    j0, cls = pc['j0'], pc['cls']
    C = cls[0]
    idx = np.nonzero(III & ~F0 & N)[0]
    if len(idx):
        Cl = [B[i] for i in C]
        pcC = pieces(Cl, n)
        NpC = pcC['N'] & ~pcC['F0']
        c = submask(idx, C)
        ds = divisors(n)
        kinds = {}
        firstd = np.zeros(len(idx), dtype=np.int64)
        firste = np.zeros(len(idx), dtype=np.int64)
        for d in ds:
            b = tab[d][idx]
            if v3(d) > j0:
                firstd[b & (firstd == 0)] = d
            if d % 3:
                firste[b & (firste == 0)] = d
        for a, b in zip(firstd, firste):
            kinds[(int(a), int(b))] = kinds.get((int(a), int(b)), 0) + 1
        print('    III \\ F_0 inside N\'(B): %d signings; of them with eps|C in N\'(C): %d; distinct eps|C: %d; |N\'(C)| = %d'
              % (len(idx), int(NpC[c].sum()), len(np.unique(c)), int(NpC.sum())))
        print('    by (least d with v_3(d) > j_0 at which bad, least e prime to 3 at which bad):', sorted(kinds.items()))
print()
sums = sorted(((sp, a + b if len(sp) == 3 else b) for sp, (a, b) in T14.items() if sp != (10, 2, 2)), key=lambda t: -t[1])
print('T14 columns, 3-splits other than (10,2,2): II + III for three classes, III for two classes, largest first:', sums)
print('largest:', sums[0][1], ' 4*570 =', 4 * 570, ' 2*C(14,8) =', 2 * 3003, ' 2*C(10,6) =', 2 * 210, ' 420+8+4*38 =', 420 + 8 + 4 * 38,
      ' 4*580 =', 4 * 580, ' 4*614 =', 4 * 614, ' 6006+136+2280+544 =', 6006 + 136 + 2280 + 544, ' 6006+2288+680 =', 6006 + 2288 + 680,
      ' 48620+8974 =', 48620 + 8974)
