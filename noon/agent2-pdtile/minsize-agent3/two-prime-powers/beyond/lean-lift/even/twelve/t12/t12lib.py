"""Role T12: helpers.  Exact: every multiset is taken through all its signings; "bad at d" is decided from the
definition (the signed polynomial reduced modulo Phi_d with the integer vectors of eng.redmat)."""
import sys, random
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/signspicture')
from eng import redmat, divisors, values
def signs(m):
    idx = np.arange(1 << m)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
def facs(d):
    out = {}; p = 3
    while d > 1:
        while d % p == 0: out[p] = out.get(p, 0) + 1; d //= p
        p += 2
    return out
_info = {}
def info(n):
    if n not in _info: _info[n] = [(d, redmat(d), facs(d)) for d in divisors(n)]
    return _info[n]
def split3(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), 0
def live_levels(B, n, q):
    """list of (i, [full groups], [all groups]); a group is the list of its occupied subclasses (lists of indices)"""
    out = []; i = 1
    while n % q ** i == 0:
        groups = {}
        for k, b in enumerate(B): groups.setdefault(b % q ** (i - 1), {}).setdefault(b % q ** i, []).append(k)
        full = [list(g.values()) for g in groups.values() if len(g) == q]
        if full: out.append((i, full, [list(g.values()) for g in groups.values()]))
        i += 1
    return out
def crt_maker(n):
    f = facs(n); mods = [p ** a for p, a in f.items()]
    coef = [(n // q) * pow(n // q, -1, q) for q in mods]
    return f, mods, coef
def tree_res(p, a, m, rng):
    res = [0] * m
    def rec(idxs, level):
        if level == a or not idxs: return
        k = len(idxs)
        if k == 1 or rng.random() < 0.25:
            parts = [idxs]; digs = [rng.randrange(p)]
        else:
            nparts = rng.randint(2, min(p, k))
            if rng.random() < 0.5: nparts = min(p, k)
            rng.shuffle(idxs)
            parts = [[idxs[t]] for t in range(nparts)]
            heavy = rng.random() < 0.6
            for t in range(nparts, k):
                parts[0 if heavy and rng.random() < 0.8 else rng.randrange(nparts)].append(idxs[t])
            digs = rng.sample(range(p), nparts)
        for part, dg in zip(parts, digs):
            for i in part: res[i] += dg * p ** level
            rec(part, level + 1)
    rec(list(range(m)), 0)
    return res
def gen_struct(n, m, rng):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        r = tree_res(p, a, m, rng) if rng.random() < 0.9 else [rng.randrange(p ** a) for _ in range(m)]
        for k in range(m): B[k] = (B[k] + cf * r[k]) % n
    return B
def place(p, a, groups, m, rng, level=None):
    """residues modulo p^a for the elements named in groups: groups = list of groups, a group = list of subclasses
    (lists of indices); all groups sit at one level k (the elements agree below level k-1 inside a group; different
    groups differ below).  Returns None if it cannot be done (too few levels / digits)."""
    ng = len(groups)
    if any(len(g) > p for g in groups): return None
    kmin = 1
    while p ** (kmin - 1) < ng: kmin += 1
    if kmin > a: return None
    k = level if level else rng.randint(kmin, a)
    if k < kmin: k = kmin
    bases = rng.sample(range(p ** (k - 1)), ng); res = [0] * m
    for g, base in zip(groups, bases):
        digs = rng.sample(range(p), len(g))
        for sub, dg in zip(g, digs):
            hi = tree_res(p, a - k, len(sub), rng) if a > k else [0] * len(sub)
            if rng.random() < 0.4: hi = [hi[0]] * len(sub)
            for t, i in enumerate(sub): res[i] = base + dg * p ** (k - 1) + p ** k * hi[t]
    return res
def combine(n, resd, m):
    f, mods, coef = crt_maker(n); B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        for i in range(m): B[i] = (B[i] + cf * resd[p][i]) % n
    return B
