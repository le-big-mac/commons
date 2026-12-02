# Referee b, second look: sums and sentences behind Remarks J1, J2, J3 and the row-by-row replacement; a count on Z_31185.
import re, json, math
import numpy as np
import refb_core as rc
EV = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(EV + p, encoding="utf-8").read().split())
def nob(s): return s.replace("**", "")
C = math.comb(20, 10)
# --- J1: the sentences in the copies as returned
r16a_ret, r16a_fin = nob(flat("round20/r16a/result.as-returned.md")), nob(flat("round20/r16a/result.final.md"))
t20_ret = nob(flat("round20/t20/result.as-returned.md"))
S = {"R16a, Theorem R20 (i)": "(i) always: at most 22880 + 8832 + 4·s_C + |S| + |N′(B)| ≤ 32328 + |N′(B)| bad signings outside F_0(B)",
     "R16a, Theorem R20 (ii)": "(ii) if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B)",
     "R16a, under Hypothesis H": "It follows from any Lemma N20 that has |N′(B)| > 2106 only for such full groups",
     "R16a, part 0": "the row is closed for B as soon as |N′(B)| ≤ 2106"}
for k, s in S.items():
    a, b = r16a_ret.count(s), r16a_fin.count(s)
    print("J1  %-26s as returned: %d, final: %d" % (k, a, b)); assert a == 1 and b == 1
s = "So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5"
print("J1  T20, last item of Lemma N20: as returned %d" % t20_ret.count(s)); assert t20_ret.count(s) == 1
s = "32328 + 2076 = 34404"
print("J1  '32328 + 2076 = 34404' in R16a: as returned %d, final %d (the proof of Corollary R20-T)" % (r16a_ret.count(s), r16a_fin.count(s)))
assert r16a_ret.count(s) == 0 and r16a_fin.count(s) == 1
s = "Given the two texts the row is closed at 34434, and 34434 occurs only under (4,4,4,4,4)."
print("J1  R16a's third referee at its first look, in R16a's part 0: %d" % r16a_fin.count(s)); assert r16a_fin.count(s) == 1
assert 32328 + 2076 == 34404 < 34434 and 2076 <= 2106
# --- J2
tab = [34376, 34256, 34248, 34136, 34232, 34170, 34404]            # the corollary's seven other lines
assert [32328 + x for x in (2048, 1928, 1920, 1808, 1904, 1842, 2076)] == tab
withR1 = [34376, 34256, 34248, 34136, 34232, 34170, 32328 + 1906]   # Remark R1 alone: only the last line moves
withR1R2 = [34376, 34256, 34248, 34136, 34232, 32328 + 1840, 32328 + 1906]
assert max(withR1) == max(withR1R2) == 34376
print("J2 (a) the row outside (4,4,4,4,4): %d with Remarks R1 and R2; %d with Remark R1 ALONE (the line of twelve stays 34170): R2 is not needed for it" % (max(withR1R2), max(withR1)))
others_b = {"39 rows": 34386, "(8,6,6) R866+ (iii)": 34300, "(10,6,4) road U": 34398, "(12,4,4)": 34368, "(8,8,4)": 34044}
tb = max(max(others_b.values()), 34376); print("J2 (b) %d -> more than %d" % (tb, C + tb)); assert C + tb == 219154
others_c = dict(others_b); others_c["(10,6,4) road U"] = 34332
tc = max(max(others_c.values()), 34376); print("J2 (c) %d -> more than %d" % (tc, C + tc)); assert C + tc == 219142 and tc == 34386
others_3 = {"39 rows": 34386, "(8,6,6) R866+ (ii)": 34402, "(10,6,4) road U": 34398, "(12,4,4)": 34368, "(8,8,4)": 34044}
assert max(others_3.values()) == 34402 and C + max(34402, 34404) == 219160
print("point 3: every row but (16,2,2) at most 34402; more than %d is enough" % (C + 34404))
# --- the row-by-row replacement: (10,6,4), road U + N
r1064 = nob(flat("round20/r1064/result.final.md"))
s1 = "On the road U + N the row is closed by \"|N′(B)| ≤ 2178 for every multiset of twenty elements\" alone (26640 + 4944 + 672 + 2178 = 34434), without Lemma C and without the 2076 of Lemma N20 (c)."
print("R1064, the sentence on road U + N without Lemma C and the 2076: %d" % r1064.count(s1)); assert r1064.count(s1) == 1
assert 26640 + 4944 + 672 + 2178 == 34434 and 26640 + 4944 + 672 + 2076 == 34332 and 26640 + 4968 + 672 + 2076 == 34356 and 26640 + 4944 + 738 + 2076 == 34398
print("   26640 + 4944 + 672 + 2076 = 34332 (the table's number on road U + N: WITH the 2076); 26640 + 4944 + 672 + 2178 = 34434 (without Lemma C and the 2076: no room)")
# --- T20's O(r) against R1064's numbers of bad signings for 2..9
t20 = flat("round20/t20/result.final.md")
Ol = [int(x) for x in re.search(r"the numbers O\(r\) = ([0-9, ]+) for r = 1, …, 18", t20).group(1).split(", ")]
bl = [int(x) for x in re.search(r"β\(2\), …, β\(9\) as numbers of bad signings \(([0-9, ]+)\)", r1064).group(1).split(", ")]
mine = [(math.comb(r, r // 2) if r % 2 == 0 else 0) + Ol[r - 1] for r in range(2, 10)]
print("Z(r) + O(r) of T20's 'Given' for r = 2..9:", mine, "; R1064's numbers:", bl); assert mine == bl
# --- J3: the levels of 3 on the two multisets, and the same count on a multiple of 2835
box = json.load(open("refb_box.json"))["B"]
br = [int(x) for x in re.findall(r"The brief's multiset \[(36, 36, 59(?:, \d+){17})\] on Z_2835", flat("round20/r16a/result.final.md"))[0].split(", ")]
def split_level(X, n, start=1):
    j = start
    while n % 3 ** j == 0:
        if len({x % 3 ** j for x in X}) > 1:
            cl = {}
            for x in X: cl.setdefault(x % 3 ** j, []).append(x)
            return j, sorted(cl.values(), key=len, reverse=True)
        j += 1
    return None, [X]
for name, B in (("box", box), ("round's brief", br)):
    j0, cls = split_level(B, 2835)
    j1, c2 = split_level(cls[0], 2835)
    six = [c for c in c2 if len(c) == 6]
    lv = [split_level(c, 2835)[0] for c in six]
    print("J3  %s: first split at level %d; the sixteen part at level %d as %s; the two classes of six part at levels %s" % (name, j0, j1, tuple(len(c) for c in c2), lv))
    assert j0 == 1 and j1 == 2 and sorted(lv) == [3, 4]
k = 11
B11 = [(k * b) % (2835 * k) for b in box]
out, masks, anybad, sum0 = rc.summary(B11, 2835 * k, floatcheck=False)
print("MINE: 11 times the box's multiset on Z_%d (%d divisors): bad %d, outside sum 0 %d, first split %s" % (2835 * k, len(masks), out["bad"], out["outside"], out["first_split"]))
assert out["bad"] == 219190
