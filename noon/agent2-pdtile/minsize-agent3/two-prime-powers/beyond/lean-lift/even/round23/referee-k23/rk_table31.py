# Referee's check of the table of 31 sets in the proof of Theorem 2, LINE BY LINE, and of the walk through the sums:
# each set F_q(P; v, e), E_p, E_357-pattern is listed from its DEFINITION (signs fixed on the single elements and on the
# S_p, the free elements of each piece with the prescribed sum), turned into (t, N), and compared with the line's words.
import sys, random
from itertools import combinations, product
from math import comb
M = 23
S3 = [0, 1]; S5 = [2, 3, 4, 5]; S7 = [6, 7, 8, 9, 10, 11]; k0 = 12; O = list(range(13, 23))
Y = S7 + [k0]; T11 = S3 + S5 + S7 + [k0]; K = [k0] + O
SP = {3: S3, 5: S5, 7: S7}

def Fset(T, P, v, e):
    """one full group whose only piece is the class T (all three structures of 11, 13, 17 here), the others single:
    signs v outside T, e_p on S_p (inside T), free elements of T with sum v + sum e_p"""
    free = [i for i in T if not any(i in SP[p] for p in P)]
    tgt = v + sum(e)
    if abs(tgt) > len(free) or (len(free) - tgt) % 2: return set()
    neg = (len(free) - tgt) // 2
    out = set()
    for c in combinations(free, neg):
        sg = [v] * M
        for p, ep in zip(P, e):
            for i in SP[p]: sg[i] = ep
        for i in free: sg[i] = 1
        for i in c: sg[i] = -1
        out.add(tuple(sg))
    return out

def Eset(P, e):
    """E_p or a pattern of E_357: e_p on S_p, total sum = sum e_p p"""
    fixed = [i for p in P for i in SP[p]]; free = [i for i in range(M) if i not in fixed]
    tgt = sum(ep * p for p, ep in zip(P, e)) - sum(ep * (p - 1) for p, ep in zip(P, e))
    neg = (len(free) - tgt) // 2
    out = set()
    for c in combinations(free, neg):
        sg = [1] * M
        for p, ep in zip(P, e):
            for i in SP[p]: sg[i] = ep
        for i in c: sg[i] = -1
        out.add(tuple(sg))
    return out

def toN(S, total):
    out = set()
    for sg in S:
        assert sum(sg) == total and total > 0
        out.add(frozenset(i for i in range(M) if sg[i] == -1))
    return out

def fam(fixed, pool, k):
    return set(frozenset(list(fixed) + list(c)) for c in combinations(pool, k))

_cache = {}
def EN(P, e, tot):
    key = (P, e, tot)
    if key not in _cache: _cache[key] = toN(Eset(P, e), tot)
    return _cache[key]
def famc(fixed, pool, k):
    key = ('fam', tuple(fixed), tuple(pool), k)
    if key not in _cache: _cache[key] = fam(fixed, pool, k)
    return _cache[key]
_wcheck = {}

