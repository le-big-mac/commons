"""Makes result.md from result.as-returned.md: the changes after the two referees' reports (part 8 of the text lists them).
Every replacement is checked (the old words must stand exactly once) and recorded in revision-log.txt.
usage: revise.py MINUTES_OF_THE_REVISION"""
import sys, re
minutes = sys.argv[1]
src = open('result.as-returned.md').read(); txt = src; log = []
def rep(old, new, name):
    global txt
    assert txt.count(old) == 1, (name, txt.count(old))
    txt = txt.replace(old, new); log.append('== %s\n--- old\n%s\n--- new\n%s\n' % (name, old, new))
def seg(start, end, new, name):
    global txt
    assert txt.count(start) == 1, (name, 'start', txt.count(start))
    a = txt.index(start); b = txt.index(end, a + len(start)); old = txt[a:b]
    txt = txt[:a] + new + txt[b:]; log.append('== %s\n--- old\n%s\n--- new\n%s\n' % (name, old, new))
ra = open('../report-referee-t12a.md').read(); rb = open('../report-referee-t12b.md').read()
V1 = 'I found no gap in my part: Lemma R, Lemma N12, the facts (G), (H), (γ), the row (8,2,2), Corollary B and Remark B′ all hold, and no number changes. No multiset among those I counted has more than 1078 bad signings or exceeds the number of its row. The required changes are wording, one "Given" line and credits.'
V2 = 'I found no gap, no wrong number and no multiset that exceeds a row or 1078. Every statement of my part holds as written, given the quoted statements of Q3 and N1 as they stand there.'
assert V1 in ra and V2 in rb
a = rb.index('Larger than the text\'s "largest met":'); b = rb.index('All are below their rows.', a)
LARGER = rb[a:b].strip().split('\n', 1)[1].strip()
# ---------- the new tests: lines of the output files
def keep(fn):
    """the lines of an output file that the text shows: all of a file without the section of the added statements; otherwise the
    head, of the earlier assertions only the count, the rows (8,2,2) and (10,1,1) and the failures, and the whole section of the added statements"""
    lines = open(fn).read().splitlines(); has = any(l.startswith('  -- the added') for l in lines); out = []; tail = False
    for l in lines:
        if l.startswith('  -- the added'): tail = True
        if not has or tail or not l.startswith('  '): out.append(l[:520]); continue
        if re.match(r"^  (multisets\s+\d+$|\(8,2,2\) multisets with II' nonempty|multisets with exactly 154 beyond|FAILURES|above 154|\(8,2,2\): largest)", l) or l.startswith('   (8, 2, 2)') or l.startswith('   (10, 1, 1)'):
            out.append(l[:520])
    return '\n'.join(out)
aft = ['after-named.out', 'after-ex45.out', 'after-famC-51.out', 'after-famC2-55.out', 'after-randx-52.out', 'after-row1011-54.out']
n12 = 0; f12 = 0
for fn in aft:
    t = open(fn).read(); assert 'seconds:' in t, fn
    n12 += int(re.search(r'^  multisets\s+(\d+)$', t, re.M).group(1))
    f12 += int(re.search(r'^  FAILURES: (\d+)', t, re.M).group(1)) + int(re.search(r'FAILURES of the added assertions: (\d+)', t).group(1))
t = open('after-r11b-53.out').read(); assert 'seconds:' in t
n11 = int(re.search(r'^  multisets\s+(\d+)$', t, re.M).group(1)); f11 = int(re.search(r'^  FAILURES: (\d+)', t, re.M).group(1))
AFTERLINE = ('%d multisets of twelve elements in six further runs (the named multisets, among them the first referee\'s with 1046; all multisets on Z_45 with (1) and (2) at the first levels; two built families for Theorem C; built and random ones for Lemma N12; a family for the row (10,1,1)), each against Theorem C, the additions to Lemma N12 and all the earlier assertions: failures %d; (8.11) with 92 on %d multisets of eleven elements: failures %d.' % (n12, f12, n11, f11))

# ---------- head and part 0
rep('# Twelve elements: β(12) = 539/2048, with a proof (role T12)\n',
    '# Twelve elements: β(12) = 539/2048, with a proof (role T12)\n\n*Revised after the reports of two referees (one look each); what was changed is listed in part 8 and marked where it\nstands. The copy as the referees read it is `result.as-returned.md`.*\n', 'head')
rep('  its class of eight attains β(8) (Corollary B, Remark B′; necessary conditions, not claimed sufficient).\n',
    r'''  its class of eight attains β(8) (Corollary B, Remark B′: necessary conditions; as the text as returned listed them
  they are not sufficient). Added after the first referee's report: Theorem C, which is the referee's, says exactly
  which multisets have 1078 (its conditions (1), (2), (3)), and that under the first two the number is 1046 + 4c.
''', 'part 0, the bullet on (8,2,2)')
seg('- **Status.** On paper;', '- **Tests** (part 3;',
    r'''- **Status.** On paper; written by one instance in about 56 minutes. **Readings so far:** two referees, fresh
  instances, each alone and each briefed to assume that the text is wrong; one look each so far. The first read the
  row (8,2,2) with Lemma R, Lemma N12, Corollary B and Remark B′; its verdict, in its words: "''' + V1 + r'''"
  The second read the eighteen other rows with Lemmas 7s, 9, X and (8.11); its verdict, in its words: "''' + V2 + r'''"
  Their reports are `../report-referee-t12a.md` and `../report-referee-t12b.md`; what each did not read or check is its
  part 5 (by these: neither refereed the other's part, neither reran my programs, and neither recounted the
  fourteen-element multiset of part 7). **The changes made after their reports (part 8; among them Theorem C, the
  additions to Lemma N12, the new proof of Lemma 9 (a) and (8.11) with 92) have been read by nobody yet.**
  The text rests on statements of two earlier texts taken as given (part 4 says which, and that I checked none of them
  line by line). Every row rests on N1's Lemma T and on items of its Lemma 8. With no slack are used, in the row
  (8,2,2): β(8) = 39/128 and "N′ of ten elements has at most 2 signings". The row (6,4,2) (152, attained) uses (8.4),
  (8.6), (8.8), β(6) = 11/32 and Lemma N12 with a room of 2 signings; the row (4,4,4) (138, attained) rests on (8.8).
  (These last three sentences were reworded after the second referee's report, which found that the text understated
  what is used with no slack.)
''', 'part 0, Status')
rep('  my own proof, and for twelve elements only Z_9 and Z_15 are exhausted.\n',
    '  my own proof, and for twelve elements only Z_9 and Z_15 are exhausted.\n  Added after the referees\' reports (part 3, at its end): ' + AFTERLINE + '\n', 'part 0, Tests')

