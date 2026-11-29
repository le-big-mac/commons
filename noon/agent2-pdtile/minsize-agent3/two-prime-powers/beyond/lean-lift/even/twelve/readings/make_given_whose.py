"""Round 31: the "Given" lines and the "Whose it is" lines of section 31, with every quotation taken by command from
the two final texts.  Q(source, words) asserts that the words stand in the source (white space apart) and gives them
back in quotation marks; a quotation that is not found stops the program.  Writes given.txt and whose.txt.
usage: make_given_whose.py [T12-TEXT]   (default: the text result.final.md of t12/, else result.md)"""
import os, re, sys
E = os.path.expanduser('~/lean/lift-check/even/twelve/')
def norm(s): return re.sub(r'\s+', ' ', s)
t12p = sys.argv[1] if len(sys.argv) > 1 else (E + 't12/result.final.md' if os.path.exists(E + 't12/result.final.md') else E + 't12/result.md')
SRC = {'T13': norm(open(E + 't13/result.final.md', encoding='utf-8').read()), 'T12': norm(open(t12p, encoding='utf-8').read())}
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:90]); NQ[0] += 1
    return '"' + w + '"'
given = [
"- *The thirteen-element text* (the \"Given\" paragraph of its part 1). From section 17's third text: "
+ Q('T13', "(F1), (F2), (F3) (its §1); Lemma P, Lemma G, Proposition 5 with its proof") + " (two places of that proof are named), "
+ Q('T13', "Theorem 6's exact values β(3), …, β(8) = 1/4, 3/8, 1/4, 11/32, 7/32, 39/128 (§4); Remark 3.2 (§2); Remark 6.1 with its proof and its bounds 25/128, 83/256, 235/1024, 615/2048 for nine to twelve elements (§6); the values E3(1), …, E3(12) (§2)")
+ ". From the first text of section 30: its Lemma 1, of which only the first sentence is used, and that, by its parts 0 and 4, " + Q('T13', "only for the 3-splits other than (11,1,1)")
+ "; of its Lemma 8 the items (8.2), (8.3), (8.4), (8.5), (8.6) and (8.8), which are statements on two, three, four, five, six and eight elements at divisors prime to 3; and "
+ Q('T13', "fact (β) in the proof of its Theorem 5 (a bad signing of five elements has signs adding up to ±3 or all five equal)") + ". "
+ Q('T13', "Nothing else: not Lemma 4, not Lemma 7, not (8.7), (8.9), not Lemma N, not Theorems 1 to 5 of the first text, nothing of the second text of this morning, nothing of section 25, nothing of `apart.md` except the example.")
+ " The added Remark F′ " + Q('T13', "also uses the third text's Proposition 3 as a statement") + ", with " + Q('T13', "its Remark 3.2 and its Remark 3.3")
+ ". Which numbers for fewer elements, by its part 0: " + Q('T13', "β(3), …, β(8) and the bounds 25/128 and 83/256 for nine and ten elements of the third text's Remark 6.1 (and its bounds for eleven and twelve only as \"at most 1/2\"). **The values β(9), β(10), β(11) of this morning are not used,**")
+ " So, by the \"Given\" lines of its Lemmas A7 to E, the main case, the split (11, 1, 1), takes from section 30's first text the six items of Lemma 8. Theorem 2 and the value itself also need the bound for the other splits, and so that text's Lemma 1 and fact (β).",
"- *The twelve-element text* (the \"Given\" paragraph of its part 1). From section 17's third text: "
+ Q('T12', "(F1) the slice criterion, (F2) the step-down, (F3) the count of live levels, and the two facts \"a single element has no bad signing\", \"a bad signing of two elements has opposite signs\" (its §1); Proposition 3 with the values E3(5) = 3/16, E3(7) = 5/32 and Remarks 3.2, 3.3 (§2); Lemma P, Lemma G, Proposition 5 with the terms 3/64 and 1/64 of BB(7) (§3, §4); Remark 6.1 with its proof (§6); β(6) = 11/32, β(8) = 39/128 (§4).")
+ " From the first text of section 30: "
+ Q('T12', "Lemma T; Lemma 8, items (8.2) to (8.9); Lemma N (ten elements: N′ has at most 2 signings); Lemma 2 and Lemma 3 (a), (b); Theorem 1 (β(9) = 3/16: at most 96 bad signings of 512); Theorem 5 (β(10) = 73/256: at most 292 of 1024); fact (γ) in the proof of Theorem 5")
+ ", " + Q('T12', "and, for Remark B′ (and through it for the \"only if\" of Theorem C), the list of cases in the proof of Lemma N. Nothing else.")
+ " So, unlike the thirteen-element text, it stands on two of the values of section 30, β(9) and β(10), and on that text's Lemma N. Of what it uses with no room, its part 0 says: "
+ Q('T12', "With no slack are used, in the row (8,2,2): β(8) = 39/128 and \"N′ of ten elements has at most 2 signings\".") + " Its part 6, of the \"Given\" statements themselves: " + Q('T12', "I checked none of them line by line") + "; its part 4 says what it read of each (of the two used with no room: β(8), " + Q('T12', "proofs read once, not checked line by line") + "; section 30's Lemma N among the " + Q('T12', "proofs read with care") + ", and " + Q('T12', "N′ of ten elements is not recounted by me") + ").",
"- *The shares on every Z_n*: the two values and Corollary U of section 16 (on paper, refereed there; without its subtracted term also in Lean).",
"- *Under both texts*: the first text of section 30 is itself given section 17's third text (section 30's own \"Given\"), and its last replacements were read as made by neither of its own referees (section 30); RF and RG of this round read their differences (below).",
]
whose = [
"- *The thirteen-element text.* The brief's, " + Q('T13', "leads, unchecked there") + ": " + Q('T13', "the question; the multiset with 1260 and its six counts") + " and the arithmetic that left one unit, "
+ Q('T13', "which is right as arithmetic and is where I started") + "; of the brief's road " + Q('T13', "I kept Lemma 1 only") + ". Section 17's third text's: "
+ Q('T13', "the whole accounting used for the splits other than (11,1,1) (Lemma P, the events L_(q,i), Lemma G, Proposition 5, Remark 6.1)")
+ ", and, credited after the referees' reports, several numbers of its lemmas that are Proposition 5's own. Section 30's first text's: "
+ Q('T13', "Lemma T, of which Lemma D is the case (11,1,1)") + " and " + Q('T13', "the sets N(A), N′(A) and the method of Lemma 8 and Lemma N") + "; and " + Q('T13', "its Lemma 4 (for every odd m ≥ 7) is what the heavy case of (E5) says for thirteen elements (Y_5 = ∅), and the parity step is the same") + ". "
+ Q('T13', "**Lemma D is not new**") + " (credited after RD's report): its part (D1) " + Q('T13', "is the first text's Lemma T and the second text's Lemma 5") + ", its part (D2) "
+ Q('T13', "is the case p = 3, v = 0 of Lemma P of section 25's first text") + " (by RD's and the author's reading of the formulas; neither read the definitions behind them; by that text's own credits it goes back further, to the base text of section 25, which the author did not open). Given (i), (ii) and (iii), that condition (vi) is necessary and sufficient for the six signings at the one divisor "
+ Q('T13', "is that theorem's") + " (Theorem 1 (c) of section 25's first text, which my thirteen-element text of section 30 takes as given); " + Q('T13', "The text proves it again by another road")
+ ". Section 17's first and second texts': the numbers at powers of one prime (252, 70, 6 and 2 for one level; the bounds for all levels of 5 together for thirteen, seven and twelve elements), " + Q('T13', "found by me, not by the referees")
+ ". My text of section 30's (`apart.md`): " + Q('T13', "the multiset; that with thirteen elements three primes can keep their singles apart and then six signings at 105 are added, with sums ±1, ±5, ±9; that the shared pattern has 1254; that among systems of singles 1260 is the ceiling. New here against it: the bound for ALL multisets, and that nothing attains it but multisets that have, at some level of each of the five primes, the structure of that kind.")
+ " Its own, " + Q('T13', "as far as I know") + " (" + Q('T13', "I searched nothing beyond the texts as read in part 4; no network") + "): parts of its Lemmas A7, B, C and D as it lists them, " + Q('T13', "Lemma E. The bounds of Lemma F for four of the structures without a single element")
+ ", and " + Q('T13', "Theorems 1 and 2.") + " The referees': " + Q('T13', "Proposition 3 and Corollary 4 with their proofs are the first referee's") + "; " + Q('T13', "Remark F′ with its arguments is the second referee's") + ".",
"- *The twelve-element text.* The brief's: " + Q('T12', "the road (Lemma T, Lemma 8 carried up to eleven elements, a Lemma N for twelve, a table by the nineteen 3-splits)")
+ "; the multiset on Z_45 is not the brief's own: by the account of section 17's second text " + Q('T12', "the search of that text's referee met it") + " (corrected after RF's report). Section 30's first text's: "
+ Q('T12', "Lemma T, Lemma 8, Lemma N, the form of the table and the way each row is argued (its Theorem 5)") + "; its part 7 " + Q('T12', "already counts, for twelve elements, the two pieces 112 + 32 of the row (8,2,2)")
+ " and says that 5/2048 is left. Section 17's third text's: " + Q('T12', "everything underneath") + ". Section 30's second text's, credited after RF's report: "
+ Q('T12', "Lemma R for nine elements and every divisor is N2's Lemma 3 (c)") + ". Its own, " + Q('T12', "as far as I know") + ": "
+ Q('T12', "Lemma N12, less the count 8 for ((4,2,2,2,2); 0), which is Q3's; in the row (8,2,2) the step \"at most 2 signings\" from the uniqueness in Lemma N; (8.11) with 94 (the 92 and its proof are the second referee's); the statement of Lemma 9 and its part (b)")
+ ", " + Q('T12', "Lemma X for seven and five elements; the assembly of Theorem A (the nineteen numbers); Corollary B and Remark B′.") + " The referees': "
+ Q('T12', "Theorem C, statement and argument, and the example with 1046 (the first referee)") + "; " + Q('T12', "the proof of Lemma 9 (a), the 92 of (8.11) with its proof and its multiset on Z_385") + " among the second referee's.",
"- *Neither* opened the other's folder, by their reports; both were sent to the common brief whole, which has both roles.",
"- *Mine:* the brief (the question, the two roles, the road written for T12, the numbers for what was known, and for thirteen the arithmetic that left one unit); the two multisets on even moduli (each is a multiset with the largest share on the odd modulus, with five of its elements moved by half the even modulus); the two runs of the third text's accounting.",
]
open('given.txt', 'w', encoding='utf-8').write('\n'.join(given) + '\n')
open('whose.txt', 'w', encoding='utf-8').write('\n'.join(whose) + '\n')
print('quotations found in their sources:', NQ[0], '; T12 text:', t12p.replace(os.path.expanduser('~'), '~'))
print('given.txt', len(' '.join(given).split()), 'words; whose.txt', len(' '.join(whose).split()), 'words')
