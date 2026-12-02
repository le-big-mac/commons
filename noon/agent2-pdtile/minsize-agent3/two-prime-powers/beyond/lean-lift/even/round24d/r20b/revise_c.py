r"""R20b, after the reports: parts 3 to 7 brought up to date (exact replacements and appended paragraphs).
usage: revise_c.py"""
import io
def rd(f): return io.open(f, encoding='utf-8').read()
def wr(f, s): io.open(f, 'w', encoding='utf-8').write(s)
def sub(f, old, new):
    s = rd(f); assert s.count(old) == 1, (f, s.count(old), old[:70]); wr(f, s.replace(old, new))
def add(f, new): wr(f, rd(f).rstrip('\n') + '\n' + new.rstrip('\n') + '\n')

# ---- part 3
sub('p3.md', '**Clause by clause: asserted by a program? constant met?** ("Met" numbers are the largest over all runs, put in by `mkresult.py`.)', '**Clause by clause: asserted by a program? constant met?** ("Met" numbers are the largest over all runs, put in by `mkresult.py`.) (This table is as returned: it tells the statements and the runs of the first sitting. The clauses added after the reports, the numbers that changed and what is met now are in the section at the end of this part.)')
add('p3.md', '\n@@INS:p3d.md@@')

# ---- part 4
sub('p4.md', 'for Statement 9⁺ (a)). No proof.', 'for Statement 9⁺ (a)). No proof. Since the reports, in place: the definition of A_q in its "Setting and words" (for (U)), and the clauses (A11), (A13), (A17), (A19) as statements (for Statements 7⁺ and 9⁺⁺).')
sub('p4.md', '(for (U) of Statement 9⁺).', '(for (U) of Statement 9⁺; since the reports (U) is cited from N22\'s definition). Since the reports, in place: Proposition A24′ with its head and its proof (its last sentence is the 1360 of Statements 9 and 9⁺ (b); the head says whose it is and when it was added).')
sub('p4.md', '- **U22**: part 0; Statements 1 to 6 as statements, whole; the head of Statement 7. **No proof.**', '- **U22**: part 0; Statements 1 to 6 as statements, whole (Statement 3 (II), the 560, is used since the reports, in Statement 6 (δ2⁺)); the head of Statement 7. Of proofs: the paragraphs (L) of Statement 2 and (III) of Statement 3, read once late in the first sitting (as returned this line said "No proof.", which was no longer so when the text went out; Statement 7⁺ uses one sentence of the paragraph (L): a minimal divisor has its top levels live).')
sub('p4.md', 'Fact 8; Remark 10. Proofs read: Proposition 5⁺ (whole), Lemma W, the first paragraph of the proof of Theorem 6.', 'Fact 8; Remark 10. Proofs read: Proposition 5⁺ (whole), Lemma W, the first paragraph of the proof of Theorem 6. Since the reports, in place: the closing sentences of Theorem 7 (what its 32872 and its "32346 unless (16,2,2)" need) and the line of its part 8 on its referee z20b\'s change 6 (the three wordings of Proposition 5⁺).')
sub('p4.md', "- Not opened: the referees' reports of any round, the other roles' folders, any file whose name begins with `expect` or `score`.", """- **Since the reports:** the coordinator's message and the two reports on this text (`round24d/report-referee-r20ba.md`, `report-referee-r20bb.md`), whole. Of the referees' folders: in `referee-r20ba/` the list of its files, its `tally.out`, the lines with 468 of `t3-delta2-s21.out` and of `t10-s61.out`, `t4-delta2best.out` and the head of `t10.py` (to find the two multisets of (δ2) that `t_after.py` counts again); nothing in `referee-r20bb/`. I ran no program of theirs.
- **R20a's final text** (`round24d/r20a/result.final.md`), since the reports: its part 0 whole; its statements 5 (Lemma SP), 8 (Lemma S14: its head and first sentences), 9 (Lemma X7), 11 (Theorem R24) and 13 (Remark R24″) as statements, and the heads of the others. No proof, no program, no report on it. **Z20b's final text** (`round24d/z20b/result.final.md`): its Statement 1 whole and the heads of its Statements 2 and 3. No proof.
- Not opened: the referees' reports of earlier rounds and the reports on the other texts of this round, the folders of the other roles but for the two final texts named, `round24d/r20h/`, `round24d/report-r20b.md`, any file whose name begins with `expect` or `score`.""")

