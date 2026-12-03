# n1final.py -- the last replacements: makes result.src3.md from result.src2.md (which stays untouched).
s = open('result.src2.md', encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)
def between(a, b, new):
    global s
    assert s.count(a) == 1 and s.count(b) == 1, (a[:50], s.count(a), b[:50], s.count(b))
    i, j = s.index(a), s.index(b) + len(b)
    assert i < j
    s = s[:i] + new + s[j:]

# ---------------- title and first sentence
rep(r"(role N), revised after two referees: |N′(B)| ≤ 0.016281·C(m, m/2) with nothing of `kpairs/p2`",
    r"(role N), final after two referees and their second looks: |N′(B)| ≤ 0.016281·C(m, m/2) with no lemma of `kpairs/p2`")
rep(r"for the decoration beside a class; nothing of `kpairs/p2`. And", r"for the decoration beside a class; no lemma of `kpairs/p2`. And")
rep(r"read as returned by two referees, a part each (part 0, item 7); revised after their reports on 3 December 2026 (part 9 lists every change); what the revision added has been read by nobody; not in Lean, read by no person.",
    r"read as returned by two referees, a part each, and as revised by the same two at short second looks (part 0, item 7); revised after their reports and again after their second reports on 3 December 2026 (part 9 lists every change, in two lists); what the last replacements changed has been read by nobody; not in Lean, read by no person.")
# ---------------- part 0
rep(r"Form (a) takes nothing of `kpairs/p2`, so no transferred lemma;", r"Form (a) takes no lemma of `kpairs/p2`, so no transferred lemma;")
rep(r"a text that needs a bound which does not rise takes the three steps, or the larger of the table's value and the number from 1002 on (Remark N9; the caution is referee n1a's).",
    r"a text that needs a bound which does not rise takes the three steps, or, at each m, the larger of the file's value raised by 10⁻⁹ and the number from 1002 on; Remark N9 (4) says exactly what that function is (the caution is referee n1a's; the file has nine decimals rounded to the nearest, so its values are not upper values: both referees at their second looks).")
rep(r"""near 9 700 (9 710 and 9 726; n1b: 9 706). The text as returned said""",
    r"""near 9 700 (9 710 and 9 726; n1b: 9 706). By both second reports 43 280 against 43 278 (and 9 710 against 9 706) is the share at 200 taken exactly against the share rounded to 0.01169 (0.016384). The text as returned said""")
rep(r"""n1a, under "Not read or checked": "Any count of signings.";""", r"""n1a, under "Not read or checked": "Any count of signings.", and of its recomputations: "All by programs of my own in floating point; nothing of the author's code was imported.";""")
between(r"**What I added in the revision has been read by nobody:**", r"(`n1rev.out`); part 9.",
    r"""**The second looks.** The text as revised was read by the same two referees, each also reading as new what I had made of the other's findings (`../report-referee-n1a-2.md`, `../report-referee-n1b-2.md`). Referee n1a: "@@V2_N1A@@" It found its changes made (the third and the fifth as I had said), every quotation of the "Given" in its final text, and the identity of Remark N10 (4) with its two-line proof right (it counted every signing at ten lists with the hypothesis and at three outside it), and required eight changes, "all wording, credit or side numbers"; in its words: "One of the eight corrects a slip of my own first report that the text now carries." Referee n1b: "@@V2_N1B@@" It found four of its five changes made as asked, formed the function of Remark N9 at every even size from 202 to 1000, held the identity against 179 lists of its first look and counted multisets at the edge of its conditions, and required six changes; the first withdraws a sentence of its own first report that my text carried. Each second look was short: by the coordinator's files the reports came back 12 and 15 minutes after the referees were asked; and each report says at its end what was not read (by n1a among other things the code of my new programs, part 3 again and part 9 beyond the items on its own changes; by n1b among other things the unchanged lines of the text, my revision programs and P2's text). Neither required a number or a bound of a numbered statement to change. The fourteen changes are in part 9, second list. **What I changed at the last replacements has been read by nobody:** Remark N9 (4) and the clause of Theorem N (c) on the file; the brackets added to the "Given" of Theorem N (g and E; ε; `kpairs/p2`; `kconst/one`'s (1.2) and the proof of its Lemma C; (T5)); the marked lines of Remark N10 (2) and (4) that write out the referees' two arguments; item 8 below as it now stands; `n1last.out`; the second list of part 9.""")
