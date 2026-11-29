# Referee: the constants and the nineteen rows recomputed from the proofs' own products (exact).
from fractions import Fraction as Fr
from math import comb


def S(r, v):  # number of signings of r signs with sum v
    return comb(r, (r + v) // 2) if (r + v) % 2 == 0 and abs(v) <= r else 0


# quoted values (Q3, N1) as they stand there
beta = {6: Fr(11, 32), 8: Fr(39, 128), 10: Fr(73, 256), 9: Fr(3, 16)}
E3 = {5: Fr(3, 16), 7: Fr(5, 32)}
out6 = int(beta[6] * 64) - S(6, 0)      # bad signings of six outside sum 0
out8 = int(beta[8] * 256) - S(8, 0)
out10 = int(beta[10] * 1024) - S(10, 0)
x5 = int(E3[5] * 32); l5of5 = 2
x7 = int(E3[7] * 128); l5of7 = int(Fr(3, 64) * 128); l7of7 = int(Fr(1, 64) * 128)
N7 = int(Fr(1, 16) * 128); N9 = int(Fr(13, 256) * 512); N10p = 2
bad9 = int(beta[9] * 512); L5of9 = int(Fr(11, 256) * 512); L7of9 = int(Fr(3, 256) * 512)
o9 = 2 + L5of9 + L7of9
N11 = 2 * S(7, 1) + int(Fr(11, 1024) * 2048) + int(Fr(1, 1024) * 2048)
alt11 = int(Fr(33, 1024) * 2048)
print("constants: six outside sum 0:", out6, "eight:", out8, "ten:", out10, "| five: X", x5, "L", l5of5,
      "| seven: X", x7, "L5", l5of7, "L7", l7of7, "| N(7)", N7, "N(9)", N9, "| nine: bad", bad9, "other", o9,
      "bad+other", bad9 + o9, "| N(11):", N11, "(70 against", alt11, "for the other structures)")
print("sums: S8=2:", S(8, 2), "S7=1:", S(7, 1), "S6=2:", S(6, 2), "S5=1:", S(5, 1), "S5=3:", S(5, 3), "S4=2:", S(4, 2), "S3=1:", S(3, 1), "S6=0:", S(6, 0), "S4=0:", S(4, 0))

rows = {}
rows[(12,)] = (0, 0)
rows[(11, 1)] = (0, 0)
rows[(10, 2)] = (2 * N10p, 2 * out10)
rows[(9, 3)] = (0, bad9 + o9)
rows[(8, 4)] = (0, S(4, 0) * out8)
iii75 = x7 * x5 // 2 + max(x7 * l5of5, l5of7 * x5) + l7of7 * x5 + (l5of7 + l7of7) * l5of5
rows[(7, 5)] = (N7 * 2, iii75)
rows[(6, 6)] = (0, 2 * S(6, 0) * out6 + out6 * out6)
rows[(10, 1, 1)] = (2 * (N11 // 2), 0)
rows[(9, 2, 1)] = (0, 0)
rows[(8, 3, 1)] = (2 * S(3, 1) * (N9 // 2), 0)
rows[(8, 2, 2)] = (2 * S(8, 2) * 1 * 1 + 2, 2 * 2 * out8)
rows[(7, 4, 1)] = (2 * 1 * S(7, 1), 0)
rows[(7, 3, 2)] = (2 * (N9 // 2), 2 * 2 * x7 // 2 + 2 * 2 * (l5of7 + l7of7))
rows[(6, 5, 1)] = (2 * S(5, 1) * (N7 // 2), 0)
rows[(6, 4, 2)] = (2 * S(6, 2) * S(4, 2) * 1, 2 * S(4, 0) * out6)
rows[(6, 3, 3)] = (N9 * S(3, 1), S(6, 0) * 2 + out6 * 4)
rows[(5, 5, 2)] = ((N7 // 2) * N7, 2 * (x5 * x5 // 2 + l5of5 * l5of5 // 2 + x5 * l5of5))
rows[(5, 4, 3)] = (N7 * S(5, 1), S(4, 0) * 2 * x5 // 2 + S(4, 0) * 2 * l5of5)
rows[(4, 4, 4)] = (2 * S(4, 2) ** 3 + 2, 0)

text = {
    (12,): (0, 0, 8), (11, 1): (0, 0, 8), (10, 2): (4, 80, 92), (9, 3): (0, 126, 134), (8, 4): (0, 48, 56),
    (7, 5): (16, 128, 152), (6, 6): (0, 84, 92), (10, 1, 1): (94, 0, 102), (9, 2, 1): (0, 0, 8),
    (8, 3, 1): (78, 0, 86), (8, 2, 2): (114, 32, 154), (7, 4, 1): (70, 0, 78), (7, 3, 2): (26, 72, 106),
    (6, 5, 1): (80, 0, 88), (6, 4, 2): (120, 24, 152), (6, 3, 3): (78, 48, 134), (5, 5, 2): (32, 64, 104),
    (5, 4, 3): (80, 60, 148), (4, 4, 4): (130, 0, 138),
}
# the partitions of 12 into at most three parts
parts = sorted({tuple(sorted((a, b, 12 - a - b), reverse=True)) for a in range(13) for b in range(13 - a)}, reverse=True)
parts = [tuple(x for x in p if x) for p in parts]
print("partitions of 12 into at most three parts:", len(parts), "; all in the table:", set(parts) == set(text), "; table rows:", len(text))
diff = 0
for sp in text:
    ii, iii = rows[sp]
    mine = (ii, iii, ii + iii + 8)
    flag = "" if mine == text[sp] else "   <-- DIFFERS"
    diff += mine != text[sp]
    print(sp, "mine", mine, "text", text[sp], flag)
print("rows that differ:", diff, "; largest total:", max(v[2] for v in text.values()), "; largest among the eighteen:", max(v[2] for k, v in text.items() if k != (8, 2, 2)))
# sharper (7,5): the pairs (sum 5v on C7, five equal -v... on C5) cancel: by (gamma) for +-5 half of l5of7*l5of5 lies in F0 at most-bound
print("(7,5) products without Lemma X:", x7 * x5 // 2 + x7 * l5of5 + l5of7 * x5 + l7of7 * x5 + (l5of7 + l7of7) * l5of5 + 16 + 8)
