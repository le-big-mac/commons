"""the last replacements (third sitting): exact replacements in the part files and in the assembler's note;
every old sentence must stand exactly once; nothing is written unless every replacement finds its place"""
import io
FILES = ['p1.md', 'p1b.md', 'p2.md', 'p2b.md', 'p3.md', 'p3b.md', 'p3d.md', 'p4.md', 'p5.md', 'p6.md', 'p7.md', 'p8.md', 'mkresult.py']
T = {f: io.open(f, encoding='utf-8').read() for f in FILES}
N = [0]
def sub(f, old, new):
    assert T[f].count(old) == 1, (f, T[f].count(old), old[:90])
    T[f] = T[f].replace(old, new); N[0] += 1
def anysub(old, new):
    hit = [f for f in FILES if old in T[f]]
    assert len(hit) == 1, (hit, old[:90])
    sub(hit[0], old, new)
def replace_line(f, prefix, new):
    L = T[f].split('\n'); k = [i for i, x in enumerate(L) if x.startswith(prefix)]
    assert len(k) == 1, (f, prefix, len(k)); L[k[0]] = new; T[f] = '\n'.join(L); N[0] += 1
def append(f, new):
    T[f] = T[f].rstrip('\n') + '\n' + new.rstrip('\n') + '\n'; N[0] += 1

# ---------- Statement 6: heads of the added clauses, "Given"
anysub("""- (i⁺) **ADDED AFTER THE REPORTS: referee r20ba's (its offer "(δ1) at 514"; its argument, checked line by line by me; asserted by `after24.py`, part 3; read by nobody else. R20a's final text has the like as its Lemma SP (0), (i) and (iii): part 5).**""",
"""- (i⁺) **ADDED AFTER THE REPORTS: offered by referee r20ba; the argument is R20a's Lemma SP (0), (i) ((0) and (i) as returned there: R20a's first; (iii) since its reports). (The offer: "(δ1) at 514"; checked line by line by me; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20bb: "holds as written"; referee r20ba's own "the proof holds line by line in the wider form" is not an independent reading. Part 5.)**""")
anysub("""- (α⁺), (β⁺) **ADDED AFTER THE REPORTS: referee r20ba's (an argument of its own at the end of its part 5, by its report read by nobody; checked by me; asserted by `after24.py`, part 3).** In (α) and in (β):""",
"""- (α⁺), (β⁺) **ADDED AFTER THE REPORTS: referee r20ba's (an argument of its own at the end of its first report's part 5; checked by me; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20bb: "hold as written"; referee r20ba's own "what I offered; the proof holds" is not an independent reading).** *Given also: (F1) for the prime 3 at a root of order 5^i, in the converse direction (named after the second looks, both referees' change: the proof uses it).* In (α) and in (β):""")
anysub("""- (δ2⁺) **ADDED AFTER THE REPORTS: referee r20ba's (the second argument of its own at the end of its part 5; checked by me; asserted by `after24.py`, part 3).**""",
"""- (δ2⁺) **ADDED AFTER THE REPORTS: referee r20ba's (the second argument of its own at the end of its first report's part 5; checked by me; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20bb, with U22's Statement 3 (II) held at its source: "holds"; referee r20ba's own "what I offered" is not an independent reading).**""")
anysub("""**Proof of the clauses added to Statement 6 after the reports** (referee r20ba's arguments, checked line by line).""",
"""**Proof of the clauses added to Statement 6 after the reports** (offered by referee r20ba; the argument of (i⁺) is R20a's Lemma SP (0), (i); those of (α⁺), (β⁺) and (δ2⁺) are the referee's own; checked line by line).""")

# ---------- Statement 7+: head, R20a's Lemma S14; proof of (a)
anysub("""ADDED AFTER THE REPORTS: referee r20bb's (its change 2: two arguments, one its own and one of its copies, by its report read by nobody; both checked line by line by me; asserted by `after24.py`, part 3).**""",
"""ADDED AFTER THE REPORTS: referee r20bb's (its change 2: two arguments, one its own and one of its copies; both checked line by line by me; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20ba: "(a), (b), (c) hold", with (a) counted by it on moduli with 11 and 13; referee r20bb's own "holds, both arguments" is not an independent reading).**""")
anysub("""(R20a's final text has |S| ≤ 7202 where B is one full group (4,4,4,4,4,2,2) at 7 and X_W > 31848, in its Lemma X7 (c), from above: the 512 signings of sum ±14 are not values of η (its Lemma S14); it was reached there without sight of this text, and the hypothesis here is wider.)""",
"""(R20a's final text has |S| ≤ 7202 in its Lemma S14, as returned there, with no hypothesis on X_W nor on the list of B: wherever A is (6,6,4,4,2) at 5 and one full group (4,4,4,4,2,2,2) at its first live level l_A of 7 and P, P′ do not have the same residues modulo 7^(l_A); it has it from above: the 512 signings of sum ±14 are not values of η. Its Lemma X7 (c) uses it where B is one full group (4,4,4,4,4,2,2) at 7 and X_W > 31848, and has 501450 there, attained. It was reached there without sight of this text, and the hypothesis here is wider. So worded after the second looks, both referees' change: as revised this parenthesis named Lemma X7 (c) with its X_W > 31848 only.)""")
anysub("""so η has twenty-two equal signs; a is the first live level of 11 of A, and by (F1) (the prime 11, x = 1) every group of A at level a has eleven equal sums, that is eleven classes of equal size: A is one group (2^11) at level a, or two groups (1^11). *g(η) = 13^c·11^a:*""",
"""so η has twenty-two equal signs; by (F1) (the prime 11, x = 1) every group of A at level a has eleven equal sums, that is eleven classes of equal size: A is one group (2^11) at level a, or two groups (1^11). So a is the first live level of 11 of A: one group (2^11) lies in one class modulo 11^(a−1), and two groups (1^11) meet only two classes there (the order of these two sentences and the reason are referee r20ba's, its second report: as revised the level was named before the structure). *g(η) = 13^c·11^a:*""")

