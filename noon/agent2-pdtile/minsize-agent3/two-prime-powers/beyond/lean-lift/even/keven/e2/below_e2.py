"""The decoration of 2.10 with x = 1: the pair {1, 1} with 3 times the third text's record (24 elements on Z_127575),
26 elements on Z_382725.  NOT an evaluation on Z_382725: by 2.10, if the two signs at 1 cancel the values are those of
the record; if not, they are the values of D mod 175 (Theorem 1).  Here: D mod 175 exactly, over the 3^13 states of
the thirteen pairs (each pair has the sum 0, 2, -2 with weights 2, 1, 1 out of 4), with the tools of kev.py."""
import itertools, numpy as np
from fractions import Fraction as Fr
from kev import rem_table, divisors, count_distinct
rec = [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]   # the record's twelve pairs
L, M = 382725, 175
res = np.array([1] + [(3 * b) % L for b in rec], dtype=np.int64) % M                              # thirteen pairs modulo 175
ds = divisors(M); low = np.array(list(itertools.product((0, 1, -1), repeat=10)), dtype=np.int64)  # ten pairs at once
tot = 0; cond = 0; wtot = 0; wcond = 0
for top in itertools.product((0, 1, -1), repeat=3):          # top[0] is the pair at 1
    C = np.hstack([np.tile(np.array(top, dtype=np.int64), (low.shape[0], 1)), low]) * 2          # the sums of the pairs
    w = (1 << (C == 0).sum(axis=1)).astype(object)                                                # weight * 4^13
    vals, exs = [], []
    for d in ds:
        Mx = C @ rem_table(d)[res % d]
        exs.append(~np.any(Mx[:, 1:] != 0, axis=1) if Mx.shape[1] > 1 else np.ones(C.shape[0], dtype=bool)); vals.append(-Mx[:, 0])
    c = count_distinct(vals, exs, parity=0).astype(object)
    s = int((c * w).sum()); ws = int(w.sum()); tot += s; wtot += ws
    if top[0] != 0: cond += s; wcond += ws
assert wtot == 4**13
KM = Fr(tot, wtot); Ec = Fr(cond, wcond); record = Fr(9876481, 8388608)
print("K_same(D mod 175) =", KM, float(KM), "(the referee's report: 16919043/16777216)")
print("E[number of values of the parity of r of D mod 175 | the signs at 1 do not cancel] =", Ec, float(Ec))
K = record / 2 + Ec / 2
print("K_same(D) = record/2 + that/2 =", K, float(K), " (the referee's report: 18334211/16777216);  minus (1 + record)/2:", K - (1 + record) / 2)
