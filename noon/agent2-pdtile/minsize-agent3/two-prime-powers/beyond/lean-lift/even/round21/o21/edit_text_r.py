"""one-off, after the referee's report: the changes 1 to 9 in the parts of the text, the added parts, the assembler"""
def patch(name, reps, add=None):
    s = open(name).read()
    for a, b in reps:
        assert s.count(a) == 1, (name, a[:60])
        s = s.replace(a, b)
    if add: s = s.rstrip('\n') + '\n' + open(add).read()
    open(name, 'w').write(s)
patch('text/p1.md', [
 ("L_(7,l′)(B) := the signings of B bad at some 7^(l′)·5^k (k ≥ 0).", "L_(7,l′)(B) := the signings of B bad at some 7^(l′)·5^k (k ≥ 0). (Added after the referee's report, its change 9: this is narrower than Q3's symbol L_(q,i), the signings bad at any d whose largest prime is q with q^i ∥ d, powers of 3 included; Remark 6.1 is about Q3's wide set, and (B11) below uses it in that wide sense.)"),
 ("W(0) = 1. (For q ≥ 11 a full group has a single element and there is no second full group: 2q > 21.)", "W(0) = 1. For q = 7 the bound is stated for 𝔇 = the powers of 5 (1 included) only. (For q ≥ 11 a full group has a single element and there is no second full group: 2q > 21. The sentence before this bracket was added after the referee's report, its change 6: φ of a group without a single element is defined only for the powers of 5, and as returned the bound was stated for every 𝔇.)"),
 ("*Given: (F1), Lemma G (ii), (iii), the two trivial facts, (8.3), (8.4).* Let B have twenty-one elements and let l be the first live level of 7.", "*Given: (F1), Lemma G (i), (ii), (iii), the two trivial facts, (8.3), (8.4).* (\"(i)\" added after the referee's report, its change 5: step (3) of the proof uses Lemma G (i) twice.) Let B have twenty-one elements and let l be the first live level of 7."),
 ("Lemma G (i), (iii); the bounds ν(r) on |N| of r elements", "Lemma G (i), (iii), and (H) (added after the referee's report, its change 9); the bounds ν(r) on |N| of r elements"),
 ("**Statement 8. Theorem O (outside the setting M).** *Given: all the statements above.*", "**Statement 8. Theorem O (outside the setting M).** *Given: all the statements above, and directly T20's Lemma N20 (2178), which (O2) uses; for eighteen elements T18's Lemma N18 (544), through Lemma S21.* (\"Given\" completed after the referee's report, its change 3; in its words: \"The row (15,3,3) is 207294 + 16·ν′(18), so 245760 for all multisets outside the setting M needs ν′(18) ≤ 2404. T18's Lemma N18 (544) gives it; T19's Lemma C18 (2412) gives 245886.\")"),
 ("- (O1) **215998** if its 3-split is not (19,1,1) (Lemma S21; row by row in the table);", "- (O1) **215998** if its 3-split is not (19,1,1) (Lemma S21; row by row in the table; this needs T18's Lemma N18: with T19's Lemma C18, 2412 for 544, the largest row is 245886, above 245760 and below 248462: added after the referee's report, its change 3);"),
 ("T20's Lemma N20 (a) (twenty elements: at most 128 signings outside F_0 are bad at some e > 1 prime to 15); the three exact counts of part 3.*", "T20's Lemma N20, its first sentence (2178, in the case \"prime to 7, not heavy at 5\": named after the referee's report, its change 4) and its part (a) (twenty elements: at most 128 signings outside F_0 are bad at some e > 1 prime to 15); the exact counts of part 3.*"),
 ("- over all odd moduli prime to 5 lies between **198828 and 199102**;", "- over all odd moduli prime to 5 lies between **198848 and 199102** (as returned: \"198828 and 199102\"; the lower end is the referee's, its change 1; with Proposition E3 below the upper end is 198864);"),
 ("The lower ends are the brief's multiset reduced modulo 4849845/3, 4849845/5, 4849845/7 (counted exactly: part 3). (The 40 between the two ends for 7 are the same 40 as in Proposition X.)", "The lower ends for 3 and for 7 are the brief's multiset reduced modulo 4849845/3 and 4849845/7 (62692 and 234668; reduced modulo 4849845/5 it has 198828). The lower end for 5 is the referee's multiset [36008, 42679, 64351, 68845, 159901, 254050, 260001, 408163, 479407, 508060, 561478, 612535, 734839, 750127, 756079, 757792, 769510, 833266, 836878, 878476, 879763] on Z_969969 = Z_(3·7·11·13·17·19), with 198848 bad signings: by the least divisor 184756 at 3, 12870 at 7, 924 at 11, 252 at 13, 20 at 17, 6 at 19, 20 at 231; it has the classes of the brief's multiset. (All counted exactly by me: part 3.) (The 40 between the two ends for 7 are the same 40 as in Proposition X.) (This paragraph changed after the referee's report, its change 1; as returned: \"The lower ends are the brief's multiset reduced modulo 4849845/3, 4849845/5, 4849845/7 (counted exactly: part 3).\")"),
], add='text/p1add.md')
patch('text/p2b.md', [], add='text/p2add.md')
patch('text/p3.md', [], add='text/p3add.md')
patch('text/p4.md', [], add='text/p4add.md')
patch('text/p5.md', [
 ("- **Lemma C21** is, as far as I can see, mine: (a) is Lemma K for 5 applied as T19's Proposition M1 applies it, to a structure of 7 that is not the single one; (b) is T20's Tool 2′ read at three structures. The observation that the crude bound of the case (O3) is carried by ONE structure of 7, and the multiset of Proposition X, are mine; I did not find 245720 or the structure ((13,3,1^5); 0) for twenty-one in T19, T20 or `apart/` (a search for the numbers 245720, 245760 and 246038 in the texts named in the brief found nothing).", "- **Lemma C21** (changed after the referee's report, its change 2; as returned this item began \"Lemma C21 is, as far as I can see, mine\", and I had searched only T19, T20 and `apart/`). In the referee's words: \"T15's Lemma B15 and T17's Lemma B17 already state \"if B is heavy at 5, |N_7(B)| ≤ 252\" / \"≤ 924\" \"(and if it is heavy at 5 and at 7, N_7(B) = {bad at 7^l})\".\" \"T17's (E7) has the form of (b): \"if B is heavy at 7 (level l): Y_7(B) = ∅ unless u_1, u_2 ∈ T_7\".\" \"(a) is T15's and T17's clause for a structure of 7 that is not the single one, proved through Lemma K; (b) has the form of T17's (E7). Mine: the structure ((13,3,1^5); 0), the numbers 10296, 756, 876, the observation that this one structure carries the crude bound, and the multiset with 245720.\" And: \"None of 245720, 245760, 244960 stands in T19, its referees' reports, T20, T13, `apart/`, T21 or K21.\" (T21's third referee met another multiset with 245720 on the same day: Remark F.) I looked for the clauses in T15 and T17 by one search for the words \"heavy at 5 and at 7\" (both texts have such paragraphs) and did not read them through."),
 ("the number n(12) = 126 (there from T18's Lemma A13 and T19's Remark C18′ (b), which T19 gives to its third referee).", "the number n(12) = 126, which T20 takes from T18's Lemma A13 (corrected after the referee's report, its change 7: the \"C18′\" that T20 cites is T18's Remark, not T19's; as returned: \"there from T18's Lemma A13 and T19's Remark C18′ (b), which T19 gives to its third referee\")."),
], add='text/p5add.md')
patch('text/p6.md', [], add='text/p6add.md')
patch('text/p7.md', [
 ("- **Times, by command.** @@TIMES@@ One instance, one sitting.", "- **Times, by command.** The first program of this folder (`time21.py`) was written at 12:36 UTC on 30 November 2026, the last test output at 13:30 UTC on 30 November 2026, and this text was put together at 13:31 UTC on 30 November 2026. One instance, one sitting. (As returned.) The second sitting, after the referee's report: @@TIMES2@@"),
], add='text/p7add.md')
a = open('assemble.py').read()
x = "for part in ('p0', 'p1', 'p2a', 'p2b', 'p3', 'p4', 'p5', 'p6', 'p7'):"
assert a.count(x) == 1; a = a.replace(x, "for part in ('p0', 'p1', 'p2a', 'p2b', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8'):")
x = "    if '@@SRCH133@@' in s:"
assert a.count(x) == 1
a = a.replace(x, """    if '@@TESTD@@' in s: s = s.replace('@@TESTD@@', many('test-o21d-*.out'))
    if '@@X2412@@' in s: s = s.replace('@@X2412@@', open('x2412.sentence').read().strip())
    if '@@TIMES2@@' in s:
        import os, time
        fmt2 = lambda t: time.strftime('%H:%M UTC on %d %B %Y', time.gmtime(t))
        s = s.replace('@@TIMES2@@', 'its first program (`tab21d.py`) was written at %s, its last test output at %s, and the text was put together again at %s.' % (fmt2(os.path.getmtime('tab21d.py')), fmt2(max(os.path.getmtime(n) for n in glob.glob('test-o21d-*.out'))), fmt2(time.time())))
""" + x)
open('assemble.py', 'w').write(a)
print('text parts and assembler changed')
patch('text/p3.md', [
 ("(the three lower ends of Corollary P; the second is a case of (O3) in which 7 has no live level)", "(the lower ends of Corollary P for 7 and for 3, and for 5 its lower end as returned, which the referee's multiset has since replaced: \"Tests added after the referee's report\" below; the second is a case of (O3) in which 7 has no live level)"),
])
