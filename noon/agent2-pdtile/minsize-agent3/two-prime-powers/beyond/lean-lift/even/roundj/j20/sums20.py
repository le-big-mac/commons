# Role J20, check (e): every sum of every quoted block formed again; "outside F_0" + 184756 = "in all"; the rows'
# numbers against the box's.  Reads quotes20.json (the blocks as cut from the final texts) and rows44.json.
import re, json, math
q = json.load(open("quotes20.json", encoding="utf-8"))
rows = json.load(open("rows44.json"))
SUM0 = math.comb(20, 10)
jb = open("/home/agent3/lean/lift-check/even/roundj/brief-j-COMMON.md", encoding="utf-8").read()
box = " ".join(jb[jb.index("**Role J20"):jb.index("**Role J22")].split())
TOPALL = int(re.search(r"at most (\d+) bad signings of 1048576", box).group(1))
TOP = TOPALL - SUM0

E = r"\d+(?:\s*[+·−]\s*\d+)*"
M = r"max\(" + E + r"(?:,\s*" + E + r")+\)"
T = r"(?:" + M + r"|" + E + r")"
EQ = re.compile(r"(?<![\d/·^_.A-Za-z,+−])(" + T + r"(?:\s*=\s*\*{0,2}" + T + r")+)(?![\d/·^(]|\s*[·])")


def val(expr):
    e = expr.replace("·", "*").replace("−", "-").replace("**", "")
    assert re.fullmatch(r"[\d\s+*\-(),max]+", e), expr
    return eval(e, {"max": max, "__builtins__": {}})


n_eq = wrong = 0
per = {}
for qid, b in q.items():
    for line in b["lines"]:
        for m in EQ.finditer(line):
            if line[:m.start()].rstrip()[-1:] in ("+", "−", "·"):     # the tail of a sum with letters in it ("FF + 2 = 452")
                continue
            parts = re.split(r"\s*=\s*\*{0,2}", m.group(1))
            vals = [val(p) for p in parts]
            n_eq += 1
            per[qid] = per.get(qid, 0) + 1
            if len(set(vals)) != 1:
                wrong += 1
                print("   DIFFERENCE in %s: %s -> %s" % (qid, m.group(1), vals))
print("(e1) equalities 'sum = number' (sums, products with ·, max(...)) in the %d cut blocks: %d formed again, %d wrong" % (len(q), n_eq, wrong))
print("     by block: " + ", ".join("%s %d" % kv for kv in sorted(per.items())))
assert wrong == 0

# 'N outside F_0 ... that is (at most) M (bad signings / in all / of 1048576)'
pairs = []
PAT = [r"(\d{5}) bad signings outside F_0(?:\(B\))?,? that is,? (?:\*\*)?at most (\d{6})",
       r"(\d{5})\*\* bad signings outside F_0(?:\(B\))?,? that is,? (?:\*\*)?at most (\d{6})",
       r"(\d{5}) outside F_0(?:\(B\))?, that is at most (\d{6})",
       r"(\d{5}) bad signings outside \"sum 0\", that is at most (\d{6})",
       r"(\d{5})\*\* bad signings outside F_0(?:\(B\))? \((\d{6}) in all\)",
       r"(\d{5}) bad signings outside F_0(?:\(B\))? \((\d{6}) in all\)",
       r"(\d{5})\*\* \((\d{6}) in all\)",
       r"(\d{5})\*\* bad signings outside F_0, that is \*\*at most (\d{6})",
       r"(\d{5}) = 27232 \+ 4544 \+ 66 \+ 2178:.{0,0}()",
       ]
for qid, b in q.items():
    for line in b["lines"]:
        for p in PAT[:-1]:
            for m in re.finditer(p, line):
                pairs.append((qid, int(m.group(1)), int(m.group(2))))
pairs = sorted(set(pairs))
badp = [p for p in pairs if p[1] + SUM0 != p[2]]
print("(e2) pairs 'N outside sum 0, that is M in all' in the cut blocks: %d, with N + %d = M in %d of them%s" %
      (len(pairs), SUM0, len(pairs) - len(badp), "" if not badp else "; NOT in: %s" % badp))