rep(r"at the list (4, 4, 4, 4, m − 16). Both referees", r"at the list (4, 4, 4, 4, m − 16) at 20, 22 and from 30 on. Both referees")
rep(r"at two odd cells that each hold a single, the count is exactly half of the bound, so the terms",
    r"at two odd cells that each hold a single, with no further full cell, the count is exactly half of 2^m·∏a_c, the number that Lemma N3 bounds, so the terms")
rep(r"""and "half of these signings have sum 0" stands in sb's final text, of the lists of its two-cell maximum and of the two cells of singles.""",
    r"""and that half of the signings have sum 0 stands in sb's final text twice: in its part 4, of the lists of its two-cell maximum ("half of these signings have sum 0"), and in its part 8, of the two cells of singles ("half of the signings counted at 25 have sum 0"). **At the second looks** (each its referee's own, checked by me as Remark N10 says, read by nobody but its referee and me): referee n1b's argument by hand that with exactly two odd cells and no further full cell the count is never below half of 2^m·∏a_c, with equality exactly when both odd cells hold a single (so where an odd cell has no single the count is above half: 490 against 488); referee n1a's argument that at the lists where the bound of Lemma N3 is attained the count n_d is exactly half of it for every k; and, from both, a third way in which the identity fails: four or more odd cells (10 against 8).""")
# ---------------- the "Given" of Theorem N
rep(r"""in sb's words "@@Q_SB_LISTED@@", so that""",
    r"""in sb's words "@@Q_SB_LISTED@@" (here g = rad(d), the product of the primes of d\*, φ = φ(g), and E = max(⌈Nφ/g⌉, k + s(d\*)), as in sb's Lemma 3 (d)), so that""")
rep(r"""`kconst/one`'s Lemmas N and R and the step (i) of the proof of its Lemma R; (T5);""",
    r"""`kconst/one`'s (1.2) and the proof of its Lemma C, which sb's Lemma 3 (c), (d) take (ten of the twelve terms taken here are given by (d)), with its Lemmas N and R, and the step (i) of the proof of its Lemma R (for sb's Lemma 3 (b)); (T5), which sb's Lemma 2 names for k ≥ G and which is not needed here as a given, because sa's Proposition A7 (0) proves the count of cells;""")
rep(r"""Nothing of `kpairs/p2` enters (a).""",
    r"""No lemma of `kpairs/p2` enters (a): sb's Lemma 2 takes P2's Lemma E7 for the pattern 7 only, which is not used here, because the pattern 7 stands at my own term; and sb's part 1 names its event N_d(D) "@@Q_SB_EVENT@@", which is a name only.""")
rep(r"""(P2's text has "p = 5, ε = 1/8" in the passage on J′, which agrees; I did not find its general definition of ε by a search for "ε = 2^(−(p−2))" and "ε := 2^(−(p−2))")""",
    r"""(its general definition stands in the first sentence of P2's Lemma J: "@@Q_P2_EPS@@"; the text as revised said that I had not found it, by a faulty search of mine: referee n1a's required change 3 at its second look)""")
rep(r"""are in `n1-table-150-1000.tsv` (second and third column);""",
    r"""are in `n1-table-150-1000.tsv` (second and third column; the file has nine decimals rounded to the nearest, and 384 of its 800 entries of these two columns on 202 to 1000 are below the sum that they round, by at most 5·10⁻¹⁰: a text that takes a value from the file adds 10⁻⁹);""")
# ---------------- remarks
rep(r"the caution is referee n1a's, checked by me in `n1rev2b.out`; read by nobody but its referee and me).**",
    r"the caution is referee n1a's, checked by me in `n1rev2b.out` and `n1last.out`; (1) to (3) read by both referees at their second looks; (4) as it now stands read by nobody).**")
