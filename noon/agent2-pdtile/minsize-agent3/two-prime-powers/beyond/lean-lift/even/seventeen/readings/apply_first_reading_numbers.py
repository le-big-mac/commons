"""Section 33, after the first reading by the reader of the numbers (report-reader-numbers.md): its five required
findings and the offered ones (6 to 13), with the words reader's findings 8, 9 (a), 19, 21 and its offered 25 and 24
(Corollary 5), which touch the same sentences; the sentence on the look at nineteen elements, made after the readers
were sent out (lean-lift/even/nineteen/); the marks on the readings in the short forms.  Every Old must stand exactly
once.  Run once, after the two scripts for the words reader.  usage: apply_first_reading_numbers.py"""
import os, re
E = os.path.expanduser('~/lean/lift-check/even/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
SRC = {}
def Qc(p, words):
    if p not in SRC: SRC[p] = norm(open(E + p, encoding='utf-8').read())
    assert norm(words) in SRC[p], (p, words[:80])
DONE = []
def rep(f, old, new, check=()):
    s = open(f, encoding='utf-8').read(); assert s.count(old) == 1, (f, s.count(old), old[:70])
    for p, w in check: Qc(p, w)
    open(f, 'w', encoding='utf-8').write(s.replace(old, new)); DONE.append(f)
D = 'section-33.draft.md'
# ---- N1 (and W8): what the two counts on Z_1021020 are and share
rep(D, "counted in two ways that share nothing with that program or with each other: by a test modulo two primes near 2^50 at an element of each order dividing 1021020 (`mine/count4.py`) and by integer slices with the three kinds of divisor taken apart (`mine/count4_slices.py`: 17394 bad at a divisor of 255255, 17394 at twice such a divisor, 1848 at four times such a divisor, 34788 in all)",
       "counted in two ways, neither with the Walsh transforms of that program: by a test modulo two primes near 2^50 at an element of each order dividing 1021020 (`mine/count4.py`; a test: a signing that is bad passes it, so it can count too many and never too few; the two primes agree) and exactly, in integers, by slices with the three kinds of divisor taken apart (`mine/count4_slices.py`: 17394 bad at a divisor of 255255, 17394 at twice such a divisor, 1848 at four times such a divisor, 34788 in all; at the divisors 2e and 4e it uses the two criteria of this section, not the definition). The two programs take the multiset from one function (`build` in `count4.py`, with the labels of `even_all17.py`) and share nothing of the counting. A count that is exact and from the definition at every divisor, those of the form 4e among them, came only with the reading of this section: 34788 (the reader of the numbers, below)")
rep(D, "So, given T17's Theorem 1 and this count,", "So, given T17's Theorem 1, section 16's bound and this count,")
rep(D, "It was found by `mine/even_all17d.py` (two patterns, from T17's description) and counted",
       "The kind and the two patterns were found by `mine/even_all17d.py` (output `even_all17d-first.out`), from T17's description, and the multiset was counted")
# ---- N2 (and W9 (a)): the picture's program had counted the three markings
rep(D, "no other reader or program has counted the eighteen, the twenty or the twenty-two",
       "the picture's data program has the same three shares for the markings that it shows, by a counter of its own (`signspicture/v5/data.py`, `values_w` of `eng2.py`); before the reading of this section no reader had counted the eighteen, the twenty or the twenty-two")
# ---- N3: the sealed odds for eighteen to twenty-two
rep(D, "and was wrong where I guessed the shape (a gain of a hundred or more at eighteen; a balanced first split at twenty; all placements alike at twenty)",
       "and was on the wrong side of even odds for twenty in both rounds (0.6 for the round that did not pass it, 0.3 for the round that did) and for twenty-two (0.3), and where I guessed the shape (0.6 for a first split other than (16, 2, 2) at twenty; 0.8 for all three placements alike at twenty); for a gain of a hundred or more at eighteen I had 0.5, and the search gained 18, 50 with the lift",
    check=[('eighteen/expect-twenty.md', "If twenty is passed, the record's first split is not (16, 2, 2): **0.6.**"), ('eighteen/expect-lift20.md', "each of three random placements has 219030 + 128 = 219158 of 1048576: **0.8.**"), ('eighteen/expect-eighteen.md', "if so, by at least 100: **0.5**")])
# ---- N4 (and W21): the sealed odds on the lifts, with the condition and the direction
rep(D, "and then 0.45 against the second digit and 0.3 for building the multiset that day",
       "and then 0.45 that the second binary digit could bring nothing back and, in the other case, 0.3 for building the multiset that day: the 0.85 and the 0.3 were on the wrong side of what came",
    check=[('seventeen/expect-lifts-4.md', "today: **0.3** of that case")])
# ---- N5: ten placements, nine different
rep(D, "in each of ten placements counted", "in each of ten placements counted, nine of them different (two put the same pairs into the two classes of four)")
# ---- N6 (and W19): the clock page's bracket
rep('clock-twice.txt', "Both markings are from runs of my own, each counted again by a fresh instance.", "The three markings named here are from runs of my own, each counted again by a fresh instance.")
# ---- N7: how the two lifts with 34780 were counted; W25: which is which
rep(D, "and 34780 occurs: on Z_30030 and on Z_510510, both counted from the definition, the bad set modulo the odd part being in both cases the set that T17's description gives (`mine/even_lift17.py`).",
       "and 34780 occurs: on Z_30030 (by a multiset with 17392 modulo 15015 and overlap 4) and on Z_510510 (by one with 17394 modulo 255255 and overlap 8), both counted exactly at every divisor of the even modulus (by integer slices, with the prime 2 among the primes), the bad set modulo the odd part being in both cases the set that T17's description gives (`mine/even_lift17.py`).")
# ---- N8: how many kinds have 17392; W24: what Corollary 5 is by its author's word
rep(D, "goes through the kinds with 17392 and finds the least overlap 4; a multiset with at most 17390 cannot have more than 34780 either.",
       "goes through the kinds with 17392 (32, 119 and 581 kinds for the three cases of Corollary 5) and finds the least overlap 4 (for 23 kinds of the second case, the one with no live level of 17); a multiset with at most 17390 cannot have more than 34780 either. (These two steps rest on Corollary 5, which by part 6 of its text \"was written last, after the other tests\"; its \"only if\" and its \"at most 17390\" the author's runs assert only since the referees' reports.)",
    check=[('seventeen/t17/result.final.md', "was written last, after the other tests"), ('seventeen/t17/result.final.md', "that family asserted the two formulas, not the \"only if\" nor \"at most 17390\""), ('seventeen/t17/result.final.md', "The runs after the reports assert them")])
# ---- N9: the sentence on the second digit
rep(D, "So the overlaps of the first twist in which the signing and its twist are bad at the SAME divisor can come back at the second binary digit.",
       "So exactly the signings of the first twist's overlap that are bad at the SAME divisor e as their twist come back at the second binary digit: with the signs of the elements that are 2 or 3 modulo 4 turned they are the signings bad at 4e, and they add to the count if they are not bad already at a divisor of twice the odd part.")
# ---- N10: two sentences on what the claim rests on
rep(D, "Whether a multiset of seventeen elements on a modulus divisible by 4 can have twice the odd count with fewer than two binary digits in play is settled above only through T17's lists and my program.",
       "That no multiset of seventeen elements has twice the odd count on a modulus that is twice an odd number is settled above only through T17's lists and programs (mine, and one reader's recomputation); there is no proof of it on paper. Moduli divisible by 8 were not looked at.")
rep(D, "The statement on moduli that are twice an odd number is a computation of mine from T17's lists, read with this section and by no referee of the text.",
       "The statement on moduli that are twice an odd number is a computation of mine from T17's lists, recomputed at the reading of this section by a fresh instance with a list and programs of its own, and read by no referee of the text.")
# ---- N11: nineteen
rep(D, "Nineteen: the multiset of section 30's kind has 65526 of 524288; nothing more is done.",
       "Nineteen: a multiset of section 30's kind, found by the picture's program, has 65526 of 524288, where the ceiling for that kind is 65536 (`signspicture/v5/oddtable.out`); beyond the look at it on even moduli told above, nothing is done.")
# ---- N12: the list of changes of the search program
rep(D, "`srchm.CHANGES.txt`, made from a diff, does)", "`srchm.CHANGES.txt`, made from a diff, does, with one line, on the new check that the number of elements is even, added after the reader of the numbers found it missing)")
# ---- N13
rep(D, "met 57604 from random starts and nothing above", "met 57604 from random starts of nine pairs and nothing above")
rep(D, "The table of section 17, continued in sections 30 to 32, goes on:", "The table of section 17, continued in sections 30 to 32, goes on, with a row for the modulus that the earlier tables do not have:")
# ---- the look at nineteen elements (made at 20:26 to 20:28 UTC, after the readers were sent out; for their second looks)
rep(D, "\n\n| m | 16 | 17 |",
       " A look one size further, at a single multiset and no more: the picture's nineteen marks on Z_4849845 (65526 bad signings of 524288, a count from section 30's search; nothing is proved for nineteen elements) behave in the same way, more strongly. No parity pattern has overlap less than 60, so this multiset's best lift to twice the odd modulus has 130992; and with two binary digits [76560, 2121480, 2152150, 2335620, 3435432, 4430925, 6234228, 7865220, 7903500, 9033024, 9154145, 10336326, 11157720, 11174520, 12929700, 12946500, 15249780, 17100300, 19257600] on Z_19399380 = Z_(4·4849845) has 131052, twice 65526 (`lean-lift/even/nineteen/`: `look19.py`, `count19_4.py`, each with its output; by my test modulo two primes at every divisor, not by integers; sealed before the run, `expect-look19.md` with its score: 0.2 for a pattern with overlap 0, 0.5 for the second digit).\n\n| m | 16 | 17 |")
rep('files-entry.txt', "five sealed sheets and their scores)", "five sealed sheets and their scores) and `lean-lift/even/nineteen/` (a look at one multiset of nineteen elements on even moduli: two programs, their outputs, a sealed sheet and its score)")
rep('front-row.txt', "each with its score; the reading of section 33", "each with its score; a look at the picture's nineteen marks on even moduli, `nineteen/look19.py`, `count19_4.py` with their outputs, `nineteen/expect-look19.md` and `score-look19.md`; the reading of section 33")
rep('front-row.txt', "my searches for eighteen, twenty and twenty-two elements (counts, no theorems); the reading of section 33 |", "my searches for eighteen, twenty and twenty-two elements (counts, no theorems); a look at one multiset of nineteen elements on even moduli; the reading of section 33 |")
rep('front-row.txt', "`even_lift17.py`, `count4.py`, `count4_slices.py`, each with its output;", "`even_lift17.py`, `count4.py`, `count4_slices.py`, `three_on_six.py`, each with its output (that of `even_all17d.py` is `even_all17d-first.out`);")
# ---- the marks on the readings in the short forms
rep('signs-open.txt', "counted by two programs of mine and by @@OPEN18@@)", "counted by two programs of mine and, exactly and from the definition, by the reader of the numbers of section 33 with a program of its own)")
rep('signs-status3.txt', "which no referee of the text has read. @@SIGNSREAD@@ Not in Lean.",
       "which no referee of the text has read. One of the two readers of section 33 recounted both multisets exactly, from the definition at every divisor, with a program of its own (30436 of 65536 on Z_1890, 34788 of 131072 on Z_1021020), made its own list of the kinds from the theorem and its corollary (119 with 17394; 32, 119 and 581 with 17392), found the bad set counted from the definition equal to the described one for a multiset of each kind, and recomputed the least overlaps: the same tables as my programs', and no lift above 34780. Not in Lean.")
rep('clock-last.txt', "is a computation of mine from the lists of that proof; no referee of the proof has read it. @@CLOCKREAD@@",
       "is a computation of mine from the lists of that proof; no referee of the proof has read it, and the second of the two readers named next made it again with a list and programs of its own. Before this went up two fresh instances read the account as changed, @@LOOKS@@: one the words, against section 33 and its records; one the numbers, counting the three markings of the bracket again with a program of its own: 30,436 failing ways of 65,536 for the sixteen marks on the clock of 1,890 hours, 34,788 of 131,072 for the seventeen on the clock of 1,021,020 hours, and 34,780 of 131,072 for the seventeen on the clock of 30,030 hours.")
print('replacements made:', len(DONE))
