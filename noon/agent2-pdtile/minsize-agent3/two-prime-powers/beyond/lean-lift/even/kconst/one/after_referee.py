"""Checks made after the referee's report (single decorations; the largest values of two quantities over the runs of
test_P.py, which did not print them)."""
from fractions import Fraction as Fr
import random
from dec import K, values, NOV, prime_factors, cells
def show(L, D, note):
    s, o, per = K(L, D); r = len(D)
    n1 = sum(1 for b in D if b % 3 == 1); n2 = sum(1 for b in D if b % 3 == 2)
    t = 'EE' if n1 % 2 == 0 and n2 % 2 == 0 else ('OO' if n1 % 2 and n2 % 2 else 'mixed')
    print(f"{note}: Z_{L} D={D} r={r} type {t} (n_1={n1}, n_2={n2}): K_same {s}; credited: " + "; ".join(f"d={d}: same {a}, other {b}" for d, (a, b) in per.items() if (a or b) and d > 1))
def new_at(L, D, d):
    val = values(L, D); v = val[d]; new = v != NOV
    for p in prime_factors(d): new &= val[d // p] != v
    return Fr(int(new.sum()), 2**len(D))
show(9, [0, 0, 0, 1, 3, 4, 6, 7], "the referee's second row of the brief's tables (mixed, Z_9, 8 elements)")
show(15, [1, 4, 5, 7, 13], "1/16 at 15 in the parity of r, type mixed (the brief's decoration)")
show(15, [2, 3, 6, 7, 9], "1/16 at 15 in the parity of r, type OO (the brief's decoration)")
D105 = [15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 35, 70]
print(f"Z_105, the twelve elements: P(v_105 new at 105) = {new_at(105, D105, 105)}, k = {cells(105, D105, 105)}, bound of Lemma C 1/512")
# the runs of test_P.py again (same seed, same builder): largest K_same and largest share of the event of Lemma P' (k = 1 form)
import test_P as TP
rng = random.Random(5); bestK = (Fr(0), None); bestP = {}
for p, L, rmax in [(5, 15, 15), (5, 15, 15), (7, 21, 15), (5, 45, 14), (5, 105, 13), (7, 105, 13), (5, 75, 14)]:
    seen = set()
    for _ in range(400):
        D = TP.build(p, L, rng, rmax)
        if tuple(D) in seen: continue
        seen.add(tuple(D))
        ks = K(L, D)[0]
        if ks > bestK[0]: bestK = (ks, (L, D))
        r = len(D); val = values(L, D)
        for q in prime_factors(L):
            if q >= 5:
                v = val[3 * q]; ev = (v != NOV) & ((v - r) % 2 == 0) & (val[3] != v); sh = Fr(int(ev.sum()), 2**r)
                if sh > bestP.get(q, (Fr(0), None))[0]: bestP[q] = (sh, (L, D))
print(f"test_P.py's decorations again: largest K_same {bestK[0]} = {float(bestK[0]):.6f} at {bestK[1]}")
for q in sorted(bestP): print(f"   largest share of (v_3p exists, = r, != v_3) for p = {q}: {bestP[q][0]} at {bestP[q][1]}")
