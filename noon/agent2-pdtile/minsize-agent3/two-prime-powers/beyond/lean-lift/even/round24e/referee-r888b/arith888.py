# Referee's arithmetic for Theorem R888, Remark V and Remark X.
N24 = [((6, 6, 4, 4, 4), 30928), ((8, 4, 4, 4, 4), 30784), ((10, 4, 4, 4, 2), 29800), ((6, 6, 6, 4, 2), 29056), ((8, 6, 4, 4, 2), 28936),
       ((12, 4, 4, 2, 2), 28552), ((10, 6, 4, 2, 2), 28216), ((14, 4, 2, 2, 2), 27616), ((16, 2, 2, 2, 2), 26984), ((8, 6, 6, 2, 2), 27256),
       ((8, 8, 4, 2, 2), 27144), ((12, 6, 2, 2, 2), 27096), ((10, 8, 2, 2, 2), 26696)]
OLD = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}
S5 = [896, 920, 960, 768, 1024, 1800, 1920, 3360, 6272, 1152, 2048, 2700, 2400]     # the text's; my table is s5tab.out
E = 2 * (56 ** 3 + 28 ** 3 + 8 ** 3 + 1)
III = 8 * 70 * 70 + 8 * 24 * 70 + 8 * 24 * 24
assert E == 396162 and III == 57248
S = 3 * 96 * 48
assert S == 13824
tot = E + III + S + 30928
print("theorem:", tot, "; below 501954 by", 501954 - tot, "; with sum 0:", 2704156 + tot, "; below 3206110 by", 3206110 - 2704156 - tot)
assert tot == 498162 and 501954 - tot == 3792 and 2704156 + tot == 3202318
v1 = [E + III + S + nb for L, nb in N24]
print("(V1):", v1)
assert v1 == [498162, 498018, 497034, 496290, 496170, 495786, 495450, 494850, 494218, 494490, 494378, 494330, 493930]
print("(V1) without N24's Propositions T24 and P24:", {L: E + III + S + OLD[L] for L in OLD})
print("(V2):", E + III + S + 17440, "; D0", 486666, "; D0 with 11", 486674)
assert E + III + S + 17440 == 484674
print("(V3):", E + III + 9680 + 26984, "; without Proposition P24 (iii):", E + III + 9680 + 27368)
assert E + III + 9680 + 26984 == 490074
s118 = 3 * 118 * 59
room = 501954 - E - III - s118
print("(V4): 3*118*59 =", s118, "; sum", E + III + s118 + 30928, "; room for N'", room, "; lists above it:", [L for L, nb in N24 if nb > room],
      "; not heavy:", E + III + s118 + 17440)
print("      without Proposition P24:", [L for L, nb in N24 if OLD.get(L, nb) > room])
assert s118 == 20886 and E + III + s118 + 30928 == 505224 and room == 27658 and E + III + s118 + 17440 == 491736
print("(V5):", E + III + 27744 + 30928, E + III + 27744 + 17440, E + 97856 + S + 30928, "; 501954 - E - III - 27744 =", 501954 - E - III - 27744)
assert (E + III + 27744 + 30928, E + III + 27744 + 17440, E + 97856 + S + 30928) == (512082, 498594, 538770)
sums = [nb + s for (L, nb), s in zip(N24, S5)]
print("(X2) sums:", sums, "; largest", max(sums), "; second", sorted(sums)[-2])
assert sums == [31824, 31704, 30760, 29824, 29960, 30352, 30136, 30976, 33256, 28408, 29192, 29796, 29096]
print("     heavy: at most", E + III, "+", max(sums), "+ R =", E + III + max(sums), "+ R ; other lists:", E + III + sorted(sums)[-2], "+ R ; so more than 486674 needs R >",
      486674 - E - III - max(sums), "and for the other lists R >", 486674 - E - III - sorted(sums)[-2])
sums_old = [OLD.get(L, nb) + s for (L, nb), s in zip(N24, S5)]
print("     without Proposition P24:", sums_old, "; largest", max(sums_old), "; heavy at most", E + III + max(sums_old), "+ R: more than 486674 needs R >", 486674 - E - III - max(sums_old))
print("D0:", 396162 + 6280 + 57248 + 26976, 2704156 + 486666, 3190822 - 3189390, 3206110 - 3190822, 3190830 - 3189390, 3206110 - 3190830)
print("least divisors of D0 add up to", 2704156 + 396162 + 22880 + 2048 + 39200 + 6272 + 8 + 2048 + 13440 + 4608)
