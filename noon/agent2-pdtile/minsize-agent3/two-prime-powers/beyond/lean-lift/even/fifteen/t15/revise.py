"""Makes result.md from result.as-returned.md (which is not changed) after the three referees' reports.
Every replacement is of a stretch that stands exactly once (asserted); all are logged, old words and new, in revision-log.txt."""
import hashlib, subprocess, re
SRC = 'result.as-returned.md'
text = open(SRC).read()
assert hashlib.sha256(text.encode()).hexdigest() == '2ed5009ac6e21137353b41d92c953d85d37e8f69e21cf996906b1bb27329a2ed', 'the copy as returned has changed'
ADD1 = open('add-part1.md').read().rstrip('\n'); ADD2 = open('add-part2.md').read().rstrip('\n'); ADD8 = open('add-part8.md').read().rstrip('\n'); P3R = open('part3r.md').read().rstrip('\n')
tab = open('tables15r.out').read()
i0 = tab.index('| 3-split | N | II | III | total | as returned |'); i1 = tab.index("largest row of Remark S'")
TABLE_SR = tab[i0:i1].rstrip('\n')
m733 = re.search(r'\| \(7,3,3\) \| 330 \| (\d+) \| (\d+) \| 1146 \|', tab); assert m733
ROW733 = '(7,3,3), with 330 + %s + %s = 1146' % (m733.group(1), m733.group(2))
RSTART = open('revision-start.txt').read().strip().split(',')[0]
RNOW = subprocess.run(['date', '-u', '+%H:%M UTC'], capture_output=True, text=True).stdout.strip()
ADD2 = ADD2.replace('@@TABLE_SR@@', TABLE_SR).replace('@@ROW733@@', ROW733)
PAIRS = []
def R(label, old, new): PAIRS.append((label, old, new))

# ---------------------------------------------------------------- part 0
R('part 0: the readings (asked by the author of the brief)',
  r'''**It is the full statement, proved on paper and tested, with no gap that I know of; no referee has read it.** Every multiset''',
  r'''**It is the full statement, proved on paper and tested, with no gap that I know of.** (As returned this sentence ended "; no referee has read it".) **Readings so far:** three referees, fresh instances, each alone and each briefed to assume that the text is wrong; one look each so far, at the text as returned (`result.as-returned.md`). The first read the fifteen elements at divisors prime to 3 (Lemma A9, Lemma B15, the two tools, Remark 3); its verdict, in its words: "I found no gap and no refutation in my part. Every statement of Lemma A9, Lemma B15 and Remark 3 holds as written; no number differs; no test failed. The required changes are credits, two "Given" lines, and things the text proves but does not draw (1204 can read 1202; Remark 3 can be an "if and only if")." The second read the rest of the main case (Lemmas C14, D15, E15, the second half of Theorem 1, Theorem 2); in its words: "I found no gap and no wrong number in my part, and no multiset with more than 4654 bad signings; the changes I ask for are small (one "Given" list, credits, one citation of a table line)." The third read the 26 other first splits (Lemma S, the first half of Theorem 1, the quoted numbers); in its words: "I found no gap, no wrong number and no multiset that exceeds a row or 4654. Lemma S holds as written, given what it lists; the bound 1204 of Lemma B15 is taken as stated, and was tested here only as the column N. What must change is one credit and two wordings. Four true things are not drawn, the most useful being that the largest row can read 4158 instead of 4384, and that a multiset with 3-split (11,3,1) has 3992 bad signings against the text's "largest met" of 3974." Their reports are `../report-referee-t15a.md`, `../report-referee-t15b.md` and `../report-referee-t15c.md`; what each did not read or check is in its part 5 (the first and the third) and its part 6 (the second). **The changes made after their reports (part 8), among them six added statements (Proposition B′, Remark 3′, Proposition 4, Corollary 5, Remark S′, Remark S″), have been read by nobody yet.** Every multiset''')
