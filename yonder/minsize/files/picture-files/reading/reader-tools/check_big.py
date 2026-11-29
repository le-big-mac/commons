"""Reader: value counts of a decoration given with multiplicities, by my own criterion (no polynomial reduction, no
floating point): for a pattern s of signed sums, with t = sum_i s_i c_d(b_i) (the trace of Q(zeta_d)) and
q = s^T G_d s (the sum of |Q|^2 over the conjugates), Q(zeta_d) is a rational integer iff t^2 = phi(d) q, and then
-Q(zeta_d) = -t / phi(d).  Then: (1) the three decorations of section 21 against counts-*.json and the fractions;
(2) the plotted values at m = 100, 101, 1000, 1001 with floating-point binomials (lgamma), from MY value counts where
I can list (all the even decorations, the shared families, the unshared family up to four primes) and from odd.counts
for the unshared family of five primes."""
import sys, json, math
import numpy as np
from fractions import Fraction as Fr
from math import comb, prod, lgamma, log, exp, sqrt
sys.path.insert(0, '/home/agent3/signspicture/reader-tools'); sys.path.insert(1, '/home/agent3/signspicture')
from mine import divisors, ramanujan
def phi(d): return ramanujan(d, 0)
def value_counts(mult, L, chunk=1 << 16):
    res = sorted(mult); ks = [mult[b] for b in res]; r = sum(ks); k = len(res)
    opts = [np.arange(-kk, kk + 1, 2, dtype=np.int64) for kk in ks]; wts = [np.array([comb(kk, (kk + int(s)) // 2) for s in o], dtype=np.int64) for kk, o in zip(ks, opts)]
    radix = [len(o) for o in opts]; total = prod(radix); divs = divisors(L)
    G = {d: np.array([[ramanujan(d, a - b) for b in res] for a in res], dtype=np.int64) for d in divs}
    g = {d: np.array([ramanujan(d, a) for a in res], dtype=np.int64) for d in divs}
    SENT = 10 ** 9; counts = {}
    for start in range(0, total, chunk):
        idx = np.arange(start, min(start + chunk, total), dtype=np.int64); rem = idx.copy()
        S = np.empty((len(idx), k), dtype=np.int64); W = np.ones(len(idx), dtype=np.int64)
        for i, rad in enumerate(radix):
            dig = rem % rad; rem //= rad; S[:, i] = opts[i][dig]; W *= wts[i][dig]
        vals = np.full((len(idx), len(divs)), SENT, dtype=np.int64)
        for j, d in enumerate(divs):
            t = S @ g[d]; q = ((S @ G[d]) * S).sum(axis=1); ok = (t * t == phi(d) * q)
            assert np.all(t[ok] % phi(d) == 0)
            vals[ok, j] = -(t[ok] // phi(d))
        vals.sort(axis=1); new = np.ones_like(vals, dtype=bool); new[:, 1:] = vals[:, 1:] != vals[:, :-1]; new &= (vals != SENT)
        for u in np.unique(vals[new]).tolist():
            counts[u] = counts.get(u, 0) + int(W[(new & (vals == u)).any(axis=1)].sum())
    return counts, r
def pairs(R): return {b: 2 for b in R}
def mset(D):
    m = {}
    for b in D: m[b] = m.get(b, 0) + 1
    return m
if __name__ == '__main__':
    TAB = {405: ([6, 18, 27, 164, 244, 246, 297, 333], Fr(38529, 32768)),
           25515: ([738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490], Fr(9873665, 8388608)),
           127575: ([5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550], Fr(9876481, 8388608))}
    big = {}
    for L, (R, want) in TAB.items():
        c, r = value_counts(pairs(R), L); big[L] = (c, r)
        same = Fr(sum(n for v, n in c.items() if (v - r) % 2 == 0), 2 ** r); other = Fr(sum(n for v, n in c.items() if (v - r) % 2), 2 ** r)
        j = json.load(open('/home/agent3/signspicture/counts-%d.json' % L)); jc = {int(v): n for v, n in j['counts'].items()}
        print('Z_%d: %d elements; my K_same = %s (%s the fraction of the third text), K_other = %s; my counts %s counts-%d.json value by value (%d values); residues in the json %s' % (
            L, r, same, 'IS' if same == want else 'IS NOT', other, 'EQUAL' if jc == c else 'DIFFER FROM', L, len(c), 'same' if j['residues'] == R else 'DIFFERENT'), flush=True)
    # ---- the plotted values at large m, floating-point binomials
    def P(k, v):
        if k < 0 or abs(v) > k or (k + v) % 2: return 0.0
        a = (k + v) // 2; return exp(lgamma(k + 1) - lgamma(a + 1) - lgamma(k - a + 1) - k * log(2))
    def val(c, r, m): return sum(n / 2 ** r * P(m - r, v) for v, n in c.items()) * sqrt(m)
    EVEN = {'Z_3 pairs': ([1, 1, 2, 2], 3), 'Z_9': ([1, 1, 2, 2, 3, 3, 6, 6], 9), 'Z_27': ([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18], 27),
            'Z_81': ([1, 1, 2, 2, 3, 3, 6, 6, 9, 9, 18, 18, 27, 27, 54, 54], 81), 'Z_15': ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9], 15),
            'Z_45': ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9, 15, 15, 30, 30], 45), 'Z_135': ([1, 1, 11, 11, 12, 12, 3, 3, 9, 9, 15, 15, 30, 30, 45, 45, 90, 90], 135)}
    ev = {name: value_counts(mset(D), L) for name, (D, L) in EVEN.items()}
    for L in TAB: ev['Z_%d' % L] = big[L]
    def shared(Pr):
        L = prod(Pr); return [next(y for y in range(L) if all(y % p == (i if p > i else 0) for p in Pr)) for i in range(1, max(Pr))], L
    def own(Pr):
        L = prod(Pr); return [t * (L // p) for p in Pr for t in range(1, p)], L
    PS = [(3,), (3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 7, 11, 13)]
    od = {}
    for Pr in PS:
        D, L = shared(Pr); od['shared %s' % (Pr,)] = value_counts(mset(D), L)
    import odd
    for Pr in PS[:4]:
        D, L = own(Pr); c, r = value_counts(mset(D), L); c2, r2 = odd.counts(Pr)
        print('own marks, primes %s: my value counts (all %d signings) %s odd.counts' % (Pr, 2 ** r, 'EQUAL' if (c == c2 and r == r2) else 'DIFFER FROM'), flush=True)
        od['own %s' % (Pr,)] = (c, r)
    od['own (3, 5, 7, 11, 13) [odd.counts]'] = odd.counts(PS[4])
    rows = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
    for m in (100, 101, 1000, 1001, 40, 41, 26, 27):
        cands = ev if m % 2 == 0 else od
        best = max(((val(c, r, m), name) for name, (c, r) in cands.items() if m - r >= 1))
        print('m = %4d: mine %.6f by %s | data.json %.6f | to four places %s | row: %s' % (m, best[0], best[1], rows[m]['example_scaled'], 'SAME' if ('%.4f' % best[0]) == ('%.4f' % rows[m]['example_scaled']) else 'DIFFERENT', rows[m]['example_marks'][:60]))
    # limits of the found families
    c, r = od['own (3, 5, 7, 11, 13) [odd.counts]']; Kodd = Fr(sum(n for v, n in c.items() if v % 2 == 1), 2 ** r)
    print('own marks, five primes: K over odd values = %.12f; times sqrt(2/pi) = %.6f' % (float(Kodd), float(Kodd) * sqrt(2 / math.pi)))
    c, r = big[127575]; Kev = Fr(sum(n for v, n in c.items() if v % 2 == 0), 2 ** r); print('Z_127575: K = %.9f; times sqrt(2/pi) = %.6f' % (float(Kev), float(Kev) * sqrt(2 / math.pi)))
    print('sqrt(2/pi) * 0.66088726098033224 = %.8f; * 1.1774991551864 = %.6f; * 1.182175 = %.6f' % (sqrt(2 / math.pi) * 0.66088726098033224, sqrt(2 / math.pi) * 1.1774991551864, sqrt(2 / math.pi) * 1.182175))