print("     " + "; ".join("%s: %d, %d" % p for p in pairs))
assert not badp


def num(qid, pattern, grp=1):
    hits = []
    for line in q[qid]["lines"]:
        hits += [m.group(grp) for m in re.finditer(pattern, line)]
    assert len(hits) >= 1, (qid, pattern)
    assert len(set(hits)) == 1, (qid, pattern, hits)
    return int(hits[0])


# the rows' numbers, each cut from its block
R = []
closed39 = max(rows["rowret"][s] for s in rows["closed_ret"])
top_row = [s for s in rows["closed_ret"] if rows["rowret"][s] == closed39]
R.append(("the 39 rows closed in T20's table as returned (the largest: %s)" % top_row[0].replace(" ", ""), "T20, Theorem A20 (as returned)", closed39))
R.append(("(16,2,2)", "R16a, Corollary R20-T", num("R16a-R20T", r"has at most (\d+) bad signings outside \"sum 0\"")))
R.append(("(8,6,6)", "R866, Theorem R866 (as returned)", num("R866-R866", r"at most 27232 \+ 4544 \+ 2652 = (\d+) bad signings outside F_0")))
R.append(("(8,6,6), another form", "R866, Theorem R866⁺ (i) (added after the reports)", num("R866-plus", r"27232 \+ 4544 \+ 2646 = \*\*(\d+)\*\*")))
R.append(("(10,6,4)", "R1064, Theorem R1064 (as returned)", num("R1064-R1064", r"at most 26640 \+ 4968 \+ 2814 = (\d+) bad signings outside F_0")))
R.append(("(12,4,4)", "R1244, Theorem R (i) (as returned; given T16's Remark N16′)", num("R1244-R", r"26334 \+ 5256 \+ 600 \+ 2178 = \*\*(\d+)\*\*")))
R.append(("(12,4,4), another form", "R1244, Theorem R (ii) (as returned; without that remark)", num("R1244-R", r"26334 \+ 5256 \+ 2784 = \*\*(\d+)\*\*")))
R.append(("(12,4,4), another text", "R1064, Theorem R1244 (as returned)", num("R1064-R1244", r"26334 \+ 5256 \+ 2784 = (\d+) bad signings")))
R.append(("(8,8,4)", "R884, Theorem R884 (as returned; given T16's Remark N16′)", num("R884-R884", r"26656 \+ 4512 \+ 2876 = (\d+) bad signings")))
R.append(("(8,8,4), another form", "R884, Remark V (V1) (as returned; without that remark)", num("R884-V", r"26656 \+ 4512 \+ 976 \+ 2076 = (\d+)\.")))
R.append(("(8,8,4), another text", "T20, Theorem R884 (added after the reports)", num("T20-R884", r"has at most (\d+) bad signings outside F_0")))
print("(e3) the rows' numbers, each cut from its block, against the box's %d = %d - %d:" % (TOP, TOPALL, SUM0))
print("     | row | statement | outside sum 0 | in all | room |")
for row, st, n in R:
    assert n <= TOP
    print("     | %s | %s | %d | %d | %d |" % (row, st, n, n + SUM0, TOP - n))
json.dump({"rows": R, "top": TOP, "topall": TOPALL}, open("sums20.json", "w"), ensure_ascii=False)

# what follows for equality from these numbers (sums of mine; the numbers are the texts')
get = {r[1]: r[2] for r in R}
r20t = q["R16a-R20T"]["lines"][0]
other = [int(x) for x in re.search(r"34434 for \(4,4,4,4,4\); (\d+), (\d+), (\d+), (\d+) for .*?; (\d+) for \(10,4,2,2,2\); (\d+) for \(12,2,2,2,2\); (\d+) for every other multiset of the row", r20t).groups()]
in_row_other = max(other)
print("(e4) Corollary R20-T's table by the structure of 5, outside (4,4,4,4,4): %s; the largest: %d (%d in all)" % (other, in_row_other, in_row_other + SUM0))
first = [get["T20, Theorem A20 (as returned)"], get["R866, Theorem R866 (as returned)"], get["R1064, Theorem R1064 (as returned)"],
         get["R1244, Theorem R (i) (as returned; given T16's Remark N16′)"], get["R884, Theorem R884 (as returned; given T16's Remark N16′)"]]
