# t_kind.py MODE SEED SECONDS -- referee: systems of the kind of apart/apart.md, built literally from its definition
# (L a product of different odd primes; for every prime p of L exactly p - 1 elements not divisible by p, one in each
# nonzero class: the set A_p).  The criterion of the text's paragraph on the kind is evaluated from the sets A_p:
#   65526 exactly when 3, 5, 7, 11, 13, 17 are primes of L, A_3, A_5, A_7 are pairwise disjoint, A_11 and A_13 avoid
#   A_3 u A_5, and the one element outside A_3 u A_5 u A_13 belongs to A_11.
# MODE exact: counted from the definition (rt19.exact through chk19.check), and by the rule of apart.md, part 1
#             (the union of the events E(T, e) over the compatible sets T): asserted equal.
# MODE search: counted by the rule only; from random systems, exchanges of one element of one A_p are kept when the
#              count does not fall.
import sys
import time
import random
from itertools import combinations
import numpy as np
import rt19 as R
import chk19

MODE, SEED, SECONDS = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(SEED)
t0 = time.time()
ALL = list(range(19))
_cs = {}


def cs_of(p, Ap):
    key = (p, Ap)
    if key not in _cs:
        if len(_cs) > 150:     # 2 MiB each; the first run kept 3000 and ran into the 2 GB limit (k-exact-301.err)
            _cs.clear()
        _cs[key] = R.const_sign(Ap)
    return _cs[key]


TOT = 2 * R.popcounts() - 19


def rule_count(primes, A):
    bad = np.zeros(R.NS, dtype=bool)
    for r in (1, 3, 5):
        for T in combinations(primes, r):
            if any(A[a] & A[b] for a, b in combinations(T, 2)):
                continue
            flat = np.ones(R.NS, dtype=bool)
            s = np.zeros(R.NS, dtype=np.int64)
            for p in T:
                c = cs_of(p, A[p])
                flat &= c != 0
                s += c * p
            bad |= flat & (TOT == s)
    return 2 * int(bad.sum())


def criterion(primes, A):
    if not all(p in primes for p in (3, 5, 7, 11, 13, 17)):
        return False
    if A[3] & A[5] or A[3] & A[7] or A[5] & A[7]:
        return False
    a35 = A[3] | A[5]
    if A[11] & a35 or A[13] & a35:
        return False
    out = [x for x in ALL if x not in a35 | A[13]]
    assert len(out) == 1
    return out[0] in A[11]


def second(primes, A):
    """the same with the one element outside A_3 u A_5 u A_13 NOT in A_11 (the referee's list for 65524, in the kind)"""
    if not all(p in primes for p in (3, 5, 7, 11, 13, 17)):
        return False
    if A[3] & A[5] or A[3] & A[7] or A[5] & A[7]:
        return False
    a35 = A[3] | A[5]
    if A[11] & a35 or A[13] & a35:
        return False
    out = [x for x in ALL if x not in a35 | A[13]]
    return out[0] not in A[11]


def system(primes, A):
    parts = []
    for p in primes:
        labs = list(range(1, p))
        rng.shuffle(labs)
        res = [0] * 19
        for x, l in zip(sorted(A[p]), labs):
            res[x] = l
        parts.append((res, p))
    return R.build(parts)


def random_system(near_top):
    primes = [3, 5, 7]
    if not near_top and rng.random() < 0.08:
        primes.remove(rng.choice(primes))
    for q in (11, 13, 17, 19):
        if rng.random() < (0.9 if near_top else 0.8):
            primes.append(q)
    A = {}
    if rng.random() < (0.85 if near_top else 0.6):
        a = rng.sample(ALL, 12)
        A[3], A[5], A[7] = frozenset(a[:2]), frozenset(a[2:6]), frozenset(a[6:])
    else:
        A[3], A[5], A[7] = frozenset(rng.sample(ALL, 2)), frozenset(rng.sample(ALL, 4)), frozenset(rng.sample(ALL, 6))
    a35 = A[3] | A[5]
    rest = [x for x in ALL if x not in a35]
    for q, k in ((11, 10), (13, 12)):
        if len(rest) >= k and rng.random() < (0.85 if near_top else 0.6):
            A[q] = frozenset(rng.sample(rest, k))
        else:
            A[q] = frozenset(rng.sample(ALL, k))
    A[17] = frozenset(rng.sample(ALL, 16))
    A[19] = frozenset(rng.sample(ALL, 18))
    return primes, {p: A[p] for p in primes}


