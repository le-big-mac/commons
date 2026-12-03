# Referee, second look: the table of Remark (e) by my own library: tau* (26..60) and tau with one bound left out at a time
from fractions import Fraction as Fr
import rlib as L
S1A = Fr(34766, 10 ** 7)
orig_three, orig_omega, orig_F2 = L.three, L.omega, L.F2
L.NSTOP = False
def no_d(m, pat, k, N, hsize=None):
    b1, b2, b3 = orig_three(m, pat, k, N, hsize)
    return b1, b2, b1
def no_c(m, pat, k, N, hsize=None):
    b1, b2, b3 = orig_three(m, pat, k, N, hsize)
    return b1, b1, b3
def omega_no7(pat, k, e7=True):
    return orig_omega(pat, k, False)
def run(name):
    ts = {m: L.tau_star(m)[0] for m in range(26, 61, 2)}
    above = [m for m in ts if ts[m] > S1A]
    first = next(m for m in range(26, 200, 2) if L.tau(m)[0] <= S1A)
    print('%-22s tau* > 0.0034766 at m = %s (of 26..60); least m with tau(m) <= 0.0034766: %d; tau*(34) = %.7f, tau*(40) = %.7f, tau(56) = %.7f' % (
        name, above, first, float(ts[34]), float(ts[40]), float(L.tau(56)[0])))
    return ts, L.tau(56)[0]
base, b56 = run('as in the text')
L.three = no_d; run('without Lemma 3 (d)'); L.three = orig_three
L.three = no_c; t, t56 = run('without Lemma 3 (c)'); L.three = orig_three
print('   without Lemma 3 (c): tau*(m) for m = 34..60 and tau(56) the same as in the text: %s' % (all(t[m] == base[m] for m in range(34, 61, 2)) and t56 == b56))
print('   without Lemma 3 (c): tau*(m) for m = 26..32 the same too: %s' % all(t[m] == base[m] for m in range(26, 33, 2)))
L.omega = omega_no7; run('without Lemma E7'); L.omega = orig_omega
L.F2 = lambda m: (Fr(1), None); run('without Lemma 4 (c)'); L.F2 = orig_F2
# where Lemma 3 (d) carries: T(m; d*) with and without it, by pattern
def name(pat):
    return '*'.join(('%d' % p if j == 1 else '%d^%d' % (p, j)) for p, j in pat)
for m in (34, 36, 40, 44):
    L.three = orig_three
    w = {pat: L.Tmax(m, pat)[0] for pat in L.LIST18}
    L.three = no_d
    wo = {pat: L.Tmax(m, pat)[0] for pat in L.LIST18}
    L.three = orig_three
    diffs = sorted(((wo[p] - w[p], p) for p in L.LIST18 if wo[p] != w[p]), reverse=True)
    tot = sum(d for d, p in diffs)
    print('m = %d: without Lemma 3 (d) the listed terms grow by %.7f in all: %s' % (m, float(tot), ', '.join('%s %.7f' % (name(p), float(d)) for d, p in diffs)))
# the bound of Lemma 3 (d) itself at small sizes
P57, P5 = ((5, 1), (7, 1)), ((5, 1),)
print('Lemma 3 (d) at {5,7}, one cell, N = 10, for m = 10..30:', ['%d: %s' % (m, L.three(m, P57, 1, 10)[2]) for m in range(10, 31, 2)])
print('Lemma 3 (d) at 5, one cell, N = 5, for m = 10..18:', ['%d: %s' % (m, L.three(m, P5, 1, 5)[2]) for m in range(10, 19, 2)])
