# Referee b: stems in section 36 of the note; the box's list in the round's texts; what Corollary R20-T quotes of T20;
# Hypothesis H in the copies; the sums of my part formed again; two heads looked up.
import re, math
from fractions import Fraction
EV = "/home/agent3/lean/lift-check/even/"
def flat(p):
    return " ".join(open(p, encoding="utf-8").read().split())
def nob(s):
    return s.replace("**", "")
S36 = flat("refb_sec36.txt")
box_start = S36.index("> **Twenty elements")
box_end = S36.index("**How the table text goes")
BOX = S36[box_start:box_end]
OUT = S36[:box_start] + S36[box_end:]
print("== (1) stems in section 36 (line breaks out): count in the box / outside the box")
for stem in ["Remark H", "Hypothesis", "B′", "Proposition", "(8.11)", "O⁺c", "N14′", "Remark N16′", "O10", "O12", "E16", "219184", "34428",
             "Remark 18", "N18′", "heavy", "joined", "four texts", "T15", "fifteen-element", "Lemma S", "1202", "L155", "(15, 5)", "(15,5)",
             "Corollary R20′", "R20′", "Theorem R20", "Lemma N20h", "Fact E20", "618", "alone", "as returned", "Theorem R866 ", "attained", "occurs",
             "36, 36, 59", "x → a·x + c", "third look", "no referee", "nobody", "Remark III", "(F1)", "two wordings", "wording"]:
    print("   %-18s box %d   outside %d" % (stem, BOX.count(stem), OUT.count(stem)))
for stem in ["Hypothesis", "alone", "R20′", "fifteen-element", "T15"]:
    for m in re.finditer(re.escape(stem), S36):
        print("      [%s] ...%s..." % (stem, S36[max(0, m.start() - 130):m.start() + 130]))
print()
print("== (2) the box's list in the seven final texts and the two briefs of round20")
files = {r: EV + "round20/%s/result.final.md" % r for r in ["t20", "r16a", "r16b", "r866", "r884", "r1244", "r1064"]}
files["brief-rows20"] = EV + "round20/brief-rows20-COMMON.md"
files["brief-twenty"] = EV + "round20/brief-twenty-COMMON.md"
vals = [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]
for k, p in files.items():
    f = flat(p)
    whole = f.count("7, 7, 697")
    per = {v: len(re.findall(r"(?<![0-9])%d(?![0-9])" % v, f)) for v in vals if v != 7}
    print("   %-13s '7, 7, 697': %d; '36, 36, 59': %d; whole numbers of the box (but 7): %s" % (k, whole, f.count("36, 36, 59"), {v: c for v, c in per.items() if c}))
print()
print("== (3) what Corollary R20-T quotes of T20, in T20's three copies (bold marks aside)")
r16a = flat(EV + "round20/r16a/result.final.md")
i = r16a.index("**Corollary R20-T (the row GIVEN")
cor = r16a[i:r16a.index("**Remark B (this text", i)]
g = cor[cor.index("*Given: Theorem R20 (i)"):cor.index("Then **Hypothesis H holds")]
pieces = re.findall(r'"([^"]{25,})"', g.replace("“", '"').replace("”", '"'))
# the long quotation has an ellipsis: split there
pp = []
for q in pieces:
    pp += [x.strip() for x in q.split("…") if len(x.strip()) > 20]
for q in pp:
    row = {}
    for c in ["result.final.md", "result.as-at-second-look.md", "result.as-returned.md"]:
        t = nob(flat(EV + "round20/t20/" + c))
        # (b) and (c) are run together in the quotation: test the two halves at "(c) otherwise"
        parts = q.split(" (c) otherwise")
        if len(parts) == 2:
            row[c] = (t.count(nob(parts[0])), t.count(nob("(c) otherwise" + parts[1])))
        else:
            row[c] = t.count(nob(q))
    print("   “%s%s”: %s" % (q[:90], "..." if len(q) > 90 else "", row))
t20 = flat(EV + "round20/t20/result.final.md")
j = t20.index("- (b) if |N_5(B) \\ F_0(B)| > 1024")
k = t20.index("- (c) otherwise", j)
print("   between the quoted (b) and (c), T20's final text has: ...%s" % t20[k - 120:k])
print()
print("== (4) Hypothesis H, the sentence that T20's Remark H quotes")
H = "Every multiset B of twenty elements with first split (16,2,2) that is NOT one full group at a level of 5 with sizes in H20 has |N′(B)| ≤ 2106"
for lab, p in [("R16a final", EV + "round20/r16a/result.final.md"), ("R16a as returned", EV + "round20/r16a/result.as-returned.md"),
               ("R16a as at the second looks", EV + "round20/r16a/result.as-at-second-look.md"), ("T20 final", EV + "round20/t20/result.final.md")]:
    print("   %-28s %d" % (lab, nob(flat(p)).count(H)))
for lab, p in [("R16a final", EV + "round20/r16a/result.final.md"), ("R16a as returned", EV + "round20/r16a/result.as-returned.md")]:
    f = nob(flat(p))
    for s in ["**Corollary R20′.** *Given: Theorem R20.* If Hypothesis H holds, every multiset of twenty elements with first split (16,2,2) has at most 219190 bad signings, and the row is closed with the exact number.",
              "the lists of five even sizes of at most 8", "Corollary R20-T", "(ii) **if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B), that is at most 219190 bad signings of 1048576, and this is attained** (the brief's multiset: 22880 + 8832 + 544 + 2178)"]:
        print("   %-18s %d  %s" % (lab, f.count(nob(s)), s[:70]))
