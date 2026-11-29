"""Revision of result.md after the reports of the two referees.  Source: result.as-returned.md (untouched); output:
result.md; rename-places.txt (every place where a name of a statement changed, by line of the copy as returned);
revision-log.txt (every replacement, old and new).  Each replacement is asserted to hit exactly once."""
import re
src = open('result.as-returned.md').read()
text = src
places = []          # (line in the copy as returned, old, new)
def sub_log(pattern, repl, text):
    for mm in re.finditer(pattern, text):
        places.append((text.count('\n', 0, mm.start()) + 1, mm.group(0), mm.expand(repl)))
    return re.sub(pattern, repl, text)
# ---- names (second report, change 7); no rename adds or removes a line, so the lines are those of the copy as returned
text = sub_log(r'\(S([2-9])([);])', r'(8.\1\2', text)
text = sub_log(r'Lemmas T, S, N', 'Lemmas T, 8, N', text)
text = sub_log(r'Lemmas S and N', 'Lemmas 8 and N', text)
text = sub_log(r'Lemma S(?![0-9A-Za-z_])', 'Lemma 8', text)
text = sub_log(r'Lemma 8 \(few elements, moduli prime to 3\)', 'Lemma 8 (few elements; divisors prime to 3 of an odd modulus)', text)
text = sub_log(r'Lemma N \(ten elements, moduli prime to 3\)', 'Lemma N (ten elements; divisors prime to 3 of an odd modulus)', text)
text = sub_log(r'fewer elements on moduli prime to 3 \(Lemma 8\)', 'fewer elements at divisors prime to 3 (Lemma 8)', text)
assert 'moduli prime to 3' not in text and not re.search(r'(?<![A-Za-z_(])S[2-9](?![0-9])', text) and not re.search(r'\(S[2-9]', text)
assert text.count('\n') == src.count('\n')
places.sort()
with open('rename-places.txt', 'w') as f:
    f.write('Places where a name of a statement changed (line of result.as-returned.md: old -> new); %d places\n' % len(places))
    for ln, a, b in places: f.write('%d: %s -> %s\n' % (ln, a, b))
log = []
def rep(old, new, tag):
    global text
    assert text.count(old) == 1, (tag, text.count(old), old[:70])
    text = text.replace(old, new); log.append((tag, old, new))
# numbers taken from the reports and from my new outputs, by program
ra = open('../report-referee-n1a.md').read(); rb = open('../report-referee-n1b.md').read()
mm = re.search(r'm = 7: ([\d,]+) multisets with the two patterns\. m = 13: ([\d,]+)\.', ra); assert mm; A7, A13 = mm.group(1), mm.group(2)
mm = re.search(r'\| \(5,3,2\) \| \d+ \| \d+ \(\d+\) \| \d+ \(\d+\) \| (\d+) \(30\) \|', rb); assert mm; B532 = mm.group(1)
rc = open('recount.out').read()
ten = re.findall(r"ten elements (\[[\d, ]+\]) on Z_(\d+) : 3-split \(([\d, ]+)\) at level (\d+)\n  signings of 1024: N' = (\d+) ; II \\ F0 = (\d+) ; III \\ F0 = (\d+) ; \(II u III\) \\ F0 = (\d+) ; Bad \\ F0 = (\d+) ; bad in all = (\d+) ; eng.values: (\d+)", rc)
assert len(ten) == 2 and all(t[9] == t[10] for t in ten)
mm = re.search(r"bad signings by divisor: \{1: 0, 3: 0, 5: (\d+), 7: (\d+), 9: (\d+), 15: (\d+), 21: (\d+), 35: 0, 45: 0, 63: 0, 105: 0, 315: 0\}\n  bad in all: (\d+) of 512 ; eng.values: (\d+)\n  bad at 15 is the same set as bad at 5: True ; bad at 21 the same set as bad at 7: True\n  the three sets bad at 9, 5, 7 are disjoint and are all the bad signings: True", rc)
assert mm and '3-split (7, 1, 1) at level 2' in rc and 'modulo 5: (5, 1, 1, 1, 1)' in rc; n5, n7, n9, n15, n21, nall, nval = mm.groups(); assert nall == nval
eb = open('eleven-b-91.out').read()
def num(pat, s=eb):
    m2 = re.search(pat, s); assert m2, pat; return m2.group(1)
