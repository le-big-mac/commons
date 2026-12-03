# Statement 3: per m, how many patterns prime to 3 have the R1 term (T1) below the R3 term (T3), and the two sums
from fractions import Fraction as Fr
from math import comb
def c_one(r): return Fr(1) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def c_star(r): return Fr(1, 2) if r <= 0 else Fr(comb(r, r // 2), 2 ** r)
def gamma(m, N): return max(2 * c_one(r) * c_one(max(m - 2 * r, r) - 2 * (N - 3)) for r in range(1, (m - 1) // 2 + 1))
def primes_from5(top): return [p for p in range(5, top + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def patterns(m):
    out = []; ps = primes_from5(m)
    for qi, q in enumerate(ps):
        smax = (m - q) // 2
        def rec(i, s, npr, jq):
            if i < 0:
                out.append((q, max(s, (jq - 1) * (q - 1)), npr + 1)); return
            p = ps[i]; rec(i - 1, s, npr, jq); j = 1
            while (j - 1) * (p - 1) <= smax:
                rec(i - 1, max(s, (j - 1) * (p - 1)), npr + 1, jq); j += 1
        j = 1
        while (j - 1) * (q - 1) <= smax:
            rec(qi - 1, 0, 0, j); j += 1
    return out
for m in list(range(5, 42, 2)) + [51, 61, 81]:
    n1 = n3 = neq = 0; s3 = Fr(0); smin = Fr(0); ex = None
    for q, s, npr in patterns(m):
        need = q + 2 * s if (s > 0 or npr == 1) else q + 1
        if m < need: continue
        kap = s + q - 1; kp = kap + (1 if npr >= 2 else 0); Nst = s + q
        t3 = Fr(1, 2 ** (kp - 1)) * c_star(m - 2 * kp + 2); t1 = Fr(1, 2 ** (Nst - 2)) * gamma(m, Nst)
        s3 += t3; smin += min(t3, t1)
        if t1 < t3:
            n1 += 1
            if ex is None: ex = (q, s, npr)
        elif t3 < t1: n3 += 1
        else: neq += 1
    print(f"m={m:2d}: patterns {n1 + n3 + neq:6d}; T1 smaller in {n1}, T3 smaller in {n3}, equal in {neq}; floor(2^m * sum of T3) = {int(s3 * 2 ** m)}, floor(2^m * sum of min) = {int(smin * 2 ** m)}; first pattern with T1 smaller (q, s, primes): {ex}")