# ---------- part 1
rep('Proposition 3 with its\nproof (the relations (R1), (R2) and the case of one occupied class), the values E3(4) = 0, E3(5) = 3/16,\nE3(7) = 5/32 and Remarks 3.2, 3.3 (§2)',
    'Proposition 3 with the values E3(5) = 3/16,\nE3(7) = 5/32 and Remarks 3.2, 3.3 (§2)', 'Given list, Q3')
rep('Lemma 3 (a), (b); Lemma 5 (six elements on a power of 3); Theorem 1 (β(9) = 3/16', 'Lemma 3 (a), (b); Theorem 1 (β(9) = 3/16', 'Given list, N1')
rep('and, for Remark B′ alone, the list of cases in the proof of Lemma N. Nothing else. Each is used as it stands there and for the object named.',
    r'''and, for Remark B′ (and through it for the "only if" of Theorem C), the list of cases in the proof of Lemma N. Nothing else.
Each is used as it stands there and for the object named. (Changed after the second referee's report: with its
one-line proof of Lemma 9 (a) the text no longer uses the proof of Proposition 3, E3(4) = 0 or N1's Lemma 5, which
stood in this list.)''', 'Given list, end')
rep("*Given: Proposition 3 with its proof (the relations (R1), (R2)), E3(4) = 0,\nRemarks 3.2, 3.3, N1's Lemma 5, Lemma 2, Lemma 3 (a), Theorem 1.* Let A have nine elements.",
    r'''*Given: for (a), (F1) alone; for (b), N1's Lemma 2,
Lemma 3 (a), Theorem 1. (Changed after the second referee's report, whose proof of (a) is taken: the text as returned
had here Proposition 3 with its proof, E3(4) = 0, Remarks 3.2, 3.3 and N1's Lemma 5.)* Let A have nine elements.''', 'Lemma 9, Given')
seg('**(8.11) (eleven elements; divisors prime to 3).**', '**Lemma N12 (twelve elements; divisors prime to 3).**',
    r'''**(8.11) (eleven elements; divisors prime to 3).** *Given: (F2), (F3), (F1), Lemma G, Remark 6.1, (8.6), N1's
Lemma 3 (b).* For eleven elements N(A) has at most 92 signings of 2048. (Changed after the second referee's report: the
text as returned had 94, with "Given: (F2), (F3), (F1), Remark 6.1, N1's Lemma 3 (b)". The 92 and its proof are the
referee's (its change 4, offered); 92 is attained (part 3).)

''', '(8.11), statement')
rep('(8.2), (8.3), (8.4),\n(8.5), (8.7).* For twelve elements', '(8.2), (8.3), (8.4),\n(8.5).* For twelve elements', 'Lemma N12, Given')
rep('modulo 5^(i_1) has at least 6; so one of the two is empty.\n',
    r'''modulo 5^(i_1) has at least 6; so one of the two is empty.
(Added after the first referee's report, this sentence in its words:) N_5 = ∅ if 5 has no live level, N_7 = ∅ if 7 has
none; without a live level of 5 read 7^l for 7^l·5^(i_1). (Two things that the proof gives and the statement as
returned did not say, by the referee's remark; proved under "Exactness" at the end of the proof:) no signing outside
F_0 is bad at 7^l alone, so N_7 = {bad at 7^l·5^(i_1)} \ F_0; and the numbers are exact: |N_5| is 8, 6, 4, 4 for the
four structures of level i_1 "one group (4,2,2,2,2)", "the groups (3,1,1,1,1) and (1,1,1,1,1)", "a group (2,2,2,2,2)
and two further elements that are one subclass of another group", "two groups (1,1,1,1,1) and two further elements
that are one subclass of a third group", and 0 for every other structure; |N_7| is 0, 4 or 6; so |N′(B)| is 0, 4, 6
or 8. (The "Given" line had (8.7), which the proof does not use; taken out after the first referee's report.)
''', 'Lemma N12, statement')
rep('| (10,1,1) | 94 | 0 | 102 |', '| (10,1,1) | 92 | 0 | 100 |', 'Theorem A, the row (10,1,1)')
rep('**β(12) = 539/2048.** (I do not claim that the numbers of the other rows are attained; part 3 says which were met.)\n',
    r'''**β(12) = 539/2048.** (I do not claim that the numbers of the other rows are attained; part 3 says which were met.)
(Changed after the second referee's report: the row (10,1,1) read 94 and 102 in the text as returned; with the 92 of
(8.11) it reads 92 and 100. No other row is changed. The 92 of II is met by a multiset built for it: part 3, at its end.)
''', 'Theorem A, note on the row (10,1,1)')
assert re.search(r'\(10, 1, 1\)\s+\d+\s+92 \( 92\)', open('after-row1011-54.out').read())
seg('**Corollary B (what a multiset with 1078 must look like;', '**Remark B′ (one more necessary condition;',
    r'''**Corollary B (what a multiset with 1078 must look like; necessary conditions. As the text as returned listed them
they were not sufficient; changed after the first referee's report; what is sufficient is in Theorem C).** *Given:
Theorem A with its proof, Lemma N12.* If a multiset of twelve elements has 1078 bad signings, then its 3-split is
(8,2,2); its first live level of 5 has structure ((4,2,2,2,2); 0) and N′(B) has exactly 8 signings; III \ F_0 has
exactly 32 signings, so the class of eight has exactly 8 bad signings outside its own F_0 (it attains β(8)); exactly 2
signings are bad at some 3^(j_0)·e, e > 1 prime to 3, without being bad at 3^(j_0) or having sum 0; and the four sets
(112 with three equal sums ±2, these 2, the 32 of III, the 8 of N′) are pairwise disjoint. Every multiset of twelve
elements without 1078 bad signings has at most 1076, and 1076 is attained: by the multiset on Z_315 that the brief gives and,
by the first referee's report, by [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20] on Z_45, where the class of four lies
inside the eight (both recounted in part 3). (The text as returned had "III \ F_0 has 32 signings" only inside the
clause on the four sets, and read "Every other multiset of twelve elements has at most 1076".)

''', 'Corollary B, statement')
rep('3-split (as in the multiset on Z_45).\n',
    r'''3-split (as in the multiset on Z_45).

**Theorem C (which multisets have 1078). ADDED AFTER THE FIRST REFEREE'S REPORT; the statement and the argument are
the referee's (its change 1), the argument written out and checked line by line by me; read by nobody yet.** *Given:
Theorem A with the proof of its row (8,2,2); Lemma N12; Lemma T; (F1), in both directions; (F2); (8.2), (8.8);
β(8) = 39/128; and, for the "only if" of (b) alone, Corollary B and Remark B′ (so the list of cases in the proof of
N1's Lemma N).* Let B be a multiset of twelve elements on an odd modulus n. Three conditions:
(1) the 3-split of B is (8,2,2), with classes C_8, P, P′ modulo 3^(j_0);
(2) for some i all of B lies in one class modulo 5^(i−1), and its classes modulo 5^i are P ∪ P′ and four classes of two;
(3) C_8 has 8 bad signings outside F_0(C_8), each bad at some divisor d of n modulo which the two elements of P are
congruent and the two elements of P′ are congruent.
(a) Under (1) and (2) the number of bad signings of B is exactly 1046 + 4c, where c is the number of bad signings of
C_8 outside F_0(C_8) that are bad at some divisor d of n modulo which the two elements of P are congruent and the two
elements of P′ are congruent (c is even and at most 8).
(b) B has 1078 bad signings if and only if (1), (2) and (3) hold.
The referee's example that the conditions of Corollary B and Remark B′ without "III \ F_0 has 32 signings" are not
sufficient: [5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38] on Z_45 has (1), (2), c = 0 and 1046 bad signings (one
element of the pair {22, 22} of the multiset on Z_45 is moved to 37: the same class modulo 3 and modulo 5, another
class modulo 9, so III is empty). Recounted in part 3.
''', 'Theorem C, statement')