E_all = num(r'  multisets\s+(\d+)'); E_exc = num(r'exceptional case \(L_7 not inside M_7 under \(9,1,1\)\)\s+(\d+)'); E_empty = num(r'exceptional case with L_5 empty\s+(\d+)')
E_138 = num(r'exceptional case with exactly 138/1024\s+(\d+)'); E_four = num(r'with the four patterns\s+(\d+)')
E_big = num(r'in the exceptional case (\d+) \(allowed 138\)'); E_wo = num(r'without the four patterns (\d+) \(allowed 171\)')
assert num(r'FAILURES of this program: (\d+)') == '0' and num(r'FAILURES of the assertions of test11.py on the same multisets: (\d+)') == '0' and E_exc == E_empty
# ---- title line
rep("# Nine, ten and eleven elements: β(9) = 3/16, β(10) = 73/256, β(11) = 43/256, with proofs (role N1; twelve not done)\n",
    "# Nine, ten and eleven elements: β(9) = 3/16, β(10) = 73/256, β(11) = 43/256, with proofs (role N1; twelve not done)\n\n"
    "*Revised after the reports of two referees; what was changed is listed in part 8, and what was added is marked where it\n"
    "stands. The copy as the referees read it is `result.as-returned.md`.*\n", 'title')
# ---- first report, change 1 (two places)
rep("22/256. Under the split (7,1,1) no composite divisor carries a bad signing at the heavy structure of 5 (Lemma 4).",
    "22/256. Under the split (7,1,1), a signing bad at some 3^j·5^i (heavy structure at level i) is already bad at 5^i\n"
    "  (Lemma 4): the composite divisors add no signing.", 'A1 §0')
rep("Lemma 4 (under the\n  split (m − 2, 1, 1) the heavy structure at 5 has no bad signing at a composite divisor); Lemma 6; Lemma 7 with the\n"
    "  exceptional signing bad at 3^j·5^k·7^l; Theorems 1 to 4; Lemma T as a tool for all divisors, Lemmas 8 and N,\n"
    "  Theorem 5 and its table by splits. Lemma 5",
    "Lemma 4 (under the\n  split (m − 2, 1, 1), a signing bad at some 3^j·5^i (heavy structure at level i) is already bad at 5^i: the composite\n"
    "  divisors add no signing); of Lemma 6, where E can occur; Lemma 7 with the exceptional signing bad at 3^j·5^k·7^l;\n"
    "  Theorems 1 to 4, less what the first text already has by (c) above (new here: the statement for every multiset with\n"
    "  the patterns, and the upper bounds); Lemma T as a tool for all divisors; Lemmas 8 and N, less the items named above\n"
    "  under the third and the second text; Theorem 5 and its table by splits. \"At most 342\" in Theorem 4 and the Remark to\n"
    "  Theorem 3 are the first referee's suggestions, and the argument of the Remark is the referee's, written out by me.\n"
    "  Lemma 5", 'A1 §5 and credits in "Mine"')
# ---- §0, the readings (coordinator, 3) and what was tested (second report, change 5)
rep("- All of it is on paper, written in about 57 minutes by one instance, read by nobody; every statement was\n"
    "  tested against exact counts over all signings (part 3; no failure in any final run). The proofs rest on the\n"
    "  third text's Propositions 3 and 5, Lemmas P and G, Remarks 3.2, 3.3 and 6.1 and its values β(3), …, β(8).",
    "- All of it is on paper, written in about 57 minutes by one instance. **Readings so far:** two referees, fresh\n"
    "  instances, each alone and each briefed to assume that the text is wrong; one look each. The first read the nine-\n"
    "  and eleven-element part (Lemmas 1 to 7, Theorems 1 to 4); its verdict, in its words: \"I found no gap. Every proof\n"
    "  of my part holds line by line, every number I recomputed is equal, and no test failed. Nothing was found above 96\n"
    "  of 512 (nine elements) or above 344 of 2048 (eleven elements). The changes I ask for concern one sentence of §0\n"
    "  that is false as worded, credits, and two incomplete wordings. None changes a statement's content or a number.\"\n"
    "  The second read the ten-element part (Lemmas T, S, N, Theorem 5, with Lemma 3 (a); Lemma S is now Lemma 8); its\n"
    "  verdict, in its words: \"I found no gap and no wrong number. No ten-element multiset I counted has more than 292\n"
    "  bad signings of 1024 or exceeds the number of its split. The required changes are to wording, \"Given\" lists and\n"
    "  credits; none changes a statement or a number.\" Their reports are `../report-referee-n1a.md` and\n"
    "  `../report-referee-n1b.md`; what each did not read or check is its part 5. By these, neither read the other's\n"
    "  part, neither reran my programs, and the twelve-element notes of part 7 were checked by neither. **The changes\n"
    "  made after their reports (part 8) have been read by nobody yet.**\n"
    "- Tests (part 3; no failure in any final run): the statements were tested by me against exact counts over all\n"
    "  signings, with these exceptions: the second and third cases of Lemma T; (8.2) and (8.4) of Lemma 8; II and III\n"
    "  separately (I tested their union only); Lemma 1 for m other than 9, 10, 11 and Lemma 4 for m other than 9, 11. By\n"
    "  their reports the referees' own tests cover the first three of these (the second referee's part 4) and Lemma 4\n"
    "  for m = 7 and 13 (the first referee's part 4); Lemma 1 for other m, and Lemma 4 for odd m other than 7, 9, 11, 13,\n"
    "  were tested by nobody. The proofs rest on the third text's Propositions 3 and 5, Lemmas P and G, Remarks 3.2, 3.3\n"
    "  and 6.1 and its values β(3), …, β(8).", '§0 readings and tests')
