"""inner.py -- the inner sums of Lemma 5 (beta), (gamma) on the odd primes up to PMAX, by a pass over the primes
(coefficient of x^0 in a product of Laurent polynomials; floating point, all terms positive).
(beta)  S1(Y0)       = sum over the M with a relation, M minus Y0 inside the primes >= 5, of z(M) f(M minus Y0)    (bound B')
(gamma) S2(y, y', s) = sum over the M containing y, y' with a relation, of z(M) f(M minus {y, y', s})              (bound B)
The class 'M minus R inside the primes >= 5' contains the text's class 'above s' for every s.
usage: inner.py PMAX"""
import sys, itertools, time
import numpy as np
PMAX = int(sys.argv[1])
V = [p for p in range(3, PMAX + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
tot = sum(V); L = 2 * tot + 1; t0 = time.time()
fv = {p: 2.0 ** (-(p - 2)) for p in V}
def mul(arr, p, wgt, zero=True):
    """multiply by (zero ? 1 : 0) + wgt (x^p + x^-p)"""
    new = arr.copy() if zero else np.zeros_like(arr)
    new[p:] += wgt * arr[:-p]; new[:-p] += wgt * arr[p:]
    return new
def base(excl):
    arr = np.zeros(L); arr[tot] = 1.0
    for o in V:
        if o >= 5 and o not in excl: arr = mul(arr, o, fv[o])
    return arr
best1 = (0.0, None); n1 = 0
for Y0 in itertools.combinations(V, 3):
    arr = base(Y0)
    for r in Y0: arr = mul(arr, r, 1.0)
    s1 = (arr[tot] - 1.0) / 2; n1 += 1
    if s1 > best1[0]: best1 = (s1, Y0)
print("odd primes up to", PMAX, ":", len(V), "primes ; 3-sets:", n1, "; largest S1 = %.8f at Y0 =" % best1[0], best1[1], "(bound B' = 0.23856520) ; %.0f s" % (time.time() - t0), flush=True)
best2 = (0.0, None); n2 = 0
for y, y2 in itertools.combinations(V, 2):
    for s in V:
        if s in (y, y2): continue
        arr = base((y, y2, s))
        arr = mul(arr, y, 1.0, zero=False); arr = mul(arr, y2, 1.0, zero=False); arr = mul(arr, s, 1.0)
        s2 = arr[tot] / 2; n2 += 1
        if s2 > best2[0]: best2 = (s2, (y, y2, s))
print("triples ({y, y'}, s):", n2, "; largest S2 = %.8f at (y, y', s) =" % best2[0], best2[1], "(bound B = 0.20435013) ; %.0f s" % (time.time() - t0))
