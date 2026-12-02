"""R1266: helpers.  Exact sets of bad signings by divisor, through the counter exactn.py of the reader of section 37's
numbers (integer forms; not mine; the model text R1066 uses it the same way).  Signings are numbers; bit i set = sign -1."""
import sys, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def e_of(d):
    while d % 3 == 0: d //= 3
    return d
def divisors(n): return exactn.divisors(n)
_S = {}
def sig(B, n):
    """for the multiset B on Z_n: (list of divisors D, int array over the signings: bit t set = bad at D[t])"""
    m = len(B)
    if m not in _S: _S[m] = exactn.Signings(m)
    D = divisors(n); a = np.zeros(1 << m, dtype=np.int64)
    for t, d in enumerate(D):
        idx = _S[m].bad_at(B, d)
        if len(idx): a[idx] |= (1 << t)
    return D, a
def sums(m):
    ar = np.arange(1 << m, dtype=np.int64); s = np.zeros(1 << m, dtype=np.int64)
    for i in range(m): s += 1 - 2 * ((ar >> i) & 1)
    return s
def split(B, n):
    """(j, sorted sizes) for the split level of B among the powers of 3 dividing n; (None, (len,)) if none"""
    j = 1
    while n % 3 ** j == 0:
        cls = {}
        for b in B: cls[b % 3 ** j] = cls.get(b % 3 ** j, 0) + 1
        if len(cls) > 1: return j, tuple(sorted(cls.values(), reverse=True))
        j += 1
    return None, (len(B),)
def crt(r3, re, m3, me):
    """the residue modulo m3*me that is r3 modulo m3 and re modulo me"""
    if me == 1: return r3 % m3
    return (r3 + m3 * (((re - r3) * pow(m3, -1, me)) % me)) % (m3 * me)
def tree(rng, m, K, stay=0.35, pairs=False):
    """m residues modulo 3^K, tree-shaped: at each level a class stays whole with probability `stay`, or parts in two or three"""
    out = []
    def rec(cnt, base, lev):
        if cnt == 0: return
        if lev > K or cnt == 1:
            out.extend([base] * cnt); return
        if rng.random() < stay:
            rec(cnt, base + rng.randrange(3) * 3 ** (lev - 1), lev + 1); return
        k = rng.choice([2, 3, 3])
        parts = [0, 0, 0]
        if pairs:
            for _ in range(cnt // 2): parts[rng.randrange(k)] += 2
            if cnt % 2: parts[rng.randrange(k)] += 1
        else:
            for _ in range(cnt): parts[rng.randrange(k)] += 1
        digs = [0, 1, 2]; rng.shuffle(digs)
        for c, dg in zip(parts, digs): rec(c, base + dg * 3 ** (lev - 1), lev + 1)
    rec(m, 0, 1)
    return out