# ---- first report, change 5 (scope of the tests of Lemmas 1 and 4)
rep("to w}, P(X(B)) = P(S_(m−2) = 1)/2 exactly (35/256 for m = 9, 126/1024 for m = 11), and on X(B) the signs add up to 3w.",
    "to w}, P(X(B)) = P(S_(m−2) = 1)/2 exactly (35/256 for m = 9, 126/1024 for m = 11), and on X(B) the signs add up to 3w.\n"
    "(Tested by me for m = 9 and m = 11, and for m = 10 the first sentence alone, in `explore10.py`, with Remark 3.3's\n"
    "smaller number for the split (7,3); not tested for any other m.)", 'A5 Lemma 1')
rep("and on it the signs of B add up to 5v. (Used and tested\nfor m = 9 and m = 11 only.)",
    "and on it the signs of B add up to 5v. (Used here\nfor m = 9 and m = 11 only, and tested by me for these two only. By its report the first referee tested it also for\n"
    "m = 7, on %s multisets with the two patterns, and for m = 13, on %s: equality of sets every time.)" % (A7, A13), 'A5 Lemma 4')
# ---- first report, change 4 ("Given" of Lemma 3)
rep("**Lemma 3 (one level of 5, 7, 11, by its structure).** *Given: Proposition 5 with BB(r) = β(r), r ≤ 8.*",
    "**Lemma 3 (one level of 5, 7, 11, by its structure).** *Given: Proposition 5 with BB(r) = β(r) for r ≤ 8 and, for its\n"
    "hypothesis \"BB(r) ≤ 1/2 for all r < m\" at m = 11, with BB(9) = 31/128, BB(10) = 91/256 of the third text's Theorem 6 (no\n"
    "bound of this lemma uses a size above 8); for the structure ((3,2,2,2,2); 0) also Lemma G (i) and the sentence \"Four\n"
    "elements\" in the proof of Proposition 5.*", 'A4 Given of Lemma 3')
# ---- first report, change 3 (Lemma 7)
rep("(two signings; it is defined only if u_1, u_2 ∈ T). If L_(7,i′) ⊄ M_7, then some level",
    "(two signings; it is defined only if u_1, u_2 ∈ T; if u_1, u_2 are not both in T, read E_7 = ∅ (then\n"
    "L_(7,i′) = M_7)). If L_(7,i′) ⊄ M_7, then some level", 'A3 Lemma 7 statement')
rep("So B lies in one class modulo 5^(k−1) and\nits classes modulo 5^k have sizes 6, 2, 1, 1, 1. ∎",
    "So B lies in one class modulo 5^(k−1) and\nits classes modulo 5^k have sizes 6, 2, 1, 1, 1. (Added after the first referee's report: so a signing of L_(7,i′)\n"
    "outside M_7 exists only in case (3), where u_1, u_2 ∈ T; if u_1, u_2 are not both in T, then L_(7,i′) ⊂ M_7, and\n"
    "M_7 ⊂ L_(7,i′) always.) ∎", 'A3 Lemma 7 proof')
# ---- first report, optional 6: 342 and the Remark (138)
rep("at 7^(i′), the 2 bad at 11^(i″) (signs adding up to ±3, ±5, ±7, ±11). In particular 1155 | n.",
    "at 7^(i′), the 2 bad at 11^(i″) (signs adding up to ±3, ±5, ±7, ±11). In particular 1155 | n.\n"
    "Every other multiset of eleven elements has at most 342 bad signings. (Sentence added after the first referee's\n"
    "report, at its suggestion.)\n\n"
    "**Remark to Theorem 3 (the exceptional case; added after the first referee's report, at its suggestion).** *Given:\n"
    "Lemma 7 with its proof, (F1), Lemma G, \"the root of the shapes\".* In the case L_7 ⊄ M_7 of the proof of Theorem 3 the\n"
    "event L_5 is empty; so the bound 152 of that case can read 126 + 0 + 11 + 1 = 138 (in 1024ths).", 'A6 Theorem 4 statement and Remark statement')