# ---------- Statement 8+: head
anysub("""ADDED AFTER THE REPORTS: referee r20bb's (by its report its copy's argument, read by nobody; checked by me; asserted by `after24.py`, part 3).**""",
"""ADDED AFTER THE REPORTS: referee r20bb's (by its report its copy's argument; checked by me; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20ba: "holds"; referee r20bb's own "holds as written" is not an independent reading).**""")

# ---------- Statement 9: N24's sentence in plain words; the mark at 501450
anysub("""and of this sentence it says "The last sentence added after the second looks, in referee n24b's words: its change 2"; named here after the reports""",
"""and of this sentence it says "The last sentence added after the second looks, in referee n24b's words: its change 2": in plain words, at N24 only its drawer and that text's author have read this sentence (referee r20ba recounted it at its second look on this text, by an enumeration of its own that nobody has read, and it holds); named here after the reports""")
anysub("""7202 is Statement 7⁺, referee r20bb's change 2, and the three sums are attained: part 3.""",
"""7202 is Statement 7⁺, referee r20bb's change 2, and the three sums are attained: part 3; R20a's final text has the 7202 (its Lemma S14) and the first sum, 501450, attained (its Lemma X7 (c)), as returned there: R20a's first.""")
anysub("""(Statement 7⁺, referee r20bb's; as returned 7204 and 501452, 501324, 501204)""",
"""(Statement 7⁺, referee r20bb's; as returned 7204 and 501452, 501324, 501204; R20a's final text has 7202 and 501450 as returned there, in its Lemma S14 and Lemma X7 (c))""")
anysub("""(Statement 7⁺: A lies in B, so l is the only level of 7 that can be live for A)""",
"""(Statement 7⁺: A lies in B, so l is the only level of 7 that can be live for A; R20a's final text has this 501450 as returned there, in its Lemma X7 (c))""")

# ---------- Statement 9++: head, "Given", last parenthesis, proof's head
anysub("""ADDED AFTER THE REPORTS: referee r20bb's (an argument of its own in its part 5, "not drawn by the text", by its report read by nobody; checked line by line by me, with the levels of 7 and the list of C filled in; asserted by `after24.py`, part 3).**""",
"""ADDED AFTER THE REPORTS: referee r20bb's (an argument of its own in its first report's part 5, "not drawn by the text"; checked line by line by me, with three steps filled in: that l is the first live level of 7 of B without Statement 8; that B, when it is none of the four, is none of N24's three further structures although the pairs may be split; and that C has the list (4,4,4,2,2,2,2) when B is one of the four and each pair lies inside a class; asserted by `after24.py`, part 3; read since, at the second looks, as new and as written here by referee r20ba: "The filled-in steps are in fact three, and each holds", "The three kinds are complete and every sum recomputes"; referee r20bb's own "holds" is not an independent reading).**""")
anysub("""*Given: Statements 6 (α), 7⁺, 9⁺ (a); Z20's Theorem 6 (a), (c), Proposition 5⁺ (FORM(l) for one l, level l live for C, the two shapes); N24's Lemma N24 (d), Lemma A24, Proposition A24′ (last sentence); (F1) with x = 1 for the prime 7;""",
"""*Given: Statement 1 (335920 and the cover), Z20's Lemma W (|W| ≤ 4·X_W) and, for its 501578, Statement 9⁺ (c) (these three named after the second looks, referee r20bb's change 4: the proof uses them); Statements 6 (α), 7⁺, 9⁺ (a); Z20's Theorem 6 (a), (c), Proposition 5⁺ (FORM(l) for one l, level l live for C, the two shapes); N24's Lemma N24 (d), Lemma A24, Proposition A24′ (last sentence, with its standing as the "Given" of Statement 9 has it); (F1) with x = 1 for the prime 7;""")
anysub("""501442 is met in the first sub-case of the second kind and in the third: part 3.)""",
"""501442 is met in the third kind, whose bound is 501534; in the second kind no count comes near its bounds: part 3. This sentence is referee r20bb's, after the second looks: as revised it said "met" of the second kind too, which no count shows.)""")
anysub("""**Proof of Statement 9⁺⁺** (referee r20bb's argument; the first two paragraphs are what I filled in).""",
"""**Proof of Statement 9⁺⁺** (referee r20bb's argument; the three steps that the head names are what I filled in: in the first paragraph, that l is the first live level of 7 of B without Statement 8; in the second, that B is none of N24's three further structures although the pairs may be split; in the first sentence of the third, that C has the list (4,4,4,2,2,2,2)).""")