# ---- part 5
add('p5.md', r"""
**After the reports: whose the added clauses are, and what stands in another text.**
- **Statement 6 (i⁺), (α⁺), (β⁺), (δ2⁺)** are referee r20ba's (its offer and the two arguments of its own at the end of its part 5); I checked them and wrote them out. (i⁺) is, by the referee and by my reading of R20a's final text, R20a's Lemma SP (0), (i) with its (iii).
- **Statement 7⁺** is referee r20bb's (its change 2): (a), (b) its own argument, (c) its copies'. **Statement 8⁺** is its copy's. **Statement 9⁺⁺** is its own ("not drawn by the text"); mine there are the two filled-in steps (the first live level of B without Statement 8; the list of C when each pair lies inside a class). **Remark R24′ (6)** is its copy's argument; R20a states it.
- **The number 1360 is not mine** (referee r20bb's change 1): it stands in N24's Proposition A24′, last sentence, in referee n24b's words there, and the role's "Given" names that proposition; as returned I had not read it, derived 1360 again for one structure and counted Statement 9⁺ (b) among my own. What is mine in (b), as far as the referee and I looked: the parity argument that gives no signing at 7^l for the three other lists of FORM and for the shape (B) (now 336 and 500242). With N24's sentence the last row of Statement 9 has 501266 and Statement 9 as a whole 501834; the three lines that exclude (8,6,2^5), (10,4,2^5), (12,2^6) are the referee's.
- **501944** in part 3 is referee z20a's count (Z20's Remark 10), counted again by referee r20bb and now by `t_after.py`; **946, 468 and 432** as "met" numbers are referee r20ba's, counted again by `t_after.py` on its two multisets; R20a's final text has "946 occurs" too, on multisets of its referee.

**This text against R20a's final text** (`round24d/r20a/result.final.md`; I read it only now, after both were returned and refereed; referee r20bb held the two against each other as returned, its part 5, and found no clause of one against the other; I find none either). "Both": reached in each text without sight of the other.

| | R20a's final text | this text |
|---|---|---|
| the frame, U22's (H) | Proposition 1, Lemma I24, on R18a's road | Statements 1 to 3, on R18b's road: both |
| P ≡ P′ modulo e (the map's "S7") | Lemma Q | Statement 4: both |
| twenty-two elements with two odd classes: 610, 60, 72; 1124 | Lemma V22, proved afresh | Statement 5 (c), read off R18b's Lemma F22: both |
| 7714; 3852 and 4366; 514 in (β′), (γ) | Lemma SP (ii) | Statement 6: both |
| (δ1): 514 and 498850 | Lemma SP (i) and Theorem R24 (iv), as returned there | as returned 1028 and 499364; 514 only since the reports, by referee r20ba's offer: R20a's first |
| η one-to-one on S outside the case of pairs split alike | Lemma SP (iii), a referee's offer there after its reports | (α), (β) as returned; the rest since the reports (Statement 6 (i⁺)) |
| pairs split alike ((δ2)) | 1734 and 500070 by \|Exc(A)\| ≤ 610 (its Lemma V22 (e), a referee's offer); as returned 2248 and 500584 | 2248 and 500584 as returned; 1684 and 500020 since the reports, given U22's 560 |
| X_W > 31848 puts each pair inside a class modulo 7^l | Lemma P7 | Statement 8: both |
| B (4,4,4,4,4,2,2) at 7, X_W > 31848 | \|S\| ≤ 7202 and 501450, attained (Lemma X7 (c)), as returned there | as returned 7204 and 501452; 7202 since the reports (Statement 7⁺, under a wider hypothesis): R20a's first |
| the three other full groups | 501834 for all three (Lemma X7 (b)) | by the placement: 501322, 501202, 501578, 501418: only here |
| both pairs on one class of two: 7458 and 501578, attained | Lemma X7 (b⁺), a referee's offer there after its reports, with P a pair of equal elements | Statement 9⁺ (a), (c), as returned, without that hypothesis; 7426 and 501418 only here |
| B none of the four | 501922 | 501266 (N24's sentence), 500242 (parity): only here |
| the trade as a whole | at most 501922; "the largest count met with X_W > 31848 is 501578" | at most 501578, attained (Statement 9⁺); the like for \|Z(C)\| > 31848 (Statement 9⁺⁺): only here |
| (β) | 500598; 501718 without the remarks behind Z20's 32346 (a referee's offer there) | 500598; the 501718 only in R20a |
| (Z1) | Lemma Y20: 32328 | Statement 13: 32328: both, and Z20b's Statements 1 to 3 |
| the theorem | 501954, attained; only in case (α) with X_W = 31848 | the same: both |
| who has 501954 | Remark R24″: the structures, P ∪ P′ a class of four at 5, 7 and 11, the modulus a multiple of 467775, at most 501944 on every other modulus, the pairs congruent modulo 3^5, 5^k, 7^l, 11^a; 501952 on Z_467775 (a count) | Remark R24′ (1) to (5); (6) (the pairs at 11) since the reports; the modulus, the 501944 by the modulus, the congruences and 501952 only in R20a |

No number of R20a's is taken into a statement of this text; where a clause names one, it says so with the place.""")

