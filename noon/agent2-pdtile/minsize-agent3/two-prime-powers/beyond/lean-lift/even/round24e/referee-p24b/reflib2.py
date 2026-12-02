# Referee, second look: classes of up to sixteen elements (chunked), restrictions to sub-classes, and the tables of
# T16 and T14 read by program from the sources.  The products S @ M are formed in float64: every entry is an integer
# far below 2^53, so the arithmetic is exact; crosscheck() holds it against the int64 form of reflib.Cls.
import re
import numpy as np
from reflib import divisors, v3, redmat, signs, split_of, B as B12, Cls

B = dict(B12); B.update({13: 1260, 14: 4046, 15: 4654, 16: 15218})
base = '/home/agent3/lean/lift-check/even/'


def read_table(path, total):
    """the column 'Bad \\ F_0 at most' (the fourth), the first number of each cell, by 3-split"""
    out = {}
    for l in open(base + path, encoding='utf-8').read().split('\n'):
        if not l.startswith('| ('):
            continue
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        m = re.match(r'^\((\d+(?:,\d+)*)\)$', cells[0])
        if not m or len(cells) < 4:
            continue
        s = tuple(int(x) for x in m.group(1).split(','))
        if sum(s) != total or s in out:
            continue
        num = re.search(r'\d+', cells[3].replace('*', ''))
        out[s] = int(num.group(0))
    return out


class Big:
    def __init__(self, A, n, chunk=8192):
        self.A = sorted(a % n for a in A)
        self.n = n
        r = len(A); self.r = r
        S = signs(r).astype(np.float64)
        self.sums = signs(r).sum(1)
        self.ds = divisors(n)
        mask = np.zeros(1 << r, dtype=np.int64)
        for i, d in enumerate(self.ds):
            M = redmat(d)[[a % d for a in self.A]].astype(np.float64)
            for a0 in range(0, 1 << r, chunk):
                V = S[a0:a0 + chunk] @ M
                bad = ~V.any(axis=1)
                mask[a0:a0 + chunk] |= bad.astype(np.int64) << i
        self.mask = mask
        self.j, self.split = split_of(self.A, n)
        vs = np.array([v3(d) for d in self.ds])
        def bits(sel):
            m = 0
            for i in range(len(self.ds)):
                if sel[i]:
                    m |= 1 << i
            return m
        self.bit_prime3 = bits(vs == 0)
        if self.j is None:
            self.bit_eq = 0; self.bit_gt = 0; self.bit_lt = bits(vs >= 0)
        else:
            self.bit_eq = bits(vs == self.j); self.bit_gt = bits(vs > self.j); self.bit_lt = bits(vs < self.j)
        self.bad = mask != 0
        self.F0 = self.sums == 0
        assert np.array_equal((mask & 1) != 0, self.F0)
        self.N = (mask & self.bit_prime3) != 0
        self.Np = self.N & ~self.F0
        self.II = (mask & self.bit_eq) != 0
        self.III = (mask & self.bit_gt) != 0
        self.O = self.bad & ~self.F0
        self.Zge = self.F0 & (self.II | self.III)
        m = 1
        for c in self.split:
            m *= B[c]
        self.m = 0 if self.j is None else m

    def n_(self, arr):
        return int(arr.sum())

    def groups(self):
        g = {}
        idx = np.nonzero(self.bad)[0]
        keys = self.mask[idx] * 2 + self.F0[idx].astype(np.int64)
        u, c = np.unique(keys, return_counts=True)
        for k, cc in zip(u, c):
            g[(int(k) >> 1, bool(int(k) & 1))] = int(cc)
        return g

    def classes(self):
        """the positions (in self.A) of the elements of each class at the split level, largest class first"""
        t = 3 ** self.j
        cl = {}
        for i, a in enumerate(self.A):
            cl.setdefault(a % t, []).append(i)
        return sorted(cl.values(), key=lambda v: -len(v))

    def sub_index(self, pos):
        idx = np.arange(1 << self.r, dtype=np.int64)
        out = np.zeros(1 << self.r, dtype=np.int64)
        for k, p in enumerate(pos):
            out |= ((idx >> p) & 1) << k
        return out


def crosscheck(A, n):
    a = Big(A, n); b = Cls(A, n)
    assert np.array_equal(a.mask, b.mask), ("float and int64 tables differ", n, A)
    return True
