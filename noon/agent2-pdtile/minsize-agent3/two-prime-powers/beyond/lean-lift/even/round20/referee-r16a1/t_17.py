# Seventeen elements: seventeen equal signs bad at two coprime divisors (17 and 35); so "at most sixteen" in Remark X (a) cannot be widened.
# Residues (mod 5, mod 7): (0, y) for y = 0..6, and (x, 0) for x = 0..4 twice; modulo 17 the seventeen residues.
import rc
rows = [[0, y] for y in range(7)] + [[x, 0] for x in range(5)] * 2
B = [rc.crt([r[0], r[1], t], [5, 7, 17]) for t, r in enumerate(rows)]; n = 595
ds, M, S = rc.masks(B, n)
print("B =", B, "on Z_595 (", len(B), "elements ); the signing with seventeen equal signs is bad exactly at", [d for j, d in enumerate(ds) if (int(M[0]) >> j) & 1])
