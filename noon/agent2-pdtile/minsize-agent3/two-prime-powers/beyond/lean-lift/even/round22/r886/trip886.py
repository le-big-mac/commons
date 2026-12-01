"""R886: tests of Lemma III886 (two classes of eight and a class of six bad at one common divisor: at most 16192 triples that are not of
three sums 0), by exact counts over all signings of the three classes, from the definition (lib20.bad_at for every divisor; lib20.py is
T18's library, copied unchanged from round20/r866/).  The functions v3, full_signs, split_level, tree, gen, profile, formula are R866's
(its prof.py), taken over with the class sizes of this row; profile() asserts that every signing outside F_0 has ONE level (Lemmas L6, L8).
For every triple of classes: the exact number of triples <= the formula F from the exact profiles <= 16192 (asserted); the six strict
orders of the three levels are built with pairs of equal elements and their counts must EQUAL G (asserted).
usage: trip886.py SEED SECONDS"""
import sys, time, random, itertools
import numpy as np
from collections import Counter
import lib20
import g886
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
def gen(r, n, a, m):
    if rng.random() < 0.55:
        sh = rng.choice(SHAPES[r]); k = rng.randrange(0, max(1, a - 2)); c = rng.randrange(3 ** a)
        t = [(x * 3 ** k + c) % 3 ** a for x in sh]
    else: t = tree(r, a)
    pool = [rng.randrange(m) for _ in range(rng.choice([1, 1, 2, 3, 5]))]
    u = pow(3 ** a, -1, m) if m > 1 else 0; w = pow(m, -1, 3 ** a) if m > 1 else 1
    return [(x * m * w + rng.choice(pool) * 3 ** a * u) % n for x in t]
def profile(K, n):
    """j, o: level -> number of signings outside F_0 with that one level, z: v -> number of signings of sum 0 bad at some d with
    v_3(d) = v, bad: d -> boolean vector over all 2^r signings; asserts one level per signing, at least the split level"""
    r = len(K); A = lib20.signs(r); S = A.sum(axis=1, dtype=np.int64); j = split_level(K, n)
    bad = {}; lv = {}
    for d in lib20.divisors(n):
        b = lib20.bad_at(K, d, A); bad[d] = np.concatenate([b, b]); lv.setdefault(v3(d), np.zeros(len(A), dtype=bool)); lv[v3(d)] |= b
    o = {}; z = {}; cnt = np.zeros(len(A), dtype=np.int64)
    for v, b in lv.items():
        cnt += (b & (S != 0)); o[v] = 2 * int((b & (S != 0)).sum()); z[v] = 2 * int((b & (S == 0)).sum())
    assert cnt.max() <= 1, ('a signing outside F_0 with two levels', K, n)
    O = sum(o.values()); assert O <= {6: 2, 8: 8}[r], ('O', K, n)
    lev = sorted(v for v in o if o[v])
    if O:
        assert lev[0] >= j and j < 99, ('level below the split level', K, n)
        U = np.zeros(len(A), dtype=bool)
        for v, b in lv.items():
            if v >= lev[0]: U |= b
        assert 2 * int((U & (S == 0)).sum()) <= {6: 8, 8: 24}[r], ('the signings of sum 0 from the first level on', K, n)
    return j, o, z, bad
def formula(profs):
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
def lift(xs, n, a, m):
    w = pow(m, -1, 3 ** a) if m > 1 else 1; c = rng.randrange(3 ** a); r = rng.randrange(m) if m > 1 else 0
    u = pow(3 ** a, -1, m) if m > 1 else 0
    return [((x + c) % 3 ** a * m * w + r * 3 ** a * u) % n for x in xs]