print("     the rows other than (16,2,2), by the statements as returned: %s; the largest: %d (%d in all)" % (first, max(first), max(first) + SUM0))
second = list(first); second[1] = get["R866, Theorem R866⁺ (i) (added after the reports)"]
print("     the same with Theorem R866⁺ (i) for (8,6,6): the largest: %d (%d in all)" % (max(second), max(second) + SUM0))
u = num("R1064-roads", r"\| U \|[^|]*\| 4944 \| 738 \| (\d+) \|")
iii = num("R866-plus", r"at most \*\*(\d+)\*\* \(219056 in all\)")
third = [get["T20, Theorem A20 (as returned)"], iii, u, get["R1244, Theorem R (i) (as returned; given T16's Remark N16′)"],
         get["R884, Theorem R884 (as returned; given T16's Remark N16′)"]]
print("     with Theorem R866⁺ (iii) (%d) and road U of Theorem R1064 (%d): the other rows at most %d (%d in all); "
      "with (16,2,2) outside (4,4,4,4,4): %d (%d in all)" % (iii, u, max(third), max(third) + SUM0,
                                                              max(third + [in_row_other]), max(third + [in_row_other]) + SUM0))
box_other = int(re.search(r"Every multiset with another first split has at most (\d+)", box).group(1))
box_row = int(re.search(r"every other multiset with this first split has at most (\d+)", box).group(1))
print("     the box: 'every multiset with another first split has at most %d' (%d outside sum 0); 'every other multiset "
      "with this first split has at most %d' (%d outside sum 0)" % (box_other, box_other - SUM0, box_row, box_row - SUM0))
assert box_other - SUM0 == max(second) and box_row - SUM0 == in_row_other


# ------------------------------------------------------------------ added after the referees' reports
print()
print("added after the reports: sums of the two referees, each formed again from numbers cut from the blocks")
r20 = " ".join(q["R16a-R20"]["lines"])
base_i = int(re.search(r"≤ (\d+) \+ \|N′\(B\)\| bad signings outside F_0\(B\)", r20).group(1))
top_ii = int(re.search(r"at most (\d+) outside F_0\(B\), that is at most 219190", r20).group(1))
so = q["T20-N20-so"]["lines"][0]
c2076 = int(re.search(r"So \|N′\(B\)\| > (\d+) only if B is one full group \(4,4,4,4,4\) at a level of 5", so).group(1))
print("(j1) referee j20b's argument for (16,2,2): Theorem R20 (i): %d + |N'(B)|; the last item of Lemma N20: |N'(B)| <= %d "
      "outside (4,4,4,4,4): %d + %d = %d; Theorem R20 (ii) under (4,4,4,4,4): %d; both at most %d: %s"
      % (base_i, c2076, base_i, c2076, base_i + c2076, top_ii, TOP, base_i + c2076 <= TOP and top_ii <= TOP))
assert base_i + c2076 == in_row_other and top_ii == TOP
# the corollary's table with T20's Remarks R1, R2 (its own parenthesis)
m = re.search(r"With the two remarks the table above would read (\d+) for \(12,2,2,2,2\) and (\d+) for every other multiset", r20t)
r12, rother = int(m.group(1)), int(m.group(2))
in_row_R = max(other[:5] + [r12, rother])
print("(j2) Corollary R20-T's table with T20's Remarks R1 and R2 (its parenthesis: %d, %d): outside (4,4,4,4,4) at most %d (%d in all)"
      % (r12, rother, in_row_R, in_row_R + SUM0))
