# Referee: an attempt to BUILD a decoration of shape (S11) on a squarefree modulus with K_other above U(L'):
# climbs (move, add, drop, double an element; change b_1 or b_2) from random starts and from the family's members.
import sys, time, random
from fractions import Fraction as Fr
from ref import *
L, rmax, seed, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rng = random.Random(seed); Lp = L//3; Q = pf(Lp); Ub = U(Q)
cache = {}
def val(D):
    key = tuple(sorted(D))
    if key not in cache: cache[key] = K(list(key), L)[1]
    return cache[key]
def start():
    if rng.random() < 0.5:
        use = [x for x in Q if rng.random() < 0.8]
        D = [1 + 3*rng.randrange(Lp), 2 + 3*rng.randrange(Lp)] + [(L//x)*t for x in use for t in range(1, x)]
        if rng.random() < 0.5: D[0] = L//3 if (L//3) % 3 == 1 else 2*L//3; D[1] = L - D[0]
    else:
        D = [1 + 3*rng.randrange(Lp), 2 + 3*rng.randrange(Lp)] + [3*rng.randrange(Lp) for _ in range(rng.randint(0, rmax-2))]
    return D[:rmax]
def move(D):
    D = list(D); m = rng.randrange(6)
    if m == 0: D[0] = 1 + 3*rng.randrange(Lp)
    elif m == 1: D[1] = 2 + 3*rng.randrange(Lp)
    elif m == 2 and len(D) > 2: D[rng.randrange(2, len(D))] = 3*rng.randrange(Lp)
    elif m == 3 and len(D) < rmax: D.append(3*rng.randrange(Lp))
    elif m == 4 and len(D) > 2: D.pop(rng.randrange(2, len(D)))
    elif m == 5 and 2 < len(D) < rmax: D.append(D[rng.randrange(2, len(D))])
    return D
t0 = time.time(); best = (Fr(0), None); starts = 0; above = 0
while time.time() - t0 < secs:
    D = start(); cur = val(D); starts += 1; stall = 0
    while stall < 60 and time.time() - t0 < secs:
        E = move(D); v = val(E)
        if v >= cur:
            stall = 0 if v > cur else stall + 1
            D, cur = E, v
        else: stall += 1
    if cur > best[0]: best = (cur, sorted(D))
above = sum(1 for v in cache.values() if v > Ub); eq = sum(1 for v in cache.values() if v == Ub)
print("climb on Z_%d, shape (S11), at most %d elements, seed %d: %d decorations evaluated by all signings, %d starts" % (L, rmax, seed, len(cache), starts))
print("  U(L') =", Ub, "; largest K_other", best[0], float(best[0]), best[1], "; number ABOVE U(L'):", above, "; equal to it:", eq)
