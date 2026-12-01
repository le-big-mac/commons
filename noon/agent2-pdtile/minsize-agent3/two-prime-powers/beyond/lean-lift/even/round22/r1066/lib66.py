"""R1066 (round 22): helpers.  Exact sets of bad signings by divisor, through the counter exactn.py of the reader of
section 37's numbers (integer forms; not mine).  Signings are numbers; bit i set = sign -1 on element i."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3; k += 1
    return k

def divisors(n): return exactn.divisors(n)

def sums(m, idxs):
    """int8 array over all 2^m signings: the sum of the signs on the elements idxs"""
    ar = np.arange(1 << m, dtype=np.int64)
    s = np.zeros(1 << m, dtype=np.int8)
    for i in idxs:
        s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s

def split(B, n):
    """(j, classes as lists of indices, largest first) for the split level of B modulo powers of 3 dividing n; (None, [all]) if none"""
    j = 1
    while n % 3 ** j == 0:
        cls = {}
        for i, b in enumerate(B): cls.setdefault(b % 3 ** j, []).append(i)
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda v: (-len(v), v))
        j += 1
    return None, [list(range(len(B)))]

def badsets(B, n):
    """dict d -> boolean array over the signings of B (bad at d), for every divisor d of n"""
    m = len(B); S = exactn.Signings(m); out = {}
    for d in divisors(n):
        a = np.zeros(1 << m, dtype=bool); a[S.bad_at(B, d)] = True; out[d] = a
    return out

def bylevel(bs):
    """dict v -> boolean array: bad at some d with v3(d) = v"""
    out = {}
    for d, a in bs.items():
        v = v3(d)
        out[v] = (out[v] | a) if v in out else a.copy()
    return out