# ---------- part 2
seg('**Proof of Lemma 9.** (a) X(A) depends', "(b) Bad(A) = X(A) ∪ L_5 ∪ L_7 (N1's Lemma 2)",
    r'''**Proof of Lemma 9.** (a) (The second referee's proof, its change 3, checked by me. It replaces my list of the twelve
partitions of 9 by the cases of Proposition 3, which stands in `result.as-returned.md` and which the referee checked
case by case, by its report.) By (F1) with x = 1, a signing bad at 3^i, i ≥ 1, has in every class modulo 3^(i−1) three
equal subclass sums. So every such class, and the whole, has a sum divisible by 3. For nine signs a sum that is odd
and divisible by 3 is ±3 or ±9, and ±9 is nine equal signs.
''', 'Lemma 9 (a), proof')
seg('**Proof of (8.11).** Eleven signs', '**Proof of Lemma N12.**',
    r'''**Proof of (8.11)** (with 92: the part on the prime 7 is the second referee's, its change 4, written out; the rest
as returned). Eleven signs do not add up to 0, so by (F2) a signing of N(A) is bad at some e′ > 1, 3 ∤ e′, all
of whose levels are live; its primes are 5, 7, 11 (F3). If the largest is 11 the signing is in L_11(A): at most 2
signings of 2048 (N1's Lemma 3 (b): 1/1024). If it is 5: e′ = 5^i with i the first live level (Remark 6.1), and the
signing is bad at 5^i. If that level has structure ((7,1,1,1,1); 0), by (F1) with x = 1 this is "the four single
elements have one sign v, the seven add up to v": 2·35 = 70 signings. Otherwise it lies in L_5(A), at most 66
(33/1024, N1's Lemma 3 (b)). If the largest prime is 7: e′ = 7^l·5^k, l the live level of 7, k ≥ 0, and the signing
lies in L_7(A). If level l does not have structure ((5,1^6); 0), L_7(A) has at most 18 signings (9/1024, N1's
Lemma 3 (b)). If it has, let x have order 5^k: by (F1) with p = 7 the one group, A, is flat at x; by (G) the six single
elements have one sign v, and for one of them, b_0, and the subclass T of five, (ε|T, −v) is a signing of the six
elements T ∪ {b_0} that is bad at 5^k; so it lies in N(T ∪ {b_0}) ⊂ F_0 (8.6), that is σ(T) = v: at most 2·10 = 20
signings. Together at most 70 + 20 + 2 = 92. (The text as returned took 22 for the prime 7, from N1's Lemma 3 (b)
alone, and had 94.) ∎

''', '(8.11), proof')
rep('for R = 2 the two are one subclass\nwith opposite signs, and for R = 5', 'for R = 2 the two are one subclass\nwith opposite signs (8.2), and for R = 5', 'Lemma N12, proof, (8.2) marked')
rep('one of the two is empty, and the counts follow. ∎\n',
    r'''one of the two is empty, and the counts follow.
*Exactness (added after the first referee's report, which noted that the proof gives it).* (F1) holds in both
directions. *N_5:* a signing is bad at 5^(i_1) exactly if every group at level i_1 has five equal sums of signs, and
(1a), (1b) list every way in which this happens outside F_0. So |N_5| is exactly 8 for one group (4,2,2,2,2); 4 for a
group (2,2,2,2,2) with two further elements that are one subclass of another group; 4 for two groups (1,1,1,1,1) with
two further elements that are one subclass of a third group; 6 for the groups (3,1,1,1,1) and (1,1,1,1,1); and 0 for
every other structure of level i_1 (also when the two further elements are not one subclass: an element alone in a
subclass of a group that is not full has sum ±1, not 0). *N_7:* in each of (i) to (iv) k ≥ 1 was shown; so no signing
outside F_0 is bad at 7^l alone, and N_7 = {bad at 7^l·5^(i_1)} \ F_0. Let x have order 5^(i_1); a signing is bad at
7^l·5^(i_1) exactly if every group at level l of 7 is flat at x. In (i) this says: the six single elements are
congruent modulo 5^(i_1) and have one sign v, and η = (ε|T, −v) is bad at 5^(i_1) for A, that is, every group of A
at level i_1 has five equal η-sums ((F1) for A, x = 1). If the six are not congruent, N_7 = ∅. If they are, every such
η gives one ε (v = −η(b_0)), so |N_7| is the number of such η: 6 if A is one group (3,1,1,1,1), 4 if A is a group
(1,1,1,1,1) with its other two elements in one subclass of another group, 0 otherwise. In (ii) in the same way: 0
unless the five single elements are congruent modulo 5^(i_1) and T_4 ∪ {b_0} is a full group (1,1,1,1,1) at level i_1;
then ε = −v on T_4, and every class of T_3 ∪ {b_0} modulo 5^(i_1) must have sum 0 under (ε|T_3, −v): 2·3 = 6 signings
if the four are congruent, 2·2 = 4 if one element of T_3 is congruent to b_0 and the other two to each other, 0
otherwise. In (iii): 4 if the six single elements are congruent modulo 5^(i_1), T_4 ∪ {b_0} is a full group at level
i_1 and the two outside elements are congruent modulo 5^(i_1); 0 otherwise. In (iv): 4 if the seven are congruent
modulo 5^(i_1) and the five outside are a full group at level i_1; 0 otherwise. (In each case the conditions named
are also sufficient for the groups to be flat: for a full group (1,1,1,1,1) at level i_1 with elements c_1, …, c_5 the
sum of the x^(c_t) is 0, so the slice of T_4 with the signs −v is v·x^(b_0), and the slice of five outside elements
with equal signs is 0. And the signings are outside F_0: their sums are 7v + 5w in (i) and (iv), w the sign of the
common η-sum or of the five outside, and 2v in (ii) and (iii).) So |N_7| is 0, 4 or 6, and |N′(B)| is 0, 4, 6 or 8. ∎
''', 'Lemma N12, proof, Exactness')
rep('eleven elements: by (8.11) and (H)\n  at most 47 for each w: 94.',
    'eleven elements: by (8.11) and (H)\n  at most 46 for each w: 92. (47 and 94 in the text as returned; changed with (8.11) after the second referee\'s report.)', 'Theorem A, proof of the row (10,1,1)')
