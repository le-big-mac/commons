# Referee n1b, point 3: the exact largest value of prod a_c - prod b_c over ALL lists of class sizes,
# for one, two and three cells at a power of p (p = 5, 7), against Lemma N3's bound and Proposition N5's number.
# For one cell the value times 2^m is the count of the signings bad at p and not at 1.
import sys, time
from fractions import Fraction as F
from math import comb
import rn1lib as L

p = int(sys.argv[1])
RMAX = int(sys.argv[2])            # cells up to RMAX elements, all lists
BIG = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] != "-" else []
K3 = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else []
w = p - 1
t = L.load(p)
he, h, Ke, Ko = L.qhats(t)
t0 = time.time()
NB = max([RMAX] + BIG)
Cn = [[comb(n, j) for j in range(n + 1)] for n in range(NB + 1)]


def parts(total, cnt, mn):
    if cnt == 1:
        if total >= mn:
            yield (total,)
        return
    x = mn
    while x * cnt <= total:
        for rest in parts(total - x, cnt - 1, x):
            yield (x,) + rest
        x += 2


def AB(lst):
    nmin = lst[0]
    par = nmin & 1
    tot = 0
    for u in range(2 - par, nmin + 1, 2):
        pr = 1
        for n in lst:
            pr *= Cn[n][(n + u) >> 1]
        tot += pr
    tot *= 2
    if par == 0:
        b = 1
        for n in lst:
            b *= Cn[n][n >> 1]
        return tot + b, b
    return tot, 0


def pareto(pts):
    pts.sort(key=lambda z: (-z[0], z[1]))
    out = []
    bmin = None
    for z in pts:
        if bmin is None or z[1] < bmin:
            out.append(z)
            bmin = z[1]
    return out


def one_cell(R):
    """even R: (largest A - B with its list, front of (A, B, list), number of lists, largest A) ; odd R: largest A"""
    best = (0, None)
    pts = []
    n = 0
    amax = (0, None)
    for lst in parts(R, p, 2 - (R & 1)):
        n += 1
        a, b = AB(lst)
        if a - b > best[0]:
            best = (a - b, lst)
        if a > amax[0]:
            amax = (a, lst)
        if R % 2 == 0:
            pts.append((a, b, lst))
    return best, pareto(pts), n, amax


X1, FR, AO, AE, NL = {}, {}, {}, {}, 0
for R in range(2, RMAX + 1):
    best, fr, n, amax = one_cell(R)
    NL += n
    if R % 2 == 0:
        X1[R] = best
        c = Cn[R][R >> 1]
        FR[R] = pareto(fr + [(c, c, (R,))])
        AE[R] = max(c, amax[0])
        assert AE[R] == c
    else:
        AO[R] = amax
print("p = %d: all lists of %d sizes of one parity for every cell of 2 to %d elements: %d lists; seconds %.1f" % (p, p, RMAX, NL, time.time() - t0))
print("largest front of (a, b) for one even cell: %d points" % max(len(v) for v in FR.values()))
sys.stdout.flush()


def n3_ok(V, k, m):
    """V = 2^m (prod a - prod b) as an integer; returns (V <= bound exactly, ratio as a float)"""
    M = m - 2 * (k - 1)
    qe = t["Qe"][M][0] << w
    qo = t["Qo"][M][0] if k >= 2 else 0
    bw = max(qe, qo) << (w * (k - 1))        # (bound * 2^m)^w * 2^w
    lhs = (V ** w) << w
    if bw == 0:
        return V == 0, 0.0
    r = L.root_up(F(lhs, bw), w, 12)
    return lhs <= bw, r / 10 ** 12


def D1(m):
    """D_p(1, m) of Proposition N5 (largest over k of the bound of Lemma N3 at the single m), in the unit C(m, m/2), w-th power"""
    best = 0
    k = 1
    while m - 2 * (k - 1) >= 2 * p - 2:
        M = m - 2 * (k - 1)
        a = t["Qe"][M][0] << w
        if k >= 2:
            a = max(a, t["Qo"][M][0])
        a <<= w * (k - 1)
        best = max(best, a)
        k += 1
    return F(best, t["cw"][m] << w)