# ---------- Statement 10: "Given", (delta), (epsilon)
anysub("""(the 500598 of (β) and "more than 500926 only in case (α)" in (ε) rest on this one)""",
"""(the 500598 of (β), through it the first clause of (ε), and "more than 500926 only in case (α)" in (ε) rest on this one)""")
anysub("""(Statement 6 (i⁺), referee r20ba's) and at most""",
"""(Statement 6 (i⁺), offered by referee r20ba; the argument is R20a's Lemma SP (0), (i)) and at most""")
anysub("""- (ε) So: **every multiset of the row that is one full group (6,6,4,4,4) at a level of 5 has at most 501954 bad signings outside "sum 0" (3206110 in all) unless it is in case (β) with a class C of 3-split (16,2,2); GIVEN (Z1), without exception; and, given (Z1) and the second clause of Z20's Theorem 7 (32346 unless the 3-split is (16,2,2)), more than 500926 only in case (α).** (What the last clause is given was said after the reports: referee r20bb's change 5.)""",
"""- (ε) So, given the second clause of Z20's Theorem 7 (32346 unless the 3-split is (16,2,2)) in case (β): **every multiset of the row that is one full group (6,6,4,4,4) at a level of 5 has at most 501954 bad signings outside "sum 0" (3206110 in all) unless it is in case (β) with a class C of 3-split (16,2,2); given also (Z1), without exception, and more than 500926 only in case (α).** (What the clauses are given: for the last one it was said after the reports, referee r20bb's change 5 there; for the first one after the second looks, referee r20bb's change 3 and its sentence: "at most 501954 unless case (β) with (16,2,2)" rests on that second clause through the 500598 of (β) for the other 3-splits; with 32872 alone that case stands at 502702.)""")

# ---------- Statement 11: (6), R20a's remark
anysub("""read by nobody else; R20a's final text states it, in its Remark R24″ (2), (3)):**""",
"""read since, at the second looks, as new and as written here by referee r20ba: "holds; (β) fails and (α) gives (2^11) exactly as written"; referee r20bb's own "holds line by line" is not an independent reading; R20a's final text states it, in its Remark R24″ (2), (3), as returned there: R20a's first):**""")
anysub("""R20a's final text has more, reached without sight of this text and not taken into it: by its Remark R24″ (5)""",
"""R20a's final text has more, reached without sight of this text and not taken into it (its Remark R24″ is given (Z1) or its Lemma Y20): by its Remark R24″ (5)""")

# ---------- Statement 13: the parenthesis on (Z1) in the other texts
anysub("""the same numbers 544, 484, 34, 32328, each reached without sight of this text.""",
"""the same numbers 544, 484, 34, 32328. This text had 32328 as returned; R20a's final text has it since its reports (as returned 32362). (So worded after the second looks, referee r20bb's change 2 (a): as revised this sentence said "each reached without sight of this text".)""")

