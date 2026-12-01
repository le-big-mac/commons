# gen.py -- the generators of run1.py, apart, so that other runs can load them
import numpy as np
from zc import factorize
from chk import crt
def parts3(r):
    return [(a, b, r - a - b) for a in range(r, 0, -1) for b in range(min(a, r - a), -1, -1) if 0 <= r - a - b <= b]

def tree(sizes, k3, rng, pairs):
    """residues modulo 3^k3 with the given classes modulo 3; below, random splits (pairs: keep equal pairs together)"""
    def sub(r, level):
        if level >= k3 or r <= 1: return [0] * r
        if pairs and r % 2 == 0:
            if r == 2: return [0, 0] if rng.random() < 0.9 else [0, 3 ** level]
            h = r // 2
            opts = [p for p in parts3(h)]
            p = opts[rng.integers(len(opts))] if rng.random() < 0.5 else (max(h - 2, 1), 1 if h >= 2 else 0, 1 if h >= 3 else 0)
            p = tuple(2 * x for x in p)
        else:
            opts = parts3(r); p = opts[rng.integers(len(opts))]
        res = []
        for part, dg in zip(p, rng.permutation(3)):
            if part: res += [int(dg) * 3 ** level + x for x in sub(part, level + 1)]
        return res
    out = []
    for part, dg in zip(sizes, (0, 1, 2)):
        if part: out += [dg + x for x in sub(part, 1)]
    return out

def residues(m, q, rng, pairs):
    """residues modulo the prime power q for m elements"""
    p = min(factorize(q))
    mode = rng.integers(0, 5)
    if mode == 0: return [0] * m
    if mode == 1:
        if pairs: v = [int(x) for x in rng.integers(0, p, size=m // 2 + 1) for _ in (0, 1)][:m]
        else: v = [int(x) for x in rng.integers(0, p, size=m)]
    elif mode == 2:   # one large class and single elements
        k = int(rng.integers(1, p)); v = [0] * m
        for t, i in enumerate(rng.choice(m, size=min(k, m), replace=False)): v[int(i)] = t + 1 if t + 1 < p else 0
    elif mode == 3:   # two or three residues only
        pool = rng.choice(p, size=int(rng.integers(2, 4)), replace=False); v = [int(pool[rng.integers(len(pool))]) for _ in range(m)]
    else:             # near-uniform single elements
        v = [int(x) for x in rng.permutation(np.arange(m) % p)]
    if q > p:         # a second level: digits from a small pool
        hi = [int(x) for x in rng.integers(0, 2 if rng.random() < 0.7 else p, size=m)]
        v = [a + p * b for a, b in zip(v, hi)]
    return v

def build(sizes, k3, mods, rng):
    pairs = rng.random() < 0.6
    m = sum(sizes)
    tr = tree(sizes, k3, rng, pairs)
    cols = [(tr, 3 ** k3)] + [(residues(m, q, rng, pairs and rng.random() < 0.8), q) for q in mods]
    n = 1
    for _, q in cols: n *= q
    return [crt([(c[i], q) for c, q in cols]) for i in range(m)], n

