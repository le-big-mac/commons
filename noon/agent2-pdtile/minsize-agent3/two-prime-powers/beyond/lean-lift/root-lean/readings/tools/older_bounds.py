# Reader's second look, exact integers: the older library bounds against statements 3, 5 and 6.
from math import comb
MMAX = 3000
# (a) statement 3 against AllAux.card_badSet_le.  Older: B * 2^mu <= 2^m.  Statement 3: B^2 * m * 4^(mu-1) <= (mu+1) * 4^m.
#     The largest real B the older bound allows is 2^m / 2^mu; it satisfies statement 3's inequality iff m <= 4(mu+1).
ok = True; eq = []
for mu in range(1, 60):
    for m in range(mu + 1, 400):
        B2 = 4**m // 4**mu if m >= mu else 0            # (2^m / 2^mu)^2, exact since m >= mu
        older_implies_new = B2 * m * 4**(mu - 1) <= (mu + 1) * 4**m
        ok &= (older_implies_new == (m <= 4 * (mu + 1)))
        if B2 * m * 4**(mu - 1) == (mu + 1) * 4**m: eq.append((mu, m))
print("older bound at a d of D* implies statement 3 exactly when m <= 4(mu+1):", ok,
      "| the two bounds equal exactly at m = 4(mu+1):", all(m == 4 * (mu + 1) for mu, m in eq), len(eq), "pairs")
# (b) statements 5 and 6 against 2 * d * C(m, m//2): strict for every 1 <= m <= MMAX ?
for c, ds in ((36, (1, 2, 3)), (144, (1, 2, 3, 4, 5, 6, 7))):
    for d in ds:
        strict = all((2 * d * comb(m, m // 2))**2 * m < c * 4**m for m in range(1, MMAX + 1))
        by_statement_1 = 4 * d * d <= c
        print("against", c, "d =", d, ": older bound strictly smaller for every 1 <= m <=", MMAX, ":", strict,
              "| follows for every m from statement 1 (4 d^2 <=", c, "):", by_statement_1)
# (c) d = 7 for every m needs C(m, m//2)^2 * m / 4^m <= 144/196; the paper's (c3) gives < 2/pi.  Largest value met:
best = max(range(1, MMAX + 1), key=lambda m: comb(m, m // 2)**2 * m * 10**12 // 4**m)
print("largest C(m, m//2)^2 * m / 4^m for m <=", MMAX, ": at m =", best, "value", comb(best, best // 2)**2 * best * 10**9 // 4**best / 10**9,
      "| 144/196 =", 144 / 196, "| 36/64 =", 36 / 64, "(d = 4 against 36)")