# ---------- part 3
sub('p3.md', """By placement over these runs (formed by `mkresult.py` from the lines of the multisets):""",
"""By placement over these runs (formed by `mkresult.py` from the lines of the multisets; the table is as returned: since the reports the bounds of Statement 6 for delta1 and delta2 are 514 and 1684, and where this table has 800 and 288 as the largest met in delta2, referee r20ba's two multisets have |S| = 946 and |S_5| = 468: the last section of this part):""")
sub('p3b.md', """every clause of `analyse` and `check` asserted):""",
"""every clause of `analyse` and `check` asserted; the block is the first sitting's output as made: for the second multiset it prints "the bound of its row: 501452" and "2 below the bound of its row", which is the bound as returned; since the reports that bound is 501450, by Statement 7⁺, and the count is equal to it: `t_after.out`, row 1, in the last section of this part):""")
sub('p3d.md', """### Tests added after the two referees' reports (read by nobody)""",
"""### Tests added after the two referees' reports (held against the files by a copy of referee r20bb at its second look, by its report; what the third sitting added to it is marked and read by nobody)""")
sub('p3d.md', """referee z20a's 3206100 of Z20's Remark 10, as referee r20bb counted it.""",
"""referee z20a's 3206100 of Z20's Remark 10 ("section 43's multiset reduced to that modulus has 3206100"), as referee r20bb counted it; R20a's final text has the same multiset as one of its referee r20ab's, recounted there (part 5).""")
sub('p3d.md', """(In this run of `t_exc.py` no multiset was of the list (6,6,4,4,4), so `check2` had nothing to act on there; the assertions of the frame ran as before.)""",
"""(In this run of `t_exc.py` no multiset was of the list (6,6,4,4,4), so `check2` had nothing to act on there; the assertions of the frame ran as before.)

(Added after the second looks, referee r20bb's finding: three lines of `ar-trade-k1-s31.out`, those of B (4,4,4,4,4,2,2) with the pairs on two classes and the count 501440, still print "bound 501452". The printed number is the bound of `struct24.check`, which keeps the 7204 of Statement 7; `check2` asserted the bound 501450 of Statement 7⁺ on these multisets, and the table below is formed with 501450. The output is left as made.)""")
sub('p3d.md', """@@AR_NOTE@@""",
"""@@AR_NOTE@@

(Added after the second looks. By the tags of their lines, none of these multisets with |Z(C)| = 31850 and X_W ≤ 31848 has both pairs on one class of the first list: the sub-cases of Statement 9⁺⁺ with the bounds 501570 and 501410 occurred on no multiset of the runs made after the reports, which is referee r20bb's finding. The two lines with 501184 have both pairs over the same two classes: the third kind, whose bound is 501534. In the runs of the first sitting, made before that statement, four lines have both pairs on one class of the first list with X_W ≤ 31848, the two elements of P being different modulo 243; their largest count is 483392.)""")
sub('p3d.md', """occurs in my runs only where the two elements of P differ modulo 243;""",
"""occurs in my runs only where the two elements of P differ modulo 243, and with both pairs on one class (the bounds 501570 and 501410) on no multiset of the runs made after the reports;""")
sub('mkresult.py', """referee r20bb counted it again, and since the reports `t_after.py` has it too""",
"""referee r20bb counted it again, R20a\\'s final text has the same multiset as one of its referee r20ab\\'s, recounted there, and since the reports `t_after.py` has it too""")

# ---------- part 4
sub('p4.md', """so its 64 is not needed there; I kept it.)""",
"""so its 64 is not needed there; as returned I kept it, and since the reports it is gone: Statement 9⁺ (b) has 336.) By N24's text the last sentence of Proposition A24′ has been read there by its drawer, referee n24b, and by that text's author only; referee r20ba recounted it at its second look on this text (an enumeration of its own, read by nobody).""")
sub('p4.md', """nothing in `referee-r20bb/`. I ran no program of theirs.""",
"""nothing in `referee-r20bb/`. I ran no program of theirs. At the third sitting: the coordinator's last message and the two second reports (`round24d/report-referee-r20ba-2.md`, `report-referee-r20bb-2.md`), whole; nothing in the referees' folders; the line of Z20's Remark 10 that has 3206100.""")
sub('p4.md', """and the heads of the others. No proof, no program, no report on it.""",
"""and the heads of the others. No proof, no program, no report on it. At the third sitting, in place: Lemma S14's statement to its 7202; the head of Lemma Y20 and the beginning of its change note; and, by searching for numbers, the two rows of its part 3 that have 501202, 501418 and 7426, the line of its family G with the record reduced modulo 42525, and the beginnings of its credit lines for Lemma P7, Lemma S14 and Lemma X7.""")
sub('p4.md', """its Statement 1 whole and the heads of its Statements 2 and 3. No proof.""",
"""its Statement 1 whole and the heads of its Statements 2 and 3. No proof. At the third sitting: the beginnings of its lines that have 32328.""")