R('first report, change 4 (part 0, (a))',
  r'''and such a multiset has at most 4522; (b)''',
  r'''and such a multiset has at most 4522 if its 3-split is (13,1,1) (for the other 3-splits Lemma S has 4384; the condition and this bracket were added after the first referee's report); (b)''')
R('third report, changes 1 and 2 (part 0, (c))',
  r'''but by N1's Lemma T with crude products (a table of rows, Lemma S), which needs only the known numbers for fewer elements; the largest row is 4384.''',
  r'''but by N1's Lemma T with crude products (a table of rows, Lemma S; the kinds of bound are those of the proofs of N1's Theorem 5 and of T12's Theorem A, left unrefined), which needs, beside |N(B)| ≤ 1204 of Lemma B15, only the known numbers for fewer elements; the largest row is 4384. (The bracket on the kinds of bound and the clause on Lemma B15 were added after the third referee's report, the clause in its words.)''')
R('part 0: what is not claimed, after the reports',
  r'''the list of multisets with 4652 or 4650. Tests:''',
  r'''the list of multisets with 4652 or 4650. (After the reports: five rows are exact and the largest row reads 4158 in Remark S′; the list for 4652 is Corollary 5; 4650 is still not listed.) Tests:''')
R('part 0: times of the revision and what was added',
  r'''and 13:22 UTC (by command, when this file was put together).''',
  r'''and 13:22 UTC (by command, when this file was put together). Revised by the same instance after the three reports: the revision began at ''' + RSTART + r''' (the time stamp of its first file), and this version was made at ''' + RNOW + r''' (by command).

**Added after the reports** (each marked where it stands; part 8 lists every change). Proposition B′: |N(B)| ≤ 1202 for fifteen elements, with equality exactly for the four heavy structures (the first and the third referee's). Remark 3′: |N_7(B)| = 254 exactly when the ten elements T_7 ∪ {b_0} are of one of two kinds at a level of 5, and then |N_5(B)| ≤ 96 and |N(B)| ≤ 376 (the first referee's). Proposition 4 and Corollary 5: with (i), (ii), (iii) the number of bad signings is exactly 4608 + |N_11| + |N_13| + |Y_11| + 20·[(vi)]; more than 4634 only with (i), (ii), (iii), (vi); who has 4652 (the second referee's). Remark S′: the largest row of the other first splits reads 4158, and five rows are exact, among them (11,3,1) with 3992 (the third referee's). Remark S″: two further remarks of the third referee (thirteen elements: at most 1146 for every 3-split other than (11,1,1); columns of Lemma S that are attained). The credits of part 5 changed most: Lemma A9 is in substance N1's; (B13) and part of (B11) are Proposition 5's numbers; (E5) and (E7) are T13's with their proofs; every kind of bound of Lemma S is in the proofs of N1's Theorem 5 and T12's Theorem A.''')

# ---------------------------------------------------------------- part 1
R('first report, change 3 (the word "structure")',
  r'''From T13 (`twelve/t13/result.final.md`): the structure (sizes; R) of a full group (R = the number of elements outside it); for a prime q ≥ 5,''',
  r'''Also N1's word (as returned it stood under T13; changed after the first referee's report): the structure (sizes; R) of a full group (R = the number of elements outside it). From T13 (`twelve/t13/result.final.md`): for a prime q ≥ 5,''')
R('third report, change 3 (Given: beta(3..8))',
  r'''need 3q − 2 elements; §6); Theorem 6's β(3), …, β(8).''',
  r'''need 3q − 2 elements; §6); β(3), …, β(8) of the third text (table of its part 0; β(6) and β(8) are the exact values proved after Theorem 6 in §4, not Theorem 6's numbers). (As returned: "Theorem 6's β(3), …, β(8)"; changed after the third referee's report, in its words.)''')
