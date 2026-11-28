# Referee: C2 (c) and C4's gain on LARGER decorations of shape (S11) (15 to 21 elements) on Z_1155, Z_1365, Z_2145,
# Z_165, Z_195, Z_105 by listing all signings (big.py): "joint singles" (one element in each nonzero class modulo
# each prime used, classes of different primes on shared elements), with and without a few changes.
import sys, time, random
from fractions import Fraction as Fr
from ref import *
from big import K_big
from test_c2 import gen_joint

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time(); n = 0; fails = 0; eq = 0; byL = {}
while time.time() - t0 < secs:
    L, rlo, rhi = rng.choice([(1155, 15, 20), (1365, 15, 19), (2145, 15, 19), (165, 15, 21), (195, 15, 21), (105, 15, 21)])
    D = gen_joint(rng, L, rhi)
    if not (rlo <= len(D) <= rhi): continue
    Lp = L // 3; Q = pf(Lp)
    res = K_big(D, L)
    ko = res['K_other']
    Ub = U(Q)
    gain = Fr(0)
    for p in Q:
        nn = [sum(1 for b in D if b % p == t) for t in range(1, p)]
        if any(x != 1 for x in nn): gain += f(p)/4
    n += 1
    ok = ko <= Ub - gain
    if not ok: fails += 1
    if ko == Ub: eq += 1
    if L not in byL or ko > byL[L][0]: byL[L] = (ko, Ub, sorted(D))
    print(("ok  " if ok else "FAIL"), L, len(D), "K_other", ko, float(ko), "U(L')", Ub, "bad-prime gain", gain, sorted(D), flush=True)
print("seed", seed, "decorations", n, "failures", fails, "equal to U(L')", eq)
for L in sorted(byL): print("  largest on Z_%d:" % L, byL[L][0], float(byL[L][0]), "U =", byL[L][1], byL[L][2])
