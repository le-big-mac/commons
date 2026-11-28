# Referee: K_same, K_other of a family member by listing ALL signings, exactly, for up to 28 elements.
# Method (from the definition, exact integers): with M(eps) = (class sums) * prod_{p|d}(1 - X^(d/p)) (linear in eps) and
# W = the same operator on delta_0, v_d exists iff M + vW = 0 with v = -M[0], i.e. iff N(eps) := M - M[0]*W = 0.
# N is linear, so with eps = (lo, hi): N_lo[lo] = -N_hi[hi].  Rows are identified exactly (np.unique on the rows,
# restricted to the columns where any generator is nonzero), then every pair (lo, hi) is visited.
import sys, time
import numpy as np
from fractions import Fraction as Fr
from ref import pf, divisors, signings, op, count_distinct, BIG

def run(D, L, nlo):
    r = len(D); lo_el = D[r-nlo:]; hi_el = D[:r-nlo]
    Elo = signings(len(lo_el)).astype(np.int16); Ehi = signings(len(hi_el)).astype(np.int16)
    ds = divisors(L)
    idL = []; idH = []; v0L = []; v0H = []
    for d in ds:
        gens = np.zeros((r + 1, d), dtype=np.int16)
        for i, b in enumerate(hi_el + lo_el): gens[i, b % d] = 1
        gens[r, 0] = 1
        G = op(gens, d, 1)                       # rows: operator applied to delta_(b mod d); last row W
        cols = np.nonzero(np.any(G != 0, axis=0))[0]
        assert cols[0] == 0 and G[r, 0] == 1
        G = G[:, cols]; W = G[r]
        MH = Ehi @ G[:len(hi_el)]; ML = Elo @ G[len(hi_el):r]
        NH = MH - MH[:, :1]*W[None, :]; NL = ML - ML[:, :1]*W[None, :]
        both = np.concatenate([NL, -NH], axis=0)
        _, inv = np.unique(both, axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        idL.append(inv[:NL.shape[0]].astype(np.int32)); idH.append(inv[NL.shape[0]:].astype(np.int32))
        v0L.append(-ML[:, 0].astype(np.int64)); v0H.append(-MH[:, 0].astype(np.int64))
    idL = np.stack(idL, axis=1); v0L = np.stack(v0L, axis=1)     # (nlo signings, divisors)
    idH = np.stack(idH, axis=1); v0H = np.stack(v0H, axis=1)
    same = other = 0; ex = np.zeros(len(ds), dtype=np.int64)
    par_r = r % 2
    for h in range(idH.shape[0]):
        ok = idL == idH[h][None, :]
        v = v0L + v0H[h][None, :]
        ex += ok.sum(axis=0)
        odd = ((v - par_r) % 2) == 1
        Vo = np.where(ok & odd, v, BIG); Vs = np.where(ok & ~odd, v, BIG)
        for V, which in ((Vo, 0), (Vs, 1)):
            V.sort(axis=1)
            c = int((1 + (V[:, 1:] != V[:, :-1]).sum(axis=1) - (V[:, -1] == BIG)).sum())
            if which == 0: other += c
            else: same += c
    N = 1 << r
    return Fr(same, N), Fr(other, N), {d: str(Fr(int(e), N)) for d, e in zip(ds, ex)}

if __name__ == '__main__':
    from c1num import K_family
    which = sys.argv[1]
    cases = {'3-5-7': ([3, 5, 7], 6), '3-5-7-11': ([3, 5, 7, 11], 10), '3-5-11-13': ([3, 5, 11, 13], 12), '5-7-11-13': ([5, 7, 11, 13], 12)}
    P, nlo = cases[which]
    L = 1
    for p in P: L *= p
    D = [(L//p)*t for p in P for t in range(1, p)]
    t0 = time.time()
    ks, ko, ex = run(D, L, nlo)
    fo, fs = K_family(P)
    print("family", P, "on Z_%d," % L, len(D), "elements, all 2^%d signings:" % len(D), "K_same", ks, "K_other", ko)
    print("   formula C1 (a): K_same", fs, "K_other", fo, "  equal:", ks == fs and ko == fo)
    print("   P(v_d exists):", ex)
    print("   seconds", round(time.time() - t0, 1))
