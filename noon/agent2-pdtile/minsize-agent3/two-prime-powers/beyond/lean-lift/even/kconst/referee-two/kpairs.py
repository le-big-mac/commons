# Referee: K_same, K_other of a decoration with repeated elements, from the definition, by listing the vectors of
# signed sums of the distinct residues with binomial weights (so 18 pairs cost 3^18 states, not 2^36 signings).
# For each divisor d the condition "Q(zeta_d) is an integer" is "the non-constant coordinates of the remainder of Q
# modulo Phi_d vanish"; the coordinate columns are reduced, exactly (fractions), to a set of independent columns that
# span all of them.  No product statement and no slicing is used.
# usage: kpairs.py L b1:m1,b2:m2,...     (residue:multiplicity)
import sys, math, itertools, time
from fractions import Fraction as Fr
import numpy as np
from kcore import divisors, redvecs

L = int(sys.argv[1])
items = [(int(x.split(":")[0]) % L, int(x.split(":")[1])) for x in sys.argv[2].split(",")]
res = [b for b, m in items]
mult = [m for b, m in items]
assert len(set(res)) == len(res)
k = len(res)
r = sum(mult)
divs = divisors(L)
t0 = time.time()


def indep_columns(A):
    # A: list of columns (tuples of ints, length k). Returns indices of independent columns spanning all (exact).
    basis = []   # list of (pivot index, reduced vector as Fractions)
    chosen = []
    seen = set()
    for idx, col in enumerate(A):
        if col in seen or not any(col):
            continue
        seen.add(col)
        v = [Fr(x) for x in col]
        for piv, b in basis:
            if v[piv]:
                c = v[piv] / b[piv]
                v = [x - c * y for x, y in zip(v, b)]
        nz = [i for i, x in enumerate(v) if x]
        if nz:
            basis.append((nz[0], v))
            chosen.append(idx)
    return chosen


const = {}
cond = {}
for d in divs:
    R = redvecs(L, d)[res]            # k x phi(d)
    const[d] = R[:, 0].astype(np.float64)
    cols = [tuple(int(x) for x in R[:, j]) for j in range(1, R.shape[1])]
    ch = indep_columns(cols)
    cond[d] = np.array([cols[j] for j in ch], dtype=np.float64).T if ch else np.zeros((k, 0))
print("L", L, "distinct residues", k, "elements", r, "; conditions per divisor:", {d: cond[d].shape[1] for d in divs}, flush=True)

# sum vectors and weights for a block of residues
def block(idx):
    opts = [[(s, math.comb(mult[i], (mult[i] + s) // 2)) for s in range(-mult[i], mult[i] + 1, 2)] for i in idx]
    n = math.prod(len(o) for o in opts)
    S = np.zeros((n, len(idx)), dtype=np.float64)
    W = np.ones(n, dtype=np.int64)
    rep = n
    for j, o in enumerate(opts):
        rep //= len(o)
        vals = np.array([s for s, w in o], dtype=np.float64)
        ws = np.array([w for s, w in o], dtype=np.int64)
        pattern = np.repeat(np.arange(len(o)), rep)
        tile = n // len(pattern)
        ix = np.tile(pattern, tile)
        S[:, j] = vals[ix]
        W *= ws[ix]
    return S, W

# split: low block as large as fits (about 60000 states)
sizes = [m + 1 for m in mult]
nlo = 0; prod = 1
while nlo < k and prod * sizes[k - 1 - nlo] <= 70000:
    prod *= sizes[k - 1 - nlo]; nlo += 1
lo = list(range(k - nlo, k)); hi = list(range(0, k - nlo))
Slo, Wlo = block(lo)
Shi, Whi = block(hi) if hi else (np.zeros((1, 0)), np.ones(1, dtype=np.int64))
Xc_lo = {d: Slo @ const[d][lo] for d in divs}
Xq_lo = {d: Slo @ cond[d][lo] for d in divs}
Hc = {d: Shi @ const[d][hi] for d in divs}
Hq = {d: Shi @ cond[d][hi] for d in divs}
use_bitcount = hasattr(np, "bitwise_count")
tab = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)
def popcount(m):
    if use_bitcount:
        return np.bitwise_count(m).astype(np.int64)
    v = m.view(np.uint16).reshape(-1, 4)
    return tab[v[:, 0]] + tab[v[:, 1]] + tab[v[:, 2]] + tab[v[:, 3]]

assert 2 * r + 1 <= 126
tot_same = 0; tot_other = 0
per_first = {d: 0 for d in divs}
one = np.uint64(1)
for h in range(Shi.shape[0]):
    mask_s = np.zeros(Slo.shape[0], dtype=np.uint64)   # values v with v = r mod 2, bit (v + r)/2
    mask_o = np.zeros(Slo.shape[0], dtype=np.uint64)   # other parity, bit (v + r + 1)/2
    for d in divs:
        if cond[d].shape[1]:
            ex = ~np.any((Xq_lo[d] + Hq[d][h]) != 0, axis=1)
            if not ex.any():
                continue
        else:
            ex = np.ones(Slo.shape[0], dtype=bool)
        v = -(Xc_lo[d] + Hc[d][h])
        vi = v.astype(np.int64) + r
        par = vi & 1
        bit = np.left_shift(one, ((vi + par) >> 1).astype(np.uint64))
        before = mask_s | mask_o
        add_s = np.where(ex & (par == 0), bit, np.uint64(0))
        add_o = np.where(ex & (par == 1), bit, np.uint64(0))
        newc = int(np.dot((popcount((mask_s | add_s)) - popcount(mask_s)) + (popcount(mask_o | add_o) - popcount(mask_o)), Wlo)) * int(Whi[h])
        per_first[d] += newc
        mask_s |= add_s; mask_o |= add_o
    tot_same += int(np.dot(popcount(mask_s), Wlo)) * int(Whi[h])
    tot_other += int(np.dot(popcount(mask_o), Wlo)) * int(Whi[h])
den = 2 ** r
print("K_same =", Fr(tot_same, den), "=", float(Fr(tot_same, den)), "  K_other =", Fr(tot_other, den), " states", Shi.shape[0] * Slo.shape[0], " time %.0fs" % (time.time() - t0))
print("new values credited to the first divisor (in size) at which they are met:", {d: str(Fr(per_first[d], den)) for d in divs if per_first[d]})
