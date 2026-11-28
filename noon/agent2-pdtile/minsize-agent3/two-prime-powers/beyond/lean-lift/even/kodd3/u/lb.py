# lb.py -- Proposition U5: for a decoration with the single structure at every prime of the set and sharing graph G,
#   K_other(D) <= W_indep(G) - LB(G),   LB(G) = sum_j ( E[loss(2^{U_j})] - E[loss(union_{i<j} 2^{U_i cap U_j})] ),
# U_1, ..., U_k the maximal independent sets of G; the expectations are the FAMILY's (product law), exact fractions.
# For every nonempty graph G on the pairs not excluded by Proposition U4 the program checks  W_indep(G) - LB(G) < family.
# usage: lb.py 3,5,7,11,13,17,19,23 [part nparts]
import sys, itertools, time
from fractions import Fraction
import numpy as np
from ushare import K_other, family_types

def f(p): return Fraction(1, 2 ** (p - 2))
def W_all(primes):
    a = Fraction(1); b = Fraction(1)
    for p in primes: a *= 1 + f(p); b *= 1 - f(p)
    return (a - b) / 2

_cache = {}
def exp_loss(cubes):
    """E over the family's law of (#odd flat sets S with S inside some cube) - (#distinct sums sum_{p in S} e_p p)"""
    cubes = [frozenset(c) for c in cubes]
    cubes = frozenset(c for c in cubes if not any(c < d for d in cubes))
    if cubes in _cache: return _cache[cubes]
    V = sorted(set().union(*cubes)) if cubes else []
    tot = Fraction(0)
    for k in range(4, len(V) + 1):
        for F in itertools.combinations(V, k):
            Fs = set(F)
            sets = set()
            for c in cubes:
                g = sorted(Fs & c)
                for j in range(1, len(g) + 1, 2):
                    sets.update(itertools.combinations(g, j))
            if len(sets) < 2: continue
            sets = sorted(sets)
            idx = {p: i for i, p in enumerate(F)}
            A = np.zeros((len(sets), k), dtype=np.int64)
            for i, S in enumerate(sets): A[i, [idx[p] for p in S]] = 1
            E = np.array(list(itertools.product((1, -1), repeat=k)), dtype=np.int64)
            sums = (E * np.array(F, dtype=np.int64)) @ A.T
            sums.sort(axis=1)
            distinct = 1 + (sums[:, 1:] != sums[:, :-1]).sum(axis=1)
            loss = int((len(sets) - distinct).sum())
            if loss:
                w = Fraction(1)
                for p in V: w *= (f(p) / 2) if p in Fs else (1 - f(p))
                tot += loss * w
    _cache[cubes] = tot
    return tot

def max_indep(primes, edges):
    n = len(primes); ind = []
    for mask in range(1 << n):
        S = [primes[i] for i in range(n) if mask >> i & 1]
        if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
        ind.append(frozenset(S))
    return [S for S in ind if not any(S < T for T in ind)], ind

def bound(primes, edges, order=0):
    mx, ind = max_indep(primes, edges)
    mx.sort(key=lambda U: (-len(U), sorted(U)) if order == 0 else (len(U), sorted(U)))
    Wind = Fraction(0)
    for S in ind:
        if len(S) % 2 == 1:
            w = Fraction(1)
            for p in S: w *= f(p)
            Wind += w
    LB = Fraction(0)
    for j, U in enumerate(mx):
        LB += exp_loss([U])
        if j: LB -= exp_loss([mx[i] & U for i in range(j)])
    return Wind, LB

if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1].split(",")]
    part, nparts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    t0 = time.time()
    fam = K_other(primes, family_types(primes)); Wa = W_all(primes); loss = Wa - fam
    assert exp_loss([primes]) == loss, "the loss of the whole cube must be W_all - family"
    und = [(p, q) for p, q in itertools.combinations(primes, 2) if f(p) * f(q) * W_all([r for r in primes if r not in (p, q)]) <= loss]
    print("primes", primes, "; family", fam, "; Loss = %.6e" % float(loss), "; pairs not excluded by U4:", und)
    worst = None; nfail = 0; ng = 0; fails = []
    for mask in range(1, 1 << len(und)):
        if mask % nparts != part: continue
        edges = {und[i] for i in range(len(und)) if mask >> i & 1}
        best = None
        for order in (0, 1):
            Wind, LB = bound(primes, edges, order)
            m = fam - (Wind - LB)
            if best is None or m > best[0]: best = (m, Wind, LB)
            if m > 0: break
        ng += 1
        if best[0] <= 0: nfail += 1; fails.append(sorted(edges))
        if worst is None or best[0] < worst[0]: worst = (best[0], sorted(edges), best[1], best[2])
    print("part %d of %d: graphs checked: %d ; graphs with W_indep - LB >= family (NOT excluded): %d %s" % (part, nparts, ng, nfail, fails[:20]))
    print("smallest margin family - (W_indep - LB): %.6e at edges %s (W_all - W_indep = %.6e, Loss - LB = %.6e)" % (float(worst[0]), worst[1], float(Wa - worst[2]), float(loss - worst[3])))
    print("seconds %.1f" % (time.time() - t0))
