"""Round U: the changes after the reader's first report (report-reader.md): its eighteen required ones in its words, and
its offered ones.  Places marked MINE are not in its words and go back to it."""
import os
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
def save(p,s): open(H(p),'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
def between(s,start,end,new):
    assert s.count(start)==1,(s.count(start),start[:60]); i=s.index(start); j=s.index(end,i)
    return s[:i]+new+s[j+len(end):]
SEC='~/pq2/rule-drafts/kodd2-section.draft.md'
s=load(SEC)
# 16a, 15, 19 (afternoon)
s=rep(s,"All of that room was in the moduli that are not squarefree.","By a remark of that text's referee B, then refereed by nobody, all of that room but 3.6·10^(−8) was in the moduli that are not squarefree.")
s=rep(s,"were asked in the late afternoon of 28 November whether K_odd can be pinned down. Together they leave 3.63·10^(−8).**","were asked in the afternoon of 28 November whether K_odd is the supremum of that family. Together they leave less than 3.63·10^(−8): that is the length of the printed interval; from the family's supremum to the bound it is 3.62·10^(−8).**")
# 7 theorem
s=rep(s,"so **0.6608872609 < K_odd ≤ 0.6608872972**, and the limit of β(m)·√m along odd m lies between 0.5273117 and 0.5273118.","so **0.6608872609 < K_odd ≤ 0.6608872972**, and by Theorem L of section 20 the limit of β(m)·√m along odd m lies between 0.5273117 and 0.5273118.")
# 19 Theorem A's equality case
s=rep(s,"with equality exactly when p has one element in each nonzero class at its first live level (the family's structure),","with equality exactly when, for some j, every element is divisible by p^j and each class t·p^j modulo p^(j+1), p ∤ t, holds exactly one element (the family's structure at p, the \"single structure\"),")
# 6 Road A corollaries
s=between(s,"Its Corollary D: on every modulus whose primes are 3, 5, 7","at each of the primes 5 to 23.",
 "Its Corollary D, given section 23's Theorem 2 and Proposition B as in the theorem above: on every modulus whose primes are 3, 5, 7 (and divisible by 105) the largest K_other is exactly 337/512, and with 11 added exactly 86549/131072; its Corollary E, given the same: a decoration with K_other above the family's value for the ten primes is, after the division by 3, of the binding shape and has the family's structure at each of the primes 5 to 23.")
# 10 Road B
s=rep(s,"**Road B (`kodd2/b/result.md`): the same for two primes by another argument, and a sharper lemma.**","**Road B (`kodd2/b/result.md`): the patterns with two primes by another argument, and a sharper lemma.**")
s=rep(s,"Alone, without road A, this gives K_odd ≤ 0.661417.","Alone, without road A, and given section 23's text (its parts of the primes, with Lemma Q and Lemma U, and its Theorem 2), this gives K_odd ≤ 0.661417.")
s=rep(s,"attained for every pair p < q; with any number of cells at most f_p·f_q/4)","attained for every pair p < q; and its Corollary Y⁺: with any number of cells at most f_p·f_q/4)")
s=rep(s,"Roads A and B meet on the patterns with two primes and prove there the same thing by different means; road A's Theorem B does not use road B.",
 "Roads A and B meet on the patterns with two primes and a rank 2 or more: each shows that these add nothing to the bound, by a different argument and with a different payer (road B: the pattern p·q at half weight, with no use of the parts of the primes; road A: what the part of the prime falls short of f_p), so the two statements are not one statement; road A's Theorem B does not use road B.")
# 6 Road C; 14 search
s=between(s,"(C3, C4) On squarefree moduli the supremum of K_other lies between c* and SQ,","it does not say that the decoration is the family).",
 "(C3, C4) Given section 23's Theorem 2 for the shapes other than the binding one (which this text's author did not check) or, in its place, C5 below (refereed by nobody): on squarefree moduli the supremum of K_other lies between c* and SQ, and a decoration with K_other ≥ c* is of the binding shape, its modulus is divisible by every prime from 3 to 23, and it has exactly one element in each nonzero class modulo each prime from 5 to 23 (a statement about residues; it does not say that the decoration is the family).")
s=rep(s,"on Z_75 and Z_147 with caps of 36 and 54 elements by a count that lists no signings.","on Z_75 and Z_147 it ran with caps of 36 and 54 elements by a count that lists no signings (the outputs record no sizes reached; the largest decorations that they name have 22 and 44 elements), and by the text's own account it \"says little beyond Z_75 and Z_147\".")
# 16b, 6 what is left
s=rep(s,"Nobody attempted either.","Neither is proved, and no text has a proof of either written out; road A's text has a remark, in its words \"NOT proved and NOT tested\", on how the coincidences might be forced, and road C's says what a proof on squarefree moduli would need.")
s=rep(s,"by roads A and C a decoration that beats the family must have the family's structure at every prime from 5 to 23.","given section 23's Theorem 2, by road A's Corollary E a decoration that beats the family must be of the binding shape and have the family's structure at every prime from 5 to 23 (road C's C4 has this for the residues, on squarefree moduli).")
# 9 whose it is
s=between(s,"**Whose it is.** The question, the three roads,","the bound for each squarefree modulus and the rigidity statement.",
 "**Whose it is.** The question, the three roads, the targets (the bound 0.6609; the squarefree bound for every modulus; the exact value), the question about equality in Theorem A, a description of the family by flat primes (\"as I work it out (check it)\": K_other as the expected number of different signed sums over the odd-sized sets of flat primes) and the split of SQ − c* (\"In my expansion\"; its numbers are the texts') are my brief's. The squarefree number is section 23's referee B's remark, as is that it equals the family's value for the primes up to 5, 7 and 11 on squarefree moduli; the inequality of Theorem A with the three-case sketch that H can go is its referee A's (my brief repeats the inequality), and so is the remark that the equality of Lemma Y seems unattainable for primes from 5 on, which road B's Lemma Y⁺ proves; all are in section 23's text as remarks that it did not claim. Lemma 1 is, in road A's own corrected credit, (K1) as the night text states it (\"P(A_c = 0) = 0 if R = 1\": a cell with one element is never flat), which the night text gives as a consequence of the text before it (section 17's second text; road A's author read no line of it and referee A1 did not open it), with section 21's first text's condition for a value, written through section 21's second text's slicing lemma; for p = 3 it is section 23's remark after its Lemma T; its use for the trade-off is road A's. The proofs are the three instances': road A's Lemma 3, its proof of Theorem A with the answer to the question of equality, its proof of Theorem B with its bookkeeping (the conclusion is my brief's), Corollary D for every modulus with those primes and Corollary E (its sharper form is referee A2's), \"as far as I can see from the texts I read\" in the author's words; road B's Lemma Y⁺ (the graph, its count and the parity steps are section 21's second text's and section 23's; that the bound is attained for every pair is its referee's remark, the count the author's), its form with two cells, Lemma J and Theorem P; road C's formula (half the expected number of subset sums of the flat primes), its monotonicity, tail and enclosure (the digits with the primes up to 73 came first from its referee), the bound for each squarefree modulus and the rigidity statement.")
# 7, 8 what it rests on
s=rep(s,"Theorem 2 for the other seven shapes, Proposition B; and through it sections 21's three texts","Theorem 2 for the other seven shapes, Proposition B; and, for the limit, section 20's Theorem L, of which road A's author read the statement only; and through it sections 21's three texts")
s=between(s,"**Five of section 23's eight shapes still rest on the third text's Theorem 1 and its quoted 309/8192,","(0.0053 below the old).",
 "**Five of section 23's eight shapes still rest on the third text's Theorem 1, and the room there has shrunk**: by referee A2's report three of them, (OO), (E0), (EE), use its K_other ≤ 1/2 on powers of 3, and two, (M0), (M2), its K_same < 7/6, which rests on the quoted 309/8192; the nearest, (OO), is 0.0043 below the new bound (0.0053 below the old), and (M0) 0.0242. (For Corollary D the room over the same shape is 0.0016.)")
# 12 A1 counts; 19, 20 (MINE: the two sentences added from finding 20)
s=rep(s,"Tested with a count of its own on 2,672,619 decorations with a marked pair (exhaustive on small moduli up to units, shaped random ones up to 27 elements) and on 3,181 built decorations of 19 to 60 elements on moduli prime to 3 in the case of Lemma 3 that the author could not reach; largest part of a prime under Lemma 3's hypothesis 0.320·f_p, on moduli prime to 3 0.191·f_p, against 0.571·f_p.",
 "Tested with a count of its own on 2,672,619 decorations with a marked pair (1,186,235 exhaustive on small moduli, in part up to units; 131,813 shaped random ones up to 27 elements; 1,350,535 around the family's structure, from 44,041 generated decorations \"not necessarily distinct\", each with every marked pair; 4,036 of two further kinds) and on 3,181 built decorations of 19 to 60 elements on moduli prime to 3 in the case of Lemma 3 that the author could not reach (for these the hypothesis is certified by one signing each, and the part of the prime is computed from the residues modulo its powers; they are not counts at every divisor); largest part of a prime under Lemma 3's hypothesis 0.320·f_p (the author's maximum, met again on Z_75), on moduli prime to 3 0.191·f_p, against 0.571·f_p. Its verdict on Theorem A is given section 23's bound for the composite divisors.")
s=rep(s,"It did not check Theorem B's sum over patterns, the corollaries, or section 23's bounds for composite divisors.","It did not check Theorem B's sum over patterns, Corollaries D and E, or section 23's bounds for composite divisors; it did not run the author's programs; none of its moduli has three primes from 5 on.")
# 12 A2 counts; 3 A2's reading
s=rep(s,"245,117 whole decorations of the binding shape on eight moduli that are not squarefree (Z_75 to Z_5775; repetitions possible along climbs), none above the bound, 323 of them with a divisor of rank 2 or more that carries a value, the nearest of these 0.0196 below the bound of Theorem B.",
 "245,117 whole decorations of the binding shape on eight moduli that are not squarefree (Z_75 to Z_5775; \"Repetitions are possible along climbs.\"; \"For all but 753 of them every term of Theorem B was computed from D° and D*.\"), none above the bound, 323 of them with a divisor with two primes or more that carries a value and has a prime at rank 2 or more (which patterns occurred it did not tabulate), the nearest of these 0.0196 below the bound of Theorem B.")
s=rep(s,"Lemmas 1 to 3 and Theorem A it read once and did not referee; it did not recheck section 23's Theorem 2.",
 "Of Lemmas 1 to 3 and Theorem A, which were the other referee's, it redid by hand Lemma 1's proof and the steps of Lemma 3 and saw no gap (\"That is one reading, not a refereeing\"); by its second report it redid nothing of Lemma 2 or Theorem A; it did not recheck section 23's Theorem 2, and it read of the author's programs only the head of one.")
# 13 road B's referee
s=rep(s,"\"I found no gap, no wrong step, no wrong constant and no counterexample.\" Four changes required, none to a statement or a constant.",
 "\"I found no gap, no wrong step, no wrong constant and no counterexample.\" Four changes required, \"to wording, one digit and one credit\" (the wording is in Lemma J's statement); in its words, \"none touches a statement, a proof step or a constant\".")
s=rep(s,"largest sum of Theorem P met (3/8)·f_p·f_q against the 1/2 proved.",
 "largest sum of Theorem P met (3/8)·f_p·f_q against the 1/2 proved, and that with no value possible at a deeper divisor; where a deeper divisor had a positive term (709 decorations, the case that is new) the largest was 1001/8192, about 0.122, against the 0.3844 proved, so that, in its words, \"these runs confirm the pieces, not the constants\".")
s=rep(s,"It did not referee section 23's Lemma X, Proposition S's prime parts, Lemma Q or Lemma U, on which Theorem P and the constant 0.661417 stand as section 23 has them.",
 "It did not referee what Theorem P is given (section 23's facts (α) and (β) with Lemma X, Lemma C for D° and D*, (T5), (T6)), nor Proposition S's prime parts with Lemma Q and Lemma U, on which the constant 0.661417 stands as section 23 has them; by the text's corrected \"What is used\", Theorem P itself does not use Lemma Q or Lemma U. It tested no decoration of more than 34 elements.")
# 14 road C's referee; 19 (counts over every signing)
s=rep(s,"Six changes required; one sentence about the digits of c* was wrong as written (the author's text had \"…332246… or …247…\", against its own enclosure) and is corrected.",
 "Six changes required; in its words, \"One sentence about the digits of c* is wrong as written (it appears twice), credits are missing, and two sentences overstate\" (the author's text had \"…332246… or …247…\", though its own enclosure's lower end begins …332245908). All six are made.")
s=rep(s,"It counted four members of the family by listing every signing, among them the 28 elements for 3, 5, 11, 13, which have a coincidence, and found the formula's values.",
 "It counted four members of the family over every signing (the largest by matching the two halves of the signs), among them the 28 elements for 3, 5, 11, 13, which have a coincidence, and found the formula's values.")
s=rep(s,"At a second look it passed the text with two replacements. Its own argument (C5)",
 "It did not check section 23's Theorem 2 for the seven other shapes (statement only), did not read the author's programs but for one size cap, and did not repeat the search's runs; no test of its own reached a positive term at three primes outside the family, or equality in Lemma Y at two primes from 5 on. At a second look it passed the text with two replacements. Its own argument (C5)")
# 1, 4, 5 what no referee did; 19 (26 elements)
s=between(s,"- What no referee did: none refereed section 23's text","had one referee's line-by-line reading.",
 "- What no referee did: none refereed section 23's text or sections 21's texts again; the new case of Lemma 3 through a composite divisor was counted on built decorations, not on whole decorations of the binding shape (referee A2: \"it needs 26 elements\"); the prime 11 was tested on moduli that are not squarefree at its first power only (on 5²·11 and 7²·11 by referee A1 and by road B's referee, on 3·5²·7·11 by referee A2) and never as the prime of the new case of Lemma 3 (referee A1: \"no p ≥ 11 as the prime of the new case of Lemma 3\"), and by the moduli written out in the four reports no prime above 11 was tested on such a modulus; Theorem B was nowhere met near its bound where a prime has rank 2 or more (referee A2's limit: \"Theorem B near its constant with R nonempty\"; the nearest such decoration was 0.0196 below it); road A's two referees had different parts, so that every part of its text had one referee's line-by-line reading and none had two (referee A1: \"Each half of this text had one referee\"); Lemma 3, which in its author's words \"carries everything that is new\", was read line by line by referee A1, and referee A2 redid its steps once by hand (\"one reading, not a refereeing\"); Lemma 2 and Theorem A had no reading by referee A2, and Corollaries D and E none by referee A1.")
# 11 in print
s=rep(s,"both of which the search read from scans; the line is the search's and nobody has checked it but me.",
 "both of which the search read from scans (\"FOLLOWS in one line\" is its judgement; its formulas in quotations are reassembled from the scans); the two lines (one from each theorem) are the search's, which lists them among its unchecked reasoning; I have checked the one from Conway and Jones's theorem as the search quotes it, and nobody else has checked either. Who had the fact first the search does not settle.")
s=rep(s,"Nearest to Lemma Y⁺, by its report: Christie, Dykema and Klep,","Nearest to Lemma Y⁺ (\"CLOSE\" in its report): Christie, Dykema and Klep,")
s=rep(s,"by the search's own arithmetic the least odd weight of the mixed sums of its Theorem 3.2 is the exponent of Lemma Y⁺ plus 2;","by the search's own reading and arithmetic, checked by nobody (it lists the formula as unchecked: an enumeration only), the least odd weight of the mixed sums of its Theorem 3.2 is the exponent of Lemma Y⁺ plus 2;")
s=rep(s,"A sentence of my own in the search's brief, a \"more general\" form of Lemma 1, was false as I worded it","A sentence of my own in the search's brief, a parenthesis beginning \"More generally\" after Lemma 1, was false as I worded it")
s=rep(s,"The search read no paper whole, and de Bruijn's, Rédei's, Schoenberg's, Mann's and Steinberger's papers it did not reach.",
 "The search read no paper whole. It did not reach de Bruijn's paper of 1953, Rédei's papers, Schoenberg's note of 1964, Steinberger's paper of 2008, the body of Mann's paper of 1965 or the journal version of Lam and Leung's paper; four further items it knows only through the search tool's summaries; it did not try Google Scholar, MathSciNet, zbMATH, OpenAlex, Semantic Scholar, inverse symbolic calculators or books. Of its queries in the OEIS, the arXiv listing and the two sites it says that they \"are strict keyword or digit matches; their empty answers mean little\". No search was made for Lemma 3, Theorems A and B, Theorem P or Lemma J.")
# 20 not done; 19 what it changes
s=rep(s,"C5 has no referee; the last replacements in the three texts are unread by their referees as made.","C5 has no referee; the last replacements in the three texts are unread by their referees as made; road B's text, as it stands, still calls road A's \"NOT yet refereed\", which was so when its sentence was written; on Z_2145, the smallest modulus where the family has a coincidence, the family is not shown best (road C's text).")
s=rep(s,"Section 23's remark of referee A (that H looks removable) is proved (road A's Theorem A), and its remark of referee B (the squarefree bound) is proved for squarefree moduli (road C's C2) and for every modulus (road A's Theorem B).",
 "The remark of referee A in section 23's text (that H looks removable) is proved (road A's Theorem A), and the remark of referee B there (the squarefree bound) is proved for squarefree moduli (road C's C2) and for every modulus (road A's Theorem B).")
save(SEC,s)

# second-a.txt: 2, 3, 7, 19
s=load('second-a.txt')
s=rep(s,"passed the text as changed with four replacements, to credits","passed the text as changed with four replacements each, to credits")
s=rep(s,"they are made word for word and unread as made.","they are made word for word but for one clause (referee A1's first replacement said of section 17's second text \"which neither I nor referee A1 opened\", which was not true of the author, who had searched it by command for two strings and read no line of it; the author put that in its place and says so), and are unread as made.")
s=between(s,"and for the other half the other referee's verdict with one reading of its own","of its reading of the other half).",
 "and for the other half the other referee's verdict with a partial reading of its own: referee A2 redid by hand Lemma 1's proof and the steps of Lemma 3 (\"one reading, not a refereeing\", in its words; not Lemma 2 or Theorem A); referee A1 checked one step of Theorem B, the algebra of its display, the enclosure of SQ and Corollary C's own short argument, and has the rest of Theorem B from the other's report (\"read but not redone by me\"); referee A1 says of its reading of the other half what referee A2 says of its own.")
s=rep(s,"and Proposition B; section 21's first text's Lemma C and Lemma E°; and the night text's (T5) and (T6).","and Proposition B with section 21's second text's Proposition P; section 21's first text's Lemma C and Lemma E°; the night text's (T5) and (T6); and section 20's Theorem L (referee A1: \"Theorem L, for the last sentence\").")
save('second-a.txt',s)

# front rows: 17 (the folder is made by install.sh), 19
s=load('front-rows.txt')
s=rep(s,"| In the late afternoon of 28 November: can K_odd be pinned down?","| In the afternoon of 28 November: is K_odd the supremum of the family?")
s=rep(s,"By its report the lemma on a class with one element follows","By its report the lemma on a class other than that of 0 with one element follows")
save('front-rows.txt',s)

# the clock bracket: 11e, 19
s=load('clock-addition.txt')
s=rep(s,"the small room that is left comes from a few chance equalities among the primes (3 + 13 = 5 + 11 is the first)","the small room that is left comes from chance equalities between sums of primes (3 + 13 = 5 + 11 is the first, and gives most of it)")
s=rep(s,"so that each part was gone through line by line by one of them.","so that each part was gone through line by line by one of them and not by both.")
s=rep(s,"A search on the web found that one lemma of the main text is not new (it follows in a line from a theorem of 1976), and did not find the rest, which does not show that it is not in print.",
 "A search on the web for four of the statements found, by its report, that one lemma of the main text is not new (it follows in a line from a theorem of 1976), and did not find the other three, which does not show that they are not in print; the other lemmas were not searched for.")
save('clock-addition.txt',s)

# the page of statements: 3, 9, 11a, 11d, 19
s=load('apply_signs_U.py')
s=rep(s,"and each has only one reading of the other's half.","and of the other's half each has a partial reading only (one redid by hand the proof of the first lemma and the steps of the trade-off lemma; the other checked one step of the sum over the patterns and the algebra of its display).")
s=rep(s,"the question, the roads, the targets and the description of the family by flat primes and subset sums are my brief's;","the question, the roads, the targets and the description of the family by flat primes and their signed sums are my brief's (the formula through subset sums is the third text's);")
s=rep(s,"the lemma on a class with one element is, in another form, in section 18's first text, which has it from section 17's second, and it follows from what is in print (see \\\"What is in print\\\");",
 "the lemma on a class with one element is, in another form, in section 18's first text, which by its own words has it from section 17's second (a text that nobody in this round read: the author searched it by command for two strings and found neither), and it follows from what is in print (see \\\"What is in print\\\");")
s=rep(s,"that a class with exactly one element forbids every value at a deeper level follows,","that a class other than that of 0 with exactly one element forbids every value at a deeper level follows,")
s=rep(s,"both of which the search read from scans; the line is the search's, and I have checked it.","both of which the search read from scans; the line is the search's; I have checked it from the theorem as the search quotes it, and nobody else has.")
s=rep(s,"whose referee counted four members of the family by listing every signing).]","whose referee counted four members of the family over every signing).]")
save('apply_signs_U.py',s)

# the builder: 19 (the 16:24 sentence; the bracket of section 21)
s=load('build_U.py')
s=rep(s,"are byte for byte those of `root-lean/`, and its dated note is in `lean-tiling/README.md`.]\"","are byte for byte those of `root-lean/`, and its dated note is in `lean-tiling/README.md`, with one row added to its table of files.]\"")
s=rep(s,"s = rep(s, STALE, STALE + NOON)\nk = s.index","s = rep(s, STALE, STALE + NOON)\na = \"(the upper end from the nine-place bound 0.661842562).]\"\nif s.count(a) == 1: s = s.replace(a, a + \" [Added @@NOW@@ UTC, 28 November: section 24 has 0.6608872609 < K_odd ≤ 0.6608872972.]\")\nelse: raise SystemExit(('the bracket of section 21', s.count(a)))\nk = s.index")
save('build_U.py',s)
s=load('apply_signs_U.py')
s=rep(s,"are byte for byte those of `root-lean/`, and its dated note is in `lean-tiling/README.md`.]\")","are byte for byte those of `root-lean/`, and its dated note is in `lean-tiling/README.md`, with one row added to its table of files.]\")")
save('apply_signs_U.py',s)
print('made')
