# Helpers of the role R1086.  Exact arithmetic only: the sets of bad signings by divisor come from the integer
# forms of exactn.forms_at (the counter of the reader of section 37; not mine).
import sys
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
from math import comb

def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3; v += 1
    return v
def signs(m):
    """matrix 2^m x m of the signings: bit i of the index set means the sign -1 on element i"""
    idx = np.arange(1 << m, dtype=np.int64)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.int64)
def badtable(K, n, divs=None):
    """dict d -> boolean array over the 2^m signings of K: bad at d (exact)"""
    m = len(K); S = signs(m); out = {}
    for d in (divs if divs is not None else exactn.divisors(n)):
        F = np.array(exactn.forms_at(K, d), dtype=np.int64).reshape(-1, m)
        if F.shape[0] == 0:
            out[d] = np.ones(1 << m, dtype=bool)        # no form: every signing is bad (cannot happen for a non-empty K)
        else:
            out[d] = ((S @ F.T) == 0).all(axis=1)
    return out
def split_level(K, n):
    """least j >= 1 with two classes of K modulo 3^j (None if there is none with 3^j | n)"""
    a = v3(n)
    for j in range(1, a + 1):
        if len(set(b % 3 ** j for b in K)) > 1:
            return j
    return None
def three_split(K, n):
    j = split_level(K, n)
    if j is None: return (len(K),)
    cl = {}
    for b in K: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
    return tuple(sorted(cl.values(), reverse=True))
def classes_at(K, j):
    cl = {}
    for i, b in enumerate(K): cl.setdefault(b % 3 ** j, []).append(i)
    return list(cl.values())
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def crt(r3, rm, q3, m):
    """the residue modulo q3*m that is r3 modulo q3 and rm modulo m"""
    for t in range(m):
        x = r3 + q3 * t
        if x % m == rm % m: return x
    raise ValueError

# ---------- Lemma S1086: the bound for S' by the placement ----------
from collections import defaultdict
NB24 = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
        (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
        (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}          # N24's Lemma N24 (b)
def vecs(total, caps):
    if len(caps) == 1:
        if 0 <= total <= caps[0]: yield (total,)
        return
    for a in range(0, min(total, caps[0]) + 1):
        for rest in vecs(total - a, caps[1:]):
            yield (a,) + rest
def n5weighted(kA, kZ, wsize):
    """sum over the signings eta = (eps_A, -eps_Z) of A u Z with five equal class sums 2u, u = +-1,
       of p(wsize, sigma(eps_Z)); and the number of these signings."""
    tot = 0; cnt = 0
    for u in (1, -1):
        dist = {0: 1}
        for c in range(5):
            nd = defaultdict(int)
            for z in range(-kZ[c], kZ[c] + 1):
                w = p(kZ[c], z) * p(kA[c], z + 2 * u)
                if w:
                    for s0, m in dist.items():
                        nd[s0 + z] += m * w
            dist = nd
        for s0, m in dist.items():
            tot += m * p(wsize, s0); cnt += m
    return tot, cnt
def p55(kX, kY, kZ):
    """the signings eps of B with sigma_c(X) - sigma_c(Z) = 2u and sigma_c(Y) - sigma_c(Z) = 2u' in every class c"""
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5):
                pr *= sum(p(kZ[c], z) * p(kX[c], z + 2 * u) * p(kY[c], z + 2 * u2) for z in range(-kZ[c], kZ[c] + 1))
            tot += pr
    return tot
def status(k):
    if all(v > 0 and v % 2 == 0 for v in k): return 'full'
    if sum(1 for v in k if v > 0) == 1: return 'inclass'
    return 'small'
def wmax(lists, total, wsize):
    """the largest weighted sum of N_5 (n5weighted) over all ways to lay six elements Z and the rest A in the five classes
       of one full group with one of the lists (total = 16 or 14 elements); with the placement that has it"""
    best = (-1, None)
    for L in lists:
        assert sum(L) == total
        for kZ in vecs(6, L):
            kA = tuple(L[c] - kZ[c] for c in range(5))
            w, c5 = n5weighted(kA, kZ, wsize)
            if w > best[0]: best = (w, (L, kA, kZ, c5))
    return best
W16 = wmax([(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)], 16, 8)      # Statement S15982: 6720
W14 = wmax([(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)], 14, 10)                      # Statement S15982: 6300
SXALL = max(96 * 70, W16[0] + 8 * 70)      # every union X u Z of sixteen elements
SYALL = max(22 * 252, W14[0] + 2 * 45)     # every union Y u Z of fourteen elements
def sbound(kX, kY, kZ, n16=96, n14=22, wide=False):
    """(SX, SY, SZ, status of X u Z, status of Y u Z, bound for n_XZ, bound for n_YZ) of Lemma S1086 (c);
       with wide=True a union inside one class of B takes the numbers of Statement S15982 (referee r1086b's) for 136*70 and 34*252"""
    XZ = tuple(kX[c] + kZ[c] for c in range(5)); YZ = tuple(kY[c] + kZ[c] for c in range(5))
    sx, sy = status(XZ), status(YZ)
    if sx == 'full':
        w, c5 = n5weighted(kX, kZ, 8)
        assert sorted(XZ) in ([2,2,4,4,4], [2,2,2,4,6], [2,2,2,2,8]) and c5 in (128, 120, 112)
        SX = w + 8 * 70; nxz = c5 + 8
    elif sx == 'inclass':
        SX = (max(n16 * 70, W16[0] + 8 * 70) if wide else 136 * 70); nxz = 136
    else:
        SX = n16 * 70; nxz = n16
    if sy == 'full':
        w, c5 = n5weighted(kY, kZ, 10)
        assert sorted(YZ) in ([2,2,2,4,4], [2,2,2,2,6]) and c5 in (32, 30)
        SY = w + 2 * 45; nyz = c5 + 2
    elif sy == 'inclass':
        SY = (max(n14 * 252, W14[0] + 2 * 45) if wide else 34 * 252); nyz = 34
    else:
        SY = n14 * 252; nyz = n14
    if sx == 'full' and sy == 'full':
        SZ = min(p55(kX, kY, kZ) + 8 * 17 + 2 * 68, nxz * nyz // 2)
    else:
        SZ = nxz * nyz // 2
    return SX, SY, SZ, sx, sy, nxz, nyz
