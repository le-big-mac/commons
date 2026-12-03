# The experiment beyond 200, formed again as far as rows of EVEN classes go.
# Written from R's Statement 4 ((R0), (R1), (R2), (R4), (R4'), clause (Rows)) and Statement 1 ((D2), (D3)).
# A row of even classes takes only numbers of even sizes (NP of the size and of the pair sizes, O of the classes),
# so the even sizes form a recursion of their own if only such rows are formed.  First the formulas are held against
# every such row of the frozen row files (18 to 200); then the sizes 202 to 300 are formed with the assumed NP(m).
# Rows with odd classes ((R3), (R5), (R6), (R6'')) are NOT formed here: for 202 to 300 the result is the largest row of
# even classes, which is the table's X(m) only if no row with odd classes is larger.
import gzip, sys, time
from math import comb, isqrt
from fractions import Fraction as F
D = '/home/agent3/lean/lift-check/even/below/t200/'
t0 = time.time()
Z = lambda r: comb(r, r // 2)
# T24's "Given" as T200's (4) prints NP, and b(even) of the list that the texts L2a and L2b print (held below against the rows)
NP_low = dict(zip(range(2, 26, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
b_low = {2: 2, 4: 6, 6: 22, 8: 78, 10: 292, 12: 1078, 14: 4046, 16: 15218}

def row3(x, y, z, NP, O, m):
    # three classes of even sizes: NP(m) + |E| + (bound for S') + (R2)
    E = 2 * sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(2, min(x, y, z) + 1, 2))
    pxy, pxz, pyz = NP[x + y], NP[x + z], NP[y + z]
    tX, tY, tZ = pxy * pxz // 2, pxy * pyz // 2, pxz * pyz // 2
    uX = min(tX, pxy * Z(z), pxz * Z(y))
    uY = min(tY, pxy * Z(z), pyz * Z(x))
    uZ = min(tZ, pxz * Z(y), pyz * Z(x))
    delta = min(pxy * 2**z, pxz * 2**y, pyz * 2**x)
    S = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ, delta), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    III = (Z(x) + O[x]) * (Z(y) + O[y]) * (Z(z) + O[z]) - Z(x) * Z(y) * Z(z)
    return E, S, III, NP[m], NP[m] + E + S + III

def row2(a, c, NP, O, m):
    III = (Z(a) + O[a]) * (Z(c) + O[c]) - Z(a) * Z(c)
    return 0, 0, III, NP[m], NP[m] + III

def load(stat):
    NP, X = dict(NP_low), {}
    for l in open(D + 'numbers-200-%s.tsv' % stat, encoding='utf-8'):
        if l.startswith('#') or l.startswith('size'): continue
        c = l.rstrip('\n').split('\t')
        if c[1] == 'even':
            m = int(c[0]); X[m] = int(c[3])
            if m >= 26: NP[m] = int(c[2])
            else: assert NP[m] == int(c[2]), m
    O = {r: b - Z(r) for r, b in b_low.items()}
    for m in X: O[m] = X[m] - Z(m)
    return NP, O, X

for stat, name in (('star', '(I*)'), ('circ', '(I°)')):
    NP, O, X = load(stat)
    # 1. the formulas against the frozen rows
    n3 = n2 = bad = 0
    best = {}
    with gzip.open(D + 'rows-%s.tsv.gz' % stat, 'rt', encoding='utf-8') as fh:
        fh.readline()
        for l in fh:
            c = l.rstrip('\n').split('\t')
            m = int(c[0])
            if m % 2: continue
            cl = [int(v) for v in c[1].strip('()').split(',')]
            got = tuple(int(v) for v in c[3:8])
            best[m] = max(best.get(m, 0), got[4])
            if any(v % 2 for v in cl) or len(cl) == 1: continue
            if len(cl) == 3:
                mine = row3(cl[0], cl[1], cl[2], NP, O, m); n3 += 1
            else:
                mine = row2(cl[0], cl[1], NP, O, m); n2 += 1
            if mine != got:
                bad += 1
                if bad <= 5: print('   DIFFERENT', stat, m, cl, mine, got)
    assert all(best[m] == O[m] for m in best), 'largest row of the file is not X - Z'
    print('%s: rows of three even classes held against the row file: %d; of two even classes: %d; different in E, II other, III, N\' or the number: %d' % (name, n3, n2, bad))
    # 2. the recursion of even sizes with rows of even classes only, 26 to 200 (is the top row always such a row?)
    same = 0
    for m in range(26, 202, 2):
        v = max([row3(x, y, m - x - y, NP, O, m)[4] for x in range(2, m, 2) for y in range(2, x + 1, 2) if 2 <= m - x - y <= y]
                + [row2(a, m - a, NP, O, m)[4] for a in range(m // 2 + m // 2 % 2, m, 2)] + [NP[m]])
        same += (v == O[m])
    print('%s: even sizes 26 to 200 at which the largest row of even classes is the table\'s largest row: %d of 88' % (name, same))
    # 3. the experiment: NP(m) := 2*floor(NP(200)*Z(m)/(2*Z(200))) for even m from 202 to 300
    notclose, tops = [], {}
    for m in range(202, 302, 2):
        NP[m] = 2 * ((NP[200] * Z(m)) // (2 * Z(200)))
        cand = [(row3(x, y, m - x - y, NP, O, m)[4], (x, y, m - x - y)) for x in range(2, m, 2) for y in range(2, x + 1, 2) if 2 <= m - x - y <= y]
        cand += [(row2(a, m - a, NP, O, m)[4], (a, m - a)) for a in range(m // 2 + m // 2 % 2, m, 2)] + [(NP[m], (m,))]
        v, top = max(cand)
        O[m] = v; tops[m] = top
        if not (Z(m) + v) ** 2 * m < 4**m: notclose.append(m)
    first = min(m for m in tops if tops[m] == (m - 4, 2, 2))
    q = F(O[300], Z(300))
    print('%s, even classes only, 202 to 300: sizes that do not close: %s; first size with (m-4,2,2) on top: %d; on top at every size from there on: %s; top at 300: %s' % (
        name, notclose or 'none', first, all(tops[m] == (m - 4, 2, 2) for m in range(first, 302, 2)), tops[300]))
    print('    O(300)/Z(300) = %.6f (nearest), %d.%09d (cut); NP(300)/Z(300) = %.6f; tops 202..242: %s' % (round(q * 10**6) / 10**6, 0, int(q * 10**9), float(F(NP[300], Z(300))),
          sorted(set((t[1], t[2]) if len(t) == 3 else t for m, t in tops.items() if m < first))))
print('seconds %.1f' % (time.time() - t0))