def shape8(L): g = 3 ** (L - 1); return [0, 0, 0, 0, g, g, 2 * g, 2 * g]
def shape6(L): g = 3 ** (L - 1); return [0, 0, g, g, 2 * g, 2 * g]
MODS = [(81, 4, 1), (243, 5, 1), (405, 4, 5), (135, 3, 5), (189, 3, 7), (567, 4, 7), (729, 6, 1), (945, 3, 35), (27, 3, 1), (45, 2, 5)]
st = Counter(); t0 = time.time(); big = Counter(); nt = 0; ncl = 0; best = 0; bestF = 0
mxk = {}
for (n, a, m) in [(27, 3, 1), (81, 4, 1), (135, 3, 5), (189, 3, 7), (945, 3, 35), (243, 5, 1)]:
    for order in itertools.permutations((1, 2, 3)):
        Ks = [lift(shape8(order[0]), n, a, m), lift(shape8(order[1]), n, a, m), lift(shape6(order[2]), n, a, m)]
        profs = [profile(K, n) for K in Ks]
        assert [sum(p[1].values()) for p in profs] == [8, 8, 2], (Ks, n)
        t = triples(Ks, n, profs); g = g886.G(order); F = formula(profs)
        assert t == g == F, ('a strict order does not give G', Ks, n, order, t, g, F)
        st['built strict orders (a_X, a_X\', a_Y) = %s: count equal to G = %d' % (order, g)] += 1; best = max(best, t)
print('the six strict orders built on six moduli (27, 81, 135, 189, 945, 243): each count EQUAL to G and to the formula (asserted): %.0f s' % (time.time() - t0), flush=True)
while time.time() - t0 < secs:
    n, a, m = rng.choice(MODS)
    Ks = [gen(8, n, a, m), gen(8, n, a, m), gen(6, n, a, m)]
    if rng.random() < 0.5: Ks = [[K[i // 2 * 2] for i in range(len(K))] for K in Ks]
    profs = [profile(K, n) for K in Ks]; ncl += 3
    if all(sum(p[1].values()) == 0 for p in profs): st['random triples with all three O empty (not counted)'] += 1; continue
    t = triples(Ks, n, profs); F = formula(profs); nt += 1
    assert t <= F, ('the count exceeds the formula', Ks, n, t, F)
    assert F <= 16192, ('the formula exceeds 16192', Ks, n, t, F)
    V = set(v for pr in profs for v in pr[1] if pr[1][v]); kk = len(V)
    if kk <= 1: assert t <= 11200, ('Remark L, one exponent', Ks, n, t)
    if kk == 2: assert t <= 15040, ('Remark L, two exponents', Ks, n, t)
    mxk[kk] = max(mxk.get(kk, 0), t); st['random triples with levels on %d exponents' % kk] += 1
    assert t == 16192 or t <= 16096, ('Remark R: 16192 or at most 16096', Ks, n, t)
    if t > 16096:      # R1: both classes of eight (4,2,2) at different split levels, O(K) not empty at a level above both
        sz = [tuple(sorted(Counter(b % 3 ** pr[0] for b in K).values(), reverse=True)) for K, pr in zip(Ks, profs)]
        lv = [sorted(v for v in pr[1] if pr[1][v]) for pr in profs]
        assert sz[0] == (4, 2, 2) and sz[1] == (4, 2, 2) and lv[0] == [profs[0][0]] and lv[1] == [profs[1][0]] and lv[0] != lv[1] and len(lv[2]) == 1 and lv[2][0] > max(lv[0][0], lv[1][0]), ('R1', Ks, n, t)
        st['random triples above 16096 (R1 asserted; each has exactly 16192)'] += 1
    if t == 16096: st['random triples with exactly 16096'] += 1
    best = max(best, t); bestF = max(bestF, F); big[t // 2000 * 2000] += 1
    st['random triples with O not empty in %d of the three classes' % sum(1 for p in profs if sum(p[1].values()))] += 1
print('seed %d, %.0f seconds: classes profiled %d (one level for every signing outside F_0, |O| <= 8 / 2, the 24 / 8 from the first level on: asserted), random triples counted %d (count <= formula <= 16192: asserted)' % (seed, time.time() - t0, ncl, nt))
print('largest count of triples met (built ones included): %d; largest value of the formula met among the random triples: %d' % (best, bestF))
print('random triples by range of 2000 of the count:', sorted(big.items()))
print('largest count of random triples by the number of exponents that carry levels (Remark L asserted: 11200 for one, 15040 for two):', sorted(mxk.items()))
for k in sorted(st): print('   %s: %d' % (k, st[k]))
