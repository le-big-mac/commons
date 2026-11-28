"""The missing statement (M), tested by exhaustion on Z_pq: for EVERY decoration D on Z_pq, are there "types"
tau_p, tau_q in {s, o} such that, with c_d^same / c_d^other the share of the signings at which v_d exists, has the
parity named and is different from every value at a proper divisor of d,
   c_p^same <= [tau_p = s] e_p,   c_p^other <= [tau_p = o] f_p,   the same for q,
   c_pq^same <= [ss] e_p e_q + [oo] f_p f_q,   c_pq^other <= [so] e_p f_q + [os] f_p e_q ?
e_p = 2^-(2p-4) (17/128 for p = 3) and f_p = 2^-(p-2) are the bounds for one prime (first rank).
usage: test_types.py p q rmax"""
import sys, itertools
from fractions import Fraction
import numpy as np
from kval import redmat, signs

FAILS_SAME = [0]
def e_(p): return Fraction(17, 128) if p == 3 else Fraction(1, 2 ** (2 * p - 4))
def f_(p): return Fraction(1, 2 ** (p - 2))

def run(p, q, r, batch=4000):
    L = p * q; E = signs(r); n2 = E.shape[1]
    Rs = {d: redmat(L, d) for d in (1, p, q, L)}
    it = itertools.combinations_with_replacement(range(1, L), r)
    ep, fp, eq, fq = e_(p), f_(p), e_(q), f_(q)
    lim = {('s', 's'): (ep, 0, eq, 0, ep * eq, 0), ('s', 'o'): (ep, 0, 0, fq, 0, ep * fq),
           ('o', 's'): (0, fp, eq, 0, 0, fp * eq), ('o', 'o'): (0, fp, 0, fq, fp * fq, 0)}
    lim = {k: tuple(float(x) * n2 for x in v) for k, v in lim.items()}     # counts of signings (dyadic: exact in float)
    tot = 0; fails = 0; ex = []; maxc = np.zeros(6); maxK = 0; argK = None; worst = 0.0; argw = None
    while True:
        chunk = list(itertools.islice(it, batch))
        if not chunk: break
        XS = np.array(chunk, dtype=np.int64); nb = len(chunk)
        okv = {}
        for d in (1, p, q, L):
            W = Rs[d][:, XS] @ E                       # k x nb x n2
            ok = ~np.any(W[1:] != 0, axis=0) if W.shape[0] > 1 else np.ones((nb, n2), dtype=bool)
            okv[d] = (ok, -W[0])
        v1 = okv[1][1]
        same = lambda v: (v - r) % 2 == 0
        np_ = okv[p][0] & (okv[p][1] != v1); nq_ = okv[q][0] & (okv[q][1] != v1)
        nL = okv[L][0] & (okv[L][1] != v1) & ~(okv[p][0] & (okv[p][1] == okv[L][1])) & ~(okv[q][0] & (okv[q][1] == okv[L][1]))
        c = np.stack([(np_ & same(okv[p][1])).sum(1), (np_ & ~same(okv[p][1])).sum(1),
                      (nq_ & same(okv[q][1])).sum(1), (nq_ & ~same(okv[q][1])).sum(1),
                      (nL & same(okv[L][1])).sum(1), (nL & ~same(okv[L][1])).sum(1)], axis=1).astype(np.float64)
        good = np.zeros(nb, dtype=bool)
        for k, v in lim.items(): good |= np.all(c <= np.array(v), axis=1)
        good_s = np.zeros(nb, dtype=bool)                 # the three same-parity shares alone
        for k, v in lim.items(): good_s |= np.all(c[:, [0, 2, 4]] <= np.array(v)[[0, 2, 4]], axis=1)
        FAILS_SAME[0] += int((~good_s).sum())
        tot += nb; bad = np.nonzero(~good)[0]; fails += len(bad)
        for i in bad[:5]:
            if len(ex) < 12: ex.append((chunk[i], [str(Fraction(int(x), n2)) for x in c[i]]))
        maxc = np.maximum(maxc, c.max(axis=0))
        Ks = c[:, 0] + c[:, 2] + c[:, 4]
        j = int(Ks.argmax())
        if Ks[j] > maxK: maxK = Ks[j]; argK = chunk[j]
    return tot, fails, ex, [str(Fraction(int(x), n2)) for x in maxc], Fraction(int(maxK), n2), argK

if __name__ == '__main__':
    p, q, rmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    print(f"Z_{p*q}: e_{p} = {e_(p)}, f_{p} = {f_(p)}, e_{q} = {e_(q)}, f_{q} = {f_(q)}; columns of maxima: {p} same, {p} other, {q} same, {q} other, {p*q} same, {p*q} other")
    for r in range(1, rmax + 1):
        tot, fails, ex, maxc, maxK, argK = run(p, q, r)
        print(f"r = {r}: same-parity shares alone without admissible types (running total): {FAILS_SAME[0]}")
        print(f"r = {r}: {tot} decorations, {fails} without admissible types; largest shares {maxc}; largest sum over d > 1 for K_same {maxK} at {argK}", flush=True)
        for D, c in ex: print("   no types:", D, c)