def one(rnd, stats):
    # a pattern with (iv) to (viii): Z, r, T_19, 23 live or not
    jj = rnd.choice([0, 1, 1, 2, 3, 4, 5])
    fromY = rnd.sample(Y, jj)
    Z = fromY + rnd.sample(O, 5 - jj); T13 = S3 + S5 + Z
    r = rnd.choice([i for i in range(M) if i not in S3 + S5]); T17 = S3 + S5 + [r]
    T19 = rnd.sample(range(M), 5) if rnd.random() < 0.5 else (S3 + rnd.sample([i for i in range(M) if i not in S3], 3) if rnd.random() < 0.4 else rnd.sample(Y, 3) + rnd.sample(O + S5, 2))
    live23 = rnd.random() < 0.5
    j = len(set(T13) & set(Y)); h = len(set(T19) & set(Y)); kz = int(k0 in T13); s19 = int(set(S3) <= set(T19))
    S5k = S5 + [k0]; S3k = S3 + [k0]
    lines = [
     (23, toN(Fset(T11, (5, 7), 1, (1, 1)), 23), {frozenset()}, 'F_11({5,7}) (1;1,1)'),
     (23, {frozenset()} if live23 else set(), {frozenset()} if live23 else set(), 'Z_23'),
     (21, toN(Fset(T11, (3, 7), 1, (1, 1)), 21), fam([], S5k, 1), 'F_11({3,7}) (1;1,1)'),
     (21, toN(Fset(T13, (3, 5), 1, (1, 1)), 21), fam([], Z, 1), 'F_13({3,5}) (1;1,1)'),
     (19, toN(Fset(T11, (3, 5), 1, (1, 1)), 19), fam([], Y, 2), 'F_11({3,5}) (1;1,1)'),
     (19, toN(Fset(T17, (3, 5), 1, (-1, 1)), 19), {frozenset(S3)}, 'F_17({3,5}) (1;-1,1)'),
     (19, toN(Fset(T19, (), 1, ()), 19), fam([], T19, 2), 'F_19(empty)'),
     (17, toN(Fset(T17, (), 1, ()), 17), fam([], T17, 3), 'F_17(empty)'),
     (15, EN((3, 5, 7), (1, 1, 1), 15), famc([], K, 4), 'E_357 (1,1,1)'),
     (15, toN(Fset(T11, (3, 7), 1, (-1, 1)), 15), fam(S3, S5k, 2), 'F_11({3,7}) (1;-1,1)'),
     (15, toN(Fset(T13, (3, 5), 1, (-1, 1)), 15), fam(S3, Z, 2), 'F_13({3,5}) (1;-1,1)'),
     (15, toN(Fset(T17, (3, 5), 1, (1, -1)), 15), {frozenset(S5)}, 'F_17({3,5}) (1;1,-1)'),
     (13, toN(Fset(T11, (3, 5), 1, (-1, 1)), 13), fam(S3, Y, 3), 'F_11({3,5}) (1;-1,1)'),
     (13, toN(Fset(T11, (5, 7), 1, (-1, 1)), 13), fam(S5, S3k, 1), 'F_11({5,7}) (1;-1,1)'),
     (13, toN(Fset(T13, (), 1, ()), 13), fam([], T13, 5), 'F_13(empty)'),
     (11, toN(Fset(T11, (), 1, ()), 11), fam([], T11, 6), 'F_11(empty)'),
     (11, toN(Fset(T13, (3, 5), 1, (1, -1)), 11), fam(S5, Z, 2), 'F_13({3,5}) (1;1,-1)'),
     (9, EN((3, 5, 7), (-1, 1, 1), 9), famc(S3, K, 5), 'E_357 (-1,1,1)'),
     (9, toN(Fset(T11, (3, 5), 1, (1, -1)), 9), fam(S5, Y, 3), 'F_11({3,5}) (1;1,-1)'),
     (9, toN(Fset(T11, (5, 7), 1, (1, -1)), 9), fam(S7, S3k, 1), 'F_11({5,7}) (1;1,-1)'),
     (9, toN(Fset(T17, (3, 5), 1, (-1, -1)), 9), {frozenset(T17)}, 'F_17({3,5}) (1;-1,-1)'),
     (7, EN((7,), (1,), 7), famc([], [i for i in range(M) if i not in S7], 8), 'E_7'),
     (7, toN(Fset(T11, (3, 7), 1, (1, -1)), 7), fam(S7, S5k, 2), 'F_11({3,7}) (1;1,-1)'),
     (5, EN((5,), (1,), 5), famc([], [i for i in range(M) if i not in S5], 9), 'E_5'),
     (5, EN((3, 5, 7), (1, -1, 1), 5), famc(S5, K, 5), 'E_357 (1,-1,1)'),
     (5, toN(Fset(T13, (3, 5), 1, (-1, -1)), 5), fam(S3 + S5, Z, 3), 'F_13({3,5}) (1;-1,-1)'),
     (3, EN((3,), (1,), 3), famc([], [i for i in range(M) if i not in S3], 10), 'E_3'),
     (3, toN(Fset(T11, (3, 5), 1, (-1, -1)), 3), fam(S3 + S5, Y, 4), 'F_11({3,5}) (1;-1,-1)'),
     (1, EN((3, 5, 7), (1, 1, -1), 1), famc(S7, K, 5), 'E_357 (1,1,-1)'),
     (1, toN(Fset(T11, (3, 7), 1, (-1, -1)), 1), fam(S3 + S7, S5k, 3), 'F_11({3,7}) (1;-1,-1)'),
     (1, toN(Fset(T11, (5, 7), -1, (1, 1)), 1), fam(O, S3k, 1), 'F_11({5,7}) -(1;-1,-1)'),
    ]
    assert len(lines) == 31
    for tot, got, said, nm in lines:
        if nm.startswith('E'):
            if nm not in _wcheck:
                assert got == said, ('LINE DIFFERS', nm, len(got), len(said)); _wcheck[nm] = True
        else:
            assert got == said, ('LINE DIFFERS', nm, len(got), len(said))
    assert not Fset(T17, (3, 5), 1, (1, 1))          # the set said to be empty
    sizes = sum(len(g) for _, g, _, _ in lines)
    assert 2 * sizes == 705432 + 184756 + 48620 + 3432 + 3774 + 994 + 76 + 20 + 2 * live23, sizes
    # the walk through the sums: pairwise intersections
    Wl = [l for l in lines if l[3].startswith('E')]; Zl = [l for l in lines if not l[3].startswith('E')]
    if 'Wdisjoint' not in _wcheck:
        for a_ in range(len(Wl)):
            for b_ in range(a_ + 1, len(Wl)):
                if Wl[a_][0] == Wl[b_][0]: assert not (Wl[a_][1] & Wl[b_][1])
        _wcheck['Wdisjoint'] = True
        _wcheck['Wsize'] = sum(len(l[1]) for l in Wl); assert 2 * _wcheck['Wsize'] == 942240
    for tot, got, _, nm in Zl:                       # W disjoint from every set of a prime >= 11
        for wl in Wl:
            if wl[0] == tot: assert not any(x in wl[1] for x in got), ('W meets', nm, wl[3])
    inter = {}
    for a_ in range(len(Zl)):
        for b_ in range(a_ + 1, len(Zl)):
            if Zl[a_][0] == Zl[b_][0]:
                c = len(Zl[a_][1] & Zl[b_][1])
                if c: inter[(Zl[a_][3], Zl[b_][3])] = c
    said = {}
    def put(a, b, c):
        if c: said[(a, b)] = c
    put('F_11({5,7}) (1;1,1)', 'Z_23', int(live23))
    put('F_11({3,7}) (1;1,1)', 'F_13({3,5}) (1;1,1)', kz)
    put('F_17({3,5}) (1;-1,1)', 'F_19(empty)', s19)
    put('F_11({3,5}) (1;1,1)', 'F_19(empty)', comb(h, 2))
    put('F_11({3,5}) (1;-1,1)', 'F_13(empty)', comb(j, 3))
    put('F_11({5,7}) (1;-1,1)', 'F_13(empty)', 2 + kz)
    put('F_11(empty)', 'F_13({3,5}) (1;1,-1)', comb(j, 2))
    assert inter == said, (inter, said)
    allN = {}
    for tot, got, _, nm in Zl:
        for x in got: allN.setdefault((tot, x), []).append(nm)
    assert max(len(v) for v in allN.values()) <= 2
    count = 2 * (len(allN) + _wcheck['Wsize'])
    formula = 947100 - 2 * (comb(j, 2) + comb(j, 3) + 2 * kz + s19 + comb(h, 2))
    assert count == formula, (count, formula)
    stats[(j, kz, s19, h, live23)] = stats.get((j, kz, s19, h, live23), 0) + 1

rnd = random.Random(int(sys.argv[1])); stats = {}
for _ in range(int(sys.argv[2])): one(rnd, stats)
print('patterns with (iv) to (viii) tried: %d; different (j, [k_0 in T_13], [S_3 in T_19], h, 23 live): %d' % (sum(stats.values()), len(stats)))
print('ASSERTED in every one: each of the 31 lines of the table (the set from its definition = the sets N in the line\'s words, with the sum of its line); F_17({3,5}) (1;1,1) empty; the sizes add up to 942240 + 3774 + 994 + 76 + 20 (+2); the pairs of sets with a common signing are exactly those of the walk through the sums, with the stated numbers; no signing in three sets; the number of different signings = the formula of Theorem 2')
