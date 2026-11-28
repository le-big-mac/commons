# more.py -- (1) the criterion of Proposition U4 for sets of primes; (2) every merge on the patterns of 3, 5, 11, 13;
# (3) the undecided patterns for the primes up to 17.   usage: more.py crit | merge | p17
import sys, itertools
from fractions import Fraction
from ushare import K_other, family_types

def f(p): return Fraction(1, 2 ** (p - 2))
def W_all(primes):
    a = Fraction(1); b = Fraction(1)
    for p in primes: a *= 1 + f(p); b *= 1 - f(p)
    return (a - b) / 2
def W_pair(primes, p, q):
    return f(p) * f(q) * W_all([r for r in primes if r not in (p, q)])   # odd sets containing p and q: odd rest
def SQ(primes5):
    a = Fraction(1)
    for p in primes5: a *= 1 + f(p)
    return Fraction(1, 2) + a - 1 - sum(f(p) * f(q) for p, q in itertools.combinations(primes5, 2)) / 2
def fill(primes, multi):
    types = dict(multi)
    for p in primes:
        used = sum(n for T, n in multi.items() if p in T)
        if used > p - 1: return None
        if p - 1 - used: types[(p,)] = p - 1 - used
    return types

mode = sys.argv[1]
if mode == "crit":
    for primes in ([3, 5, 11, 13], [3, 5, 7], [3, 5, 7, 11], [3, 5, 7, 11, 13], [3, 5, 7, 11, 17], [3, 5, 7, 11, 13, 17], [3, 5, 7, 11, 13, 17, 19], [3, 5, 7, 11, 13, 17, 19, 23]):
        fam = K_other(primes, family_types(primes)); loss = W_all(primes) - fam
        room = SQ(primes[1:]) - fam
        bad = [(p, q) for p, q in itertools.combinations(primes, 2) if W_pair(primes, p, q) <= loss]
        worst = min((W_pair(primes, p, q), (p, q)) for p, q in itertools.combinations(primes, 2))
        print(primes, ": family", fam, "= %.13f" % float(fam))
        print("    Loss = W_all - family = %s = %.6e ; SQ - family = %s = %.6e ; smallest f_p/4 = %.3e (rigidity at every prime: %s)"
              % (loss, float(loss), room, float(room), float(f(primes[-1]) / 4), room < f(primes[-1]) / 4))
        print("    smallest weight of the odd sets through a pair: %.6e at %s ; pairs NOT excluded by U4: %s" % (float(worst[0]), worst[1], bad))
elif mode == "merge":
    primes = [3, 5, 11, 13] if len(sys.argv) < 3 else [int(x) for x in sys.argv[2].split(",")]
    mt = [T for k in range(2, len(primes) + 1) for T in itertools.combinations(primes, k)]
    def rec(i, cap, cur):
        if i == len(mt):
            yield dict(cur); return
        T = mt[i]
        for n in range(min(cap[p] for p in T) + 1):
            if n: cur[T] = n
            for p in T: cap[p] -= n
            yield from rec(i + 1, cap, cur)
            for p in T: cap[p] += n
            if n: del cur[T]
    pats = list(rec(0, {p: p - 1 for p in primes}, {}))
    key = lambda types: tuple(sorted((T, n) for T, n in types.items() if n))
    K = {}
    for multi in pats:
        t = fill(primes, multi); K[key(t)] = K_other(primes, t)
    nm = 0; up = 0; eq = 0; small = None
    for multi in pats:
        t = fill(primes, multi); k0 = K[key(t)]
        present = [T for T, n in t.items() if n]
        for T1, T2 in itertools.combinations(present, 2):
            if set(T1) & set(T2): continue
            t2 = dict(t); t2[T1] -= 1; t2[T2] -= 1
            T3 = tuple(sorted(T1 + T2)); t2[T3] = t2.get(T3, 0) + 1
            k1 = K[key(t2)]; nm += 1
            if k1 > k0: up += 1; print("  a merge that RAISES K_other:", key(t), "->", key(t2), k0, k1)
            elif k1 == k0: eq += 1
            if k1 < k0 and (small is None or k0 - k1 < small[0]): small = (k0 - k1, key(t), key(t2))
    print("primes", primes, ": patterns", len(pats), "; merges of two elements with disjoint types:", nm, "; K_other raised:", up, "; unchanged:", eq, "; lowered:", nm - up - eq)
    print("  smallest drop:", small[0], "= %.3e" % float(small[0]), "from", small[1], "to", small[2])
elif mode == "p17":
    primes = [3, 5, 7, 11, 13, 17]
    fam = K_other(primes, family_types(primes))
    print("primes", primes, "family", fam, "= %.15f" % float(fam))
    for m in range(1, 13):
        k = K_other(primes, fill(primes, {(13, 17): m}))
        print("  %2d elements shared between 13 and 17 (no other shared element): family minus K_other = %s = %.6e  %s" % (m, fam - k, float(fam - k), "POSITIVE" if fam > k else "NOT POSITIVE"))
