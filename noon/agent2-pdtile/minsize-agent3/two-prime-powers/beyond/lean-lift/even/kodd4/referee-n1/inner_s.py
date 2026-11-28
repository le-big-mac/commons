"""inner_s.py -- as inner.py, but with the text's own class: M minus R inside the primes ABOVE s (the class of the proof's addresses).
usage: inner_s.py PMAX"""
import sys, itertools, time
import numpy as np
PMAX = int(sys.argv[1])
V = [p for p in range(3, PMAX + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
tot = sum(V); L = 2 * tot + 1; t0 = time.time()
fv = {p: 2.0 ** (-(p - 2)) for p in V}
def mul(arr, p, wgt, zero=True):
    new = arr.copy() if zero else np.zeros_like(arr)
    new[p:] += wgt * arr[:-p]; new[:-p] += wgt * arr[p:]
    return new
def base(excl, s):
    arr = np.zeros(L); arr[tot] = 1.0
    for o in V:
        if o > s and o not in excl: arr = mul(arr, o, fv[o])
    return arr
best1 = (0.0, None); n1 = 0
for Y0 in itertools.combinations(V, 3):
    for s in Y0:
        arr = base(Y0, s)
        for r in Y0: arr = mul(arr, r, 1.0)
        s1 = (arr[tot] - 1.0) / 2; n1 += 1
        if s1 > best1[0]: best1 = (s1, Y0, s)
print("odd primes up to", PMAX, ":", len(V), "primes ; (3-set, s):", n1, "; largest sum = %.8f at" % best1[0], best1[1:], "(bound B' = 0.23856520) ; %.0f s" % (time.time() - t0), flush=True)
best2 = (0.0, None); n2 = 0
for y, y2 in itertools.combinations(V, 2):
    for s in V:
        if s in (y, y2): continue
        arr = base((y, y2, s), s)
        arr = mul(arr, y, 1.0, zero=False); arr = mul(arr, y2, 1.0, zero=False); arr = mul(arr, s, 1.0)
        s2 = arr[tot] / 2; n2 += 1
        if s2 > best2[0]: best2 = (s2, (y, y2, s))
print("({y, y'}, s):", n2, "; largest sum = %.8f at (y, y', s) =" % best2[0], best2[1], "(bound B = 0.20435013) ; %.0f s" % (time.time() - t0))