R('first report, change 5 (pointer at Lemma B15)',
  r'''So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204.

**Lemma C14''',
  r'''So |N(B)| ≤ 924 + 254 + 20 + 6 = 1204. (Added after the reports: the lemma's own clauses give 1202, with the cases of equality; that is Proposition B′ below. Lemma S keeps the 1204 that it was given.)

**Lemma C14''')
R('second report, change 1 (Given of Lemma E15)',
  r'''*Given: Lemmas A9, B15, C14, D15; (F1), (F2), (F3), Lemma G (ii), (8.5), Remark 6.1.* In the setting of Lemma D15:''',
  r'''*Given: Lemmas A9, B15, C14, D15; (F1), (F2), (F3), Lemma G (i), (ii), (8.3), (8.5), Remark 6.1.* (Lemma G (i) and (8.3) were added after the second referee's report: the last step of the proof of (E11) uses them.) In the setting of Lemma D15:''')
R('pointer at Lemma S',
  r'''(26 rows); the largest is 4384, at (13,2).

**Theorem 1.**''',
  r'''(26 rows); the largest is 4384, at (13,2). (Added after the reports: Remark S′ below has sharper rows; the largest is then 4158, at (5,5,5).)

**Theorem 1.**''')
R('Theorem 1: what the referees have in place of 4384 and 4522',
  r'''**β(15) = 4654/32768 = 2327/16384.**

**Theorem 2''',
  r'''**β(15) = 4654/32768 = 2327/16384.** (Added after the reports; the numbers 4522 and 4384 stand as they were. In place of 4384 the third referee has 4158: Remark S′. In place of 4522 the first referee has 3862 for the multisets with |N_7(B)| = 254, which leaves 4520 for the whole clause (Remark 3′); and the second referee notes that the largest count met in that case, in its runs and in mine, is 4484, without claiming that it is the largest.)

**Theorem 2''')
R('pointer at Theorem 2',
  r'''Every other multiset of fifteen elements has at most 4652. (How the single elements of 11 and 13 lie does not matter.)''',
  r'''Every other multiset of fifteen elements has at most 4652. (How the single elements of 11 and 13 lie does not matter.) (Added after the reports: who has 4652 is Corollary 5; the exact count with (i), (ii), (iii) is Proposition 4.)''')
R('first report, change 4 (Given of Remark 3)',
  r'''*Given: Lemma B15 with its proof.* |N_7(B)| = 254 does occur (part 3).''',
  r'''*Given: Lemma B15 with its proof; Theorem 1 (for the 4522).* (As returned: "Given: Lemma B15 with its proof"; completed after the first referee's report.) |N_7(B)| = 254 does occur (part 3).''')
R('the added statements (end of part 1)',
  r'''I do not claim the exact largest count with 254; the largest met is in part 3.)

## 2. The proofs''',
  r'''I do not claim the exact largest count with 254; the largest met is in part 3. Added after the reports: Remark 3′ below says exactly when the 254 occurs.)

''' + ADD1 + r'''

## 2. The proofs''')

# ---------------------------------------------------------------- part 2
R('first report, change 3 (the second tool is the proof of Proposition 5)',
  r'''**Two tools used throughout** (both are T13's way of counting, from the proofs of its Lemmas B and C).''',
  r'''**Two tools used throughout** (both are T13's way of counting, from the proofs of its Lemmas B and C; the second is the proof of Proposition 5 of the third text, its paragraphs "The elements outside G" and "G has k ≥ 1 single elements", with N(T ∪ {b_0}) in place of all bad signings and W(R) in place of ω(R): clause added after the first referee's report, in its words).''')
