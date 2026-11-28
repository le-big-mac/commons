# Referee: K_same, K_other of a larger decoration by listing ALL signings (no symmetry), with the linear split
# M(eps) = M_low[lo] + M_high[hi] of the exact test of ref.py.  Also (optional) the check of Proposition B's
# description V_eps = v_1 + { sum_{p in S} e_p p : S subset F } signing by signing for a family member.
import sys, time, itertools
import numpy as np
from fractions import Fraction as Fr
from ref import *

def canon(V):
    V = np.sort(V, axis=1)
    dup = np.zeros(V.shape, dtype=bool); dup[:, 1:] = V[:, 1:] == V[:, :-1]
    V = np.where(dup, BIG, V)
    return np.sort(V, axis=1)

def K_big(D, L, family_primes=None, terms=False):
    r = len(D); h = r // 2
    lo_idx = list(range(h)); hi_idx = list(range(h, r))
    Elo = signings(h); Ehi = signings(r - h)
    ds = divisors(L)
    tabs = {}
    for d in ds:
        def tab(idx, E):
            C = np.zeros((E.shape[0], d), dtype=np.int16)
            for j, i in enumerate(idx): C[:, D[i] % d] += E[:, j].astype(np.int16)
            return op(C, d, 1)
        W = np.zeros(d, dtype=np.int16); W[0] = 1; W = op(W, d, 0)
        tabs[d] = (tab(lo_idx, Elo), tab(hi_idx, Ehi), W)
    nlo = Elo.shape[0]
    same_tot = 0; other_tot = 0; descr_bad = 0
    newcount = {d: [0, 0] for d in ds}   # new at d with parity other / same
    exists_count = {d: 0 for d in ds}
    for hi in range(Ehi.shape[0]):
        vals = {}
        for d in ds:
            ML, MH, W = tabs[d]
            T = ML + MH[hi][None, :]
            v = -T[:, 0].astype(np.int64)
            ok = np.all(T + (v[:, None]*W[None, :]).astype(np.int16) == 0, axis=1)
            vals[d] = (ok, v)
            exists_count[d] += int(ok.sum())
        other = count_distinct([vals[d][1] for d in ds], [vals[d][0] & (((vals[d][1] - r) % 2) == 1) for d in ds])
        same = count_distinct([vals[d][1] for d in ds], [vals[d][0] & (((vals[d][1] - r) % 2) == 0) for d in ds])
        other_tot += int(other.sum()); same_tot += int(same.sum())
        if terms:
            for d in ds:
                if d == 1: continue
                nw = new_at(vals, d); par = ((vals[d][1] - r) % 2) == 1
                newcount[d][0] += int((nw & par).sum()); newcount[d][1] += int((nw & ~par).sum())
        if family_primes:
            # signs of the elements: element i has sign Elo[:, i] (i < h) or Ehi[hi, i-h]
            def sign(i): return Elo[:, i] if i < h else np.full(nlo, Ehi[hi, i - h])
            flat = {}; e = {}
            for p in family_primes:
                idx = [i for i, b in enumerate(D) if b % p != 0]
                assert len(idx) == p - 1
                S = np.stack([sign(i) for i in idx], axis=1)
                flat[p] = np.all(S == S[:, :1], axis=1); e[p] = S[:, 0]
            v1 = vals[1][1]
            cols = []; masks = []
            for k in range(len(family_primes) + 1):
                for Sub in itertools.combinations(family_primes, k):
                    val = v1.copy(); m = np.ones(nlo, dtype=bool)
                    for p in Sub: val = val + e[p]*p; m &= flat[p]
                    cols.append(np.where(m, val, BIG))
            pred = canon(np.stack(cols, axis=1))
            act = canon(np.stack([np.where(vals[d][0], vals[d][1], BIG) for d in ds], axis=1))
            w = min(pred.shape[1], act.shape[1])
            okrow = np.all(pred[:, :w] == act[:, :w], axis=1) & np.all(pred[:, w:] == BIG, axis=1) & np.all(act[:, w:] == BIG, axis=1)
            descr_bad += int((~okrow).sum())
    N = 1 << r
    res = {'K_same': Fr(same_tot, N), 'K_other': Fr(other_tot, N), 'signings': N}
    if family_primes: res['signings where V differs from Proposition B description'] = descr_bad
    if terms: res['new at d: (other parity, same parity) / 2^r'] = {d: tuple(str(Fr(x, N)) for x in newcount[d]) for d in ds if d > 1 and sum(newcount[d])}
    return res

if __name__ == '__main__':
    which = sys.argv[1]
    t0 = time.time()
    if which == 'fam105':
        D = [35, 70] + [21*t for t in range(1, 5)] + [15*t for t in range(1, 7)]
        print("family 3,5,7 on Z_105, 12 elements:", K_big(D, 105, [3, 5, 7], True))
    if which == 'fam165':
        D = [55, 110] + [33*t for t in range(1, 5)] + [15*t for t in range(1, 11)]
        print("family 3,5,11 on Z_165, 16 elements:", K_big(D, 165, [3, 5, 11], True))
    if which == 'fam1155':
        D = [385, 770] + [231*t for t in range(1, 5)] + [165*t for t in range(1, 7)] + [105*t for t in range(1, 11)]
        print("family 3,5,7,11 on Z_1155, 22 elements:", K_big(D, 1155, [3, 5, 7, 11], True), flush=True)
    print("seconds", round(time.time() - t0, 1))
