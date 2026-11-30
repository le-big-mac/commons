"""R866: tests of Lemma L6 and Lemma L8 (the levels of the bad signings of six and of eight elements) and of
Lemma III866 (a class of eight and two classes of six bad at one common divisor: at most 4544 triples that are not of
three sums 0), by exact counts over all signings, from the definition (lib20.bad_at for every divisor).
usage: prof.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
import lib20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def full_signs(r):
    A = lib20.signs(r); return np.concatenate([A, -A])
def split_level(K, n):
    j = 1
    while n % 3 ** j == 0:
        if len(set(b % 3 ** j for b in K)) > 1: return j
        j += 1
    return 99
def tree(r, a, lev=1):
    """r residues modulo 3^a from a random 3-tree (elements of one leaf are equal modulo 3^a)"""
    if r == 0: return []
    if lev > a: return [0] * r
    mode = rng.random()
    if r == 1 or mode < 0.25:
        c = rng.randrange(3); return [c * 3 ** (lev - 1) + x for x in tree(r, a, lev + 1)]
    while True:
        k = rng.choice([2, 3, 3])
        cuts = sorted(rng.randrange(r + 1) for _ in range(k - 1)); parts = [b - a_ for a_, b in zip([0] + cuts, cuts + [r])]
        if rng.random() < 0.6: parts = [p - p % 2 for p in parts]; parts[0] += r - sum(parts)
        if sum(1 for p in parts if p) >= 2: break
    res = rng.sample(range(3), k); out = []
    for c, p in zip(res, parts): out += [c * 3 ** (lev - 1) + x for x in tree(p, a, lev + 1)]
    return out
SHAPES = {8: [[0, 3, 6, 1, 4, 7, 2, 2], [0, 3, 6, 1, 4, 7, 2, 11], [0, 0, 0, 3, 6, 1, 4, 7], [0, 0, 3, 3, 6, 6, 1, 1], [0, 9, 18, 3, 12, 21, 1, 1],
               [0, 0, 0, 0, 3, 6, 1, 1], [0, 3, 6, 9, 12, 15, 1, 1], [0, 0, 0, 0, 0, 0, 1, 2], [0, 0, 0, 0, 1, 1, 1, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 9, 9, 1, 1, 2, 2],
               [0, 3, 6, 0, 3, 1, 4, 7], [0, 0, 3, 6, 6, 1, 4, 7], [0, 9, 18, 3, 3, 1, 4, 7], [0, 0, 0, 0, 9, 18, 1, 1], [0, 0, 3, 3, 6, 6, 1, 10]],
          6: [[0, 3, 6, 1, 4, 7], [0, 0, 0, 0, 1, 2], [0, 0, 1, 1, 2, 2], [0, 9, 18, 1, 10, 19], [0, 3, 6, 1, 10, 19], [0, 0, 0, 0, 1, 1], [0, 0, 3, 3, 1, 1], [0, 3, 6, 1, 1, 2]]}
def special(n, a, m):
    """eight elements of 3-split (3,3,2) whose bad signings outside F_0 have two levels: the threes are (1,1,1) one level
    down, and modulo 5 each three with the pair fills the five classes"""
    k = rng.randrange(0, a - 1); c = rng.randrange(3 ** a); u = pow(3 ** a, -1, m); w = pow(m, -1, 3 ** a)
    t3 = [(x * 3 ** k + c) % 3 ** a for x in [0, 3, 6, 1, 4, 7, 2, 2]]; t5 = [0, 1, 2, 0, 1, 2, 3, 4]; f = rng.randrange(1, 5) * (m // 5)
    return [(x * m * w + (y * f + rng.randrange(5) * 0) * 3 ** a * u) % n for x, y in zip(t3, t5)]
def gen(r, n, a, m):
    if r == 8 and m % 5 == 0 and rng.random() < 0.2: return special(n, a, m)
    if rng.random() < 0.45:
        sh = rng.choice(SHAPES[r]); k = rng.randrange(0, max(1, a - 2)); c = rng.randrange(3 ** a)
        t = [(x * 3 ** k + c) % 3 ** a for x in sh]
    else: t = tree(r, a)
    pool = [rng.randrange(m) for _ in range(rng.choice([1, 1, 2, 3, 5]))]
    u = pow(3 ** a, -1, m) if m > 1 else 0; w = pow(m, -1, 3 ** a) if m > 1 else 1
    return [(x * m * w + rng.choice(pool) * 3 ** a * u) % n for x in t]
def profile(K, n):
    """j, o: dict level -> number of signings outside F_0 with that one level, z: dict v -> number of signings of sum 0
    bad at some d with v_3(d) = v, bad: dict d -> boolean vector over all 2^r signings; asserts one level per signing"""
    r = len(K); A = lib20.signs(r); S = A.sum(axis=1, dtype=np.int64); j = split_level(K, n)
    bad = {}; lv = {}
    for d in lib20.divisors(n):
        b = lib20.bad_at(K, d, A); bad[d] = np.concatenate([b, b]); lv.setdefault(v3(d), np.zeros(len(A), dtype=bool)); lv[v3(d)] |= b
    o = {}; z = {}; cnt = np.zeros(len(A), dtype=np.int64)
    for v, b in lv.items():
        cnt += (b & (S != 0)); o[v] = 2 * int((b & (S != 0)).sum()); z[v] = 2 * int((b & (S == 0)).sum())
    assert cnt.max() <= 1, ('a signing outside F_0 with two levels', K, n)
    for v in o:
        if o[v]: assert v >= j and j < 99, ('level below the split level', K, n)
    return j, o, z, bad
def check_class(K, n, st):
    j, o, z, bad = profile(K, n); r = len(K); O = sum(o.values()); lev = sorted(v for v in o if o[v])
    Zall = {6: 20, 8: 70}[r]
    for v in z:
        if v < j: assert z[v] == Zall, ('below the split level every signing of sum 0 is bad', K, n)
    if r == 6:
        assert O <= 2 and len(lev) <= 1, (K, n)
        if O:
            for v in z:
                if v >= j: assert z[v] <= 8, (K, n)
            st['six: O = 2'] += 1; st['six: largest z at or above the level'] = max(st['six: largest z at or above the level'], max([z[v] for v in z if v >= lev[0]] or [0]))
    else:
        assert O <= 8 and len(lev) <= 2, (K, n)
        if O:
            for v in z:
                if v >= lev[0]: assert z[v] <= 24, (K, n)
                if v >= j: assert z[v] <= 40, (K, n)
            st['eight: O not empty'] += 1; st['eight: largest O'] = max(st['eight: largest O'], O)
            st['eight: two levels'] += len(lev) == 2
            st['eight: largest z at or above the first level'] = max(st['eight: largest z at or above the first level'], max([z[v] for v in z if v >= lev[0]] or [0]))
    return j, o, z, bad
def formula(profs):
    """sum over v of prod(o_t(v) + z_t(v)) - prod z_t(v), from the exact profiles"""
    vs = sorted(profs[0][2]); tot = 0
    for v in vs:
        p1 = 1; p2 = 1
        for (j, o, z, bad) in profs: p1 *= o[v] + z[v]; p2 *= z[v]
        tot += p1 - p2
    return tot
def triples(Ks, n, profs):
    A = [full_signs(len(K)) for K in Ks]; S0 = [a.sum(axis=1) == 0 for a in A]
    U = np.zeros([len(a) for a in A], dtype=bool)
    for d in lib20.divisors(n):
        b = [p[3][d] for p in profs]
        U |= b[0][:, None, None] & b[1][None, :, None] & b[2][None, None, :]
    U &= ~(S0[0][:, None, None] & S0[1][None, :, None] & S0[2][None, None, :])
    return int(U.sum())
def built(n):
    """the shape that gives 4544: (4,2,2) at a level, (2,2,2) at the next, (2,2,2) at the one after (pairs of equal elements)"""
    a = 0
    while n % 3 ** (a + 1) == 0: a += 1
    if a < 3: return None
    m = n // 3 ** a; w = pow(m, -1, 3 ** a) if m > 1 else 1
    base = a - 3; f = 3 ** base
    def lift(xs): return [(x * m * w) % n for x in xs]
    C = lift([0, 0, 0, 0, f, f, 2 * f, 2 * f]); K1 = lift([0, 0, 3 * f, 3 * f, 6 * f, 6 * f]); K2 = lift([0, 0, 9 * f, 9 * f, 18 * f, 18 * f])
    return [C, K1, K2]
MODS = [(81, 4, 1), (243, 5, 1), (405, 4, 5), (135, 3, 5), (189, 3, 7), (567, 4, 7), (729, 6, 1), (945, 3, 35), (27, 3, 1), (45, 2, 5)]
from collections import Counter
st = Counter(); t0 = time.time(); big = Counter(); nt = 0; ncl = 0; best = 0; bestF = 0
for (n, a, m) in MODS:
    Ks = built(n)
    if Ks:
        profs = [check_class(K, n, st) for K in Ks]; t = triples(Ks, n, profs); F = formula(profs)
        print('built shape on Z_%d: %d triples, formula %d' % (n, t, F), flush=True); assert t <= F <= 4544
        best = max(best, t); bestF = max(bestF, F)
while time.time() - t0 < secs:
    n, a, m = rng.choice(MODS)
    Ks = [gen(8, n, a, m), gen(6, n, a, m), gen(6, n, a, m)]
    if rng.random() < 0.5: Ks = [[K[i // 2 * 2] for i in range(len(K))] for K in Ks]
    profs = [check_class(K, n, st) for K in Ks]; ncl += 3
    if all(sum(p[1].values()) == 0 for p in profs): continue
    t = triples(Ks, n, profs); F = formula(profs); nt += 1
    assert t <= F, ('the count exceeds the formula', Ks, n, t, F)
    assert F <= 4544, ('the formula exceeds 4544', Ks, n, t, F)
    best = max(best, t); bestF = max(bestF, F); big[t // 500 * 500] += 1
print('seed %d, %.0f seconds: classes checked %d (Lemma L6, Lemma L8: asserted), triples counted %d (count <= formula <= 4544: asserted)' % (seed, time.time() - t0, ncl, nt))
print('largest count of triples met: %d; largest value of the formula met: %d' % (best, bestF))
print('counts by range of 500:', sorted(big.items()))
print(sorted(st.items()))
