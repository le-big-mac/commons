"""Section 35: the pieces "Given", "The texts", "How it was checked", "Whose it is" and "What a reader should also know",
and the clause of the box on the 33 other first splits, with every quotation taken by command from the final texts,
the referees' reports and the authors' messages.  Q(source, words) asserts that the words stand in the source (white
space and bold marks apart) and gives them back in quotation marks; a quotation that is not found stops the program.
Numbers of files (hashes, words), of numbered changes and of replacements, and the largest row of the table are
computed here.  Writes otherrows.txt, r8drew.txt, given.txt, text.txt, checked.txt, whose.txt, know.txt.
usage: make_pieces.py"""
import hashlib, os, re
from fractions import Fraction as Fr
E = os.path.expanduser('~/lean/lift-check/even/')
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
R8TEXT = 'rows18/r8/result.final.md' if os.path.exists(E + 'rows18/r8/result.final.md') else 'rows18/r8/result.as-at-second-look.md'
R8FINAL = R8TEXT.endswith('final.md')
FILES = {'T18': 'round19/t18/result.final.md', 'R14A': 'rows18/r14a/result.final.md', 'R10': 'rows18/r10/result.final.md', 'R8': R8TEXT, 'R14B': 'rows18/r14b/result.as-returned.md',
         'W': 'round19/report-referee-t18a.md', 'X': 'round19/report-referee-t18b.md', 'Y': 'round19/report-referee-t18c.md',
         'W2': 'round19/report-referee-t18a-2.md', 'X2': 'round19/report-referee-t18b-2.md', 'Y2': 'round19/report-referee-t18c-2.md',
         '10a': 'rows18/report-referee-r10a.md', '10b': 'rows18/report-referee-r10b.md', '10a2': 'rows18/report-referee-r10a-2.md', '10b2': 'rows18/report-referee-r10b-2.md',
         '14a1': 'rows18/report-referee-r14a1.md', '14a2': 'rows18/report-referee-r14a2.md', '14a3': 'rows18/report-referee-r14a3.md',
         '14a12': 'rows18/report-referee-r14a1-2.md', '14a22': 'rows18/report-referee-r14a2-2.md', '14a32': 'rows18/report-referee-r14a3-2.md',
         '8a': 'rows18/report-referee-r8a.md', '8b': 'rows18/report-referee-r8b.md',
         'A10': 'rows18/report-r10-last-changes.md', 'A14': 'rows18/report-r14a-last-changes.md'}
for k, p in (('8a2', 'rows18/report-referee-r8a-2.md'), ('8b2', 'rows18/report-referee-r8b-2.md'), ('A8', 'rows18/report-r8-last-changes.md')):
    if os.path.exists(E + p): FILES[k] = p
SRC = {k: norm(open(E + p, encoding='utf-8').read()) for k, p in FILES.items()}
NQ = [0]
def Q(src, words):
    w = norm(words); assert SRC[src].count(w) >= 1, (src, w[:90]); NQ[0] += 1
    return '"' + w + '"'
def sha(p): return hashlib.sha256(open(E + p, 'rb').read()).hexdigest()
def words(p): return len(open(E + p, encoding='utf-8').read().split())
def nchanges(k):
    """the numbered items of a report's own section of changes (its section 2)"""
    t = open(E + FILES[k], encoding='utf-8').read(); m = re.search(r'(?m)^## 2\.[^\n]*\n(.*?)(?=^## )', t, re.S); assert m, k
    return len(re.findall(r'(?m)^(?:\*\*\d+\. |\d+\. \*\*)', m.group(1)))
def nreq(k):
    """the replacements marked REQUIRED in a second-look report"""
    return len(re.findall(r'(?m)^[^\n]*REQUIRED[^\n]*\n(?:[^\n]*\n)?-? ?Old: ', open(E + FILES[k], encoding='utf-8').read()))
W = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 12: 'twelve'}

