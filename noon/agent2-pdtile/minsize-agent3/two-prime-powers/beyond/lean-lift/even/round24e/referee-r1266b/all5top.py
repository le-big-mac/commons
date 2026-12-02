# Second look: the distributions of the complete family on Z_15 with B one full group (6,6,4,4,4) or (8,4,4,4,4):
# every clause of s24lib as changed at the second look (Lemma S1266+ (c), (d), Theorem R1266+) asserted for each.
import time
from s24lib import *
def comps(total, k=5):
    if k == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in comps(total - a, k - 1): yield (a,) + r
seen = set(); todo = []
for kX in comps(6):
    for kY in comps(3):
        for kZ in comps(3):
            c = min(tuple(sorted(zip(kX, kY, kZ))), tuple(sorted(zip(kX, kZ, kY))))
            if c in seen: continue
            seen.add(c)
            s = tuple(sorted((2 * (a + b + cc) for a, b, cc in c), reverse=True))
            if s in ((6,6,4,4,4), (8,4,4,4,4)): todo.append(c)
t0 = time.time(); tab = {}
for c in todo:
    X = [crt([0, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][0])]
    Y = [crt([1, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][1])]
    Z = [crt([2, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][2])]
    o = analyse(X, Y, Z, 15)
    nl = (1 if o['lXY'] else 0) + (1 if o['lXZ'] else 0)
    b = tab.setdefault((o['s'], nl), [0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], o['S']); b[2] = max(b[2], o['tot'])
    b[3] = max([b[3]] + [v for l, v in ((o['lXY'], o['nXY']), (o['lXZ'], o['nXZ'])) if not l])
print("the two top lists in the complete family on Z_15: %d distributions; Lemma S1266+ (c), (d) and Theorem R1266+ ASSERTED for each" % len(todo))
for k in sorted(tab): print("   list %s, large unions %d: %d multisets, largest |S'| %d, largest number outside F_0 %d, largest |N'| of a union that is not large %d" % (k[0], k[1], tab[k][0], tab[k][1], tab[k][2], tab[k][3]))
print("   %.0f s" % (time.time() - t0))
