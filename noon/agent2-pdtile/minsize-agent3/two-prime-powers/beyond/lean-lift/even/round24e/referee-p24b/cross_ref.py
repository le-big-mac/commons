# Referee: my counter on pairs that the author's text reports (named pairs of part 3), to hold the two counters
# against each other; and the largest pairs of my climbs recounted through a second road (divisor by divisor with
# sets of signings instead of masks).
import numpy as np
from reflib import Cls, count_pairs, divisors, redmat, signs
from pairs_ref import check_pair

T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
N1 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]


def second_road(A, Kk, n):
    """pairs by the definition, a second time: for every signing of C the set of its divisors as a Python set"""
    def table(X):
        S = signs(len(X))
        out = []
        sums = S.sum(1)
        per_d = {}
        for d in divisors(n):
            z = np.exp(2j * np.pi * (np.array([x % d for x in X]) / d))
            per_d[d] = np.nonzero(np.abs(S @ z) < 1e-7)[0]
        ds = {}
        for d, idx in per_d.items():
            for i in idx:
                ds.setdefault(int(i), set()).add(d)
        return ds, sums
    dc, sc = table(A)
    dk, sk = table(Kk)
    # group by frozenset
    from collections import Counter
    gc = Counter((frozenset(v), int(sc[i]) == 0) for i, v in dc.items())
    gk = Counter((frozenset(v), int(sk[i]) == 0) for i, v in dk.items())
    tot = 0
    for (f1, z1), c1 in gc.items():
        for (f2, z2), c2 in gk.items():
            if (f1 & f2) and not (z1 and z2):
                tot += c1 * c2
    return tot


def run(name, A, Kk, n, expect=None):
    C, K = Cls(A, n), Cls(Kk, n)
    rec = check_pair(C, K, name)
    t2 = second_road(A, Kk, n)
    assert t2 == rec[0], (name, t2, rec[0])
    s = f"{name}: Z_{n}: {rec[0]} pairs (type A {rec[2]}, type B {rec[3]}); second road: {t2}; C {(C.j, C.split)} |O| {rec[9]} |N'| {rec[10]}; K {(K.j, K.split)} |O| {rec[11]} |N'| {rec[12]}; the number of its own case {rec[1]}"
    if expect is not None:
        s += f"; the author's count: {expect}: " + ("EQUAL" if expect == rec[0] else "DIFFERENT")
    print(s)


run("C = T12's twelve, K = ten equal elements", T12, [0] * 10, 45, 38808)
run("C = twelve equal elements, K = N1's ten", [0] * 12, N1, 45, 36960)
run("C = 9*T12, K = 9*N1", [9 * t for t in T12], [9 * t for t in N1], 405, 23232)
run("C = 3*T12, K = 9*N1", [3 * t for t in T12], [9 * t for t in N1], 405, 35668)
run("C = 9*T12, K = 3*N1", [9 * t for t in T12], [3 * t for t in N1], 405, 34904)
run("C = T12 read on Z_405, K = (6,2,2) in one class modulo 45", T12, [0, 0, 0, 0, 0, 0, 45, 45, 90, 90], 405, 40728)
run("the author's largest: C = 9*T12, K = [171 x4, 285 x2, 291 x2, 366 x2]", [45, 45, 198, 198, 234, 234, 243, 243, 261, 261, 342, 342],
    [171, 171, 171, 171, 285, 285, 291, 291, 366, 366], 405, 41280)
run("the referee's climb (the class of ten first), Z_405", [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114], [0, 0, 0, 0, 0, 0, 170, 170, 325, 325], 405)
run("the referee's climb (the class of ten first), Z_1215", [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114],
    [2, 2, 162, 162, 247, 247, 567, 567, 972, 972], 1215)
run("the referee's climb (the class of twelve first), Z_1215", [6, 6, 6, 6, 246, 246, 251, 251, 541, 541, 981, 981],
    [0, 0, 9, 9, 18, 18, 81, 81, 162, 162], 1215)
print("no assertion failed")