R('first report, change 7 (which numbers matter in (B7))',
  r'''254 at ((9,1^6); 0), then 210 at ((7,3,1^5); 0), 200, 180, 162, 140, …. If B is not heavy at 7,''',
  r'''254 at ((9,1^6); 0), then 210 at ((7,3,1^5); 0), 200, 180, 162, 140, …. (Which numbers matter; added after the first referee's report, its change 7, in its words: for fifteen elements n(8) (Lemma A9) and ω(7) enter only products that are 0; n(6) = 3 (Lemma A7) enters only ((6,4,1^5); 0), with 6; the trivial 64 patterns would give 128 < 210. So Lemma A9 is rightly absent from the "Given" of Lemma B15, and Lemma A7 is needed for the table, not for the statement.) If B is not heavy at 7,''')
R('second report, change 4 (Lemma C14 at 11: the hand list)',
  r'''*q = 11:* the second tool (`tables15.out`, line "fourteen, level of 11"): 2 at ((4,1^10); 0), and 0 at every other structure ((3,2,1^9),''',
  r'''*q = 11:* the second tool: 2 at ((4,1^10); 0), and 0 at each of the six other structures, which are listed here by hand (as returned this cited the line "fourteen, level of 11" of `tables15.out`, which prints only four of the seven structures; changed after the second referee's report; `tables15r.out` prints all seven) ((3,2,1^9),''')
R('second report, change 1 (proof of (E11))',
  r'''with structure ((4,2,1^9); 0), and n(2) = 0: N_11(B) = ∅.''',
  r'''with structure ((4,2,1^9); 0), and n(2) = 0 (the class of two and a single element of the full group would give, by Lemma G (i), a bad signing of three elements at a root of order prime to 3, against (8.3); bracket added after the second referee's report): N_11(B) = ∅.''')
R('third report, change 4 (nonempty class)',
  r'''III lies in "ε|C_t ∈ Bad(C_t) for every class" (Lemma T):''',
  r'''III lies in "ε|C_t ∈ Bad(C_t) for every nonempty class" (Lemma T; "nonempty" added after the third referee's report):''')
R('the added proofs (end of part 2)',
  r'''read for the one pair of signings beyond the 252. ∎

## 3. The tests''',
  r'''read for the one pair of signings beyond the 252. ∎

''' + ADD2 + r'''

## 3. The tests''')

# ---------------------------------------------------------------- part 3
R('second report, change 5 (by the proof of Lemma C14)',
  r'''(by Lemma C14 the fourteen elements then have ((5,4,1^5); 0) or ((8,1^6); 0) at 7;''',
  r'''(by the proof of Lemma C14 [as returned: "by Lemma C14"; changed after the second referee's report] the fourteen elements then have ((5,4,1^5); 0) or ((8,1^6); 0) at 7;''')
R('first report, change 8 (a limit of the tests)',
  r'''|N_7| = 254 in 10079 multisets (none of them heavy at 5, by the assertion);''',
  r'''|N_7| = 254 in 10079 multisets (none of them heavy at 5, by the assertion; a limit of these runs, added after the first referee's report, its change 8: the family built for the 254, `run-h7-23.out`, has no multiset heavy at 5 at all (its row reads "0 / 13464"), so "heavy at 5 gives at most 252" was exercised only in families not aimed at the 254; by its report the first referee's tests fill this, and so do the family `h57` and the other runs added after the reports, at the end of this part);''')
R('third report, (c): the largest count met for another split',
  r'''Largest count for a 3-split other than (13,1,1): 3974 (Lemma S allows 4384);''',
  r'''Largest count for a 3-split other than (13,1,1): 3974 (Lemma S allows 4384; after the reports: 3974 is the largest that these runs met, not the largest there is: the third referee's multiset with 3-split (11,3,1) has 3992, recounted by me, and the runs added after the reports met 3992 too, at the end of this part);''')
R('the added end of part 3',
  r'''after that no run, trial or final, failed.

## 4. What is used from the texts, and whether I read its proof''',
  r'''after that no run, trial or final, failed.

''' + P3R + r'''

## 4. What is used from the texts, and whether I read its proof''')