rep('(a signing and its negative), so "not 1078" means "at most 1076". ∎',
    '(a signing and its negative), so "not 1078" means "at most 1076". (Added after the first referee\'s report: 1076 is\nattained, by the two multisets named in the statement; part 3.) ∎', 'Corollary B, proof')
rep('way P ⊂ Q_0. ∎\n',
    r'''way P ⊂ Q_0. ∎

**Proof of Theorem C** (the first referee's argument, written out). Assume (1) and (2). By (2), B lies in one class
modulo 5^(i−1) and meets five classes modulo 5^i: i is the first live level of 5, B is one full group there with sizes
(4,2,2,2,2), the class of four is Q_0 = P ∪ P′, and the four classes of two make up C_8.
*N′(B) has exactly 8 signings.* By (F1) with x = 1, in both directions, a signing is bad at 5^i exactly if the five
classes have equal sums of signs; outside F_0 the common sum is 2v, v = ±1: the eight elements of C_8 have sign v and
Q_0 has sum 2v: 2·4 = 8 signings. So |N_5| = 8, N_7 = ∅ (Lemma N12: one of the two is empty) and N′(B) = N_5.
*II \ F_0 has exactly 112 + 2 signings.* The 112 signings with σ(C_8) = σ(P) = σ(P′) = ±2 are bad at 3^(j_0) ((F1)
with x = 1). By the proof of the row (8,2,2) at most 2 further signings lie in II \ F_0. The two signings ε = v on C_8,
−v on P ∪ P′ are such: let y have order 5^i; y^b depends on b modulo 5^i only, and the multiset C_8 ∪ P has two
elements in each of the five classes modulo 5^i inside one class modulo 5^(i−1), so the sum of y^b over C_8 ∪ P is 0;
v times this sum is the slice of C_8 minus the slice of P; likewise for P′; so the three slices are equal, and ε is
bad at 3^(j_0)·5^i by (F1) with p = 3 (the converse direction). Its sums are 8v, −2v, −2v: it is not in F_0 and not
among the 112.
*III \ F_0 has exactly 4c signings.* Let d be a divisor of n with 3^j ∥ d, j > j_0. A class modulo 3^(j−1) that meets
one of C_8, P, P′ lies in it, so the groups at level j of B are the groups at level j of the three multisets C_8, P,
P′; by (F1) in both directions, ε is bad at d exactly if ε|C_8, ε|P and ε|P′ are bad at d (one half of this is
Lemma T's third case). A signing of two elements p_1, p_2 is bad at d exactly if the signs are opposite and
ζ^(p_1 − p_2) = 1 for a primitive d-th root ζ, that is p_1 ≡ p_2 (mod d) ((8.2) and its proof). So III is the set of
ε such that ε|P and ε|P′ have opposite signs and ε|C_8 is bad at some d with 3^(j_0 + 1) | d modulo which the two
elements of P are congruent and the two elements of P′ are congruent; on III the signs of B add up to σ(C_8). A bad
signing of C_8 outside F_0(C_8) is bad only at divisors d with 3^(j_0 + 1) | d: C_8 lies in one class modulo 3^(j_0),
so its levels 1, …, j_0 of 3 are not live, and if 3^j ∥ d with j ≤ j_0, (F2) applied j times makes the signing bad at
a divisor prime to 3, hence of sum 0 by (8.8). So for these signings the condition 3^(j_0 + 1) | d holds by itself,
and III \ F_0 has 2·2·c signings.
*The four sets are pairwise disjoint,* by the pair (σ(P), σ(P′)) and σ(C_8): on the 112 the pair is (2w, 2w) and
σ(C_8) = 2w; on the 2 it is (−2v, −2v) and σ(C_8) = 8v; on N′(B) three elements of Q_0 have sign v and one has −v, so
one of the two sums is 0 and the other 2v; on III it is (0, 0).
By Lemma T and the proof of the row (8,2,2), Bad(B) \ F_0 is the union of these four sets. So B has
924 + 112 + 2 + 8 + 4c = 1046 + 4c bad signings: (a). c is even (a signing and its negative) and at most 8
(β(8) = 39/128).
(b) *If:* (3) says c = 8, and 1046 + 32 = 1078. *Only if:* by Corollary B the 3-split is (8,2,2) and the first live
level i_1 of 5 has structure ((4,2,2,2,2); 0); by Remark B′ the class of four is P ∪ P′, so the other four classes
modulo 5^(i_1) are four classes of two: (1), and (2) with i = i_1. By (a), 1078 = 1046 + 4c, so c = 8: (3). ∎
''', 'Theorem C, proof')

