# n1revise.py -- makes result.src2.md (the source of the revised result.md) from result.src.md, which stays untouched.
src = open('result.src.md', encoding='utf-8').read()
s = src
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:80], s.count(old))
    s = s.replace(old, new)
def between(a, b, new):
    global s
    i, j = s.index(a), s.index(b)
    assert s.count(a) == 1 and s.count(b) == 1 and i < j
    s = s[:i] + new + s[j:]

# ---- title, first sentence, part 0
between('# The bound at divisors prime to 3', '## 1. Setting and words', open('rev-head.md', encoding='utf-8').read())

# ---- part 1
rep(r"*From sa's text (`below/sa/result.as-at-second-look.md`, parts 1 and 2), which takes them from the limit texts as it says there.*",
    r"*From sa's text (final: `below/sa/result.final.md`; read by me in the copy as at its second look, `below/sa/result.as-at-second-look.md`; parts 1 and 2, the same in both as far as I take them: part 5, item 5), which takes them from the limit texts as it says there.*")
rep(r"*From sb's text (`below/sb/result.as-at-second-look.md`, parts 1 and 2).*",
    r"*From sb's text (final: `below/sb/result.final.md`; read by me in the copy as at its second look, `below/sb/result.as-at-second-look.md`; parts 1 and 2).*")
# ---- Lemma N2 given
rep(r"*Given: Hölder's inequality for w sequences; P_n(u) ≤ c_n; c_a·c_b ≤ c_(a+b) (`root/one` §2, proved again in sb's part 3).*",
    r"*Given: Lemma N1 (i) (for (ii) and (iii)); Hölder's inequality for w sequences; P_n(u) ≤ c_n; c_a·c_b ≤ c_(a+b) (`root/one` §2, proved again in sb's part 3).*")
# ---- Proposition N5, the formula of D
rep(r"""For a single even m ≤ 1000 the sharper number D_p(G, m) := max over k ≥ G of 2^(−(k−1))·max(Q_e, Q_o)(m − 2(k − 1))/c_m holds at that m (Lemma N3); it is the column "pattern 5" (25, 7) of the table of part 4.""",
    r"""For a single even m ≤ 1000 the sharper number **D_p(G, m) := max over k ≥ G of 2^(−(k−1))·max(Q_e, Q_o)(m − 2(k − 1))/c_m, with Q_o left out at k = 1** (as in Lemma N3; Q_e(M) = 0 for M < 2p and Q_o(M) = 0 for M < 2p − 2, so the maximum is over finitely many k) holds at that m (Lemma N3); it is the column "pattern 5" (25, 7) of the table of part 4. (The text as returned did not have the words "with Q_o left out at k = 1"; as written its formula would have given 0.015943 for 5 at 202, by referee n1b's report; the program formed it as Lemma N3 says from the start, and no number changes: referee n1b's required change 1.)""")
# ---- Theorem N, Given
between("*Given, for (a): (1) sa's Lemma A1", " Let m₀ ∈ {202, 400, 1002}, and for the six powers 5, 25, 125, 625, 7, 49 of 𝓛 let", open('rev-given.md', encoding='utf-8').read().rstrip('\n'))
rep(r"hold at that m (the program takes for each of the six powers the smaller of my term and sb's; mine is the smaller in every line of the table above);",
    r"hold at that m (the program takes for each of the six powers the smaller of my term and the term by sb's formula; mine is the smaller at every even m from 202 to 1000: asserted in `n1rev2b.out` and, by its report, in referee n1a's run);")
rep(r"ν°(202) there is 0.016237 and ν\*(202) is 0.011609, and ν°(1000) = 0.015585, ν\*(1000) = 0.011269 (rounded up).",
    r"ν°(202) there is 0.016237 and ν\*(202) is 0.011609, and ν°(1000) = 0.015585, ν\*(1000) = 0.011269 (rounded up). The table followed by the numbers of (a), (b) from 1002 on rises at 1002; what a text may take that needs a bound which does not rise is in Remark N9.")
rep(r"The terms (`n1num-150-1000.out`; nine decimals, rounded to the nearest; the two last lines are upper bounds):",
    r"""The terms (`n1num-150-1000.out`; the single terms at nine decimals, rounded to the nearest, as the program printed them; the two last lines are upper values: the exact rational numbers of the output, rounded up at twelve decimals; in the text as returned two of these six were rounded down in the last digit, referee n1b's required change 3). The columns "sb-type" and "with the weight W" are formed here from the formula of the proof of sb's Theorem 5 (iii); sb's own output has, of these single terms, {5, 7} and {25, 7} at 100, 400 and 2000 (for {5, 7} its final `sbunix.out` has "below 0.005388779", "below 0.004862528", "below 0.004745317"), and the terms of 5, 7, 25 and 125, which do not depend on M₀:""")
