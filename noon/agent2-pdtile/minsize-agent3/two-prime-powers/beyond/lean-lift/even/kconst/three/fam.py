"""Overlay families: a chain of 3 whose elements also serve 5 (and 7).  Exact K_same by kmult.analyse.

A slot is (j, t, q, u, m): 3-layer j (1..k: residue t*3^(j-1) modulo 3^k, t = 1 or 2; j = 0: residue 0 modulo 3^k),
residue q modulo 5, residue u modulo 7 (ignored if the modulus has no 7), multiplicity m.
usage: fam.py name [name ...]     (names: see CANDS below)
"""
import sys
from fractions import Fraction as F
from kmult import analyse


def crt(a, k, q, u, with7):
    L = 3 ** k * 5 * (7 if with7 else 1)
    for x in range(a % 3 ** k, L, 3 ** k):
        if x % 5 == q % 5 and (not with7 or x % 7 == u % 7):
            return x
    raise ValueError


def build(k, slots, with7=False):
    D = []
    for (j, t, q, u, m) in slots:
        a = 0 if j == 0 else t * 3 ** (j - 1)
        D.append((crt(a, k, q, u, with7), m))
    return 3 ** k * 5 * (7 if with7 else 1), D


def chain(k, pi, mult=None, u=None):
    """layers 1..k, both pairs of layer j in the class pi[j-1] modulo 5 (0 beyond the list); multiplicities mult[j-1] (2)"""
    s = []
    for j in range(1, k + 1):
        q = pi[j - 1] if j - 1 < len(pi) else 0
        m = mult[j - 1] if mult and j - 1 < len(mult) else 2
        uu = u[j - 1] if u and j - 1 < len(u) else (0, 0)
        s.append((j, 1, q, uu[0], m)); s.append((j, 2, q, uu[1], m))
    return s


CANDS = {
    # the hill-climber's decoration on Z_135, rebuilt: layers 1, 2, 3 in the classes 4, 1, 3 modulo 5, a four at 0 mod 27 in the class 2
    'found135': (3, chain(3, [4, 1, 3]) + [(0, 0, 2, 0, 4)], False),
    # the same idea with four layers in four classes
    'c1-4': (4, chain(4, [4, 1, 3, 2]), False),
    'c1-5': (5, chain(5, [4, 1, 3, 2]), False),
    'c1-6': (6, chain(6, [4, 1, 3, 2]), False),
    # three layers in three classes, a four at 0 mod 3^k in the fourth, deeper layers = 0 mod 5
    'c2-4': (4, chain(4, [4, 1, 3]) + [(0, 0, 2, 0, 4)], False),
    'c2-5': (5, chain(5, [4, 1, 3]) + [(0, 0, 2, 0, 4)], False),
    'c2-6': (6, chain(6, [4, 1, 3]) + [(0, 0, 2, 0, 4)], False),
    # product for comparison: the chain = 0 mod 5, fours for 5 at 0 mod 3^k
    'prod-4': (4, chain(4, []) + [(0, 0, q, 0, 4) for q in (1, 2, 3, 4)], False),
    # only the first layer overlaid: layer 1 in class 4, fours at 0 mod 3^k in classes 1, 2, 3
    'c3-4': (4, chain(4, [4]) + [(0, 0, q, 0, 4) for q in (1, 2, 3)], False),
    'c3-6': (6, chain(6, [4]) + [(0, 0, q, 0, 4) for q in (1, 2, 3)], False),
    # two layers per class
    'c4-4': (4, chain(4, [4, 4, 1, 1]) + [(0, 0, q, 0, 4) for q in (2, 3)], False),
    'c5-4': (4, chain(4, [4, 1, 4, 1]) + [(0, 0, q, 0, 4) for q in (2, 3)], False),
    # with 7 as well: layer j in the class j modulo 7 (both pairs), layers 1..4 in the classes 4, 1, 3, 2 modulo 5
    'w7-6': (6, chain(6, [4, 1, 3, 2], u=[(j, j) for j in range(1, 7)]), True),
    'w7-5': (5, chain(5, [4, 1, 3, 2], u=[(j, j) for j in range(1, 6)]) + [(0, 0, 0, 6, 4)], True),
    'w7-4': (4, chain(4, [4, 1, 3, 2], u=[(j, j) for j in range(1, 5)]) + [(0, 0, 0, 5, 4), (0, 0, 0, 6, 4)], True),
    'w7-7': (7, chain(7, [4, 1, 3, 2], u=[(j, j) for j in range(1, 7)]), True),
    # 7 served by the deep layers only (layer 1 = 0 mod 7): layers 2..7 in the classes 1..6
    'w7b-7': (7, chain(7, [4, 1, 3, 2], u=[(0, 0)] + [(j, j) for j in range(1, 7)]), True),
}


def show(name):
    k, slots, with7 = CANDS[name]
    L, D = build(k, slots, with7)
    ks, ko, per = analyse(L, D)
    r = sum(m for b, m in D)
    print(f"{name}: Z_{L} r={r} D=" + ",".join(f"{b}^{m}" for b, m in sorted(D)))
    print(f"   K_same = {ks} = {float(ks):.8f}   K_other = {ko}")
    print("   " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s), flush=True)
    return ks


if __name__ == '__main__':
    for name in sys.argv[1:]:
        show(name)
