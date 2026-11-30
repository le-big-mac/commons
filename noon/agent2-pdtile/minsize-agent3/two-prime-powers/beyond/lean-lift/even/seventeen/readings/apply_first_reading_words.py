"""Section 33, after the first reading by the reader of the words (report-reader-words.md): its required findings 1 to 23
(19 and 9 (a) wait for the other reader's report and are in the second script) and those of its offered ones that I
take.  Every Old must stand exactly once in the file named; every new quotation is looked up in its source first.
Run once, from the round's folder, after as-first-read/ is made.  usage: apply_first_reading_words.py"""
import os, re
E = os.path.expanduser('~/lean/lift-check/even/seventeen/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
def src(p): return norm(open(p if p.startswith('/') else E + p, encoding='utf-8').read())
SRC = {}
def Qc(p, words):
    """assert that the words stand in the record p (white space and bold marks apart)"""
    if p not in SRC: SRC[p] = src(p)
    assert norm(words) in SRC[p], (p, words[:80])
def rep(f, old, new, check=()):
    s = open(f, encoding='utf-8').read(); assert s.count(old) == 1, (f, s.count(old), old[:70])
    for p, w in check: Qc(p, w)
    open(f, 'w', encoding='utf-8').write(s.replace(old, new)); DONE.append((f, old[:50]))
DONE = []
D = 'section-33.draft.md'; G = 'make_given_whose.py'
T17, T16 = 't17/result.final.md', 't16/result.final.md'
# ---- 1. "all six texts": five of the six
rep(G, "stands on all six texts of sections 30 to 32 that came before it, and on section 17's third.",
       "stands on five of the six texts of sections 30 to 32 that came before it (its list names nothing of N2, section 30's second text), and on section 17's third.")
rep('signs-status3.txt', "The sixteen-element text stands on all six texts of sections 30 to 32 and takes",
       "The sixteen-element text stands on five of the six texts of sections 30 to 32 (all but section 30's second text) and takes")
# ---- 2. Remark 6
rep(D, "exactly when the level of 7 carries 932 signings (its Remark 6)",
       "exactly which multisets have 932 signings bad at divisors prime to 3 whose largest prime is 7, the most there can be and eight more than the 924 of the level of 7 itself (its Remark 6)")
# ---- 3. the 18 of S' is a bound
rep(D, "Neither of the last two has room alone, S′ can have 18 by the text's count, and the row closes only because",
       "Neither of the last two has room alone (for S′ the text has only the bound 18, with which the row would read 2362; the most that it or its referee met is 10: its Remark E664′), and the row closes only because",
    check=[(T16, "with |S′| ≤ 18 alone the row (6,6,4) would read 2362"), (T16, "neither the referee nor I met more than 10 on any modulus")])
# ---- 4. the last replacements
rep(D, "and took all twelve offered ones", "and took all the offered ones (its first sentence says \"twelve\"; its own list and its log have eleven: two, four and five)")
rep(D, "Two of T16's required replacements change the wording of a statement added after the first reports",
       "Two of T17's required replacements change the wording of a statement added after the first reports, each in its referee's words: Remark 6 now has |N(B)| \"at least 2 less\" than the sum of the |N_q(B)| where it had \"2 less\" (RN: the remark \"does not prove that no other pair of the N_q shares any\"), and Remark E11′ now opens \"In the setting of Lemma D17 (3-split (15,1,1)):\"; an offered one rewords the first sentence of Proposition 8 (\"each attained on one modulus, named below, not on every such modulus\"). Two of T16's required replacements change the wording of a statement added after the first reports",
    check=[(T17, "at least 2 less"), ('report-referee-t17a-2.md', "does not prove that no other pair of the N_q shares any"), (T17, "In the setting of Lemma D17 (3-split (15,1,1)):"), (T17, "each attained on one modulus, named below, not on every such modulus")])
rep('signs-status3.txt', "two of them change the wording of statements added after the first reports.",
       "four of them change the wording of statements added after the first reports: two of the sixteen-element text's now carry a condition, and of the seventeen-element text's one makes a sentence of an added remark say less (\"at least 2 less\" for \"2 less\") and one gives another remark its setting.")
# the sentence on the row (6, 6, 4): RR wrote it when it asked for the replacement (offered, 28)
rep(D, "the row (6, 6, 4) does not lose by it (RR: \"The row (6,6,4) still closes at 2348 and no number of my part changes.\").",
       "by RR's second report, which asked for the first of the two, \"The row (6,6,4) still closes at 2348 and no number of my part changes.\"")
# ---- 5. "by their reports"
rep(D, "*Neither* opened the other's folder, by their reports",
       "*Neither* was to open the other's folder. T17's author says in its report that it did not (\"I opened neither the other role's folder nor any `expect` or `score` file\"); T16's author does not say so in as many words (its part 4, on what it read, names nothing of T17's, and its text calls T17's \"a text that I have not read\")",
    check=[('report-t17.md', "I opened neither the other role's folder nor any `expect` or `score` file"), (T16, "a text that I have not read")])
rep('signs-status3.txt', "by their reports neither opened the other's folder (both were sent the common brief, which has both roles)",
       "neither was to open the other's folder, and the seventeen-element text's author reports that it did not (the sixteen-element text's author does not say so in as many words; both were sent the common brief, which has both roles)")
# ---- 6. who held the other text's lemma
rep(D, "Each held the other text's lemma for sixteen elements only as a statement, \"as the brief gives it\", against counts.",
       "RO and RQ, the two referees whose briefs gave them the other text's lemma for sixteen elements, held it only as that statement, against counts (RQ: \"I held only its statement, as the brief gives it, against counts\"); the four others were not given it.",
    check=[('report-referee-t16a.md', "I held only its statement, as the brief gives it, against counts")])
# ---- 7. "every size before": three elements counted on Z_6 for this section (mine/three_on_six.py)
rep(D, "and up to sixteen elements some multiset with the largest odd count had a pattern with overlap 0.",
       "and up to sixteen elements some multiset with the largest odd count had a pattern with overlap 0 (for four to sixteen elements the moduli that sections 17 and 30 to 32 name for the least share are all twice an odd number; for three, where section 17 names only Z_12, {0, 1, 2} on Z_6 has four bad signings of eight, counted for this section by integers: `mine/three_on_six.py`).")
# ---- 8. what the two counts share: taken in the other reader's fuller wording (the second script)
# ---- 9 (b). section 21's family and section 31's trials
rep(D, "a construction that nobody had searched around",
       "a construction against which no search had been run (section 31's trials for eighteen and twenty, a few placements of a step from smaller multisets, had stayed below it: 57440 and 218412)",
    check=[('/home/agent3/pq2/rule/beyond-up-sets.md', "57440 against 57554 of 262144 for eighteen, 218412 against 218838 of 1048576 for twenty")])
# ---- 10. in print
rep(D, "and nothing that is new to these records", "and named six papers, each of which stands in my earlier search records, and other titles that do not and that I did not open")
rep('signs-print.txt', "found no statement of this kind and nothing that is new to these records:",
       "found no statement of this kind (the six papers that the summaries named stand in my earlier search records; other titles in the result lists do not, and I did not open them):")
# ---- 11. two sentences of section 31 that call 7609/32768 a count: two new pieces (build_sec33.py puts them in)
open('sec31-count16a.txt', 'x', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: it is the value: β(16) = 7609/32768, given section 17's third text and texts of sections 30, 31 and 32 (section 33).]\n")
open('sec31-count16b.txt', 'x', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: the lower end is the value, β(16) = 7609/32768, given section 17's third text and texts of sections 30, 31 and 32: section 33.]\n")
open('sec31-passed.txt', 'x', encoding='utf-8').write(" [Added @@NOW@@ UTC, 29 November: both are passed since: 57604 of 262144 and 219190 of 1048576, counts from searches (section 33).]\n")
rep('build_sec33.py', "s = after(s, \"holds for fourteen too, given the texts; for each given even m ≥ 16 it is as open as it was.\", 'sec32-open16.txt')",
       "s = after(s, \"a count, not a theorem.]\", 'sec31-count16a.txt')\ns = after(s, \"For sixteen the lower end is now 7609/32768, a count (the same section).]\", 'sec31-count16b.txt')\ns = after(s, \"218412 against 218838 of 1048576 for twenty.\", 'sec31-passed.txt')\ns = after(s, \"holds for fourteen too, given the texts; for each given even m ≥ 16 it is as open as it was.\", 'sec32-open16.txt')")
rep(D, "so have section 31's and section 30's sentences on the bound for even m and on the picture",
       "so have section 31's and section 30's sentences on the bound for even m and on the picture, section 31's two bracketed sentences that call 7609/32768 a count and its sentence on eighteen and twenty elements")
# ---- 12. credits cut short in the seventeen-element "Whose it is" (the program checks each quotation itself)
rep(G, "+ \"; on condition (ix), my text of section 30's referee has \"",
       "+ \"; \" + Q('T17', \"The form of Proposition 4 (c) is that of T15's and T13's referees\") + \"; of (E5), in the thirteen-element text's words on N1, \" + Q('T17', \"its Lemma 4 (for every odd m ≥ 7) is what the heavy case of (E5) says for thirteen elements (Y_5 = ∅), and the parity step is the same\") + \"; on condition (ix), my text of section 30's referee has \"")
rep(G, "Proposition 4 (b), (c); Corollary 5\")",
       "Proposition 4 (b), (c); Corollary 5\") + \" (\" + Q('T17', \"the like of T15's Corollary 5, which is its second referee's statement for fifteen elements\") + \")\"")
rep(G, "of the first text's Lemma V and Theorem P (a)\")",
       "of the first text's Lemma V and Theorem P (a) (which by T15's quotation holds for q ≤ m ≤ 2q − 3, so for 11, 13 and 17 at seventeen elements), and the second text's U_p(m)\")")
rep(G, "\" Section 17's first and second texts': \"", "\" Section 17's first and second texts' (second-hand: \" + Q('T17', \"by T15's part 5\") + \"): \"")
# ---- 13. credits on the page of statements
rep('signs-whose.txt', "are my text's of section 30 (the multiset and its count the text has from the brief)",
       "are my text's of section 30 and, by that text's account, section 25's Theorem 1 (c) (the multiset and its count the text has from the brief)")
rep('signs-whose.txt', "and the bound for all multisets, the description of those that attain it with its ninth condition, and the lemma for sixteen elements at divisors prime to 3 that it needs (two of whose numbers at powers of one prime stand in a table of section 17's second text) are the new text's.",
       "and, as far as its author knows, the bound for all multisets and the description of those that attain it with its ninth condition are the new text's, and, of the lemma for sixteen elements at divisors prime to 3 that it needs (two of whose numbers at powers of one prime stand in a table of section 17's second text), a proof by hand, the structures and the divisors that mix primes.")
rep('signs-whose.txt', "(the method of two of its claims is in a remark of the fourteen-element text)",
       "(the method of two of its claims is in a remark of the fourteen-element text, and holding the first split against the structure at 5 goes back to section 30's first text)")
# ---- 14. three more credits
rep(D, "it is T16's multiset on Z_945 with residues chosen modulo 1890", "it is the multiset of T16's Theorem B16 on Z_945, which is the brief's and section 32's, with residues chosen modulo 1890")
rep('clock-last.txt', "(found on 29 November by a search and a run of mine)", "(found on 29 November by the search program of the author of the proof for fourteen marks, run by me, and a run of my own)")
rep('signs-status3.txt', "and necessary conditions for 15218, among them that 945 divides the modulus.",
       "and further necessary conditions for 15218, with 15214 for 15216 on odd moduli that 945 does not divide (that 945 divides the modulus is the author's own corollary, in the text as returned).",
    check=[('t16/result.as-returned.md', "and 945 divides n. So a multiset of sixteen elements on an odd modulus that 945 does not divide has at most 15216 bad signings")])
# ---- 15. a "Given" item of Remark S17'
rep(G, "+ \" and \" + Q('T17', \"T14's Statement N12⁺ as it stands\") + \"; none",
       "+ \", of the twelve-element text's Lemma N12 also \" + Q('T17', \"its sentence \\\"N_5 = ∅ if 5 has no live level, N_7 = ∅ if 7 has none\\\" with \\\"no signing outside F_0 is bad at 7^l alone\\\"\") + \", and \" + Q('T17', \"T14's Statement N12⁺ as it stands\") + \"; none")
# ---- 16. four referee bullets
rep(D, "By its report the three numbers that the row (6, 6, 4) takes with no room \"stand\"",
       "By its report the three numbers that the row (6, 6, 4) takes from Lemma N16 (136, 128 and 120) \"stand\" (it says \"with no room\"; by RR's report only the 136 is taken without slack)",
    check=[('report-referee-t16b.md', "Only 136 with 4, the 56 pairs and the 1872 are without slack")])
rep(D, "among them one to a sentence of its own first report about its runs",
       "among them one to a sentence of the text about its runs that was copied from its own first report, and one to a clause of Statement 66⁺ that was in its own words",
    check=[('report-referee-t16b-2.md', "a clause wider than its proof, in words that were mine"), ('report-referee-t16b-2.md', "copied from my own first report")])
rep(D, "150190 multisets of sixteen elements were counted exactly", "150190 multisets of sixteen elements were counted exactly (\"counts along a climb include repeats\")",
    check=[('report-referee-t16c.md', "counts along a climb include repeats")])
rep(D, "It required four changes (credits; that the author's runs", "Of its six numbered changes I passed four to the author as required (credits; that the author's runs")
# ---- 17. T17's "least sure" on what was added
rep(D, "then Lemma C16 at 5 and the counts made by hand;",
       "then Lemma C16 at 5 and the counts made by hand, and, of what was added after the reports, Proposition 7's \"at most 17386 otherwise\" and Remark S17′, whose part (a), the 13748, \"was checked and written last, in a few minutes\";",
    check=[(T17, "Of these I am least sure of Proposition 7's \"at most 17386 otherwise\""), (T17, "was checked and written last, in a few minutes")])
# ---- 18. two brackets with their condition
rep('sec30-even16.txt', "for m = 16 it is settled too (section 33).", "for m = 16 it is settled too, given section 17's third text and texts of this section and of sections 31 and 32 (section 33).")
rep('sec31-open16.txt', "for m = 16 it holds too (section 33);", "for m = 16 it holds too, given section 17's third text and texts of sections 30, 31 and 32: 7609/32768 < 1/4 (section 33);")
# ---- 21. the sealed odds with their condition: in the second script, with the other reader's finding 4
# ---- 22. twenty-four marks
rep(D, "were tried for twenty-four marks and beyond only from the twenty-two.",
       "were tried for twenty-four marks and beyond only from the twenty-two: with two more marks on its hour of four it has 800845/4194304 of the signings bad, by the picture's program, against 800001/4194304 for section 21's family, and that is the picture's row for twenty-four marks; for twenty-six it does not pass section 21's family (`eighteen/expect-picture-24.md` with its score: I had 0.6, then 0.45 for twenty-six, and 0.6 for the old family staying ahead at thirty).",
    check=[('/home/agent3/lean/lift-check/even/eighteen/score-picture-24.md', "800845/4194304 against 800001/4194304")])
rep(D, "with new markings for eighteen to twenty-four", "with new markings for eighteen, twenty, twenty-two and twenty-four")
for f in ('sec31-dots17.txt', 'sec32-dots17.txt'):
    rep(f, "with other markings for eighteen to twenty-four", "with other markings for eighteen, twenty, twenty-two and twenty-four")
# ---- 23. "section 30's table"
rep(D, "The multiset of section 30's table has one of the two in that class and has 17394.",
       "The brief's multiset, the one counted for the row of seventeen in the table of my text of section 30, has one of the two in that class (T17: \"The brief's multiset has u_1 in T_13 and u_2 in S_13\") and has 17394.",
    check=[(T17, "The brief's multiset has u_1 in T_13 and u_2 in S_13")])
print('replacements made:', len(DONE))