# ---------- part 5
sub('p5.md', """What I add: the form "η(S) ⊂ A(A)" with the bound 1028 for (δ1); **(δ2) by R18b's Lemma S22 (III) one size up (2248, 1148, 1172), which closes (δ) without (Z1) and without U22's 5174**: the table""",
"""What I added, as returned: the form "η(S) ⊂ A(A)" with the bound 1028 for (δ1); **(δ2) by R18b's Lemma S22 (III) one size up (2248, 1148, 1172), which closes (δ) without (Z1) and without U22's 5174** (both: R20a's text as returned closes (δ) so too, with 514 in (δ1) and 2248 in (δ2); since the reports this text has 514 for (δ1), by Statement 6 (i⁺), and 1684, 1134, 1146 for (δ2), by Statement 6 (δ2⁺)): the table""")
sub('p5.md', """**7204**, by U22's Statement 2 (L) and (C), and the form of the hypothesis (the first live level of 7 of A; no hypothesis on X_W) are mine.""",
"""**7204** as returned, by U22's Statement 2 (L) and (C), and the form of the hypothesis (the first live level of 7 of A; no hypothesis on X_W) are mine in this text, and both: R20a's Lemma S14 has that form of the hypothesis as returned there, with 7202. Since the reports the number of this text is the 7202 of Statement 7⁺ (referee r20bb's); Statement 7 keeps its 7204.""")
sub('p5.md', """the two sentences (★) and (w) taken from Z20's proofs, and the paragraph""",
"""the two sentences (★) and (w) taken from Z20's proofs (both, by referee r20ba's reader: R20a's Lemma P7 has the like; by R20a's own credits its (a) "is read off Z20's proof of Proposition 5⁺"), and the paragraph""")
sub('p5.md', """Mine: 500598 (the case (β) without (Z1) when C is not (16,2,2); the map's table says the same in words), 499364 and 500584 for (δ) as returned (since the reports (δ) reads 498850 and 500020, by referee r20ba's arguments).""",
"""Mine in this text, and both (R20a's Theorem R24 (iii) has the same 500598): 500598 (the case (β) without (Z1) when C is not (16,2,2); the map's table says the same in words). Mine as returned: 499364 and 500584 for (δ) (since the reports (δ) reads 498850 and 500020: the 514 by Statement 6 (i⁺), offered by referee r20ba; the argument is R20a's Lemma SP (0), (i); the 1684 by an argument of the referee's own, given U22's Statement 3 (II)).""")
sub('p5.md', """(i⁺) is, by the referee and by my reading of R20a's final text, R20a's Lemma SP (0), (i) with its (iii).""",
"""(i⁺) is offered by referee r20ba; the argument is R20a's Lemma SP (0), (i), by the referee and by my reading of R20a's final text, where (0) and (i) stand as returned (its (iii) is there since its reports).""")
sub('p5.md', """mine there are the two filled-in steps (the first live level of B without Statement 8; the list of C when each pair lies inside a class).""",
"""mine there are the three filled-in steps (that l is the first live level of 7 of B without Statement 8; that B, when it is none of the four, is none of N24's three further structures although the pairs may be split; that C has the list (4,4,4,2,2,2,2) when B is one of the four and each pair lies inside a class); that they are three and not two is referee r20ba's observation at its second look.""")
sub('p5.md', """**Remark R24′ (6)** is its copy's argument; R20a states it.""",
"""**Remark R24′ (6)** is its copy's argument; R20a's Remark R24″ (3) states it, as returned there.""")
sub('p5.md', """- **501944** in part 3 is referee z20a's count (Z20's Remark 10), counted again by referee r20bb and now by `t_after.py`;""",
"""- **501944** in part 3, the record reduced to Z_42525: Z20's Remark 10 has it as referee z20a's there (its offer (e), all 2^24 signings on Z_42525, "the record without its residues modulo 11"), in these words: "section 43's multiset reduced to that modulus has 3206100", that is 3206100 − 2704156 = 501944 outside "sum 0". R20a's final text has the same multiset as one of its referee r20ab's (its part 3, family G: "the record reduced modulo 42525", with the four pieces), recounted there by its author. It was counted again by referee r20bb (its first report) and by `t_after.py`. (So said after the second looks: referee r20ba's reader found that the two texts credit the count differently.)
-""")
sub('p5.md', """"Both": reached in each text without sight of the other.""",
""""Both": reached in each text without sight of the other. "R20a's first": R20a's text had it as returned, this text only since the reports. At their second looks both referees held this table against R20a's final text, through a reader each, and required the marks that it now has (the second list of part 8); as it now stands it has been read by nobody.""")
sub('p5.md', """| η one-to-one on S outside the case of pairs split alike | Lemma SP (iii), a referee's offer there after its reports | (α), (β) as returned; the rest since the reports (Statement 6 (i⁺)) |""",
"""| η one-to-one on S \\ S_5; on S | Lemma SP (0), as returned there: on S \\ S_5; (iii), a referee's offer there after its reports: on S in every case but pairs split alike | on S in (α), (β) as returned; on S \\ S_5 since the reports (Statement 6 (i⁺), offered by referee r20ba; the argument is R20a's Lemma SP (0), (i)): R20a's first |""")
sub('p5.md', """| B (4,4,4,4,4,2,2) at 7, X_W > 31848 | \\|S\\| ≤ 7202 and 501450, attained (Lemma X7 (c)), as returned there | as returned 7204 and 501452; 7202 since the reports (Statement 7⁺, under a wider hypothesis): R20a's first |""",
"""| \\|S\\| ≤ 7202 where the pairs differ at 7; B (4,4,4,4,4,2,2) at 7, X_W > 31848 | \\|S\\| ≤ 7202 in Lemma S14, with no hypothesis on X_W nor on the list of B, wherever A is (6,6,4,4,2) at 5 and one full group (4,4,4,4,2,2,2) at its first live level of 7 and P, P′ differ modulo 7^(l_A); Lemma X7 (c) uses it: 501450, attained; as returned there | as returned 7204 and 501452; 7202 and 501450 since the reports (Statement 7⁺, under a wider hypothesis): R20a's first |""")
sub('p5.md', """| the three other full groups | 501834 for all three (Lemma X7 (b)) | by the placement: 501322, 501202, 501578, 501418: only here |""",
"""| the three other full groups | 501834 for all three (Lemma X7 (b)); 501578 in (b⁺); 501202 and 501418 as counts met (its part 3) | by the placement: 501322, 501202, 501578, 501418; as bounds, 501322, 501202 and 501418 only here |""")
sub('p5.md', """Statement 9⁺ (a), (c), as returned, without that hypothesis; 7426 and 501418 only here |""",
"""Statement 9⁺ (a), (c), as returned, without that hypothesis; 7426 and 501418 as bounds only here (R20a has them as counts met) |""")
sub('p5.md', """| (Z1) | Lemma Y20: 32328 | Statement 13: 32328: both, and Z20b's Statements 1 to 3 |""",
"""| (Z1) | Lemma Y20: 32328 since its reports (as returned 32362) | Statement 13: 32328 as returned; Z20b's Statements 1 to 3 have it too |""")
sub('p5.md', """| the theorem | 501954, attained; only in case (α) with X_W = 31848 | the same: both |""",
"""| the theorem | 501954, attained; only in case (α) with X_W = 31848, which is given (Z1) or Lemma Y20 there | 501954, attained: both; only in case (α), given (Z1) (Statement 10 (ε)), and then with X_W = 31848 (Remark R24′ (1)) |""")
sub('p5.md', """| who has 501954 | Remark R24″: the structures, P ∪ P′ a class of four at 5, 7 and 11, the modulus a multiple of 467775, at most 501944 on every other modulus, the pairs congruent modulo 3^5, 5^k, 7^l, 11^a; 501952 on Z_467775 (a count) | Remark R24′ (1) to (5); (6) (the pairs at 11) since the reports; the modulus, the 501944 by the modulus, the congruences and 501952 only in R20a |""",
"""| who has 501954 | Remark R24″, given (Z1) or Lemma Y20 there: the structures, P ∪ P′ a class of four at 5, 7 and 11 (as returned there), the modulus a multiple of 467775, at most 501944 on every other modulus, the pairs congruent modulo 3^5, 5^k, 7^l, 11^a. Theorem R24 (vii), a referee's count there after its reports: 501952 on Z_467775 | Remark R24′ (1) to (5); (6) (the pairs at 11) since the reports: R20a's first; the modulus, the 501944 by the modulus, the congruences and 501952 only in R20a |""")

