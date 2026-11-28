import random, sys
sys.argv = ["x", "1", "1"]
from fractions import Fraction
from nlib import *
src = open("tests.py").read().split("t0 = time.time()")[0]
exec(src)
v = [11, 13, 17, 19, 23]
A = [int(s, 2) for s in ['0b1111111111', '0b10000000001111101111110000000000', '0b11011111111111110000000000000000000001', '0b11111111111111101100000000000000000000000000000000100000', '0b111111110111111111111100000000000000000000000000000001000000000000000000000000']]
print([popcount(a) for a in A])
print([(x, etype(A, x)) for x in elements(A) if len(etype(A, x)) > 1], is_forest_incidence(A))
adj = adjacency(A)
n = len(v)
for F in range(1, 1 << n):
    u = 0
    for i in range(n):
        if F >> i & 1: u |= A[i]
    c = len(comps_of(F, adj, n))
    lhs = Fraction(2 ** c, 2 ** popcount(u))
    rhs = Fraction(1)
    for i in range(n):
        if F >> i & 1: rhs *= Fraction(1, 2 ** (v[i] - 2))
    if lhs != rhs: print("law differs at", [v[i] for i in range(n) if F >> i & 1], lhs / rhs)
a, b = N_exact(v, A), product_formula(v, A)
print(a, b, float(a - b))
