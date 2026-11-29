"""After the referee's report: (1) xbar*(26), xbar*(28), xbar*(30) with the EXACT xi*(m) = t_m - c_m read from the
lines "t_m <=" of quarter/one/rec3-240.out (w1_bounds.py had read the decimals of the lines "xi =" and added 1e-8);
(2) the wall check of statement 7 again with these exact values, and the counts of failing pairs when the texts'
better bounds for ten and twelve elements (Remark 6.1 of quarter/three: x <= 5/64, 153/2048) are used in the chain;
(3) the referee's example on Z_45 for the naming in Lemma D.     usage: after_referee.py U"""
import sys, runpy
from fractions import Fraction as Fr
import w1_bounds as w
U = sys.argv[1]
exact = {}
for line in open(w.REC):
    t = line.split()
    if len(t) > 5 and t[0] == 'm' and t[1] == '=' and t[3] == 't_m' and t[4] == '<=' and '/' in t[5]:
        m = int(t[2]); tm = Fr(t[5])
        if m % 2 == 0:
            exact[m] = tm - w.c(m)
        else:
            exact[m] = tm
changed = []
for m in sorted(exact):
    if m in w.XI and w.XI[m] != exact[m]:
        changed.append((m, float(w.XI[m] - exact[m])))
    w.XI[m] = exact[m]
print('xi*(m) replaced by the exact t_m - [m even] c_m for', len(exact), 'sizes; sizes where w1_bounds.py had another value (its value minus the exact one):',
      [(m, '%.3e' % d) for m, d in changed])
print('exact xi*(26), xi*(28), xi*(30):', exact[26], exact[28], exact[30])
sys.argv = ['wall_check.py', '30', '100', U]
g = runpy.run_path('wall_check.py')
X = g['X']
print()
for n in (10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30):
    print('xbar*(%d) = %s = %.10f' % (n, X[n], float(X[n])))
print('c_r + xbar*(r) <= 5/16 for every even 10 <= r <= 30:', all(w.c(r) + X[r] <= Fr(5, 16) for r in range(10, 31, 2)),
      '; largest:', max((float(w.c(r) + X[r]), r) for r in range(10, 31, 2)))
# the chain with Remark 6.1 of quarter/three for ten and twelve elements
OLD = dict(g['OLD']); OLD[10] = Fr(5, 64); OLD[12] = Fr(153, 2048)
Y = g['Y']; S1 = g['S1']; Uf = g['U']; N = g['N']
def count(pgf):
    fails = 0; worst = None
    for n1 in range(2, N + 1, 2):
        for n2 in range(n1, N + 1, 2):
            lhs = g['t1'](n1, n2) + Uf + w.c(n1) * w.c(n2) * S1 + (1 + S1) * pgf(n1, n2)
            room = S1 - lhs
            if room < 0: fails += 1
            if (n1, n2) != (2, 2) and (worst is None or room < worst[2]): worst = (n1, n2, room)
    return fails, worst
Yo = {n: min(Y[n], OLD[n]) for n in OLD}
f1, w1_ = count(lambda a, b: g['pg_depth'](a, b, OLD, Yo))
f2, w2_ = count(lambda a, b: g['pg_crude'](a, b, OLD))
print('the chain with x(10) <= 5/64, x(12) <= 153/2048 (Remark 6.1 of quarter/three), U = %s: Lemma D: %d pairs fail, worst %.6f at (%d, %d); crude product: %d pairs fail, worst %.6f at (%d, %d)'
      % (U, f1, float(w1_[2]), w1_[0], w1_[1], f2, float(w2_[2]), w2_[0], w2_[1]))
if U == '0.0183225':
    import test_w1 as t
    w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
    B1 = [39, 10, 37, 38, 42, 35]; B2 = [27, 24, 33, 15, 12, 6]; M = 45
    I1 = t.analyse(B1, M); I2 = t.analyse(B2, M); h1 = t.masks(I1); h2 = t.masks(I2)
    num = 0
    for (m1, z1), c1 in h1.items():
        if m1 == 0: continue
        for (m2, z2), c2 in h2.items():
            if m1 & m2 and not (z1 and z2): num += c1 * c2
    pG = Fr(num, I1.N * I2.N)
    def bound(s, d): return s.h * d.x + s.x * (d.z + d.x) + (w.c(s.n) - s.h) * d.y * (1 if s.depth >= 1 else 0)
    print()
    print('Z_45, B1 = %s (depth %d; h, x, y, z = %s, %s, %s, %s), B2 = %s (depth %d; h, x, y, z = %s, %s, %s, %s)'
          % (B1, I1.depth, I1.h, I1.x, I1.y, I1.z, B2, I2.depth, I2.h, I2.x, I2.y, I2.z))
    print('P(G) = %s = %d/4096; bound with B1 as s: %s = %s/4096; with B2 as s: %s = %s/4096'
          % (pG, pG * 4096, bound(I1, I2), bound(I1, I2) * 4096, bound(I2, I1), bound(I2, I1) * 4096))
