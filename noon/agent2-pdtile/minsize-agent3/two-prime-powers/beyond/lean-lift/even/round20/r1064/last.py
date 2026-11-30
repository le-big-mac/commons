r"""R1064: the last replacements after the two second looks.  Each referee's Old is asserted to stand exactly once in the
text at the second looks (result.as-at-second-look.md) and exactly once in the parts; my own bringing-up-to-date is keyed on
stretches that are asserted to stand exactly once in the parts."""
import glob
PARTS = ['part0.md', 'part1.md', 'ins-Aplus-statement.md', 'ins-Cprime-statement.md', 'st7.md', 'st8.md', 'st9.md', 'st-added.md', 'part2.md',
         'ins-Aplus-proof.md', 'ins-Cprime-proof.md', 'pf7.md', 'pf9.md', 'pf-added.md', 'part3.tpl', 'part3b.tpl', 'part3c.tpl', 'part4.md', 'part4b.md',
         'part5.md', 'part5b.md', 'part6.md', 'part6b.md', 'part7.md', 'part8.md']
frozen = open('result.as-at-second-look.md').read()
done = []
def rep(name, old, new, referee=True):
    if referee: assert frozen.count(old) == 1, ('not exactly once in the text at the second looks', name, frozen.count(old))
    hits = [(f, open(f).read().count(old)) for f in PARTS]
    hits = [(f, c) for f, c in hits if c]
    if name.startswith('part1-only'): hits = [(f, c) for f, c in hits if f == 'part1.md']
    assert len(hits) == 1 and hits[0][1] == 1, ('not exactly once in the parts', name, hits)
    f = hits[0][0]; s = open(f).read(); open(f, 'w').write(s.replace(old, new)); done.append((name, f))
# ================= the first referee's second look
rep('first R1 (statement 13; with my count)',
    "So no finer count inside the proof of Lemma A gives 4944: the step of Lemma A⁺ is needed. (828 itself, with four sign patterns, was not built, by the referee or by me.)",
    "820 is above the 816 of Lemma A⁺ for this case but not above 824, so this pair alone does not show that the step of Lemma A⁺ is needed for 4944 (the first referee's report drew that from 820 and took it back at its second look). At its second look the referee built the pair with four sign patterns, by its count, which I then repeated at the level of the two classes by a program of my own (`t_828.py`: 828 and 812): on Z_6891885 = 81·5·7·11·13·17, X = [0, 0, 1837836, 1837836, 3675672, 3675672, 4747743, 4747743, 1225224, 1225224] and Y = [4959955, 1540540, 5432350, 2854930, 3024385, 157795] have **828** pairs in the set that the proof of Lemma A counts, the whole number of case (C2a), and 812 in the set of Lemma A⁺ (three patterns, on Z_405405, give 824, by the referee's count alone). 828 is above 824: so no finer count inside the proof of Lemma A gives 4944, and the step of Lemma A⁺ is needed.")
rep('first R2 (part 0; with my count)',
    "the set that Lemma A's own proof counts reaches 820 pairs (above 816), so the step of Lemma A⁺ is needed for 4944.",
    "the set that Lemma A's own proof counts reaches 820 pairs in case (C2a) (above 816) and, by the first referee's count at its second look, repeated by me, 828 (above 824), so the step of Lemma A⁺ is needed for 4944.")
rep('first R3 (Remark L (3))',
    "of which at most 672 are crudeness of T20's column for its own set and at least 240 are signings of III that lie in N′(B) and are paid for in the column N′",
    "of which at most 672 are crudeness of T20's column for its own set; the rest, at least 216 on the first road and at least 240 on the road U, is the difference of the two sets: in the multiset with 5184, 240 signings of III lie in N′(B) and are paid for in the column N′")
