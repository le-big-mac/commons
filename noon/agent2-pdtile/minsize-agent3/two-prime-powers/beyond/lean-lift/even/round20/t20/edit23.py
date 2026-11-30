def sub(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)
s = open('part3.md').read()
s = sub(s, "**No assertion failed in any run.**", "**No assertion failed in any run, before or after the reports.**")
s = sub(s, "A third run, with one assertion added to the program after the two runs above (A9:", "(After the first referee's report: the clause \"not both kinds in one multiset\" of the assertion A9 below asserted a false statement, and it could not fail, because no modulus of that run is divisible by 143. It is taken out of the program; the fifth and sixth runs below have Z_1001.) A third run, with one assertion added to the program after the two runs above (A9:")
s = sub(s, "both numbers are MET there (20 on Z_77, 6 on Z_91: its lines \"kind 11 of (a)\" and \"kind 13 of (a)\").", """both numbers are MET there (20 on Z_77, 6 on Z_91: its lines "kind 11 of (a)" and "kind 13 of (a)").

**After the reports** (`test_n20.py` with the referees' statements asserted: |N′| ≤ 1906 outside the seven heavy groups (Remark R1); |N′| ≤ 2048 outside (4,4,4,4,4), and 2048 exactly under (6,4,4,4,2) at 5 with (4,4,4,2,2,2,2) at 7, in both directions; under (4,4,4,4,4) 2178 or at most 2170, and 2178 whenever 7 has (4,4,4,2,2,2,2); 1840 for (12,2,2,2,2) (Remark R2); A9 without the false clause; X_7 ≤ 306 when no full group of the first live level of 7 has a single element. New families: `both` (the first referee's multiset on Z_1001 and its neighbours), `nineteen` (a full group at 19, on Z_95, Z_133, Z_665), `nosingle` (one full group of 7 without a single element)). The fifth run (its lines on the heavy groups are in `test_n20-5.out`):

@@OUT:test_n20-5.short3:400@@

A sixth, short run, which also prints how many multisets of each kind were met:

@@OUT:test_n20-6.short2:400@@

The referees' named multisets, counted by `named_ref.py` (the lists are in `named_ref.out`):

@@OUT:named_ref.short:400@@

*Met or only bounded, as it now stands* (the first referee's change 5): **1904 for (10,4,2,2,2) is MET** and **1840 for (12,2,2,2,2) is MET** (the first referee's two multisets on Z_175, counted by me; 1842 cannot be met: Remark R2); **26 at the prime 13 is MET** (its multiset on Z_455, counted by me); 90 of the 92 at 11 is met by the referee's count (my largest is 70); the two kinds 11 and 13 in one multiset, 26 signings: MET. N_19 = ∅ is now asserted on multisets with a full group at 19, and the 306 is asserted by itself (largest met 128). **Still not met: 932 (924 is), 92 (90 by the referee), 306 (128), 1906 (1152).** Tool 2′ has no test of its own: it is tested through Lemma C20 only.""")
s = sub(s, "These runs probe the columns from below; only E is met by construction (it is an exact number), and N′ = 2178, III = 8832 of 9392 and the total 34434 are met by the brief's multiset.", """These runs probe the columns from below; only E is met by construction (it is an exact number), and N′ = 2178, III = 8832 of 9392 and the total 34434 are met by the brief's multiset.

**After the reports.** *(R5) and the II part of (R6)* are probed by no multiset of mine. The third referee's test probes them (its `test_cols.py`, outputs in `round20/referee-t20c/`; by its report: 25359 multisets, no failure, 2220 with II not empty in 24 of the 25 rows with three classes and an odd class, none of those columns met); I cite its test and built none of my own. *The third referee's multiset for III of (16,2,2)* (`test_rows20.py named`):

@@OUT:test_rows20-named2.short:400@@

So the column 9392 is MET (Remark III). *The rows as they now stand* (`test_rows20.py changed`: ten pairs with the classes modulo 3 of (8,8,4), (10,6,4), (10,8,2), two times in three (4,4,4,4,4) modulo 5; ASSERTED: the columns and rows after the reports, among them 850 and 1072 of Remark R4′, 6·752 and 6·928, the row 34402, and |S′| ≤ 1056 for (8,8,4) under (4,4,4,4,4)):

@@OUT:test_rows20-changed.out:200@@""")
s = sub(s, "The rows (17,3) and (15,5) are asserted again, as rows, in `test_rows20.py`.", """The rows (17,3) and (15,5) are asserted again, as rows, in `test_rows20.py`.

**After the reports** (`test_pairs20.py p88`, `p106`: Lemma P88′ and Lemma P106′, the same starts and climbs; ASSERTED: at most 752, at most 928):

@@OUT:test_pairs20-p88.out:230@@
@@OUT:test_pairs20-p106.out:230@@

752 is MET; 928 is not (my largest is in the line above; the second referee met 864). Lemma S884's 1056 is probed from far below (the line "(8,8,4) under (4,4,4,4,4)" in (3); the second referee's largest was 72), and so is Theorem R884's 34402.""")
s = s.rstrip('\n') + """

**(6) Clause by clause, as it now stands: asserted by a program of mine? constant met?**

| statement | asserted by | constant |
|---|---|---|
| Tool 2′ | not by itself; through Lemma C20 | – |
| Lemma A15: 924; one level | `test_small20.py a15` | 924 MET |
| Fact E14 | `test_small20.py e14` | signings of fourteen equal signs occur |
| Lemma F7 | `test_small20.py l7` | (an emptiness) |
| C20 (5): 2050; more than 1024 only for the seven lists | `test_n20.py` A3, A5 | 2050 MET; 1024 MET outside |
| C20 (5): T(B, i) at most 128, 96 | A4 | both MET; the two 64 only through A5 (904 = 840 + 64 met) |
| C20 (7): 932 | A6 | not met (924) |
| C20 (7): 306 | after the reports | not met (128) |
| C20 (11): 92; (13): 26; (17): 2 | A6 | 70 (the first referee: 90); 26 MET (its multiset, counted by me); 2 MET |
| N_19 = ∅ | after the reports, family `nineteen` | (an emptiness) |
| N20: 2178, "exactly if" | A1, A7; the converse after the reports | MET |
| N20 (a): 128; kinds 20 and 6; a kind excludes the powers of 7 | A2, A8, A9 | 128, 20, 6 MET; both kinds in one multiset (26) MET |
| N20 (b): the numbers and the cover | A4 | 2178, 2048, 1928, 1920, 1808, 1904 MET; for 1842: 1840 MET |
| N20 (c): 2076; Remark R1: 1906; 2048 with its structures; 2170 | A5; after the reports | 1152 met; 2048 MET; whether 2170 itself was met I did not record |
| Remark R2: 1840 | after the reports | MET |
| (R0), (R1), (R2), (R3), (R4), the rows | `test_rows20.py` | E exact; 9392 of (16,2,2) MET (the third referee's multiset); the others from below |
| (R5); II of (R6) | asserted, but II was empty in every multiset of mine | **NOT probed by me**; the third referee's test |
| Remark R4′: 850, 1072 | `test_rows20.py changed` (the column) | not met |
| L173, L155 | `test_l1715.py`, `test_rows20.py` | from far below |
| P108, P126, P866 | `test_pairs20.py` | not met |
| P88′: 752; P106′: 928 | `test_pairs20.py p88`, `p106` | 752 MET; 928 not met |
| S884: 1056; R884: 34402 | `test_rows20.py changed` | from far below |
| Remark H, Remark 18 | `tables20.py` (the numbers) | – |
"""
open('part3.md', 'w').write(s)
s = open('part4.md').read().rstrip('\n') + """
- **Read since the reports**: the three reports whole. Of the sources, by their first words only: R10's statements of Fact E14 and Fact O; T15's (B5); T16's Lemma N16 (e) and the head of its Remark P86′ (not its proof); N1's (8.3) and (8.4); the names of T12's facts (G) and (H); the head of T19's Remark L7′. Of the first text on (16,2,2) as returned: the statement of its Hypothesis H and one line on H20; of its first referee's report: the two lines with Z_1001. NOT read: T16's proof of Lemma S8 and T17's proof of Lemma S17 (so the second referee's E3 and E4 are not taken); T15's head of Proposition B′, T18's referees' reports, T19's proof (what I say of them is by the referees' word); the second text on (16,2,2) and the text on (8,6,6); the referees' programs and outputs (I counted the multisets that the reports give).
"""
open('part4.md', 'w').write(s)
s = open('part5.md').read()
s = sub(s, "the Rules; the arguments of Lemma L153", "the Rules (with T16: the last item); the arguments of Lemma L153")
s = sub(s, "the numbers and lists for twenty (Lemmas A15, C20, N20, the table); Lemma F7's conclusion for twenty (no structure is left); Fact E14; the set T(B, i)", "the numbers and lists for twenty (Lemmas C20, N20, the table); Lemma F7's conclusion for twenty (no structure is left); the set T(B, i)")
s = s.rstrip('\n') + """
- **After the reports: credits corrected and added.** *Corrected* (the first referee's change 2): Fact E14 is R10's Fact E14; Lemma A15 is T15's Lemma B15 (B5); as returned both stood under "Mine". The numbers n(10) = 10 and ω(9) = 6 for the powers of 7 are R10's Fact O, with the same lists. By the first referee (T19's proof not opened by me): n(13) = 1733 and ω(12) = 932 (powers of 5) and n(9) = 127 and ω(8) = 70 (any e″ prime to 3) stand already in T19's proof; the first step of T(B, i) ("every group at level k lies inside one class c_t") is in T18 and T16. The form of the last bullet of Lemma N20 is that of T18's Remark N18′ (iii), which T18 gives to its first referee. *The Rules* (the third referee's change 6, by its word): by T18's third referee, t_X is T16's row (8,4,4), u_X is T16's row (10,4,2), (R6) follows T16's rows, and (R5) is T15's Lemma S and T17's Lemma S17; so the Rules are T18's, T16's, T15's and T17's. *The referees' statements:* Remarks R1 and R2 are the first referee's; Lemmas P88′, S884, P106′, Theorem R884 and the second half of Remark 18 are the second referee's (the argument of P88′ is that of T16's Remark P86′, by the second referee); Remark R4′, the first half of Remark 18 and Remark III are the third referee's (the device of Remark III, the class one level deeper, is T18's third referee's, by the third referee). *The false clause* of Lemma N20 (a) was found by the first referee, and, alone, by the first referee of the first text on (16,2,2) (`round20/report-referee-r16a1.md`, its item 5.2; its multiset on Z_1001 has the same elements). Remark H is mine.
"""
open('part5.md', 'w').write(s)
s = open('part6.md').read()
s = sub(s, "## 6. What I am least sure of, in the order in which a referee should attack\n\n", """## 6. What I am least sure of, in the order in which a referee should attack

0. **After the reports: what is new and read by nobody; attack these first.** (i) **Theorem R884** closes the row (8,8,4) with 32 to spare and needs 752, 1056 and 2178 exactly. Of its pieces, **Lemma S884** is the weakest: the case P > 128 leans on T16's Lemma N16 (e) and on T12's Lemma N12 by their words as quoted (I read no proof of either), and on "the first live level of 5 of the sixteen is i"; its test is from far below. (ii) **Remark R1**: that more than 762 at 7 forces one of two structures (a list of `tables20.py`); "ε is determined by" the signing of the fifteen, or of the twelve; the 104 and 504 for twelve elements. Other texts lean on this number. (iii) **Lemma P106′**: the three orders of j_6 and j_K, and that only the case (6,2,2) of T18's list exceeds 928. (iv) **Lemma P88′**, **Remark R2** (the four shapes of the class of twelve), **Remark H**. (v) One clause of Lemma N20 (a) was false as returned (the kinds 11 and 13 together); the first referee found it; my test of it was vacuous. The kind 13 in the proof is now in the referee's words.

""")
open('part6.md', 'w').write(s)
s = open('part7.md').read()
s = sub(s, "- **Lemma N20 (c) is crude**:", "- **Lemma N20 (c) is crude** (after the reports: Remark R1 has 1906 for 2076, still far from the 1152 met):")
s = sub(s, "the kinds 11 and 13 of Lemma N20 (a) only in one short run.", "the kinds 11 and 13 of Lemma N20 (a) only in one short run. (After the reports: all three are asserted now; that short run's assertion \"not both kinds\" was vacuous and false.)")
s = s.rstrip('\n') + """
- **After the reports.** *A clause false as returned:* "the kinds 11 and 13 do not occur together" (Lemma N20 (a)); found by the first referee with a multiset on Z_1001, and, alone, by the first referee of the first text on (16,2,2); my proof used (F3) for two primes at once, and my assertion A9 ran on no modulus divisible by 143. *Not taken from the reports:* the second referee's E3 (4544 for eight, six and six by exact levels; the row (8,6,6) would read 34804, still open) and E4 (20796 for III of the row (17,3)): E3 rests on a table that the referee draws from the lines of T16's proof of Lemma S8, E4 on a column of T17's table headed "II outside N"; I read neither proof in the time, so I can vouch for neither step; the statements stay as they were. *Not done:* a test of my own for (R5) and the II part of (R6) (I cite the third referee's); a climb for 1906, 932, 92, 306; a look for 2170; the four open rows. *Slip of process in the revision:* one search command printed a whole source file, because an empty line number reached `sed`; its output was not used.
"""
open('part7.md', 'w').write(s)
print('parts 3 to 7 edited')
