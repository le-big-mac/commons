import rfcount as rc, rfan
fails = []
named = [
 ("(b2) = 120, Z_15", [10, 10, 1, 1, 7, 7, 3, 3, 3, 3, 8, 8, 9, 9, 9, 9, 9, 9, 14, 14], 15, (10, 6, 4)),
 ("(b1) = 32, Z_15", [5, 5, 11, 11, 12, 12, 7, 7, 3, 3, 3, 3, 13, 13, 9, 9, 9, 9, 4, 4], 15, (10, 6, 4)),
 ("the brief's (10,6,4), Z_2835", [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430], 2835, (10, 6, 4)),
 ("S' = 492, Z_15", [0, 0, 6, 6, 12, 12, 3, 3, 9, 9, 4, 4, 4, 4, 4, 4, 14, 14, 14, 14], 15, (10, 6, 4)),
 ("search B best, Z_25725", [3133, 3133, 6306, 6306, 8664, 8664, 12188, 12188, 13545, 13545, 16467, 16467, 16553, 16553, 19245, 19245, 21568, 21568, 21998, 21998], 25725, (10, 6, 4)),
]
for name, B, n, want in named:
    r = rfan.analyse(B, n, want, fails, name)
    print(name, r, flush=True)
print("FAILS:", fails)
# a multiset with first split (12,4,4), heavy (4,4,4,4,4), in which X u Y has the vector (4,3,3,3,3) (Lemma C (H), mixed parities)
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
cells = [(0, 0, 0), (0, 0, 1), (0, 0, 2), (0, 0, 3)]
for t in range(1, 5): cells += [(1, t, 4), (0, t, 5), (0, t, 6), (2, t, 4)]
B = [crt([(a, 3), (b, 5), (c, 7)]) for a, b, c in cells]
r = rfan.analyse(B, 105, (12, 4, 4), fails, "(4,3,3,3,3)")
print("(12,4,4) with the vector (4,3,3,3,3) of X u Y, Z_105:", B, r, flush=True)
import numpy as np
A = [B[i] for i, c in enumerate(cells) if c[0] != 2]
NA, bs, s = rc.nprime(A, 35)
print("  N'(X u Y): number", int(NA.sum()), "sums", sorted(set(int(s[t]) for t in np.nonzero(NA)[0])))
print("FAILS:", fails)
# kind (b2) with N'(Y u Z) of the second type (Y u Z: six single elements of a full group (4,1^6) of 7 in one class of 5)
cells = [(0, 0, 0)] + [(0, c, 3) for c in range(5)] + [(0, 2, 5), (0, 2, 5), (0, 4, 6), (0, 4, 6)] + [(1, 0, j) for j in range(1, 7)] + [(2, c, 0) for c in range(1, 5)]
B = [crt([(a, 3), (b, 5), (c, 7)]) for a, b, c in cells]
fails2 = []
r = rfan.analyse(B, 105, (10, 6, 4), fails2, "second type")
print("(10,6,4) with N'(Y u Z) of sum +-2, Z_105:", B, r, flush=True)
print("FAILS:", fails2)
