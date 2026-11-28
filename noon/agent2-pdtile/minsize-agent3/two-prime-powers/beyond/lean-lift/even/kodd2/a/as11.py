"""The whole decoration D of shape (S11) on Z_(3M), 3 not dividing M: b1 = 1, b2 = 2 (mod 3), the others = 0 (mod 3); D mod M is the
decoration E with its two marked elements made by the generators of atest.py / atarget.py.  K_other(D) is computed from the definition
on Z_(3M) and compared with [T] SQ(P), P the primes of M (Theorem B), [T0] strict unless ..., and [ACC] 1/2 + sum_p part_p + sum_(e composite)(A_e + B_e/2)
(the accounting of Proposition S with the true terms, from E = D° and E* = D*).
usage: as11.py kind M p seed seconds cap     kind: generic | c3 | comp"""
import sys, time
from math import gcd
from collections import Counter
from fractions import Fraction as Fr
import numpy as np
from alib import Dec, divisors, pfac, vp, nrows
import atest, atarget
def f(p): return Fr(1, 2**(p - 2))
def SQ(P):
    x = Fr(1)
    for p in P: x *= 1 + f(p)
    return Fr(1, 2) + x - 1 - sum(f(P[a]) * f(P[b]) for a in range(len(P)) for b in range(a + 1, len(P))) / 2
def lift(x, c3, M):
    for y in range(x % M, 3 * M, M):
        if y % 3 == c3: return y
kind = sys.argv[1]; M = int(sys.argv[2]); p = int(sys.argv[3]); seed = int(sys.argv[4]); secs = float(sys.argv[5]); cap = int(sys.argv[6])
assert M % 3 != 0
rng = np.random.default_rng(seed); t0 = time.time(); st = Counter(); best = (Fr(0), None); nf = 0
P = sorted(pfac(M)); bound = SQ(P)
while time.time() - t0 < secs:
    mult, b1, b2 = atest.gen(M, p, rng, cap // 4) if kind == 'generic' else atarget.gen(kind, M, p, rng, cap // 4)
    ms = dict(mult); ms[b2] -= 1; ms[b1] -= 1
    if ms[b1] < 0 or ms[b2] < 0: continue
    multD = Counter()
    for x, n in ms.items():
        if n > 0: multD[lift(x, 0, M)] += n
    multD[lift(b1, 1, M)] += 1; multD[lift(b2, 2, M)] += 1
    if nrows(multD) > cap: continue
    DD = Dec(3 * M, dict(multD)); K = DD.K(False); r = DD.r
    E = Dec(M, mult); M2 = gcd(M, (b1 - b2) % M)
    m2 = dict(mult); m2[b2] -= 1; mstar = Counter()
    for x, n in m2.items():
        if n > 0: mstar[x % M2] += n
    S = Dec(M2, dict(mstar))
    tot = Fr(1, 2)
    for q, b in pfac(M).items():
        tot += E.K(False, [q**i for i in range(0, b + 1)])
    for e in divisors(M2):
        if e > 1: tot += S.prob(S.new_at(e) & S.par(e, True)) / 2
    for e in divisors(M):
        if len(pfac(e)) >= 2: tot += E.prob(E.new_at(e) & E.par(e, False))
    st['decorations'] += 1; st[f'elements {r}'] += 1
    if K > tot: nf += 1; print("FAIL ACC", 3 * M, sorted(multD.items()), K, tot, flush=True)
    if K > bound: nf += 1; print("FAIL T", 3 * M, sorted(multD.items()), K, bound, flush=True)
    if K == tot: st['[ACC] with equality'] += 1
    if K == bound: st['[T] with equality'] += 1
    if K > best[0]: best = (K, sorted(multD.items()))
print("args:", sys.argv[1:], f"; {time.time()-t0:.0f} s; SQ(P) = {bound} = {float(bound):.6f}")
for k_ in sorted(st, key=lambda s: (not s.startswith('elements'), len(s), s)): print(f"  {k_}: {st[k_]}")
print(f"  largest K_other: {best[0]} = {float(best[0]):.6f} at {best[1]}")
print("FAILURES:", nf)