rep(r"the two-prime patterns stand at sb's terms.", r"the two-prime patterns stand at terms formed here by the formula of the proof of sb's Theorem 5 (iii).")
between(r"(4) A text that needs a ν̄ that does not rise may take either", r"as one non-rising function.",
    r"""(4) A text that needs a ν̄ that does not rise may take either the three steps of (1), or the function "at each even m from 202 to 1000 the larger of the file's value at m raised by 10⁻⁹ and the number from 1002 on; from 1002 on that number". (The file has nine decimals rounded to the nearest: at 199 of its 400 sizes from 202 on for (a) and at 185 for (b) its value is below the sum that it rounds, by at most 5·10⁻¹⁰, so the file's value alone is not an upper value; raised by 10⁻⁹ it is.) That function is a bound: on 202 to 1000 the raised value is a bound for the size m, and a larger number is one all the more; from 1002 on the constant is. And it does not rise, because the table does not rise and the constant is its floor. **Exactly** (`n1last.out`: formed again at every even m from 202 to 1000, with the file's values and with the raised ones; the two referees have the same sizes, each alone): with the six-decimal constants 0.015667 for (a) and 0.011351 for (b) the function is the file's raised value up to m = 652 for (a) and up to 506 for (b), and the constant from 654 (508) on; with the twelve-decimal numbers 0.015666157077 and 0.011350653079 in the place of the constants it is the file's raised value up to 656 (508) and the constant from 658 (510) on. The text as revised named the six-decimal constants together with the sizes 658 and 510, which belong to the twelve-decimal numbers; read so, "the table up to 656 (508), then 0.015667 (0.011351)" RISES at 658 (510), because the table's values at 654 and 656 (at 508 for (b)) are already below the six-decimal constant. A text therefore takes the larger of the two at each m, not a size at which to change; and it must not take the table up to 1000 and the constant beyond as one non-rising function.""")
rep(r"the count n_d there is half of it (referee n1b; and (4)).",
    r"""the count n_d there is half of it (referee n1b; and (4)). *Marked line (referee n1a's argument at its second look, written out and checked by me by hand; read by nobody but its referee and me).* The count n_d at these lists is EXACTLY half of the bound, for every k ≥ 2 and every placement of the cells. By (4) the signings bad at d = p^a and not at 1 are those with all cells flat and u_1 = u_2 = u, and they number 2^(m−1)·∏a_c. None of them is bad at a lower power p^j, 1 ≤ j < a: for a primitive p^j-th root of unity ζ every element b of a cell c has ζ^b = ζ^c (p^j divides p^(a−1)); a flat cell that is not full has the sum of signs 0 and a flat full cell with value u has the sum p·u; so the sum at ζ is p·u·(ζ^(c_1) + ζ^(c_2)), which is 0 only if ζ^(c_1 − c_2) = −1, and a root of unity of odd order is never −1. *Given:* sa's Lemma A3 (i). *Counts, by the second reports:* referee n1a: n_25 = 2, 4, 8, 16 at k = 2, …, 5; referee n1b: exactly half for k = 2 to 11 (5) and k = 2 to 8 (7). *One sentence more, mine:* the same line uses nothing of these lists but the hypothesis of (4), so at every list of that hypothesis n_d(B) = 2^(m−1)·∏a_c, with equality. *It does not reach:* any list outside the hypothesis of (4).""")
rep(r"the parts beyond 860 are at most 0.0033 for 5 and 0.0002 for 7",
    r"""the parts beyond 860 are at most 0.0034 for 5 (its output `refcheck_b.out` has 3.281e-03 for q_e and 3.323e-03 for q_o; the "0.0033" of its first report, which the text as revised carried, was its slip: its required change 6 at the second look) and 0.0002 for 7""")
rep(r"**Proved (the observation and the counts are referee n1b's; the two lines are mine):**",
    r"**Proved (the observation, its reason and the counts are referee n1b's; the hypotheses and the two lines that write it out are mine):**")
rep(r"The identity fails for an odd cell without a single (five classes of three have the values ±1 and ±3; the signings lost are those with u_1 = −u_2, which are fewer than half of all when the values ±3 occur), and when a further cell is full with a value other than 0; a proof would need Ho split by the value, and the term of a further full cell.",
    open('last-n10.md', encoding='utf-8').read().rstrip('\n'))
