# Referee z20a, second look (outside my part; for Remark 10 and what a text on the main row starts from): the OTHER lists of shape (A) of
# Proposition 5+ inside the record's frame.  Z_42525 = Z_(3^5 5^2 7) (the record without its residues modulo 11); the class of twenty keeps the
# record's residues modulo 6075 and takes residues modulo 7 in shape (A) at l = 1 with the list named; the four elements of P u P' are laid so that
# B is again (4,4,4,4,4,2,2) modulo 7 (and (6,6,4,4,4) modulo 5).  All 2^24 signings at every divisor, exact; the record reduced has 3206100.
import json
import numpy as np
import zdef
from gen import crt
rng = np.random.default_rng(124)
j43 = json.load(open('/home/agent3/lean/lift-check/even/twenty-four/final43.json'))['24']
n = 42525
rec = [b % n for b in sorted(j43['elements'])]
C = [b for b in rec if b % 3 == 0]; P = [b for b in rec if b % 3 == 1]; P2 = [b for b in rec if b % 3 == 2]
cl9 = {}
for b in C:
    cl9.setdefault(b % 9, []).append(b)
K8 = [v for v in cl9.values() if len(v) == 8][0]; K6, K6b = [v for v in cl9.values() if len(v) == 6]


def lay(nq):
    """residues modulo 7 for C: class q holds nq[q] elements of K8 and 2 - nq[q] of each class of six"""
    out = []; i8 = i6 = i6b = 0
    for q in range(7):
        for _ in range(nq[q]):
            out.append(crt([K8[i8] % 6075, q], [6075, 7])); i8 += 1
        for _ in range(2 - nq[q]):
            out.append(crt([K6[i6] % 6075, q], [6075, 7])); i6 += 1
            out.append(crt([K6b[i6b] % 6075, q], [6075, 7])); i6b += 1
    return out


def count(name, B):
    m = len(B); N = 1 << m
    first = np.zeros(N, dtype=np.int32)
    for d in zdef.divisors(n):
        V = zdef.tensor_rows(B, d)
        r = rng.integers(1, 1 << 20, size=V.shape[1], dtype=np.int64)
        S = zdef.half_sums(V @ r, m)
        cand = np.nonzero(S == 0)[0]
        del S
        step = max(1, min(1 << 16, (1 << 22) // max(1, V.shape[1])))
        keep = np.zeros(len(cand), dtype=bool)
        for i in range(0, len(cand), step):
            keep[i:i + step] = ~np.any(zdef.signs_of(cand[i:i + step], m) @ V, axis=1)
        idx = cand[keep]; idx = idx[first[idx] == 0]; first[idx] = d
    vals, cnts = np.unique(first[first > 0], return_counts=True)
    cl = lambda X, p: sorted([sum(1 for b in X if b % p == c) for c in set(b % p for b in X)], reverse=True)
    Cc = [b for b in B if b % 3 == 0]
    line, P_ = zdef.report("class of twenty", Cc, n, rng)
    print("%s: classes of B modulo 5: %s, modulo 7: %s; the class of twenty modulo 7: %s, |Z(C)| = %d; bad signings of B: %d (the record reduced: 3206100; difference %d); by the least bad divisor: %s" % (
        name, cl(B, 5), cl(B, 7), cl(Cc, 7), int(P_['Z'].sum()), int((first > 0).sum()), int((first > 0).sum()) - 3206100, dict(zip(vals.tolist(), cnts.tolist()))), flush=True)


pp = lambda X, rs: [crt([b % 6075, r], [6075, 7]) for b, r in zip(X, rs)]
# list (4,3,3,3,3,2,2): n_q = (2,2,1,1,1,1,0): C has sizes 2,2,3,3,3,3,4 in the classes 0..6; the four single elements of P u P' go to the classes 2,3,4,5
C1 = lay((2, 2, 1, 1, 1, 1, 0))
count("list (4,3,3,3,3,2,2), P in the classes 2 and 3, P' in 4 and 5", C1 + pp(P, (2, 3)) + pp(P2, (4, 5)))
# list (4,4,3,3,2,2,2): n_q = (2,2,2,1,1,0,0): C has sizes 2,2,2,3,3,4,4; B (4,4,4,4,4,2,2) needs one more in the classes 3 and 4 and two more in one of 0,1,2
C2 = lay((2, 2, 2, 1, 1, 0, 0))
count("list (4,4,3,3,2,2,2), P in the classes 3 and 4, P' both in the class 0", C2 + pp(P, (3, 4)) + pp(P2, (0, 0)))
count("list (4,4,3,3,2,2,2), P in the classes 3 and 0, P' in 4 and 0", C2 + pp(P, (3, 0)) + pp(P2, (4, 0)))
