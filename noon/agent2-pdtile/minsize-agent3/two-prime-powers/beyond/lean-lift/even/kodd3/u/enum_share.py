# enum_share.py -- exact K_other (by Lemma U1's formula, ushare.py) of decorations with the single structure at every
# prime and shared elements.   usage: enum_share.py E1 | E2 seed n | E3 | E4
import sys, itertools, random, time
from fractions import Fraction
from ushare import K_other, family_types, check_types

def f(p): return Fraction(1, 2 ** (p - 2))

def fill(primes, multi):
    """multi: dict of types with two primes or more; returns the full type dict, or None if a prime is over capacity"""
    types = dict(multi)
    for p in primes:
        used = sum(n for T, n in multi.items() if p in T)
        if used > p - 1: return None
        if p - 1 - used: types[(p,)] = p - 1 - used
    return types

def all_patterns(primes):
    mt = [T for k in range(2, len(primes) + 1) for T in itertools.combinations(primes, k)]
    def rec(i, cap, cur):
        if i == len(mt):
            yield dict(cur); return
        T = mt[i]
        mx = min(cap[p] for p in T)
        for n in range(mx + 1):
            if n: cur[T] = n
            for p in T: cap[p] -= n
            yield from rec(i + 1, cap, cur)
            for p in T: cap[p] += n
            if n: del cur[T]
    yield from rec(0, {p: p - 1 for p in primes}, {})

def show(primes, fam, k, multi):
    return "%s = %.12f, family minus it = %s = %.3e, shared types %s" % (k, float(k), fam - k, float(fam - k), multi)

mode = sys.argv[1]; t0 = time.time()
if mode == "E1":
    primes = [3, 5, 11, 13]
    fam = K_other(primes, family_types(primes))
    print("E1: every decoration with the single structure at 3, 5, 11, 13 (all types of shared elements); family", fam)
    res = []; n = 0
    for multi in all_patterns(primes):
        n += 1
        if not multi: continue
        k = K_other(primes, fill(primes, multi))
        res.append((k, sorted(multi.items())))
    res.sort(key=lambda x: -x[0])
    print("patterns in all (the family among them):", n, "; with shared elements:", len(res))
    print("number at or above the family:", sum(1 for k, m in res if k >= fam))
    print("the ten largest with shared elements:")
    for k, m in res[:10]: print("  ", show(primes, fam, k, m))
    print("the smallest:", show(primes, fam, res[-1][0], res[-1][1]))
    vals = sorted({k for k, m in res}, reverse=True)
    print("distinct values with shared elements:", len(vals), "; largest", vals[0], "; family minus largest =", fam - vals[0], "= 19/2^25:", fam - vals[0] == Fraction(19, 2 ** 25))
elif mode == "E2":
    seed = int(sys.argv[2]); nrand = int(sys.argv[3])
    primes = [3, 5, 7, 11, 13]
    fam = K_other(primes, family_types(primes))
    print("E2: single structure at 3, 5, 7, 11, 13; family", fam, "= %.12f" % float(fam))
    res = []
    mt = [T for k in range(2, 6) for T in itertools.combinations(primes, k)]
    for T in mt:
        for n in range(1, min(T)):
            k = K_other(primes, fill(primes, {T: n})); res.append((k, [(T, n)]))
    n1 = len(res)
    rng = random.Random(seed)
    while len(res) < n1 + nrand:
        multi = {}
        for _ in range(rng.randint(2, 6)):
            T = rng.choice(mt); multi[T] = multi.get(T, 0) + rng.randint(1, 3)
        types = fill(primes, multi)
        if types is None: continue
        res.append((K_other(primes, types), sorted(multi.items())))
    res.sort(key=lambda x: -x[0])
    print("patterns with one shared type:", n1, "; random patterns with two to six shared types (seed %d):" % seed, nrand)
    print("number at or above the family:", sum(1 for k, m in res if k >= fam))
    for k, m in res[:6]: print("  ", show(primes, fam, k, m))
elif mode in ("E3", "E4"):
    primes = [3, 5, 7, 11, 13, 17, 19, 23] if mode == "E3" else [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    fam = K_other(primes, family_types(primes))
    print(mode, ": single structure at", primes, "; family", fam, "= %.15f" % float(fam))
    res = []
    pairs = list(itertools.combinations(primes, 2))
    if mode == "E4": pairs = [T for T in pairs if T[0] + T[1] >= 28]
    for T in pairs:
        ms = sorted({1, 2, T[0] - 1}) if mode == "E3" else [1]
        for m in ms:
            if m > T[0] - 1: continue
            k = K_other(primes, fill(primes, {T: m}))
            w = f(T[0]) * f(T[1])
            res.append((fam - k, T, m, w))
            print("  pair %s, %d shared: family minus it = %.6e = %.6f * f_p f_q" % (T, m, float(fam - k), float((fam - k) / w)), flush=True)
    if mode == "E3":
        for T in itertools.combinations(primes, 3):
            for m in sorted({1, T[0] - 1}):
                k = K_other(primes, fill(primes, {T: m}))
                res.append((fam - k, T, m, None))
        for T in itertools.combinations(primes, 4):
            k = K_other(primes, fill(primes, {T: 1})); res.append((fam - k, T, 1, None))
        rng = random.Random(5); nr = 0
        mt = [T for kk in range(2, 5) for T in itertools.combinations(primes[3:], kk)]
        while nr < 300:
            multi = {}
            for _ in range(rng.randint(1, 5)):
                T = rng.choice(mt); multi[T] = multi.get(T, 0) + rng.randint(1, 4)
            types = fill(primes, multi)
            if types is None: continue
            res.append((fam - K_other(primes, types), tuple(sorted(multi.items())), 0, None)); nr += 1
    res.sort(key=lambda x: x[0])
    print("patterns:", len(res), "; number with family minus it <= 0:", sum(1 for x in res if x[0] <= 0))
    print("smallest margins (family minus K_other):")
    for d, T, m, w in res[:8]: print("   %.6e  type %s  shared %s" % (float(d), T, m))
    rat = [(float(d / w), T, m) for d, T, m, w in res if w]
    print("pairs: smallest and largest (family minus K_other)/(f_p f_q):", min(rat), max(rat))
print("seconds %.1f" % (time.time() - t0))