rep("needs a live level of 11, whose full group holds all eleven elements. ∎",
    "needs a live level of 11, whose full group holds all eleven elements. All counts are even (a signing and its\n"
    "negative), so \"not 344\" means \"at most 342\" (added after the first referee's report). ∎\n\n"
    "**Proof of the Remark to Theorem 3** (the argument is the first referee's, its optional point 6; written out by me).\n"
    "By Lemma 7 and its proof a level k of 5 has structure ((6,2,1,1,1); 0): the class of six, S, consists of the six\n"
    "single elements of 7 and lies in the class of nine modulo 3^(j_0); the class of two is {u_1, u_2}; t_1, t_2, t_3 are\n"
    "the single elements. Level k is the first live level of 5, so L_5 = L_(5,k). Let ε ∈ L_(5,k): bad at 5^k·3^j, x of\n"
    "order 3^j; by (F1) with p = 5 the one group, B, is flat at x. By Lemma G (ii) t_1, t_2, t_3 have one sign v. By\n"
    "Lemma G (i), (ε(u_1), ε(u_2), −v) is a bad signing of the three elements u_1, u_2, t_1 at x; so by \"the root of the\n"
    "shapes\" j ≥ 1 and the three lie in the three subclasses of one group at level j of the 3-tree: they are congruent\n"
    "modulo 3^(j−1) and pairwise incongruent modulo 3^j. But they are pairwise incongruent modulo 3^(j_0) (u_1 and u_2\n"
    "are alone in their classes, t_1 lies in the class of nine) and congruent modulo 3^(j_0 − 1). Hence j − 1 < j_0 and\n"
    "j > j_0 − 1: j = j_0. By Lemma G (i) again, (ε|S, −v) is a signing of the seven elements S ∪ {t_1} that is bad at\n"
    "3^(j_0). These seven lie in one class modulo 3^(j_0), the class of nine; so by (F1) with p = 3, x = 1 their one\n"
    "occupied subclass at level j_0 stands beside two empty ones and its sum of signs is 0: the six signs of S would add\n"
    "up to v = ±1. Contradiction: L_5 = ∅. ∎", 'A6 Theorem 4 proof and Remark proof')
# ---- second report, change 4
rep("III(B) the set of signings bad at some d with 3^(j_0 + 1) | d.",
    "III(B) the set of signings bad at some d with 3^(j_0 + 1) | d. If B has 3-split (m), II(B) and III(B) are empty\n"
    "(sentence added after the second referee's report).", 'B4 II, III for the split (m)')
# ---- second report, change 7: a note at the renamed lemma
rep("N′(A) = ∅. (8.7) r = 7: P(N(A)) ≤ 1/16. (8.8) r = 8: N′(A) = ∅. (8.9) r = 9: P(N(A)) ≤ 13/256.",
    "N′(A) = ∅. (8.7) r = 7: P(N(A)) ≤ 1/16. (8.8) r = 8: N′(A) = ∅. (8.9) r = 9: P(N(A)) ≤ 13/256.\n"
    "(Names, changed after the second referee's report: this lemma was Lemma S and its items (S2) to (S9); the item (8.r) is\n"
    "about r elements. Lemma 8 and Lemma N are about the divisors prime to 3 of any odd modulus, which may itself be\n"
    "divisible by 3. The program `test_S.py` and its output `S-71.out` keep the old name.)", 'B7 note at Lemma 8')
# ---- second report, change 3
rep("*Given: (F1), (F2), (F3), Lemma P, Lemma G, Remark 6.1, (8.3).* For\nten elements N′(B)",
    "*Given: (F1), (F2), (F3), Lemma G, Remark 6.1, (8.3), (8.5).* For\nten elements N′(B)", 'B3 Given of Lemma N')
rep("signings; and T ∪ {b_0} is a full group at level k of 5 (k ≥ 1, and by (F1) with p = 5, x = 1 at level k: if no group",
    "signings; and T ∪ {b_0} is a full group at level k of 5 (k ≥ 1 because five signs do not add up to 0; and by (F1) with p = 5, x = 1 at level k: if no group", 'B3 k >= 1')
# ---- second report, change 2
rep("**Theorem 5.** *Given: Lemmas T, 8, N; Remarks 3.2, 3.3; Lemma P; β(6) = 11/32, β(8) = 39/128; E3(5) = 3/16,\nE3(7) = 5/32.* For every multiset B",
    "**Theorem 5.** *Given: Lemmas T, 8, N; (F1), (F2), (F3); Lemma P; Lemma G; Proposition 3 (for P(X) ≤ E3(5) = 3/16 and\n"
    "P(X) ≤ E3(7) = 5/32); Remarks 3.2, 3.3; Proposition 5 with the terms 3/64 and 1/64 of BB(7); β(6) = 11/32,\nβ(8) = 39/128.* For every multiset B", 'B2 Given of Theorem 5')