# ---- Remark N6
rep(r"""(`n1extra.out`), and they grow like √m. So""",
    r"""(`n1extra.out`), and they grow like √m. (These five quotients are formed with the two-digit 0.0000055 of sa's table. With the three-prime sum formed whole, 1784 patterns and 0.0000054636, they are 0.000606, 0.001354, 0.004282, 0.008564, 0.021409: referee n1a's numbers, formed again in `n1rev2b.out`.) So""")
rep(r"""And sb's "monotony" (its τ(m) does not increase) is monotony in the unit 2^m; in the unit C(m, m/2) it gives nothing, and sb's own passage to every m is the estimate c_h/c_m < √N.""",
    r"""And sb's "monotony" (its τ(m) does not increase: its Theorem 5 (i)) is monotony in the unit 2^m; in the unit C(m, m/2) it gives nothing. sb's own passage to every m is its Theorem 5 (iii): the estimate c_h/c_m < √N for two of its three numbers, and for the third that (m + 1)/(φm/g − 2(E−1) + 1/2) decreases in m, which is a monotony, in the right unit; it is not the monotony of τ. (Referee n1a's required change 5; the text as returned named the estimate alone. Of the twelve terms taken here by sb's formula, ten are given by that third number at each of 202, 400 and 1002, all but those of 11 and 13: `n1rev2b.out`.) The plan's own line "*Model:* sb's Theorem 5 (iii) for (N1)" names the right statement.""")
# ---- Remark N7
rep(r"""the table settles s ≤ 860 exactly and Lemma N2 (iv) the rest.""",
    r"""the table settles s ≤ 860 exactly and Lemma N2 (iv) the rest. (By referee n1b's report its enumeration of ALL lists of one cell has the largest at (4, 4, 4, 4, m − 16) at 20, 22 and at every even m from 30 on that it formed: up to 120, 150 to 200, 202, 240, 300, 400, 600; not at 10 to 18 and 24 to 28. Its values at 300, 400, 600 are my lower ends above, and at 202 it has 0.008084588, which is 0.98924 of my 0.008172523; the value of the list at 202 formed again in `n1rev2b.out`: the same two numbers. sa's test has that list "from 30 on" up to 200.)""")
# ---- new remarks
rep("## 3. The proofs", open('rev-remarks.md', encoding='utf-8').read().rstrip('\n') + "\n\n## 3. The proofs")
# ---- part 4
rep(r"""the sums 0.032401523481, 0.031688290806 and 0.031534524190 at M₀ = 100, 400, 2000 (sb's `sbunix.out`: 0.032401523481, 0.031688290806, 0.031534524189);""",
    r"""the sums 0.032401523481, 0.031688290806 and 0.031534524190 at M₀ = 100, 400, 2000 (upper values; the program compares them with 0.032401523481, 0.031688290806, 0.031534524189, the numbers of sb's `sbunix.out` as I read it, to 2·10⁻¹²; the final `sbunix.out` has the brackets "between 0.032401523481 and 0.032401523482", "between 0.031688290806 and 0.031688290807", "between 0.031534524189 and 0.031534524190", and my three numbers lie in them, the third at its upper end: referee n1a's offered remark on "to twelve decimals");""")
rep(r"""*The table* (every even m from 150 to 1000 is in `n1-table-150-1000.tsv`; shares of C(m, m/2); the three columns of sa are its NP°(m), NP\*(m) and Direct(5, 1, m) divided by C(m, m/2)):""",
    r"""*The table* (every even m from 150 to 1000 is in `n1-table-150-1000.tsv`, there with nine decimals rounded to the nearest; shares of C(m, m/2); the three columns of sa are its NP°(m), NP\*(m) and Direct(5, 1, m) divided by C(m, m/2). **Here every entry is rounded UP at six decimals.** In the text as returned the entries were rounded to the nearest without a word, so that, by referee n1b's count, 37 of the 98 entries of the seven columns of mine stood below the bounds that they stand for: its required change 3):""")
rep(r"""0.8897 at k = 1, 0.7500 at k = 3, 0.5682 at k = 4, 0.0824 at k = 5. (T5)""",
    r"""0.8897 at k = 1, 0.7500 at k = 3, 0.5682 at k = 4, 0.0824 at k = 5. (These are the largest ratios among the lists that were drawn, not over all lists: over all lists the ratio 1 is reached for every number of cells from 2 on, Remark N10 (2); and the ratio is of the value ∏a_c − ∏b_c, not of the count: at two cells of five singles the count n_d is 2 where the bound is 4.) (T5)""")
rep("**What the tests exercised:**", open('rev-tests.md', encoding='utf-8').read().rstrip('\n') + "\n\n**What the tests exercised:**")
rep(r"""**What they did not:** (1) No signing was counted: Lemma N3 is tested as an inequality about ∏a_c − ∏b_c, and sa's Lemma A3, which turns that into a count, is taken.""",
    r"""**What they did not:** (1) No signing was counted by me: Lemma N3 is tested by my programs as an inequality about ∏a_c − ∏b_c, and sa's Lemma A3, which turns that into a count, is taken (referee n1b counted signings: above).""")
