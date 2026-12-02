# one-off: additions to the programs after the referees' reports (run once)
import re
# ---------------- quotes20.py: blocks added and one block made whole
p = 'quotes20.py'
s = open(p, encoding='utf-8').read()
old = ''' ("R1244-O12", "R1244", "S", "**1. Statement O12⁺ (what the proof of T12's Theorem A gives about a class of twelve; it is a sentence of T16 written out).** *Given:", "themselves.*"),'''
new = ''' ("R1244-O12", "R1244", "L", "**1. Statement O12⁺ (what the proof of T12's Theorem A gives about a class of twelve; it is a sentence of T16 written out).**", 0),
 ("R1064-O12", "R1064", "L", "**9. Statement O12⁺ (what T16's row (12,2,2) takes from T12's table).**", 0),
 ("R1244-Rplus", "R1244", "L", "**7. Theorem R⁺ (a smaller number, with more of T20).**", 0),
 ("R16a-W20ppp", "R16a", "L", "**Remark W20‴ (X_W = 2208 for the 3-split (6,6,4)).", 0),
 ("R16a-E20", "R16a", "L", "**Fact E20 (twenty elements at divisors prime to 15).**", 0),
 ("R16a-N20h", "R16a", "L", "**Lemma N20h (twenty elements in one full group of even sizes of at most 8).**", 0),
 ("R866-S1", "R866", "L", "**Remark S1 (under (12,2,2,2,2): 452, and exactly 34068).", 0),'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)

# ---------------- rows44.py: where NP(18) stands in the formulas; (15,3,2) without Lemma 15s
p = 'rows44.py'
s = open(p, encoding='utf-8').read()
s += '''

# ------------------------------------------------------------------ added after the referees' reports
# (referee j20a's change 4) the rows in whose Rules' formula a number STANDS, whether it binds or not:
# the Rules are run with a dictionary that notes every number that is looked up.
class Noting(dict):
    def __init__(self, d):
        super().__init__(d); self.seen = set()
    def __getitem__(self, k):
        self.seen.add(k); return super().__getitem__(k)
    def get(self, k, default=None):
        self.seen.add(k); return super().get(k, default)
print()
print("added after the reports: the rows in whose formulas (Rules (R1) to (R6)) a number is looked up, bound or not")
for key in [("NP", 18), ("O", 18), ("NU", 15), ("os", 15)]:
    stands_closed, stands_open = [], []
    for sp in table:
        G = Noting(BASE)
        rules(sp, G)
        hit = key in G.seen or (key == ("NP", 18) and False)
        if hit:
            (stands_closed if sp in closed_ret else stands_open).append(sp)
    print("    %s(%d): looked up in %d closed rows: %s; in the open rows: %s" %
          (key[0], key[1], len(stands_closed), " ".join(str(x).replace(" ", "") for x in stands_closed) or "none",
           " ".join(str(x).replace(" ", "") for x in stands_open) or "none"))
# NU(18) = Z(18) + NP(18) is looked up through NP(18) for an even size: the row (17,2,1) by (R5)
G = dict(BASE); G[("NP", 18)] = 10 ** 12
same = all(rowval(sp, G) == rowval(sp, BASE) for sp in closed_ret)
moved = [sp for sp in table if tuple(rules(sp, G)) != tuple(rules(sp, BASE))]
print("    with NP(18) = 10^12 in the place of 544: every one of the 39 closed rows keeps its number: %s; rows whose "
      "numbers move: %s" % (same, " ".join(str(x).replace(" ", "") for x in moved)))
assert same
# (referee j20a's own sum) the row (15,3,2) without T18's Lemma 15s: os(15) taken as O(15)
G = dict(BASE); del G[("os", 15)]
E_, II_, III_, N_ = rules((15, 3, 2), G)
print("    the row (15,3,2) without os(15) (taken as O(15) = %d): %d + %d + %d = %d (with Lemma 15s: %d); closed: %s"
      % (BASE[("O", 15)], II_, III_, N_, E_ + II_ + III_ + N_, rowval((15, 3, 2), BASE), E_ + II_ + III_ + N_ <= TOP))
assert E_ + II_ + III_ + N_ <= TOP
# the row (10,8,2) by the Rules alone, and the row (12,6,2)
for sp in [(10, 8, 2), (12, 6, 2), (15, 5)]:
    print("    the row %s by the Rules alone: %d (open); with its lemma: %d" % (str(sp).replace(" ", ""), rowfirst[sp], rowret[sp]))
'''
open(p, 'w', encoding='utf-8').write(s)

# ---------------- sums20.py: the sums of the two reports formed again
p = 'sums20.py'
s = open(p, encoding='utf-8').read()
s += '''

# ------------------------------------------------------------------ added after the referees' reports
print()
print("added after the reports: sums of the two referees, each formed again from numbers cut from the blocks")
r20 = " ".join(q["R16a-R20"]["lines"])
base_i = int(re.search(r"≤ (\\d+) \\+ \\|N′\\(B\\)\\| bad signings outside F_0\\(B\\)", r20).group(1))
top_ii = int(re.search(r"at most (\\d+) outside F_0\\(B\\), that is at most 219190", r20).group(1))
so = q["T20-N20-so"]["lines"][0]
c2076 = int(re.search(r"So \\|N′\\(B\\)\\| > (\\d+) only if B is one full group \\(4,4,4,4,4\\) at a level of 5", so).group(1))
print("(j1) referee j20b's argument for (16,2,2): Theorem R20 (i): %d + |N'(B)|; the last item of Lemma N20: |N'(B)| <= %d "
      "outside (4,4,4,4,4): %d + %d = %d; Theorem R20 (ii) under (4,4,4,4,4): %d; both at most %d: %s"
      % (base_i, c2076, base_i, c2076, base_i + c2076, top_ii, TOP, base_i + c2076 <= TOP and top_ii <= TOP))