# two cells
F2, V2 = {}, {}
for m in range(4, RMAX + 3, 2):
    pts = []
    for R1 in range(2, m // 2 + 1, 2):
        R2 = m - R1
        if R2 > RMAX:
            continue
        for a1, b1, l1 in FR[R1]:
            for a2, b2, l2 in FR[R2]:
                pts.append((a1 * a2, b1 * b2, (l1, l2)))
    full = all(m - R1 <= RMAX for R1 in range(2, m // 2 + 1, 2))
    if not full:
        continue
    F2[m] = pareto(pts)
    ve = max(((a - b, tg) for a, b, tg in F2[m]), default=(0, None))
    vo = (0, None)
    for R1 in range(p, m // 2 + 1, 2):
        R2 = m - R1
        if R2 in AO:
            v = AO[R1][0] * AO[R2][0]
            if v > vo[0]:
                vo = (v, (AO[R1][1], AO[R2][1]))
    V2[m] = max(ve, vo, key=lambda z: z[0]), ve[0], vo[0]
print("two cells formed up to %d elements; largest front of two even cells: %d points; seconds %.1f" % (max(V2), max(len(v) for v in F2.values()), time.time() - t0))
sys.stdout.flush()

# three cells at the sizes asked for
V3 = {}
for m in K3:
    ve = (0, None)
    for R1 in range(2, m - 3, 2):
        Rr = m - R1
        if Rr not in F2 or R1 not in FR:
            continue
        for a1, b1, l1 in FR[R1]:
            for a2, b2, l2 in F2[Rr]:
                v = a1 * a2 - b1 * b2
                if v > ve[0]:
                    ve = (v, (l1,) + l2)
    vo = (0, None)
    for R3 in range(2, m - 2 * p + 1, 2):
        Rr = m - R3
        if Rr in V2 and V2[Rr][2] > 0:
            # two odd cells with Rr elements together
            bo = (0, None)
            for R1 in range(p, Rr // 2 + 1, 2):
                v = AO[R1][0] * AO[Rr - R1][0]
                if v > bo[0]:
                    bo = (v, (AO[R1][1], AO[Rr - R1][1]))
            v = bo[0] * AE[R3]
            if v > vo[0]:
                vo = (v, bo[1] + ((R3,),))
    V3[m] = max(ve, vo, key=lambda z: z[0]), ve[0], vo[0]
print("three cells formed at %s; seconds %.1f" % (K3, time.time() - t0))

print()
print("ONE CELL: exact largest count over all lists (share of C(m, m/2)), Lemma N3's bound Q_e(m)/c_m, ratio, the list")
worst = (0, None)
allok = True
for m in range(2 * p, RMAX + 1, 2):
    V, lst = X1[m]
    ok, r = n3_ok(V, 1, m)
    allok = allok and ok
    if r > worst[0]:
        worst = (r, m)
    if m <= 2 * p + 12 or m % 10 == 0 or m == RMAX:
        print("m = %3d: %.9f  bound %s  ratio %.6f  list %s  not above: %s" % (
            m, V / Cn[m][m >> 1], L.show_root(L.qe_w(t, m), w, 9), r, lst, ok))
print("one cell, every even m from %d to %d: never above the bound: %s ; largest ratio %.6f at m = %d" % (2 * p, RMAX, allok, worst[0], worst[1]))
if p == 5:
    lst4 = [m for m in range(2 * p, RMAX + 1, 2) if X1[m][1] != (4, 4, 4, 4, m - 16)]
    print("sizes where the largest one-cell list is NOT (4,4,4,4,m-16):", lst4)
if p == 7:
    lst4 = [m for m in range(2 * p, RMAX + 1, 2) if X1[m][1] != (4, 4, 4, 4, 4, 4, m - 24)]
    print("sizes where the largest one-cell list is NOT (4,4,4,4,4,4,m-24):", lst4)
for m in BIG:
    best, fr, n, amax = one_cell(m)
    ok, r = n3_ok(best[0], 1, m)
    K = L.KpG(t, 1, 202, he, h)
    print("m = %d (%d lists): exact largest %.9f of C(m, m/2) at %s ; bound of Lemma N3 %s ; ratio %.6f ; not above: %s ; K_p(1; 202) = %s%s" % (
        m, n, best[0] / Cn[m][m >> 1], best[1], L.show_root(L.qe_w(t, m), w, 9), r, ok, L.show_root(max(K), w, 9),
        " ; exact/K = %.6f" % (best[0] / Cn[m][m >> 1] / (L.root_up(max(K), w) / 10 ** 30)) if m >= 202 else " (K is for m >= 202)"))
    sys.stdout.flush()

print()
print("TWO CELLS: exact largest prod a - prod b over all lists (share of C(m, m/2)); all even / two odd ; bound 2^-1 max(Q_e, Q_o)(m-2)/c_m")
worst = (0, None)
allok = True
for m in sorted(V2):
    if m < 2 * p:
        assert V2[m][0][0] == 0
        continue
    (V, tg), ve, vo = V2[m]
    ok, r = n3_ok(V, 2, m)
    allok = allok and ok
    if r > worst[0]:
        worst = (r, m)
    if m <= 2 * p + 8 or m % 10 == 0 or m == max(V2):
        C = Cn[m][m >> 1] if m <= NB else comb(m, m // 2)
        print("m = %3d: %.9f (even cells %.9f, odd cells %.9f)  ratio to the bound %.6f  at %s  not above: %s" % (m, V / C, ve / C, vo / C, r, tg, ok))
print("two cells, every even m from %d to %d: never above the bound: %s ; largest ratio %.6f at m = %d" % (2 * p, max(V2), allok, worst[0], worst[1]))
if p == 5:
    print("two cells: largest value = c_(m-9)/128 (sb's F2) at every even m from 10 to %d: %s" % (
        max(V2), all(V2[m][0][0] * 128 * 2 ** (m - 9) == comb(m - 9, (m - 9) // 2) * 2 ** m for m in V2 if m >= 10)))

print()
print("THREE CELLS at the sizes asked for")
allok = True
for m in sorted(V3):
    (V, tg), ve, vo = V3[m]
    ok, r = n3_ok(V, 3, m)
    allok = allok and ok
    C = comb(m, m // 2)
    print("m = %3d: %.9f (even cells %.9f, with odd cells %.9f)  ratio to the bound %.6f  at %s  not above: %s" % (m, V / C, ve / C, vo / C, r, tg, ok))
print("three cells: never above the bound:", allok)

print()
print("AGAINST PROPOSITION N5 at the single m: largest of one, two (three) cells, D_p(1, m), ratio; which number of cells is the largest")
for m in sorted(V2):
    if m < 2 * p or m > RMAX:
        continue
    C = comb(m, m // 2)
    c = [(X1[m][0], 1), (V2[m][0][0], 2)]
    if m in V3:
        c.append((V3[m][0][0], 3))
    V, kk = max(c)
    Dv = L.root_up(D1(m), w) / 10 ** 30
    if m <= 2 * p + 8 or m % 10 == 0 or m in V3:
        print("m = %3d: one cell %.9f  two %.9f  %s largest at k = %d ; D_p(1, m) = %.9f ; largest/D = %.6f" % (
            m, X1[m][0] / C, V2[m][0][0] / C, ("three %.9f " % (V3[m][0][0] / C)) if m in V3 else "", kk, Dv, V / C / Dv))
sw = [m for m in sorted(V2) if 2 * p <= m <= RMAX and X1[m][0] >= V2[m][0][0]]
print("sizes where one cell is at least two cells:", sw[:6], "... first such size from which it stays:", next((m for m in sw if all(x in sw for x in range(m, RMAX + 1, 2))), None))
print("seconds: %.1f" % (time.time() - t0))
