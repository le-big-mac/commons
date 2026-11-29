"""agent3, 29 November 2026.  A table from oddbest-a/b/c.json: for each odd m, the count from single primes alone,
U(m) * 2^m with U(m) = sum over the odd primes p <= m of 2^-(p-2) * P(S_(m-p+1) = 1); the count of the system found;
and, for m <= 61, a ceiling for every system of singles on a squarefree modulus: U(m) plus the shares of all the
events of the sets of an odd number (three or more) of primes that fit (sum of (p - 1) at most m - 1), added as if every such
family could be compatible at once and no two events overlapped."""
import json, sys
from math import comb
from itertools import product
from fractions import Fraction as Fr
from design2 import primes_upto
def P_(k, v):
    if k < 0 or abs(v) > k or (k + v) % 2: return Fr(0)
    return Fr(comb(k, (k + v) // 2), 2 ** k)
def U(m, P=None): return sum(Fr(2, 2 ** (p - 1)) * P_(m - p + 1, 1) for p in (P or primes_upto(m)))
def event(m, F):
    used = sum(p - 1 for p in F); rest = m - used; tot = Fr(0)
    for v in product((1, -1), repeat=len(F)): tot += Fr(1, 2 ** used) * P_(rest, sum(v))
    return tot
def ceiling(m):
    P = primes_upto(m); tot = U(m); n = 0
    def grow(F, used, start):
        nonlocal tot, n
        for i in range(start, len(P)):
            p = P[i]
            if used + p - 1 > m - 1: break
            F2 = F + [p]
            if len(F2) >= 3 and len(F2) % 2: tot += event(m, F2); n += 1
            grow(F2, used + p - 1, i + 1)
    grow([], 0, 0)
    return tot, n
if __name__ == '__main__':
    rows = []
    for f in ('oddbest-a.json', 'oddbest-b.json', 'oddbest-c.json'): rows += json.load(open(f))
    _d = json.load(open('picture-data-before.json')); pic = {r['m']: r for r in (_d if isinstance(_d, list) else _d['rows'])}
    out = []
    print('| m | single primes alone | system found | ceiling for systems of singles | found, as a share | found, times √m | the picture before, times √m | sets of an odd number (three or more) of primes that fit |')
    print('|---|---|---|---|---|---|---|---|')
    for r in rows:
        m = r['m']; c = int(r['bad']); u = U(m) * 2 ** m; assert u.denominator == 1
        if m <= 61: ce, n = ceiling(m); ce = ce * 2 ** m; assert ce.denominator == 1; ces = str(int(ce)) + (' (attained)' if int(ce) == c else ''); ns = str(n)
        else: ce = None; ces = '—'; ns = '—'
        old = pic[m]['example_value'] * 2 ** m if m in pic else None
        r2 = dict(r); r2['single_primes_alone'] = str(int(u)); r2['ceiling_systems'] = (str(int(ce)) if ce is not None else None); out.append(r2)
        if m <= 33:
            print('| %d | %d | %d | %s | %s | %.6f | %s | %s |' % (m, int(u), c, ces, r['share'], r['scaled'], '%.6f' % pic[m]['example_scaled'], ns))
        assert c >= int(u) and (ce is None or c <= int(ce))
    json.dump(out, open('oddbest.json', 'w'), indent=1)
    print('rows:', len(out), '; every found count lies between the count from single primes alone and the ceiling (where computed)')
