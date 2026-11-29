"""Lemma X (the tree of p, p >= 5): X(B) = P(B flat at some level and sigma(B) != 0) <= 2^-(p-1) for an odd number of
elements, <= 4^-(p-1) for an even number, and = 0 for n < p and for even n < 2p.
usage: test_x.py canon p nmax      every multiset on Z_(p^2) with at most nmax elements, up to the symmetries of the tree
                                   (classes modulo p and residues within a class in any order), X by an exact formula
       test_x.py tree p b seed count nmax   random multisets grown along the tree on Z_(p^b), X by all signings
       test_x.py formula p seed count       the formula of 'canon' against all signings"""
import sys, random, time
from fractions import Fraction as Fr
from math import comb
from core import X_z, xi
t0 = time.time()

def partitions(n, maxparts, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0: yield (); return
    if maxparts == 0: return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, maxparts - 1, k):
            yield (k,) + rest

def cnt(m, u):
    return comb(m, (m + u) // 2) if (m + u) % 2 == 0 and abs(u) <= m else 0

def X_formula(shapes, p, want_sum=False):
    """shapes: list of at most p class shapes (tuples of child sizes, at most p each).  Returns X as a Fraction."""
    n = sum(sum(s) for s in shapes)
    full = len(shapes) == p
    sizes = [sum(s) for s in shapes]
    A1 = 0
    if full:
        for w in range(-min(sizes), min(sizes) + 1):
            if w == 0: continue
            t = 1
            for m in sizes: t *= cnt(m, w)
            A1 += t
    # g_c(u): signings of class c with all p child sums equal to u (children missing: size 0)
    gs = []
    for s in shapes:
        ch = list(s) + [0] * (p - len(s))
        lim = min(ch)
        g = {}
        for u in range(-lim, lim + 1):
            t = 1
            for m in ch: t *= cnt(m, u)
            if t: g[u] = t
        gs.append(g)
    conv = {0: 1}
    for g in gs:
        new = {}
        for a, x in conv.items():
            for u, y in g.items():
                new[a + u] = new.get(a + u, 0) + x * y
        conv = new
    A2 = sum(v for u, v in conv.items() if u != 0)
    A12 = 0
    if full:
        us = set(gs[0])
        for u in us:
            if u == 0: continue
            t = 1
            for g in gs: t *= g.get(u, 0)
            A12 += t
    if want_sum:      # for Lemma Y: P(flat at level 1) + P(flat at level 2), sigma = 0 included
        A1all = 0
        if full or all(m == 0 for m in sizes):
            lo = min(sizes) if full else 0
            for w in range(-lo, lo + 1):
                t = 1
                for m in sizes: t *= cnt(m, w)
                A1all += t
        elif not full:
            t = 1
            for m in sizes: t *= cnt(m, 0)
            A1all = t
        A2all = sum(conv.values())
        return Fr(A1 + A2 - A12, 2 ** n), Fr(A1all + A2all, 2 ** n)
    return Fr(A1 + A2 - A12, 2 ** n)

def to_residues(shapes, p):
    B = []
    for c, s in enumerate(shapes):
        for j, m in enumerate(s):
            B += [c + p * j] * m
    return B

def canon(p, nmax):
    parts = {m: list(partitions(m, p)) for m in range(1, nmax + 1)}
    allshapes = [s for m in range(1, nmax + 1) for s in parts[m]]
    tot = 0; fails = 0
    by_n = {}; ysum = [0, Fr(0), None]
    def rec(start, left, chosen, slots):
        nonlocal tot, fails
        if chosen:
            n = sum(sum(s) for s in chosen)
            X, Ssum = X_formula(chosen, p, True)
            tot += 1
            if n % 2:
                ysum[0] += 1
                if Ssum > ysum[1]: ysum[1] = Ssum; ysum[2] = list(chosen)
                if Ssum > Fr(1, 2 ** (p - 1) - 1): fails += 1; print("FAIL Y", chosen, Ssum)
            d = by_n.setdefault(n, [0, 0, Fr(0), None])
            d[0] += 1
            if X > 0: d[1] += 1
            if X > d[2]: d[2] = X; d[3] = list(chosen)
            if X > xi(n, p):
                fails += 1; print("FAIL", chosen, X)
        if slots == 0: return
        for i in range(start, len(allshapes)):
            s = allshapes[i]
            m = sum(s)
            if m > left: break
            rec(i, left - m, chosen + [s], slots - 1)
    rec(0, nmax, [], p)
    print("canon p=%d: multisets on Z_%d with 1..%d elements up to the symmetries of the tree: %d, failures %d (%.0f s)" % (p, p * p, nmax, tot, fails, time.time() - t0))
    print("   Lemma Y (odd sizes): %d multisets; largest sum over the two levels of P(flat at the level) = %s at %s; bound %s" % (ysum[0], ysum[1], ysum[2], Fr(1, 2 ** (p - 1) - 1)))
    for n in sorted(by_n):
        d = by_n[n]
        print("   n=%2d: %7d multisets, %6d with X > 0, largest X = %s (bound %s) at %s" % (n, d[0], d[1], d[2], xi(n, p), d[3]))

def grow(rng, p, b, n):
    """n residues modulo p^b grown along the tree."""
    if n == 0: return []
    if b == 0: return [0] * n
    kind = rng.choice(['one', 'equal', 'equal', 'split', 'rand'])
    if kind == 'equal' and n >= p and n % p == 0:
        out = []
        for j in range(p): out += [j + p * x for x in grow(rng, p, b - 1, n // p)]
        return out
    if kind == 'equal' and n > p:
        k = n // p
        out = []
        for j in range(p): out += [j + p * x for x in grow(rng, p, b - 1, k)]
        j = rng.randrange(p)
        return out + [j + p * x for x in grow(rng, p, b - 1, n - k * p)]
    if kind == 'split' and n >= 2:
        k = rng.randint(1, n - 1); j1, j2 = rng.sample(range(p), 2)
        return [j1 + p * x for x in grow(rng, p, b - 1, k)] + [j2 + p * x for x in grow(rng, p, b - 1, n - k)]
    if kind == 'rand':
        return [rng.randrange(p ** b) for _ in range(n)]
    j = rng.randrange(p)
    return [j + p * x for x in grow(rng, p, b - 1, n)]

mode = sys.argv[1]
if mode == 'canon':
    canon(int(sys.argv[2]), int(sys.argv[3]))
elif mode == 'formula':
    p, seed, count = map(int, sys.argv[2:5])
    rng = random.Random(seed); bad = 0; pos = 0
    for _ in range(count):
        k = rng.randint(1, p)
        shapes = []
        for c in range(k):
            m = rng.choice([1, 2, 2, 3, p, p, 2 * p]) if rng.random() < .7 else rng.randint(1, 4)
            pl = list(partitions(m, p))
            shapes.append(rng.choice(pl) if rng.random() < .5 else pl[-1])
        while sum(sum(s) for s in shapes) > 17: shapes.pop()
        if not shapes: continue
        X = X_formula(shapes, p)
        Y, z = X_z(to_residues(shapes, p), p, 2)
        if X != Y: bad += 1; print("DIFF", shapes, X, Y)
        if X > 0: pos += 1
    print("formula against all signings, p=%d: %d multisets (%d with X > 0), differences %d" % (p, count, pos, bad))
else:
    p, b, seed, count, nmax = map(int, sys.argv[2:7])
    rng = random.Random(seed); fails = 0; pos = 0; mo = Fr(0); me = Fr(0); done = 0; small = 0; ycount = 0; ymax = Fr(0)
    for _ in range(count):
        n = rng.choice([p, 2 * p, p + 2, 2 * p + 2, 3 * p, 2 * p + 1]) if rng.random() < .6 else rng.randint(1, nmax)
        n = min(n, nmax)
        B = grow(rng, p, b, n)
        X, z = X_z(B, p, b)
        if n % 2:
            from core import signs, flat_levels
            fl = flat_levels(signs(n), B, p, b)
            Ssum = Fr(int(fl.sum()), 2 ** n); ycount += 1; ymax = max(ymax, Ssum)
            if Ssum > Fr(1, 2 ** (p - 1) - 1): fails += 1; print("FAIL Y", sorted(B), Ssum)
        done += 1
        if X > xi(n, p): fails += 1; print("FAIL", sorted(B), X)
        if X > 0:
            pos += 1
            if n % 2: mo = max(mo, X)
            else: me = max(me, X)
        if time.time() - t0 > 700: break
    print("tree p=%d on Z_%d, seed %d: %d multisets of at most %d elements, %d with X > 0, failures %d; largest X: odd size %s, even size %s (%.0f s)"
          % (p, p ** b, seed, done, nmax, pos, fails, mo, me, time.time() - t0))
    print("   Lemma Y: %d multisets of odd size; largest sum over the levels of P(flat at the level) = %s; bound %s" % (ycount, ymax, Fr(1, 2 ** (p - 1) - 1)))
