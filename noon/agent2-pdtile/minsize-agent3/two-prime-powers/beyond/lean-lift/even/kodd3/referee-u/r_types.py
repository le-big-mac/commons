# r_types.py -- referee: K_other of decorations single at every prime of the modulus, as a function of the types (U2),
# by conditioning on the state (all +, all -, mixed) of each group of shared elements of one type; then the primes are
# independent.  All patterns of types for 3, 5, 11, 13; the second best; U7 (merges).  Exact fractions.
import sys, itertools, time
from fractions import Fraction as Fr
t0 = time.time()
primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [3, 5, 11, 13]
n = len(primes)
_N = {}
def nsums(edges, state):
    """number of distinct sums over the unshared odd subsets of the flat primes; state: tuple of 0, +1, -1 per prime"""
    key = (edges, state)
    if key in _N: return _N[key]
    flat = [i for i in range(n) if state[i]]
    s = set()
    for k in range(1, len(flat) + 1, 2):
        for S in itertools.combinations(flat, k):
            if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
            s.add(sum(state[i] * primes[i] for i in S))
    _N[key] = len(s)
    return len(s)

def K_of(shared):
    """shared: dict {tuple of prime indices (len >= 2): multiplicity}"""
    TL = [(T, m) for T, m in sorted(shared.items()) if m > 0]
    edges = frozenset(e for T, m in TL for e in itertools.combinations(T, 2))
    used = [sum(m for T, m in TL if i in T) for i in range(n)]
    free = [primes[i] - 1 - used[i] for i in range(n)]
    assert all(x >= 0 for x in free)
    touching = [[j for j, (T, m) in enumerate(TL) if i in T] for i in range(n)]
    acc = {}
    for st in itertools.product((1, -1, 0), repeat=len(TL)):
        pr = Fr(1)
        for (T, m), s in zip(TL, st): pr *= Fr(1, 2 ** m) if s else 1 - Fr(2, 2 ** m)
        if pr == 0: continue
        status = []
        for i in range(n):
            ss = {st[j] for j in touching[i]}
            if not ss: status.append(2)                 # free: flat with either sign
            elif len(ss) == 1 and 0 not in ss: status.append(ss.pop())
            else: status.append(0)                       # dead
        status = tuple(status)
        acc[status] = acc.get(status, 0) + pr
    tot = Fr(0)
    for status, pr in acc.items():
        opts = []
        for i in range(n):
            q = Fr(1, 2 ** free[i])
            if status[i] == 0: opts.append([(0, Fr(1))])
            elif status[i] == 2: opts.append([(1, q), (-1, q), (0, 1 - 2 * q)])
            else: opts.append([(status[i], q), (0, 1 - q)])
        for combo in itertools.product(*opts):
            w = pr
            for s, q in combo: w *= q
            if w: tot += w * nsums(edges, tuple(s for s, q in combo))
    return tot, edges

def f(i): return Fr(1, 2 ** (primes[i] - 2))
def W_ind(edges):
    tot = Fr(0)
    for k in range(1, n + 1, 2):
        for S in itertools.combinations(range(n), k):
            if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
            w = Fr(1)
            for i in S: w *= f(i)
            tot += w
    return tot

mt = [T for k in range(2, n + 1) for T in itertools.combinations(range(n), k)]
def patterns():
    cap = [p - 1 for p in primes]; cur = {}
    def rec(i):
        if i == len(mt):
            yield dict(cur); return
        T = mt[i]
        for m in range(min(cap[j] for j in T) + 1):
            if m: cur[T] = m
            for j in T: cap[j] -= m
            yield from rec(i + 1)
            for j in T: cap[j] += m
            if m: del cur[T]
    yield from rec(0)

fam, _ = K_of({})
print("primes", primes, "family", fam, "= %.12f" % float(fam))
vals = {}
nabove = 0; nwind = 0
for sh in patterns():
    key = tuple(sorted(sh.items()))
    k, edges = K_of(sh)
    vals[key] = k
    if sh:
        if k >= fam: nabove += 1; print("AT OR ABOVE THE FAMILY:", key, k)
        if k > W_ind(edges): nwind += 1; print("ABOVE W_ind:", key, k)
print("patterns:", len(vals), "; with shared elements:", len(vals) - 1, "; at or above the family:", nabove, "; above W_ind(G):", nwind, "; %.1f s" % (time.time() - t0))
name = lambda key: [(tuple(primes[i] for i in T), m) for T, m in key]
srt = sorted(((k, key) for key, k in vals.items() if key), key=lambda x: -x[0])
print("largest with shared elements:")
for k, key in srt[:11]: print("   %s , family minus it = %s (in 2^-25: %s) , %s" % (k, fam - k, (fam - k) * 2 ** 25, name(key)))
print("smallest:", srt[-1][0], "family minus it in 2^-25:", (fam - srt[-1][0]) * 2 ** 25, name(srt[-1][1]))
print("distinct values with shared elements:", len({k for k, key in srt}))
if primes == [3, 5, 11, 13]:
    for a, b in itertools.combinations(range(n), 2):
        print("   one element shared between %d and %d: %s , family minus it in 2^-25: %s" % (primes[a], primes[b], vals[(((a, b), 1),)], (fam - vals[(((a, b), 1),)]) * 2 ** 25))
    print("   two shared between 11 and 13:", vals[(((2, 3), 2),)], "; one shared among 5, 11, 13:", vals[(((1, 2, 3), 1),)])
    # U7's example
    k1 = vals[tuple(sorted({(1, 3): 1, (2, 3): 1}.items()))]; k2 = vals[tuple(sorted({(1, 3): 1, (2, 3): 1, (0, 3): 1}.items()))]
    print("U7: {5,13}+{11,13}: %s = %s/2^25 ; with {3,13} added: %s = %s/2^25" % (k1, k1 * 2 ** 25, k2, k2 * 2 ** 25))
# merges of two elements with disjoint types (a merge is given by the pattern and the unordered pair of types)
nm = 0; nraise = 0; nequal = 0; ex = []
for key, k in vals.items():
    sh = dict(key)
    used = [sum(m for T, m in sh.items() if i in T) for i in range(n)]
    present = [T for T in sh] + [(i,) for i in range(n) if primes[i] - 1 - used[i] > 0]
    for T1, T2 in itertools.combinations(present, 2):
        if set(T1) & set(T2): continue
        new = dict(sh)
        for T in (T1, T2):
            if len(T) > 1:
                new[T] -= 1
                if new[T] == 0: del new[T]
        T3 = tuple(sorted(T1 + T2)); new[T3] = new.get(T3, 0) + 1
        k2 = vals[tuple(sorted(new.items()))]
        nm += 1
        if k2 > k: nraise += 1; ex.append((name(key), [primes[i] for i in T1], [primes[i] for i in T2], k, k2))
        elif k2 == k: nequal += 1
print("merges of two elements with disjoint types:", nm, "; raising K_other:", nraise, "; leaving it equal:", nequal)
for e in ex[:6]: print("   ", e)
print("seconds %.1f" % (time.time() - t0))