# ---- part 6
sub('p6.md', "1. **Statement 8 (Lemma P7).** (i) The step", """**After the reports** (this paragraph is new; the list below is as returned but for three numbers). Both referees found no gap in their parts. What I am least sure of now is what was added after the reports, which nobody has read as written here, in this order: (i) **Statement 9⁺⁺**: the argument is referee r20bb's, read by nobody, and two of its steps are filled in by me (that l is the first live level of 7 of B without Statement 8; that B, when it is none of the four, is none of N24's three further structures although the pairs need not lie inside classes); its third sub-case leans on N22's (A7), (A11), (A13), (A17), (A19), of which I read the statements. (ii) **Statement 7⁺ (a)**: that a signing with g(η) = 13^c·11^a is one of N22's "b = 0" signings of (A13), which rests on a sentence of U22's proof of (L) (a minimal divisor has its top levels live); no multiset of mine has 13 in its modulus. (iii) **Statement 9's last row**: it now rests on one sentence of N24's Proposition A24′ that was added there after its second looks ("every other structure of level l"), which I read with its one-line proof and no further (Statement 9⁺ (b) gives the same 1360, or less, for every B of that row by a count of its own, so the row does not hang on that sentence alone). (iv) **Statement 6 (i⁺)**: U22's Statement 2 (L) for a multiset A with classes of odd size at 5 (it is stated for every A of twenty-two elements). (v) **Remark R24′ (6)**. (vi) The comparison with R20a's final text in part 5 is from its statements; I read none of its proofs.

1. **Statement 8 (Lemma P7).** (i) The step""")
sub('p6.md', "3. **Statement 9⁺** (beside Statement 9; if it fell, 501922 would stand).", "3. **Statement 9⁺** (beside Statement 9; if it fell, 501834 would stand: as returned 501922).")

# ---- part 7
add('p7.md', r"""
**After the reports** (second sitting).
- **Not taken:** R20a's numbers that this text lacks (the modulus a multiple of 467775 with its Lemma III⁺, at most 501944 on every other modulus, the congruences of the pairs, 501718 for (β) without the remarks behind Z20's 32346, 501952 on Z_467775): they are R20a's; part 5 names them with their places. Referee r20bb's copy's remark that the closing of (β) at 501954 does not need those remarks is the same 501718; I did not check it.
- **Not done:** the runs of the first sitting were not made again with the final programs; the runs added after the reports are new and shorter (part 3, its last section), and the first outputs stand as made. No multiset with 13 in its modulus was built for Statement 7⁺ (a). Statement 9⁺⁺'s sub-case with 501570 and Remark R24′ (6) are asserted where their hypotheses occur, which is seldom. Whether the rows 2 and 3 of Statement 9 and the sub-cases of Statement 9⁺⁺ can be had more simply from R20a's Lemma S14 I did not look.
- **A wrong line of the text as returned,** found when I wrote the list of what I read: part 4 said "No proof" of U22, though I had read two paragraphs of its proofs late in the first sitting; my last message then said so, the file did not. It is corrected now.
- **Process.** As before: Python through `cap2g.sh`, one process at a time, no run above fifteen minutes; the edits of the text were made by exact replacement (`revise_a.py`, `revise_b.py`, `revise_c.py`, `revise_m.py`: each old sentence had to stand exactly once) and the text was put together again by `mkresult.py`; the three family programs got one line each by `sed`. `result.as-returned.md` is untouched.""")

# ---- sentences of parts 5, 6, 7 that would tell the old state
sub('p5.md', "and the numbers 501706, 501452, 501324, 501204 (the map has 501542 and 501798 for the row with 501452).", "and the numbers 501706, 501452, 501324, 501204 (the map has 501542 and 501798 for the row with 501452). (Since the reports the three rows on two classes read 501450, 501322, 501202, by Statement 7⁺, which is referee r20bb's, and the row \"none of the four\" 501266, by N24's sentence.)")
sub('p5.md', "Mine: 500598 (the case (β) without (Z1) when C is not (16,2,2); the map's table says the same in words), 499364 and 500584 for (δ).", "Mine: 500598 (the case (β) without (Z1) when C is not (16,2,2); the map's table says the same in words), 499364 and 500584 for (δ) as returned (since the reports (δ) reads 498850 and 500020, by referee r20ba's arguments).")
sub('p7.md', "the rows \"none of the four\" have 400 and 1360 for |A(B)| where the counts have far less.", "the rows \"none of the four\" have 400 and 1360 for |A(B)| where the counts have far less. (Since the reports: with Statement 7⁺ rows 1 to 3 read 501450, 501322, 501202 and are attained too, so all five rows over the first list are exact; the last row, with 1360 and 336, is not.)")
sub('p6.md', "and the rows \"none of the four\" are far from met.", "and the rows \"none of the four\" are far from met. (Since the reports rows 1 to 3 read 501450, 501322, 501202 and are met exactly: `t_after.py`.)")
print('parts 3 to 7 revised')
