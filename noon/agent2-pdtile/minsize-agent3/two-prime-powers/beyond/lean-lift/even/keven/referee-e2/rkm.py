# Referee's second evaluator: decorations with multiplicities (residue, k): the sum of the k signs at one residue
# takes the value k-2j with weight C(k,j)/2^k.  For a divisor d, g = rad(d), d0 = d/g: an element b lies in the cell
# c = b mod d0 and at the place q = ((b mod d) - c)/d0 in Z_g, and x^b = x^c (x^d0)^q, where y = x^d0 satisfies
# Phi_g(y) = 0 and 1, x, ..., x^(d0-1) are independent over Q(y).  So Q(zeta_d) is an integer -v iff in every cell
# c != 0 the vector  sum s_b (y^q mod Phi_g)  vanishes and in the zero cell it is the constant -v.   Exact integers.
import sys, itertools
import numpy as np
from fractions import Fraction as F
from math import comb
from rk import powtable, divisors, popcount, K as Kdirect
def rad(n):
    r = 1; p = 3
    while n > 1:
        if n % p == 0:
            r *= p
            while n % p == 0: n //= p
        p += 2
    return r
def rows_for(res, d):
    g = rad(d); d0 = d // g; T = powtable(g); ph = T.shape[1]
    cells = sorted(set([b % d0 for b in res]) | {0})
    idx = {c: i for i, c in enumerate(cells)}
    R = np.zeros((len(res), len(cells) * ph), dtype=np.int64)
    for i, b in enumerate(res):
        c = b % d0; q = ((b % d) - c) // d0
        R[i, idx[c]*ph:(idx[c]+1)*ph] = T[q % g]
    return R   # coordinate 0 is the constant (zero cell first, since 0 is the least cell)
def state_sums(mults, vals):
    """vals: (len(mults), m) integer array; returns array (nstates, m) of sum_i s_i vals_i, s_i in {k_i - 2j}"""
    out = np.zeros((1, vals.shape[1]), dtype=np.int64)
    for k, v in zip(mults, vals):
        out = np.concatenate([out + (k - 2*j) * v[None, :] for j in range(k + 1)], axis=0)
    return out
def state_weights(mults):
    w = np.ones(1, dtype=object)
    den = 1
    for k in mults:
        w = np.concatenate([w * comb(k, j) for j in range(k + 1)])
        den *= 2**k
    return w, den
_rng = np.random.default_rng(99)
def analyse_m(D, L, want_terms=False):
    """D: list of (residue, multiplicity). returns exact K_same, K_other, K_same(D mod M), E N1, E N2 and the credited terms."""
    res = [b % L for b, k in D]; mults = [k for b, k in D]; r = sum(mults)
    w, den = state_weights(mults); n = len(w)
    same = 0; 
    for v in range(-r, r+1):
        if (v - r) % 2 == 0: same |= 1 << (v + r)
    same = np.uint64(same); other = ~same & np.uint64((1 << (2*r+1)) - 1)
    mM = np.zeros(n, dtype=np.uint64); m3 = np.zeros(n, dtype=np.uint64); m9 = np.zeros(n, dtype=np.uint64)
    seen = np.zeros(n, dtype=np.uint64); terms = {}
    v1bit = None
    for d in divisors(L):
        R = rows_for(res, d)
        const = state_sums(mults, R[:, :1])[:, 0]
        if R.shape[1] > 1:
            proj = R[:, 1:] @ _rng.integers(1, 1 << 20, size=R.shape[1]-1)
            h = state_sums(mults, proj[:, None])[:, 0]
            cand = np.nonzero(h == 0)[0]
            ex = np.zeros(n, dtype=bool)
            if len(cand):
                # exact check: recompute the state's sign vector
                S = np.zeros((len(cand), len(mults)), dtype=np.int64); c = cand.copy()
                # index layout of state_sums: the LAST multiplicity is the slowest block? out = concat over j of (out + ...): j is the slow index of the latest element
                size = n
                for i in range(len(mults)-1, -1, -1):
                    size //= (mults[i] + 1)
                    j = c // size; c = c % size
                    S[:, i] = mults[i] - 2*j
                ok = ~(S @ R[:, 1:]).any(axis=1)
                assert np.array_equal(S[ok] @ R[:, 0], const[cand[ok]])
                ex[cand[ok]] = True
        else:
            ex = np.ones(n, dtype=bool)
        v = -const
        bits = np.zeros(n, dtype=np.uint64)
        bits[ex] = np.left_shift(np.uint64(1), (v[ex] + r).astype(np.uint64))
        if d == 1: v1bit = bits.copy()
        tgt = mM if d % 3 else (m3 if d % 9 else m9)
        tgt |= bits
        if want_terms:
            new = bits & ~seen
            ts = int(sum(w[np.nonzero(new & same)[0]])); to = int(sum(w[np.nonzero(new & other)[0]]))
            if ts or to: terms[d] = (F(ts, den), F(to, den))
        seen |= bits
    def expect(msk):
        pc = popcount(msk)
        return F(int(sum(int(a) * int(b) for a, b in zip(w[pc > 0], pc[pc > 0]))), den)
    tot = mM | m3 | m9
    out = {"Ksame": expect(tot & same), "Kother": expect(tot & other), "KM": expect(mM & same),
           "EN1": expect(m3 & same & ~mM & ~m9), "EN2": expect(m9 & same & ~v1bit), "r": r}
    if want_terms: out["terms"] = terms
    return out
if __name__ == "__main__":
    # cross-check against the direct evaluator
    tests = [([(1,4),(2,4)], 3), ([(1,2),(2,2),(3,2),(6,2)], 9), ([(3,1),(5,1),(6,1),(9,1),(10,1),(12,1)], 15), ([(1,1),(3,1),(4,1),(6,1),(7,1)], 9),
             ([(10,1),(25,1),(40,1),(9,1),(18,1),(27,1),(36,1)], 45), ([(1,2),(3,2),(6,2),(9,2),(18,2)], 27), ([(47,1),(145,1)], 405),
             ([(7,2),(100,1),(33,3),(45,1),(90,2)], 135), ([(5,1),(11,2),(25,1),(30,1),(41,3),(60,2)], 225)]
    for D, L in tests:
        a = analyse_m(D, L); flat = [b for b, k in D for _ in range(k)]
        kd = Kdirect(flat, L)
        print(L, D, a["Ksame"], a["Kother"], "direct:", kd, "agree" if (a["Ksame"], a["Kother"]) == kd else "DIFFER")
    if len(sys.argv) > 1 and sys.argv[1] == "record":
        res = [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]
        a = analyse_m([(b, 2) for b in res], 127575, want_terms=True)
        print("record on Z_127575, twelve pairs: K_same =", a["Ksame"], float(a["Ksame"]), "K_other =", a["Kother"], " equals 9876481/8388608:", a["Ksame"] == F(9876481, 8388608))
        print("credited terms (same parity, other parity) by least divisor:", {d: (str(t[0]), str(t[1])) for d, t in a["terms"].items()})
