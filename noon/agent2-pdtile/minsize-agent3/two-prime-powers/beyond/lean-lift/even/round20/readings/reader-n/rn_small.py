# Small checks with the reader's counter: the multisets that section 17 of the note names for three to eight elements, {0,1,2} on Z_6,
# two numbers of the picture's family test, and the test whether an affine map of Z_14175 takes one (10,6,4) multiset to the other.
import sys, time
from math import gcd
import numpy as np
from rn_core import bad_set, first_split
rng = np.random.default_rng(3)
for B, n in (([0, 1, 2], 12), ([0, 1, 2], 6), ([0, 1, 2], 3), ([0, 0, 0, 1], 2), ([0, 1, 2, 3, 9], 30), ([0, 1, 2, 3, 9], 15), ([0, 0, 1, 2, 2, 4], 6), ([0, 3, 9, 12, 32, 141, 202], 210), ([0, 0, 0, 0, 1, 2, 2, 4], 6)):
    bad, per = bad_set([b % n for b in B], n, rng)
    print("m = %d: %s on Z_%d: %d bad of %d; good share %s" % (len(B), B, n, int(bad.sum()), 1 << len(B), 1 - int(bad.sum()) / (1 << len(B))))
# picture: 22a with four marks at hour 827 (24 marks), 24a with two marks at hour 625 (22 marks)
a22 = [104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708, 2780]
B = [x for x in a22 for _ in (0, 1)] + [827, 827]
t0 = time.time(); bad, per = bad_set(B, 2835, rng)
print("22a with four marks at 827: %d of %d (family_test.out: 3204444); %.1f s" % (int(bad.sum()), 1 << len(B), time.time() - t0))
a24 = [479, 617, 625, 625, 881, 1232, 1395, 1395, 1826, 2063, 2243, 2804]
B = [x for x in a24 for _ in (0, 1)]
B.remove(625); B.remove(625)
t0 = time.time(); bad, per = bad_set(B, 2835, rng)
print("24a with two marks at 625 (22 marks): %d of %d (family_test.out: 833796); %.1f s" % (int(bad.sum()), 1 << len(B), time.time() - t0))
# v7's marking for 24: the 22-marking of section 33 with two more marks on its hour of four -- not rebuilt here.
# affine maps
n = 14175
A = sorted([891, 1299, 1302, 3160, 3573, 4149, 6320, 7750, 9505, 14015])
Bm = sorted([656, 777, 1061, 7321, 7503, 7779, 8100, 9076, 9327, 9616])
units = [a for a in range(1, n) if gcd(a, n) == 1]
found = []
tried = 0
Bset = set(Bm)
for a in units:
    aA = [(a * x) % n for x in A]
    for target in Bm:
        c = (target - aA[0]) % n
        tried += 1
        if all(((y + c) % n) in Bset for y in aA):
            found.append((a, c))
print("units a modulo 14175:", len(units), "; pairs (a, c) tried (c forced by the image of the first element):", tried, "; maps x -> a x + c that take the first multiset onto the second:", found)
# invariants that differ, if any: the multiset of differences modulo each prime power
def profile(X, q):
    from collections import Counter
    return sorted(Counter(sorted(Counter(x % q for x in X).values(), reverse=True)).items())
for q in (3, 9, 27, 81, 5, 25, 7):
    cA = sorted(__import__("collections").Counter(x % q for x in A).values(), reverse=True)
    cB = sorted(__import__("collections").Counter(x % q for x in Bm).values(), reverse=True)
    print("  class sizes (pairs) modulo %d: first %s second %s" % (q, cA, cB))
