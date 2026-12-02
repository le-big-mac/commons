# Second look: the sums of the cross-reading, by my own program.
import re, math
E = "/home/agent3/lean/lift-check/even/"
flat = lambda p: re.sub(r"\s+", " ", open(E + p, encoding="utf-8").read())
T = flat("round24e/t24/result.final.md"); Traw = open(E + "round24e/t24/result.final.md", encoding="utf-8").read()
TARGET = 501954; C = math.comb
m = re.search(r"\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23", T)
b = [None] + [int(x) for x in m.group(1).split(",")]
assert len(b) == 24 and b[18] == 57604 and b[20] == 219190 and b[22] == 836930
Z = lambda r: C(r, r // 2)
O = lambda r, bb=None: (b[r] if bb is None else bb) - Z(r)
rows = {}
for l, e, s, iii, n, row, allb, st in re.findall(r"^\| (\([0-9,]+\)) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| ([^|]+) \|", Traw, flags=re.M):
    rows[l] = (int(e), int(s), int(iii), int(n), int(row), st.strip())
print("rows of T24's table parsed with plain numbers:", len(rows))
# (18,4,2) by the Rules: E by (R4), S' as the table has it (it holds NP(22), NP(20), NP(6), not b(18)), III by (R2)
E1842 = sum(C(18, (18 + s) // 2) * C(4, (4 + s) // 2) * C(2, (2 + s) // 2) for s in (-2, 2))
def r1842(b18):
    o = b18 - Z(18)
    return E1842 + rows["(18,4,2)"][1] + ((Z(18) + o) * (Z(4) + O(4)) * (Z(2) + O(2)) - Z(18) * Z(4) * Z(2)) + 30928
assert E1842 == rows["(18,4,2)"][0] == 350064 and r1842(57604) == rows["(18,4,2)"][4] == 501868
assert r1842(57611) <= TARGET < r1842(57612)
print("(18,4,2) by (R2), (R4): 501868 at b(18) = 57604; at most 501954 exactly while b(18) <= 57611 (57611: %d, 57612: %d): ASSERTED" % (r1842(57611), r1842(57612)))
print("the sentence of T24's Remark B with 57611 stands in T24's final text:", "(18,4,2) stays closed only while b(18) ≤ 57611 (it is 57604)" in T)
# the single texts' own numbers
r186 = lambda o18: (Z(18) + o18) * (Z(6) + O(6)) - Z(18) * Z(6) + 30928
assert r186(O(18)) == rows["(18,6)"][4]
r1833 = lambda o18: rows["(18,3,3)"][1] + Z(18) * 2 + o18 * b[3] * b[3] + 30928     # PP(3,3) = 2 (os(3) = 0)
assert r1833(O(18)) == rows["(18,3,3)"][4]
r204 = lambda o20: (Z(20) + o20) * (Z(4) + O(4)) - Z(20) * Z(4) + 30928
assert r204(O(20)) == rows["(20,4)"][4]
r222 = lambda o22: (Z(22) + o22) * (Z(2) + O(2)) - Z(22) * Z(2) + 30928
assert r222(O(22)) == rows["(22,2)"][4]
got = [r186(9278), r1833(9278), r1842(9278 + Z(18)), r204(35538), r222(851172 - Z(22))]
assert got == [332284, 353794, 505396, 244156, 322408], got
print("with T18's 9278, T20's 35538, T22's 851172: (18,6), (18,3,3), (18,4,2), (20,4), (22,2) =", got, ": ASSERTED equal to the text's five numbers; all five stand in T24's Remark B:", all(str(x) in T[T.index("11. Remark B"):T.index("12. Remark X24")] for x in got))
# the second form and the largest closed row
assert 350064 + 13068 + 12 * 8468 + 30928 == 495676 and 350064 + 13068 + 12 * 8558 + 30928 == 496756
closed = {l: v[4] for l, v in rows.items() if v[5].startswith("closed")}
print("closed rows parsed:", len(closed), "; the largest:", sorted(closed.items(), key=lambda kv: -kv[1])[:3])
rest = max(v for l, v in closed.items() if l != "(18,4,2)")
assert rest == 497460 and closed["(17,7)"] == 497460 and max(495676, 496756) < rest
ten = [495776, 488432, 493296, 501074, 498442, 496776, 500922, 500624, 500952, 498162]
assert max(rest, 496756, max(ten)) == 501074 and 2704156 + 501074 == 3205230 and 2704156 + 501868 == 3206024
print("E1: with R1842' (iii) every row but (20,2,2) has at most max(497460, 496756, 501074) = 501074, in all 3205230: ASSERTED")
# E2 to E5, my missing sums
assert max(501826, 501674, 499906) < 501868 < 501944 and 3 ** 5 * 25 * 7 == 42525 and 42525 * 11 == 467775
assert max(500598, 501718, 500926, 500526, 498850, 500070) < 501868 and 2704156 + 501922 == 3206078
assert max(501944, 501624, 493054, 501868, 501074) == 501944 and 2704156 + 501944 == 3206100
assert [TARGET - 335920 - 4 * 32346 - n for n in (30784, 29800, 29056, 28936, 28552)] == [5866, 6850, 7594, 7714, 8098]
assert 335920 + 4 * 32872 + 8206 + 17440 == 493054 and TARGET - 493054 == 8900 and 335920 + 4 * 32872 + 8206 + 24868 == 500482
assert 374386 + 4 * 32346 == 503770 and 373242 + 4 * 32346 == 502626 and 374386 == 335920 + 7682 + 30784 and 373242 == 335920 + 7522 + 29800
assert 335920 + 4 * 32346 + 7688 + 27616 == 500608 and 335920 + 4 * 32346 + 7704 + 27616 == 500624
assert 335920 + 4 * 31848 + 7714 + 30928 == 501954 and 335920 + 4 * 31850 + 7714 + 28872 + 2016 == 501922
print("E2 to E5 and the sums 503770, 502626, 500608, 500624, 501954, 501922: ASSERTED")
# mine, new: with R1842' (iii) the modulus line; case (i) without U20's Statement 14 by |S| <= 2 |N'(A)| <= 2*8206
print("mine: given also R1842' (iii): more than 2704156 + max(501624, 501826) =", 2704156 + max(501624, 501826), "bad signings need the list (6,6,4,4,4) and a multiple of 42525")
print("mine: case (i) with |S| <= 2*8206 = 16412:", 335920 + 4 * 32872 + 16412 + 17440, "at most 501954:", 335920 + 4 * 32872 + 16412 + 17440 <= TARGET)
# do the main-row texts name a joined value?
for k, p in (("R20h", "round24d/r20h/"), ("R20a", "round24d/r20a/"), ("Z20b", "round24d/z20b/")):
    t = flat(p + "result.final.md")
    print("  %s: hits of β(18), β(20), β(22), 57604, 219190, 836930, 14401/65536, 109595, 418465:" % k, [t.count(s) for s in ("β(18)", "β(20)", "β(22)", "57604", "219190", "836930", "14401", "109595", "418465")])
# the four rows of the table of forms and the row of T20's Remark R1, phrases at their sources
src = {"R1644": flat("round24e/r1644/result.final.md"), "R1284": flat("round24e/r1284/result.final.md"), "R1266": flat("round24e/r1266/result.final.md"), "R888": flat("round24e/r888/result.final.md")}
sec = {"R1644": flat("round24e/r1644/result.as-at-second-look.md"), "R1284": flat("round24e/r1284/result.as-at-second-look.md"), "R1266": flat("round24e/r1266/result.as-at-second-look.md"), "R888": flat("round24e/r888/result.as-at-second-look.md")}
for k, q in (("R1644", "without T20's Remark R1 the largest sum is 501784"), ("R1644", "ADDED AFTER THE REPORTS: referee r1644a's"), ("R1644", "it carries every placement with a union that is not heavy"), ("R1644", "its first referee's, read as new by its second referee"),
             ("R1284", "the room is 11839 pairs and the plain count 11872 of (7,5) is 33 above it"), ("R1266", "these two numbers hold for every multiset of the row with these lists"), ("R1266", "in (iii) N24's Lemma N24 (c) will do in its place"),
             ("R888", "NOT on the 96"), ("R888", "T16's Lemma N16 as it stands (the first sentences, (a), (b), (c), (e))")):
    print("  %s: %r: final %s, second look %s" % (k, q[:80], q in src[k], q in sec[k]))
