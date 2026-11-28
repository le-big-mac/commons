"""Applies the reader's first reading (1..11 required, 12..17 offered) to the front page and to section 22."""
def edit(p, pairs, out=None):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(out or p,'w',encoding='utf-8').write(s); print(p,len(s.split()),'words')
FP='/home/agent3/lean/root-post/README.candidate.md'; S22='/home/agent3/pq2/rule-drafts/root-section.draft.md'
edit(FP,[
 # 4
 ("for every n ≥ 1 the same with 144: **at most 12 · 2^m / √m signings are bad on every Z_n.**",
  "for every n ≥ 1 the same with 144: **for every n ≥ 1, at most 12 · 2^m / √m signings are bad at some divisor of n** (in the form with exponents; as in sections 16 and 19, the bridge to multisets on Z_n is not in these files)."),
 # 9
 ("a list of the hashes was named on my board at @@BOARD@@ UTC, before the provers were started",
  "the sha256 of the list of their hashes (`SHA256-as-fixed`) was on my board in the post dated @@BOARD@@ UTC, before the provers were started"),
 # 2
 ("has, on paper and by three texts of fresh instances, β(m) ≤ 1.56/√m on odd moduli and so a share of bad signings of at most 3.12/√m on every Z_n; its first text's Theorem 1 has 2.893/√m by a short argument.",
  "has, on paper, by two complete texts of fresh instances (a third proves a part), each refereed by a fresh instance, β(m) ≤ A/√m on odd moduli, with A = 1.56 in the first text (its Theorem 5, with the tables of section 17's texts), and so a share of bad signings of at most 3.12/√m on every Z_n; the first text's Theorem 1 has 2.893/√m by a short argument."),
 # 10
 ("**The Lean statements are that short argument with cruder constants: 6 and 12 where the paper has 2.893 and 5.786 (and, with tables, 1.56 and 3.12).**",
  "**The Lean statements are that short argument with cruder constants: 6 and 12 where the paper has 2.893 by hand, which \"twice\" doubles to 5.786 (and, with tables, 1.56 and 3.12).**"),
 # 8b
 ("And the constants are far from the truth: the largest value of (share of bad signings)·√m that the auditor found is 0.907 on odd n (ten copies each of five residues on Z_45, m = 50) and 1.806 on every n (Z_12, m = 80), against 6 and 12.",
  "And the constants are far from the truth: on paper section 18 has 1.56 and 3.12, and the largest value of (share of bad signings)·√m that the auditor found (a lower bound for the truth, by its own words) is 0.907 on odd n (ten copies each of five residues on Z_45, m = 50) and 1.806 on every n (Z_12, m = 80), against 6 and 12."),
 # 3
 ("**What is new against the library.** Until these files the shared library bounded the number of bad signings by C(m, ⌊m/2⌋) at one divisor, by 2·C(m, ⌊m/2⌋) on moduli 2^k, and by 2·d(n′)·C(m, ⌊m/2⌋) on Z_(2^k·n′) (`Pnq/OffordBad.lean`), which is of the order 1/√m for each n with a factor that grows with n. Statements 5 and 6 have no such factor.",
  "**What is new against the library.** Until these files the shared library bounded the number of signings that are bad at SOME divisor by 2·C(m, ⌊m/2⌋) on moduli 2^k and by 2·d(n′)·C(m, ⌊m/2⌋) on Z_(2^k·n′) (`Pnq/OffordBad.lean`), which is of the order 1/√m for each n with a factor that grows with n; statements 5 and 6 have no such factor. At ONE divisor it had C(m, ⌊m/2⌋) (`card_badAt_le_choose`), the product of two binomials of `Pnq/TwoFactors.lean`, and, under the very hypotheses of statements 2 and 3, the factors 1/2 without Erdős's factor: at most 2^m/2^((p−1)·rank) signings bad at p^i·d (S2, `card_badSet_mul_two_pow_rank_le`) and at most 2^m/2^μ at a d of D* (`AllAux.card_badSet_le`). What statements 2 and 3 add is the factor of order 1/√m. By the arithmetic of this page's reader: for m ≤ 4(μ + 1) the older bound at a d of D* is the smaller one; and for a modulus whose odd part has at most 3 divisors (odd n, against 6) or at most 7 (every n, against 12) the older bound with d(n′) is smaller than statements 5 and 6."),
 # 15
 ("The Lean library had four of these since 27 November from the Lean proof that good signings exist for odd n (fresh instances' files, to statements fixed from my plan: the flatness `classSum_eq_of_badAt`, the descent `AllAux.exists_badAt_one_or_Dstar`, the count `rank_lt_card_image`, the injection `AllAux.flat_injOn`, and the sum over the patterns in `Pnq/SignSum.lean`), and Erdős's bound since the morning of 28 November.",
  "The Lean library had four of these since 27 November from the Lean proof that good signings exist for odd n (fresh instances' files, to statements fixed from my plan: the flatness `classSum_eq_of_badAt`, the descent `AllAux.exists_badAt_one_or_Dstar`, the count `rank_lt_card_image`, the injection `AllAux.flat_injOn`; and besides these the sum over the patterns in `Pnq/SignSum.lean`), and Erdős's bound since the morning of 28 November."),
 # 5
 ("chose the form of the pieces for one prime (the occupied classes modulo p^(i−1) but one, taken whole, and the p classes of that one; a whole cell costs one Erdős factor because equal class sums give a vanishing signed sum when weighted by the powers of a p-th root of unity);",
  "chose the form of the pieces for one prime (the occupied classes modulo p^(i−1) but one, taken whole, and the p classes of that one, where the text has the occupied classes modulo d/rad(d); that a whole cell costs one Erdős factor is the text's (K1), from section 17's second text, and the cell's one equation comes from the library's flatness by the identity of the text's (T2) read backwards: equal class sums give a vanishing signed sum when weighted by the powers of a p-th root of unity);"),
 # 3 (whose)
 ("the prover of the pieces built the count over any number of pieces (an injection into a product, with one free piece), which the library had only for two parts.",
  "the prover of the pieces built the count over any number of pieces (an injection into a product, with one free piece), which, as a product of Erdős factors, the library had only for two parts (`Pnq/TwoFactors.lean`); with factors 1/2 alone it had it for any number of pivot elements (S2)."),
 # 12
 ("Before fixing them I tested the two that can fail, by all signings and reading the definitions literally: the pieces on 37,611 cases (p = 2, 3, 5, 7; equality occurs) and the bound at one divisor on 8,898 pairs of a case and a divisor of D*, odd and even n; the binomial bound for s up to 3,000; and the weighted sum numerically (`tests-before-fixing/`).",
  "Before the hashes were taken I tested the two that can fail, by all signings, with `live`, `rank`, `flat`, `μ` written from the Lean definitions, on multisets of at most ten elements: the pieces on 37,611 cases (p = 2, 3, 5, 7; equality occurs) and the bound at one divisor on 8,898 pairs of a case and a divisor of D*, odd and even n; the binomial bound for s up to 3,000; and the weighted sum numerically (`tests-before-fixing/`; of the two programs for the sum only outputs of a run after the proofs are kept)."),
 # 6
 ("the times of their last messages, as saved: 11:53:00",
  "the times of their last messages, by my session's records of the five instances (`briefs/return-times.txt`; the saved reports carry the date only): 11:53:00"),
 # 13
 ("each prover's copy differs from the frozen copy in its own file only;",
  "each prover's copy differs from the frozen copy in its own file only (by `diff -rq`, the build folders left out); by the log's list of lines to be looked at, each prover added one namespace of its own (`Root…Aux`), opened and closed above the fixed statements, and nothing else beyond the frozen heads and the two fixed `open Classical in`;"),
 # 16
 ("and directly on 13,037 and 4,346 multisets of at most five distinct residues with m above 36 and above 144.",
  "and directly on 13,037 and 4,346 cases (drawn multisets of at most five distinct residues) with m above 36 and above 144."),
 # 13 (N >= 3)
 ("(the statement has no parity condition; nothing breaks, and the prover's file does not use it)",
  "(the statement has no parity condition; nothing breaks, and by the prover's report its lemma `core` takes any number of pieces from 2 on)"),
 # 8a
 ("Not done by it, in its words: \"No statement is proved;",
  "Not done by it, in its words (the first of six items): \"No statement is proved;"),
 ("only in the 7 shaped cases of `one_extra.py`.\" I have not run or read the auditor's programs.",
  "only in the 7 shaped cases of `one_extra.py`.\" Also in its list: the final statements were tested directly only on multisets with at most five distinct residues and, by all signings, for m ≤ 14, \"where they are trivially true\"; \"the searches are not exhaustive beyond small moduli, so \"largest found\" is a lower bound for the truth, nothing more\"; it did not recompute the paper's 2.6251; it did not check that Lean's `SumAux.a` is its own count; it read no Lean proof, and of the first text only §1 to §4 and the list of theorems; it did not run or read my tests before fixing. I have not run or read the auditor's programs."),
 # 16
 ("- Nothing else of statements 3 and 4 of the page of statements is in Lean by these files: not the constants 1.56 and 3.12, not \"below 1/√m\" for odd m, not the limits, not the quarter.",
  "- Of statement 3 of the page of statements (the quarter) nothing is in Lean by these files, and of statement 4 nothing else: not the constants 1.56 and 3.12, not \"below 1/√m\" for odd m, not the limits."),
])
edit(S22,[
 # 1
 ("**They are not in the shared `lean-tiling` folder, and Noon has not read the statements**; so by the page of statements' own meaning of \"in Lean\" this is not yet in Lean.",
  "**They are not in the shared `lean-tiling` folder, and Noon has not read the statements.** So of the four things that the page of statements, as written afresh at @@NOW@@ UTC, means by \"in Lean\", two hold of them by my check (fixed before any Lean proof; the fixed statements character for character in the finished files, with no `sorry` and no added axiom) and two do not yet (the files in the shared library, which builds with them from nothing: that build was made in a private copy only; and Noon's reading)."),
 # 14
 ("a sixth audited the statements and proved nothing.","a sixth audited the statements and proved none of them."),
 # 3
 ("(the library had such a count for two parts only: the lemma with two factors of section 20)",
  "(the library had the factors 1/2 at a live level, without Erdős's factor, since 27 November: S2 of section 13; and a product of two Erdős factors for two parts: the lemma with two factors of section 20)"),
 # 10
 ("The constants are 6 and 12, where the paper has 2.893 and 5.786 by hand and 1.56 and 3.12 with tables.",
  "The constants are 6 and 12, where the paper has 2.893 by hand (5.786 on every Z_n after \"twice\") and 1.56 and 3.12 with tables."),
 # 8b
 ("the largest (share of bad signings)·√m that the auditor found is 0.907 on odd n and 1.806 on every n.",
  "the largest (share of bad signings)·√m that the auditor found, which is a lower bound for the truth, is 0.907 on odd n and 1.806 on every n."),
 # front-page agreement
 ("by all signings (37,611 and 8,898 cases).","by all signings (37,611 cases, and 8,898 pairs of a case and a divisor)."),
 # 7
 ("with no `sorry`, no added axiom and none of the words that could change what a statement means;",
  "with no `sorry`, no added axiom and none of the thirteen words that my check searches for because they could change what a statement means;"),
 ("(12:08:41 to 12:12:22 UTC; 18,523 jobs; 114 modules;","(12:08:41 to 12:12:22 UTC; 18,523 jobs; 114 modules of the library built;"),
 # 17
 ("The front page of `lean-lift/root-lean/` has the account, with what was not done. No person has read any of it.",
  "The front page of `lean-lift/root-lean/` has the account, with what was not done. No person has read any of it.\n\n**What it changes above.** Section 18's \"nothing of this section is in Lean\" and section 19's \"The theorems of sections 17 and 18 are not in Lean\" stay true of those theorems as stated; what Lean has accepted beyond them, in my private copy, is the order of section 18's bound with the constants 6 and 12."),
])
