# Referee jb, second look: recounts and arithmetic for what the revision added.
import random, time
from math import comb, gcd
from fractions import Fraction as Fr
import numpy as np
from reflib import bad_sets, union, divisors, classes, part_prime_to_3, fully_live, lcm, central

T0 = time.time()
def cfr(h):
    return Fr(comb(h, h // 2), 2 ** h)

print("== 1. referee ja's example on Z_55")
B = [4 + 5 * k for k in range(11)]
bad = bad_sets(B, 55)
size = 1 << 11
F0 = bad[1]
Np = union(bad, divisors(55), size) & ~F0
print("  B =", B, " classes modulo 11:", sorted(b % 11 for b in B), " modulo 5:", sorted(set(b % 5 for b in B)))
print("  |F0| =", int(F0.sum()), " |N'| =", int(Np.sum()), " by divisor:", {d: int(bad[d].sum()) for d in sorted(bad)},
      " 0.0046355*2^11 =", float(Fr(46355 * 2 ** 11, 10 ** 7)))
assert int(Np.sum()) == 2 and Fr(46355 * 2 ** 11, 10 ** 7) > 2
idx = np.nonzero(Np)[0]
print("  the two signings (index, number of minus signs):", [(int(i), bin(int(i)).count("1")) for i in idx])

print("== 2. the two contrasts of Remark J7")
B = [0] * 6 + [5, 5, 10, 10]
bad = bad_sets(B, 15)
nb = int(union(bad, divisors(15), 1 << 10).sum())
print("  six copies of 0 beside 5, 5, 10, 10 on Z_15: bad", nb, " C(10,5) =", comb(10, 5))
assert nb == 282
B = [0, 0, 0, 5, 10]
bad = bad_sets(B, 15)
allb = union(bad, divisors(15), 1 << 5)
print("  0, 0, 0, 5, 10 on Z_15: bad", int(allb.sum()), " of sum 0:", int((allb & bad[1]).sum()))
assert int(allb.sum()) == 6 and int(bad[1].sum()) == 0

print("== 3. Corollary J5 (iv), formed again in fractions")
A = Fr(1182175, 10 ** 6)
v = A * A * cfr(27) ** 2 * 32
print("  1.182175^2 * c_27^2 * 32 = %.6f  (%s)" % (float(v), "below 1" if v < 1 else "NOT below 1"))
for a in ("1.18287", "1.18288", "1.182880", "1.182881", "1.18289", "1.1829"):
    a_fr = Fr(a)
    print("    constant %s: %s" % (a, "h0(32) = 27 still" if a_fr * a_fr * cfr(27) ** 2 * 32 < 1 else "27 fails"))
def h0(m, a):
    good = [h for h in range(1, m + 1) if a * a * cfr(h) ** 2 * m < 1]
    assert good == list(range(good[0], m + 1))
    return good[0]
r1 = [h0(m, A) for m in range(26, 39, 2)]
r2 = [h0(m, Fr(1186869, 10 ** 6)) for m in range(26, 39, 2)]
print("  h0(26..38) with 1.182175:", r1, " with 1.186869:", r2, " differ at m =", [26 + 2 * i for i in range(7) if r1[i] != r2[i]])
assert r1 == [23, 25, 27, 27, 29, 31, 33] and r2 == [23, 25, 27, 29, 29, 31, 33]
print("  with 1.186869 at 32: all but", 32 - r2[3], "elements equal; with 1.182175: all but", 32 - r1[3])

print("== 4. the number for the planner's S1; the two rows of (J3)")
x = Fr(34766, 10 ** 7) * Fr(8, 3)
print("  0.0034766*8/3 =", x, "= %.13f" % float(x), "; 0.009270181 below it:", Fr(9270181, 10 ** 9) < x, "; 0.009271 below it:", Fr(9271, 10 ** 6) < x)
fl = [46355 * 2 ** m // 10 ** 7 for m in range(26, 39, 2)]
ev = [2 * (46355 * 2 ** (m - 1) // 10 ** 7) for m in range(26, 39, 2)]
assert fl == [311083, 1244332, 4977330, 19909320, 79637283, 318549134, 1274196537]
assert ev == [311082, 1244332, 4977330, 19909320, 79637282, 318549134, 1274196536]
assert all(e % 2 == 0 and e <= f and f - e <= 1 for e, f in zip(ev, fl))
print("  floors and even numbers as in the text (asserted); shares of the even row:",
      ["%.5f" % (e / comb(m, m // 2)) for e, m in zip(ev, range(26, 39, 2))])
print("  |N'_5| of the list (6,6,4,4,4):", 2 * (comb(6, 4) ** 2 * comb(4, 3) ** 3 + comb(6, 5) ** 2 * comb(4, 4) ** 3),
      "; largest h with 28872 < 0.009271 c_h 2^24:", max(h for h in range(1, 25) if 28872 * 10 ** 6 < 9271 * cfr(h) * 2 ** 24))

print("== 5. the first footing of Remark R: B on Z_n against B read modulo L; Lemma 2 as stated; evenness")
rng = random.Random(77)
tal = dict(multisets=0, with_Np=0, divisor_pairs=0, lemma2_L_bad_not_at_1=0, lemma2_n=0, Lstar_smaller=0, live_differs=0,
           live_nonprime_only=0)
for m in (9, 10, 11, 12):
    for n in (15, 45, 75, 105, 135, 147, 225, 315, 525):
        L = part_prime_to_3(n)
        for fam in range(4):
            for _ in range(20):
                if fam == 0:
                    B = [rng.randrange(n) for _ in range(m)]
                elif fam == 1:
                    half = [rng.randrange(n) for _ in range(m // 2)]
                    B = half + half + ([rng.randrange(n)] if m % 2 else [])
                elif fam == 2:
                    p = rng.choice([q for q in (5, 7) if L % q == 0])
                    x = rng.randrange(n)
                    B = [(x + (n // p) * t + L * rng.randrange(n // L)) % n for t in range(p)]
                    B = (B + [(x + L * rng.randrange(n // L)) % n for _ in range(m)])[:m]
                else:
                    small = rng.sample(range(n), 4)
                    B = [rng.choice(small) for _ in range(m)]
                size = 1 << m
                BL = [b % L for b in B]
                bad = bad_sets(B, n)
                badL = bad_sets(BL, L)
                F0 = bad[1]
                for d in divisors(L):
                    tal['divisor_pairs'] += 1
                    assert np.array_equal(bad[d], badL[d]), ("bad at d differs", B, n, d)
                    if d > 1:
                        assert fully_live(B, n, d) == fully_live(BL, L, d), ("fully live differs", B, n, d)
                    assert np.array_equal(bad[d], bad[d][::-1]), ("not closed under negating all signs", B, n, d)
                for d in divisors(n):
                    assert np.array_equal(bad[d], bad[d][::-1])
                liveL = [d for d in divisors(L) if d > 1 and fully_live(BL, L, d)]
                # Lemma 2 as stated, for B_L on Z_L
                anyL = union(badL, divisors(L), size)
                coverL = union(badL, liveL, size) | badL[1]
                assert np.array_equal(anyL, coverL), ("Lemma 2 fails for B_L", B, n)
                tal['lemma2_L_bad_not_at_1'] += int((anyL & ~badL[1]).any())
                # Lemma 2 as stated, for B on Z_n
                liven = [d for d in divisors(n) if d > 1 and fully_live(B, n, d)]
                assert np.array_equal(union(bad, divisors(n), size), union(bad, liven, size) | F0), ("Lemma 2 fails for B", B, n)
                tal['lemma2_n'] += 1
                Np = union(bad, divisors(L), size) & ~F0
                Ls = 1
                for d in liveL:
                    Ls = lcm(Ls, d)
                assert np.array_equal(Np, union(bad, divisors(Ls), size) & ~F0)
                assert int(Np.sum()) % 2 == 0
                tal['multisets'] += 1
                tal['with_Np'] += int(Np.any())
                tal['Lstar_smaller'] += (Ls < L)
                tal['live_nonprime_only'] += any(any(not fully_live(BL, L, p) for p in (5, 7) if d % p == 0) for d in liveL)
print("  ", tal, " %.0f s" % (time.time() - T0))
print("  asserted in each: bad at d and 'fully live' the same for B on Z_n and for B modulo L (every d | L); Lemma 2 as stated for")
print("  B modulo L and for B; N'(B) = N'_(L*)(B); every set of bad signings closed under negating all signs; |N'| even")