# ---- second report, change 1
rep("1/16; (γ) if two classes have bad signings with sums ±3 and ±3 (or ±5 and ±5), negating one class maps the event\n"
    "onto itself and exchanges \"sum 0\" with \"sum ±6\" (±10): half of it lies in F_0(B). In II, equal slices of two",
    "1/16; (γ) Let E, E′ be events on the signs of two different classes, each closed under negating all signs of its\n"
    "class, with sum ±3 on each (or ±5 on each), and let the other signs add up to 0 on the event considered. Then\n"
    "exactly half of E ∩ E′ lies in F_0(B). (The reason, as before: negating all signs of one of the two classes maps the\n"
    "event onto itself and exchanges \"sum 0\" with \"sum ±6\" (±10). Where there are other signs, read \"E ∩ E′\" as the event\n"
    "considered, on which they add up to 0.) In II, equal slices of two", 'B1 fact (γ)')
# ---- second report, change 5 (part 3) and change 8
rep("Lemma N (N′ has at most 2 signings); (II ∪ III) \\ F_0 and Bad \\ F_0 against\n"
    "the numbers of Theorem 5 for the 3-split (for (5,3,2) the first six runs asserted the weaker 19, the last three the 15 of\nthe text); at most 146/512).",
    "Lemma N (N′ has at most 2 signings); (II ∪ III) \\ F_0 against\n"
    "the sum of the two numbers that the PROOF of Theorem 5 gives for II and for III (the theorem's number less 1), and\n"
    "Bad \\ F_0 against the number of Theorem 5 for the 3-split (for (5,3,2) the first six runs asserted the weaker 19, the last\n"
    "three the 15 of the text); at most 146/512). Not asserted by this program: the second and third cases of Lemma T, and II\n"
    "and III separately; by its report the second referee tested these (its part 4).", 'B5 part 3, what was asserted')
rep("| 3-split | multisets | largest (II ∪ III) \\ F_0 met | Theorem 5 allows for it | largest Bad \\ F_0 met | Theorem 5 allows | largest N′ met |",
    "| 3-split | multisets | largest (II ∪ III) \\ F_0 met | the proof of Theorem 5 allows for it (its numbers for II and III together) | largest Bad \\ F_0 met | Theorem 5 allows | largest N′ met |", 'B5 table head')
t1, t2 = ten
assert t1[2] == '6, 3, 1' and t2[2] == '4, 3, 3' and t1[5] == '24' and t1[8] == '24' and t2[8] == '30'
rep("these nine runs; for the others it is not shown to be sharp.",
    "these nine runs; for the others, (7,3), (5,5), (8,1,1), (6,3,1), (5,3,2), (4,3,3), it is not shown to be attained, neither in\n"
    "my runs nor, by the table of its report, in the second referee's. (Changed after the second referee's report.) Two\n"
    "multisets of the second referee, recounted here (`recount.py`, `recount.out`), go beyond what my runs met:\n"
    "%s on Z_%s, of split (6,3,1), has II \\ F_0 = %s, which is the proof's number for II exactly,\n"
    "III \\ F_0 = %s and Bad \\ F_0 = %s (allowed 26; my runs met 18); %s on Z_%s, of split\n"
    "(4,3,3), has II \\ F_0 = %s, III \\ F_0 = %s and Bad \\ F_0 = %s (allowed 38; my runs met 26). By its report the referee also\n"
    "met %s for (5,3,2) (allowed 30; my runs met 16)." % (t1[0], t1[1], t1[5], t1[6], t1[8], t2[0], t2[1], t2[5], t2[6], t2[8], B532), 'B8 sharpness')
