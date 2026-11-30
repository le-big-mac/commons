# Structure words of the text, written from its definitions (part 1), and the sets N, N_q, N' from exact sets by divisor.
import numpy as np
from rf_cnt import *

def crt(res, mods):
    x = 0; M = 1
    for r, m in zip(res, mods):
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t; M *= m
    return x

def first_split(B, p, n):
    a = 1
    while n % p**a == 0:
        if len({b % p**a for b in B}) > 1: return a
        a += 1
    return None

def single_structure(B, p, n):
    """the brief's definition: one class modulo p^(i-1); modulo p^i one class of at least two and p-1 classes of one"""
    i = first_split(B, p, n)
    if i is None: return None
    cl = {}
    for idx, b in enumerate(B): cl.setdefault(b % p**i, []).append(idx)
    sizes = sorted((len(v) for v in cl.values()), reverse=True)
    if len(cl) == p and sizes[0] >= 2 and all(s == 1 for s in sizes[1:]):
        return i, max(cl.values(), key=len), sorted(v[0] for v in cl.values() if len(v) == 1)
    return None

def first_live(B, p, n):
    a = 1
    while n % p**a == 0:
        if live(B, p, a): return a
        a += 1
    return None

def struct7(B, n):
    """(l, classes modulo 7^l as lists of indices) if B lies in one class modulo 7^(l-1), l the first live level of 7"""
    l = first_live(B, 7, n)
    if l is None: return None, None
    if len({b % 7**(l - 1) for b in B}) > 1: return l, None
    cl = {}
    for idx, b in enumerate(B): cl.setdefault(b % 7**l, []).append(idx)
    return l, sorted(cl.values(), key=lambda v: -len(v))

class Sets:
    def __init__(self, B, n, C):
        self.B = B; self.n = n; self.C = C; self.divs = divisors(n)
        self.total, self.least, self.sets = count(B, n, want_sets=True, C=C)
        self.livecache = {}
    def lv(self, p, a):
        if (p, a) not in self.livecache: self.livecache[(p, a)] = live(self.B, p, a)
        return self.livecache[(p, a)]
    def union(self, pred):
        out = np.zeros(self.C.size, dtype=bool)
        for d, fac in self.divs:
            if d in self.sets and pred(d, fac): out |= self.sets[d]
        return out
    def bad(self): return self.union(lambda d, fac: True)
    def N(self): return self.union(lambda d, fac: d % 3 != 0)
    def Nq(self, q):
        return self.union(lambda d, fac: d > 1 and d % 3 != 0 and max(p for p, a in fac) == q and all(self.lv(p, a) for p, a in fac))
    def F0(self):
        return self.sets.get(1, np.zeros(self.C.size, dtype=bool))
    def Nprime(self): return self.N() & ~self.F0()

def classify(B, n):
    """'M', 'O1', 'O2', 'O3c' (the structure of Lemma C21), 'O3o' (another structure of 7)"""
    s3 = single_structure(B, 3, n); s5 = single_structure(B, 5, n); s7 = single_structure(B, 7, n)
    if s3 is None: return 'O1', s3, s5, s7
    if s5 is None: return 'O2', s3, s5, s7
    if s7 is not None: return 'M', s3, s5, s7
    l, cl = struct7(B, n)
    if cl is not None and [len(v) for v in cl] == [13, 3, 1, 1, 1, 1, 1]: return 'O3c', s3, s5, s7
    return 'O3o', s3, s5, s7
