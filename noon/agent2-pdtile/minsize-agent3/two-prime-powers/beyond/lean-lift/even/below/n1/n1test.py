# n1test.py -- the cell inequalities and the bound for k cells of result.md (role N) against exact maxima
# over lists of class sizes and against random lists.  Exact fractions; comparisons of w-th powers.
import sys, random, json, time
from fractions import Fraction as F
from math import comb
import n1lib as L

t0 = time.time()


def bino(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def parts(total, k, lo, step):
    """nondecreasing lists of k numbers >= lo, congruent to lo modulo step, with the given sum."""
    if k == 1:
        if total >= lo and (total - lo) % step == 0:
            yield [total]
        return
    n = lo
    while n * k <= total:
        for rest in parts(total - n, k - 1, n, step):
            yield [n] + rest
        n += step


def cell_sum(ns, nonzero):
    tot = 0
    for u in range(-min(ns), min(ns) + 1):
        if nonzero and u == 0:
            continue
        t = 1
        for n in ns:
            t *= bino(n, u)
            if not t:
                break
        tot += t
    return tot


PR = {p: L.Prime(p) for p in (5, 7)}
print('tables at %.1f s' % (time.time() - t0), flush=True)

# T1: one full even cell, exact largest x over all even lists, against Q_e(R)
for p, top in ((5, 90), (7, 62)):
    P = PR[p]
    w = P.w
    worst = (0, None)
    least = (9, None)
    for R in range(2 * p, top + 1, 2):
        best, arg = 0, None
        for ns in parts(R, p, 2, 2):
            v = cell_sum(ns, True)
            if v > best:
                best, arg = v, ns
            # the cell inequality itself, list by list: x <= c_h He(s)
            s = R - ns[-1]
            assert v ** w <= P.Te[s] * L.Mb(ns[-1]) ** w      # (x 2^R)^w <= 2^(ws) He(s)^w * (2^h c_h)^w, h = R - s
        assert best ** w <= P.NQe[R], (p, R)
        ratio = float(F(best ** w, P.NQe[R])) ** (1.0 / w)
        worst = max(worst, (ratio, R, arg))
        least = min(least, (ratio, R, arg))
    print('T1 prime %d: one even cell, R = %d..%d: exact largest x over my Q_e: largest %.6f at R = %s (list %s), least %.6f at R = %s (list %s)' % (
        p, 2 * p, top, worst[0], worst[1], worst[2], least[0], least[1], least[2]), flush=True)

# T3: one odd cell: exact largest a over all odd lists against max_s Ho(s) c_(R-s)
for p, top in ((5, 75), (7, 55)):
    P = PR[p]
    w = P.w
    worst = (0, None)
    for R in range(p, top + 1, 2):
        best, arg = 0, None
        for ns in parts(R, p, 1, 2):
            v = cell_sum(ns, False)
            s = R - ns[-1]
            assert F(v, 2 ** R) ** w <= F(P.To[s], 2 ** (w * s)) * L.c(ns[-1]) ** w
            if v > best:
                best, arg = v, ns
        bound = max(F(P.To[s], 2 ** (w * s)) * L.c(R - s) ** w for s in range(w, R, 2) if p * s <= w * R)
        assert F(best, 2 ** R) ** w <= bound
        worst = max(worst, (float(F(best, 2 ** R) ** w / bound) ** (1.0 / w), R, arg))
    print('T3 prime %d: one odd cell, R = %d..%d: exact largest a over max_s Ho(s) c_(R-s): largest %.6f at R = %s (list %s)' % (p, p, top, worst[0], worst[1], worst[2]), flush=True)

# T4: k cells, random and designed lists: prod a - prod b against 2^-(k-1) max(Q_e(M), Q_o(M))
rng = random.Random(20261202)
stats = {}
for p in (5, 7):
    P = PR[p]
    w = P.w
    n_pos = 0
    n_all = 0
    worst = {}
    for trial in range(40000 if p == 5 else 20000):
        k = rng.choice([1, 1, 2, 2, 2, 3, 3, 4, 5])
        cells = []
        for _ in range(k):
            typ = rng.choice(['fe', 'fe', 'fo', 'fo', 'ne', 'ne', 'rnd', 'heavy_e', 'heavy_o'])
            if typ == 'fe':
                ns = [2 * rng.randint(1, 4) for _ in range(p)]
            elif typ == 'fo':
                ns = [2 * rng.randint(0, 2) + 1 for _ in range(p)]
            elif typ == 'heavy_e':
                ns = [2 * rng.randint(1, 2) for _ in range(p - 1)] + [2 * rng.randint(1, 20)]
            elif typ == 'heavy_o':
                ns = [1] * (p - 1) + [2 * rng.randint(0, 20) + 1]
                if rng.random() < 0.3:
                    ns[0] = 3
            elif typ == 'ne':
                ns = [2 * rng.randint(1, 10) for _ in range(rng.randint(1, p - 1))]
            else:
                ns = [rng.randint(1, 6) for _ in range(rng.randint(1, p))]
            cells.append(ns)
        m = sum(sum(ns) for ns in cells)
        if m % 2:
            continue
        n_all += 1
        A = F(1)
        B = F(1)
        for ns in cells:
            R = sum(ns)
            if len(ns) == p:
                a = F(cell_sum(ns, False), 2 ** R)
            else:
                a = F(1)
                for n in ns:
                    a *= F(bino(n, 0), 2 ** n)
            b = F(1)
            for n in ns:
                b *= F(bino(n, 0), 2 ** n)
            A *= a
            B *= b
        V = A - B
        if V == 0:
            continue
        n_pos += 1
        M = m - 2 * (k - 1)
        cand = [P.NQe[M]] if M in P.NQe else []
        if k >= 2 and M in P.NQo:
            cand.append(P.NQo[M])
        assert cand, (p, cells)
        bound = F(max(cand) * 2 ** (w * (k - 1)), 2 ** (w * m))
        assert V ** w <= bound, (p, cells)
        r = float(V ** w / bound) ** (1.0 / w)
        if r > worst.get(k, (0,))[0]:
            worst[k] = (r, cells)
    print('T4 prime %d: %d lists of cells with an even number of elements, %d with prod a - prod b > 0: never above the bound; largest ratio by number of cells:' % (p, n_all, n_pos))
    for k in sorted(worst):
        print('    k = %d: %.6f at %s' % (k, worst[k][0], worst[k][1]))

# T5: sb's F2(m) = c_(m-9)/128 (its Lemma 4 (c): the exact largest value for two cells at the pattern 5, m = 10..100)
P = PR[5]
worst = (0, None)
for m in range(10, 101, 2):
    f2 = L.c(m - 9) / 128
    M = m - 2
    cand = [P.NQo[M]] + ([P.NQe[M]] if M in P.NQe else [])
    bound = F(max(cand) * 2 ** 4, 2 ** (4 * m))
    assert f2 ** 4 <= bound, m
    worst = max(worst, (float(f2 ** 4 / bound) ** 0.25, m))
print('T5: sb\'s F2(m) = c_(m-9)/128 for two cells at the pattern 5, m = 10..100: never above my bound for k = 2; largest ratio %.6f at m = %d' % worst)
print('done %.1f s' % (time.time() - t0))

# T6: designed lists near the largest ones, k = 2..6 cells, m = 40, 60, 80, 120: exact prod a - prod b against the bound
t1 = time.time()
for p in (5, 7):
    P = PR[p]
    w = P.w
    for k in range(2, 7):
        worst = (0, None)
        n_lists = 0
        for m in (40, 60, 80, 120):
            fams = []
            # (A) two cells with odd classes (singles beside one class), k - 2 cells of one even class
            rest = m - 2 * w - 2 * (k - 2)          # elements left for the two largest odd classes and the heavy even cell
            for n1 in (1, 3, 5):
                for n2 in range(1, rest, 2):
                    r = rest - n1 - n2
                    if k == 2:
                        if r == 0:
                            fams.append([[1] * w + [n1], [1] * w + [n2]])
                    elif r >= 0 and r % 2 == 0:
                        ev = [[2]] * (k - 3) + [[2 + r]]
                        fams.append([[1] * w + [n1], [1] * w + [n2]] + ev)
            # (B) one cell with even classes (twos or fours beside one class), k - 1 cells of one even class
            for small in (2, 4):
                h = m - small * w - 2 * (k - 1)
                for r in range(0, h - 1, 2):
                    if h - r >= small:
                        fams.append([[small] * w + [h - r]] + [[2]] * (k - 2) + [[2 + r]])
            # (C) four cells with odd classes
            if k >= 4:
                h = m - 4 * w - 3 - 2 * (k - 4)
                if h >= 1 and h % 2 == 1:
                    fams.append([[1] * p] * 3 + [[1] * w + [h]] + [[2]] * (k - 4))
            for cells in fams:
                assert sum(sum(ns) for ns in cells) == m and len(cells) == k, (cells, m, k)
                n_lists += 1
                A = F(1)
                B = F(1)
                for ns in cells:
                    R = sum(ns)
                    b = F(1)
                    for n in ns:
                        b *= F(bino(n, 0), 2 ** n)
                    a = F(cell_sum(ns, False), 2 ** R) if len(ns) == p else b
                    A *= a
                    B *= b
                V = A - B
                M = m - 2 * (k - 1)
                cand = [P.NQo[M]] + ([P.NQe[M]] if M in P.NQe else [])
                bound = F(max(cand) * 2 ** (w * (k - 1)), 2 ** (w * m))
                assert V ** w <= bound, (p, cells)
                r_ = float(V ** w / bound) ** (1.0 / w)
                if r_ > worst[0]:
                    worst = (r_, m, cells)
        print('T6 prime %d, k = %d: %d designed lists at m = 40, 60, 80, 120: never above the bound; largest ratio %.6f at m = %s, %s' % (p, k, n_lists, worst[0], worst[1], worst[2]))
print('T6 done %.1f s' % (time.time() - t1))
