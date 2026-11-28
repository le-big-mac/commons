"""Single decorations quoted in result.md."""
from fractions import Fraction as Fr
from dec import K, values, NOV
def show(L, D, note):
    s, o, per = K(L, D)
    print(f"{note}: Z_{L} D={D} r={len(D)}: K_same {s}, K_other {o}; credited: " + "; ".join(f"d={d}: same {a}, other {b}" for d, (a, b) in per.items() if (a or b) and d > 1))
show(9, [0, 0, 1, 2, 4, 5, 7, 8], "brief's table, type OO at 9 with 8 elements, 0 allowed")
show(9, [1, 2, 4, 5, 7, 8], "the same without the zeros")
show(9, [1, 4, 7, 3, 6], "mixed type, 5 elements: 1/16 at 9")
show(9, [1, 1, 2, 2, 3, 3, 3, 3, 6, 6, 6, 6], "pattern 9 in type EE: 17/512 at 9")
show(15, [3, 5, 6, 9, 10, 12], "1/16 at 15 (Lemma C attained)")
show(21, [7, 14, 3, 6, 9, 12, 15, 18], "1/64 at 21 (Lemma C attained)")
show(35, [7, 14, 21, 28, 5, 10, 15, 20, 25, 30], "1/256 at 35 (Lemma C attained)")
# Lemma P for p = 7: columns 1,2 odd (one element at (i,j), i = 0,1,2), columns 3..6 a pair at (0,j)
def crt(i, j, p): return next(y for y in range(3 * p) if y % 3 == i and y % p == j)
D = sorted([crt(i, j, 7) for j in (1, 2) for i in range(3)] + [crt(0, j, 7) for j in (3, 4, 5, 6) for _ in range(2)])
r = len(D); val = values(21, D); v = val[21]
ev = (v != NOV) & ((v - r) % 2 == 0) & (val[3] != v)
print(f"Lemma P, p = 7: Z_21 D={D} r={r}, n_1, n_2 = {sum(1 for b in D if b % 3 == 1)}, {sum(1 for b in D if b % 3 == 2)}: share {Fr(int(ev.sum()), 2**r)}, bound 5/4^6 = {Fr(5, 4**6)}")
D = sorted([crt(i, j, 5) for j in (1, 2) for i in range(3)] + [crt(0, j, 5) for j in (3, 4) for _ in range(2)])
r = len(D); val = values(15, D); v = val[15]
ev = (v != NOV) & ((v - r) % 2 == 0) & (val[3] != v)
print(f"Lemma P, p = 5: Z_15 D={D} r={r}: share {Fr(int(ev.sum()), 2**r)}, bound 5/256")