# ---------- part 3
rep('In the split (8,2,2) the largest number met of signings of II \\ F_0 that are not bad at 3^(j_0) was 2 (allowed 2).\n',
    'In the split (8,2,2) the largest number met of signings of II \\ F_0 that are not bad at 3^(j_0) was 2 (allowed 2).\n\n'
    '(Note added after the second referee\'s report: these fifteen runs asserted 94 and 102 for the row (10,1,1), the numbers of the text as returned, and the table above shows them as allowed; the row now reads 92 and 100; the largest numbers met in it, in the table, are below both. A run with 92 and 100 asserted is at the end of this part.)\n', 'part 3, note on the row (10,1,1)')
rep('**(8.11) directly** (`t12small.py r11`; "largest met" is the largest |N| met; allowed 94):',
    '**(8.11) directly** (`t12small.py r11`; "largest met" is the largest |N| met; allowed 94 when it was run; (8.11) now says 92, which is the largest met here; a run with 92 asserted is at the end of this part):', 'part 3, (8.11)')
AFTER = (r'''**Added after the two referees' reports** (`t12c.py`; exact as above: all signings, "bad at d" from the definition). In its twelve-element runs every multiset goes through all assertions of `t12test.py`, with 92 and 100 for the row (10,1,1), and through these: Theorem C (a) whenever (1) and (2) hold, with c counted from the definition (the signings of C_8 by divisor, over the divisors modulo which the two elements of P and the two of P′ are congruent); Theorem C (b) on every multiset (1078 bad signings exactly when (1), (2) hold and c = 8); the additions to Lemma N12 (no signing outside F_0 bad at 7^l alone; |N′| one of 0, 4, 6, 8; |N_5| equal to the number of its structure and 0 for every other structure). Not asserted by a program: the exact values of |N_7| by structure (only that |N′| is 0, 4, 6 or 8). Of each output the lines of the earlier assertions are shortened here to the number of multisets, the rows (8,2,2) and (10,1,1) (largest II \ F_0, III \ F_0 and Bad \ F_0 met, each with the number allowed in brackets, and the largest N′) and the failures; the files have all lines.

The named multisets (`t12c.py named`, `after-named.out`): the first referee's example with 1046; the multiset on Z_45, with its numbers of signings bad at d, which are the six numbers that section 17's second text prints for it; the multiset on Z_315; the first referee's second multiset with 1076; its multiset with 1078 and split level 2:

```
''' + keep('after-named.out') + r'''
```

All multisets on Z_45 with (1) and (2) at the first levels (`t12c.py ex45`, `after-ex45.out`):

```
''' + keep('after-ex45.out') + r'''
```

Built for Theorem C (`t12c.py famC`, `after-famC-51.out`; the generator lays the split at the first level or deeper and, on moduli with 25, the level i of (2) at 1 or 2):

```
''' + keep('after-famC-51.out') + r'''
```

Built for Theorem C (a), so that c takes other values than 0 and 8 (`t12c.py famC2`, `after-famC2-55.out`; mode added to the program after the runs above, which met c = 0 and c = 8 only):

```
''' + keep('after-famC2-55.out') + r'''
```

Built family and tree-shaped random, for the additions to Lemma N12 (`t12c.py randx`, `after-randx-52.out`):

```
''' + keep('after-randx-52.out') + r'''
```

The row (10,1,1) with 92 and 100 asserted (`t12c.py row1011`, `after-row1011-54.out`; its line of the row shows the largest II \ F_0 met beside the 92 allowed, and the largest Bad \ F_0 met beside the 100):

```
''' + keep('after-row1011-54.out') + r'''
```

(8.11) with 92 asserted, and at most 20 signings bad at some 7^l·5^k under the structure ((5,1^6); 0) (`t12c.py r11b`, `after-r11b-53.out`; the second referee's multiset on Z_385 first):

```
''' + keep('after-r11b-53.out') + r'''
```

**The second referee's larger "largest met" values** (its report, part 4; its searches climb on II \ F_0, III \ F_0 and Bad \ F_0, mine do not; I did not recount these multisets; "All are below their rows", in its words). Its lines:

''' + LARGER + r'''

So the column "largest met" of my table above is not the largest known; the sentence "in the other rows it is not shown to be attained" stays as it is. By the first referee's report its annealing on the number of bad signings (992781 multisets by its table) visited all nineteen splits and met no multiset above 1078, and by the second referee's report its search aimed at 1080 (1315603 multisets) met 154 at most.


''')
rep('## 4. What is used from the texts, and whether I read its proof\n', AFTER + '## 4. What is used from the texts, and whether I read its proof\n', 'part 3, the tests added after the reports')
assert '992781' in ra and '1315603' in rb

