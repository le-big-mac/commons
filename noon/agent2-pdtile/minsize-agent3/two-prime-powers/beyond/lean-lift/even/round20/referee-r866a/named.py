# named.py -- the brief's multiset of the row (8,6,6), counted from the definition by exact3.pieces20
import sys, time
import exact3 as ex

t0 = time.time()
B = [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736]
n = 2835
r = ex.pieces20(B, n)
for k, v in r.items():
    print(k, v)
print("classes modulo 3:", sorted(sum(1 for b in B if b % 3 == c) for c in range(3)))
print("seconds %.1f" % (time.time() - t0))