# ---------- part 6
replace_line('p6.md', '**After the reports** (this paragraph is new',
"""**After the reports and the second looks** (this paragraph is new; the list below is as returned but for three numbers and for the notes "since the reports" in its items 3, 5 and 6). Both referees found no gap in their parts, and at their second looks each read the other's arguments as written out here and found that they hold (part (0) has their words). What I am least sure of now, in this order: (i) **Statement 9⁺⁺**: the argument is referee r20bb's; three of its steps are filled in by me (that l is the first live level of 7 of B without Statement 8; that B, when it is none of the four, is none of N24's three further structures although the pairs may be split; that C has the list (4,4,4,2,2,2,2) when B is one of the four and each pair lies inside a class), and referee r20ba has read them ("each holds"); its third sub-case leans on N22's (A7), (A11), (A13), (A17), (A19), of which I read the statements; its sub-cases with the bounds 501570 and 501410 occurred on no multiset of the runs made after the reports. (ii) **Statement 7⁺ (a)**: that a signing with g(η) = 13^c·11^a is one of N22's "b = 0" signings of (A13), which rests on a sentence of U22's proof of (L) (a minimal divisor has its top levels live); no multiset of mine has 13 in its modulus (referee r20ba counted (a) on moduli with 11 and 13 at its second look: never more than 2 such signings). (iii) **Statement 9's last row**: it rests on one sentence of N24's Proposition A24′ that was added there after its second looks ("every other structure of level l") and that, at N24, only its drawer and that text's author have read; I read it with its one-line proof and no further, and referee r20ba recounted it by an enumeration of its own, read by nobody (Statement 9⁺ (b) gives the same 1360, or less, for every B of that row by a count of its own, so the row does not hang on that sentence alone). (iv) **Statement 6 (i⁺)**: U22's Statement 2 (L) for a multiset A with classes of odd size at 5 (it is stated for every A of twenty-two elements). (v) **Remark R24′ (6)**. (vi) The comparison with R20a's final text in part 5 is from its statements; I read none of its proofs. Both referees held it against R20a's text through a reader each, and what they required is made; **as it now stands, like everything else that the third sitting changed, it has been read by nobody.**""")
sub('p6.md', """(i) (U) and the wording of (A7) are taken from N24 without its proof (of the proof I read the first sentence); the exception of (A7), "the structure of Lemma F24 (b)", is covered through the number 64 (Lemma F24 (b), read as a statement, names one structure, one full group (7,7,2^5), which the B of (b) cannot be).""",
"""(i) As returned: "(U) and the wording of (A7) are taken from N24 without its proof (of the proof I read the first sentence); the exception of (A7), 'the structure of Lemma F24 (b)', is covered through the number 64". Since the reports (U) is cited as N22's definition of A_q with N24's (A23); the wording of (A7) is still taken from N24 without its proof; and the 64 is gone: the exception does not occur for the B of (b) (Lemma F24 (b), read as a statement, names one structure, one full group (7,7,2^5), which that B cannot be).""")
sub('p6.md', """The tests are far from these bounds (part 3).""",
"""As returned: "The tests are far from these bounds (part 3)." Since the reports that is no longer so for Lh: on referee r20ba's multiset on Z_5775, |S| = 946 = 432 + 514, so Lh = 432 is attained (part 3, its last section); the 1684 of (δ2⁺) is not met.""")
sub('p6.md', """Without them 1028 stands and the theorem's (β′), (γ) read 499364.""",
"""As returned: "Without them 1028 stands and the theorem's (β′), (γ) read 499364." Since the reports that is no longer so: Statement 6 (i⁺) gives 514, and so 498850, without U22's Statement 3 (III).""")