# ---------- part 4
rep('Proposition 3 with (R1), (R2): proof read; Lemma 9 (a) repeats its cases.',
    'Proposition 3 with (R1), (R2): proof read; in the text as returned Lemma 9 (a) repeated its cases; since the\n  second referee\'s proof of Lemma 9 (a) only its bound P(X) ≤ E3(m) is used, for five and for seven elements.', 'part 4, Proposition 3')
seg('Used from them: Lemma 2, Lemma 3 (a) (the numbers 11/256 and 3/256)', 'Theorem 5 (β(10) = 73/256) is used in the row (10,2) only',
    r'''Used from them: Lemma 2, Lemma 3 (a) (the numbers 11/256 and 3/256) and Theorem 1 (96 of 512), in
  Lemma 9 (b), that is in the row (9,3); Lemma 3 (a) enters also the rows (8,3,1), (7,3,2), (6,3,3), through (8.9),
  whose proof in N1 uses it (the second referee's correction: the text as returned said "in Lemma 9 (b) only");
  Lemma 3 (b) (39, "33 unless", 11, "9 unless", 1 of 1024) in (8.11) only, that is in the row (10,1,1); Lemma 5 is no
  longer used (it served my former proof of Lemma 9 (a)). ''', 'part 4, what is used of N1')
seg("- **Slack of the rows that use this morning's results:**", '- **Programs:**',
    r'''- **What rests on this morning's results, and with how much room** (reworded after the two referees' reports, in
  their words where they give words). Every row rests on N1's Lemma T and on items of its Lemma 8. Of this morning's
  numbers the row (8,2,2) uses Lemma N alone, with no slack; like every row it rests on Lemma T, and on (8.2), (8.4).
  The row (6,4,2) (152, attained) uses (8.4), (8.6), (8.8), β(6) and Lemma N12 with a room of 2 signings; the row
  (4,4,4) uses (8.8). N1's Lemma 3 (a) enters the row (9,3) through Lemma 9 (b) and the rows (8,3,1), (7,3,2), (6,3,3)
  through (8.9). Room of the rows that use this morning's theorems on nine, ten and eleven elements: (9,3): 134 of
  154; (10,1,1): 100 (102 in the text as returned); (10,2): 92.
''', 'part 4, Slack')
rep('`score` file. So nothing of them is used, and I cannot say whether a lemma of mine stands in one of them.\n',
    r'''`score` file. So nothing of them is used, and I cannot say whether a lemma of mine stands in one of them. (This is
  the state of the text as returned; the next item says what I have read since.)
- **Read after the two referees' reports, for the credits of part 5 and for the changes** (item added in the
  revision): the two reports, whole. In section 17's second text (`quarter/two/result.md`): lines 383 to 392, the
  paragraph with the multiset on Z_45 (the first referee names lines 387 to 389). In Q3 again: lines 272 to 276 and
  282 to 289 (the proof of Proposition 5: "half of them have last sign −v"; the sizes (2,2,2,2,2) and (4,2,2,2,2) with
  "all 2 or all −2 has share 2·(1/4)^5 = 2/1024"). In N2 (`nine/n2/result.final.md`): its lines 24 and 76 (Lemma 3 (c)
  and its proof), nothing else. In N1 again: lines 123 to 129 (Lemma 4) and line 704 (its part 7 on (7,5)). In section
  25's text (`kodd3/s/result.final.md`): lines 12 to 15 (Theorem 1 with (a), (b), (c)) and the search hits for
  "Theorem 1" and "v_d = v_1". In `apart/apart.md`: lines 19 to 26 (its "Given" and the points 1 to 4 of "What follows
  by counting"). In section 17's first text (`quarter/one/result.md`): lines 424 to 429 (the "four patterns"
  sentence). Of the referees' programs and outputs I opened nothing; the numbers of theirs that this text cites are
  taken from their reports.
''', 'part 4, what was read after the reports')

