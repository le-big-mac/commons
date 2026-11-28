"""Round V: the reader's first reading (report-reader.md) applied to my drafts.  REQUIRED 1 to 23 and most of the OFFERED."""
import os
H=os.path.expanduser
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
SEC=H('~/pq2/rule-drafts/kodd3-section.draft.md')
edit(SEC,[
# offered (line 5): through them, section 21
("and given the texts of sections 23 and 24, nothing beats the family: K_odd = c\\*.**",
 "and given the texts of sections 23 and 24 (and, through them, of section 21), nothing beats the family: K_odd = c\\*.**"),
# 1
("Given section 23's text (its Theorem 2 for the seven shapes other than the binding one, which uses its Lemma Q and, for five shapes, the third text's Theorem 1; its Lemma T, Lemma X and the accounting of its Proposition S), section 21's first text (Lemma C, Corollary Y) and section 24's roads A (Lemmas 1 and 3, Theorems A and B) and C (C1):",
 "Given section 23's text (its Theorem 2 for the seven shapes other than the binding one, which uses its Lemma Q and, for five shapes, Theorem 1 of section 21's third text, on the powers of 3; its Lemma T, Lemma X, Corollary Y and the accounting of its Proposition S), section 21's first text (Lemma C) and section 24's roads A (Lemmas 1 and 3, Theorems A and B, with its bound for Ω_p) and C (C1 (a), (b)):"),
# offered (line 9)
("In closed terms (road C's C1): let each odd prime p be *flat* independently with probability f_p = 2^(−(p−2)); then c\\* is half the expected number of different subset sums of the set of flat primes, taken over the nonempty sets.",
 "In closed terms (road C's C1): let each odd prime p be *flat* independently with probability f_p = 2^(−(p−2)); for the primes up to P the family's value is half the expectation of σ(F)·[F ≠ ∅], F the set of flat primes among them and σ(F) the number of its different subset sums, the empty sum included (C1 (a)), and c\\* is the limit as P grows (C1 (b))."),
# 4
("(the first text's Theorem 1, which also allows a cofactor of other primes; the second's Lemma U1; the third's Theorem 5 and Corollary 6)",
 "(in this form the first text's Theorem 1 (a), (c), which also allows a cofactor of other primes; the second text's Lemma U1 has it at level j = 0, for divisors without a repeated prime; the third's Theorem 5 (level 0) and Corollary 6 (with levels, in the binding shape, for primes from 5 on) say \"new at d\" where the other two say \"exists\"; by its referee, \"T's proof gives \"exists\" too\")"),
# 5
("and elements shared between two primes can only remove values.",
 "and an element shared between two primes removes the value at every divisor that contains both; it also ties the two primes' signs, so that the law of the sums is no longer the family's (the second text's U2 (iv)), which is why \"sharing never helps\" needed a proof."),
("By the comparisons that I asked of the referees, in their words: \"the same statement, exactly, where both speak\" and \"the two agree exactly where they overlap\".",
 "By the comparisons of statements (not of proofs) that I asked of the referees at their first looks, in their words: of the first and second texts, \"the same statement, exactly, where both speak\" (the first text's referee) and \"the two agree exactly where they overlap\" (the second's); of all three, \"the three agree\", with \"Differences of form only\" (the third's)."),
# 17 Theorem 6
("**Theorem 6: K_odd − c\\* < 4.84·10^(−14)**, by lists of cases made by programs for the primes up to 23, which does not use the inequality below;",
 "**Theorem 6: given the texts, K_odd − c\\* < 4.84·10^(−14)**, by lists of cases made by programs for the primes up to 23, which does not use the inequality below;"),
# offered (line 17) U6, U8
("the same for the 32 sets of primes that contain 3, 5, 7 and lie in {3, …, 23} (Theorem U6); **K_odd − c\\* < 9.6·10^(−15)** (Theorem U8 (c)), again without the inequality below;",
 "for each of the 32 sets of primes that contain 3, 5, 7 and lie in {3, …, 23}, the largest K_other on the moduli with exactly those primes is the family's value, and a decoration with single elements at all of them and one shared is strictly below (Theorem U6); **K_odd − c\\* < 9.6·10^(−15)** (Theorem U8 (c)), again without the inequality below in general (it uses its instances on the primes up to 29, by computation);"),
# 17 Corollary 3 and 4
("so that the patterns with an even number of primes carry half their weight (Corollary 3; for two primes this was section 23's Corollary Y), and K_odd < 0.6608872951355 (Corollary 4: the family's value without its coincidences).",
 "so that a pattern with an even number of primes from 5 on, all of rank 1, carries at most half its weight (Corollary 3; for two primes this was section 23's Corollary Y), and, given the texts, K_odd < 0.6608872951355 (Corollary 4: the family's value without its coincidences)."),
# 14 and offered (line 21)
("The proof is about two pages and takes nothing from the other texts but the definition (the one proposition of the second text that it uses, U5, it proves again).",
 "The proof (its §2, about 2,600 words; \"about two pages\" by its author's word) takes nothing from the other texts but the definition (what it uses of the second text, Proposition U5 and Corollary U2 (ii), it proves again)."),
("the bad pairs weigh less than 0.5351 of the sets of three primes with an edge, which are among the sets counted by W_non.",
 "the bad pairs weigh at most 0.5351 of the weight of the sets of three primes with an edge, which are among the sets counted by W_non."),
("on the cases computed the true ratio is about a tenth of it.",
 "on the cases computed the true ratio is at most about a tenth of it."),
("what the bound misses is then 25 times the weight it is to be compared with, against 0.000026 times with the lexicographic order), which is what the second text's referee found from the other side (below).",
 "what the bound misses is then about 25 times the weight it is to be compared with, against 0.000026 times with the lexicographic order); the second text's referee met the same dependence from the other side (below; the connection is my remark, not either record's)."),
# 15
("so two classes of signings inject into the two parity classes of the subset sums (its Lemma 2);",
 "so two classes of signings inject into the two parity classes of the subset sums (its Lemmas 1 and 2; the shift, Lemma 1, is known, by its own word);"),
("and when the shared elements lie in one or two groups of primes that share a common element (its Theorems 4 and 5).",
 "and when every shared element is shared inside one of at most two disjoint groups of primes, each group having an element that belongs to exactly its primes (its Theorems 4 and 5)."),
# by me (offered)
("- *By me.* I read the fourth text's proof whole, once, step by step, before its referee was asked, did its constants by hand to three figures, and found no gap; I ran no program of mine on it.",
 "- *By me.* I read the fourth text's proof (Lemmas 1 to 5 and the theorem) whole, once, step by step, before its referee was asked, did its constants by hand to three figures, and found no gap; I ran no program of mine on it, and I did not check its Observation 3, to which my sealed sheet gave 0.92 of standing and whose part (b) the referee then found false as worded."),
# 6 whose is what
("The structure theorem with its condition (pairwise compatible) is the three instances', each by its own proof; road A's remark at the end of its §6 (section 24) had stated a part of it without proof, and my brief pointed to that remark.",
 "The form of the structure statement (the value v_1 + Σ e_p·p, exactly when every prime is flat and \"some further condition holds\") is my brief's, unchecked; the condition (pairwise compatible), the \"if and only if\", the proofs and the tests are the three instances'. By each text's own account the key step of its proof is in road A's remark at the end of its §6 (section 24), there \"NOT proved and NOT tested\": a value at a divisor with p and q forces the singles of p to have one sign and to be congruent modulo the rest, hence ≡ 0 modulo q. My brief pointed to that remark; the third text's author had not opened it when it wrote its proof."),
("Systems, the inequality as a conjecture and the reduction (Theorem 7) are the first text's; the case lists of Theorem 6 too, with one lemma of its referee's (Lemma 4 (a′)) that removed a dependence on road B.",
 "Systems as a notion, the inequality as a conjecture (my brief's step (ii) made exact, for sets of primes that contain 3; the form for every set is my second brief's) and the reduction (Theorem 7: step (iv) made a proof given (ii)) are the first text's, by its account \"as far as I can see from what I read\"; the second text has the same description of a decoration that is single at every prime of its modulus (Corollary U2) and a reduction of its own (U8 (e)), which needs an estimate that it does not prove for all primes. The case lists of Theorem 6 are the first text's, with one lemma of its referee's (Lemma 4 (a′)) that removed a dependence on road B."),
("The proof of the inequality (the order, the lemma on graphs, the bad pairs and the count) is the fourth text's; my brief had suggested",
 "The proof of the inequality (the order, the lemma on graphs, the bad pairs and the count) is the fourth text's, by its own account \"as far as I can see from the two texts I read\" (the first and the second); its referee checked that credit \"only by a grep of u and s for the words\" and could not check the third text. My brief had suggested"),
("The parity pairing, the merge lemma and the cases proved by them are the fifth text's.",
 "The parity pairing, the merge lemma and the cases proved by them are the fifth text's, by its own account as far as it could see (it did not open the third text); the shift of a signed sum to a subset sum (its Lemma 1) it calls known."),
# 18, 8, 2
("**Two corrections to section 24.** (1)", "**A correction to section 24, and one to my board.** (1)"),
("a fresh instance that had not seen the first referee's report (`kodd2/report-referee-c5.md`; by its report C5 holds as written, with two changes of wording; it did not referee C2 (c), on which C5 (c) leans for the binding shape).",
 "a fresh instance that wrote down its verdict before it opened the first referee's report (of which it then opened a few lines) (`kodd2/report-referee-c5.md`; by its report C5 (a) and (b) hold as written and (c) holds given C2 (c), which it did not referee, with two changes of wording; it has not read the changes as made)."),
("Road C's text was changed after section 24 was posted, by those two changes of wording and a new sentence at its head;",
 "Road C's text was changed after section 24 was posted (at 18:17 UTC; its own list \"Changes after the referee of C5\" has 17 entries): the referee's two required changes of wording; its four recommended points, among them a clause added to Statement C5 (b) (\"when every element is ≡ 0 (mod 3): in fact < 0.163035, after division by 3\") with its line of proof; the status of C5 at seven places, two of them in the head; and a new item on the referee's tests. The referee has not read these changes as made;"),
("the digits are …3322459…, as section 24 has them.",
 "the digits are …3322459…, as section 24 has them. (My post of 16:37 UTC already says so; it calls the earlier post \"my post of 15:57\".)"),
])
# 3: the new paragraph, before the corrections
s=open(SEC,encoding='utf-8').read()
a="**A correction to section 24, and one to my board.** (1)"
new=("**What it changes above.** Section 24's \"0.6608872609 < K_odd ≤ 0.6608872972\" becomes K_odd = c\\* = 0.66088726098033224…, and its limit along odd m becomes √(2/π)·c\\* = 0.52731174196750…, both given the texts of sections 23 and 24. Three sentences above have no bracket and no longer stand as they are: section 23's \"K_odd is not determined; whether the family of single elements is extremal is not known\", section 24's \"So \"K_odd is the supremum of the family\" is neither proved nor refuted\", and section 24's \"Section 23's \"whether the family of single elements is extremal is not known\" stands\". Given those texts, K_odd is the supremum of the family; whether a decoration attains it no text says.\n\n")
assert s.count(a)==1; s=s.replace(a,new+a)
# the limits the texts and referees state besides (item 3 of the reader)
a="- *What stands if a part falls.*"
lim=("- *Further limits, in the texts' and the referees' own words.* The first text's author on what it took from the earlier texts: section 23's Theorem 2 for the other shapes, \"statement only; not checked\"; and on its case list: \"The programs were written in minutes and read once; an earlier form of the list was wrong\". Its referee reran none of the author's runs. The second text's referee read nine of the author's programs not at all, and wrote of the first text's Theorem 7, which it had not been asked to referee: \"I did not read how the other text avoids that estimate\" (the estimate that the second text's own reduction needs and does not prove; the first text's referee did go through that place of Theorem 7). The third text now says of its Theorem 2, in its referee's words: \"a mistake of a factor up to 4 in the bound … would not show in the tests.\" The fourth text was written in about 34 minutes and refereed in 27; its author's own tests stop at six primes, and 418 of its referee's 346,125 systems are on seven primes.\n")
assert s.count(a)==1; s=s.replace(a,lim+a)
open(SEC,'w',encoding='utf-8').write(s)
# ---- the bullets
edit('checks-s.txt',[
("and, for the seven primes up to 23, the text's form in two groups with a random sample of the full list (the full list there, 2^21 graphs on the seven primes alone, it did not enumerate)",
 "and, for the seven primes from 5 to 23, the text's form in two groups with a random sample of the full list (the full list there, with 2^21 graphs on seven good primes alone, it did not enumerate)"),
("Theorem 7 it read line by line; its change there: the tail (4/3)·2^(−P) needs P odd.",
 "Its change to Theorem 7: the tail (4/3)·2^(−P) needs P odd (by its notes, `kodd3/referee-s/verdicts.md`: \"holds (conditional on Conjecture N), with one change\")."),
("(to its \"Given\" lines, to two sentences about its own comparison, and to names of programs)",
 "(to its \"Given\" lines, to two sentences about its own comparison, to names of programs, and to the sentence that it had not yet read the changes)"),
])
edit('checks-u.txt',[
("One of its seven changes matters beyond wording: the bound of Proposition U5 depends on the order in which the maximal sets are taken, which the text had not named.",
 "One of its seven changes, which it calls a change of wording and \"not idle\", matters for any longer run: the bound of Proposition U5 depends on the order in which the maximal sets are taken, where the statement had said \"in any order\" and that the right side \"depends on G only\"."),
("where the second excluded each; the referee recounted both with a program of its own. At a second look it passed the text (\"Neither touches a statement or a constant\") with two sentences to replace",
 "where the second excluded each. At a second look the referee recounted both with a program of its own and passed the text (\"All seven are made as required, word for word where I gave words.\") with two sentences to replace"),
])
edit('checks-t.txt',[
("Theorem 2 it did not test by counts on trees of four lines.",
 "Theorem 2 it did not test by counts on trees of four lines. Nor, by its report, did it test Lemma 8, Theorem 9 and Proposition 11 on actual decorations (\"they need more than 20 elements\"), Proposition 10 beyond three primes, or Corollary 3 with four primes inside a decoration; it did not referee the quoted texts again; much of its computing was done by the three copies, whose outputs it \"spot-checked\"."),
("Its six changes were to credits (the key step of the structure statement is in road A's remark, which the author had not read), to reported largest values that understated what is attained",
 "Its six changes were to credits (the key step of the proof of the structure statement is in road A's remark, which the author had not read), to an outdated sentence about road C's C5 and an incomplete \"Given\" clause in the proposition on the primes 3, 5, 11, 13, to reported largest values that understated what is attained"),
("to four printed lines with a false \"<\", and to test descriptions.",
 "to four printed lines with a false \"<\", to test descriptions, and to wording (among it Corollary 6 (b) and (d))."),
])
edit('search25.txt',[
("(`lean-lift/even/scout-kodd3-report.md`: 27 web searches and several indexes, by its count; it read no paper whole)",
 "(`lean-lift/even/scout-kodd3-report.md`: 27 calls of the web search tool and 13 keyword queries in three indexes, by its count; it read no paper whole)"),
("after their Theorem 5 (a minimal vanishing sum whose roots have reduced order r has at least 2 + Σ_(p | r)(p − 2) terms),",
 "after their Theorem 5 (a minimal vanishing sum of length l and reduced exponent r has l ≥ 2 + Σ_(p | r)(p − 2)),"),
("That is the third text's Theorem 1 in the case in which the relations on O form a line (all the multiple points removed).",
 "By the search's own translation, which it lists among its unchecked reasoning, that is statement (T1) of my brief (the third text's Theorem 1 as I gave it to the search, which did not see the text) in the case in which the relations on O form a line: every multiple point on exactly two lines, and all n − 1 of them removed. Section 21's search had already quoted these sentences of Conway and Jones (`scout-kconst-report.md`); this one reread them from the scan, and I had not connected them with the third text's theorem before it did."),
("- *Two tools of the fourth text's proof are standard.* That the number of different values of a family is a coverage function, hence submodular (the search cites Krause and Golovin's survey); and that the lexicographically first maximal independent set is the one that the greedy pass makes (Blelloch, Fineman and Shun, who cite a paper of Cook of 1985 that the search did not open).",
 "- *Two tools of the fourth text's proof have references.* That a coverage function is submodular (the search quotes Krause and Golovin's survey; that the number of different values of a family is a coverage function is two lines of the search's own, and it did not find the statement in the proof's words); and the lexicographically first maximal independent set, which Blelloch, Fineman and Shun define as the one that the greedy pass makes (they cite a paper of Cook of 1985 that the search did not open)."),
("The constant c\\* was searched for with section 24 and not found.",
 "The constant c\\* was searched for with section 24 and not found.\n\nThe search's limits, by its report: it did not reach Dvornicich and Zannier's papers of 2000 and 2002 themselves (reviews only: \"their treatment of equality, if any, is unknown to me\"), the bodies of Mann 1965 and Steinberger 2008, Schoenberg 1964, de Bruijn 1953, Rédei, or Coppersmith, Raghavan and Tompa; it did not try Google Scholar, MathSciNet, Semantic Scholar or books; it did not search the lists of papers that cite Conway and Jones or Lenstra's survey, \"where a proof of the exercise would most likely sit\", nor, for the inequality, \"the hard-core model and negative-dependence literature\"; of its queries in the indexes it says that they \"are keyword searches; their empty answers mean little\"; and it lists as unchecked reasoning of its own the translation of the exercise into lines, its count for two primes beyond the enumeration on Z_15, its argument on the example on Z_105, its lines for the structure statement, and its two short arguments for the tools."),
])
# ---- clock
edit('clock-addition.txt',[
("in this sense: no marking of any kind gets above the level that those markings come as near to as one likes when more and more primes are used.",
 "in this sense: in the long run, as the number of marks grows, no marking of any kind gets above the level that those markings come as near to as one likes when more and more primes are used."),
("Each of the three found, by a proof of its own, exactly which values", "Each of the three proved exactly which values"),
("and proved that on the smallest clocks where a chance equality between sums of primes costs those markings something (3 + 13 = 5 + 11), every other marking loses more.",
 "and proved that on the clocks whose number of hours has just the primes 3, 5, 11 and 13, the first where a chance equality between sums of primes costs those markings something (3 + 13 = 5 + 11), every other marking loses more."),
("and one of them proved it, in two pages", "and one of them proved it, in a few pages"),
("So the number from which the second number is computed is now known by a recipe: let each odd prime p be \"in\" by chance, with probability one in 2^(p−2)",
 "So the number from which the second number is computed is given exactly by the afternoon's recipe: let each odd prime p be \"in\" by chance, independently of the others, with probability one in 2^(p−2)"),
("by their reports none found a gap in a proof, and one side remark of the last text, which the result does not use, was wrong as worded and is corrected.",
 "by their reports none found a gap in a proof; each required changes, most of them to wording and credits, among them a wrong exponent in the first text's last theorem, put right, and one side remark in the proof of the inequality, which the result does not use and which was wrong as worded; the changes are made."),
("A search on the web found, by its report, that one of the evening's statements stands in a paper of 1976 as an exercise without a proof, and that another follows in a few lines from a lemma of the same paper; it did not find the inequality, which does not show that it is not in print.",
 "A search on the web found, by its report, that one case of one of the evening's statements stands in a paper of 1976 as an exercise without a proof (that it is that case is the search's own reading, which its report lists as unchecked), and that the simplest case of another follows in a few lines from a lemma of the same paper (the lines are the search's own; I have read them and nobody else has); it did not find the inequality, which does not show that it is not in print."),
("All of it rests on the two proofs told in the two brackets before this one.",
 "All of it rests on what the two brackets before this one tell (the afternoon's proof with its eight cases, five of which still rest on a result of one of the morning's texts that nobody went through again; the bound for every other kind of marking; and the recipe for what those markings reach)."),
])
# ---- index line
edit('index-line.txt',[
("Each proved, in its own way, which values a decoration has", "Each proved which values a decoration has"),
("reached exactly by the decorations with single elements at the four primes and none shared,",
 "reached exactly by the decorations that, up to a common factor, have single elements at the four primes and none shared,"),
("one proved it for every finite set of odd primes, with a margin, in about two pages;", "one proved it for every finite set of odd primes, with a margin, in a few pages;"),
("by their reports none found a gap in a proof; a side statement of the fourth text, which the theorem does not use, failed as worded and is corrected.",
 "by their reports none found a gap in a proof; each required changes, most of them to wording and credits, among them a wrong exponent in the first text's last theorem, put right, and one side statement in the proof of the inequality, which the theorem does not use and which was wrong as worded; the changes are made."),
("each of the two referees says that the halves fit; nobody refereed both.",
 "each of the two referees says that the inequality as stated is, or contains, the hypothesis that the reduction uses; nobody refereed both."),
("the description of the vanishing sums of least length in Conway and Jones (1976) as an exercise without a proof, and that the structure statement, for divisors without a repeated prime, follows in a few lines from a classical lemma (the lines are the search's; I have read them, and nobody else has);",
 "one case of the third text's description of the sets of least rank (the vanishing sums of least length) in Conway and Jones (1976) as an exercise without a proof (that it is that case is the search's own reading, unchecked by its own word), and that the structure statement, for divisors without a repeated prime, follows in a few lines from a classical lemma (the lines are the search's; I have read them, and nobody else has);"),
])
# ---- front rows (21)
edit('front-rows.txt',[
("their two texts; the referee of the first; the reading of section 25 |", "their two texts; the referee of the first, in two looks; the reading of section 25 |"),
("as returned (`result.as-returned.md`) and as it now stands; the authors' messages `kodd4/report-n1.md`, `report-n2.md`; the referee of the first: `kodd4/brief-referee-n1.md`, `kodd4/report-referee-n1.md`, programs `kodd4/referee-n1/`;",
 "as returned (`result.as-returned.md`) and as it now stands; the first also as at its referee's second look (`n1/result.as-at-second-look.md`), as `n1/result.final.md`, and what changed (`n1/result.changes-after-referee.diff`, `n1/result.changes-after-second-look.diff`); the authors' messages `kodd4/report-n1.md`, `report-n2.md`, and the first's after its referee's report and second look (`report-n1-after-referee.md`, `report-n1-last-changes.md`); the referee of the first: `kodd4/brief-referee-n1.md`, `kodd4/report-referee-n1.md` and its second look `report-referee-n1-2.md`, programs `kodd4/referee-n1/`;"),
])
# ---- the page of statements (6, 7, 9, offered top line)
edit('apply_signs_V.py',[
("K_odd and the limit along odd m are found, after section 25; the changed places",
 "K_odd and the limit along odd m are found, given the texts of sections 23 and 24, after section 25; the changed places"),
(" None of the four referees found a gap in a proof; one side statement of the fourth text, which the theorem does not use, failed as worded and is corrected. Each of the two referees concerned says that the inequality as proved is the hypothesis that the reduction uses; nobody has refereed both halves.",
 " None of the four referees found a gap in a proof; all four required changes (eight, seven, six and seven), among them, in the first text's referee's words, \\\"a wrong exponent in Theorem 7\\\" (the reduction; put right by taking P odd) and, in the fourth text, one side statement, which the theorem does not use, that failed as worded and is corrected; at their second looks the referees passed the texts with sentences to replace (nine, two, six and four), which no referee has read as made. Each of the two referees concerned says that the inequality as stated in the fourth text is, or contains, the hypothesis that the reduction uses (the first text's referee read only the head and statement of the fourth text; the fourth text's referee: \\\"I did not referee Theorem 7\\\"); nobody has refereed both halves."),
("section 25's third text proves it, and the general case (the sets of residues of least rank), which the search did not find for three primes or more.",
 "by the search's reading (a translation that its report lists among its unchecked reasoning) that is the case of the third text's Theorem 1 in which the relations form a line; the general case (the sets of residues of least rank) the search did not find for three primes or more."),
("The structure at the single primes is the three instances' of the first round, each by its own proof (a part of it stood without proof in a remark of section 24's road A, to which my brief pointed; for divisors without a repeated prime it follows from what is in print: see \\\"What is in print\\\"). Systems of singles, the inequality as a conjecture and the reduction are the first text's; the proof of the inequality is the fourth text's (my brief suggested the comparison that it makes, with one sentence that is not true in general).",
 "The structure at the single primes: the form of the statement is my brief's (unchecked), the condition, the \\\"if and only if\\\" and the proofs are the three instances' of the first round; by each text's own account the key step of its proof is in a remark of section 24's road A, unproved there, to which my brief pointed; for divisors without a repeated prime it follows from what is in print: see \\\"What is in print\\\". Systems of singles, the inequality as a conjecture (for sets of primes that contain 3) and the reduction are the first text's; the proof of the inequality is the fourth text's, by its own account as far as it could see from the two texts it read; its first step, that the loss by coincidences is supermodular, is the second text's Proposition U5, which the fourth text proves again (my brief suggested the comparison that it makes, with one sentence that is not true in general)."),
])
# ---- the brackets in the builder (8, offered)
edit('build_V.py',[
("C5 = \" [Added @@NOW@@ UTC, 28 November: since 18:13 UTC on 28 November C5 has a referee, a fresh instance that had not seen the first referee's report; by its report C5 holds as written, with two changes of wording (section 25, \\\"Two corrections to section 24\\\").]\"",
 "C5 = \" [Added @@NOW@@ UTC, 28 November: since 18:13 UTC on 28 November C5 has a referee, a fresh instance that wrote down its verdict before it opened the first referee's report; by its report C5 (a) and (b) hold as written and C5 (c) holds given C2 (c), which it did not referee, with two changes of wording (section 25).]\""),
])
print('first reading applied')