rep('first R4 (part 8), offered', "at most 672 crude, at least 240 paid in the column N′", "at most 672 crude; the rest, at least 216 on the first road and 240 on the road U, paid in the column N′")
rep('first R5 (title of statement 13), offered', "(Lemma A's 828 is near what its own proof can give)", "(Lemma A's 828 is what its own proof can give)")
rep('first R6 (part 8), offered', "820 (Remark E3)", "820 and, by the first referee's second look, 828 (Remark E3)")
rep('first R7 (part 3), offered; with my count', "Remark E3: counted (820, 812, 4872).",
    "Remark E3: counted (820, 812, 4872); the 828 of the pair with four patterns is the first referee's count at its second look, repeated by me at the level of the two classes (`t_828.py`, below: 828, and 812 in P⁺).")
rep('first R8 (statement 15), offered',
    "(added there after T14's first referee's report, in that referee's words; it rests there on T14's Lemma R14 (ii), which I did not open)",
    "(added there after T14's first referee's report, in that referee's words; it rests there on T14's Lemma R14 (ii), which I did not open; the first referee of this text opened it at its second look: it is a numbered statement of T14, \"(ii) The same for 7: if 7^l ∥ d, l ≥ 1, and level l of 7 is live, no level below l of 7 is live\", for fourteen elements and a signing bad at d, 3 ∤ d, and by that referee's word it gives, with the definitions of N_7c and N_7x in the statement of Lemma N14, that the two are not both non-empty, so that Lemma B⁺ can be given two statements of T14 in place of the sentence of the proof)")
# ================= the second referee's second look
rep('second R1 (Remark S (1))',
    "Each case bound of W⁺(A) in Lemma B (2) is attained except the one for N_5(A) = ∅: 526, 536 (counted by me too) and, with N_5(A) = ∅, 462 = 22·21 (the referee's count, for T14's multiset)",
    "Two of the four case bounds of W⁺(A) in Lemma B (2) are attained: 526 and 536 (counted by me too). The two others are not: with N_5(A) = ∅ (bound 602, or 588 by Lemma B⁺) the largest value met is 462 = 22·21 (the referee's count, for T14's multiset), and for the seven other structures (bound 434) the signings of N_5 give at most 380 of their 420 over every choice of Z (the referee's count at its second look; its first report had \"each case bound … except 602\", which was wider than its counts)")
rep('second R4 (statement 10, a credit)', "146 and 5256 are attained, by the second referee's multiset on Z_135, counted by me.",
    "146 and 5256 are attained, by a multiset on Z_135 that is the other text's on this row by the second referee's word (T12's class of twelve taken three times beside two classes of four equal elements; the referee rebuilt it from that text and named it here), counted by me.")
rep('second R5 (part 3, the same credit)', "its change 3: its multiset on Z_135, counted by me: |III°| = 5256",
    "its change 3: the multiset on Z_135 that it names, which by its word is the other text's on this row, counted by me: |III°| = 5256")
rep('second O2 (proof of Statement U10′), offered', "Let e′ ∈ D\\*. By (n2) its largest prime is 5 or 7.",
    "Let e′ ∈ D\\*. (N1's proof takes one such e′ and uses of it only that the signing is bad at it and that its levels are live; so the sentences of (n2) hold for every member of D\\*.) By (n2) its largest prime is 5 or 7.")
rep('second O3a (statement 7), offered', "(12 below 219190; T20's row has 35558)", "(12 below 219190; T20's row has 35558, and 35236 in its final form)")
rep('part1-only: second O3b (statement 5), offered', "(T20's (R4) has 884)", "(T20's (R4) has 884; 850 in its final form, by its Remark R4′)")
rep('second O4 (Remark C8), offered', "with 10 the 8 here reads 10); (H).", "with 10 the 8 here reads 10); T12's (H).")
rep('second O5 (the "Given" list), offered', "Nothing of what any referee offers beyond the final texts is used.",
    "In the statements 1 to 10 nothing of what any referee offers beyond the final texts is used; the statements 11 to 19 are this text's two referees' own, written out here.")
rep('second O6 (part 3), offered', "the largest W(A) met is 552.", "the largest W(A) met is 552 in my runs (566 in the second referee's, on Z_105).")
rep('second O7 (statement 14), offered', "(T18: 8956; it was closed already, at 8984)", "(T18: 8956; the row was closed already, a row of eighteen being closed at 8984)")
print('%d replacements of the two second looks made:' % len(done))
for n_, f in done: print('   %s  [%s]' % (n_, f))
