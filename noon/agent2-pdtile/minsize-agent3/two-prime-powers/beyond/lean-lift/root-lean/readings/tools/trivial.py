# Reader's check, exact integers only.
# (1) For which m does "at most 2^m signings are bad" alone give statements 5 and 6?
#     Statement 5: B^2 * m <= 36 * 4^m ; statement 6: B^2 * m <= 144 * 4^m ; B <= 2^m.
#     The largest B that the inequality allows, against 2^m, for every m up to MMAX.
# (2) The same with B <= 2^m - 2 (on odd n a good signing exists for m >= 1, and its negative is good too).
# (3) The library's older bound 2 * d * C(m, m//2) (d = number of divisors of the odd part) against 6 and 12:
#     for which d is (2 d C(m, m//2))^2 * m <= 36 * 4^m (resp. 144 * 4^m) for EVERY m up to MMAX.
# (4) The auditor's two largest values as share * sqrt(m): 0.8231 and 3.263 are B^2 m / 4^m; their square roots.
from math import comb, isqrt
MMAX = 3000

def largest_B(c, m):
    # largest integer B with B^2 * m <= c * 4^m  (m >= 1)
    return isqrt(c * 4**m // m)

for c, name in ((36, "statement 5 (36)"), (144, "statement 6 (144)")):
    triv = [m for m in range(0, MMAX + 1) if (2**m) ** 2 * m <= c * 4**m]
    assert triv == list(range(0, max(triv) + 1))
    triv2 = [m for m in range(1, MMAX + 1) if (2**m - 2) ** 2 * m <= c * 4**m]
    print(name, ": B = 2^m satisfies it exactly for m = 0 ..", max(triv),
          "| with B = 2^m - 2: for m = 1 ..", max(triv2), "(contiguous:", triv2 == list(range(1, max(triv2) + 1)), ")")
    for m in (max(triv), max(triv) + 1, max(triv) + 2, 2 * max(triv), 4 * max(triv)):
        B = largest_B(c, m)
        print("   m =", m, ": largest B allowed / 2^m =", B / 2**m if m < 1000 else float(B) / float(2**m))

for c, name in ((36, "against 36 (odd n; d = d(n))"), (144, "against 144 (every n; d = d(n'))")):
    ok = []
    for d in range(1, 13):
        good = all((2 * d * comb(m, m // 2)) ** 2 * m <= c * 4**m for m in range(0, MMAX + 1))
        first_bad = next((m for m in range(0, MMAX + 1) if (2 * d * comb(m, m // 2)) ** 2 * m > c * 4**m), None)
        ok.append((d, good, first_bad))
    print("library's 2*d*C(m, m//2) is at most the new bound for every m <=", MMAX, name, ":",
          [d for d, g, _ in ok if g], "| first m where it exceeds, for the other d:", [(d, fb) for d, g, fb in ok if not g])

print("sqrt(0.8231) =", 0.8231 ** 0.5, " sqrt(3.263) =", 3.263 ** 0.5, " 2*2.893 =", 2 * 2.893,
      " sqrt(121/4), sqrt(121), sqrt(25) =", (121 / 4) ** 0.5, 121 ** 0.5, 25 ** 0.5)
print("16(M+1) <= (M+5)^2 for M = 0..10^5:", all(16 * (M + 1) <= (M + 5) ** 2 for M in range(0, 100001)),
      "| equality at:", [M for M in range(0, 1000) if 16 * (M + 1) == (M + 5) ** 2])