rep("**Lemma 8 directly** (`test_S.py`; N(A)", "**Lemma 8 directly** (`test_S.py`, which keeps the lemma's former name; N(A)", 'B7 part 3 heading')
rep("Not tested by a program: the proofs themselves; of Lemma 8, (8.2) and (8.4), which are sentences of the\n"
    "third text (its `test_small.py` tested the second, by its account).\n",
    "Not tested by a program of mine: the proofs themselves; of Lemma 8, (8.2) and (8.4), which are sentences of the\n"
    "third text (its `test_small.py` tested the second, by its account); the second and third cases of Lemma T; II and III\n"
    "separately; Lemma 1 for m other than 9, 10, 11; Lemma 4 for m other than 9, 11.\n\n"
    "**Added after the referees' reports** (two short programs of mine; exact, all signings, \"bad at d\" from the definition as\nabove).\n"
    "`recount.py` (`recount.out`): the first referee's example for its change 1, [3, 168, 15, 117, 123, 51, 213, 213, 69] on Z_315:\n"
    "3-split (7,1,1) at level 2, classes (5,1,1,1,1) modulo 5 and (3,1,1,1,1,1,1) modulo 7; %s bad signings of 512: %s bad at 9,\n"
    "%s at 5, %s at 7, three disjoint sets; the %s bad at 15 are the same set as those bad at 5, the %s bad at 21 the same set\n"
    "as those bad at 7; no signing is bad at 45, 105 or 315. So composite divisors do carry bad signings there, and add none.\n"
    "The same program recounted the second referee's two ten-element multisets (above).\n"
    "`test11b.py` (`eleven-b-91.out`), for the Remark to Theorem 3 and \"at most 342\": %s multisets of eleven elements on 105, 315,\n"
    "525, 1155, 1575, 3465 (built for Lemma 7, about 7 in 10; the four patterns with near misses; tree-shaped random). The\n"
    "exceptional case (3-split (9,1,1), heavy structure at 7, L_7 not inside M_7) occurred in %s of them: L_5 was empty in\n"
    "all %s, and the largest count met there was %s of 1024 (allowed 138; met in %s of them). %s multisets had the four\n"
    "patterns; the largest count met without them was %s of 1024, that is 342 of 2048. Failures: 0, also of the assertions\n"
    "of `test11.py` on the same multisets.\n" % (nall, n9, n5, n7, n15, n21, E_all, E_exc, E_empty, E_big, E_138, E_four, E_wo), 'part 3: not tested; added tests')
# ---- part 4: optional points (first report 6, second report 9) and what was read for the credits
rep("Theorem 3 needs β(6) = 11/32 exactly (structure ((5,3,1,1,1); 0)), β(7), and\n"
    "  β(8) ≤ 11/32; Theorem 5 needs β(6) = 11/32 and β(8) = 39/128 exactly (splits (6,2,2), (8,2)) and for nine\n"
    "  elements only (8.9), which is proved here from Lemma 3 (a).",
    "Theorem 3 needs β(6) = 11/32 exactly (structure ((5,3,1,1,1); 0)), β(7) only as\n"
    "  β(7) ≤ 17/32 (the first referee's remark: 126 + 64·β(7) + 11 + 1 ≤ 172 in the exceptional case; the other cases\n"
    "  need less), and β(8) ≤ 11/32; in Theorem 5 the value β(10) = 73/256 needs β(6) = 11/32 exactly (row (6,2,2)), while\n"
    "  β(8) = 39/128 is needed only for the number 9 of the row (8,2): with the third text's Theorem 6 value 11/32 that\n"
    "  row would read 19, still below 20 (the second referee's remark); for nine elements Theorem 5 needs only (8.9),\n"
    "  which is proved here from Lemma 3 (a). (The two remarks were put in after the referees' reports.)", 'A6, B9 part 4')
rep("- Not read: the referee reports, the earlier texts behind Lemma M and L3 (not used here), any `expect` or `score`\n  file, the folder `n2/`.",
    "- Not read: the referee reports on the three texts (but see the next item), the earlier texts behind Lemma M and L3\n"
    "  (not used here), any `expect` or `score` file, the folder `n2/`.\n"
    "- **Read after the two referees' reports, for the credits of part 5:** in the first text, again lines 225 to 249\n"
    "  (the chain, Lemma R with the values R_5(m) and R_7(m), the statement of Theorem Q) and 306 to 334 (Lemma V and\n"
    "  Theorem P with their proofs), lines 29 to 34 of its head and the first lines of its claim 1 (Theorem A), and\n"
    "  lines 424 to 431 of its last section (item 6, the sentence on the Z_1155 example); lines 34 to 44 of\n"
    "  `quarter/report-referee-one-2.md` (its part 2, \"The m = 11 example: confirmed\") and one search hit in its line 13; in\n"
    "  the second text, lines 126 to 147 (its Lemma 4 with the proof); in the third text, again lines 165 to 168 (the\n"
    "  argument after Remark 3.2), 195 to 199 (the \"Consequence\" of Remark 3.3) and 339 to 382 (\"The root of the shapes\",\n"
    "  the proofs of β(6) and β(8)). Lemma M and its proof: still not read. Of the note `even-result-2.md` I saw only\n"
    "  search hits for the names of its statements (to choose a free name for Lemma 8): five lines with \"Lemma S3\" and\n"
    "  its lines 154 to 158. The two referees' reports on this text I read whole; of their programs and outputs, nothing.", 'part 4: what was read for the credits')