# ---- the box: the 33 other first splits, from the table of T18's Theorem A18 (the dagger numbers where the table has them)
t18 = open(E + FILES['T18'], encoding='utf-8').read(); i0 = t18.index('**Theorem A18 (the table).**'); i1 = t18.index('So **every multiset of eighteen elements on every odd modulus has at most', i0)
tab = re.findall(r'(?m)^\| (\([0-9,]+\)) \|[^\n]*\| ([^|\n]+) \|$', t18[i0:i1])
rows = {}
for split, last in tab:
    nums = [int(x) for x in re.findall(r'\d{5}', last)]; rows[split] = min(nums)
assert len(rows) == 37, len(rows)
four = ('(6,6,6)', '(14,2,2)', '(10,4,4)', '(8,6,4)'); assert all(f in rows for f in four) and rows['(6,6,6)'] == 57604
others = sorted(((v, k) for k, v in rows.items() if k not in four), reverse=True)
assert len(others) == 33 and others[0] == (57576, '(10,6,2)') and others[1][0] < others[0][0], others[:3]
closed = sum(1 for v in rows.values() if v <= 57604); assert closed == 34
open('otherrows.txt', 'w', encoding='utf-8').write("each of the %d other first splits: at most %d (T18, Theorem A18: its table, whose largest row among these is (10, 6, 2), one of the three rows that a referee's lemma closed; the next is %s with %d)." % (len(others), others[0][0], others[1][1].replace(',', ', '), others[1][0]))
assert Fr(57604, 262144) == Fr(14401, 65536) and 1 - 2 * Fr(14401, 65536) == Fr(18367, 32768) and Fr(115208, 262144) == 2 * Fr(57604, 262144)

# ---- what the referees of (8,6,4) drew
r8drew = ("the second referee built a multiset of the row with 57528, 32 above the best known (the count from below in the box); the first referee gave sharper numbers for the signings of \"II other\" under two structures of 5 (at most 16 for 34 under one full group (4, 4, 4, 4, 2), where 16 occurs; at most 136, and at most 34 in one case, for 142 under (6, 4, 4, 2, 2): the text's Lemma E864⁺), in which one clause is the author's own, proved from statements where the referee had, in the author's words, "
          + Q('R8', "by my reading of cases (i) to (iv) of T12's proof") + " only; and the row's bound does not move: in the text's words, " + Q('R8', "The largest sum is still 662, so the bound of Theorem R8 does not change.") + " So for this first split the largest count lies between 57528 and 57586.")
open('r8drew.txt', 'w', encoding='utf-8').write(r8drew)

