"""perk.py -- the count (alpha) of Lemma 5, k by k: for every R, the sum over the (M, relation) with #(M minus R) = k of f(M minus R)
(M minus R inside the primes >= 5 up to PMAX), against the text's bound for that k:
 (beta)  R = Y0, any part of R in M:        k = 1: F5 ;  k >= 2: (7*2^(k-1)/4) Q5 F5^(k-2)/(k-2)!
 (gamma) R = {y, y', s}, y and y' in M:      k = 1: F5 ;  k >= 2: (2^(k+1)/4)  Q5 F5^(k-2)/(k-2)!
floating point, all terms positive.   usage: perk.py PMAX"""
import sys, itertools, time, math
import numpy as np
PMAX = int(sys.argv[1]); K = 7
V = [p for p in range(3, PMAX + 1, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]
tot = sum(V); L = 2 * tot + 1; t0 = time.time()
fv = {p: 2.0 ** (-(p - 2)) for p in V}
F5 = 0.158730039405; Q5 = 0.016605616607
bb = [None, F5] + [7 * 2 ** (k - 1) / 4 * Q5 * F5 ** (k - 2) / math.factorial(k - 2) for k in range(2, K + 1)]
bg = [None, F5] + [2 ** (k + 1) / 4 * Q5 * F5 ** (k - 2) / math.factorial(k - 2) for k in range(2, K + 1)]
def mulO(arr, p, wgt):
    new = arr.copy()
    new[1:, p:] += wgt * arr[:-1, :-p]; new[1:, :-p] += wgt * arr[:-1, p:]
    return new
def mulR(arr, p, zero=True):
    new = arr.copy() if zero else np.zeros_like(arr)
    new[:, p:] += arr[:, :-p]; new[:, :-p] += arr[:, p:]
    return new
def base(excl):
    arr = np.zeros((K + 1, L)); arr[0, tot] = 1.0
    for o in V:
        if o >= 5 and o not in excl: arr = mulO(arr, o, fv[o])
    return arr
mx1 = [0.0] * (K + 1); at1 = [None] * (K + 1); n1 = 0
for Y0 in itertools.combinations(V, 3):
    arr = base(Y0)
    for r in Y0: arr = mulR(arr, r)
    n1 += 1
    for k in range(1, K + 1):
        s = arr[k, tot] / 2
        if s > mx1[k]: mx1[k] = s; at1[k] = Y0
print("odd primes up to", PMAX, ":", len(V), "primes ; (beta): 3-sets", n1)
for k in range(1, K + 1): print("  k = %d: largest sum %.3e at %s ; text's bound %.3e ; %s" % (k, mx1[k], at1[k], bb[k], "ok" if mx1[k] <= bb[k] else "ABOVE THE BOUND"))
mx2 = [0.0] * (K + 1); at2 = [None] * (K + 1); n2 = 0
for y, y2 in itertools.combinations(V, 2):
    for s in V:
        if s in (y, y2): continue
        arr = base((y, y2, s)); arr = mulR(arr, y, zero=False); arr = mulR(arr, y2, zero=False); arr = mulR(arr, s)
        n2 += 1
        for k in range(1, K + 1):
            v = arr[k, tot] / 2
            if v > mx2[k]: mx2[k] = v; at2[k] = (y, y2, s)
print("(gamma): ({y, y'}, s)", n2)
for k in range(1, K + 1): print("  k = %d: largest sum %.3e at %s ; text's bound %.3e ; %s" % (k, mx2[k], at2[k], bg[k], "ok" if mx2[k] <= bg[k] else "ABOVE THE BOUND"))
print("%.0f s" % (time.time() - t0))