print()
print("== (5) the sums of my part")
C = math.comb(20, 10)
assert C == 184756 and 2 ** 20 == 1048576
assert C + 34434 == 219190 and Fraction(219190, 1048576) == Fraction(109595, 524288)
assert 22880 + 8832 + 544 + 2178 == 34434 and 22880 + 4 * 2208 == 22880 + 8832 and 22880 + 8832 + 4 * 18 + 544 == 32328
assert 2 * math.comb(16, 9) == 22880
tab = {"(4,4,4,4,4)": 34434, "(6,4,4,4,2)": 32328 + 2048, "(6,6,4,2,2)": 32328 + 1928, "(8,4,4,2,2)": 32328 + 1920, "(8,6,2,2,2)": 32328 + 1808,
       "(10,4,2,2,2)": 32328 + 1904, "(12,2,2,2,2)": 32328 + 1842, "other": 32328 + 2076}
assert [tab[k] for k in tab] == [34434, 34376, 34256, 34248, 34136, 34232, 34170, 34404], tab
assert 2106 - 2076 == 30 and 32328 + 2106 == 34434
assert 32328 + 1840 == 34168 and 32328 + 1906 == 34234
assert [2050 + 128, 1920 + 128, 1800 + 128, 1792 + 128, 1680 + 128, 1680 + 128 + 96, 1584 + 128 + 128 + 2, 1024 + 932 + 92 + 26 + 2] == [2178, 2048, 1928, 1920, 1808, 1904, 1842, 2076]
def five(s, t):
    out = 2
    for x in s:
        out *= math.comb(x, (x + t) // 2)
    return out
lists = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]
print("   five equal sums ±2:", [five(s, 2) for s in lists], " with ±4 added for (4,4,4,4,4):", five((4,4,4,4,4), 2) + five((4,4,4,4,4), 4))
off = max(v for k, v in tab.items() if k != "(4,4,4,4,4)")
rows_ret = {"39 rows (14,4,2)": 34386, "(8,6,6) R866": 34428, "(10,6,4) R1064 road 0": 34422, "(12,4,4) R (i)": 34368, "(8,8,4) R884": 34044}
s1 = max(max(rows_ret.values()), off)
print("   step 1: the other rows at most %d, the row (16,2,2) outside (4,4,4,4,4) at most %d: more than %d + %d = %d" % (max(rows_ret.values()), off, C, s1, C + s1))
assert C + s1 == 219184
r2 = dict(rows_ret); r2["(8,6,6) R866"] = 34422
s2 = max(max(r2.values()), off)
print("   step 2 (Theorem R866+ (i): 34422): more than", C + s2); assert C + s2 == 219178
r3 = dict(r2); r3["(8,6,6) R866"] = 34300; r3["(10,6,4) R1064 road 0"] = 34398
s3 = max(max(r3.values()), off)
print("   step 3 (R866+ (iii): 34300; road U: 34398): the other rows at most %d; more than %d" % (max(r3.values()), C + s3)); assert C + s3 == 219160
r3b = dict(r3); r3b["(8,6,6) R866"] = 34402
print("   step 3 with R866+ (ii) (34402) in the place of (iii): more than", C + max(max(r3b.values()), off))
# mine (nobody has read it): with T20's Remarks R1 and R2 in R16a's own parenthesis (34168, 34234)
tabR = dict(tab); tabR["(12,2,2,2,2)"] = 34168; tabR["other"] = 34234
offR = max(v for k, v in tabR.items() if k != "(4,4,4,4,4)")
print("   MINE: with T20's Remarks R1, R2 the row (16,2,2) outside (4,4,4,4,4) has at most %d (%d in all), under (6,4,4,4,2)" % (offR, C + offR))
print("   MINE: then with R866+ (ii) or (iii) and road U of R1064: more than %d + %d = %d is enough" % (C, max(max(r3.values()), offR), C + max(max(r3.values()), offR)))
r4 = dict(r3); r4["(10,6,4) R1064 road 0"] = 34332
print("   MINE: and with road U + N of R1064 (34332): the largest is %d, the 39 rows' (14,4,2): more than %d + %d = %d is enough" % (max(max(r4.values()), offR), C, max(max(r4.values()), offR), C + max(max(r4.values()), offR)))
for a, b in [(34386, 219142), (34428, 219184), (34422, 219178), (34368, 219124), (34374, 219130), (34044, 218800), (34220, 218976), (34402, 219158), (34404, 219160), (34300, 219056), (34398, 219154), (34026, 218782), (33456, 218212), (34068, 218824), (33972, 218728), (33966, 218722)]:
    assert a + C == b, (a, b)
print("   16 pairs 'outside sum 0 / in all': all equal")
print()
print("== (6) R16b's Theorem R20 (ii), and T18's head of Remark N18′")
r16b = flat(EV + "round20/r16b/result.final.md")
for m in re.finditer(r"\*\*Theorem R20", r16b):
    print("   R16b: ...%s..." % r16b[m.start():m.start() + 900])
    break
m = re.search(r"- \(ii\)[^-]{0,500}", r16b[r16b.index("**Theorem R20"):])
t18 = flat(EV + "round19/t18/result.final.md")
for m in re.finditer(r"\*\*Remark N18′", t18):
    print("   T18: ...%s..." % t18[m.start():m.start() + 700])
    break
