# gen.py -- the referee's builders: multisets with prescribed 3-trees and parts prime to 3.
import numpy as np


def parts_le3(m):
    out = []
    for a in range(m, 0, -1):
        for b in range(min(a, m - a), -1, -1):
            c = m - a - b
            if c <= b and c >= 0:
                out.append(tuple(x for x in (a, b, c) if x > 0))
    return out


PARTS = {m: parts_le3(m) for m in range(1, 21)}
PARTS2 = {m: [p for p in PARTS[m] if len(p) > 1] for m in range(2, 21)}
PDUP = 0.35
PNOSPLIT = 0.3


def tree(m, depth, kmax, rng, forced=None):
    """m elements that agree in the digits below `depth`; returns their parts from digit `depth` on (multiples of 3^depth)."""
    if m == 0:
        return []
    if depth >= kmax:
        return [0] * m
    if m == 1:
        return [int(rng.integers(3 ** (kmax - depth))) * 3 ** depth]
    if forced is not None:
        parts = tuple(forced)
        if all(p % 2 == 0 for p in parts) and rng.random() < PDUP:
            sub = tree(m // 2, depth, kmax, rng, forced=tuple(p // 2 for p in parts))
            return sub + sub
    else:
        if m % 2 == 0 and rng.random() < PDUP:
            sub = tree(m // 2, depth, kmax, rng)
            return sub + sub
        if rng.random() < PNOSPLIT:
            parts = (m,)
        else:
            parts = PARTS2[m][int(rng.integers(len(PARTS2[m])))]
    digs = rng.permutation(3)[:len(parts)]
    out = []
    for p, dg in zip(parts, digs):
        out += [int(dg) * 3 ** depth + x for x in tree(p, depth + 1, kmax, rng)]
    return out


def class3(m, split, j, kmax, rng):
    """3-parts (mod 3^kmax) of m elements whose split level is j with the 3-split `split` (split = None: random tree from level j-1)."""
    c = int(rng.integers(3 ** (j - 1)))
    return [c + x for x in tree(m, j - 1, kmax, rng, forced=split)]


def crt(t, r, P, q):
    """b mod P*q with b = t mod P, b = r mod q (gcd(P, q) = 1)."""
    if q == 1:
        return t % P
    inv = pow(P, -1, q)
    return (t + P * (((r - t) * inv) % q)) % (P * q)


def qparts(T3, q, rng, mode=None):
    """residues modulo q for the elements with 3-parts T3."""
    m = len(T3)
    if q == 1:
        return [0] * m
    if mode is None:
        mode = int(rng.integers(4))
    if mode == 0:
        return [0] * m
    s = int(rng.integers(1, 6))
    pool = [int(x) for x in rng.integers(q, size=s)]
    if mode == 1:
        return [pool[int(rng.integers(s))] for _ in range(m)]
    if mode == 2:                         # one residue for each distinct 3-part (equal elements stay equal)
        d = {}
        return [d.setdefault(t, pool[int(rng.integers(s))]) for t in T3]
    # mode 3: pool of divisors' cosets: multiples of 5 or 7 inside Z_35, or all residues
    if q == 35:
        step = [5, 7, 1][int(rng.integers(3))]
        return [(step * int(rng.integers(q // step))) % q for _ in range(m)]
    return [int(rng.integers(q)) for _ in range(m)]


def build(T3, P, q, rng, mode=None):
    R = qparts(T3, q, rng, mode)
    return [crt(t, r, P, q) for t, r in zip(T3, R)]