# ---------------------------------------------------------------- part 4
R('third report, change 3 (part 4)',
  r'''β(3), …, β(8) are used as the brief states them, in Lemma S only.''',
  r'''β(3), …, β(8) are used as the brief states them, in Lemma S only. (After the reports: β(6) and β(8) are not Theorem 6's numbers; the last item of this part says what I have read since.)''')
R('part 4: what was read after the reports',
  r'''any file whose name begins with `expect` or `score`, any referee's report.

## 5. Whose is what''',
  r'''any file whose name begins with `expect` or `score`, any referee's report.
- **Read after the three referees' reports, for the credits and the added statements** (item added in the revision). The three reports, whole; of the referees' folders the listings and one file, `rows26b.out` of the third (its sharpened rows; they are equal to mine). *N1:* the proof of (8.9) again; it says what the first report says (i the first live level, by Remark 6.1; for ((5,1,1,1,1); 0) the event "the single elements have one sign v, the five add up to v", of share 10/256; for every other structure a share of at most 9/256, by its Lemma 3 (a)). The head of the proof of Theorem 5 as far as its row (9,1); it says what the third report says ("In II, equal slices of two classes T, T′ make (ε|T, −ε|T′) a signing of T ∪ T′ that is bad at e, so in N(T ∪ T′) (Lemma G (i)); a slice 0 makes ε|T ∈ N(T) (Lemma G (iii))", and the row (9,1)); its rows beyond were not read. *Third text:* the proof of Proposition 5 whole ("The elements outside G", "G has k ≥ 1 single elements", "G has no single element", "Four elements" and the three special cases of 5); §4 from the definition of BB to the list "Exact values" (Theorem 6 prints BB(6) = 3/8 and BB(8) = 11/32; β(6) = 11/32 and β(8) = 39/128 stand in the list after it, with proofs that follow there and that I did not read); the table of its part 0. *Section 17's first text:* Theorem P with its proof again; (a) reads "For odd q ≤ m ≤ 2q − 3 the largest share is exactly 2^(2−q)·c_(m−q+1) (residues (m − q + 1, 1, …, 1) modulo q)", for multisets on Z_(q^a). *T13:* its parts 5 and 7 I had read with the whole text; the sentences that the first report quotes stand there ("so the five odd sizes of G are at least 3: fifteen elements" in the "Two levels" step of its (B5); "pure 5, second structure (9,3,1,1,1): 756" in the output printed in its part 7; "By the first referee (its change 2): the 6 and 4 of (B11) and the 2 of (B13) are Proposition 5's numbers for the larger events" in its part 5), and its "Setting and words" takes "the structure (sizes; R) of a full group at a level" from N1. *T12:* the proof of Theorem A from its head to the row (5,4,3), with the facts (G) and (H); the sentences that the third report quotes stand there, word for word. The item "Fourteen elements" of its part 7 as far as the counts for (10,2,2) and (6,6,2). **One place where the source does not read as a report quotes it:** T12's part 7 says "(6,2,2,2,2) and (4,4,2,2,2) at 5, which alone give 30 and 32 signings outside F_0 by the count of (1a)", where the second report has "outside sum 0"; the meaning is the same. Still not opened: N2, section 25's text, the proofs of T12's lemmas (Lemma N12 is used in Remark S′ (3) as a statement), the second half of the proof of N1's Lemma N, the referees' programs.

## 5. Whose is what''')

