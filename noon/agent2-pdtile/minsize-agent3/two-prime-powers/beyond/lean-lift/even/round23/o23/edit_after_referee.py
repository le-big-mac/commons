"""Role O23, after the referee's report.  One-off edit of the parts of the text (text/p1.md to p7.md) and of
assemble.py: the report's required changes 1 to 7 at their places, the added statements (text/p1b.md), their proofs
(text/p2c.md), the tests added (part 3), the parts 4 to 7 brought up to date, the new part 8 (text/p8.md)."""
import re
def patch(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
patch('text/p1.md', [
 ('Lemma B15 (fifteen: |N| ≤ 1204; its (B5): |P5| ≤ 924).', 'Lemma B15 (fifteen: |N| ≤ 1204; its (B5): |N_5(B)| ≤ 924; changed after the referee\'s report, its change 5: as returned "|P5| ≤ 924", which is what the bridge under "The numbers" below makes of it).'),
 ('None of these rows is near the top of the table.', 'None of these rows is near the top of the table. (Added after the referee\'s report, its change 3: 57604 and 219190 stand only in the round\'s brief; with T18\'s and T20\'s own proved 57898 and 220314 the rows (18,5), (18,3,2), (20,3) read 701050, 720810, 678494, still far below the top.)'),
 ('and P_7(R) is the largest product of W_7 over the partitions of R (P_7(0) = 1). The largest value', 'and P_7(R) is the largest product of W_7 over the partitions of R (P_7(0) = 1), and upper7(s, R) := 0 if no class modulo 7^l has seven elements. (The last clause was added after the referee\'s report, its change 1: as returned the formula was not the function that `tab23.py` computes, which has the line "0 if max(s) < 7 and R < 7"; no number changes.) The largest value'),
 ('(b_0 a fixed element of S_5); K(D) = ∅ if b ∈ S_5; |K(D)| ≤ 3466;', '(b_0 a fixed element of S_5), and K(D) := ∅ if b ∈ S_5 (part of the definition since the referee\'s report, its change 6; as returned a clause of the statement); |K(D)| ≤ 3466;'),
 ('(F1) in both directions; (F2); Lemma E23 (a), (d).*', '(F1) in both directions; (F2); Lemma E23 (a), (b), (d); the step of Lemma L23 (a).* ("(b)" and the step of Lemma L23 (a) added after the referee\'s report, its change 3.)'),
 ('Tool 1, Tool 2‴ with its numbers, (8.2) to (8.8), Lemma N, N12, N14.*', 'Tool 1, Tool 2‴ with its numbers, (8.2) to (8.8), Lemma N, N12, N14; Lemma E23 (d), (H), T13\'s A7, T15\'s A9, T17\'s A11 (added after the referee\'s report, its change 3: they enter tb and the shape (4,3^6)).*'),
 ('(T20\'s set, Lemma C20 (5))', '(T20\'s set of its Lemma C20 (5) with P5(c) for N(c): so since the referee\'s report, its change 2; as returned "T20\'s set")'),
 ('ν(19) = 16668, ν(21) = 62838; ν′(r) = 0, 0, 0, 0, 2, 8, 34, 136, 544, 2178 for r = 2, 4, …, 20,', 'ν(19) = 16668, ν(21) = 62838 (O21\'s Lemma B21); ν′(r) = 0, 0, 0, 0, 2, 8, 34, 136, 544, 2178 for r = 2, 4, …, 20 (the last from T20\'s Lemma N20; these two sources named after the referee\'s report, its change 3),'),
 ('- (O1) **798668** if its 3-split is not (21,1,1) (Lemma S23; row by row in the table);', '- (O1) **798668** if its 3-split is not (21,1,1) (Lemma S23; row by row in the table; added after the referee\'s report, its change 3: the row (21,2) rests on β(21) from T21\'s Theorem 1, and it stays at most 798668 only for 2^21·β(21) ≤ 280401);'),
 ('it is below 947100 exactly if X ≤ **42152**, and it is 936492 exactly if X ≤ **31546**.', 'it is at most 947098 exactly if X ≤ **42152** (as returned: "below 947100 exactly if", which is exact only for even X: the referee\'s change 6), and it is 936492 exactly if X ≤ **31546**.'),
 ('and 237838 occurs (the brief\'s multiset reduced: part 3).', 'and 237838 occurs (the brief\'s multiset reduced: part 3). (After the referee\'s report: 237842 occurs, Proposition R1.)'),
 ('- over all odd moduli prime to 3 lies between **237838 and 237866**;', '- over all odd moduli prime to 3 lies between **237842 and 237866** (as returned: "237838 and 237866"; the lower end is the referee\'s, Proposition R1: changed after the report);'),
 ('The lower ends are the brief\'s multiset reduced modulo 111546435/3, /5 and /7 (counted exactly: part 3).', 'The lower ends for 5 and for 7 are the brief\'s multiset reduced modulo 111546435/5 and /7 (758570 and 894964; reduced modulo 111546435/3 it has 237838); the lower end for 3 is the referee\'s multiset of Proposition R1 (all counted exactly: part 3). (This sentence changed after the referee\'s report.)'),
])
open('text/p1.md', 'a').write(open('text/p1b.md').read())
patch('text/p2.md', [
 ('upper7 is 0 there, and it is 0 whenever s has a 1, since W_7(1) = 0.)', 'upper7 is 0 there, by the definition as it stands since the referee\'s report, its change 1; and it is 0 whenever s has a 1, since W_7(1) = 0.)'),
 ('so the whole sum is 0 at y, and ε is bad at e: II ⊂ N(B).', 'so the whole sum is 0 at y, and ε is bad at e: II ⊂ N(B). (This is T15\'s Remark S′ (2): credit restored after the referee\'s report, its change 4.)'),
 ('- (a,b,c), all at least 2, exactly one odd (c, say): ', '- (a,b,c), all at least 2, exactly one odd (c, say; the sum 23 is odd, so one or three sizes are odd: O21\'s sentence, restored after the referee\'s report, its change 6): '),
 ('an odd number of at most twenty-one elements (ν(21) in the row (19,2,2));', 'an odd number of at most twenty-one elements (ν(21) gives the column II of the nine rows (x,y,2): so since the referee\'s report, its change 6; as returned "ν(21) in the row (19,2,2)");'),
])
open('text/p2.md', 'a').write(open('text/p2c.md').read())
patch('text/p3.md', [
 ('and it shows that the shape (4,3^6) is not empty outside "sum 0").', 'and it shows that the shape (4,3^6) is not empty outside "sum 0"; after the referee\'s report, its change 7: my design gives 128, and the referee\'s design, with every class of three inside r_0, carries 1458 = 2·3^6 signings bad at 35 outside sum 0, the largest number possible: Remark R7 and Proposition R4 (a)).'),
 ('the three lower ends counted (`time23.py`) |', 'the lower ends counted (`time23.py`; since the report the one for 3 is the referee\'s multiset, `recount_r.py`) |'),
])
open('text/p3.md', 'a').write('''

### Tests added after the referee's report

**The referee's three multisets counted by me** (`recount_r.py`, `recount-r.out`; the same counter, `lib19.py`):

@@FILE:recount-r.out@@

**The numbers of the added statements** (`tab23r.py`, `tab23r.out`; `tab23.py` is not changed; `check_numbers.py` now also asserts the three rows and the 280401 of the report's change 3):

@@FILE:tab23r.out@@

**The added statements on multisets counted exactly** (`test_o23.py` as changed by `edit_test3.py`; the program as returned is kept as `test_o23.as-returned.py`). It asserts in addition, in every multiset, what its line "ADDED AFTER THE REPORT" says, and has four families more: `h7n5` (the referee's multiset on Z_35 of Proposition R2, with at most two residues modulo 5 changed), `ref43` (the referee's twenty-two elements of Remark R7 as D, on Z_105, at times with one residue modulo 5 changed), `r1553` (3-split (15,5,3), the class of fifteen with the class of three in T18's heavy classes modulo 5), `p3r` (the referee's multiset of Proposition R1 reduced to a modulus prime to 3, at times with one residue changed). Its run (the first line, the line of the added assertions and the line of the largest values; the whole output is in the file; no assertion failed):

@@RLINES:test-o23r-41.out@@

@@METR@@
''')
patch('text/p4.md', [
 ('By the brief Lemma N20 was read by T20\'s first referee.', 'By the brief of round 21, as O21\'s part 4 quotes it, Lemma N20 was read by T20\'s first referee (so since the referee\'s report, its change 6: that sentence stands in the round-21 brief, not in this round\'s).'),
])
open('text/p4.md', 'a').write('''- **After the referee's report** (added): the report (`../report-referee-o23.md`): read whole; of the referee's folder nothing opened. T18's Lemma C18 (5): statement read at the source ("|N_5(B) \\ F_0(B)| ≤ 512"), proof not; it carries Proposition R2. T23 as returned (`../t23/result.as-returned.md`): part 0 and the statements of H(X), Rule R7′, its Lemmas L23, B23, D23, C22, S23 and Theorem 1; K23 as returned: part 0 and the definition of the setting M; N22 as returned: the statements of its Lemmas C22 and N22 and of its Remark D; the report of T23's third referee: its lines on O23; no proof of T23, K23 or N22 read. N22's Lemma N22 is used in Statement 19 only, as a "Given".
''')
patch('text/p5.md', [
 ('both are settled here by (N11) and W: they carry at most 2 signings and none)', 'both are settled here by (N11) and W: they carry no signing and at most 2; the order corrected after the referee\'s report, its change 6)'),
])
s = open('text/p5.md').read(); a = s.index('- **Lemma N22c:** the set T(D, i) is T20\'s'); b = s.index('- **Corollary P23** has the form')
new = ('- **Lemma N22c** (changed after the referee\'s report, its change 2, in its words): it "is a carrying over of T20\'s proof of Lemma C20, more than part 5 says." "(7): the rule t(r, s), the case "all sizes even", and the way out through a subclass of eight stand in T20\'s proof for q = 7." "(5): the containment in T(B, i) and the product over classes are T20\'s steps (α), (γ), (δ)." "New in O23: the subclass of ten, R ≤ 8, the shape (4,3^6), the union bound over all partitions, and the numbers 9932, 4380, 23504." The set is T20\'s set with P5(c) for N(c). (As returned this item gave "the putting together for twenty-two and the numbers" as mine "as far as I looked"; I wrote the part (7) without T20\'s proof and have still not read it.) The rule "none outside sum 0 if all sizes are even" is also in T19\'s program `tab19.py` (`nosingle7`, `outside_sum0`) for eighteen elements. The role N22 of this round has the sharp form (8206); I have read its statement since.\n'
       '- **Credits that this text dropped or understated** (added after the referee\'s report, its change 4, in its words): ""(a,b): II ⊂ N(B)" is T15\'s Remark S′ (2). O21\'s referee had it restored there; O23 drops it again." "Lemma E23 (a)\'s heavy case goes back to N1\'s Lemma 4 through T19\'s (E5) and T13." "Lemma E23 (b)\'s device is T13\'s, T15\'s and T17\'s (E7) with 5 and 7 exchanged. What O23 adds is the heavy prime 5 with cofactor 7^a and B19 (B7) as the bound." ""(3^7) is O21\'s": T21\'s Rule R7 has it too." "T23\'s Lemma C22 makes the same move as E23 (b) in this round, independently." I did not open T15\'s Remark S′, N1\'s Lemma 4 or the (E7) of T13, T15, T17.\n'
       '- **The statements added after the report** (Statements 12 to 17, Remark R7) are the referee\'s: the multisets of R1, R2 and R7 (R7\'s design is its copy\'s, "unread by anyone else"), the numbers 49132, 5400, 19066, 933720, 753920 and each argument in a line. Mine in them: the writing out; the proof that nineteen elements have at most 3432 signings at pure powers of 7 (T23\'s Lemma C22 has that number; I did not read its proof); the proof of 1458 for the shape (4,3^6) (T23\'s Rule R7′ has that number; I did not read its proof) and of the parity step (the referee names it T20\'s; I did not read T20\'s proof); Theorem O23′ as a putting together; the tests. Statement 19 and Remark F are mine, at the coordinator\'s request; the pairs of Remark F are the two referees\'.\n')
open('text/p5.md', 'w').write(s[:a] + new + s[b:])
open('text/p6.md', 'a').write('''11. **The statements added after the report** (read by nobody as written), in the order in which I would attack them. (i) Proposition R4 (a), the proof of 1458: the structure of seven elements at a power of 5 (one live level; (1^5) with two further elements, or (3,1^4)), the subclass Q_j, and the case of a signing with t = ±3; the test asserts 1458 for every D with that shape, the referee's design among them. (ii) Proposition R4 (b), the parity step. (iii) Proposition R2: that n(17) enters only the structure ((17,1^6); 0), and T18's Lemma C18 (5), whose proof I did not read. (iv) Proposition R3: one level of 7 for nineteen elements. (v) Statement 19 rests on N22's Lemma N22, a statement of another text of this round, read by one referee at one look. (vi) Remark F leans on statements of T23, K23 and N22 that I read without their proofs, and on the pairs of the two referees.
''')
patch('text/p7.md', [
 ('(28, 404 and 146 are left);', '(28, 404 and 146 are left; since the report 24 for the moduli prime to 3);'),
])
ret = [l for l in open('result.as-returned.md').read().split('\n') if l.startswith('- **Times, by command.**')]; assert len(ret) == 1
s = open('text/p7.md').read(); assert s.count('- **Times, by command.** @@TIMES@@') == 1
s = s.replace('- **Times, by command.** @@TIMES@@', '''- **After the referee's report** (added; read by nobody). Done in a second sitting of about an hour: the seven required changes, the statements R1 to R7 with their proofs and tests, Theorem O23′, Statement 19, Remark F, part 8. *Not done:* the referee's reading of T16's Lemma N16 for 38994 in place of 39018; a comparison of my table of rows with T23's row by row; more tests of the clauses that the report names as barely tested (|N′(D)| on moduli prime to 5; three levels of 7 with signings outside sum 0); the exact largest count outside the setting M, which stays between 936346 and 936492 (the referee counted all candidates of Proposition X's kind and searched on the full modulus, and found nothing above 936346). *Process:* the test program was changed once more (`edit_test3.py`; the program as returned is `test_o23.as-returned.py`); as far as I can tell from my commands, at most two of my Python processes ran at any time in this sitting.
''' + ret[0] + ' (As returned.) @@TIMES2@@')
open('text/p7.md', 'w').write(s)
# assemble.py: nine parts, the frozen times of the first sitting, two markers more
s = open('assemble.py').read()
for old, new in [
 ("for k in range(8)) + '\\n'", "for k in range(9)) + '\\n'"),
 ("    if kind == 'TIMES': return times\n", "    if kind == 'TIMES2': return 'The second sitting, after the referee\\'s report: its first program (`tab23r.py`) was written at %s, its last test output (`test-o23r-41.out`) at %s, and the text was put together again at %s.' % (utc('tab23r.py'), utc('test-o23r-41.out'), time.strftime('%H:%M UTC on %d %B %Y', time.gmtime()))\n    if kind == 'RLINES':\n        ls = short(open(parts[1]).read()).rstrip('\\n').split('\\n')\n        return block('\\n'.join([ls[0]] + [l for l in ls if l.startswith(('  ADDED AFTER THE REPORT', '  the largest met'))]))\n    if kind == 'METR': return open('text/metr.md').read().rstrip('\\n')\n"),
]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('assemble.py', 'w').write(s)
print('parts and assemble.py edited')
