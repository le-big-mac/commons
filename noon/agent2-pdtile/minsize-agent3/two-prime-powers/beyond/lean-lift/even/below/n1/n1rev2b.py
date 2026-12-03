# n1rev2b.py (n1rev2.py with its line on the old criterion corrected, and two counts added) -- numbers for the revision of result.md (role N).  Writes nothing but its output.
import json, math
from fractions import Fraction as F
from math import comb
import n1lib as L
c = lambda h: F(comb(h, h // 2), 2 ** h)

# (1) sa's two constant terms and where U/c_m would pass 0.02 with the other terms fixed in the unit C(m, m/2)
rows = [l.split('\t') for l in open('../sa/np-star.tsv').read().splitlines()]
head = rows[0]
r200 = [r for r in rows[1:] if r[0] == '200'][0]
Z200 = comb(200, 100)
star200 = F(int(r200[1]), Z200)
circ200 = F(int(r200[head.index('NP° (without Lemma J, J′)')]), Z200)
pats = L.patterns(33)
p3 = [x for x in pats if len(x) >= 3]
three = sum(F(1, 2 ** ((L.G_of(x) - 1) + sum(p - 2 for p, j in x) + 1)) for x in p3)
print('patterns with three primes or more, N <= 33: %d; sum of 2^-(E_min(G)+1) = %.10f (sa\'s table: 0.0000055)' % (len(p3), float(three)))
tail = F(287, 10 ** 7)
for label, const in (('sa\'s two-digit 0.0000055 + 0.0000287', F(55, 10 ** 7) + tail), ('the three-prime sum formed whole + 0.0000287', three + tail)):
    print(label)
    print('   quotients by c_m at 200, 1000, 10000, 40000, 250000:', ' '.join('%.6f' % float(const / c(m)) for m in (200, 1000, 10000, 40000, 250000)))
    for name, at200 in (('U (NP*/C = %.6f at 200)' % float(star200), star200), ('U° (NP°/C = %.6f at 200)' % float(circ200), circ200)):
        rest = at200 - const / c(200)
        lo, hi = 100, 10 ** 6          # m = 2*index; rest + const/c_m increases with m
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if rest + const / c(2 * mid) > F(2, 100):
                hi = mid
            else:
                lo = mid
        print('   %s: the other terms fixed at %.6f of C; first even m with the sum above 0.02: %d' % (name, float(rest), 2 * hi))
    mm = 200
    while const / c(mm) <= F(2, 100) - F(1169, 100000):
        mm += 200
    print('   (the criterion of n1extra.py, the two terms alone against 0.02 - 0.01169: first multiple of 200: %d)' % mm)

# (2) side numbers of part 8
v = c(188) / 1024 / c(202)
print('c_188/(1024 c_202) = %.9f ; 0.001057134081 over it = %.6f' % (float(v), 0.001057134081 / float(v)))
P_ = lambda n, u: F(comb(n, (n + u) // 2), 2 ** n) if (n + u) % 2 == 0 and abs(u) <= n else F(0)
one202 = sum(P_(4, u) ** 4 * P_(186, u) for u in (-4, -2, 2, 4)) / c(202)
print('the list (4,4,4,4,186) at 202: %.9f of C(202,101); over 0.008172523266: %.5f' % (float(one202), float(one202) / 0.008172523266))

# (3) counts of the comparison with sa at 150..200
T = json.load(open('n1-table-150-1000.json'))
sa_rows = [r for r in T if 'saStar' in r]
print('sizes 150..200: %d; nu°(m) below sa\'s NP°/C at %d of them; nu*(m) below sa\'s NP*/C at %d of them' % (
    len(sa_rows), sum(1 for r in sa_rows if r['nu1_over_saCirc'] < 1), sum(1 for r in sa_rows if r['nu2_over_saStar'] < 1)))
print('   least and largest quotients at m:', min((r['nu1_over_saCirc'], r['m']) for r in sa_rows), max((r['nu1_over_saCirc'], r['m']) for r in sa_rows),
      min((r['nu2_over_saStar'], r['m']) for r in sa_rows), max((r['nu2_over_saStar'], r['m']) for r in sa_rows))
print('   table: nu°(1000) = %.12f, nu*(1000) = %.12f (the numbers from 1002 on: 0.015666157077, 0.011350653079)' % (T[-1]['nu1'], T[-1]['nu2']))
big = [r['m'] for r in T if r['m'] >= 202 and r['nu1'] <= 0.015666157077]
big2 = [r['m'] for r in T if r['m'] >= 202 and r['nu2'] <= 0.011350653079]
print('   first even m >= 202 at which the table\'s nu°(m) is at most the number from 1002 on: %s; the same for nu*: %s' % (big[0] if big else None, big2[0] if big2 else None))

# (4) the tables: the lead (Q_o halved), the bound attained for every k, mine against sb's at every m
PP = {((5, 1),): (5, 1), ((5, 2),): (5, 5), ((5, 3),): (5, 9), ((5, 4),): (5, 13), ((7, 1),): (7, 1), ((7, 2),): (7, 7)}
def up(x, w):
    return float(L.root_up(F(-((-x.numerator * 10 ** 40) // x.denominator), 10 ** 40), w))
for p in (5, 7):
    P = L.Prime(p)
    P.prepare()
    w = P.w
    # attained: two cells of p singles and k - 2 cells of one class of two; m = 2p + 2(k-2), M = 2p - 2
    for k in range(2, 41):
        m = 2 * p + 2 * (k - 2)
        value = F(2, 2 ** p) ** 2 * F(1, 2) ** (k - 2)
        bound_w = F(P.NQo[2 * p - 2] * 2 ** (w * (k - 1)), 2 ** (w * m))
        assert value ** w == bound_w, (p, k)
    print('prime %d: the bound of Lemma N3 equals prod a at two cells of %d singles and k - 2 cells of one class of two, k = 2..40 (asserted)' % (p, p))
    # the lead: Q_o halved
    halfO = {M: max(P.sufE[M], P.sufO[M] / 2 ** w) for M in P.sufO}
    for pat, (q, G) in PP.items():
        if q != p or G == 1:
            continue
        Kw = max(F(52, 103) ** (w * (G - 1)) * halfO[102], F(5, 9) ** (w * 51) * halfO[2 * p - 2])
        Kold = P.K(G, 202)[0][1]
        print('   lead, pattern %s (G = %d): with Q_o halved the formula of Proposition N5 would give %.9f at 202 (now %.9f); q^_e(102) = %.9f, q^_o(102)/2 = %.9f' % (
            pat, G, up(Kw, w), up(Kold, w), up(P.sufE[102], w), up(P.sufO[102] / 2 ** w, w)))
    # mine against sb's term at every even m from 202 to 1000
    Gs = sorted(G for pat, (q, G) in PP.items() if q == p)
    usb = {pat: L.u_listed(pat, 202)[0] for pat, (q, G) in PP.items() if q == p}
    usb1000 = {pat: L.u_listed(pat, 1000)[0] for pat, (q, G) in PP.items() if q == p}
    for pat in usb:
        assert usb1000[pat] <= usb[pat]
    worst = 0
    for m in range(202, 1001, 2):
        d = P.D(Gs, m)
        for pat, (q, G) in PP.items():
            if q == p:
                # D^w against (u^2)^(w/2), u at M0 = 1000 (the least of the range, u does not increase with M0)
                assert d[G][0] < usb1000[pat] ** (w // 2), (pat, m)
                worst = max(worst, float(d[G][0] / usb1000[pat] ** (w // 2)) ** (1.0 / w))
    print('   prime %d: my term at m below sb\'s term (taken at M0 = 1000, its least on the range) for each power at every even m from 202 to 1000 (asserted); largest quotient %.4f' % (p, worst))

# (5) which of sb's three numbers gives each of the twelve terms taken at 202, 400, 1002
others = [pat for pat in L.LISTED if pat not in PP]
for M0 in (202, 400, 1002):
    kinds = {}
    for pat in others:
        kinds.setdefault(L.u_listed(pat, M0)[1][2], []).append(pat)
    print('M0 = %d: the twelve terms by the number that gives them:' % M0, {k: len(v) for k, v in kinds.items()}, '; not the third number:', [x for k, v in kinds.items() if k != 'merged' for x in v])
# (6) what the lead would take off nu°(202)
print('the lead, sum of the four differences at 202: %.9f' % ((0.001057134081 - 0.000554626) + (0.000068674349 - 0.000036030) + (0.000004461276 - 0.000002341) + (0.000017208130 - 0.000009241)))
