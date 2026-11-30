"""Section 33: the "Given" lines and the "Whose it is" lines, with every quotation taken by command from the two final
texts.  Q(source, words) asserts that the words stand in the source (white space apart) and gives them back in
quotation marks; a quotation that is not found stops the program.  Writes given.txt and whose.txt.
usage: make_given_whose.py"""
import os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/seventeen/')
def norm(s): return re.sub(r'\s+', ' ', s)
SRC = {}
for k, p in (('T16', 't16/result.final.md'), ('T17', 't17/result.final.md')):
    SRC[k] = norm(open(E + p, encoding='utf-8').read())
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:90]); NQ[0] += 1
    return '"' + w + '"'
given16 = [
"- *The sixteen-element text* (the \"Given\" list of its part 1; the emphasis is the text's). From section 17's third text: "
+ Q('T16', "(F1), (F2), (F3) and the two trivial facts of its §1; Lemma G; Lemma P; β(6) = 11/32, β(8) = 39/128")
+ ". From the first text of section 30 (N1): " + Q('T16', "Lemma T; Lemma 8, items (8.2) to (8.9); Lemma N **with its proof** (written out below as Statement N10⁺); Theorem 1 (at most 96 bad signings of 512 for nine elements); Theorem 3 (at most 344 of 2048 for eleven); Theorem 5 (at most 40 bad signings outside F_0 for ten elements)")
+ ". From the twelve-element text of section 31: " + Q('T16', "Lemmas 7s, 9; (8.11); Lemma N12 with the sentences of its statement on the structures; Theorem A **with the columns of its table**")
+ " " + Q('T16', "and with the counts for III in the proofs of its rows (7,5) and (5,5,2) and with the numbers for a class of five in the first paragraph of its proof; Lemma X with (C), (D) of its proof")
+ ". From the thirteen-element text: " + Q('T16', "Lemma B (|N| ≤ 330 for thirteen elements); Lemma F, (Fa), (Fb), (Fc); Theorem 1 (at most 1260 bad signings of 8192 for thirteen); for what was added after the reports also Lemma A7 and Remark F′ (3), as statements")
+ ". From the fourteen-element text of section 32: " + Q('T16', "Fact Q; Lemma R14; Lemma N14 **with its proof** (written out below as Statement N14⁺); Lemma S6 and Remark 66 **with their proofs** (written out below as Statement 66⁺")
+ ", " + Q('T16', "for Remark N16′ also Remark N14′ with its proof; Lemma 11s; Theorem A14 (at most 614 bad signings outside F_0 for fourteen elements) with the counts for III in the proofs of its rows (9,5) and (7,7)")
+ ". From the fifteen-element text: " + Q('T16', "Proposition B′ (|N| ≤ 1202 for fifteen elements)")
+ ". What that means, in the words of its part 0: the proof rests on " + Q('T16', "statements of the earlier texts as they stand, and in three places their PROOFS (N1's proof of Lemma N, T14's proof of Lemma N14, and T14's proofs of Lemma S6 and Remark 66, written out as Statements N10⁺, N14⁺ and 66⁺")
+ ", and on columns or lines of proofs that the earlier texts already quote; and " + Q('T16', "In the row (6,6,4) only 136 with 4, the 56 pairs and the 1872 are without slack; 8 + 128 = 136 has slack 4 and 18 + 120 = 138 has slack 2.")
+ " So the sixteen-element text stands on five of the six texts of sections 30 to 32 that came before it (its list names nothing of N2, section 30's second text), and on section 17's third.",
]
whose16 = [
"- *The sixteen-element text.* The brief's: " + Q('T16', "The setting, the bounds 15218 and 21474, the multiset with 15218, and the leads") + ". N1's, the twelve-element text's and the fourteen-element text's: " + Q('T16', "The road (Lemma T, then a table by first splits with the kinds of bound for II and III)")
+ "; " + Q('T16', "every kind of product in my rows is in T14's proof of Theorem A14 (I wrote my rows beside its rows)") + "; " + Q('T16', "The row (12,2,2) is T14's row (10,2,2) with fourteen for twelve; its injectivity argument with Fact Q is T14's; new here are the third form 11^a·5^(i_1) and the last case of the injectivity.")
+ " Lemma R16: " + Q('T16', "is T14's Lemma R14 (and Q3's Remark 6.1, T12's Lemma R, T13's Lemma F (Fc)) continued to sixteen elements; what is new in it is that for sixteen elements a second live level of 5 does occur at divisors prime to 3, with one structure")
+ ". Lemma N16: " + Q('T16', "the frame, the two tools and most cases are T14's proof of Lemma N14 read for sixteen elements") + "; its own, " + Q('T16', "As far as I know from the texts I read") + ", among other things the step (d), of which, after RQ's report, "
+ Q('T16', "the statement that the step now reaches, \"if N_5 ≠ ∅ then N_7x = ∅\", is T14's, the bold sentence of its Lemma N14") + " and " + Q('T16', "the two arguments that finish it are the referee's")
+ ". Lemma 13s: " + Q('T16', "is T14's Lemma 11s for thirteen elements, with T13's Lemma F in place of N1's Lemma 3 (b)") + ", its first step " + Q('T16', "T12's second referee's one-line proof of Lemma 9 (a)")
+ ". Lemmas S8 and P86: they " + Q('T16', "follow T14's Lemma S6 (its author's, after N1's Lemma 5) and Remark 66 (T14's third referee's) for a class of eight beside a class of six")
+ ". Lemma E664, after RR's report: " + Q('T16', "The method of Claims 1 and 2 is in T14's Remark D′ (3), the sketch of T14's second referee written out by T14's author")
+ "; " + Q('T16', "The first reduction is T14's row (6,4,4) for the two signings in N of ten elements") + "; " + Q('T16', "holding the 3-split against the structure at 5 goes back to N1's Lemma 4") + "; new, " + Q('T16', "as far as the second referee (in T12, T13, T14, T15; in section 25's text and in apart.md by a search for words only) and I can see")
+ ": " + Q('T16', "the three unions K ∪ D, K′ ∪ D, K ∪ K′ at once, the cases (a) to (d), and using the trade \"|S′| + |N′(B)| ≤ 140\" to close a row")
+ ". The referees'. RQ's: " + Q('T16', "the wording of Lemma N16 (c) with the multiset on Z_49; the two arguments that end the proof of Lemma N16 (d) (N_7x = ∅); Remark N16′ (by T14's Remark N14′) with its table")
+ ". RR's: " + Q('T16', "the wording of Statement 66⁺ and its last clause; Remark E664′ with its multiset; Remark D16′ (1), (2), (3) with its multisets (the half-sentence \"prime to 7 is enough\" is mine); Remark A16′ (2) and the 2288 of the row (12,2,2)")
+ ". RS's: " + Q('T16', "Remark P86′ with its pair on Z_9; Remark 13s′; Remark A16′ (1) with its three multisets and (3)")
+ ". Its search program: " + Q('T16', "is mine; the annealing schedule's shape and the acceptance rule are those of T14's author's `srch.py` as `srchm.py` has them") + ".",
]
given17 = [
"- *The seventeen-element text* (the \"Given\" list of its part 1). From section 17's third text: "
+ Q('T17', "(F1) in both directions, (F2), (F3), the fact that a bad signing of two elements has opposite signs (its §1); Lemma G (§3); Remark 6.1")
+ " and the values β(2), …, β(8). From the first text of section 30 (N1): " + Q('T17', "Lemma T (statement as it stands, for any multiset); Lemma 8, items (8.2) to (8.9)")
+ ", " + Q('T17', "Lemma N (ten elements: |N′| ≤ 2); β(9) = 3/16, β(10) = 73/256, β(11) = 43/256 (N1 and N2, as the brief states them)")
+ ". From the twelve-element text of section 31: " + Q('T17', "(8.11) (eleven elements: |N| ≤ 92); Lemma N12, its first sentence (twelve elements: |N′| ≤ 8); β(12) = 539/2048 (Theorem A)")
+ ". From the thirteen-element text: " + Q('T17', "Lemma A7 (seven elements: |P5| ≤ 6;") + " with its case of equality; " + Q('T17', "Lemma B's last line (thirteen elements: |N| ≤ 330); β(13) = 315/2048 (Theorem 1)")
+ ". From the fourteen-element text of section 32: " + Q('T17', "Lemma N14, its last sentence (fourteen elements: |N′| ≤ 34); β(14) = 2023/8192 (Theorem B14)")
+ ". From the fifteen-element text: " + Q('T17', "Lemma A9 (nine elements: |P5| ≤ 20); Lemma B15, its last sentence (fifteen elements: |N| ≤ 1204; I do not use the 1202 of its Proposition B′); β(15) = 2327/16384 (Theorem 1 there); the two counting tools with their proofs (restated in part 2) and the proofs of its Lemmas D15, E15 and of its Theorem 2 and Proposition 4 (a), which I repeat for seventeen elements, so that nothing rests on a proof that is not written here")
+ ". How these divide, in its words: " + Q('T17', "The numbers (8.9), (8.11), Lemma B's 330, Lemma N14's 34, Lemma B15's 1204 and β(2), …, β(15) are used ONLY in Lemma S17 (the first splits other than (15,1,1)). The main case uses (F1), (F2), (F3), Lemma G, Remark 6.1, (8.2) to (8.8), Lemma N, Lemma N12 (only for the number 932, see (B7)), Lemma A7, Lemma A9.")
+ " So the main case, which carries the largest count, takes from the texts of sections 30 to 32 the items (8.2) to (8.8) of N1's Lemma 8, N1's Lemma N, the twelve-element text's Lemma N12 for one number, the thirteen-element text's Lemma A7 and the fifteen-element text's Lemma A9; the values for nine to fifteen elements enter only the bounds for the other first splits. Two of the statements added after the reports take more, by their own \"Given\" lines: Remark 6 "
+ Q('T17', "T12's Lemma N12 with its clause \"at most 6 unless the first live level of 5 has structure ((4,2,2,2,2); 0)\"")
+ ", and Remark S17′ besides that " + Q('T17', "T14's Lemma N14 with its clause \"|N′(B)| ≤ 30 if N_5 = ∅\"") + ", of the twelve-element text's Lemma N12 also " + Q('T17', "its sentence \"N_5 = ∅ if 5 has no live level, N_7 = ∅ if 7 has none\" with \"no signing outside F_0 is bad at 7^l alone\"") + ", and " + Q('T17', "T14's Statement N12⁺ as it stands") + "; none of the text's other \"Given\" lines names either of the two remarks.",
]
whose17 = [
"- *The seventeen-element text.* The brief's, " + Q('T17', "leads, unchecked there") + ": " + Q('T17', "the question; the multiset and its 17394 with the classes at the six primes")
+ ", " + Q('T17', "the two ends; the road (\"T15's, with what is new at seventeen\"); the five things \"new at seventeen\"")
+ ". My text of section 30's (`apart.md`) " + Q('T17', "(and, by its account, section 25's Theorem 1 (c))") + ", for multisets of its kind: "
+ Q('T17', "17318 for the single primes alone, the 70 of the set (3, 5, 7) and the 6 of the set (3, 5, 11), 17394 as the ceiling of the kind")
+ "; that two such events can be the same signings is there " + Q('T17', "for nineteen elements and as its referee's remark") + ", and that it happens at seventeen " + Q('T17', "is not in the lines that I read")
+ ". The thirteen- and the fifteen-element text's: " + Q('T17', "the whole method of the main case: the split into X, N, Y; the sets N_q and Y_q; \"heavy\"; the two counting tools; the shape of every lemma here and of Theorem 2 with its proof")
+ "; " + Q('T17', "Sentence for sentence with other numbers") + " among others Lemma A11, Lemma D17, Lemma S17 and Proposition 4 (a). Section 17's third text's: "
+ Q('T17', "the second tool is the proof of its Proposition 5; Remark 6.1") + ", and, after RN's report and in its words, "
+ Q('T17', "So the second value 18 of (B13), the 12 at ((3,1^12); 2), the 54 and the 36 at ((3,3,1^9); 2) of (B11), and (B17) with its proof are Proposition 5's, not the author's.")
+ " Section 17's first and second texts' (second-hand: " + Q('T17', "by T15's part 5") + "): " + Q('T17', "at powers of ONE prime the numbers 3432, 924, 70, 20, 2 for seventeen elements are the pattern 2·C(m − q + 1, (m − q + 2)/2) of the first text's Lemma V and Theorem P (a) (which by T15's quotation holds for q ≤ m ≤ 2q − 3, so for 11, 13 and 17 at seventeen elements), and the second text's U_p(m)")
+ "; and, after RO's report, of Lemma C16 " + Q('T17', "the 128 and the 8 at pure powers stand in the second text's table (computed)")
+ ". Its own, " + Q('T17', "as far as I know") + " (" + Q('T17', "I searched only the texts as read in part 4; no network") + "): "
+ Q('T17', "that 17394 bounds ALL multisets of seventeen elements (Theorem 1) and who attains it (Theorem 2), with condition (ix) and the count 17392 without it; Proposition 4 (b), (c); Corollary 5") + " (" + Q('T17', "the like of T15's Corollary 5, which is its second referee's statement for fifteen elements") + ")"
+ "; in Lemma B17 " + Q('T17', "the numbers for seventeen elements at divisors that mix primes: 932/924/762 at 7; at 11 the 70 and the 60 where Proposition 5 gives 78 and 66; at 13 the 20 where it gives 22")
+ " and " + Q('T17', "|N(B)| ≤ 4448 with its case of equality") + "; of Lemma C16 " + Q('T17', "a proof by hand, the structures, and the divisors that mix primes")
+ " and, of its argument at 5, what is " + Q('T17', "new at sixteen: K_0 outside G, |K_0| equal to 6 or 8, and the exclusion of G′ with five or seven elements")
+ "; " + Q('T17', "(E11) and the 6. That the unrefined products of Lemma S17 stay below 17394 in every row, and the table.")
+ " Older credits that it had dropped, restored after RO's report: " + Q('T17', "Lemma D17: (D1) is N1's Lemma T and N2's Lemma 5; (D2) is Lemma P of section 25's first text")
+ "; " + Q('T17', "The form of Proposition 4 (c) is that of T15's and T13's referees") + "; of (E5), in the thirteen-element text's words on N1, " + Q('T17', "its Lemma 4 (for every odd m ≥ 7) is what the heavy case of (E5) says for thirteen elements (Y_5 = ∅), and the parity step is the same") + "; on condition (ix), my text of section 30's referee has " + Q('T17', "the same kind of coincidence at nineteen and at twenty-three elements")
+ ", and " + Q('T17', "nothing there is for seventeen, so by the second referee's report (ix) stays mine")
+ ". The referees': " + Q('T17', "Proposition B17′ and Remark 6 (the first referee's statements and arguments; in Remark 6 the distinction by the class of b_0 is mine); Remark E11′, the statements of Propositions 7 and 8 and the remark on 7 (the second referee's; the written proofs of Propositions 7 and 8 are mine); Remark S17′ and the multisets with 14804, 13748 and II = 10398 (the third referee's;")
+ " of these multisets, by RP's report and second look, " + Q('T17', "the first two are the brief's multiset with its residues modulo 3 laid anew, and the third is T14's fourteen elements with N′ = 34 on Z_455 with three more elements congruent to one of them")
+ ". The author's in them: " + Q('T17', "the writing out, the tests at the end of part 3, the recounts") + ".",
]
open('given.T16.txt', 'w', encoding='utf-8').write('\n'.join(given16) + '\n')
open('whose.T16.txt', 'w', encoding='utf-8').write('\n'.join(whose16) + '\n')
open('given.T17.txt', 'w', encoding='utf-8').write('\n'.join(given17) + '\n')
open('whose.T17.txt', 'w', encoding='utf-8').write('\n'.join(whose17) + '\n')
open('given.txt', 'w', encoding='utf-8').write('\n'.join(given17 + given16) + '\n')
open('whose.txt', 'w', encoding='utf-8').write('\n'.join(whose17 + whose16) + '\n')
print('quotations found in their sources:', NQ[0])
for k, v in (('given T17', given17), ('given T16', given16), ('whose T17', whose17), ('whose T16', whose16)):
    print(k, len(' '.join(v).split()), 'words')
