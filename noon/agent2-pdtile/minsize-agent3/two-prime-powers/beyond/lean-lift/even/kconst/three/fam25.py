"""Overlay candidates on Z_(3^k * 25 * 7): the chain of 3 (pairs), whose pairs also serve 5 (two levels: 5 and 25)
and 7.  A slot is (j, t, q25, u7): the pair at the residue t*3^(j-1) modulo 3^k, q25 modulo 25, u7 modulo 7.
Exact K_same by kmult.analyse.   usage: fam25.py name [name ...]
"""
import sys
from kmult import analyse


def crt(a, k, q, u):
    L = 3 ** k * 25 * 7
    for x in range(a % 3 ** k, L, 3 ** k):
        if x % 25 == q % 25 and x % 7 == u % 7:
            return x
    raise ValueError


def build(k, slots):
    return 3 ** k * 175, [(crt(t * 3 ** (j - 1), k, q, u), 2) for (j, t, q, u) in slots]


def v25(k, seven=True):
    """3-layer 1: both pairs = 4 mod 25 (alone in their class modulo 5); the next pairs, one each, in the classes
    1, 2, 3 modulo 5, then in 5, 10, 15, 20 modulo 25; the rest = 0 modulo 25.  7: layer j in the class j (j <= 6)."""
    q = [4, 4, 1, 2, 3, 5, 10, 15, 20] + [0] * 40
    s = []
    for j in range(1, k + 1):
        u = j if (seven and j <= 6) else 0
        s.append((j, 1, q[2 * j - 2], u)); s.append((j, 2, q[2 * j - 1], u))
    return k, s


def v25b(k, seven=True):
    """the same with fours in the classes 1, 2, 3 modulo 5 (3-layers 2, 3, 4 give two pairs to each... here: 1,1,2,2,3,3)"""
    q = [4, 4, 1, 1, 2, 2, 3, 3, 5, 10, 15, 20] + [0] * 40
    s = []
    for j in range(1, k + 1):
        u = j if (seven and j <= 6) else 0
        s.append((j, 1, q[2 * j - 2], u)); s.append((j, 2, q[2 * j - 1], u))
    return k, s


CANDS = {'v25-5': v25(5), 'v25-6': v25(6), 'v25-7': v25(7), 'v25-6-no7': v25(6, False), 'v25b-6': v25b(6), 'v25b-7': v25b(7)}

if __name__ == '__main__':
    for name in sys.argv[1:]:
        k, slots = CANDS[name]
        L, D = build(k, slots)
        ks, ko, per = analyse(L, D)
        print(f"{name}: Z_{L} r={sum(m for b, m in D)} D=" + ",".join(f"{b}^{m}" for b, m in sorted(D)))
        print(f"   K_same = {ks} = {float(ks):.8f}   K_other = {ko}")
        print("   " + "; ".join(f"{d}:{s}" for d, (s, o) in per.items() if s), flush=True)