# ---------------------------------------------------------------- part 5
R('first report, change 3, and second report, changes 2 and 3 (item "T13\'s")',
  r'''that last guess is (E11) here, proved.''',
  r'''that last guess is (E11) here, proved. Added after the reports (the first referee's change 3, the second referee's changes 2 and 3; I set each beside T13's text): "at most one pure level of 5" in (B5) is T13's "Two levels" step of its (B5), sentence for sentence, down to "so the five odd sizes of G are at least 3: fifteen elements" (T13 credits it to the argument of Remark 6.1); new here is only the exclusion of (3,3,3,3,3). The 756 is printed in T13's part 7 ("pure 5, second structure (9,3,1,1,1): 756"); new is that it bounds every multiset not heavy at 5. (E5) and (E7) with their proofs are T13's (E5) and (E7), with Lemma A9 in place of Lemma A7. The one-level argument at 5 in Lemma C14 is the argument of Remark 6.1 as T13's Lemma C uses it, plus a parity step. (B13) here is T13's (B11) one prime up, with the same proof. And "structure (sizes; R)" is N1's word, not T13's.''')
R('first report, change 2 (Theorem P (a))',
  r'''and the bounds at divisors that mix primes (7^l·5^k and the levels of 11 and 13 with a root of order prime to 3).''',
  r'''and the bounds at divisors that mix primes (7^l·5^k and the levels of 11 and 13 with a root of order prime to 3). Added after the first referee's report (its change 2): Theorem P (a) of the first text, "For odd q ≤ m ≤ 2q − 3 the largest share is exactly 2^(2−q)·c_(m−q+1)", covers for fifteen elements "exactly 20" and "exactly 6" at pure powers of 11 and of 13.''')