# ---- part 5: credits (first report 2; second report 6)
rep("- **The brief's (leads, unchecked there):** the road \"bound the events at 3, 5, 7 jointly\"; the three patterns and\n"
    "  their shares 35/256, 11/256, 3/256; the question which configurations reach 96; the three examples that give\n"
    "  the lower bounds (recounted here with `eng.values`: 96 of 512, 292 of 1024, 344 of 2048).",
    "- **The brief's (leads, unchecked there):** the road \"bound the events at 3, 5, 7 jointly\"; the question which\n"
    "  configurations reach 96; the three examples that give the lower bounds (recounted here with `eng.values`: 96 of\n"
    "  512, 292 of 1024, 344 of 2048). The three patterns and their shares 35/256, 11/256, 3/256 the brief gives as the\n"
    "  first text's table; they are the first text's (next item).\n"
    "- **The first text's** (item added after the first referee's report; I had read its head, §6 and §7 and should have\n"
    "  named these). (a) The three patterns and their shares: 35/256 on powers of 3 for the residues (7,1,1) (its claim\n"
    "  1, Theorem A), and, in its Lemma R, R_5(9) = 11/256 and R_7(9) = 3/256, \"each at the pattern \"one full group,\n"
    "  (m − q + 1, 1, …, 1)\"\". (b) Its Lemma V and Theorem P (a) bound one level of q ≥ 5 for odd m by 2^(2−q)·c_(m−q+1),\n"
    "  exact for residues (m − q + 1, 1, …, 1) (Theorem P (a) states the exactness for q ≤ m ≤ 2q − 3). These are the\n"
    "  shares 10/256 and 3/256 (m = 9) and 35/1024, 10/1024, 1/1024 (m = 11) of Lemma 4, of M_7 and of Theorems 2 and 4;\n"
    "  I had not cited them. (c) The first text says of its Z_1155 example that it is \"built from the four patterns\n"
    "  (m − q + 1, 1, …, 1) at 3, 5, 7, 11, whose events are disjoint (the sum of the signs is ±3, ±5, ±7, ±11)\", and its\n"
    "  referee's second look (`quarter/report-referee-one-2.md`) counted for that multiset \"252 at 3, 70 at 5, 20 at 7,\n"
    "  2 at 11\" and \"Nothing more is bad at any composite d\". So the disjointness device and the \"if\" count of Theorem 4\n"
    "  at the example are earlier. New here: the statement for every multiset with the patterns, and the upper bounds.\n"
    "  (d) Lemma 6, first inclusion L_(5,i) ⊂ M ∪ E: by the first text's §6 as it stands (the chain with Lemma M, and the\n"
    "  proof line of Lemma R), a signing bad at 3^j·5^i is 3-bad at 5^i, which for this structure is \"single elements have\n"
    "  sign v, and the sum of T is v or −5v\" = M ∪ E. That is the 11/256 = 10/256 + 1/256. New in Lemma 6: where E can\n"
    "  occur. (I have not read Lemma M or its proof; the wording of (b), (c), (d) follows the first referee's report.)", 'A2 credits: the brief, the first text')
rep("1; (8.6) for six elements is in substance in both texts' proofs of β(6). The bound for ((3,2,2,2,2); 0) copies its\n  argument for (3,3,2,2,2).",
    "1; (8.6) for six elements is in substance in both texts' proofs of β(6). The bound for ((3,2,2,2,2); 0) copies its\n  argument for (3,3,2,2,2).\n"
    "  Added after the second referee's report, in its words where it gives them: (γ) for ±3 is the third text's argument\n"
    "  after Remark 3.2, and its \"Consequence\" of Remark 3.3 already has the 5/256 of the X part of row (7,3). (8.2), (8.3),\n"
    "  (8.4) are the third text's sentences. (8.8) is in substance in the third text's proof of β(8), which derives j ≥ 1\n"
    "  in every case, just as (8.6) is in the proofs of β(6). That (6,2,2) carries the maximum on powers of 3 (19/512) is\n"
    "  the third text's Remark 3.3.\n"
    "- **The second text's** (item added after the second referee's report): \"three elements, order prime to 3:\n"
    "  impossible\", the first half of (8.3), is also in the second text (`quarter/two/result.md`, lines 131 to 143: its\n"
    "  Lemma 4 (b), \"z(3) = 0 if 3 ∤ g″\", with the proof by the triangle).", 'B6 credits: the third text, the second text')
# ---- part 7: one correction of my own, the process of the revision, the files
rep("Lemma 4 is shorter and works for every odd m, so Lemma 6 is kept only as the answer to \"what does it\n  cost\".",
    "Lemma 4 is shorter and works for every odd m ≥ 7 (\"≥ 7\" was missing here; corrected after the reports, found by me),\n  so Lemma 6 is kept only as the answer to \"what does it cost\".", 'mine: m >= 7 in part 7')