# ---------- part 5
rep('twelve, a table by the nineteen 3-splits); the two multisets (recounted here: 1078 and 1076).\n',
    r'''twelve, a table by the nineteen 3-splits); the two multisets as its lower ends (recounted here: 1078 and 1076).
  (Corrected after the first referee's report:) the multiset on Z_45 is not the brief's own. By the account of section
  17's second text (`quarter/two/result.md`, lines 387 to 389) the search of that text's referee met it ("The
  referee's search met a larger share for m = 12"); that text prints 924, 392, 104, 128, 66, 64 signings bad at
  d = 1, 3, 5, 9, 15, 45, and my count by divisor is equal (part 3, `after-named.out`).
''', 'part 5, the brief')
rep("shares of Lemma 7s are fact (α) of N1's Theorem 5 and Q3's Theorem 6.\n",
    r'''shares of Lemma 7s are fact (α) of N1's Theorem 5 and Q3's Theorem 6. (Added after the first referee's report:)
  the count 8 for the structure ((4,2,2,2,2); 0), which Lemma N12 uses, is in Q3's proof of Proposition 5 ("all 2 or
  all −2 has share 2·(1/4)^5 = 2/1024"); fact (H) is Q3's sentence in that proof ("The set of bad signings of
  T ∪ {b_0} is closed under negation, so half of them have last sign −v"), which Q3 itself credits to the symmetry
  (F1) of `theorem-twice.md` §3.
- **N2's and section 25's (item added after the first referee's report).** Lemma R for nine elements and every
  divisor is N2's Lemma 3 (c) with its proof (`nine/n2/result.final.md`, lines 24 and 76), which I had not opened: it
  shows, for nine elements and every divisor d, that no signing is bad at d when the power of 5 in d is the second
  live level ("this is Remark 6.1 of the third text for nine elements"). By the first referee's report the first step
  of case (i) of Lemma N12 is an instance of section 25's Theorem 1 (b) for the prime 7; the referee read only that
  statement and writes that the credit to Q3's Lemma G is the right source; I had not used it, and have now read the
  statement.
''', 'part 5, Q3, N2, section 25')
seg('- **Mine, as far as I know**', '## 6. What I am least sure of',
    r'''- **Mine, as far as I know** (reworded after the two referees' reports. My own search was: Q3 and N1 for the words
  "±5", "sum ±1", "nine equal", "all nine"; the hits are other uses of these words (the sums ±3, ±5, ±7, ±11 of the
  four patterns; a sum ±1 beside an empty subclass) and the sentence of Q3's Remark 3.3 named above. The referees
  searched more, by words and not by whole readings, by their reports: the first "found Lemma N12, the step "at most
  2", Corollary B and Remark B′ in none of the texts named"; the second searched N2, section 17's first and second
  texts, section 25 and `apart.md` and "found no statement of Lemma 9, of Lemma X for seven and five, or of (8.11) in
  them"): Lemma N12, less the count 8 for ((4,2,2,2,2); 0), which is Q3's; in the row (8,2,2) the step "at most 2
  signings" from the uniqueness in Lemma N; (8.11) with 94 (the 92 and its proof are the second referee's); the
  statement of Lemma 9 and its part (b) (the proof of (a) as it now stands is the second referee's; mine was the list
  of cases); Lemma X for seven and five elements; the assembly of Theorem A (the nineteen numbers); Corollary B and
  Remark B′. In Lemma 7s (the second referee's correction, in its words): "the sum ∓1 for (2,2,1,1,1), ±5 for
  ((1,1,1,1,1); 2), and that the sum tells the kind for every multiset of seven elements"; "the sums ±1 and ±5", as
  the text as returned had it, was too wide: the sum ±5 for the structure ((3,1,1,1,1); 0) is the single pattern's
  sum and is earlier. It stands in N1's Lemma 4 ("on it the signs of B add up to 5v", under its hypothesis on the
  3-split), in section 25's Theorem 1 (c) (v_d = v_1 + Σ e_p·p), in `apart/apart.md` point 3 (the events of single
  primes have different totals ±p) and in the "four patterns" sentence of section 17's first text ("the sum of the
  signs is ±3, ±5, ±7, ±11"); I have read the four places (part 4, last item).
- **The referees' (added in the revision):** Theorem C, statement and argument, and the example with 1046 (the first
  referee); the sentence on N_5, N_7 without live levels and the remark that the proof of Lemma N12 gives exact
  numbers (the first referee; the paragraph "Exactness" is my writing-out); the proof of Lemma 9 (a), the 92 of (8.11)
  with its proof and its multiset on Z_385, the wordings on slack in parts 0 and 4, and the correction of the
  fourteen-element note (the second referee).

''', 'part 5, Mine')

# ---------- part 6
rep('5. **Lemma 9 (a)**, the split (6,3), and (b), which leans on three statements of N1.\n',
    '5. **Lemma 9 (b)**, which leans on three statements of N1. ((a) had a list of twelve cases, the split (6,3) the\n   thinnest of them; it now has the second referee\'s one-line proof.)\n', 'part 6, item 5')
rep("6. **(8.11)**: it leans on N1's Lemma 3 (b) for every structure but one.\n",
    "6. **(8.11)**: it leans on N1's Lemma 3 (b) for every structure but two (the heavy one of 5 and, since the second\n   referee's 92, the heavy one of 7).\n", 'part 6, item 6')
rep('8. The "Given" statements themselves: I checked none of them line by line.\n',
    r'''8. The "Given" statements themselves: I checked none of them line by line.
9. **(Added in the revision.) What was added after the reports and has been read by nobody:** Theorem C as I wrote
   the referee's argument out (its step "III \ F_0 has exactly 4c signings" uses (F1) in both directions for the three
   classes); the paragraph "Exactness" of Lemma N12, whose values of |N_7| by structure no program of mine asserts;
   the proof of (8.11) with 92.
''', 'part 6, item 9')

# ---------- part 7
rep('- **The row (7,5) by products alone** comes to 60 + 40 + 36 + 12 + 16 + 16 + 8 = 188; Lemma X removes the 36.\n',
    '- **The row (7,5) by products alone** comes to 60 + 40 + 36 + 12 + 16 + 16 + 8 = 188; Lemma X removes the 36. That\n  (7,5) "would need more than the product bound" is N1\'s own remark (its part 7); credited here after the second\n  referee\'s report.\n', 'part 7, (7,5)')
seg('- **Not done:** which multisets have 1078', '- **Fourteen elements (what the method gives;',
    r'''- **Not done:** which multisets have 1078 was not done in the text as returned (Corollary B and Remark B′ gave
  necessary conditions only); the first referee's report answers it, and its answer is Theorem C. Still not done:
  whether the numbers of the other
  rows are attained (part 3 shows what was met); no search of my own for multisets above 1078 beyond the test runs
  (the referees' searches are named at the end of part 3).
''', 'part 7, Not done')
rep('(6,6,2) comes to 2·15·15 = 450 in II and, by products, 2·(2·20·2 + 2) = 164 in III, together 614, although on Z_9',
    '(6,6,2) comes to 2·15·15 = 450 in II and, by products, 2·(2·20·2 + 2·2) = 168 in III, together 618 (the text as\n  returned had 2·(2·20·2 + 2) = 164 and 614; corrected after the second referee\'s report: this is twice the count of\n  the row (6,6), and halving the pairs of two "others" is not justified, since their sums can be ±6 and ±2), although on Z_9', 'part 7, fourteen elements, the row (6,6,2)')

# ---------- the multiset on Z_45 is not the brief's own (first report, change 5): three places that called it so
rep("  (Theorem A), and the brief's multiset on Z_45 has 1078 (recounted). I found no multiset with more.\n",
    "  (Theorem A), and the multiset on Z_45 that the brief gives has 1078 (recounted; whose it is: part 5). I found no\n  multiset with more.\n", 'part 0, whose the multiset on Z_45 is')
rep('the multiset of the brief (two elements at each of 5, 22, 26, 27, 29, 38 on Z_45: 1078, recounted in part 3):',
    'the multiset that the brief gives (two elements at each of 5, 22, 26, 27, 29, 38 on Z_45: 1078, recounted in part 3;\nwhose it is: part 5):', 'Theorem A, whose the multiset on Z_45 is')
