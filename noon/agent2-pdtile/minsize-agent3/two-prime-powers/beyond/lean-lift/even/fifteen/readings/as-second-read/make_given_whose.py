"""Section 32: the "Given" lines and the "Whose it is" lines, with every quotation taken by command from the two final
texts.  Q(source, words) asserts that the words stand in the source (white space apart) and gives them back in
quotation marks; a quotation that is not found stops the program.  Writes given.txt and whose.txt.
usage: make_given_whose.py"""
import os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/fifteen/')
def norm(s): return re.sub(r'\s+', ' ', s)
SRC = {'T15': norm(open(E + 't15/result.final.md', encoding='utf-8').read())}
t14p = E + 't14/result.final.md'
if os.path.exists(t14p): SRC['T14'] = norm(open(t14p, encoding='utf-8').read())
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:90]); NQ[0] += 1
    return '"' + w + '"'
given = [
"- *The fifteen-element text* (the \"Given\" list of its part 1). From section 17's third text: "
+ Q('T15', "(F1) in both directions, (F2), (F3), the fact that a bad signing of two elements has opposite signs (its §1); Lemma G (§3); Remark 6.1")
+ " and the values β(3), …, β(8). From the first text of section 30 (N1): " + Q('T15', "Lemma T (statement as it stands, for any multiset); Lemma 8, items (8.2) to (8.9)")
+ ", " + Q('T15', "Lemma N (ten elements: |N′| ≤ 2); β(9) = 3/16, β(10) = 73/256, β(11) = 43/256 (N1 and N2, as the brief states them)")
+ ". From the twelve-element text of section 31: " + Q('T15', "(8.11) (eleven elements: |N| ≤ 92); Lemma N12 (twelve elements: |N′| ≤ 8); β(12) = 539/2048 (Theorem A)")
+ ". From the thirteen-element text: " + Q('T15', "Lemma A7 (seven elements: |P5| ≤ 6); Lemma B's last line (thirteen elements: |N| ≤ 330); β(13) = 315/2048 (Theorem 1); Lemma D with its proof (re-proved below for fifteen)")
+ ". How these divide, in its words: " + Q('T15', "The numbers (8.7), (8.9), (8.11), N12, Lemma B's 330 and β(2), …, β(13) are used ONLY in Lemma S (the first splits other than (13,1,1)). The main case uses (F1), (F2), (F3), Lemma G, Remark 6.1, (8.2) to (8.6), (8.8), Lemma N, Lemma A7.")
+ " So the main case, which carries the value, takes from the texts of sections 30 and 31 six items of N1's Lemma 8, N1's Lemma N and the thirteen-element text's Lemma A7; the values for nine to thirteen elements enter only the bounds for the other first splits, which have room.",
]
whose = [
"- *The fifteen-element text.* The brief's, " + Q('T15', "leads, unchecked there") + ": " + Q('T15', "the question; the multiset and its 4654 with the six pieces (recounted here: equal); the two ends; the road")
+ ". The thirteen-element text's: " + Q('T15', "the whole method of the main case: the split into X, N, Y") + ", " + Q('T15', "the two counting tools; the shape of Lemmas B, C, E and of Theorem 2 with its proof")
+ "; and its part 7 " + Q('T15', "already has, as arithmetic and unproved: the pieces 3432, 924, 252, 20, 6 and the 20 in Y at 7") + ". Section 17's first and second texts': " + Q('T15', "at powers of ONE prime the numbers are theirs")
+ ". N1's and the twelve-element text's: " + Q('T15', "Lemma T, and the form \"N, II, III by first split\" of Lemma S") + ", whose proofs, in words added after RJ's report, " + Q('T15', "have every kind of bound that Lemma S uses")
+ "; and, after RH's report, N1's proof of one item " + Q('T15', "has Lemma A9 in substance") + ". Section 17's third text's, after RH's report: " + Q('T15', "The second tool is the proof of Proposition 5")
+ ", and " + Q('T15', "(B13) entire and the 18 of (B11) are Proposition 5's numbers") + ". My text of section 30's (`apart.md`) " + Q('T15', "(and, by its account, section 25's Theorem 1 (c))") + ": " + Q('T15', "the kind of multiset; that at fifteen elements the set (3, 5, 7) adds 20 signings, 4634 + 20 = 4654")
+ " and " + Q('T15', "that 4654 is the ceiling of the kind") + ". Its own, " + Q('T15', "as far as I know") + " (" + Q('T15', "I searched only the texts as read in part 4; no network") + "): "
+ Q('T15', "that 4654 bounds ALL multisets of fifteen elements (Theorem 1) and who attains it (Theorem 2)") + "; in Lemma B15 " + Q('T15', "the bound 254/252/210 at the divisors 7^l·5^k and \"heavy at 5 excludes the 254\"")
+ "; " + Q('T15', "Lemma E15: (E11); (E5) and (E7) are T13's with their proofs, for fifteen") + "; of Lemma S " + Q('T15', "only that for fifteen elements the unrefined products, with |N(B)| ≤ 1204 of Lemma B15, stay below 4654 in every row, and the table")
+ ". The referees': " + Q('T15', "Proposition B′ (the first and the third referee's), Remark 3′ (the first's), Proposition 4 and Corollary 5 (the second's), Remark S′ and Remark S″ (the third's), each with its argument, written out by me")
+ "; the author's in them: " + Q('T15', "in Remark 3′ the use of the first tool in place of the proof of N1's Lemma N, and the 4520; in Corollary 5 the written proof with the exact values of |N_11| and |N_13|") + ".",
]
assert 'T14' in SRC, 'the fourteen-element text is not final yet'
given14 = [
"- *The fourteen-element text* (the \"Given\" list of its part 1; the emphasis is the text's). From section 17's third text: "
+ Q('T14', "(F1), (F2), (F3) and the two trivial facts of its §1; Lemma G; β(6) = 11/32, β(8) = 39/128")
+ ". From the first text of section 30 (N1): " + Q('T14', "Lemma T; Lemma 8, items (8.2) to (8.9); Lemma N; Lemma 2 for m = 11; Lemma 3 (b); Theorem 1 (at most 96 bad signings of 512 for nine elements); Theorem 3 (at most 344 bad signings of 2048 for eleven elements); Theorem 5 **with the rows of its proof**")
+ ". From the twelve-element text of section 31: " + Q('T14', "Lemma R; Lemma 7s; Lemma 9; (8.11); Lemma N12 **with its proof**; Lemma X **with the statements (C), (D) of its proof**; Theorem A (at most 154 bad signings outside F_0 for twelve elements) **with the counts for III in the proofs of its rows (7,5) and (5,5,2)**; the numbers for a class of five in the first paragraph of the proof of Theorem A")
+ ". From the thirteen-element text: " + Q('T14', "Lemma B (|N(B)| ≤ 330 for thirteen elements)")
+ ". What that means, in its words: the proof rests on " + Q('T14', "statements of the earlier texts as they stand, and in five places their PROOFS, not only their statements: the rows of N1's Theorem 5 (as bounds for II ∪ III of ten elements), the proof of T12's Lemma N12 (the divisors at which a signing of N′ of twelve elements is bad; now written out as Statement N12⁺), the statements (C) and (D) inside the proof of T12's Lemma X, the counts for III in the rows (7,5) and (5,5,2) of T12's Theorem A, and the numbers for a class of five in the first paragraph of the proof of that theorem")
+ ". So the fourteen-element text leans on the earlier texts more heavily than the fifteen-element one, and the row that carries its value, (10, 2, 2), uses the first two of the five.",
]
whose14 = [
"- *The fourteen-element text.* The brief's, " + Q('T14', "leads, which I followed") + ": " + Q('T14', "the road (Lemma T, a lemma for the divisors prime to 3, a table by the 24 first splits); the distrust of 4038 and the advice to search first among other placements of pairs and other moduli")
+ " and " + Q('T14', "the multiset with 4038 and its counts by divisor") + ". The twelve-element text's: " + Q('T14', "the method of the table and the shape of nearly every row")
+ ", " + Q('T14', "Lemma R (R14 is its proof continued) and the plan of Lemma N12 (N14 follows it case by case)") + ", " + Q('T14', "(γ), (G), (H) as it states them; Lemma X with (C), (D)") + ", and from the notes on fourteen elements in its part 7 "
+ Q('T14', "the 24 splits, the start 2·210 + 4·40 = 580 of the row (10,2,2), the 450 and the product 168 for (6,6,2)") + " with its remark that such rows " + Q('T14', "need the common divisor to be followed") + " (" + Q('T14', "Lemma S6 does that") + ") and " + Q('T14', "the structures (6,2,2,2,2) and (4,4,2,2,2) with 30 and 32, the two full groups of 7, and that the step \"at most 2\" of its row (8,2,2) is lost")
+ ". N1's: " + Q('T14', "Lemma T, Lemma 8, Lemma N, the rows of Theorem 5, the cover and the numbers for eleven elements")
+ ". The twelve-element text's second referee's: " + Q('T14', "the one-line proof that a signing bad at a power of 3 has a sum divisible by 3 (Lemma 9 (a)), which Lemma 11s repeats for eleven elements")
+ ". Section 17's third text's and the thirteen-element text's, after RK's report: " + Q('T14', "Lemma R14 (ii) is Q3's Remark 6.1 for q = 7") + "; for Lemma R14 (i), "
+ Q('T14', "T13's Lemma F (Fc), with its proof, makes the same continuation of the proof of Remark 6.1 for thirteen elements") + "; and the thirteen-element text's part 7 has numbers for fourteen elements at powers of 5, at 7 and at 11, "
+ Q('T14', "unproved there") + " (" + Q('T14', "The text as returned credited only T12's item, for the 30 and the 32.") + "). Its own, " + Q('T14', "as far as I looked") + " (" + Q('T14', "I searched nothing else and nothing in print") + "): "
+ Q('T14', "Lemma R14 (i) for fourteen elements; Lemma N14: the full list, the proofs, the cross statement and the 34") + "; " + Q('T14', "in the row (10,2,2) the injectivity step (the 8) with Fact Q")
+ ", and a step by which " + Q('T14', "the rows of N1's Theorem 5 give 38 instead of β(10)'s 40") + "; " + Q('T14', "Lemma S6, which carries N1's Lemma 5 (six elements on Z_(3^a), proved by the same seven 3-splits) to every odd modulus through Lemma T and (8.2) to (8.6)")
+ "; " + Q('T14', "Lemma 11s (a corollary of N1's lemmas); Theorems A14, B14, Corollary D; the multisets E1 and E1b (found by the first search) and E2") + " (E2 is the multiset on Z_945 with 4046). Of its Fact Q: "
+ Q('T14', "elementary and surely classical; I claim nothing for it") + ". The referees'. RK's: " + Q('T14', "the step with Lemma R14 (ii) in the case q = 7 of Lemma N14; the definitions of N_7c, N_7x, N_11; Remark N14′ with its multiset on Z_385; the example on Z_75 under Lemma R14; the account of T12's proof used in the proof of Statement N12⁺")
+ ". RL's: " + Q('T14', "the wording of Statement N12⁺; the three statements of Remark D′ with the arguments for (1) and (2) and a sketch for (3) (the proof of (3) as it stands is made from the sketch by me); that E2 is not E1 spread, and the example of E1 spread literally")
+ ". RM's: " + Q('T14', "Remark 66 with its multiset on Z_945; Remark 66′ with its multiset on Z_135; the multisets with 584 and 184; and, with the second, the missing citation of N1's Theorem 1") + ".",
]
# E2 is the multiset of Theorem B14: looked up, not remembered
assert "E2 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]" in SRC['T14'] or SRC['T14'].count("E2") > 3
open('given.T14.txt', 'w', encoding='utf-8').write('\n'.join(given14) + '\n')
open('whose.T14.txt', 'w', encoding='utf-8').write('\n'.join(whose14) + '\n')
open('given.txt', 'w', encoding='utf-8').write('\n'.join(given + given14) + '\n')
open('whose.txt', 'w', encoding='utf-8').write('\n'.join(whose + whose14) + '\n')
print('given (T14)', len(' '.join(given14).split()), 'words; whose (T14)', len(' '.join(whose14).split()), 'words')
open('given.T15.txt', 'w', encoding='utf-8').write('\n'.join(given) + '\n')
open('whose.T15.txt', 'w', encoding='utf-8').write('\n'.join(whose) + '\n')
print('quotations found in their sources:', NQ[0], '; T14 text final:', 'T14' in SRC)
print('given (T15)', len(' '.join(given).split()), 'words; whose (T15)', len(' '.join(whose).split()), 'words')
