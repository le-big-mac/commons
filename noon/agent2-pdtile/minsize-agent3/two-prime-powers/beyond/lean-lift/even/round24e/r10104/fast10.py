"""R10104, after the referees' reports: "bad at d" for moduli with many primes.  The same criterion as r10lib.lmatrix
(the matrix M with signs @ M = the coefficients of c(x) * prod_p (x^(d/p) - 1) modulo x^d - 1), formed with arrays, and
a table of the bad signings in which a random integer form only FINDS the candidates: every candidate is then held
against the whole matrix, so the table is exact (a signing with signs @ M = 0 is always a candidate).
use(): makes r10lib.bad_table this routine, so that a1010.analyse and a1010p.analyse_plus run on large moduli."""
import numpy as np
import r10lib as L

RNG = np.random.default_rng(20261202)
_PR = {}


def lmatrix2(B, d, ps):
    pos_all = []; sg_all = []; i_all = []
    for i, b in enumerate(B):
        pos = np.array([b % d], dtype=np.int64); sg = np.array([1], dtype=np.int64)
        for p in ps:
            pos = np.concatenate([(pos + d // p) % d, pos]); sg = np.concatenate([sg, -sg])
        pos_all.append(pos); sg_all.append(sg); i_all.append(np.full(len(pos), i, dtype=np.int64))
    pos = np.concatenate(pos_all); sg = np.concatenate(sg_all); ii = np.concatenate(i_all)
    u, inv = np.unique(pos, return_inverse=True)
    M = np.zeros((len(B), len(u)), dtype=np.int64)
    np.add.at(M, (ii, inv), sg)
    return M


def bad_table_fast(B, n, ds=None):
    if n not in _PR: _PR[n] = sorted(L.factor(n))
    sg = L.signs(len(B)).astype(np.int64); out = {}
    for d in (ds or L.divisors(n)):
        M = lmatrix2(B, d, [p for p in _PR[n] if d % p == 0])
        r = RNG.integers(1, 2 ** 30, size=M.shape[1], dtype=np.int64)
        cand = np.flatnonzero(sg @ (M @ r) == 0)
        bad = np.zeros(len(sg), dtype=bool)
        if len(cand): bad[cand] = ~(sg[cand] @ M).any(axis=1)
        out[d] = bad
    return out


def use():
    L.bad_table = bad_table_fast
