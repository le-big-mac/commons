"""The part of Theorem A that rests on the weights: for decorations with 2 or 4 elements in each of the classes
1, 2 modulo 3, the expected number u_A of values = r (mod 2) met at some d with 9 not dividing d but not at 1 or 3
is at most U_1* (sums_small.out); and K_same(D) <= 1 + t_1 + U_1* + c c (K_same(D') - 1).  usage: test_uA.py seed count"""
import sys, random
import numpy as np
from fractions import Fraction as Fr
from tools import *
seed = int(sys.argv[1]); count = int(sys.argv[2]); rnd = random.Random(seed)
U = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
def crt(L, conds):
    while True:
        x = rnd.randrange(L)
        if all(x % m == a % m for m, a in conds): return x
def gen():
    L = rnd.choice([15, 45, 75, 105, 105, 135, 225, 315, 21, 63, 35 * 3, 165]); M = L
    while M % 3 == 0: M //= 3
    qs = [p for p in (5, 7, 11) if M % p == 0]; q = rnd.choice(qs); A = rnd.randrange(q)
    n1 = rnd.choice([2, 2, 2, 4]); n2 = rnd.choice([2, 2, 2, 4]); k = rnd.randrange(4)
    one = lambda t: [crt(L, [(3, t), (q, A if rnd.random() < .8 else rnd.randrange(q))])]
    D = (one(1) * n1 if rnd.random() < .7 else [x for _ in range(n1) for x in one(1)]) + (one(2) * n2 if rnd.random() < .7 else [x for _ in range(n2) for x in one(2)])
    room = 14 - len(D)
    if k == 0:               # singles on the axes of another prime, pairs for q
        for Bc in range(1, q):
            if Bc != A and room >= 2: D += [crt(L, [(3, 0), (q, Bc)])] * 2; room -= 2
    elif k == 1:             # single elements in the class 0 (odd structures)
        for _ in range(rnd.randint(0, room)): D.append(crt(L, [(3, 0)])); room -= 1
    elif k == 2:             # few residues, with repetition
        res = [crt(L, [(3, 0)]) for _ in range(rnd.randint(1, 4))]
        for _ in range(rnd.randint(0, room)): D.append(rnd.choice(res))
    else:                    # one element in every nonzero class of q or of another prime, multiples of 3
        p = rnd.choice(qs)
        for Bc in range(1, p):
            if room >= 1: D.append(crt(L, [(3, 0), (p, Bc)])); room -= 1
    return L, D
best = Fr(0); arg = None; n = 0; bestK = Fr(0); argK = None; pos = 0; fail = 0
cc = {2: Fr(1, 2), 4: Fr(3, 8)}
for it in range(count):
    L, D = gen(); r = len(D)
    if r > 14: continue
    S = signs(r); idx = list(range(r)); c = {t: [i for i in idx if D[i] % 3 == t] for t in (0, 1, 2)}
    V = allvalues(S, D, L); par = lambda v: (v - r) % 2 == 0; n += 1
    cntD = count_distinct([(ex & par(v), v) for ex, v in V.values()])
    cntA = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d % 9])
    cnt13 = count_distinct([(ex & par(v), v) for d, (ex, v) in V.items() if d in (1, 3)])
    N = 1 << r; K = Fr(int(cntD.sum()), N); t1 = Fr(int(cnt13.sum()), N) - 1; uA = Fr(int(cntA.sum()), N) - 1 - t1
    D0 = [D[i] // 3 for i in c[0]]; Vp = {d: value(S, D0, c[0], d) for d in divisors(L // 3)}
    Kp = Fr(int(count_distinct([(ex & par(v), v) for ex, v in Vp.values()]).sum()), N)
    pos += uA > 0
    if uA > U or K > 1 + t1 + U + cc[len(c[1])] * cc[len(c[2])] * (Kp - 1): fail += 1; print("FAIL", L, D, uA, K)
    if uA > best: best = uA; arg = (L, sorted(D))
    if K > bestK: bestK = K; argK = (L, sorted(D))
print(f"seed {seed}: {n} decorations, u_A > 0 in {pos}, failures {fail}; largest u_A = {best} = {float(best):.6f} at {arg}; U_1* = {float(U):.6f}; largest K_same = {bestK} = {float(bestK):.6f} at {argK}")