ii866 = num("R866-plus", r"at most (\d+);$") if False else int(re.search(r"\(ii\) given also Lemma N20 \(b\)'s 1842 for \(12,2,2,2,2\): \|S′\| \+ \|N′\(B\)\| ≤ 448 \+ 2178 = 2626: at most (\d+);", " ".join(q["R866-plus"]["lines"])).group(1))
un = num("R1064-roads", r"\| U \+ N \| both \| 4944 \| 672 \| (\d+) \|")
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
m = re.search(r"at most (\d+) \+ 2178 = 2696 if B is heavy with sizes \(4,4,4,4,4\)", " ".join(q["R1064-R1064"]["lines"]))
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
m = re.search(r"at most 26334 \+ 5256 \+ 2676 = \*\*(\d+)\*\* bad signings outside F_0 \(at most (\d+) bad signings\)", rp)
print("(j9) R1244's Theorem R+: %s outside sum 0, %s in all; sum right: %s" % (m.group(1), m.group(2), int(m.group(1)) + SUM0 == int(m.group(2)) and 26334 + 5256 + 2676 == int(m.group(1))))
assert int(m.group(1)) + SUM0 == int(m.group(2)) and 26334 + 5256 + 2676 == int(m.group(1))
s1 = " ".join(q["R866-S1"]["lines"])
m = re.search(r"\(i\) reads 27232 \+ 4544 \+ 452 \+ 2178 = (\d+)", s1)
print("(j10) R866's Remark S1: (i) reads %s; sum right: %s; in all %d" % (m.group(1), 27232 + 4544 + 452 + 2178 == int(m.group(1)), int(m.group(1)) + SUM0))
assert 27232 + 4544 + 452 + 2178 == int(m.group(1))


# ------------------------------------------------------------------ added for the last replacements
print()
print("added for the last replacements: the sums of the two second reports, formed again")
rd = " ".join(q["R1064-roads"]["lines"]) + " " + " ".join(q["R1064-UN"]["lines"])
assert "| U + N | both | 4944 | 672 | 34332 |" in rd and "(26640 + 4944 + 672 + 2178 = 34434)" in rd
print("(k1) both referees: road U + N of (10,6,4): 26640 + 4944 + 672 + 2076 = %d (the road's number, WITH Lemma C and the 2076: "
      "under (4,4,4,4,4) Lemma C has 518 + 2178 = %d, less than 672 + 2076 = %d); without Lemma C and the 2076: "
      "26640 + 4944 + 672 + 2178 = %d, room %d" % (26640 + 4944 + 672 + 2076, 518 + 2178, 672 + 2076, 26640 + 4944 + 672 + 2178, TOP - (26640 + 4944 + 672 + 2178)))
assert 26640 + 4944 + 672 + 2076 == un and 26640 + 4944 + 672 + 2178 == TOP and 518 + 2178 < 672 + 2076
t_b_noR = max(in_row_other, iii, u, a39, r1244, r884)
print("(k2) j20a: line (b) of Remark J2 without T20's Remarks R1, R2 (in-row %d): at most %d (%d in all)" % (in_row_other, t_b_noR, t_b_noR + SUM0))
t_c_ii = max(in_row_R, ii866, un, a39, r1244, r884)
print("(k3) j20a: line (c) of Remark J2 with item (ii) (%d) in the place of item (iii): at most %d (%d in all)" % (ii866, t_c_ii, t_c_ii + SUM0))
assert t_b_noR + SUM0 == 219160 and t_c_ii + SUM0 == 219158
# j20b's O1: Remark R1 alone: 'every other multiset' reads 34234, the line (12,2,2,2,2) stays as it is
in_row_R1 = max(other[:6] + [rother])
print("(k4) j20b: with T20's Remark R1 alone (every other multiset: %d; (12,2,2,2,2) stays %d): outside (4,4,4,4,4) at most %d; "
      "with Remark R2 too: %d" % (rother, other[5], in_row_R1, in_row_R))
assert in_row_R1 == in_row_R