R('third report, change 1; first report, change 1; second report, change 3 (item "N1\'s and T12\'s")',
  r'''(N1's Theorem 5 and T12's Theorem A have such tables, for ten and for twelve elements, with finer rows; the crude products of Lemma S are not in them as far as I read, which is the statements only). N1's proof of (8.9) has the 20 of ((5,1,1,1,1); 0) for nine elements (as the share 10/256). N1's Lemma N is what makes n(9) = 127.''',
  r'''(N1's Theorem 5 and T12's Theorem A have such tables, and their proofs have every kind of bound that Lemma S uses: slice 0 puts ε|T into N(T); equal slices put (ε|T, −ε|T′) into N(T ∪ T′); half of N(C ∪ {u}) for each sign of u (T12's (H)); III inside the product of the Bad(C_t); and, in T12's row (8,2,2), "three equal sums, or a signing of N′". There the rows are then refined; Lemma S leaves them crude.) (As returned the bracket ended "with finer rows; the crude products of Lemma S are not in them as far as I read, which is the statements only"; replaced after the third referee's report, in its words; I have now read the two proofs at the places it names, and they say what it says.) N1's proof of (8.9), with its Lemma 3 (a) and Remark 6.1, has Lemma A9 in substance: "first live level only", the 20 of ((5,1,1,1,1); 0) with its event (as the share 10/256) and the second value (as 9/256). (As returned: only the 20; changed after the first referee's report.) N1's Lemma N is what makes n(9) = 127. T12's part 7 already names, for fourteen elements, "(6,2,2,2,2) and (4,4,2,2,2) at 5, which alone give 30 and 32 signings outside F_0" and "two full groups of 7". (Added after the second referee's report; as returned the 30 and the 32 were credited only to T13's part 7 and to U_5(14).)
- **The third text's** (item added after the first referee's report, its changes 2 and 3, in its words). The second tool is the proof of Proposition 5 (third text, "The elements outside G" and "G has k ≥ 1 single elements"), with N(T ∪ {b_0}) in place of all bad signings and W(R) in place of ω(R). (B13) entire and the 18 of (B11) are Proposition 5's numbers for the larger events L_(13,i), L_(11,i), which include divisors divisible by 3: with β(4) = 3/8, λ gives 6 at ((3,1^12); 0), 4 at ((1^13); 2), 18 at ((3,3,1^9); 0), 12 at ((3,1^10); 2). New at 11 is only 20 where Proposition 5 gives 22, and 12 where it gives 16 at ((1^11); 4). New at 7 is all of it: Proposition 5 gives 292 and 234 where the text has 254 and 210. (The eight numbers are recomputed in `tables15r.out`.) T13's own part 5 carries the same change for thirteen elements.''')
R('part 5, "Mine", rewritten (first report 1 to 3, second report 2 and 3, third report 1)',
  r'''- **Mine, as far as I know** (I searched only the texts as read in part 4; no network): that 4654 bounds ALL multisets of fifteen elements (Theorem 1) and who attains it (Theorem 2); in Lemma B15: the bound 254/252/210 at the divisors 7^l·5^k, "heavy at 5 excludes the 254" (the brief's point (a)), the bounds 20 and 6 with their second values at divisors mixing primes, "at most one pure level of 5" for fifteen elements; Lemma C14 at 7 (with the second structure ((5,4,1^5); 0) that has 20, which T13's part 7 does not name), at 11 and 13, and the one-level argument at 5; Lemma E15; Lemma A9's "if and only if", second value and one-level clause; Lemma S (the other 26 first splits by Lemma T with crude products, instead of Proposition 5).''',
  r'''- **Mine, as far as I know** (rewritten after the three reports; the items above say what is NOT mine; I searched only the texts as read in part 4; no network): that 4654 bounds ALL multisets of fifteen elements (Theorem 1) and who attains it (Theorem 2). In Lemma B15: the bound 254/252/210 at the divisors 7^l·5^k and "heavy at 5 excludes the 254" (the brief's point (a)); at 11 the 20 where Proposition 5 gives 22 and the 12 where it gives 16; that 756 bounds every multiset not heavy at 5; of "at most one pure level of 5" only the exclusion of (3,3,3,3,3). Lemma C14 at 7 (with the second structure ((5,4,1^5); 0) that has 20, which T13's part 7 does not name), at 11 and at 13; at 5 only the parity step added to the argument of Remark 6.1. Lemma E15: (E11); (E5) and (E7) are T13's with their proofs, for fifteen. Lemma A9: a proof from (F1), (F2) alone, with the four structures and their numbers 20, 18, 12, 12; its 20 with the event, its second value (as 9/256) and "first live level only" are in N1's proof of (8.9) with its Lemma 3 (a) and Remark 6.1. Lemma S: only that for fifteen elements the unrefined products, with |N(B)| ≤ 1204 of Lemma B15, stay below 4654 in every row, and the table; the kinds of bound are N1's and T12's. (As returned this item claimed: "the bounds 20 and 6 with their second values at divisors mixing primes"; "at most one pure level of 5" for fifteen elements; "the one-level argument at 5"; Lemma E15 whole; Lemma A9's "if and only if", second value and one-level clause; and Lemma S as "the other 26 first splits by Lemma T with crude products, instead of Proposition 5".)
- **The referees'** (item added after the reports): Proposition B′ (the first and the third referee's), Remark 3′ (the first's), Proposition 4 and Corollary 5 (the second's), Remark S′ and Remark S″ (the third's), each with its argument, written out by me. Mine in them: the tests at the end of part 3; in Remark 3′ the use of the first tool in place of the proof of N1's Lemma N, and the 4520; in Corollary 5 the written proof with the exact values of |N_11| and |N_13|. The corrections of the credits above are the referees'.''')

# ---------------------------------------------------------------- part 6
R('part 6: item 8 and a new item 9',
  r'''8. Everything was written and tested by one instance in one sitting and has been read by nobody.''',
  r'''8. Everything was written and tested by one instance in one sitting. (As returned: "and has been read by nobody"; the readings since are in part 0.)
9. **Added after the reports and read by nobody,** in the order in which I would attack: Remark 3′ (that the two kinds are all there is; the count 6·16 for N_5 at a deeper level in the first kind); Proposition 4 (c) (that the sets are pairwise disjoint; the sum ±3 on Y_11) and Corollary 5 (the exact values of |N_11| and |N_13|); Remark S′ (3) (it uses the second clause of T12's Lemma N12, whose proof I have not read; the step i_1 = i); Remark S′ (2); Proposition B′; Remark S″ (d), which is about thirteen elements and rests on T13's 330; the rewritten credits of part 5, which rest on my reading of the passages named in part 4.''')