rep(r"referee n1b's own is the observation that the count is exactly half at every list that it counted with two odd cells that each hold a single, also with further cells, and that the terms of 25, 125, 625 and 49 all come from Q_o. The two lines above prove it for every list of the hypothesis; I claim no more for them than that.",
    r"""referee n1b's own is the observation that the count is exactly half at each of the 179 lists that it counted with two odd cells that each hold a single and no further full cell, further cells that are not full included; at the one list that it counted with a further full cell, (1⁵), (1⁵), (2⁵), the count is 70 of 136; its first report's "in every case counted" was not asserted by a program and is withdrawn at its second look (the text as revised carried it); and that the terms of 25, 125, 625 and 49 all come from Q_o. The reason of the identity stands in referee n1b's lead in its own words ("because the signings with opposite cell values have sum 0"); mine are the hypotheses and the lines that write it out.""")
# ---------------- part 4
rep(r"`n1mk.py` cuts the two tables of this text out of the outputs",
    r"`n1mk.py` cut the two tables of the text as returned out of the outputs; the text as it stands is assembled by `n1mk3.py` (at the first revision by `n1mk2.py`), which also cuts the quotations from their sources")
rep(r"0.000278169465 (sb: 0.000278169464); u^W", r"0.000278169465 (sb, as its output printed it when I read it: 0.000278169464; its final output has the bracket up to …465: part 5); u^W")
rep(r"for two cells or more it also holds the signings that are bad at a lower power of p. For one cell",
    r"for two cells or more it also holds the signings that are bad at a lower power of p, and where cells have an odd number of elements also signings of sum 0 (Remark N10 (4)). For one cell")
rep(r"*Referee n1a:* every list of one cell (62 972 lists", r"""*Referee n1a:* every list of p classes of one parity ("every list of one cell" was loose wording of its first report, by its second; 62 972 lists""")
rep(r"*What neither did:* a count of signings beyond 20 elements or four cells; all lists for four to six cells beyond 44 and 40 elements;",
    r"*What neither did at the first looks:* a count of signings beyond 20 elements or four cells; all lists for four to six cells beyond 80 elements for 5; for 7 four cells beyond 64, five and six cells beyond 40;")
rep(r"(b) on any multiset; anything for odd m.", r"(b) on any multiset; anything for odd m." + "\n\n" + open('last-tests.md', encoding='utf-8').read().rstrip('\n'))
rep(r"where the table falls to the number from 1002 on (658 and 510);",
    r"where the table falls to the number from 1002 on (658 and 510: these are for the twelve-decimal numbers; with the six-decimal constants 654 and 508, `n1last.out`);")
rep(r"(2) The two estimates for s > 860 (Lemma N4) are not held against any computed value beyond 860: they rest on the proof and on two asserted inequalities.",
    r"(2) The two estimates for s > 860 (Lemma N4) are not held by my programs against any computed value beyond 860: they rest on the proof and on two asserted inequalities; referee n1a formed the parts beyond 860 up to M = 2400, in floating point (Remark N10 (3)).")
rep(r"(5) sb's two sums for the patterns with N ≥ 35 (0.000002514 and 0.000118213) are taken from its output, not formed again.",
    r"(5) sb's two sums for the patterns with N ≥ 35 (0.000002514 and 0.000118213) are taken from its output, not formed again by me; both referees formed them again, by their first reports (0.000002513193 and 0.000118212651).")
rep(r"(6) The weights W(k) are copied from sa's `salib.py`; (b) was not tested on any multiset.",
    r"""(6) The weights W(k) of my program are copied from sa's `salib.py` (and looked up in P2's final text at the first revision: the "Given" of Theorem N); (b) was not tested on any multiset.""")
