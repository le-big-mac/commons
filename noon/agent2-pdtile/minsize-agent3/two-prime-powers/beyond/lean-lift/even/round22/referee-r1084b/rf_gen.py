# Referee's generator of structured multisets on moduli prime to 3 (products of prime powers q^a, a <= 2).
import random
from math import gcd

def composition(s, k, rng, even=False):
    """random composition of s into k positive parts (if even: all parts even, s even, k <= s/2)"""
    if even:
        return [2 * c for c in composition(s // 2, k, rng)]
    cuts = sorted(rng.sample(range(1, s), k - 1)) if k > 1 else []
    parts = [b - a for a, b in zip([0] + cuts, cuts + [s])]
    return parts

def digits_one_level(idxs, q, rng, special=None):
    """assign to the positions idxs digits in 0..q-1: a random composition into k classes"""
    s = len(idxs)
    if special is not None:
        parts = [p for p in special if p > 0]
    else:
        kmax = min(q, s)
        r = rng.random()
        if r < 0.55:
            k = kmax
        elif r < 0.7:
            k = 1
        else:
            k = rng.randint(1, kmax)
        ev = (s % 2 == 0) and (k <= s // 2) and rng.random() < 0.5
        parts = composition(s, k, rng, even=ev)
    vals = rng.sample(range(q), len(parts))
    out = {}
    pos = 0
    for v, p in zip(vals, parts):
        for i in idxs[pos:pos + p]:
            out[i] = v
        pos += p
    return out

def order(m, rng):
    idx = list(range(m))
    r = rng.random()
    if r < 0.35:
        return idx
    if r < 0.6:
        for _ in range(rng.randint(1, 4)):
            a, b = rng.randrange(m), rng.randrange(m)
            idx[a], idx[b] = idx[b], idx[a]
        return idx
    rng.shuffle(idx)
    return idx

def residues_prime_power(m, q, a, rng, special=None):
    """residues modulo q^a of m positions"""
    idx = order(m, rng)
    if a == 1:
        d = digits_one_level(idx, q, rng, special)
        return [d[i] for i in range(m)]
    # a == 2: groups by the first digit, subclasses by the second
    r = rng.random()
    g = 1 if r < 0.5 else (2 if r < 0.85 else 3)
    g = min(g, m)
    gparts = composition(m, g, rng)
    gvals = rng.sample(range(q), g)
    res = [0] * m
    pos = 0
    for gv, gp in zip(gvals, gparts):
        sub = idx[pos:pos + gp]
        pos += gp
        if rng.random() < 0.5:
            rng.shuffle(sub)
        d = digits_one_level(sub, q, rng, special if (special and sum(special) == gp) else None)
        for i in sub:
            res[i] = gv + q * d[i]
    return res

def crt(res_list, mods):
    n = 1
    for q in mods:
        n *= q
    out = []
    m = len(res_list[0])
    for i in range(m):
        x = 0
        for r, q in zip(res_list, mods):
            M = n // q
            x += r[i] * M * pow(M, -1, q)
        out.append(x % n)
    return n, out

def multiset(m, pp, rng, specials=None):
    """pp: list of (q, a); specials: dict q -> list of class sizes to force at the last level"""
    res, mods = [], []
    for q, a in pp:
        sp = specials.get(q) if specials else None
        res.append(residues_prime_power(m, q, a, rng, sp))
        mods.append(q ** a)
    return crt(res, mods)