rep('**The two multisets of the brief** (`t12ex.py`, `examples.out`)', '**The two multisets that the brief gives** (`t12ex.py`, `examples.out`)', 'part 3, heading of the two multisets')

# ---------- part 8 and the files
txt += r'''
## 8. Changes after the two referees' reports (read by nobody yet)

The reports are `../report-referee-t12a.md` (the row (8,2,2) with Lemma R, Lemma N12, Corollary B, Remark B′: "the first
referee") and `../report-referee-t12b.md` (the eighteen other rows with Lemmas 7s, 9, X and (8.11): "the second
referee"). The text as they read it is `result.as-returned.md`; this revision was made from it by one program
(`revise.py`), which checks that the old words of each replacement stand exactly once and records every replacement
in `revision-log.txt`. Of Theorem A's table only the row (10,1,1) changed (94 and 102 to 92 and 100); β(12) and every
other number of the text as returned stand, except the two numbers of the fourteen-element note named below. No
statement lost content; what was added is marked where it stands.

*First report, required changes.*
1. Corollary B: "III \ F_0 has exactly 32 signings" is a condition of its own; the heading no longer says "not claimed
   sufficient" but that the conditions as listed were not sufficient; the last sentence reads "every multiset …
   without 1078 … at most 1076", with the two multisets that attain 1076. The referee's "if and only if" and its
   formula 1046 + 4c are taken, as a statement of its own: **Theorem C** (part 1), with the referee's argument written
   out and checked by me line by line (part 2) and a test of mine (`t12c.py`; part 3, at its end; the referee's
   multiset with 1046 first). §0, part 5 and part 7 ("Not done") say so.
2. Lemma N12, "Given": (8.7) taken out; (8.2) marked in the proof where it is used.
3. Lemma N12, statement: the referee's sentence on N_5 and N_7 without live levels, in its words; and the two things
   that the proof gives (no signing outside F_0 is bad at 7^l alone; the numbers are exact, so |N′(B)| is 0, 4, 6 or
   8), with a paragraph "Exactness" at the end of the proof and a test (`t12c.py`).
4. Part 4, "Slack": reworded in the referee's words (in one item with the second referee's change 1).
5. Credits, part 5: the multiset on Z_45 (found by the search of the referee of section 17's second text, by that
   text's account); the count 8 of ((4,2,2,2,2); 0) and fact (H) (Q3's proof of Proposition 5); Lemma R for nine
   elements (N2's Lemma 3 (c)); the referee's remark on section 25's Theorem 1 (b). What I read for it: part 4, last
   item. With it: §0, Theorem A and a heading of part 3 called the multiset on Z_45 "the brief's" or "of the brief";
   they now say "that the brief gives".

*Second report.*
1. (Required.) Parts 0 and 4 say what is used with no slack, in the referee's words; part 4 no longer says that N1's
   Lemma 3 (a) is used "in Lemma 9 (b) only".
2. (Required.) Credits, part 5, "Mine": the sums of Lemma 7s (what is earlier, what is the text's), with the four
   places read; in part 7 the remark on (7,5) is credited to N1.
3. (Offered; taken.) Lemma 9 (a): the referee's one-line proof replaces my list of twelve cases. I checked it: (F1)
   at x = 1 gives three equal subclass sums in every class modulo 3^(i−1), so the sum of each such class, and of the
   whole, is divisible by 3. Lemma 9's "Given" and the list of "Given" in part 1 are corrected (the proof of
   Proposition 3, E3(4) = 0 and N1's Lemma 5 are no longer used). The former proof is kept out of the text; it stands
   in `result.as-returned.md`.
4. (Offered; taken.) (8.11) reads 92, with the referee's proof written out (part 2) and a test (`t12c.py r11b`, the
   referee's multiset on Z_385 first). The row (10,1,1) of Theorem A then reads 92 and 100 (it read 94 and 102), and
   its line in the proof says 46 for each w. No other row is changed. The fifteen runs of part 3 asserted 94 and 102
   for that row; a new run asserts 92 and 100 (`t12c.py row1011`).
5. (Required.) Part 7, fourteen elements, the row (6,6,2): 164 and 614 are corrected to 168 and 618.
6. (Offered; taken.) Part 3 cites the referee's larger "largest met" values, as the referee's and in its lines.

*Asked by the author of the brief.* §0 says what readings the text has had (two referees, one look each, each with
its part and its verdict in its own words) and that the changes after their reports have been read by nobody.

*Not accepted:* nothing.

*Found by me while doing this, and changed.* (a) Part 6, item 6 said that (8.11) leans on N1's Lemma 3 (b) "for every
structure but one"; with the new proof it is two. (b) Part 4 said that N1's Lemma 5 is used; it no longer is. Both
follow from changes that the reports asked for or offered. I found nothing else wrong.

*Process of the revision* (about ''' + minutes + r''' minutes). New programs: `t12c.py` (the tests named above; outputs
`after-*.out`) and `revise.py`. Everything ran through the cap script, at most three processes of mine at a time, each
under fifteen minutes. I wrote only in my folder; `result.as-returned.md` is untouched. I did not open the folders
and files that the message asking for this revision forbids; a listing of the folder `twelve/` showed me names of
files that begin with `expect` and `score`, and I opened none of them. Nothing of mine is left running (checked by
command at the end).

**Files added in the revision:** `t12c.py`, `revise.py`, `revision-log.txt`, `after-named.out`, `after-ex45.out`,
`after-famC-51.out`, `after-famC2-55.out`, `after-randx-52.out`, `after-row1011-54.out`, `after-r11b-53.out`, and the small
edit script `addc2.py`; `result.as-returned.md` is the
text as the referees read it.
'''
open('result.md', 'w').write(txt); open('revision-log.txt', 'w').write('\n'.join(log))
print(len(log), 'replacements;', len(txt), 'characters;', txt.count('\n'), 'lines')
