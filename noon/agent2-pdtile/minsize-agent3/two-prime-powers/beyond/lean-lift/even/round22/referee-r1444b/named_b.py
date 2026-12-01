# Referee b: single multisets counted with the referee's programs.
import numpy as np
from cnt_b import *
import t18_b2, t22_b2

def crt3(a, b, c):
    n = 105
    x = 0
    for q, r in ((3, a), (5, b), (7, c)):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

# (1) the author's two multisets of eighteen elements with W = 2346 (from its outputs)
for A, n in (([0, 0, 0, 0, 0, 0, 10, 10, 20, 20, 30, 30, 40, 40, 60, 60, 155, 155], 175),
             ([0, 0, 0, 0, 0, 0, 33, 34, 67, 121, 122, 156, 176, 244, 278, 297, 316, 382], 385),
             ([0, 0, 0, 0, 0, 0, 0, 0, 0, 22, 55, 165, 176, 220, 253, 275, 309, 320], 385)):
    st = {}
    r = t18_b2.analyse(A, n, st)
    print("eighteen:", A, "on Z_%d" % n, ": |N'|, N_5 outside F_0, N_7 outside F_0, largest W over the 3060 positions:", r)
    print("    ", {k: v for k, v in st.items() if k != "count"})

# (2) a multiset built by the referee for |S'| = 1024 + 138 under (6,4,4,4,4), y = (4,0,0,0,0), z = (2,2,0,0,0)
C = [(0, 1, 0)] * 2 + [(0, 2, 1)] * 2 + [(0, 2, 2)] * 2 + [(0, 3, 3)] * 2 + [(0, 3, 4)] * 2 + [(0, 4, 5)] * 2 + [(0, 4, 6)] * 2
Y = [(1, 0, 0)] * 4
Z = [(2, 0, 0)] * 2 + [(2, 1, 0)] * 2
B = [crt3(*t) for t in C + Y + Z]
st = {}
r = t22_b2.analyse(B, 105, st)
print("twenty-two:", B, "on Z_105: row, |S'|, III outside F_0 and N', |N'(B)|:", r)
for k, v in st.items():
    print("    ", k, ":", v)
print("failures (eighteen):", len(t18_b2.fails), "; failures (twenty-two):", len(t22_b2.fails))
