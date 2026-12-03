# Referee n1b: further checks.  (1) the author's table against my rows; (2) exact one-cell maxima at 150..200 against
# sa's Direct(5,1,m) and my term; my term of 25 against sa's Direct(5,2,m); (3) two side numbers of the text;
# (4) Lemma N2 (i), (ii), (iii), (v) list by list; (5) exact maxima for four, five and six cells at small sizes.
import sys, json, time
from fractions import Fraction as F
from math import comb
import rn1lib as L

t0 = time.time()
ONE = 10 ** 30
rows = json.load(open("rn1p2-rows.json"))


def val(x):
    return int(x) if isinstance(x, str) else x


# ---- (1)
print("(1) the author's table n1-table-150-1000.tsv against my rows, every even m from 150 to 1000")
mx = {}
n = 0
with open("../n1/n1-table-150-1000.tsv") as f:
    head = f.readline().rstrip("\n").split("\t")
    for line in f:
        x = line.rstrip("\n").split("\t")
        m = int(x[0])
        r = rows[str(m)]
        n += 1
        for col, key in ((1, "nu0"), (2, "nus"), (3, "D5"), (4, "D25"), (5, "D7"), (7, "u57"), (8, "uw57")):
            d = abs(float(x[col]) - val(r[key]) / ONE)
            mx[head[col]] = max(mx.get(head[col], 0), d)
print("   %d rows; largest difference in each column: %s" % (n, {k: "%.1e" % v for k, v in mx.items()}))

# ---- (2)
t = L.load(5)
w = 4
NB = 200
Cn = [[comb(a, j) for j in range(a + 1)] for a in range(NB + 1)]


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
        for a in lst:
            pr *= Cn[a][(a + u) >> 1]
        tot += pr
    tot *= 2
    if par == 0:
        b = 1
        for a in lst:
            b *= Cn[a][a >> 1]
        return tot + b, b
    return tot, 0


sa = {r["m"]: r for r in json.load(open("../sa/sanum2-10-200.json"))}
print()
print("(2) p = 5, one cell, every even m from 150 to 200: exact largest count over all lists (mine) ; sa's Direct(5,1,m) ; my term")
r5, r25, eq, lists4 = [], [], [], []
for m in range(150, 201, 2):
    best = (0, None)
    for lst in parts(m, 5, 2):
        a, b = AB(lst)
        if a - b > best[0]:
            best = (a - b, lst)
    C = Cn[m][m >> 1]
    mine = val(rows[str(m)]["D5"]) / ONE
    exact = best[0] / C
    sad = sa[m]["g5direct"] * 2 ** m / C
    r5.append((mine / exact, m))
    eq.append((abs(best[0] / 2 ** m - sa[m]["g5direct"]) / sa[m]["g5direct"], m))
    lists4.append(best[1] == (4, 4, 4, 4, m - 16))
    r25.append((val(rows[str(m)]["D25"]) / ONE / (sa[m]["g25direct"] * 2 ** m / C), m))
    if m % 10 == 0:
        print("   m = %d: exact %.9f of C at %s ; sa's Direct(5,1,m)/c_m = %.9f ; my term %.9f ; mine/exact = %.6f" % (m, exact, best[1], sad, mine, mine / exact))
print("   my term of 5 over the exact largest one-cell count: least %.6f at %d, largest %.6f at %d ; never below: %s" % (min(r5)[0], min(r5)[1], max(r5)[0], max(r5)[1], min(r5)[0] >= 1))
print("   exact largest one-cell count against sa's Direct(5,1,m) (a floating point number in its file): relative difference by m:",
      ", ".join("%d: %.1e" % (m, d) for d, m in eq if m % 10 == 0 or d > 1e-9))
print("   the largest list is (4,4,4,4,m-16) at each of these sizes:", all(lists4))
print("   my term of 25 over sa's Direct(5,2,m): least %.6f at %d, largest %.6f at %d" % (min(r25)[0], min(r25)[1], max(r25)[0], max(r25)[1]))
sys.stdout.flush()

