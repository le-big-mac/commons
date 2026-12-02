# second look, referee j18a: the sums X8 to X12 formed again from the texts' numbers, with two counts by my own counter.
import re
src = open("ref_count.py", encoding="utf-8").read()
exec(src[:src.index("# ---- self-test")])          # my counter's functions only (factor, divisors, image, bad_sets, first_split, sum0_count)
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T18 = flat("round19/t18/result.final.md"); R14a = flat("rows18/r14a/result.final.md"); R10 = flat("rows18/r10/result.final.md"); R8 = flat("rows18/r8/result.final.md")
J = flat("roundj/j18/result.as-at-second-look.md")
F0 = 48620
def has(t, s): assert s in t, s; return True
# the five numbers of the rows, each from its statement
has(T18, "at most 7184 + 1248 + 552 = 8984 bad signings outside F_0, that is at most 57604 bad signings")
has(R14a, "has at most 8974 bad signings outside F_0(B), that is at most 57594 bad signings of 262144")
has(R10, "has at most 6960 + 1368 + 634 = 8962 bad signings outside F_0, that is at most 57582 bad signings of 262144")
has(R8, "has at most 7056 + 1248 + 662 = 8966 bad signings outside F_0, that is at most 57586 bad signings of 262144")
has(T18, "| (10,6,2) | 6300 | 160 | 2768; 1952 † | 544 | 9772; 8956 † | 58392; 57576 † |")
tM, t14, t10, t8, t33 = 57604, 57594, 57582, 57586, 57576
# X8
has(T18, "exactly 168 + 254 + 26 + 8 + 96 = 552 in the last case, against the 552 that the row allows")
has(T18, "|N_7(B) \\ F_0(B)| ≤ 252, and 252 is attained")
has(T18, "(c) always |N′(B)| ≤ |N_5(B) \\ F_0(B)| + 254 + 26 + 8 (Lemma C18)")
has(T18, "Lemma C18 (7) keeps its 254; Lemma N18, Lemma E666 and Theorem M are stated and proved with 254 and do not need this remark.")
assert 168 + 254 + 26 + 8 + 96 == 552 and 168 + 252 + 26 + 8 + 96 == 550
print("X8: 168 + 254 + 26 + 8 + 96 =", 168 + 254 + 26 + 8 + 96, "; with 252 for 254:", 168 + 252 + 26 + 8 + 96, "; the six cases with 252: ", [8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484, 96 + 288, 550])
# X9
assert max(t10, t8, t33) == 57586 and t14 > 57586 and tM > 57586
print("X9: max(57582, 57586, 57576) =", max(t10, t8, t33), "; rows above it: (6,6,6)", tM, "and (14,2,2)", t14)
# X10
has(R10, "at most 6960 + 1368 + 626 = **8954** bad signings outside F_0, that is at most **57574** bad signings")
assert 6960 + 1368 + 626 == 8954 and 8954 + F0 == 57574 and 57574 < t33
print("X10: 8954 + 48620 =", 8954 + F0, "< 57576; rows that may exceed 57576 then: (6,6,6) 57604, (14,2,2) 57594, (8,6,4) 57586")
# X7 and X12
has(T18, "**If 81 ∤ n, a multiset with 3-split (6,6,6) has at most 7184 + 1200 + 552 = 8936 bad signings outside F_0: at most 57556.**")
has(R14a, "a multiset of the row with this 3-tree and no level of 3 above the split of its class of ten has at most 8846.")
has(R14a, "and every other multiset of the row has at most 8966")
assert 7184 + 1200 + 552 == 8936 and 8936 + F0 == 57556 and 8966 + F0 == 57586 and 8846 + F0 == 57466
up = max(57556, max(57586, 57466), t10, t8, t33)
print("X7: max(57556, max(57586, 57466), 57582, 57586, 57576) =", up)
B945 = [54, 54, 168, 168, 219, 219, 381, 381, 465, 465, 482, 482, 585, 585, 603, 603, 622, 622]
assert str(B945) in J and str(B945) in R14a
bad, per = bad_sets(B945, 945); tot = sum(bad); s0 = sum0_count(B945, bad)
print("X12, lower end: R14a's multiset on Z_945 (945 = 27·35; 945 %% 81 = %d): first split %s, bad signings %d, of sum 0 %d, outside %d; bad at d: %s" % (945 % 81, first_split(B945, 945), tot, s0, tot - s0, per))
assert tot == 57562 and s0 == F0 and first_split(B945, 945)[0] == (14, 2, 2)
print("X12: between", tot, "and", up, ";", up - tot, "apart")
# X11
box = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
assert str(box) in J
B35 = sorted(b % 35 for b in box)
bad, per = bad_sets(B35, 35); tot = sum(bad); s0 = sum0_count(B35, bad)
print("X11: the box's multiset modulo 35:", B35, "; first split", first_split(B35, 35), "; bad", tot, "; of sum 0", s0, "; outside", tot - s0, "; bad at d:", per)
assert tot == 49164 and tot - s0 == 544 and first_split(B35, 35)[0] == (18,)
has(T18, "| (18) | 0 | 0 | 0 | 544 | 544 | 49164 |")
has(T18, "- (R1) 3-split (18) or (17,1): II = III = ∅.")
has(T18, "- (R0) Bad(B) \\ F_0 ⊂ N′(B) ∪ (II \\ F_0) ∪ (III \\ F_0).")
has(T18, "**|N′(B)| ≤ 544**, and 544 is attained (by the brief's multiset, whose N′ has 512 + 32 signings, and by built multisets on Z_35: part 3)")
print("RESULT ref2_sums: every string asserted stands; X8 to X12 formed again")
