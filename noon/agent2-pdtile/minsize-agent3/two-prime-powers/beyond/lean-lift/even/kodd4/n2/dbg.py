import random, sys
sys.argv = ["x", "1", "1"]
from fractions import Fraction
from nlib import *
import importlib
src = open("tests.py").read().split("t0 = time.time()")[0]
exec(src)
rng = random.Random(5)
found = 0
for t in range(4000):
    v = rng.choice([[3, 5, 7], [3, 5, 7, 11], [5, 7, 11], [3, 7, 11]])
    A = treelike(v, rng, rng.choice([1, 2, 3, 5, 8]))
    adj = adjacency(A)
    if not any(adj):
        continue
    a, b = N_exact(v, A), product_formula(v, A)
    if a != b:
        found += 1
        if found <= 3:
            print(v, [bin(x) for x in A], a, b, N_brute(v, A) if popcount(sum(1 << e for e in elements(A))) <= 18 else "big", [etype(A, x) for x in elements(A) if len(etype(A, x)) > 1], is_forest_incidence(A))
print("found", found)