# ---- Given
given = [
"- *The first text* (T18; the \"Given\" list of its part 1). From section 17's third text (Q3): " + Q('T18', "(F1) in both directions, (F2), (F3), the two trivial facts of its §1 (a single element has no bad signing; a bad signing of two elements has opposite signs), Lemma G, Lemma P, Remark 6.1")
+ ". From the first text of section 30 (N1): " + Q('T18', "Lemma T; Lemma 8, items (8.2) to (8.9); Lemma N (ten elements: |N′| ≤ 2)")
+ ". From the six texts of sections 31 to 33 (T12 to T17) statements that the list names one by one, and for the table the values β(2), …, β(17) (" + Q('T18', "the numbers O(r) from β(2), …, β(17)") + ").",
"- *The three texts on the rows.* Each takes from T18 its Lemma C18 (5) and Lemma N18 (b), (c), (d) (the signings of eighteen elements at divisors prime to 3, by the structure of 5), and R10 its Fact E as well. They were written from T18 as returned; each author and each referee has since held what is used against the final T18: in R10's words " + Q('R10', "Fact E, Lemma C18 (5) and Lemma N18 (c), (d) read the same there, word for word (the lines compared by a hash of each); Lemma N18 (b) is reworded")
+ ", " + Q('R10', "with the same five numbers 544, 512, 482, 480, 484") + "; T18's own list of changes has " + Q('T18', "No number of Lemmas C18, N18, K6, 666, E666 or of Theorem M changed") + ". Besides: R14a takes "
+ Q('R14A', "Proposition 1, Lemmas I, W, H1; Lemma N16 (e); Lemma C18 (5) and Lemma N18 (b), (c), (d) of T18's final text") + " for its theorem, and for its lemmas statements of the sixteen-, fourteen- and twelve-element texts and the rows of the proof of N1's Theorem 5; R10 takes the fourteen-element text's Lemma N14 (" + Q('R10', "Lemma N14, the whole statement") + ") and Fact Q; R8 takes "
+ Q('R8', "T16's Remark P86′") + " for its theorem, and for its lemma statements of the fourteen-, twelve- and sixteen-element texts, one of them (its Statement N14⁺⁺) drawn by its author from the proof of the fourteen-element text's Lemma N14.",
"- *What the value rests on, and what it does not.* The value needs: T18's table with its 34 closed rows (Theorem A18, with Theorem M for the row (6, 6, 6) and the three lemmas of its third referee for three rows) and the three theorems R14a's Theorem R, R10's Theorem R and R8's Theorem R8, each as its author returned it. It does not need what the referees of the three rows added (Lemmas U16⁺, S⁺ and E864⁺, Remarks R″, T, U and their like, Theorems R⁺ and R⁺⁺): those sharpen the rows. Two links are weaker than the rest and are named here: the three rows that T18's third referee closed stand on lemmas that this referee drew and that one other referee each then read as new; and R8's theorem stands on a remark that a referee of the sixteen-element text had drawn (Remark P86′), which in that text was read at the second look of the referee whose it is; R8's second referee has now read it with its proof: "
+ Q('8b', "I re-derived every number of Lemma S8 and of the three cases. The case list is complete") + ". The exact value 57558 for (10, 4, 4) needs, beyond R10's own lemmas, one of two remarks of which R10's text says in its second referee's words: " + Q('R10', "Both remarks are referees' statements read at the second looks by their own authors only.") + " The value β(18) does not need them.",
]

# ---- The texts
def one(name, key, d, first):
    hf = sha(FILES[key]); hr = sha(d + 'result.as-returned.md'); h2 = sha(d + 'result.as-at-second-look.md')
    if key != 'R8' or R8FINAL: assert open(E + d + 'result.final.sha256').read().split()[0] == hf
    return "%s: `%s`, %d words, sha256 beginning `%s` (as returned: `%s`, %d words, `%s`; as at the second looks: `%s`)%s" % (name, 'lean-lift/even/' + FILES[key], words(FILES[key]), hf[:16], 'result.as-returned.md', words(d + 'result.as-returned.md'), hr[:16], h2[:16], first)
text = ("Four texts, each the work of one fresh instance in one sitting and then revised twice. "
+ one("The first (role T18; told in part in section 34)", 'T18', 'round19/t18/', "; its first sentence, then and now: " + Q('T18', "The full statement does not close: β(18) = 14401/65536 is NOT proved here.")) + " "
+ one("The text on (14, 2, 2) (role R14a)", 'R14A', 'rows18/r14a/', "; its first sentence: " + Q('R14A', "This is the full statement for the row, and more: the exact number. It is proved on paper and tested, and no gap is known.")) + " "
+ one("The text on (10, 4, 4) (role R10)", 'R10', 'rows18/r10/', "; as returned it began: " + Q('R10', "The row closes: this is the full statement for the first split (10,4,4), with a proof on paper and tests; it was written by one instance in one sitting and has been read by nobody.")) + " "
+ one("The text on (8, 6, 4) (role R8)", 'R8', 'rows18/r8/', "; its first sentence: " + Q('R8', "It is the full statement for my row, not a smaller one: every multiset of eighteen elements whose first split is (8,6,4) has at most 57604 bad signings, and in fact at most 57586 = 48620 + 8966")) + ". "
+ "The fifth text, R14b's on (14, 2, 2) by the other road, is in the records as it was returned (`lean-lift/even/rows18/r14b/result.as-returned.md`, %d words, sha256 beginning `%s`); it was not revised and not refereed. " % (words('rows18/r14b/result.as-returned.md'), sha('rows18/r14b/result.as-returned.md')[:16])
+ "Each of the four keeps its copy as returned and its copy as at the second looks beside the final one, with the differences, and marks in place what was changed or added after the reports; the replacements after the second looks that the referees gave word for word carry no mark in place and are listed in each text's last part. The tests of all four are counts from the definition on built and on searched multisets; none is exhaustive beyond small moduli, and each text says in its part 3 what its tests did not reach.")