# ---- (3)
print()
print("(3) side numbers")
c = lambda r: L.cfrac(r)
two = F(55, 10 ** 7) + F(287, 10 ** 7)
for target, nm in ((F(2, 100) - F(1169, 10 ** 5), "0.02 - 0.01169 (the author's criterion)"),
                   (F(2, 100) - F(1169, 10 ** 5) + two / c(200), "0.02 - (0.01169 - the two terms at 200)"),
                   (F(2, 100) - F(16384, 10 ** 6) + two / c(200), "0.02 - (0.016384 - the two terms at 200), the lighter footing")):
    # c_m < two/target ; c_m ~ sqrt(2/(pi m)) ; search by doubling then bisection on even m (c decreasing)
    lo, hi = 200, 400
    cm = lambda m: F(comb(m, m // 2), 2 ** m)
    while two / cm(hi) <= target:
        lo, hi = hi, hi * 2
    while hi - lo > 2:
        mid = (lo + hi) // 4 * 2
        if two / cm(mid) > target:
            hi = mid
        else:
            lo = mid
    print("   first even m with (0.0000055 + 0.0000287)/c_m above %s: %d" % (nm, hi))
print("   the two terms at 200 in the unit C: %.6f" % float(two / c(200)))
x = c(188) / 1024 / c(202)
K25 = L.root_up(max(L.KpG(t, 5, 202, *L.qhats(t)[:2])), 4) / ONE
print("   c_188/(1024 c_202) = %.9f ; K_5(5; 202) = %.9f ; quotient %.6f" % (float(x), K25, K25 / float(x)))
th5 = F(9, 3) / 4 ** 3
th7 = F(13, 3) / 4 ** 5
print("   theta_5 < 0.2166: %s ; theta_7 < 0.0651: %s" % (th5 < F(2166, 10000) ** 2, th7 < F(651, 10000) ** 2))

# ---- (4)
print()
print("(4) Lemma N2 list by list")
for p, RM in ((5, 120), (7, 90)):
    tp = L.load(p)
    wp = p - 1
    th2 = F(2 * p - 1, 3) / 4 ** (p - 2)
    ne = no = 0
    worst_i = worst_ii = worst_iii = 0.0
    for R in range(p, RM + 1):
        cR = comb(R, R // 2)
        for lst in parts(R, p, 2 - (R & 1)):
            a, b = AB(lst)
            h = lst[-1]
            s = R - h
            ch = comb(h, h // 2)
            if R % 2 == 0:
                ne += 1
                assert (a - b) ** wp <= ch ** wp * tp["The"][s][0], ("N2 (i)", lst)
                assert F(a * a, cR * cR) <= th2, ("N2 (iii)", lst)
                assert 2 * wp <= s and p * s <= wp * R
                worst_iii = max(worst_iii, (a / cR) / float(th2) ** 0.5)
            else:
                no += 1
                assert a ** wp <= ch ** wp * tp["Tho"][s][0], ("N2 (ii)", lst)
                assert a <= cR, ("N2 (ii), a <= c_R", lst)
                assert wp <= s and p * s <= wp * R
    print("   p = %d: (i) and (iii) at each of the %d lists of %d even sizes with at most %d elements, (ii) with a <= c_R at each of the %d lists of odd sizes: asserted ; largest a/(theta_p c_R) = %.6f" % (
        p, ne, p, RM, no, worst_iii))
sys.stdout.flush()

# ---- (5)
print()
print("(5) exact largest prod a - prod b over all lists for k = 2..6 cells at small sizes, against Lemma N3's bound")


def pareto(pts):
    pts.sort(key=lambda z: (-z[0], z[1]))
    out = []
    bmin = None
    for z in pts:
        if bmin is None or z[1] < bmin:
            out.append(z)
            bmin = z[1]
    return out


for p, MM in ((5, int(sys.argv[1]) if len(sys.argv) > 1 else 44), (7, int(sys.argv[2]) if len(sys.argv) > 2 else 40)):
    tp = L.load(p)
    wp = p - 1
    FR, AO, AE = {}, {}, {}
    for R in range(2, MM + 1):
        pts = []
        am = 0
        for lst in parts(R, p, 2 - (R & 1)):
            a, b = AB(lst)
            am = max(am, a)
            if R % 2 == 0:
                pts.append((a, b))
        if R % 2 == 0:
            cR = comb(R, R // 2)
            FR[R] = pareto(pts + [(cR, cR)])
            AE[R] = max(cR, am)
        else:
            AO[R] = am
    # all cells even: fronts ; with odd cells: best products
    Fk = {1: FR}
    # best[j][R] = (largest product of a over j cells with R elements and no odd cell, the same with at least one odd cell)
    best = {1: {R: (AE.get(R, 0), AO.get(R, 0)) for R in range(2, MM + 1)}}
    for k in range(2, 7):
        Fk[k] = {}
        best[k] = {}
        for m in range(2 * k, MM + 1):
            e = o = 0
            for R1 in range(2, m - 2 * (k - 1) + 1):
                Rr = m - R1
                if Rr not in best[k - 1]:
                    continue
                pe, po = best[k - 1][Rr]
                a1e, a1o = AE.get(R1, 0), AO.get(R1, 0)
                e = max(e, pe * a1e)
                o = max(o, po * a1e, pe * a1o, po * a1o)
            best[k][m] = (e, o)
            if m % 2 == 0:
                pts = []
                for R1 in range(2, m - 2 * (k - 1) + 1, 2):
                    Rr = m - R1
                    if Rr not in Fk[k - 1]:
                        continue
                    for a1, b1 in FR[R1]:
                        for a2, b2 in Fk[k - 1][Rr]:
                            pts.append((a1 * a2, b1 * b2))
                Fk[k][m] = pareto(pts)
        worst = (0.0, None)
        ok_all = True
        nm = 0
        for m in range(2 * k, MM + 1, 2):
            ve = max((a - b for a, b in Fk[k][m]), default=0)
            V = max(ve, best[k][m][1])
            M = m - 2 * (k - 1)
            if M < 2 * p - 2:
                assert V == 0, (p, k, m, V)
                continue
            nm += 1
            bw = max(tp["Qe"][M][0] << wp, tp["Qo"][M][0]) << (wp * (k - 1))
            lhs = (V ** wp) << wp
            ok_all = ok_all and lhs <= bw
            r = L.root_up(F(lhs, bw), wp, 12) / 10 ** 12
            if r > worst[0]:
                worst = (r, m)
        print("   p = %d, k = %d: every even m up to %d (%d sizes with a bound above 0): never above: %s ; largest ratio %.6f at m = %s ; largest front %d ; seconds %.1f" % (
            p, k, MM, nm, ok_all, worst[0], worst[1], max((len(v) for v in Fk[k].values()), default=0), time.time() - t0))
        sys.stdout.flush()
print("seconds: %.1f" % (time.time() - t0))
