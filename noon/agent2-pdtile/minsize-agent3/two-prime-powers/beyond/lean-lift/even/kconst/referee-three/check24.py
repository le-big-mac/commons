"""Referee: a second look at the decorations of 24 elements, by a different test of "Q(zeta_d) is an integer".
For every state (the sums of the 12 pairs: 3^12 states) and every divisor d > 1: Q(zeta_d) = sum_j c_j exp(2 pi i b_j / d)
in floating point; "integer" if the imaginary part and the distance of the real part to an integer are below 1e-9.
This is compared, state by state and divisor by divisor, with the exact test of kk.py (coordinates in the tensor
power basis), and K_same is counted again from the floating-point values (rounded).  A check of the exact program,
not a proof by itself; it also reports the smallest distance to an integer among the states that are NOT integers."""
import sys, math
from fractions import Fraction as F
import numpy as np
from kk import divisors, vec
cases = {"25515": (25515, [738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490]),
         "127575": (127575, [5104, 6075, 9479, 17502, 24840, 26253, 45201, 48600, 102870, 110835, 111555, 125550]),
         "405": (405, [6, 18, 27, 164, 244, 246, 297, 333])}
for name in sys.argv[1:]:
    L, res = cases[name]; n = len(res); r = 2 * n; ns = 3 ** n
    C = np.zeros((ns, n), dtype=np.int16); W = np.ones(ns, dtype=np.int64); rep = ns
    for j in range(n):
        rep //= 3
        C[:, j] = np.tile(np.repeat(np.array([-2, 0, 2], dtype=np.int16), rep), ns // (rep * 3))
        W *= np.tile(np.repeat(np.array([1, 2, 1], dtype=np.int64), rep), ns // (rep * 3))
    Cf = C.astype(np.float64)
    vals = [(-C.sum(axis=1)).astype(np.int64)]; oks = [np.ones(ns, dtype=bool)]
    disagree = 0; mingap = 9.0
    for d in divisors(L):
        if d == 1: continue
        z = Cf @ np.exp(2j * np.pi * np.array(res) / d)
        dist = np.maximum(np.abs(z.imag), np.abs(z.real - np.round(z.real)))
        okf = dist < 1e-9; vf = -np.round(z.real).astype(np.int64)
        A = np.stack([vec(d, b) for b in res], axis=1); N = np.unique(A[1:], axis=0)
        oke = np.ones(ns, dtype=bool)
        for row in N: oke &= (C @ row.astype(np.int16) == 0)
        ve = -(C @ A[0].astype(np.int16)).astype(np.int64)
        disagree += int((okf != oke).sum()) + int((oke & (vf != ve)).sum())
        if (~okf).any(): mingap = min(mingap, float(dist[~okf].min()))
        vals.append(vf); oks.append(okf)
    same = 0
    for i in range(len(vals)):
        new = oks[i].copy()
        for j in range(i): new &= ~(oks[j] & (vals[j] == vals[i]))
        assert not np.any(new & ((vals[i] - r) % 2 != 0))
        same += int(W[new].sum())
    print(f"Z_{L}, {r} elements, {ns} states, {len(vals) - 1} divisors > 1: states where the two tests differ: {disagree}; "
          f"smallest distance to an integer among non-integers: {mingap:.3g}; K_same from the floating-point test = {F(same, 2 ** r)}", flush=True)
