"""Does the wall pass with W1's layer bounds?  For even n1 <= n2 <= N:
   t1 + U + c1*c2*S1 + (1 + S1) * PG  <=  S1 ?
 PG = max over which class is the shallower (s) of  x_s*c_d + x_s*x_d + h_s*x_d + (c_s - h_s)*y_d   (Lemma D),
 and for comparison the crude  x1*c2 + c1*x2 + x1*x2.
 x*(n) = 0 (n <= 4), 1/32 (n = 6, 8), xbar*(n) (10 <= n <= NMAX), xi*(n) + 0.118569 beyond (quarter/one's chain);
 y*(n) = 0 (n <= 8), min(0.014671, x*(n)) beyond;  h*(n) = the bound of Lemma C (c_(n-2)/2 for small n; 0 for n = 2).
 U is a HYPOTHESIS here (role W2): 0.0183225 is proved in e1 for n1, n2 in {2, 4} only.
 arguments: NMAX N U"""
import sys
from fractions import Fraction as Fr
import w1_bounds as w
NMAX = int(sys.argv[1]); N = int(sys.argv[2]); U = Fr(sys.argv[3])
w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
X = {2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)}
for n in range(10, NMAX + 1, 2):
    tot = w.xi(n)
    for q in w.primes_upto(n):
        pv, _ = w.psi(q, n)
        lev = (n - 1) // (q - 1)
        dv = (lev - 1) * Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else Fr(0)
        tot += pv + dv
    old = w.xi(n) + Fr(118569, 1000000)
    X[n] = min(tot, old); w.XBAR[n] = X[n]
for n in range(NMAX + 2, N + 1, 2):
    X[n] = w.xi(n) + Fr(118569, 1000000)
OLD = {n: (X[n] if n <= 8 else w.xi(n) + Fr(118569, 1000000)) for n in X}
# the table's sharper W'(m) of quarter/one for m <= 26
WP = {10: Fr(19, 256), 12: Fr(165, 2048), 14: Fr(367, 4096), 16: Fr(119, 1024), 18: Fr(961, 8192), 20: Fr(3869, 32768),
      22: Fr(3877, 32768), 24: Fr(7763, 65536), 26: Fr(248587, 2097152)}
for n in WP: OLD[n] = w.xi(n) + WP[n]
Y = {n: (Fr(0) if n <= 8 else min(Fr(14671, 1000000), X[n])) for n in X}
H = {n: w.hstar(n)[0] for n in X}     # Lemma C, computed (it is c_(n-2)/2 for 4 <= n <= 26; printed below where it is not)
S1 = Fr(4, 3) * (Fr(1, 8) + U)
def t1(n1, n2): return sum(w.P(n1, v) * w.P(n2, v) for v in range(-min(n1, n2), min(n1, n2) + 1) if v != 0)
def pg_depth(a, b, X, Y):
    f = lambda s, d: X[s] * w.c(d) + X[s] * X[d] + H[s] * X[d] + (w.c(s) - H[s]) * Y[d]
    return max(f(a, b), f(b, a))
def pg_crude(a, b, X): return X[a] * w.c(b) + w.c(a) * X[b] + X[a] * X[b]
print('U = %.7f   S1 = S - 1 = %.6f   NMAX = %d  N = %d' % (float(U), float(S1), NMAX, N))
print('h*(n) differs from c_(n-2)/2 at n =', [(n, round(float(H[n]), 6), round(float(w.c(n - 2) / 2), 6)) for n in sorted(H) if n >= 4 and H[n] != w.c(n - 2) / 2][:12])
print('x*(n):', ', '.join('%d: %.5f' % (n, float(X[n])) for n in sorted(X) if n <= 40))
print('the chain of quarter/one, xi*(n) + W\'(n) (0.118569 beyond 26):', ', '.join('%d: %.5f' % (n, float(OLD[n])) for n in sorted(OLD) if 10 <= n <= 40))
for name, pgf in (('A. W1 bounds x*, with the depth (Lemma D)', lambda a, b: pg_depth(a, b, X, Y)),
                  ('B. W1 bounds x*, crude product', lambda a, b: pg_crude(a, b, X)),
                  ('C. the texts\' chain xi* + W\' for n >= 10, with the depth (Lemma D)', lambda a, b: pg_depth(a, b, OLD, {n: min(Y[n], OLD[n]) for n in OLD})),
                  ('D. the texts\' chain xi* + W\' for n >= 10, crude product', lambda a, b: pg_crude(a, b, OLD))):
    fails = []; worst = None; npairs = 0
    for n1 in range(2, N + 1, 2):
        for n2 in range(n1, N + 1, 2):
            npairs += 1
            lhs = t1(n1, n2) + U + w.c(n1) * w.c(n2) * S1 + (1 + S1) * pgf(n1, n2)
            room = S1 - lhs
            if room < 0: fails.append((n1, n2, float(room)))
            if (n1, n2) != (2, 2) and (worst is None or room < worst[2]): worst = (n1, n2, room)
    print('%s: %d pairs, %d fail; least room (other than (2,2), where it is 0): %.6f at (%d, %d)' % (name, npairs, len(fails), float(worst[2]), worst[0], worst[1]))
    if fails:
        print('   failing pairs (n1, n2, room):', ' '.join('(%d,%d,%.4f)' % f for f in fails[:60]), '...' if len(fails) > 60 else '')
print('rows: n1 n2  t1  c1c2  PG(A)  room(A)   for some pairs')
for n1, n2 in [(2, 6), (4, 6), (6, 6), (6, 8), (8, 8), (2, 10), (6, 10), (10, 10), (10, 12), (12, 12), (14, 14), (16, 16), (18, 18), (20, 20), (26, 26), (30, 30)]:
    if n2 > N: continue
    pg = pg_depth(n1, n2, X, Y)
    lhs = t1(n1, n2) + U + w.c(n1) * w.c(n2) * S1 + (1 + S1) * pg
    print('  %2d %2d  %.6f  %.6f  %.6f  %+.6f' % (n1, n2, float(t1(n1, n2)), float(w.c(n1) * w.c(n2)), float(pg), float(S1 - lhs)))
