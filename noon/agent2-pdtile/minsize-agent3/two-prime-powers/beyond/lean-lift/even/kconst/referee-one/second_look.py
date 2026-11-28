# Second look: single decorations named in the changed text / the author's outputs that I had not recomputed,
# and the figures quoted in combination.md (exact fractions; my sums are taken from sums_ref_42.out).
from fractions import Fraction as Fr
from math import sqrt, pi
from core import measure, signings, structure

print("--- decorations")
cases = [
    ("after_referee.out: largest K_same among test_P.py's decorations, claimed 147/128", 45, [1, 3, 5, 6, 14, 21, 22, 31, 33, 35, 37, 44]),
    ("counts.out, shape (0), claimed 129/128", 45, [1, 7, 10, 16, 19, 25, 28, 30, 34, 37, 43]),
    ("test_lemma_exh.out, two levels, first not silent, claimed 9/8", 9, [1, 1, 2, 2, 3, 6]),
    ("test_lemma outputs, claimed 37/32", 63, [7, 7, 12, 24, 27, 36, 39, 51, 56, 56]),
    ("test_lemma outputs, claimed 73/64", 15, [1, 2, 2, 3, 4, 7, 11, 12, 13, 14]),
    ("test_lemma outputs, claimed 73/64", 135, [9, 18, 36, 63, 72, 99, 117, 126]),
    ("test_lemma outputs, claimed 73/64", 15, [4, 6, 7, 7, 8, 9, 11, 12, 12, 13, 14, 14]),
    ("test_lemma outputs, claimed 73/64", 45, [3, 4, 7, 9, 11, 18, 22, 24, 26, 26, 34, 41]),
    ("test_lemma outputs, claimed 1161/1024", 15, [3, 3, 5, 5, 6, 6, 9, 9, 10, 10, 12, 12]),
    ("head of the changed text: mixed, Z_9, 8 elements, 1/16 at 9", 9, [0, 0, 0, 1, 3, 4, 6, 7]),
]
for name, L, D in cases:
    r, tot, out, ks, ko = measure(L, D)
    print("%s: Z_%d %s: K_same = %s, K_other = %s; credited same: %s" % (
        name, L, D, ks, ko, {d: str(Fr(o['cred_same'], tot)) for d, o in out.items() if o['cred_same']}))

# par. 8, the corrected sentence: largest share of (v_15 exists, = r mod 2, != v_3) : 1/128 at multiples of 3
L, D = 15, [3, 3, 6, 6, 6, 6, 9, 9, 9, 9, 12, 12]
r, tot, W, ex, val = signings(L, D)
ev = ex[15] & (((val[15] - r) % 2) == 0) & ~(ex[3] & (val[3] == val[15]))
ev5 = ev & ~(ex[5] & (val[5] == val[15]))
print("Z_15 %s: P(v_15 exists, = r, != v_3) = %s; and != v_5 as well: %s" % (D, Fr(int(W[ev].sum()), tot), Fr(int(W[ev5].sum()), tot)))

# the twelve elements on Z_105: new at 105, number of cells
L, D = 105, [15, 30, 45, 60, 75, 90, 21, 42, 63, 84, 35, 70]
r, tot, out, ks, ko = measure(L, D)
live, info = structure(L, D)
print("Z_105 twelve: P(v_105 new at 105) = %s, cells k = %d, Lemma C's bound for k = 1: %s" % (Fr(out[105]['new'], tot), info[105]['k'], Fr(1, 2 ** (1 + 3 + 5))))

print("--- figures of combination.md")
c = sqrt(2 / pi)
print("sqrt(2/pi) * 1.248953 = %.8f (claimed < 0.99653); sqrt(pi/2) = %.8f" % (c * 1.248953, sqrt(pi / 2)))
p3 = Fr(17, 128) + Fr(17, 512) + Fr(1, 48)
print("powers of 3 in (1b): 17/128 + 17/512 + 1/48 = %s = %.10f" % (p3, float(p3)))
t1b = Fr(267958, 10 ** 6)
print("0.267958 - 287/1536 = %.10f  (the text writes 0.081109);  1 + 1/6 + that = %.10f (the text writes 1.247776)" % (float(t1b - p3), float(1 + Fr(1, 6) + t1b - p3)))
print("1 + 1/6 + 0.081109 = %.10f" % float(1 + Fr(1, 6) + Fr(81109, 10 ** 6)))
print("powers of 3 in (1c): 1/8 + (1/32)(4/3) = %s" % (Fr(1, 8) + Fr(1, 32) * Fr(4, 3)))
print("margins: sqrt(pi/2) - 1.248953 = %.6f; sqrt(pi/2) - 1.247776 = %.6f" % (sqrt(pi / 2) - 1.248953, sqrt(pi / 2) - 1.247776))
# without Lemma E5: the pattern 5 at 1/64 in place of 257/32768
d5 = Fr(1, 64) - Fr(257, 32768)
print("Lemma E5: 1/64 - 257/32768 = %s = %.8f" % (d5, float(d5)))
print("   (1c) without E5: text's sum 1.248953 + that = %.6f; with my sum 1.248894120 + that = %.6f" % (1.248953 + float(d5), 1.248894120 + float(d5)))
print("   (1b) with the 1/6, without E5: 1.247776 + that = %.6f; with my sum 1.247717045 + that = %.6f" % (1.247776 + float(d5), 1.247717045 + float(d5)))
# Lemma P': what it saves in the sum of (1b): patterns 3p (ranks 1, 1): 2^-(p-1) by Lemma C against 5 * 4^-(p-1)
primes = [p for p in range(5, 200) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
save = sum(Fr(1, 2 ** (p - 1)) - Fr(5, 4 ** (p - 1)) for p in primes)
carry = sum(Fr(5, 4 ** (p - 1)) for p in primes)
print("Lemma P': sum over p >= 5 of (2^-(p-1) - 5*4^-(p-1)) = %.8f (what Lemma P' saves in shape (1b)); the weights 5*4^-(p-1) themselves add up to %.8f" % (float(save), float(carry)))
print("   by p: " + ", ".join("%d: %.8f" % (p, float(Fr(1, 2 ** (p - 1)) - Fr(5, 4 ** (p - 1)))) for p in primes[:6]))
print("   so (1b) with the 1/6 and WITHOUT Lemma P': 1.247776 + %.6f = %.6f" % (float(save), 1.247776 + float(save)))
# the author's 'about 0.002': Lemma C in place of P' only for p = 7 with k = 4 (pattern weight 2^-3 * 2^-6 = 1/512 against 5/4096) and p >= 11
rise = (Fr(1, 512) - Fr(5, 4096)) + sum(Fr(1, 2 ** (p - 1)) - Fr(5, 4 ** (p - 1)) for p in primes if p >= 11)
print("   author's corner figure: (1/512 - 5/4096) + sum over p >= 11 = %.6f; 1.247776 + that = %.6f" % (float(rise), 1.247776 + float(rise)))