# ---------- part 7
sub('p7.md', """from statements of R16a and T18 that I read without their proofs;""",
"""from the statements that its "Given" and part (0) list (R18b's Lemma D\\*, R14a's Proposition 1, W18's Lemma 1, the row (16,2,2) of Z20's Theorem 7, R16a's Lemma U18 (II), (III), T18's Lemma N18 and the last clause of its Lemma C18 (5); as returned this sentence named "statements of R16a and T18" only), those of R16a and T18 read without their proofs;""")
sub('p7.md', """the power of 3 in the modulus, the place of the pairs modulo 11 and sufficiency are not drawn""",
"""the power of 3 in the modulus and sufficiency are not drawn (as returned this sentence named the place of the pairs modulo 11 too; that is Remark R24′ (6) since the reports)""")
sub('p7.md', """multisets with X_W = 31849 (none met: X_W was 31850 or at most 31848);""",
"""multisets with X_W = 31849 (none met: X_W was 31850 or at most 31848; since the reports Statement 8⁺ shows that there is none);""")
sub('p7.md', """Statement 9⁺⁺'s sub-case with 501570 and Remark R24′ (6) are asserted where their hypotheses occur, which is seldom.""",
"""Statement 9⁺⁺'s sub-cases with the bounds 501570 and 501410 are asserted where their hypotheses occur, and they occurred on no multiset of the runs made after the reports (referee r20bb's finding; part 3, its last section); Remark R24′ (6) is asserted where 501954 occurs, which is on the record only.""")
append('p7.md', """
**After the second looks** (third sitting).
- **Not done:** no count was made again and no program was run but the assembler and the reading aid. Referee r20bb's remark that R20a's final text has 501718 where the first clause of (ε) leans on the second clause of Z20's Theorem 7 was not taken and not checked, as before.
- **Looked up in place before writing:** what part 4 lists for the third sitting (in R20a's final text: Lemma S14, the head of Lemma Y20, single lines of its part 3 and of its credits; in Z20's: one line of Remark 10; in Z20b's: the lines with 32328). Everything else that the second list of part 8 says of R20a's text is from the two second reports, that is from the referees' readers.
- **Process.** As before: Python through `cap2g.sh`, one process at a time; the edits by exact replacement (`last_a.py`; part (0) written anew), the text put together again by `mkresult.py`; the parts as they stood at the second looks are kept in `parts-as-at-second-look/`. `result.as-returned.md` and `result.as-at-second-look.md` are untouched.""")