assert base_i + c2076 == in_row_other and top_ii == TOP
# the corollary's table with T20's Remarks R1, R2 (its own parenthesis)
m = re.search(r"With the two remarks the table above would read (\\d+) for \\(12,2,2,2,2\\) and (\\d+) for every other multiset", r20t)
r12, rother = int(m.group(1)), int(m.group(2))
in_row_R = max(other[:5] + [r12, rother])
print("(j2) Corollary R20-T's table with T20's Remarks R1 and R2 (its parenthesis: %d, %d): outside (4,4,4,4,4) at most %d (%d in all)"
      % (r12, rother, in_row_R, in_row_R + SUM0))
ii866 = num("R866-plus", r"at most (\\d+);$") if False else int(re.search(r"\\(ii\\) given also Lemma N20 \\(b\\)'s 1842 for \\(12,2,2,2,2\\): \\|S′\\| \\+ \\|N′\\(B\\)\\| ≤ 448 \\+ 2178 = 2626: at most (\\d+);", " ".join(q["R866-plus"]["lines"])).group(1))
un = num("R1064-roads", r"\\| U \\+ N \\| both \\| 4944 \\| 672 \\| (\\d+) \\|")
a39 = get["T20, Theorem A20 (as returned)"]
r1244 = get["R1244, Theorem R (i) (as returned; given T16's Remark N16′)"]
r1244ii = get["R1244, Theorem R (ii) (as returned; without that remark)"]
r884 = get["R884, Theorem R884 (as returned; given T16's Remark N16′)"]
t_b12 = max(in_row_other, ii866, u, a39, r1244, r884)
print("(j3) offered by j20b: item (ii) of Theorem R866+ (%d) in the place of (iii), with road U (%d): all rows outside the "
      "record structure at most %d (%d in all)" % (ii866, u, t_b12, t_b12 + SUM0))
t_R = max(in_row_R, iii, u, a39, r1244, r884)
print("(j4) j20b: given also T20's Remarks R1, R2 (in-row %d), Theorem R866+ (iii) (%d), road U (%d): at most %d (%d in all)"
      % (in_row_R, iii, u, t_R, t_R + SUM0))
t_UN = max(in_row_R, iii, un, a39, r1244, r884)
t_UNii = max(in_row_R, iii, un, a39, r1244ii, r884)
print("(j5) j20b: the same with road U + N (%d) for (10,6,4): at most %d (%d in all), the number of the largest closed row; "
      "with R1244's item (ii) (%d) in the place of (i): %d" % (un, t_UN, t_UN + SUM0, r1244ii, t_UNii))
assert t_UN == a39
print("(j6) j20b: if the exclusion of Fact E20 (ii) failed (128 + 26 for 128): %d + 26 = %d" % (TOP, TOP + 26))
# referee j20a's room of the 2178 on road 0 of (10,6,4): under (4,4,4,4,4), where |S'| <= 518
m = re.search(r"at most (\\d+) \\+ 2178 = 2696 if B is heavy with sizes \\(4,4,4,4,4\\)", " ".join(q["R1064-R1064"]["lines"]))
s518 = int(m.group(1))
e1064 = 26640; iii1064 = 4968
assert ("%d + %d + 2814" % (e1064, iii1064)) in " ".join(q["R1064-R1064"]["lines"])
lim = TOP - e1064 - iii1064 - s518
print("(j7) j20a: the 2178 on road 0 of (10,6,4): %d - %d - %d - %d = %d; room %d" % (TOP, e1064, iii1064, s518, lim, lim - 2178))
# (8,8,4) with T16's Remark N16' and Lemma P88+ both dropped, inside R884
v = " ".join(q["R884-V"]["lines"])
assert "(V4) needs Remark N16′, without it the sum is 34604" in v
print("(j8) both referees: (8,8,4) with Remark N16' and Lemma P88+ both dropped: 26656 + 4896 + 976 + 2076 = %d; above %d: %s"
      % (26656 + 4896 + 976 + 2076, TOP, 26656 + 4896 + 976 + 2076 > TOP))
assert 26656 + 4896 + 976 + 2076 == 34604
# R1244's Theorem R+ (as returned) and R866's Remark S1
rp = " ".join(q["R1244-Rplus"]["lines"])
m = re.search(r"at most 26334 \\+ 5256 \\+ 2676 = \\*\\*(\\d+)\\*\\* bad signings outside F_0 \\(at most (\\d+) bad signings\\)", rp)
print("(j9) R1244's Theorem R+: %s outside sum 0, %s in all; sum right: %s" % (m.group(1), m.group(2), int(m.group(1)) + SUM0 == int(m.group(2)) and 26334 + 5256 + 2676 == int(m.group(1))))
assert int(m.group(1)) + SUM0 == int(m.group(2)) and 26334 + 5256 + 2676 == int(m.group(1))
s1 = " ".join(q["R866-S1"]["lines"])
m = re.search(r"\\(i\\) reads 27232 \\+ 4544 \\+ 452 \\+ 2178 = (\\d+)", s1)
print("(j10) R866's Remark S1: (i) reads %s; sum right: %s; in all %d" % (m.group(1), 27232 + 4544 + 452 + 2178 == int(m.group(1)), int(m.group(1)) + SUM0))
assert 27232 + 4544 + 452 + 2178 == int(m.group(1))
'''
open(p, 'w', encoding='utf-8').write(s)
print("ok")
