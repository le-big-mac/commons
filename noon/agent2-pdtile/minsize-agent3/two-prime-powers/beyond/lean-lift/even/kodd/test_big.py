"""A few larger decorations (15 to 18 elements) through all the checks of test_kodd.py; among them one of shape (S11)
in which D* has values of the parity of its own size at 5 and at 25 (a level of rank 2), which no decoration of the
other runs has."""
import sys, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = ['test_big']
import test_kodd as T
from kodd_lib import K_pair
rng = random.Random(7)
cases = []
# Z_75: b1 = 25, b2 = 50, and pairs at the multiples of 3 that are = 1, 2, 3, 4, 5, 10, 15, 20 modulo 25 (chain of pairs of 5, depth 2)
cases.append((75, [25, 50] + [(51 * c) % 75 for c in (1, 2, 3, 4, 5, 10, 15, 20) for _ in range(2)]))
# Z_75: the same with single elements at 5, 10, 15, 20 modulo 25 in place of the pairs there
cases.append((75, [25, 50] + [(51 * c) % 75 for c in (1, 2, 3, 4) for _ in range(2)] + [(51 * c) % 75 for c in (5, 10, 15, 20)]))
# Z_105: the twelve elements with three or four random multiples of 3 added
base = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
for _ in range(4): cases.append((105, base + [3 * rng.randrange(35) for _ in range(rng.choice([3, 4]))]))
# Z_105: b1 = b2 modulo 35 but not 0 there, singles of 5 and 7 among the multiples of 3, two extras
cases.append((105, [1, 71] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)] + [0, 3, 6]))
# Z_45, Z_135: shape (S11) with a chain of pairs of 3 inside the multiples of 3 and singles of 5
cases.append((45, [10, 35] + [9 * i for i in range(1, 5)] + [3, 3, 6, 6, 15, 15, 30, 30, 0]))
cases.append((135, [55, 110] + [27 * i for i in range(1, 5)] + [9, 9, 18, 18, 45, 45, 90, 90]))
for L, D in cases:
    T.check(L, D)
    ks, ko = K_pair(L, D)
    print(f"Z_{L}, {len(D)} elements {sorted(D)}: K_same = {ks} = {float(ks):.6f}, K_other = {ko} = {float(ko):.6f}", flush=True)
for k in sorted(T.stat): print(f"  {k}: {T.stat[k]}")
print("FAILURES:", len(T.fails))
