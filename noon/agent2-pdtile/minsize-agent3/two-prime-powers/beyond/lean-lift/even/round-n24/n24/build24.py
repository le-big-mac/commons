"""N24: multisets of twenty-four elements built from their classes modulo each prime power (Chinese remainders).
crt, from_sizes, build are N22's (build22.py), with m = 24."""
import random
import cnt24
M = 24
def crt(res, mods):
    x = 0; MM = 1
    for r, q in zip(res, mods):
        inv = pow(MM, -1, q); x = x + MM * (((r - x) * inv) % q); MM *= q
    return x % MM
def from_sizes(sizes, q, rng, m=M):
    """a list of m residues modulo q: class sizes as given, classes and order random"""
    cls = rng.sample(range(q), len(sizes)); out = []
    for c, s in zip(cls, sizes): out += [c] * s
    assert len(out) == m, (sizes, len(out)); rng.shuffle(out); return out
def two_level(sizes1, split, p, rng, m=M):
    """residues modulo p^2: classes modulo p with sizes1; the class number t is split modulo p^2 with the sizes split[t]
    (a tuple of at most p sizes; missing: all in one class)"""
    cls = rng.sample(range(p), len(sizes1)); out = []
    for t, (c, s) in enumerate(zip(cls, sizes1)):
        sp = split.get(t, (s,)); assert sum(sp) == s
        hi = rng.sample(range(p), len(sp))
        for h, u in zip(hi, sp): out += [c + p * h] * u
    assert len(out) == m; rng.shuffle(out); return out
def build(lists, mods):
    m = len(lists[0]); n = 1
    for q in mods: n *= q
    return sorted(crt([l[t] for l in lists], mods) for t in range(m)), n
def show(name, B, n):
    res, bs = cnt24.analyse(B, n)
    print(name, 'n =', n, 'B =', B); print('   ', res, flush=True)
    return res
