"""Single decorations quoted in the text (exact, all signings)."""
from fractions import Fraction as Fr
from eng import *
from test_J import NS, cells_class
def show(name, D, L):
    r = len(D); vals = values(D, L); ks, ko = k_same(D, L, vals); n = 1 << r
    news = {d: Fr(int(new_event(vals, d, r).sum()), n) for d in divisors(L) if d > 1}
    print(f"{name}: {r} elements on Z_{L}; K_same = {ks} = {float(ks):.9f}; shares of N_d: " + ", ".join(f"{d}: {s}" for d, s in news.items() if s))
    for p in prime_factors(L):
        a = 1
        while L % p**a == 0: print(f"    NS({p}, {a}) = {NS(D, L, p, a)}", end=""); a += 1
    print()
show("E1: pattern 25 at 1/1024 with level 1 of 5 silent", [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 25)
show("E2: pattern 5 at 1/128 with two cells (odd)", [5, 10, 15, 20, 1, 6, 11, 16, 21], 25)
show("E3: 175 = 25*7 with two cells at 1/512, level 2 of 5 silent", [25, 50, 75, 100, 125, 150, 21, 56, 91, 126, 161], 175)
show("E4: ten singles on Z_35", [7, 14, 21, 28, 5, 10, 15, 20, 25, 30], 35)
show("E5: fours for 5 with pairs for 7 would have 28 elements; fours for 5 alone", [7 * i for i in (1, 2, 3, 4) for _ in range(4)], 35)
show("E6: chain for 5 of depth 1 times chain for 7 of depth 1", [7 * i for i in (1, 2, 3, 4) for _ in range(2)] + [5 * x for x in range(1, 7) for _ in range(2)], 35)
show("E7: chain for 5 of depth 2 on Z_25", [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 10, 10, 15, 15, 20, 20], 25)
show("E8: fours in the four classes of 5, then pairs at level 2 (Z_25)", [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [5, 5, 10, 10], 25)