# ---------- part 8
sub('p8.md', """## (8) Changes after the two referees' reports (made in a second sitting; read by nobody)""",
"""## (8) Changes after the two referees' reports (the first list: made in a second sitting; by its second report referee r20bb did not read this part line by line) and after their second looks (the second list: made in a third sitting; read by nobody)""")
sub('p8.md', """with its three sub-cases (501258; 501570; 501534) and two steps that I filled in;""",
"""with its three sub-cases (501258; 501570; 501534) and three steps that I filled in (as revised this line said two; the head of the statement names them);""")
append('p8.md', """
### The second list: changes after the second looks (third sitting; read by nobody)

The second reports: `round24d/report-referee-r20ba-2.md` and `report-referee-r20bb-2.md`. Every change is in `result.changes-after-second-looks.diff` against `result.as-at-second-look.md`. **No number of a numbered statement changed, no statement or clause was added, and no proof step was changed** but the order of two sentences in the proof of Statement 7⁺ (a).

**Referee r20ba, required changes (second report).**
1. *Statement 9⁺⁺, last parenthesis:* made, in referee r20bb's sentence for the same place, as the coordinator asked.
2. *Credit of (i⁺):* made, in the referee's words ("offered by referee r20ba; the argument is R20a's Lemma SP (0), (i)"): the head of (i⁺), Statement 10 (δ), the head of the proof, part (0) item 2, and part 5 (the bullets on Statements 6 and 10 and on the added clauses, and the table).
3. *Line 1:* made, word for word.
4. *Where R20a has more:* made. Statement 7⁺'s head and the table row (Lemma S14: 7202 with no hypothesis on X_W nor on the list of B; Lemma X7 (c) uses it; "the hypothesis here is wider" stays); part 5's bullet on Statement 7 (the form of the hypothesis: both); the table row on η one-to-one (Lemma SP (0), as returned there); part (0) ("the rows by the placement of the pairs"); the rows "only here" (as bounds only: R20a has 501578 in (b⁺), and 501202, 501418, 7426 as counts met, which I looked up in its part 3).
5. *Conditions and marks:* made. "Given (Z1) or Lemma Y20" in the two last table rows and in Statement 11's last sentence; the row (Z1); "both" at the three bullets of part 5; the mark that R20a has 501450, in Statements 9, 9⁺ (c) and 12 and in part (0) item 3; part (0) now says of my reading of R20a what part 4 says.
6. *Part (0), items 2, 4, 5:* made, in the referee's words.
7. *Small:* (F1) in the "Given" of (α⁺), (β⁺): made. The three filled-in steps of Statement 9⁺⁺: named alike in its head, its proof, part 5 and part 6, and the first list of this part says three. Proof of Statement 7⁺ (a): "a is the first live level" now stands after the structure, with the referee's reason. N24's sentence: said in plain words in the "Given" of Statement 9, in part 4 and in part 6.

**Referee r20bb, required changes (second report).**
1. *Statement 9⁺⁺, last parenthesis:* made, word for word. "Seldom" (part 7): it now says that the sub-cases with the bounds 501570 and 501410 occurred on no multiset of the runs made after the reports; part 3's last section says the same from the tags of the lines (and what the first sitting's runs had).
2. *The account of the two texts:* (a) (Z1): made, in the referee's words, in part (0), in the table row and in Statement 13's parenthesis. (b) (i⁺): made; the head has the referee's words and part (0) names Lemma SP (0), (i). (c) Remark R24′ (6): made; the head says "as returned there" and part (0) adds it. (d) Statement 7⁺'s head: made. (e) The last table row: made.
3. *(ε), first clause:* made, in the referee's sentence; Statement 10's "Given" says that the first clause rests on the second clause of Z20's Theorem 7 too.
4. *Two "Given" lines:* made. Statement 9⁺⁺: Statement 1, Z20's Lemma W, Statement 9⁺ (c), and the standing of N24's sentence by reference to Statement 9's "Given". (α⁺), (β⁺): (F1) for the prime 3 at a root of order 5^i, in the converse direction.
5. *Sentences that still told the old state* (the two lists together): line 1; part 5, Statement 6 ("as returned", "since the reports") and Statement 7 (the pointer to Statement 7⁺); part 6, items 3, 5 and 6 (each now quotes the sentence as returned and says what holds since the reports); part 4, N24 ("I kept it"); part 7 (Statement 13's list; the place of the pairs modulo 11; X_W = 31849; "seldom"); part 3: a note "as returned" at the first sitting's table by placement and at the pasted output of `t_hi11.py` ("the bound of its row: 501452", "2 below"), and a sentence on the three lines of `ar-trade-k1-s31.out` that print "bound 501452" (the output itself is left as made).

**The coordinator's requests.** Whose the count 501944 on Z_42525 is: said in part 5 with the words of Z20's Remark 10, and in part 3 (two places). The account of the readings: part (0), the heads of the added statements and clauses (who has read each as written), part 6, and this list.

**Altered beside the numbered changes:** the line under the title and part (0)'s paragraphs on the readings and on the tests; "the last clause of (ε)" for "the last sentence of (ε)" in part (0); the headings of part 3's last section and of this part; the sentences of part 4 on what was read at the third sitting; the sentence before the table of part 5 (what "R20a's first" means; who has held the table against R20a's text); the last paragraph of part 7.

**Programs:** `last_a.py` (the edits); one sentence of the note on 501944 in `mkresult.py`. No other program was changed, and none was run but the assembler and the reading aid.""")

for f in FILES: io.open(f, 'w', encoding='utf-8').write(T[f])
print('replacements made: %d; files written: %d' % (N[0], len(FILES)))