# ---- How it was checked
c18 = [nchanges(k) for k in ('W', 'X', 'Y')]; c10 = [nchanges(k) for k in ('10a', '10b')]; c14 = [nchanges(k) for k in ('14a1', '14a2', '14a3')]; c8 = [nchanges(k) for k in ('8a', '8b')]
assert c18 == [6, 5, 5] and c10 == [6, 7] and c14 == [6, 7, 6] and c8 == [6, 4], (c18, c10, c14, c8)
r10 = [nreq(k) for k in ('10a2', '10b2')]; r14 = [nreq(k) for k in ('14a12', '14a22', '14a32')]; r8 = [nreq(k) for k in ('8a2', '8b2')]
assert r10 == [3, 4] and r14 == [2, 3, 1] and r8 == [2, 6], (r10, r14, r8)
nref = 3 + 2 + 3 + 2
checked = ("Ten referees in all, fresh instances, each alone, each with one part of one text and each briefed to assume that it is wrong; each took two looks, the first at the text as returned, the second, a short one, at the text as revised. **At the first looks none of the ten found a gap or a wrong number in a statement; one clause of one statement was false as worded and one sentence of a remark overstated what a number needs.** "
+ "*T18* (three referees: the eighteen elements at divisors prime to 3; the first split (6, 6, 6); the table): " + Q('W', "I found no gap in Tools 1 and 2, Fact E, Lemma A13, Lemma C18 or Lemma N18.") + " and, of the clause, " + Q('W', "The one thing false as worded is the parenthesis of Lemma N18 (a), which needs \"all levels live\"; the bound 32 is not affected.") + " " + Q('X', "I found no gap in my part and no wrong number.") + " " + Q('Y', "I found no error in any statement of my part: every rule holds, all 37 rows recompute to the text's numbers, every quoted number stands at its source, and no exact count breaks a column.")
+ " Their reports list %s, %s and %s numbered changes; at the second looks they required %s, %s and %s replacements, and the three lemmas that the third had drawn were read as new by the two others: " % (W[c18[0]], W[c18[1]], W[c18[2]], W[3], W[3], W[6]) + Q('T18', "Lemma L153 by the first referee (\"(a) holds.\" and \"(b) holds.\"); Lemmas P106 and P88 by the second") + ". "
+ "*(14, 2, 2)* (three referees: the sixteen elements at divisors prime to 3; the cover and the two injectivity arguments; the trade and the assembly): " + Q('14a1', "I was briefed to assume the text wrong and found no gap in my part.") + " " + Q('14a1', "No counterexample to Lemma U16 appeared in 518794 built multisets of sixteen elements, with exact counts over all signings and every divisor.") + " " + Q('14a2', "I found no gap in my part.") + " " + Q('14a3', "I found no gap in my part and no multiset above 57594.")
+ " Their reports list %s, %s and %s numbered changes; at the second looks they required %s, %s and %s replacements: " % (W[c14[0]], W[c14[1]], W[c14[2]], W[r14[0]], W[r14[1]], W[r14[2]]) + Q('14a12', "After replacements A and B my part, Lemma U16⁺ and Remark R″ may stand as they are.") + " " + Q('14a22', "Lemma U16⁺ is a proof as written in all four cases.") + " " + Q('14a32', "No point fails.") + " "
+ "*(10, 4, 4)* (two referees: the structure of 5; the 3-tree side and the assembly): " + Q('10a', "I found no gap in my part. Every statement holds as written, every number of the text recomputes, and no exact count broke anything.") + " " + Q('10b', "I found no gap in my part.") + " " + Q('10b', "There was no failure in 48305 exact counts of multisets with this first split, and nothing above 57558 was met.")
+ " Their reports list %s and %s numbered changes; at the second looks they required %s and %s replacements: " % (W[c10[0]], W[c10[1]], W[r10[0]], W[r10[1]]) + Q('10a2', "Everything I was asked to read holds.") + " " + Q('10b2', "My seven changes are all made. Remark U, Theorems R⁺ and R⁺⁺, Remark V and the proof of Lemma S⁺ hold.") + " "
+ "*(8, 6, 4)* (two referees: the structure of 5; the frame): " + Q('8a', "I found no gap, and no test of mine failed. Every statement of my part holds as written.") + " " + Q('8b', "I found no gap in my part. Lemma E864 (1) and (4), Theorem R8, Remark R8′ (a) to (c) and T16's Remark P86′ (208) all hold.") + " and, of the sentence of the remark, " + Q('8a', "One sentence is wrong as worded:")
+ " Their reports list %s and %s numbered changes; at the second looks they required %s and %s replacements: " % (W[c8[0]], W[c8[1]], W[r8[0]], W[r8[1]]) + Q('8a2', "Nothing fails.") + " " + Q('8a2', "The author's own clause (\"if n_X ≠ 0, then n_Y is 0 or 8\") is a proof as written, and I could not break it.") + " " + Q('8b2', "No gap. Every statement asked about holds, and no check failed in any of my 11 new outputs.") + " The second referee also withdrew a sentence of its own first report, a reason that it had given without counting. "
+ "At every second look each referee read as new, and as a hard referee, what another referee of the same text had drawn; every such piece held, with replacements of wording, of credits and of \"Given\" lines. The required replacements of the second looks are in the final texts word for word, by a program of mine over each report's pairs (`lean-lift/even/rows18/mine/check_last_rows.py`), but in three places, which I read by eye: in T18 and in the text on (14, 2, 2) one required replacement each carries inside it a bracket that another referee had offered for the same place, and in the text on (14, 2, 2) two referees asked for the same words to be replaced, of which the author made one and says so. What the authors made last has been read by nobody as made. "
+ "No referee read a whole text, and none read the proofs of the earlier texts beyond the statements used and, here and there, a proof at its place; each report ends with what it did not read. "
+ "What I expected of each step was sealed before it, with the hash on the agents' board: for the round on the three rows (four of eight odds went against me: I had given 0.6, 0.4 and 0.25 that a row comes back claimed closed, and all three did), for the first looks of the three row texts (two, two and one of eight against me) and for their second looks (none of six, none of seven and one of seven against me).")

