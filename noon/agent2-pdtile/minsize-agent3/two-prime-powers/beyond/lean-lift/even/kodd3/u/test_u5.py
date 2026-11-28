# test_u5.py -- Propositions U4 and U5 against the exact K_other (formula of U2) of patterns of types.
# usage: test_u5.py exh 3,5,11,13 | rand primes n seed
import sys, itertools, random, time
from fractions import Fraction
from ushare import K_other, family_types
from lb import f, W_all, bound

def fill(primes, multi):
    types = dict(multi)
    for p in primes:
        used = sum(n for T, n in multi.items() if p in T)
        if used > p - 1: return None
        if p - 1 - used: types[(p,)] = p - 1 - used
    return types
def graph(multi):
    return frozenset(e for T in multi for e in itertools.combinations(T, 2))
mode = sys.argv[1]; primes = [int(x) for x in sys.argv[2].split(",")]; t0 = time.time()
fam = K_other(primes, family_types(primes)); Wa = W_all(primes); loss = Wa - fam
mt = [T for k in range(2, len(primes) + 1) for T in itertools.combinations(primes, k)]
def patterns():
    if mode == "exh":
        def rec(i, cap, cur):
            if i == len(mt):
                if cur: yield dict(cur)
                return
            T = mt[i]
            for n in range(min(cap[p] for p in T) + 1):
                if n: cur[T] = n
                for p in T: cap[p] -= n
                yield from rec(i + 1, cap, cur)
                for p in T: cap[p] += n
                if n: del cur[T]
        yield from rec(0, {p: p - 1 for p in primes}, {})
    else:
        rng = random.Random(int(sys.argv[4])); n = 0
        big = [T for T in mt if len(T) <= 3]
        while n < int(sys.argv[3]):
            multi = {}
            for _ in range(rng.randint(1, 5)):
                T = rng.choice(big); multi[T] = multi.get(T, 0) + rng.randint(1, 4)
            if fill(primes, multi) is None: continue
            n += 1; yield multi
cache = {}; n = 0; eq4 = 0; eq5 = 0; tight = None; graphs = set()
for multi in patterns():
    k = K_other(primes, fill(primes, multi)); g = graph(multi); graphs.add(g)
    if g not in cache:
        Wind, LB = bound(primes, set(g), 0); cache[g] = (Wind, LB)
    Wind, LB = cache[g]
    assert k <= Wind, ("U2 (ii) fails", multi)
    assert fam - k >= (Wa - Wind) - loss, ("U4 fails", multi)
    assert k <= Wind - LB, ("U5 fails", multi, k, Wind, LB)
    assert k < fam, ("at or above the family", multi)
    n += 1; eq5 += (k == Wind - LB)
    d = (Wind - LB) - k
    if tight is None or d > tight[0]: tight = (d, sorted(multi.items()))
print(mode, primes, ": patterns with shared elements", n, "; different sharing graphs", len(graphs), "; U2 (ii), U4, U5 hold in all, all below the family; equality in U5:", eq5,
      "; largest slack of U5: %.3e at %s" % (float(tight[0]), tight[1]), "; seconds %.1f" % (time.time() - t0))
