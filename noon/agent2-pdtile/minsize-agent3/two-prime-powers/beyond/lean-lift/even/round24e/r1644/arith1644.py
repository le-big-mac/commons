"""Role R1644: the functions of lists1644.py (F, K, the bounds), for import.  See lists1644.py."""
import itertools, sys
from math import comb

TARGET = 501954
N24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
       (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
       (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
NOTHEAVY = 17440
lists = sorted([p for p in itertools.combinations_with_replacement(range(16, 0, -2), 5) if sum(p) == 24], key=lambda l: -N24[l])
assert len(lists) == 13 and set(lists) == set(N24)

def binom(n, k2):
    """C(n, (n+k2)/2) for a sum k2 of n signs, 0 if impossible"""
    if (n + k2) % 2 or abs(k2) > n: return 0
    return comb(n, (n + k2) // 2)

E = sum(binom(16, u) * binom(4, u) ** 2 for u in (-4, -2, 2, 4))
assert E == 382096, E

def vectors():
    return [v for v in itertools.product(range(5), repeat=5) if sum(v) == 4]
VEC = vectors(); assert len(VEC) == 70

def heavy20(s, z):
    return all(zt % 2 == 0 and zt < st for st, zt in zip(s, z))

def tnum(a):
    a = tuple(sorted(a, reverse=True))
    return {(10,4,2,2,2): 96, (12,2,2,2,2): 130}.get(a, 0)

def nfac(c, y, z, u):
    """signings of a class with c elements of C, y of Y, z of Z: sigma(C) - sigma(Y) = u, sigma(Y) = sigma(Z)"""
    return sum(binom(c, u + t) * binom(y, t) * binom(z, t) for t in range(-4, 5))
def nfac0(c, y, z, u):
    return binom(c, u) * binom(y, 0) * binom(z, 0)
def nfac_brute(c, y, z, u, zero=False):
    k = 0
    for sg in itertools.product((1, -1), repeat=c + y + z):
        sc, sy, sz = sum(sg[:c]), sum(sg[c:c + y]), sum(sg[c + y:])
        if sc - sy == u and sy == sz and (not zero or sy == 0): k += 1
    return k
seen = set()
def F(s, y, z):
    tot = 0
    for u in range(-16, 17):
        if u == 0: continue
        p = 1; p0 = 1
        for st, yt, zt in zip(s, y, z):
            ct = st - yt - zt
            key = (ct, yt, zt, u)
            if key not in seen and ct + yt + zt <= 10:
                seen.add(key)
                assert nfac(ct, yt, zt, u) == nfac_brute(ct, yt, zt, u), key
                assert nfac0(ct, yt, zt, u) == nfac_brute(ct, yt, zt, u, True), key
            p *= nfac(ct, yt, zt, u); p0 *= nfac0(ct, yt, zt, u)
        tot += p - p0
    return tot

def K1(a):
    """signings of classes of the sizes a whose five class sums are divisible by 5 and do not add up to 0"""
    tot = 0
    opts = [[(sg, binom(at, sg)) for sg in range(-at, at + 1) if sg % 5 == 0 and binom(at, sg)] for at in a]
    for combo in itertools.product(*opts):
        if sum(sg for sg, _ in combo) != 0:
            p = 1
            for _, w in combo: p *= w
            tot += p
    return tot
def K_brute(a):
    cnt = {}
    per = []
    for at in a:
        d = {}
        for sg in itertools.product((1, -1), repeat=at):
            d[sum(sg)] = d.get(sum(sg), 0) + 1
        per.append(d)
    tot = 0
    for combo in itertools.product(*[list(d.items()) for d in per]):
        if all(sg % 5 == 0 for sg, _ in combo) and sum(sg for sg, _ in combo) != 0:
            p = 1
            for _, w in combo: p *= w
            tot += p
    return tot
for a in ((5,5,2,4,4), (10,0,4,4,2), (7,5,4,4,0), (12,4,4,0,0), (8,3,3,3,3), (6,6,5,2,1)):
    assert K1(a) == K_brute(a), a

def Zr(r): return comb(r, r // 2) if r % 2 == 0 else 0
def crude(r):
    """signings of r elements with a sum divisible by 5 and not 0"""
    return sum(binom(r, sg) for sg in range(-r, r + 1) if sg % 5 == 0 and sg != 0)
# |N'| of r elements, by statement: (8.2), (8.3), (8.4) and one element; (8.5); (8.6); (8.7): |N| <= 128/16; (8.8); (8.9): |N| <= 512*13/256;
# N1's Lemma N; T12's Lemma N12; T14's Lemma N14; T16's Lemma N16 (e)
KNOWN = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 2, 6: 0, 7: 8, 8: 0, 9: 26, 10: 2, 12: 8, 14: 34, 16: 136}
def pnum(r):
    """bound for the number of signings of r elements with a sum other than 0 that are bad at a power of 5"""
    return min(KNOWN[r], crude(r)) if r in KNOWN else crude(r)
def K2(a):
    """signings whose part on each class has sum 0 or is one of at most pnum signings, not all parts of sum 0"""
    p = 1; p0 = 1
    for at in a:
        p *= Zr(at) + pnum(at); p0 *= Zr(at)
    return p - p0
def K(a):
    return min(K1(a), K2(a))

SPECIAL = {(16,1,1,1,1), (11,6,1,1,1)}
def nb(a):
    """bound for |N'(A)|, A of twenty elements with the class sizes a at level i, NOT one full group with a heavy list"""
    if tuple(sorted(a, reverse=True)) in SPECIAL: return 1052
    return min(1906, K(a) + 762 + 120)

def Hc(c):
    """Z20's (H) for the class of sixteen with B := C: C misses a class; at most two classes with more than four, each at most six"""
    big = [x for x in c if x > 4]
    return min(c) == 0 and len(big) <= 2 and all(x <= 6 for x in big)

H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
def inH20(a): return tuple(sorted(a, reverse=True)) in H20
def eterm(a, a2):
    """Lemma E7: 512 for 6*128 when one of the two unions is one full group with a list of H20"""
    return 512 if inH20(a) or inH20(a2) else 768
def extra2(a, a2):
    """the two signings (v on C, -v on Y and Z): not outside 'pure on both sides' when both unions are (4,4,4,4,4)"""
    return 0 if set(a) == {4} and set(a2) == {4} else 2
def sbound(s, y, z):
    a = tuple(st - zt for st, zt in zip(s, z)); a2 = tuple(st - yt for st, yt in zip(s, y))
    hA, hA2 = heavy20(s, z), heavy20(s, y)
    if hA and hA2:
        return F(s, y, z) + eterm(a, a2) + extra2(a, a2) + 6 * tnum(a) + 6 * tnum(a2), 'both'
    cands = []
    if not hA: cands.append(6 * nb(a))
    if not hA2: cands.append(6 * nb(a2))
    return min(cands), 'one not heavy'