# ---------------------------------------------------------------- part 7
R('part 7, not done (1), after the third report',
  r'''(1) The largest count for the first splits other than (13,1,1) (Lemma S allows 4384; met: part 3).''',
  r'''(1) The largest count for the first splits other than (13,1,1) (Lemma S allows 4384; met: part 3). After the reports: it lies between 3992 (the third referee's multiset with 3-split (11,3,1), recounted by me) and 4158 (Remark S′); the runs as returned had met 3974 and no more.''')
R('part 7, not done (2), after the reports',
  r'''the exact largest count with |N_7| = 254. (3)''',
  r'''the exact largest count with |N_7| = 254. After the reports: the list for 4652 is Corollary 5 and the exact count with (i), (ii), (iii) is Proposition 4 (the second referee's); with |N_7| = 254 Remark 3′ has at most 3862 under (13,1,1), and 3812 is the largest met, by the first referee and by me; 4650 is not listed. (3)''')
R('part 7: process and files of the revision; part 8',
  r'''the pieces `part-a.md`, `part-b.md`, `part3.md`, `part-c.md`, and `result.md` (this text).''',
  r'''the pieces `part-a.md`, `part-b.md`, `part3.md`, `part-c.md`, and `result.md` (this text). Added in the revision: `result.as-returned.md` (the text as the referees read it; not changed); `revise.py` (makes this text from that copy), with the pieces `add-part1.md`, `add-part2.md`, `add-part8.md`, `part3r.md` that it puts in, `revision-log.txt` (every replacement, old words and new) and `result.changes-after-referees.diff`; `tables15r.py` with `tables15r.out` (Proposition 5's numbers, the complete lists, the rows of Remark S′ and of Remark S″ (d)); `mk_test15r.py`, `fix_mk.py` and `test15r.py` (the test program with the added assertions and four more families) with the outputs `runr-*-7?.out`, `runr-*-8?.out`; `test13rows.py` with `run13-rows-78.out`; `named15.py` with `named15.out` (the named multisets); `mkpart3r.py` (writes the end of part 3 from the outputs); `programs-r.sha256` (the hashes of the programs when the added runs started); `revision-start.txt`.
- **Process of the revision after the three reports.** The text was changed by one program (`revise.py`) from the copy as returned, which stays as it was (the program checks its hash). Every Python program ran through the cap script. The added runs went in three chains of one process each (at most three Python processes of mine at a time, each run at most 240 seconds); while they ran I started no other Python program and wrote the pieces of the text. Before them: short trials of the new families, one at a time. @@SLIPS@@ I read the three reports and, of the referees' folders, one output file and the listings; I did not open `fifteen/t14/`, the folders of the referees of the other role, `fifteen/mine/`, `fifteen/report-t14.md`, nor any file whose name begins with `expect` or `score`. I wrote only in `fifteen/t15/`. I ended no process that is not mine.''' + '\n' + ADD8)

SLIPS = open('revision-slips.txt').read().strip()
log = []
for label, old, new in PAIRS:
    new = new.replace('@@SLIPS@@', SLIPS).replace('@@NREP@@', str(len(PAIRS)))
    c = text.count(old)
    assert c == 1, (label, c, old[:80])
    text = text.replace(old, new)
    log.append('=== ' + label + '\n--- old:\n' + old + '\n+++ new:\n' + new + '\n')
assert '@@' not in text, text[text.index('@@') - 40:text.index('@@') + 60]
open('result.md', 'w').write(text)
open('revision-log.txt', 'w').write('Replacements made by revise.py in result.as-returned.md, in the order in which they were made: %d.\n\n' % len(PAIRS) + '\n'.join(log))
print('replacements:', len(PAIRS), '; result.md written,', len(text), 'characters')
