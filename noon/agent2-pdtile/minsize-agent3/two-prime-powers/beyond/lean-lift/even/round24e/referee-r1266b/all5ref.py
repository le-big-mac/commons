# Referee's run of the complete family of part 3 (5): every distribution of twelve pairs (six of X, three of Y, three of Z)
# over the five classes modulo 5 that meets all five, up to the order of the classes and the exchange of Y and Z, on Z_15;
# counted by s24lib (every clause asserted), table by list and 'both unions large' as in the author's s-all5-heavy.out.
import sys, time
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
            if all(a + b + cc > 0 for a, b, cc in c): todo.append(c)
step = int(sys.argv[1]) if len(sys.argv) > 1 else 1
off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
t0 = time.time(); tab = {}; n = 15; cnt = 0; mxS = 0; mxSN = 0; mxtot = 0
for q, c in enumerate(todo):
    if q % step != off: continue
    X = [crt([0, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][0])]
    Y = [crt([1, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][1])]
    Z = [crt([2, cl], [3, 5]) for cl in range(5) for _ in range(2 * c[cl][2])]
    o = analyse(X, Y, Z, n); cnt += 1
    both = bool(o['lXY'] and o['lXZ'])
    b = tab.setdefault((o['s'], both), [0, 0, 0, 0]); b[0] += 1; b[1] = max(b[1], o['S']); b[2] = max(b[2], o['S'] + o['Np']); b[3] = max(b[3], o['Np'])
    mxS = max(mxS, o['S']); mxSN = max(mxSN, o['S'] + o['Np']); mxtot = max(mxtot, o['tot'])
print("all5 on Z_15: %d distributions meeting all five classes; counted %d (every %d-th, from the %d-th); every clause ASSERTED for each" % (len(todo), cnt, step, off))
print("   largest |S'| = %d; largest |S'| + |N'(B)| = %d; largest number outside F_0 = %d" % (mxS, mxSN, mxtot))
for k in sorted(tab, key=lambda k: -tab[k][2]): print("      %-22s %-5s %5d  %6d  %6d  %6d" % (k[0], k[1], tab[k][0], tab[k][1], tab[k][2], tab[k][3]))
print("   %.0f s" % (time.time() - t0))
