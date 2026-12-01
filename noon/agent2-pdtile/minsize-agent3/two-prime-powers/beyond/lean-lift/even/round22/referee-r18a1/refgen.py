# Referee's builders of multisets: 3-trees of atoms with multiplicities, residues modulo the part prime to 3.
import random
from math import gcd

def crt(r1, m1, r2, m2):
    # m1, m2 coprime
    inv = pow(m1, -1, m2)
    return (r1 + m1 * (((r2 - r1) * inv) % m2)) % (m1 * m2)

def subtree(idx, levels, rng, pskip=0.25, even_pref=None):
    """residues modulo 3^levels for the atoms idx (dict atom -> residue), random 3-tree"""
    if levels == 0 or len(idx) <= 1:
        if levels > 0 and len(idx) == 1:
            return {idx[0]: rng.randrange(3 ** levels) if rng.random() < 0.3 else 0}
        return {i: 0 for i in idx}
    if rng.random() < pskip:
        r = subtree(idx, levels - 1, rng, pskip)
        dg = rng.randrange(3)
        return {i: dg + 3 * r[i] for i in idx}
    k = 2 if (len(idx) == 2 or rng.random() < 0.3) else 3
    while True:
        lab = [rng.randrange(k) for _ in idx]
        if len(set(lab)) == k:
            break
    digs = rng.sample([0, 1, 2], k)
    out = {}
    for g in range(k):
        grp = [i for i, l in zip(idx, lab) if l == g]
        r = subtree(grp, levels - 1, rng, pskip)
        for i in grp:
            out[i] = digs[g] + 3 * r[i]
    return out

def tree_first(groups, depth, rng, j0=1, pskip=0.25, shapes=None):
    """atoms in the given groups (lists of atom indices) form the classes at level j0; below: random trees
    (or, if shapes[g] == 'd', the group parts into single atoms at one level of its own, the levels all different)"""
    digs = rng.sample([0, 1, 2], len(groups))
    out = {}
    rest = depth - j0
    lv = list(range(rest))
    rng.shuffle(lv)
    for g, grp in enumerate(groups):
        if shapes and shapes[g] == 'd' and len(grp) <= 3 and rest >= 1:
            # all atoms equal up to a level of its own, there they take different digits
            L = lv[g % len(lv)] if rest >= len(groups) else rng.randrange(rest)
            dd = rng.sample([0, 1, 2], len(grp))
            r = {i: dd[k] * 3 ** L for k, i in enumerate(grp)}
        else:
            r = subtree(grp, rest, rng, pskip)
        for i in grp:
            out[i] = (digs[g] + 3 * r[i]) * 3 ** (j0 - 1)
    return out

def deal(natoms, q, p, rng, style):
    """residues modulo q (a power of p) for the atoms"""
    if style == 'one':
        c = rng.randrange(q)
        return [c] * natoms
    if style == 'rand':
        return [rng.randrange(q) for _ in range(natoms)]
    # 'cls': few classes modulo p, every class used; the higher digit mostly equal
    k = rng.randrange(2, p + 1)
    cl = rng.sample(range(p), k)
    lab = [cl[i % k] for i in range(natoms)]
    rng.shuffle(lab)
    if q == p:
        return lab
    hi = rng.randrange(q // p)
    return [l + p * (hi if rng.random() < 0.8 else rng.randrange(q // p)) for l in lab]

def primeparts(m):
    out = []
    p = 2
    mm = m
    while mm > 1:
        if mm % p == 0:
            q = 1
            while mm % p == 0:
                mm //= p
                q *= p
            out.append((p, q))
        p += 1
    return out

def build(groups_mult, depth, m, rng, j0=1, shapes=None, styles=None, pskip=0.25):
    """groups_mult: list of lists of multiplicities (the atoms of each class at level j0).
    returns the multiset (list of residues modulo 3^depth * m), atoms repeated by multiplicity, class by class."""
    atoms = []
    groups = []
    for gm in groups_mult:
        g = []
        for mu in gm:
            g.append(len(atoms))
            atoms.append(mu)
        groups.append(g)
    t = tree_first(groups, depth, rng, j0=j0, pskip=pskip, shapes=shapes)
    res = [t[i] for i in range(len(atoms))]
    mod = 3 ** depth
    for k, (p, q) in enumerate(primeparts(m)):
        st = styles[k] if styles else rng.choice(['cls', 'cls', 'cls', 'rand', 'one'])
        d = deal(len(atoms), q, p, rng, st)
        res = [crt(r, mod, x, q) for r, x in zip(res, d)]
        mod *= q
    B = []
    for r, mu in zip(res, atoms):
        B += [r] * mu
    return B

def mults(size, rng, psingle=0.15):
    """a list of multiplicities adding up to size: mostly pairs"""
    out = []
    left = size
    while left > 0:
        if left == 1 or rng.random() < psingle:
            out.append(1)
            left -= 1
        elif left >= 4 and rng.random() < 0.05:
            out.append(4)
            left -= 4
        else:
            out.append(2)
            left -= 2
    return out