if MODE == 'exact':
    n_sys = n_top = n_crit = 0
    counts = {}
    byprimes = {}
    while time.time() - t0 < SECONDS:
        primes, A = random_system(rng.random() < 0.7)
        B, L = system(primes, A)
        for p in primes:
            assert sum(1 for b in B if b % p) == p - 1 and len(set(b % p for b in B if b % p)) == p - 1
        rec = chk19.check(B, L)
        rc = rule_count(primes, A)
        assert rc == rec['count'], ('the rule of apart.md differs from the definition', rc, rec['count'], primes, A)
        cr = criterion(primes, A)
        assert (rec['count'] == 65526) == cr, ('the criterion of the paragraph on the kind', rec['count'], cr, primes, A)
        assert (rec['count'] == 65524) == second(primes, A), ('referee: 65524 in the kind', rec['count'], primes, A)
        n_sys += 1
        n_crit += cr
        counts[rec['count']] = counts.get(rec['count'], 0) + 1
        key = tuple(primes)
        byprimes[key] = max(byprimes.get(key, 0), rec['count'])
    print('kind, exact, seed %d, %d s: systems of the kind built from the definition of apart.md: %d; with the criterion of the paragraph: %d'
          % (SEED, SECONDS, n_sys, n_crit))
    print('  asserted in every one: the count from the definition = the count by the rule of apart.md (union of the events E(T, e)); count <= 65526; count = 65526 iff the criterion; (referee) count = 65524 iff the criterion with the last clause reversed; and all clauses of chk19 (the systems with 3, 5, 7 are in the setting M)')
    print('  the largest counts: %s' % sorted(counts.items(), reverse=True)[:8])
    print('  the largest count by the set of primes of the modulus: %s' % dict(sorted(byprimes.items())))
else:
    n_sys = n_starts = n_crit = 0
    counts = {}
    while time.time() - t0 < SECONDS:
        primes, A = random_system(rng.random() < 0.5)
        cur = rule_count(primes, A)
        n_starts += 1
        stall = 0
        while stall < 120 and time.time() - t0 < SECONDS:
            p = rng.choice(primes)
            if len(A[p]) == 19:
                continue
            x = rng.choice(sorted(A[p]))
            y = rng.choice([e for e in ALL if e not in A[p]])
            A2 = dict(A)
            A2[p] = (A[p] - {x}) | {y}
            c2 = rule_count(primes, A2)
            cr = criterion(primes, A2)
            assert c2 <= 65526 and (c2 == 65526) == cr, ('kind, by the rule', c2, cr, primes, A2)
            assert (c2 == 65524) == second(primes, A2), ('referee: 65524 in the kind, by the rule', c2, primes, A2)
            n_sys += 1
            n_crit += cr
            counts[c2] = counts.get(c2, 0) + 1
            if c2 >= cur:
                stall = 0 if c2 > cur else stall + 1
                A, cur = A2, c2
            else:
                stall += 1
    print('kind, search by the rule of apart.md, seed %d, %d s: starts %d, systems counted %d; with the criterion: %d'
          % (SEED, SECONDS, n_starts, n_sys, n_crit))
    print('  asserted in every one: count <= 65526; count = 65526 iff the criterion of the paragraph; (referee) count = 65524 iff the criterion with the last clause reversed')
    print('  the largest counts (count, systems): %s' % sorted(counts.items(), reverse=True)[:8])
