"""Mirror, outside Lean, of the definitions in Pnq/ShareAux.lean (namespace Share), with exact fractions.
V is a sorted list of natural numbers; subsets of V are bit masks over the positions 0..n-1 (position order =
order of the numbers); a graph is a list nb of masks (nb[w] = the set of u with adj w u; a loop bit may be set);
a state is a tuple with entries 1 (some true), -1 (some false), 0 (none)."""
from fractions import Fraction as Fr
import itertools, os
# control: with SHARE_CONTROL=1 the second kind of bad pair is left out of Bad (the tests of file G must then fail)
CONTROL = os.environ.get('SHARE_CONTROL') == '1'

def bits(m):
    i = 0
    while m:
        if m & 1: yield i
        m >>= 1; i += 1

def popc(m): return bin(m).count('1')

def wt(p): return Fr(1, 2 ** max(p - 2, 0))

class G:
    def __init__(self, V, nb):
        self.V = list(V); self.n = n = len(V); self.nb = list(nb); self.N = 1 << n
        self.indep = [self._indep(T) for T in range(self.N)]
        self.g = [self._greedy(T) for T in range(self.N)]
        self.mis = [U for U in range(self.N) if self.indep[U]
                    and all(self.nb[w] & U for w in range(n) if not U >> w & 1)]
        self.old = {U: [T for T in range(self.N) if T & ~U == 0 and self.g[T] != U] for U in self.mis}
        self.sub = {U: [T for T in range(self.N) if T & ~U == 0] for U in self.mis}
        self._bad = {}
        self.wtS = [self._wtS(T) for T in range(self.N)]
    def _wtS(self, T):
        w = Fr(1)
        for i in bits(T): w *= wt(self.V[i])
        return w
    def _indep(self, T):          # Indep adj T
        for p in bits(T):
            if self.nb[p] & T & ~(1 << p): return False
        return True
    def _greedy(self, T):         # greedy adj V T
        S = T
        for w in range(self.n):
            if self.nb[w] & S: pass
            else: S |= 1 << w
        return S
    def bad2(self, Y, M):         # Bad2 adj V Y M
        for w in range(self.n):
            if Y >> w & 1: continue
            for y in bits(M):
                if not (self.nb[w] >> y & 1) or not w < y: continue
                for y2 in bits(M):
                    if y2 != y and w < y2: return True
        return False
    def bad(self, Y, M):          # Bad adj V Y M
        k = (Y, M)
        if k not in self._bad: self._bad[k] = (not self.indep[Y]) or (self.bad2(Y, M) and not CONTROL)
        return self._bad[k]

def lexLT(U, U2):                 # lexLT U U'
    for m in bits(U):
        if U2 >> m & 1: continue
        if all(m < x for x in bits(U2 & ~U)): return True
    return False

def svtable(V, s):
    """sval s T for every mask T"""
    n = len(V); sv = [0] * (1 << n)
    for T in range(1, 1 << n):
        low = (T & -T).bit_length() - 1
        sv[T] = sv[T & (T - 1)] + (V[low] if s[low] == 1 else -V[low])
    return sv

def oddflat_sets(n, s):
    F = sum(1 << i for i in range(n) if s[i] != 0)
    return [T for T in range(1 << n) if T & ~F == 0 and popc(T) & 1]

def rel(nums):
    """rel M: the number of subsets P of M with sum P = sum of the rest"""
    tot = sum(nums)
    if tot & 1: return 0
    cnt = {0: 1}
    for x in nums:
        new = dict(cnt)
        for k, c in cnt.items(): new[k + x] = new.get(k + x, 0) + c
        cnt = new
    return cnt.get(tot // 2, 0)

def all_graphs(n, loops=False):
    pairs = list(itertools.combinations(range(n), 2))
    for code in range(1 << len(pairs)):
        nb = [0] * n
        for k, (i, j) in enumerate(pairs):
            if code >> k & 1: nb[i] |= 1 << j; nb[j] |= 1 << i
        if loops:
            for i in range(n):
                if (code * 2654435761 >> (i + 3)) & 1: nb[i] |= 1 << i
        yield code, nb

def state_weight(V, s):
    w = Fr(1)
    for p, x in zip(V, s):
        f = wt(p); w *= (1 - f) if x == 0 else f / 2
    return w