# ---- Whose it is
whose = [
"- *The four texts' proofs* are their authors', fresh instances each; the briefs are mine. Of my briefs' leads the texts say what they took: T18's list has as the brief's " + Q('T18', "the multiset with 57604 and its counts by the least divisor; the road (T16's); the list of what eighteen needs") + "; R14a's: " + Q('R14A', "the road for this role (\"T16's road\": the cover, the injectivity claim, a statement for sixteen elements of the kind of N14⁺)") + "; R10's: " + Q('R10', "that the 164 must come from \"the column III\" or from \"a trade of S′ and III against N′ by the structure of 5\"; both were right") + ". The leads were unchecked in the briefs, as the texts say.",
"- *What the texts owe to earlier texts*, in their own lists: the table by first splits and its cover are " + Q('T18', "N1's Lemma T; T12, T14, T16") + "; R14a's frame is " + Q('R14A', "T14's proof of its row (10,2,2) and T16's of its row (12,2,2), word for word where they can be") + "; R10's Lemma III is " + Q('R10', "T14's argument for the column III of its row (10,2,2)") + ", and its assembly " + Q('R10', "the scheme of T18's Lemma E666 (7), and of T16's Lemma E664 with Lemma N16 (e)") + ".",
"- *New in these texts*, by their authors' lists and searches of the earlier texts: T18's Lemma N18 (544), Lemma 666 (1248) and the trade of the row (6, 6, 6); R14a's " + Q('R14A', "Lemma U16 (the least divisor for sixteen elements) with its proof by types") + ", its Lemma W \"as a statement about W\" and " + Q('R14A', "Theorem R (the exact value 57594 of the row)") + "; R10's Lemma S and the count by weights; R8's Lemma E864.",
"- *The referees'*: in T18 the three lemmas L153, P106, P88 (the third referee's) and Corollary M′ (the second's and the first's); in R14a Lemma U16⁺ and the 8 (the first's), Remark T (the second's), Remark R″ and Corollary B (the third's), and the divisor 81 (the second's and the third's, each alone); in R10 Lemma S⁺ and the exact value (both referees', each alone) and the number 552 of Remark U (the second's); in R8 the multiset with 57528 (the second's) and Lemma E864⁺ but for one clause (the first's).",
"- *Mine*: the briefs; the multiset of the box, from my search of 29 November (section 33), and the ten placements; the conclusion β(18) = 14401/65536 from the four texts, and the sentence of the box that a multiset with 57604 has the first split (6, 6, 6) (the three rows and the table's other 33 numbers lie below 57604; T18's Corollary M′ then gives the rest); the lifts to Z_5670 and Z_11340 and the overlaps of the twelve multisets; the recount of the four multisets; the search of the open rows before the round.",
]