rep("minutes. I wrote only in my folder and did not open `n2/` or any `expect` or `score` file. Nothing is left\n  running (checked by command at the end).",
    "minutes. I wrote only in my folder and did not open `n2/` or any `expect` or `score` file. Nothing is left\n  running (checked by command at the end).\n"
    "- **Process of the revision after the referees' reports.** Two test programs ran through the cap script, one at a\n"
    "  time (`recount.py`; `test11b.py`, 200 seconds); the text was changed by one program (`revise.py`, from the copy as\n"
    "  returned), not by hand. One slip: a search (`grep -l`) for the words \"Lemma S3\" ran over all `.md` files of the\n"
    "  folder `even/`, among them files whose names begin with `expect`; it prints only the names of the files that hold\n"
    "  the words (five names, none of them such a file), so I saw nothing of their content, but they should not have\n"
    "  been in the search. Nothing is left running.", 'part 7: process of the revision')
rep("`patch15.py`, `patch3.py`, `patch4.py`, `patch5.py`, `patch6.py`, `patch7.py`, `patch8.py`, `mk12.py`); `result.md` (this text).",
    "`patch15.py`, `patch3.py`, `patch4.py`, `patch5.py`, `patch6.py`, `patch7.py`, `patch8.py`, `mk12.py`); `result.md` (this text).\n"
    "  Added in the revision: `recount.py`, `recount.out`, `test11b.py`, `eleven-b-91.out`, `revise.py` with its records\n"
    "  `rename-places.txt` and `revision-log.txt`; `result.as-returned.md` is the text as the referees read it.", 'part 7: files')
# ---- part 8
text = text.rstrip('\n') + "\n\n" + (
"## 8. Changes after the two referees' reports (read by nobody yet)\n\n"
"The reports are `../report-referee-n1a.md` (nine and eleven elements; \"the first referee\") and\n"
"`../report-referee-n1b.md` (ten elements; \"the second referee\"). No number of the text as returned was changed and no\n"
"statement was altered in content. Added to part 1, and marked there: in Lemma 7 the reading E_7 = ∅ when u_1, u_2 are\n"
"not both in T; in Theorem 4 \"at most 342\"; the Remark to Theorem 3; before Lemma T the sentence on II and III for the\n"
"split (m); the note on names at Lemma 8. Changed in part 1 without a mark in place: the \"Given\" lines of Lemma 3,\n"
"Lemma N and Theorem 5, the notes on the scope of the tests at Lemmas 1 and 4, the names.\n\n"
"- *First report, required changes.* 1: the sentence \"no composite divisor carries a bad signing\" was false as worded\n"
"  when the split level is 2 or more; replaced in §0 and in part 5 by the referee's wording; its example recounted\n"
"  (part 3). 2: credits to the first text, part 5, items (a) to (d). 3: Lemma 7, \"read E_7 = ∅\", with one sentence in its\n"
"  proof. 4: the \"Given\" line of Lemma 3. 5: the scope of the tests of Lemmas 1 and 4, said at the lemmas.\n"
"- *First report, optional points (its 6):* all three taken. β(7) ≤ 17/32 suffices for Theorem 3 (part 4). \"At most\n"
"  342\" in Theorem 4, by parity. The Remark to Theorem 3 (138 in the exceptional case), with its proof written out and a\n"
"  test (`test11b.py`).\n"
"- *Second report, required changes.* 1: fact (γ) in the referee's words. 2: the \"Given\" line of Theorem 5. 3: the\n"
"  \"Given\" line of Lemma N, and why k ≥ 1. 4: II(B) = III(B) = ∅ for the split (m). 5: §0 and part 3 on what was\n"
"  tested. 6: credits to the third and the second text, part 5. 7: names: Lemma S is now Lemma 8 and its items (S2) to\n"
"  (S9) are (8.2) to (8.9) (\"(S3)\" collided with \"Lemma S3\" of the note that the first text uses); the titles of Lemma\n"
"  8 and Lemma N and one phrase of §0 say \"divisors prime to 3\" for \"moduli prime to 3\"; %d places, listed in\n"
"  `rename-places.txt`. 8: part 3 on which rows are attained, with the referee's two multisets recounted.\n"
"- *Second report, optional point (its 9):* taken (part 4: β(8) is not needed exactly for β(10) = 73/256).\n"
"- *Asked by the author of the brief:* §0 says what readings the text has had.\n"
"- *Found by me while doing this:* part 7 said that Lemma 4 \"works for every odd m\"; it is stated and proved for odd\n"
"  m ≥ 7 (corrected there, marked).\n" % len(places))
open('result.md', 'w').write(text)
with open('revision-log.txt', 'w') as f:
    for tag, old, new in log: f.write('=== %s\n--- old\n%s\n--- new\n%s\n\n' % (tag, old, new))
print('result.md written: %d words, %d lines; %d replacements; %d places of names' % (len(text.split()), text.count('\n'), len(log), len(places)))
