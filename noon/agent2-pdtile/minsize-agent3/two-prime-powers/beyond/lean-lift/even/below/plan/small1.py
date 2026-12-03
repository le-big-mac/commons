# small numbers for the plan, by command: ratios of the exact NP(r), the Rules' bound for 24, the least multiplicity h
# with 1.182175*c_h <= 1/sqrt(m), and the least class size h with 0.009271*c_h <= 0.035*c_m
from math import comb, sqrt
NPx = dict(zip(range(10, 25, 2), [2, 8, 34, 136, 544, 2178, 8206, 30928]))
print("NP(r)/2^r and NP(r)/C(r,r/2):", "; ".join(f"{r}: {v / 2 ** r:.6f}, {v / comb(r, r // 2):.5f}" for r, v in NPx.items()))
print("Rules alone at 24 (largest row 593440): (593440 + 2704156)*sqrt(24)/2^24 = %.5f; exact value %.5f" % ((593440 + 2704156) * sqrt(24) / 2 ** 24, 3206110 * sqrt(24) / 2 ** 24))
c = lambda r: comb(r, r // 2) / 2 ** r
for m in (26, 40, 60, 100, 200, 400, 1000):
    h1 = next(h for h in range(1, m + 1) if 1.182175 * c(h) <= 1 / sqrt(m))
    h2 = next(h for h in range(1, m + 1) if 0.009271 * c(h) <= 0.035 * c(m))
    h3 = next(h for h in range(1, m + 1) if 0.009271 * c(h) <= min(0.035 * c(m), 0.0034766))
    print(f"m={m}: least multiplicity h with 1.182175*c_h <= 1/sqrt(m): {h1} ({h1 / m:.3f} m); least class size with 0.009271*c_h <= min(0.035*c_m, 0.0034766): {h3} (m/{m / h3:.1f})")
print("count from below at 26 (section 42's table): 12324942*sqrt(26)/2^26 = %.5f; its columns at 5, 7, 11 or 13 together over C(26,13): %.5f" % (12324942 * sqrt(26) / 2 ** 26, (108912 + 8192 + 42) / comb(26, 13)))
print("0.0046355*2^26 = %.0f = %.4f C(26,13)" % (0.0046355 * 2 ** 26, 0.0046355 * 2 ** 26 / comb(26, 13)))