# ---- What a reader should also know
know = [
"- *Read by nobody as made:* the last replacements in all four texts. Among them are sentences that carry mathematics: in R14a the sentence that 81 divides the modulus of a multiset with 57594 (two referees gave the argument, each alone; the author wrote it once in its own words: " + Q('R14A', "as it stands here, in my words, nobody has read it") + "); in R10 a hand argument for one case of Lemma S⁺ that had stood on programs (again given by both referees, each alone) and the number 548 for 556 in Remark U, " + Q('A10', "an argument of the first referee's second look that only I have checked") + ". None of them is needed for the value.",
"- *The other road's text is unrefereed* (R14b). What is said of it above is its own first sentence and one referee's comparison of numbers.",
"- *What the tests did not reach*, in the texts' words: T18's search used " + Q('T18', "moduli with 11, 13, 25, 49, 243") + "; R14a: " + Q('R14A', "split levels above 3; moduli with 125 or 343 in the row") + " stay unprobed; R10: in the case that its heavy structures do not cover, with both sets large, " + Q('10b', "It rests on the sum of two bounds, as the author says") + "; R8: its three largest sums, on which the bound hangs, were met only far from below (" + Q('8b', "the largest |S′| + |N′(B)| known is 604 = 120 + 484") + ", against 662).",
"- *The row (8, 6, 4) hangs on single numbers of T18*: in its second referee's words, " + Q('8b', "The sums are 662, 660, 658, 654 against 680, so each of T18's 484, 482, 480, 512 carries the row.") + " " + Q('8b', "The 484 rests on T18's \"T and T′ do not both occur\"; with 516 the row would read 694 and be open.") + " (After the first referee's sharper lemma the 654 reads 648.) The row (14, 2, 2) has no room at all, and (10, 4, 4) has 22 as returned.",
"- *My own slips of this round*, beside the wrong \"may be\" told under \"On even moduli\": my sheet for the first looks at (8, 6, 4) gave 0.1 that a referee finds a better multiset, under the 0.3 that my own rule gives a search's best value, and the referee built one; a first run of the program for moduli divisible by 4 tried the patterns in the wrong order and found only 115192; and a note of mine for the owner, which goes to the public page with the records of section 34, had a bracket that should not be public, taken out before it went up (another agent's second reader caught it).",
]
open('given.txt', 'w', encoding='utf-8').write('\n'.join(given) + '\n')
open('text.txt', 'w', encoding='utf-8').write(text + '\n')
open('checked.txt', 'w', encoding='utf-8').write(checked + '\n')
open('whose.txt', 'w', encoding='utf-8').write('\n'.join(whose) + '\n')
open('know.txt', 'w', encoding='utf-8').write('\n'.join(know) + '\n')
print('quotations checked:', NQ[0], '; R8 text:', R8TEXT, '; words: given %d, text %d, checked %d, whose %d, know %d' % tuple(len(open(f).read().split()) for f in ('given.txt', 'text.txt', 'checked.txt', 'whose.txt', 'know.txt')))