# ---------------- part 5
rep(r"Its numbers: `np-star.as-at-second-look.tsv` (NP\*, NP°;", r"Its numbers: `below/np-star.as-at-second-look.tsv` (NP\*, NP°;")
rep(r"""opened at the revision for one look-up only, the two formulas W_α(k) (Lemma J (ii)) and W′_α(k) (Lemma J′), which are quoted in the "Given" of Theorem N and are the formulas of my program. Nothing else of it read.""",
    r"""opened at the first revision for one look-up only, the two formulas W_α(k) (Lemma J (ii)) and W′_α(k) (Lemma J′), which are quoted in the "Given" of Theorem N and are the formulas of my program; and at the last replacements for the first sentence of its Lemma J, which defines ε. Nothing else of it read.""")
rep(r"6. **The two reports** (`../report-referee-n1a.md`, `../report-referee-n1b.md`): read whole at the revision. Of the referees' folders I opened no file.",
    r"6. **The four reports** (`../report-referee-n1a.md`, `../report-referee-n1b.md`, and the second reports `../report-referee-n1a-2.md`, `../report-referee-n1b-2.md`): each read whole before I changed anything. Of the referees' folders: no file opened at the first revision; at the last replacements `referee-n1a/refcheck_b.out` (its lines on the parts beyond 860), after a search of that folder's outputs for the digits of its required change 6.")
# ---------------- part 6
rep(r"every term for the patterns other than the six powers, the three sums and the passage c_h/c_m < √N (sb's Theorem 5 (iii));",
    r"the formula by which every term for the patterns other than the six powers is formed here, the three sums, and the passage to every m, which is c_h/c_m < √N for two of the three numbers and the decreasing quotient (m + 1)/(φm/g − 2(E−1) + 1/2) for the third (the proof of sb's Theorem 5 (iii));")
rep(r"that form (a) takes `kconst/one`'s Lemmas E° and C through sb's Lemma 2;",
    r"""that the title and part 0 did not say that form (a) takes `kconst/one`'s Lemmas E° and C through sb's Lemma 2 (the "Given" of the text as returned already named them; that the taking is its finding was a credit too wide, by its second report);""")
rep(r"""the observation "exactly half at two odd cells that each hold a single".""",
    r"""the observation "exactly half" at two odd cells that each hold a single and no further full cell (179 lists; "in every case counted" is withdrawn at its second look, for the one list with a further full cell).""")
rep(r"""there (not found by these words).""",
    r"""there: not found at the first revision, by a faulty pattern of mine; a search for the fixed string "ε := 2^(−(p−2))" finds it once, at line 15, in the first sentence of Lemma J (referee n1a's finding at its second look).""")
rep("- **What I searched at the revision**", open('last-part6.md', encoding='utf-8').read().rstrip('\n') + "\n- **What I searched at the revision**")
# ---------------- part 7
rep("*After the reports.*", open('last-part7.md', encoding='utf-8').read().rstrip('\n') + "\n\n*After the first reports.*")
rep(r"6. **(b)**: the weights W(k) come from sa's program;", r"6. **(b)**: the weights W(k) of my program come from sa's program, and are P2's by the look-up of the first revision;")
# ---------------- part 8
rep(r"or by sb's term (the others);", r"or by a term formed here by the formula of the proof of sb's Theorem 5 (iii) (the others);")
rep(r"stand at sb's terms, 0.005492 together", r"stand at terms formed here by sb's formula, 0.005492 together")
rep(r"was not proved beyond the identity for two odd cells that each hold a single.",
    r"was not proved beyond the identity for two odd cells that each hold a single, with no further full cell; by referee n1b's argument (Remark N10 (4)) the count is above half wherever an odd cell has no single, so the lead cannot come from an identity.")
# ---------------- part 9
rep(r"26 and 16 sizes; 656 / 658 and 508 / 510;", r"26 and 16 sizes; 656 / 658 and 508 / 510 (these belong to the twelve-decimal numbers; with the six-decimal constants: 652 / 654 and 506 / 508, second list);")
rep("## 9. Changes after the referees' reports (3 December 2026)", "## 9. Changes after the referees' reports and after their second reports (3 December 2026)\n\n### First list: after the first reports")
s = s.rstrip('\n') + '\n\n' + open('last-part9.md', encoding='utf-8').read().rstrip('\n') + '\n'
open('result.src3.md', 'w', encoding='utf-8').write(s)
print('result.src3.md written:', len(s), 'characters')
