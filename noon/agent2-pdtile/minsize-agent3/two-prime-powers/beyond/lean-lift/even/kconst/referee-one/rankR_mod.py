# Lemma R for larger g (165, 1155, ...): ranks by elimination modulo two large primes (numpy), A(O) in the rank form
#   p in A(O)  iff  rk_g(O) < sum over x of rk_(g/p)(O_x)
# (equivalent to the definition by (1.3); the two forms agreed on every set of rankR.py).
# A rank modulo a prime is at most the rank over Q; the two primes must agree, else the set is reported.
# usage: rankR_mod.py g seed budget
import sys, time, random
import numpy as np
from core import redtab, factor
from rankR import structured

PRIMES = (2147483647, 2147483629)


def rank_mod(rows, P):
    M = np.array(rows, dtype=np.int64) % P
    if M.size == 0:
        return 0
    r = 0
    nrow, ncol = M.shape
    for col in range(ncol):
        piv = None
        nz = np.nonzero(M[r:, col])[0]
        if len(nz) == 0:
            continue
        piv = r + nz[0]
        if piv != r:
            M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, col]), P - 2, P)
        M[r] = (M[r] * inv) % P
        others = np.nonzero(M[:, col])[0]
        others = others[others != r]
        if len(others):
            M[others] = (M[others] - (M[others, col][:, None] * M[r][None, :]) % P) % P
        r += 1
        if r == nrow:
            break
    return r


def rank2(rows):
    a = rank_mod(rows, PRIMES[0])
    b = rank_mod(rows, PRIMES[1])
    return a, a == b


g = int(sys.argv[1])
rnd = random.Random(int(sys.argv[2]))
budget = float(sys.argv[3])
t0 = time.time()
T = redtab(g)
n = eq = fail = disagree = 0
byA = {}
seen = set()
while time.time() - t0 < budget:
    O = frozenset(structured(g, rnd))
    if O in seen:
        continue
    seen.add(O)
    Os = sorted(O)
    rk, ok = rank2([T[y] for y in Os])
    A = []
    for p in factor(g):
        gp = g // p
        Tp = redtab(gp)
        s = 0
        for x in range(p):
            Ox = sorted({y % gp for y in Os if y % p == x})
            if Ox:
                rr, ok2 = rank2([Tp[y] for y in Ox])
                ok = ok and ok2
                s += rr
        if rk < s:
            A.append(p)
    n += 1
    if not ok:
        disagree += 1
    need = 1 + sum(p - 2 for p in A)
    byA[tuple(A)] = byA.get(tuple(A), 0) + 1
    if rk == need:
        eq += 1
    if rk < need:
        fail += 1
        print("FAIL", Os, rk, A)
print("g = %d: %d shaped and random sets (ranks modulo two primes; A(O) in the rank form): equality %d; FAIL %d; the two primes disagree %d; sets by A(O): %s; %.0f s" % (
    g, n, eq, fail, disagree, dict(sorted(byA.items())), time.time() - t0))