# ---- part 5
rep(r"""1. **sa's text** (`below/sa/result.as-at-second-look.md`; the frozen copy "at its second look"):""",
    r"""1. **sa's text** (final: `below/sa/result.final.md`, with its table `below/sa/np-star.tsv`; read by me in the copy as at its second look, `below/sa/result.as-at-second-look.md`, which my brief named; the final text was made after my start; item 5 holds the two against each other):""")
rep(r"""for (b): Lemma A4, Lemma A2 (ii) and the second half of Proposition A7 (b) ("P(N_d(D′_d), v_d ≡ r_d) ≤ W(k)" under NSB at the smaller prime), and the grouping in the proof of Theorem A.""",
    r"""for (b): Lemma A4, Lemma A2 (ii) and, from the PROOF of the second half of Proposition A7 (b), "@@Q_SA_ASWELL_SHORT@@" under NSB at the smaller prime (the statement of A7 (b) has T_J, not this bound: referee n1a's required change 2), and the grouping in the proof of Theorem A.""")
rep(r"""Its numbers: `np-star.as-at-second-look.tsv` (NP\*, NP°)""", r"""Its numbers: `np-star.as-at-second-look.tsv` (NP\*, NP°; the final `sa/np-star.tsv` is the same file byte for byte, by `cmp` at the revision)""")
rep(r"""2. **sb's text** (`below/sb/result.as-at-second-look.md`): Theorem 5 (iii) in the form of its proof:""",
    r"""2. **sb's text** (final: `below/sb/result.final.md`; read by me in the copy as at its second look, `below/sb/result.as-at-second-look.md`): not the statement of Theorem 5 (iii), which has ν(100), ν(400), ν(2000) only, but its proof:""")
rep(r"""The three sums from `sb/sbunix.out`: "between 0.000278169464 and 0.000278169464", "0.000002513192", "0.000118212650".""",
    r"""The three sums: in sb's final text (part 4, the printed output) and in the final `sb/sbunix.out` they stand as "@@Q_SB_L1@@", "@@Q_SB_L2@@", "@@Q_SB_L3@@". (The text as returned quoted the first as "between 0.000278169464 and 0.000278169464": that is what the output printed when I read it, as the line "(sb: 0.000278169464)" of my first run records; the final output has the bracket as quoted now: referee n1a's required change 8. My rounded numbers 0.000278170, 0.000002514, 0.000118213 are above the three upper ends.)""")
rep(r"""3. **The plan** (`below/plan-tail/plan-tail.md`): the lines that the brief quotes, and by search the passage with (B1), (B2) and the role (N). Not read whole. None of its programs or outputs opened.""",
    r"""3. **The plan** (`below/plan-tail/plan-tail.md`): the lines that the brief quotes (among them "*Model:* sb's Theorem 5 (iii) for (N1)"), and by search the passage with (B1), (B2) and the role (N). Not read whole. None of its programs or outputs opened.""")
rep(r"""4. **Not opened:** R's final text, the limit texts (`quarter/two`, `root/one`, `kconst/one`, `kpairs/p2`), J's text. Everything of theirs is taken as sa's and sb's texts quote it.""",
    open('rev-part5.md', encoding='utf-8').read().rstrip('\n'))
rep(r"""*Read:* parts 0 to 3 whole (lines 1 to 119), and `sbunix.out`. Not its parts 4 to 9, none of its programs.""",
    r"""*Read:* parts 0 to 3 whole (lines 1 to 119 of the copy), and `sbunix.out`. Not its parts 4 to 9, none of its programs. At the revision, in the final text, by program and by search only: the three lines of its part 4 with the three sums, and the sentences that the searches of part 6 found.""")
# ---- part 6, 7, 8
rep("- **What I searched** (each file with its line breaks taken out", open('rev-part6.md', encoding='utf-8').read().rstrip('\n') + "\n- **What I searched** (each file with its line breaks taken out")
rep("1. **That my numbers are below sa's at 150 to 200**", open('rev-part7.md', encoding='utf-8').read().rstrip('\n') + "\n\n1. **That my numbers are below sa's at 150 to 200**")
rep(r"""which is 0.001013 of C(m, m/2) at 202, and my 0.001058 is 1.045 times that.""",
    r"""which is 0.001012 of C(m, m/2) at 202 (c_188/(1024·c_202) = 0.001012178), and my 0.001057134 is 1.0444 times that (`n1rev2b.out`; the text as returned had 0.001013 and 1.045: referee n1b's required change 5). By referee n1a's offered remark the sharper form is valid by Lemma N1 (ii), with a finite maximum over k for each m₀; I did not carry it out.
- **The lead of Remark N10 (4)** (the signings of sum 0 at cells with an odd number of elements) was not proved beyond the identity for two odd cells that each hold a single.""")
s = s.rstrip('\n') + '\n\n' + open('rev-part9.md', encoding='utf-8').read().rstrip('\n') + '\n'
open('result.src2.md', 'w', encoding='utf-8').write(s)
print('result.src2.md written:', len(s), 'characters')
