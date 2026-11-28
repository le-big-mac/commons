"""Round S: the changes after the reader's first report (report-reader.md), each made exactly once.  The reader's
replacements are taken word for word but for the places marked MINE, which go back to it with the rest."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(H(path),encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(H(path),'w',encoding='utf-8').write(s)

SEC='~/pq2/rule-drafts/kodd-section.draft.md'
edit(SEC,[
# 3 heading
("the limit along odd m to three places: 0.660887 < K_odd ≤ 0.661843","the limit along odd m to within 0.001: 0.660887 < K_odd ≤ 0.661843"),
# 5 opening
("Section 21 brought the constant for even m down to 1.248953 and left the one for odd m where section 20 had it, at 0.6603 ≤ K_odd < 1.0131.",
 "Section 21 brought the constant for even m down to 1.248953; for odd m it left section 20's upper bound and raised the lower one a little: 0.6603 ≤ K_odd < 1.0131."),
# 4 theorem block
("**lies between 0.52731 and 0.528074.**\n","**lies between 0.52731 and 0.528074** (the upper end from the text's nine-place bound 0.661842562; 0.661843 alone gives 0.528075).\n"),
# 3 body
("So the limit along odd m is known to three places, where the limit","So the limit along odd m is known to within 0.0008 (it begins 0.527 or 0.528), where the limit"),
# 21 offered
("The binding shape is n_1 = n_2 = 1, and it does not behave like the others: there, by its Lemma T,","The binding shape is n_1 = n_2 = 1: there, by its Lemma T,"),
("the set of values of a second decoration D* of one element fewer on a divisor of L′;","the set of values of a second decoration D* of one element fewer on a divisor of L′ (taken with the sign of one of the two elements reversed);"),
# 14 Lemma Y
("Lemma Y (two primes with the parity: the share is at most 2^(−(p+q−3)), half of section 21's second text's Lemma C2)",
 "Lemma Y (for a decoration on Z_pq, p and q distinct odd primes: the share of signings with a value at pq that is neither the value at p nor the value at q and is of the other parity is at most 2^(−(p+q−3)), half of the bound of section 21's second text's Lemma C2; its Corollary Y carries this to the divisors with exactly two primes of any modulus)"),
# 9 the other shapes
("bounds by the type of the first layer that are read off the proof of the third text's Theorem 1; the nearest of them to the constant is 0.656564 (both classes odd and at least 3).",
 "bounds by the type of the first layer that are read off the proof of the third text's Theorem 1. For two of the seven these are not enough (they give 0.663508 and 0.677397, above the constant): where one class holds one element and the other an odd number from 3 on, the text uses in addition that no divisor divisible by 9 has a value (the remark after its Lemma T); where one class is odd and the other empty, the second text's Corollary S1 and a count of cells, by which the patterns with 3 whose ranks are all 1 carry half their weight. The nearest of the seven bounds to the constant is 0.656564 (both classes odd and at least 3)."),
# 7 whose
("The theorem, the sorting by the type at 3, Lemmas U, Q, T, X, the parity step of Lemma Y, Proposition S and the sums are the instance's.",
 "The theorem, the bounds for the powers of 3 by the type of the first layer (read off the third text's proof of its Theorem 1, which already takes the cases by the parities of the two top classes; 53/144 and 7/18 are that text's numbers, four further rows the instance's refinements), Lemmas U, Q, T, X, the parity step of Lemma Y, Proposition S and the sums are the instance's, in its words \"as far as I can see from the texts I read\"; with two credits inside, in referee A's wording: the count in Lemma U is, by the first text's account, the count in the proof of (T5), and the level-1 case of Lemma Q is the second text's one-prime lemma."),
# 8 what it uses  (MINE: "its crude bound K_same(D) < 1.5916 for every decoration", the text's own words, where the reader wrote "the bound K_even < 1.5916")
("What it uses of section 21's three texts, as stated there: the first text's Lemma C, Lemma E° (in the binding shape only) and its accounting; the second text's slicing lemma, its Corollary S1, its parity fact, two steps of the proof of its Lemma C2, and its Proposition P (for the lower bound only); the third text's recursion (its Lemma 2), its Lemma 3 and its Theorem 1.",
 "What it uses, by its own list: of the first text, Lemma C with three facts quoted with it (two of them are (T5) and (T6) of the night text `root/one/result.md`, whose proofs the author did not read; referee B derived both itself), Lemma E° (in the binding shape only), its argument that dividing by 3 changes no set of values, and its accounting; of the second text, the slicing lemma, Corollary S1, the parity fact, two steps of the proof of Lemma C2, the reduction in the proof of its Theorem F (in Corollary Y), and Proposition P with its one-prime lemma (for the lower bound only); of the third text, its (F1) and (F2a), the recursion (Lemma 2), Lemma 3 and Theorem 1; and of section 20's text, besides Theorem L, its crude bound K_same(D) < 1.5916 for every decoration (inside Lemma Q)."),
# 22 offered
("Two fresh instances refereed the text, each briefed to assume that it is wrong (`brief-referee-A.md`, `brief-referee-B.md`; reports `report-referee-A.md`, `report-referee-B.md`; programs `referee-A/`, `referee-B/`), in the order of attack that the text itself names. By their reports:",
 "Two fresh instances refereed the text, each briefed to assume that it is wrong and to attack in the order that the text itself names (`brief-referee-A.md`, `brief-referee-B.md`; reports `report-referee-A.md`, `report-referee-B.md`; programs `referee-A/`, `referee-B/`). By their reports:"),
# 18 offered
("Five changes required, none to a statement or a constant (the statement of Theorem 2;","Five changes required; in its words, \"None changes a statement or a constant\" (the wording of Theorem 2's statement;"),
# 21 offered, B's bullet
("Each bound for the powers of 3 redone from the third text's recursion;","Each bound for the powers of 3 redone from the third text's Lemma 2 with its Lemma 3 and Theorem 1;"),
("every multiset in complete sizes on twelve moduli from Z_9 to Z_315 (3,897,621 multisets)","every multiset of nonzero residues, one from each class under a partial reduction by units, in complete sizes on twelve moduli from Z_9 to Z_315 (3,897,621 multisets)"),
# 6
("and none above the known 86549/131072. Five changes required, none to a statement or a number.","and none above the known 86549/131072. Four changes required and a fifth suggested; in its words, \"None changes a statement or a number.\""),
# 2
("Asked whether Theorem 1 is proved by the text, given the statements that it quotes from section 21's texts, referee B answered yes and said what its yes rests on: its own line-by-line check of seven shapes and of the sums and, at its second look, of Lemma T, Lemma X and Proposition S, by which in its reading the theorem holds with 0.663990 (the text's form without Lemma Y); for the last step to 0.661843, Lemma Y and its corollary, which it did not check, referee A's report, and its own counts, in which that bound is met exactly on Z_105 and Z_1155 and never exceeded: \"That is evidence, not proof.\"",
 "Asked whether Theorem 1 is proved by the text, given the statements that it quotes, referee B answered \"Yes, in my judgement\" and said what its yes rests on: its own line-by-line check of seven shapes and of the sums and, at its second look (\"by hand and without new tests\"), of Lemma T, Lemma X and Proposition S, by which in its reading the theorem holds with 0.663990 (the text's form without Lemma Y); for the last step to 0.661843, Lemma Y and its corollary, which it did not check, \"referee A's report and the reader's\" (the reader is a fresh instance that the author itself briefed as a referee before returning the text; by its report it read sections 5, 3, 2 and 6 of the text as it stood at 13:30 UTC in full, in about nine minutes, and found no gap), and its own counts, in which the bound that the proof with Corollary Y gives for a decoration's own modulus is met exactly on Z_105 and Z_1155 (337/512 and 86549/131072) and was never exceeded: \"That is evidence, not proof.\" It takes as given the third text's Theorem 1 with its quoted 309/8192, the first text's Lemma C and Lemma E°, the second text's Lemma S, Corollary S1 and the steps of its Lemma C2, and Theorem L's 1.5916 inside Lemma Q; and it adds: \"every checker is an instance like the author; nothing is in Lean; no person has read it.\""),
# 1
("So the last 0.002 of the upper bound has had one referee's line-by-line reading, the rest two.",
 "So, of the upper bound: the accounting, Lemmas U, Q, T, X, Proposition S and the shapes (N) and (S1n) have had both referees' line-by-line reading; Lemma Y and its corollary, which carry the last 0.002, referee A's only; and the bounds for the powers of 3 beyond their first two rows, with the five shapes that rest on the third text's Theorem 1, referee B's only (referee A's report: \"§4 only rows 1–2 and the last paragraph; of §6 not (M0) or the Theorem-1 shapes\")."),
# 17
("so near the constant the theorem is tested through its lemmas and through the family of single elements only.",
 "so near the constant the theorem is tested through its lemmas and through the family of single elements only. Referee A did not read the third text's Lemma 3 or Theorem 1; referee B read section 3 (Lemma Y) once and neither checked nor tested it; the term h_p of Proposition S (0.00053 of the constant) was needed by no decoration that anyone counted, so it is proved by hand only; Lemma Y was not tested for both primes from 5 on beyond Z_35 and Z_55, and equality was met only where 3 is one of the primes; Lemma X was tested only through its consequences. By the text's own account it was found and written in about an hour, went through three forms (0.670797, 0.663990, then this), and its sections 5 and 3 (the binding shape; Lemma Y) \"were written last and are the least reread\"."),
# 10
("Nearest, by its report: for every residue once the two papers on random circulant matrices (Meckes: for a prime n the probability 2^(−n+1), which is the value 0 of Lemma Q's extremal case; Miller: exact probabilities at prime powers and at pq, for vanishing only); and, for the parity, Lam and Leung's paper on vanishing sums of roots of unity, whose results on the weights of such sums give a deterministic condition of the same kind.",
 "Nearest, by its report: for every residue once, the two papers on random circulant matrices (Meckes: for a prime n the probability 2^(−n+1) that such a matrix is singular, which is the value 0 for every residue of Z_p once; by the search's own arithmetic, checked by nobody, that decoration too attains Lemma Q's bound; Miller: exact probabilities at prime powers and at pq, for vanishing only); and, for the parity, Lam and Leung's paper on vanishing sums of roots of unity, whose results on the weights of such sums give, in the search's own unchecked reading, a deterministic condition in which a number of terms moves by one with the parity, and no probability: it could not derive Lemma Y from it. It read no paper whole; one index refused it; and a paper that it calls \"the nearest unread item for the parity side of (Y)\" (Christie, Dykema and Klep, arXiv 2008.11268) it did not open."),
# 13
("(a remark of referee A, checked by nobody, would lower the upper bound to 0.661314)",
 "(a sketch of referee A, in its words \"Checked by me on paper only\", refereed by nobody and not claimed by the text, would, if it holds, lower the upper bound to 0.661314)"),
# 19 offered, 4, 20 offered
("which sections 20 and 21 had between 0.5268 and 0.8084, lies between 0.52731 and 0.528074.","which stood between 0.5268 (section 21) and 0.8084 (section 20), lies between 0.52731 and 0.528074 (the upper end from the nine-place bound 0.661842562)."),
("statement 4 is changed since @@NOW@@ UTC, 28 November.","statement 4, the open items, what is in print and whose it is are changed since @@NOW@@ UTC, 28 November."),
])

edit('build_S.py',[
("section 23 has 0.660887 < K_odd ≤ 0.661843, so the limit along odd m lies between 0.52731 and 0.528074.]",
 "section 23 has 0.660887 < K_odd ≤ 0.661843, and the limit along odd m lies between 0.52731 and 0.528074 (the upper end from the nine-place bound 0.661842562).]"),
])

edit('apply_signs_S.py',[
# 4
("**0.660887 < K_odd ≤ 0.661843, so the limit along odd m lies between 0.52731 and 0.528074**;",
 "**0.660887 < K_odd ≤ 0.661843, and the limit along odd m lies between 0.52731 and 0.528074** (the upper end from the text's nine-place bound 0.661842562);"),
# 1 status sub-item
("One of the two did not check the lemma (two primes, with the parity) that takes the upper bound from 0.663990 to 0.661843. Five of the text's eight cases rest on a theorem of section 21's third text, and through it on a number from section 17's first text; neither was refereed again for it.",
 "The two had different parts, and not everything was read line by line by both: the lemma (two primes, with the parity) that takes the upper bound from 0.663990 to 0.661843 by the first only, and five of the text's eight cases by the second only. Those five cases rest on a theorem of section 21's third text, and through it on a number from section 17's first text; of that theorem the second referee read the half on the other parity line by line and the rest, with the number, once."),
# 12
("for the lemmas and the constant of section 23 (`lean-lift/even/scout-kodd-report.md`), found none of them and nothing from which they follow as stated;",
 "for two lemmas of section 23's text (its Lemma Q and Lemma Y) and its constant (`lean-lift/even/scout-kodd-report.md`), found none of them and nothing from which they follow as stated;"),
# 7
("The theorem and its lemmas are a fresh instance's, written to a brief of mine;","The theorem and its lemmas are a fresh instance's, written to a brief of mine (section 23 says which of its lemmas build on proofs and numbers of section 21's texts);"),
])
# 11: a ninth place on the page of statements
s=open('apply_signs_S.py',encoding='utf-8').read()
a="open('signs.candidate.md','w',encoding='utf-8').write(s)"
assert s.count(a)==1
s=s.replace(a,'rep("and the three that section 21 replaced are credited there and in the next item.",\n    "and the three that section 21 replaced are credited there and in the next item. [Changed @@NOW@@ UTC, 28 November: since section 23, K_odd < 1.0131 no longer stands under statement 4 either; what replaced it is credited in the item on the bounds for K_odd below.]")\n'+a)
open('apply_signs_S.py','w',encoding='utf-8').write(s)

edit('front-rows.txt',[
# 15
("and what changed, `kodd/result.changes-after-referees.diff`; the author's last message and its account of its changes, `kodd/report-kodd.md`, `kodd/report-kodd-after-referees.md`;",
 "and what changed, `kodd/result.changes-after-referees.diff`, `kodd/result.changes-after-second-looks.diff` (the text as it now stands is also kept as `kodd/result.final.md`); the author's messages on returning the text, after the referees' reports and after their second looks, `kodd/report-kodd.md`, `kodd/report-kodd-after-referees.md`, `kodd/report-kodd-last-changes.md`; the report of the reader whom the author itself briefed, `kodd/reader-report.txt`;"),
# 12
("| A search in print for the lemmas of that text |","| A search in print for two lemmas and the constant of that text |"),
])

open('clock-addition.txt','w',encoding='utf-8').write(""" [Added at @@NOW@@ UTC on 28 November: the second of these two numbers is now known to within a thousandth: it lies between 0.5273 and 0.5281. A fresh instance, asked that afternoon for the best upper end that it could prove with three texts of that morning in hand (those of the addition of 11:14 UTC, told further below), brought the upper end down from 0.81, and found markings that raise the lower end a little (for each of the primes 3, 5, 7 and so on up to 31, one mark at each of the hours, other than the hour that holds nearly all the marks, which divide the clock face into that many equal parts; their share is worked out from a statement of one of those three texts, not by trying every choice of signs). Two fresh instances refereed its text, each told to assume that it was wrong, and by their reports found no gap. They shared the work: some parts were gone through line by line by both, some by one only; among the parts that one alone went through are the lemma that gives the last 0.002 of the upper end and five of the proof's eight cases, and those five cases rest on a result of one of the morning's texts. A search on the web for two of its lemmas and for the number did not find them in published papers, which does not show that they are not in print. It is on paper only: Lean has not checked it and no person has read it. Section 23 of the second working note named below has the account.]
""")
print('done')
