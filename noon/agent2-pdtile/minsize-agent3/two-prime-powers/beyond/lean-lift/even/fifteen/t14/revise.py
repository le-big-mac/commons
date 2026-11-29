"""T14, after the three referees' reports.  Makes result.md from result.as-returned.md (which is not touched): a list of
replacements, each of whose old stretches must stand exactly once in the text as returned; every replacement is written, old
words and new, into revision-log.txt; the line differences go into result.changes-after-referees.diff.  The sentences that
name counts are checked against the output files; the blocks of output lines are read from those files; the referees' verdicts
are read from their reports."""
import re, os, sys, time, difflib, hashlib
D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
F = '/home/agent3/lean/lift-check/even/fifteen/'
def rd(f): return open(D + f).read()
def code(ls): return '```\n' + '\n'.join(ls) + '\n```'
def pick(f, pat=None, cut=700): return [l.rstrip()[:cut] for l in rd(f).splitlines() if pat is None or re.search(pat, l)]
src = rd('result.as-returned.md')
assert hashlib.sha256(src.encode()).hexdigest() == hashlib.sha256(open(D + 'result.as-returned.md', 'rb').read()).hexdigest()

# ---------- the referees' verdicts, from their reports
def verdict(f, start):
    ls = [l.strip() for l in open(F + f).read().splitlines() if l.strip().startswith(start)]
    assert len(ls) == 1, (f, len(ls)); return ls[0]
VA = verdict('report-referee-t14a.md', '**Result.** I found no gap').replace('**Result.** ', '', 1)
VB = verdict('report-referee-t14b.md', 'I found no gap in my part. The row (10,2,2)')
VC = verdict('report-referee-t14c.md', 'I found no gap in my part. All 23 rows')

# ---------- checks of the numbers that the new sentences name, against the outputs
NA = rd('named-after-reports.out')
def named_line(label):
    ls = NA.splitlines(); i = next(k for k, l in enumerate(ls) if l.startswith(label)); return ls[i], ls[i + 1], ls[i + 2]
a, b, c = named_line("E1 spread literally to Z_945"); assert 'count14.count 4046, eng.values 4046, t14lib 4046: EQUAL' in a and "beyond F_0: 614; N' 34; II outside F_0 and N': 428; III outside F_0 and N': 152" in b
a, b, c = named_line("E2 reduced modulo 135"); assert 'count14.count 4044, eng.values 4044, t14lib 4044: EQUAL' in a
a, b, c = named_line("3-split (6,6,2): the third referee's multiset"); assert 'on Z_945' in a and '4028' in a and "beyond F_0: 596; N' 34;" in b and 'II outside F_0: 450; III outside F_0: 112' in b
a, b, c = named_line("3-split (8,4,2): the third referee's multiset on Z_945"); assert 'beyond F_0: 584;' in b
a, b, c = named_line("3-split (8,4,2): the third referee's multiset on Z_135"); assert 'beyond F_0: 582;' in b
a, b, c = named_line("3-split (7,4,3): the third referee's multiset"); assert 'on Z_135' in a and 'beyond F_0: 184;' in b
a, b, c = named_line("N_5 empty: the first referee's multiset"); assert 'on Z_385' in a and "N' 22;" in b and 'absolute sum of the signs: 2: 20, 6: 2' in c and '(10, 1, 1, 1, 1)' in c
a, b, c = named_line("twelve elements, 3-split (6,6): the third referee's multiset"); assert 'count14.count 988' in a and "beyond F_0: 64; N' 8;" in b and 'III outside F_0: 56' in b
assert 'carry E1 onto E2 reduced modulo 135: 0 of' in NA
assert 'E1: the class of four modulo 5 inside the class of ten: [28, 28, 118, 118]; of these in the class of six modulo 9: 4' in NA
assert 'E2 reduced modulo 135: the class of four modulo 5 inside the class of ten: [97, 97, 127, 127]; of these in the class of six modulo 9: 2' in NA
z75 = [l for l in NA.splitlines() if l.startswith('Z_75 example')]; assert len(z75) == 1 and 'live levels of 5: [1, 2]' in z75[0] and 'signings bad at 75: 32, of these with sum 0: 0' in z75[0], z75
NR = rd('nprime-recount.out'); assert NR.count('EQUAL') == 7 and 'DIFFERENT' not in NR and len(NR.strip().splitlines()) == 7
# the moduli of the two runs of srchS.py for "II outside F_0 and N'"
mods = []
for f in ('srchS-IIx.out', 'srchS-IIx-b.out'):
    mods += [int(x) for x in re.search(r'moduli \[([\d, ]+)\]', rd(f)).group(1).split(',')]
assert len(mods) == 8 and sorted(x for x in mods if x % 9 == 0) == [315, 945, 1575, 2835]
# the new tests
for f in ['test-e-101.out', 'test-e-102.out', 'srchE-105.out', 'test-66-pairs-201.out', 'test-66-pairs-202.out', 'test-66-row-203.out', 'test-d-fam.out', 'test-d-free.out', 'test-d-outs.out']:
    t = rd(f); assert 'failures 0' in t and 'FAILURE' not in t, f
TE = rd('test-e-101.out') + rd('test-e-102.out')
for name, val in (('(1^7)+7', 12), ('(6,1^6)+2', 12), ('(6,3,1^5)', 18), ('(8,1^6)', 20), ('(5,4,1^5)', 20)):
    assert re.search(re.escape(name) + r': met %d, allowed %d; exact recount %d \(EQUAL\)' % (val, val, val), TE), name
assert "largest N' met with N_5 empty: 22 on" in TE and "exact recount: N' 22, N_5 0" in TE
SE = rd('srchE-105.out'); bestE = int(re.search(r"best: N' less N_5 = (\d+)", SE).group(1)); assert bestE == 22, bestE
for f in ('test-66-pairs-201.out', 'test-66-pairs-202.out'): assert 'largest number of pairs met: 56 (allowed 56)' in rd(f), f
R66 = rd('test-66-row-203.out'); best66 = int(re.search(r'best beyond F_0 met: (\d+)', R66).group(1)); assert best66 <= 596
DF = rd('test-d-fam.out'); mfam = re.search(r'with 4046 \(by hash\): (\d+), each put to the assertions; of these recounted exactly: (\d+); multisets of the shape: (\d+);', DF)
assert mfam and mfam.group(1) == mfam.group(3), DF
assert re.search(r'counts met, the largest \(count: multisets\): \[\(4046, ', DF)
for f in ('test-d-free.out',): assert re.search(r'counts met, the largest \(count: multisets\): \[\(40(46|44|3\d|2\d), ', rd(f)), f
N9 = [rd('srch2-not945-a.out'), rd('srch2-not945-b.out')]
recs = [int(re.search(r'^RECORD: (\d+)', t, re.M).group(1)) for t in N9]; assert max(recs) == 4044, recs

# ---------- new statements (part 1)
REMARK_N14P = r"""**Remark N14′ (sharper numbers in case (C)). ADDED AFTER THE FIRST REFEREE'S REPORT: the statement and the argument are the referee's (its point E; "This argument is mine, written in this sitting and read by nobody", in its words), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.** *Given: Lemma N14 with its proof (as changed after the reports); (F1); (H).* In case (C) of the proof of Lemma N14 four of the nine numbers can be lowered: ((1^7); 7): 12 in place of 16; ((6,1^6); 2): 12 in place of 16; ((6,3,1^5); 0): 18 in place of 24; ((8,1^6); 0): 20 in place of 26. So **|N_7x| ≤ 20**, and, since N_7c and N_7x exclude each other, **|N′(B)| ≤ 22 if N_5 = ∅.** Both numbers are attained: 20 with the structures ((8,1^6); 0) and ((5,4,1^5); 0) of 7; 22 by the referee's multiset [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345] on Z_385 (20 signings of N_7x, 2 of N_11, N_5 = ∅; recounted by me, end of part 3). Lemma N14 keeps its numbers 26 and 30 as returned: they are valid bounds, not attained. No number of Theorems A14 and B14 changes."""
STATEMENT_N12P = r"""**Statement N12⁺ (what the row (10,2,2) takes from the proof of T12's Lemma N12). WRITTEN OUT AS A STATEMENT AFTER THE SECOND REFEREE'S REPORT (its change 2), in its words; in the text as returned it stood inside the proof of the row (10,2,2).** *Given: (F2), (F3), T12's Lemma R, and the cases "largest prime 11, 5, 7" of the proof of T12's Lemma N12.* Let A have twelve elements, η ∈ N′(A) bad at e, 3 ∤ e. Then η is bad at a divisor of e equal to 5^(i_1) or 7^l·5^(i_1), where i_1 is the first live level of 5 of A and l its one live level of 7. So among the divisors prime to 3 at which η is bad, one divides all the others."""
REMARK_66 = r"""**Remark 66 (the row (6,6,2) is exactly 596). ADDED AFTER THE THIRD REFEREE'S REPORT: the statement and the argument are the referee's (its part E; "my own argument, written once and tested only by the pair test and the two attaining multisets; nobody has read it", in its words), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.** *Given: Lemma S6 with its proof; the row (6,6,2) of Theorem A14 with its proof.* Write v = v_3(d). (a′) In Lemma S6: if the 3-split of K is (4,1,1) or (2,2,2), a bad signing of K outside F_0(K) is bad only at divisors d with v = j_1; if it is (3,3), only at divisors d with v > j_1, and then at most 2 signings of K with sum 0 are bad at some d with 3^(j_1) | d. (b′) In the row (6,6,2) the pairs (η, η′) number at most 56 (in place of 60), so III \ F_0 has at most 112 signings and a multiset with 3-split (6,6,2) has at most 450 + 112 + 34 = **596** bad signings outside F_0. This is attained: the referee's [103, 132, 140, 168, 213, 316, 464, 501, 508, 582, 789, 790, 856, 871] on Z_945 has II 450, III 112, N′ 34 (recounted by me, end of part 3). So among the rows other than (10,2,2) only (9,5) stays at 604; the rows with three even classes are (6,4,4) at 600, (6,6,2) at 596, (8,4,2) at 590. The table of Theorem A14 keeps its numbers as returned, with the new ones beside them. No number of Theorems A14 and B14 changes."""
REMARK_66P = r"""**Remark 66′ (the same count for the row (6,6) of T12's Theorem A; a remark about another text). ADDED AFTER THE THIRD REFEREE'S REPORT; the referee's, written out and tested by me; read by nobody since.** *Given: Remark 66 with its proof; the proof of the row (6,6) of T12's Theorem A; Lemma N12.* A multiset of twelve elements with 3-split (6,6) has at most 56 signings in III \ F_0 (T12's proof has 84) and at most 56 + 8 = 64 bad signings outside F_0 (T12's row has 92). 64 is attained: the referee's [27, 27, 55, 55, 61, 61, 63, 63, 85, 85, 99, 99] on Z_135 has III 56 and N′ 8 (recounted by me, end of part 3). T12's part 3 already prints "(6,6): III 56, Bad 64" among the largest values that its second referee met. T12's Theorem A is not touched by this: its largest row is 154."""
REMARK_DP = r"""**Remark D′ (three more necessary conditions for 4046). ADDED AFTER THE SECOND REFEREE'S REPORT: the three statements are the referee's ("What the text does not draw"; "the arguments are mine and unrefereed", in its words; for (3) it gives a sketch, and the proof below is made from it by me), written out and checked line by line by me, tested by me (end of part 3); read by nobody since.** *Given: Corollary D and the proof of the row (10,2,2); Lemma N14; Lemma N12; Statement N12⁺; Fact Q; the row (6,2,2) of N1's proof of Theorem 5.* Let B, on Z_n, have 4046 bad signings; C, P, P′ the classes of its 3-split, A = C ∪ P, A′ = C ∪ P′, and i_1 the first live level of 5 of B. Then:
(1) 945 divides n. So a multiset on a modulus that 945 does not divide has at most 4044 bad signings (4044 is attained on Z_135), and 945 is the least modulus with 4046.
(2) |N′(A)| = |N′(A′)| = 8, and A and A′ have structure ((4,2,2,2,2); 0) at level i_1 of 5, which is their first live level.
(3) P ∪ P′ is one of the two classes of four of B modulo 5^(i_1); so the other class of four lies in C."""

# ---------- new proofs (end of part 2)
NEW_PROOFS = r"""**Proofs of what was added after the referees' reports** (read by nobody yet).

**Proof of Statement N12⁺** (from the passage that stood in the row (10,2,2), with the first referee's account of T12's proof). (F2), started at the given e, brings η down to a divisor e′ | e all of whose levels are live for A, and e′ > 1 because the sum of η is not 0. Every step of T12's proof of Lemma N12 after its first sentence is about an arbitrary such e′ at which the signing is bad: by (F3) its primes are 5, 7, 11, and 7 has at most one live level (⌊11/6⌋ = 1), so l is unique; if 5^k ∥ e′, k ≥ 1, then k = i_1 (T12's Lemma R); the largest prime 11 is impossible; with largest prime 5, e′ = 5^(i_1); with largest prime 7, e′ = 7^l or 7^l·5^(i_1), and its sentence "In each of (i) to (iv), k ≥ 1" removes 7^l. So e′ is 5^(i_1) or 7^l·5^(i_1). The last sentence: every divisor e prime to 3 at which η is bad is then a multiple of 5^(i_1); if η is bad at 5^(i_1), this divides them all; if it is not, e′ = 7^l·5^(i_1) for every such e, and that divides them all. ∎

**Proof of Remark N14′** (the first referee's argument, written out; notation of case (C) of the proof of Lemma N14). *Seven elements.* Let η be a signing of a multiset of seven elements that is bad at 5^(i_1). By (F1) for these seven (p = 5, level i_1, x = 1) every group of them at level i_1 has five equal η-sums. A group that is not full has all sums 0 and subclasses of even size; a full group has sizes of one parity, and odd ones here (even sizes need ten elements), so it holds an odd number of elements; seven is odd, so the number of full groups is odd: one, with five or seven elements: (1,1,1,1,1) with the two others one subclass of sum 0, or (3,1,1,1,1). The common sum is w = ±1: 2·2 = 4 or 2·3 = 6 signings. So at most 6 signings of seven elements are bad at 5^(i_1) (T13's Lemma A7 states this for the powers of 5 together; I use only this case and did not read its proof), and by (H) at most 3 of them have a given sign on a given element. *Nine elements.* In the same way a signing of nine elements bad at 5^(i_1) has one full group of odd sizes, with five, seven or nine elements, and the others in subclasses of even size and sum 0: (1^5) with four others (at most 2·6 = 12), (3,1^4) with two others (2·3·2 = 12), (5,1^4) (2·10 = 20), (3,3,1,1,1) (2·3·3 = 18): at most 20. *The four structures.* ((1^7); 7): the seven outside elements are one subclass U with slice 0 at x, so ε|U is bad at 5^(i_1): at most 6; or they are 5 + 2: 2·2 = 4; with the sign v: at most 2·6 = 12. ((6,1^6); 2): η_T is a signing of the seven elements A_T bad at 5^(i_1), with the sign −v on b_0: at most 3 for the given v; 2·3·2 = 12. ((6,3,1^5); 0): 2·3·3 = 18. ((8,1^6); 0): η_T is a signing of the nine elements A_T bad at 5^(i_1), and each η_T fixes ε|T and v: at most 20. The five other numbers stay (12, 12, 12, 20, 18), so |N_7x| ≤ 20. *N_7c and N_7x exclude each other:* by the step added to the case q = 7 (Lemma R14 (ii)) every e′ with largest prime 7 has the same level l, and the structure of level l belongs to one of (A), (B), (C). So if N_5 = ∅: |N′(B)| ≤ max(|N_7c|, |N_7x|) + |N_11| ≤ 20 + 2 = 22. ∎

**Proof of Remark D′** ((1), (2): the second referee's arguments, written out; (3): made from its sketch). (1) |N′(B)| = 34 needs N_5 ≠ ∅ and N_7c ≠ ∅ (Lemma N14), so a level of 5 and a level of 7 are live: 5 | n and 7 | n. By Corollary D the class C has 3-split (6,2,2) at its own split level j_1 and 38 signings in (II(C) ∪ III(C)) \ F_0(C); N1's row (6,2,2) allows 30 of them in II(C) and 8 in III(C), so III(C) \ F_0(C) is not empty: a signing of C is bad at a divisor d of n with 3^(j_1+1) | d. C lies in one class modulo 3^(j_0), so j_1 ≥ j_0 + 1 ≥ 2, and 27 | n. So 945 = 27·5·7 divides n. The rest of (1) is the last sentence of Corollary D with E1 on Z_135 and E2 on Z_945.
(2) By Corollary D the set S of the proof of the row (10,2,2) has exactly 8 signings, and ε ↦ η(ε) maps S injectively into N′(A): |N′(A)| ≥ 8, hence = 8 (Lemma N12). S is defined symmetrically in P and P′, so the same proof with P and P′ exchanged shows that ε ↦ η′(ε) is injective on S: |N′(A′)| = 8. By Lemma N12 (8 only for the structure ((4,2,2,2,2); 0) at the first live level of 5) A and A′ have that structure at their first live levels of 5; that these are i_1 is shown in (3).
(3) By Corollary D, B is one full group (4,4,2,2,2) at level i_1, so all of B, and all of A = B \ P′, lies in one class modulo 5^(i_1 − 1): no level below i_1 is live for A. If P′ were a whole class of two of B modulo 5^(i_1), A would meet only four classes modulo 5^(i_1); level i_1 would not be live for A, and at a later level a full group of A lies inside one class modulo 5^(i_1) and cannot hold all twelve elements, against the structure ((4,2,2,2,2); 0) of (2). So all five classes are occupied by A, level i_1 is the first live level of A, and the sizes, (4,4,2,2,2) less two elements, are (4,2,2,2,2) only if both elements come from one class of four: **P′ lies in one class of four of B modulo 5^(i_1)**, and likewise P. Next, |N′(A)| = 8 > 6 gives N_7(A) = ∅ and N′(A) = N_5(A) (Lemma N12: N′ = N_5 ∪ N_7, one of the two is empty, |N_7| ≤ 6): every η ∈ N′(A) is bad at 5^(i_1). *No signing of S has τ = 0:* if ε ∈ S and τ = 0, both pairs have opposite signs; η(ε) is bad at 5^(i_1); the two elements of P are congruent modulo 5^(i_1), so at a root z of order 5^(i_1) the slice of P is 0, hence that of C is 0 (η(ε) is bad at 5^(i_1)), and that of P′ is 0 as well (its elements are congruent modulo 5^(i_1) too): ε is bad at 5^(i_1), so ε ∈ N′(B), against ε ∈ S. Now take ε ∈ S (S has 8 signings): τ = ±2, and the four signs on P ∪ P′ = {p_1, p_2} ∪ {q, q′} are equal. ε is bad at some 3^(j_0)·e; at a root y of order e the slices of P and P′ are equal: y^(p_1) + y^(p_2) = y^q + y^(q′); by Fact Q the multisets {y^(p_1), y^(p_2)} and {y^q, y^(q′)} are equal: p_1 is congruent modulo e to an element of P′. η(ε) ∈ N′(A) is bad at e, so by Statement N12⁺ (for A, whose first live level of 5 is i_1) 5^(i_1) | e. So the class of P modulo 5^(i_1) and the class of P′ have an element in common modulo 5^(i_1): they are one class, a class of four of B, and P ∪ P′ is that class. ∎

**Proof of Remark 66** (the third referee's argument, written out). (a′) is read off the proof of Lemma S6. Split (4,1,1): the case j > j_1 is impossible (a class of one element), so the signings outside F_0 are bad only at d with v = j_1. Split (2,2,2): the case j > j_1 gives three pairs with opposite signs, of sum 0; so six equal signs are bad only at d with v = j_1. Split (3,3): the case j = j_1 is empty (N of three elements is empty), so six equal signs are bad only at d with v > j_1; and the signings of sum 0 that are bad at a d with 3^(j_1) | d are the 2 with opposite signs on the two classes. (b′) In the proof of the row (6,6,2) let O and O′ both be non-empty and j_1 ≤ j_1′ (if one of them is empty there are at most 40 pairs, as there). *j_1 = j_1′:* Lemma S6 (b) holds in both orders (η of sum 0 with η′ ∈ O′ needs 3^(j_1′) | d, which is 3^(j_1) | d; the other order likewise): at most 8·2 + 8·2 + 4 = 36 pairs. *j_1 < j_1′ and K has 3-split (4,1,1) or (2,2,2):* a signing of O is bad only at d with v = j_1 (by (a′)), a signing of O′ only at d with v ≥ j_1′ > j_1 (Lemma S6 (a)): no pair of O × O′ is bad at one d. η of sum 0 with η′ ∈ O′: 3^(j_1′) | d, so 3^(j_1) | d, at most 8·2 by Lemma S6 (b) for K. η ∈ O with η′ of sum 0: at most 2·20. Together 56. *j_1 < j_1′ and K has 3-split (3,3):* η of sum 0 with η′ ∈ O′: 3^(j_1) | d, at most 2 such η by (a′): 2·2; the other order 2·20; both outside F_0: 4. Together 48. So there are at most 56 pairs, III \ F_0 has at most 2·56 = 112 signings (the 2 for ε|P), and the row is at most 450 + 112 + 34 = 596. ∎

**Proof of Remark 66′.** In T12's row (6,6) the signings of III \ F_0 are pairs (ε|C, ε|C′) of bad signings of the two classes of six, bad at one common d with 3^(j_0+1) | d, not both of sum 0. The count of pairs in the proof of Remark 66 (b′) does not use the pair P: at most 56 (at most 40 if one of the two classes has no bad signing outside its F_0). II lies in F_0(B) (T12's proof of the row), and |N′(B)| ≤ 8 (Lemma N12). ∎"""

# ---------- new tests (end of part 3)
def runs_summary(f):
    tot = {}
    for l in rd(f).splitlines():
        if l.startswith('best of each run'):
            for mm in re.finditer(r'Z_(\d+) (\d+): (\d+) runs', l): tot[int(mm.group(2))] = tot.get(int(mm.group(2)), 0) + int(mm.group(3))
    return '   runs by their best count (count: runs): ' + ', '.join('%d: %d' % (k, tot[k]) for k in sorted(tot, reverse=True))
def search(files, head):
    ls = []
    for f in files: ls += [l.split('; best per modulus')[0] for l in pick(f, head)] + [runs_summary(f)] + pick(f, '^RECORD')
    return code(ls)
NEW_TESTS = r"""**Added after the referees' reports** (programs and outputs in `fifteen/t14/`; exact counts unless "hash" is said; none of the referees' programs is used).

**The named multisets again, and the multisets that the reports name** (`named2.py`: `count14.count`, `eng.values`, `t14lib.analyse`; the pieces by Lemma T; the signings of N′ by the sum of their signs; E2 reduced modulo 135 set against E1 under all maps x ↦ ux + t of Z_135; the first referee's example on Z_75 for Lemma R14):
@@NAMED2@@
So: E1 spread literally to Z_945, its pairs in seven classes modulo 7 (the second referee's example), has 4046, with the same four pieces as E2; E2 reduced modulo 135 has 4044 and is not E1 up to a unit multiple and a translation (and its class of four modulo 5 inside the ten lies otherwise: the second referee's change 3). The third referee's multisets have 596 for the 3-split (6,6,2) (II 450, III 112, N′ 34), 582 and 584 for (8,4,2), 184 for (7,4,3). The first referee's multiset on Z_385 has N′ = 22 with N_5 = ∅ (20 signings of sum ±2, which are N_7x, and 2 of sum ±6, which are N_11). The third referee's twelve elements on Z_135 have III 56 and N′ 8. The first referee's example on Z_75 has two live levels of 5 and signings bad at 75.

**The records of the annealing for N′, recounted exactly** (`nprime_recount.py`: the best multiset of each modulus in `srch2-nprime.out`; the first referee's change 4; it recounted five of them, by its report):
@@NPRIME@@

**Remark N14′.** `test_e.py`: built multisets on Z_1225, Z_1925, Z_385, a structure of 7 of the cases (A), (B), (C) at the first live level of 7; the residues of 5 from the listed structures, from random digits, or with ten elements in one class of 5 (what N_11 needs); with X = the signings of N′ that are not bad at 5^(i_1) and do not have fourteen equal signs (X lies in N_7x ∪ N_11), asserted: |X| ≤ 22; without 11 in the modulus |X| ≤ the number of the remark for the structure of 7 laid; N′ ≤ 22 if N_5 = ∅; N′ ≤ 34. By hash; every failure would be recounted exactly, and the best multiset of every structure is (the lines say "exact recount"). The lines of the first run, and the first and last line of the second:
@@TESTE@@
So the four lowered numbers 12, 12, 18, 20 are met and not exceeded, 20 is met for ((8,1^6); 0) and ((5,4,1^5); 0), and 22 is met with N_5 = ∅. `srchE.py`: annealing for the number of signings of N′ whose signs do not add up to ±10 (every signing of N_5 has sum ±10), from random starts and from starts near two multisets with 22; the best of every run recounted exactly:
@@SRCHE@@
Nothing above 22. This annealing is weak: only the runs that started near a multiset with 22 ended at 22, the others at 2 or 0. Two earlier runs of it say nothing and are kept as they are: `srchE-103.random-starts-only.out` (random starts only; best 2) and `srchE-104.too-hot.out` (starts near 22, but too hot; best 12).

**Remark D′.** `test_d.py`. "fam": E2's residues modulo 189 with every placement of its seven pairs modulo 5 (all multisets of this family on Z_945, by hash): none above 4046; every one with 4046 put to the assertions "945 | n; 3-split (10,2,2); first live level of 5 one full group (4,4,2,2,2); P ∪ P′ one class of four modulo 5^(i_1); N′(C ∪ P) and N′(C ∪ P′) have 8 signings each (exact)"; the number with 4046 is the number of placements of the shape "(4,4,2,2,2) with P ∪ P′ one class of four" (the second referee found the same for this family, by its report). "free": the same residues modulo 189 with the fourteen elements placed modulo 5 one by one at random, or as a placement of the shape with up to two elements moved (hash). "outs": the multisets with 4046 printed in my search outputs, recounted exactly, the same assertions:
@@TESTD@@
For (1), two more searches with `srch2.py` on moduli that 945 does not divide (from E1 spread to Z_405, Z_675, Z_1485, Z_2025 with its pairs kept; and from seven random pairs on Z_315, Z_1575, Z_189, Z_3465):
@@NOT945@@
Nothing above 4044 there. @@MODSENT@@

**Remark 66 and Remark 66′.** `test_66.py pairs`: two multisets K, K′ of six elements on one modulus divisible by 9, in two classes modulo 3; counted exactly over all 64 × 64 pairs of signings: the pairs, not both of sum 0, bad at one common d with 9 | d; asserted: at most 56, and for the multiset changed at each step (a′) of Remark 66 and (a), (b) of Lemma S6; starts built (three pairs at level 2 or 3, two triples, four with two single elements, six equal, random) and climbed on the count. `test_66.py row`: annealing inside the 3-split (6,6,2) (hash), the best of every run and a sample analysed exactly against III \ F_0 ≤ 112, II \ F_0 ≤ 450, N′ ≤ 34, the whole ≤ 596:
@@TEST66@@
56 pairs are met and not exceeded; the climbs that ended at 56 always had two multisets with a bad signing outside F_0 at different split levels, both of 3-split (2,2,2), or, in the first run only, one (2,2,2) and one (3,3): the cases of the proof with j_1 < j_1′.

**What these cannot show.** The built families follow the proofs they test. Remark D′ is tested on multisets with 4046 of one family and of my search outputs only; its (1) rests, on the side of tests, on searches. No modulus is exhausted. The annealing for Remark N14′ is weak, as said."""
teA = pick('test-e-101.out', None, 420); teB = pick('test-e-102.out', r"^seed|largest N' met", 420)
NEW_TESTS = (NEW_TESTS.replace('@@NAMED2@@', code(pick('named-after-reports.out', None, 430))).replace('@@NPRIME@@', code(pick('nprime-recount.out')))
             .replace('@@TESTE@@', code(teA + teB)).replace('@@SRCHE@@', code(pick('srchE-105.out', None, 420)))
             .replace('@@TESTD@@', code(pick('test-d-fam.out', None, 500) + pick('test-d-free.out', None, 500) + pick('test-d-outs.out', None, 500)))
             .replace('@@NOT945@@', search(['srch2-not945-a.out', 'srch2-not945-b.out'], '^obj'))
             .replace('@@TEST66@@', code(pick('test-66-pairs-201.out', None, 900) + pick('test-66-pairs-202.out', None, 900) + pick('test-66-row-203.out', None, 400))))
import glob
best_mod = {}
for f in sorted(glob.glob(D + 'srch-*.out') + glob.glob(D + 'srch2-*.out')):
    if 'nprime' in f: continue
    for l in open(f):
        if l.startswith('best of each run'):
            for mm in re.finditer(r'Z_(\d+) (\d+): (\d+) runs', l):
                best_mod[int(mm.group(1))] = max(best_mod.get(int(mm.group(1)), 0), int(mm.group(2)))
above = sorted(n for n, c in best_mod.items() if c > 4044); not945 = sorted(n for n in best_mod if n % 945)
assert above and all(n % 945 == 0 for n in above) and max(best_mod[n] for n in above) == 4046 and max(best_mod[n] for n in not945) == 4044
NEW_TESTS = NEW_TESTS.replace('@@MODSENT@@', 'In all my searches for the whole count (the files `srch-*.out` and `srch2-*.out`, by their lines "best of each run") the largest count met on a modulus that 945 does not divide is 4044 (such moduli searched: %s), and more than 4044, namely 4046, was met only on %s.' % (', '.join('Z_%d' % n for n in not945), ', '.join('Z_%d' % n for n in above)))
assert '@@' not in NEW_TESTS
for f, want33 in (('test-66-pairs-201.out', True), ('test-66-pairs-202.out', False)):
    line = [l for l in rd(f).splitlines() if 'climbs that ended at 56' in l][0]
    items = re.findall(r"\(\('(\([\d, ]+\)|None)', (\d+|None), '(\([\d, ]+\)|None)', (\d+|None)\), (\d+)\)", line); assert items, f
    has33 = False
    for ka, ja, kb, jb, k in items:
        assert ja != jb and {ka, kb} <= {'(2, 2, 2)', '(3, 3)'} and '(2, 2, 2)' in (ka, kb), (f, ka, ja, kb, jb)
        has33 |= '(3, 3)' in (ka, kb)
    assert has33 == want33, f
# sentences of NEW_TESTS that name what the outputs show
assert re.search(r"best: N' less N_5 = 2 on", rd('srchE-103.random-starts-only.out')) and re.search(r"best: N' less N_5 = 12 on", rd('srchE-104.too-hot.out'))
hist = dict((int(a), int(b)) for a, b in re.findall(r"Z_\d+ (\d+): (\d+)", SE.split('best of each run')[1])) if 'best of each run' in SE else {}
assert set(int(a) for a in re.findall(r"Z_\d+ (\d+): \d+", SE.split('best of each run')[1])) <= {0, 2, 22}

# ---------- the replacements: (name, old, new); each old stretch must stand exactly once in the text as returned
E2L = '[97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]'
new_label_line = [l for l in rd('named.out').splitlines() if l.startswith('E2, the record of the second search')]; assert len(new_label_line) == 1
REPS = []
def rep(name, old, new): REPS.append((name, old, new))

rep('head: note of the revision',
 "# Fourteen elements: β(14) = 2023/8192, with a proof (role T14)\n",
 "# Fourteen elements: β(14) = 2023/8192, with a proof (role T14)\n\n*Revised after the reports of three referees (one look each). What was changed is listed in part 8 and marked where it stands; what was added carries its mark in its title. The copy as the referees read it is `result.as-returned.md`; this text was made from it by `revise.py`, whose log of every replacement is `revision-log.txt`; the differences are in `result.changes-after-referees.diff`.*\n")
rep('part 0: the readings (the coordinator\'s point 3)',
 "not a smaller one; but the proof was written by one instance (52 minutes from the time stamp of my brief file to the assembling of this text, searches and tests included) and has been read by nobody.**",
 "not a smaller one; the proof was written by one instance (52 minutes from the time stamp of my brief file to the assembling of the text as returned, searches and tests included).** **Readings so far:** three referees, fresh instances, each alone and each briefed to assume that the text is wrong; one look each so far. The first read the divisors prime to 3 (Lemma R14, Lemma N14, and the statement that the row (10,2,2) takes from the proof of T12's Lemma N12); its verdict, in its words: \"" + VA + "\" The second read the row (10,2,2) with Fact Q, the opening of the proof of Theorem A14, Theorem B14 and Corollary D; its verdict, in its words: \"" + VB + "\" The third read the 23 other rows with Lemmas S6 and 11s; its verdict, in its words: \"" + VC + "\" Their reports are `../report-referee-t14a.md`, `../report-referee-t14b.md` and `../report-referee-t14c.md`; what each did not read or check is its part 5. **The changes made after their reports (part 8; among them the added Statement N12⁺ and the Remarks N14′, D′, 66, 66′) have been read by nobody yet.**")
rep('part 0: E2 (second report, change 3)',
 "found 4044 bad signings on Z_135, and then, by the structure of that multiset, 4046 on Z_945: the multiset " + E2L + " (seven pairs) has 4046 bad signings of 16384, counted by three programs (part 3).",
 "found 4044 bad signings on Z_135 (the multiset E1 of part 3), and a second search, which started from E1 spread to Z_945, found 4046 on Z_945: the multiset E2 = " + E2L + " (seven pairs) has 4046 bad signings of 16384, counted by three programs (part 3). (Changed after the second referee's report, its change 3. The text as returned had \"and then, by the structure of that multiset, 4046 on Z_945\". E2 came out of the second search, which started from E1 spread to Z_945; reduced modulo 135 it is another multiset with 4044, not E1. E1 spread literally to Z_945, its pairs in seven classes modulo 7, has 4046 too: part 3, at its end.)")
rep('part 0: the credit of Lemma R14 (first report, change 3)',
 "Lemma R14 (Lemma R of T12 for fourteen elements at divisors prime to 3),",
 "Lemma R14 (Q3's Remark 6.1 for fourteen elements at divisors prime to 3, read as T12's Lemma R reads it and continued as T13's Lemma F (Fc) continues it: the credit changed after the first referee's report),")
rep('part 0: five places (third report, change 4)',
 "and in four places their PROOFS, not only their statements: the rows of N1's Theorem 5 (as bounds for II ∪ III of ten elements), the proof of T12's Lemma N12 (the divisors at which a signing of N′ of twelve elements is bad), the statements (C) and (D) inside the proof of T12's Lemma X, and the counts for III in the rows (7,5) and (5,5,2) of T12's Theorem A.",
 "and in five places their PROOFS, not only their statements: the rows of N1's Theorem 5 (as bounds for II ∪ III of ten elements), the proof of T12's Lemma N12 (the divisors at which a signing of N′ of twelve elements is bad; now written out as Statement N12⁺), the statements (C) and (D) inside the proof of T12's Lemma X, the counts for III in the rows (7,5) and (5,5,2) of T12's Theorem A, and the numbers for a class of five in the first paragraph of the proof of that theorem. (The text as returned said \"in four places\"; the fifth is the third referee's change 4.)")
rep('part 0: what is used with no slack (second report, change 5)',
 "With no slack in the row (10,2,2) are used: β(10) through the rows of N1's Theorem 5 (38 signings), \"N′ of twelve elements has at most 8 signings\", and Lemma N14 (34).",
 "With no slack in the row (10,2,2) are used: the bound of N1's proof of Theorem 5 for (II ∪ III) \\ F_0 of ten elements in its row (6,2,2), 15 + 4 of 512, that is 38 signings, and through it β(6) = 11/32, (8.4) and (8.8); \"N′ of twelve elements has at most 8 signings\"; and Lemma N14 (34). (Changed after the second referee's report, its change 5: the text as returned had \"β(10) through the rows of N1's Theorem 5 (38 signings)\"; β(10) gives 40, not 38.)")
rep('part 0: what was added',
 "an entry for II in the row (10,4), which does not enter any sum).\n",
 "an entry for II in the row (10,4), which does not enter any sum).\n\n**Added after the reports** (each marked where it stands as the referee's whose it is; proofs at the end of part 2, tests at the end of part 3; read by nobody since): Statement N12⁺ (what the row (10,2,2) takes from the proof of T12's Lemma N12, written out in the second referee's words); Remark N14′ (|N_7x| ≤ 20, and |N′(B)| ≤ 22 if N_5 = ∅, both attained; the first referee's); Remark D′ (a multiset with 4046 lives on a modulus divisible by 945, so on every other modulus no multiset has more than 4044; |N′(C ∪ P)| = |N′(C ∪ P′)| = 8; P ∪ P′ is one of the two classes of four modulo 5^(i_1); the second referee's, the third from its sketch); Remark 66 (the row (6,6,2) is exactly 596, attained; the third referee's) and Remark 66′ (the like for the row (6,6) of T12's Theorem A: 64, attained). The numbers of Lemma N14 and of the table as returned stay, with the new ones beside them. **No number of Theorems A14 and B14 changes.**\n")
rep('part 1, Given: N1\'s Theorem 1, T12\'s Lemma R',
 "Lemma 2 for m = 11; Lemma 3 (b); Theorem 3 (at most 344 bad signings of 2048 for eleven elements); Theorem 5 **with the rows of its proof**. From T12: Lemma 7s;",
 "Lemma 2 for m = 11; Lemma 3 (b); Theorem 1 (at most 96 bad signings of 512 for nine elements); Theorem 3 (at most 344 bad signings of 2048 for eleven elements); Theorem 5 **with the rows of its proof**. From T12: Lemma R; Lemma 7s;")
rep('part 1, Given: note',
 "From T13: Lemma B (|N(B)| ≤ 330 for thirteen elements). Each as it stands there and for the object named.",
 "From T13: Lemma B (|N(B)| ≤ 330 for thirteen elements). Each as it stands there and for the object named. (Added after the reports: N1's Theorem 1, which the row (9,5) uses and which no \"Given\" named: change 1 of the second and of the third referee; T12's Lemma R, for Statement N12⁺. For N1's L_5, L_7, L_11 see the proof of Lemma 11s.)")
rep('Lemma R14: title, Given (first report, changes 3 and 5)',
 "**Lemma R14 (T12's Lemma R for fourteen elements, at divisors prime to 3).** *Given: (F1), (8.3).* Let B have fourteen elements",
 "**Lemma R14 (Q3's Remark 6.1, read for every divisor as T12's Lemma R reads its proof, for fourteen elements at divisors prime to 3; part (i) continues that proof as T13's Lemma F (Fc) does for thirteen elements).** *Given: (F1), Lemma G, (8.3).* (Title and \"Given\" changed after the first referee's report, its changes 3 and 5: the title as returned was \"T12's Lemma R for fourteen elements, at divisors prime to 3\", and the \"Given\" lacked Lemma G.) Let B have fourteen elements")
rep('Lemma R14: the hypothesis cannot be dropped (first report)',
 "(ii) The same for 7: if 7^l ∥ d, l ≥ 1, and level l of 7 is live, no level below l of 7 is live.\n",
 "(ii) The same for 7: if 7^l ∥ d, l ≥ 1, and level l of 7 is live, no level below l of 7 is live. (Added after the first referee's report; its example, recounted by me at the end of part 3: in (i) the hypothesis 3 ∤ d cannot be dropped. [1, 1, 2, 2, 3, 3, 4, 4, 15, 25, 30, 45, 50, 60] on Z_75 has the levels 1 and 2 of 5 live and signings bad at 75. No row uses the lemma at a d divisible by 3.)\n")
rep('Lemma N14: Given and definitions (first report, changes 5 and 2)',
 "*Given: (F1), (F2), (F3), Lemma G, (8.2) to (8.9), Lemma R14.* Let B have fourteen elements, i_1 the first live level of 5 (if there is one). Then N′(B) = N_5 ∪ N_7c ∪ N_7x ∪ N_11, where",
 "*Given: (F1), (F2), (F3), Lemma G with (H) and the fact on two elements, (8.2) to (8.7), (8.9), Lemma R14.* (\"Given\" changed after the first referee's report, its change 5: (8.8) is not used; (H) and \"a pair has two congruent elements\" are used and were not listed.) Let B have fourteen elements, i_1 the first live level of 5 (if there is one). For e′ > 1, 3 ∤ e′, all of whose levels are live for B: N_7c, N_7x, N_11 are the signings of N′(B) bad at such an e′ with largest prime 7 whose level of 7 has two full groups or one full group without a single element (N_7c); with largest prime 7 whose level of 7 has one full group with a single element (N_7x); with largest prime 11 (N_11). (These definitions added after the first referee's report, its change 2, in its words; as returned N_7c and N_11 had none, and that of N_7x, in its item below, excluded neither 3 | e′ nor levels that are not live.) Then N′(B) = N_5 ∪ N_7c ∪ N_7x ∪ N_11, where")
rep('Lemma N14: the item N_7x (first report, changes 1 and 2)',
 "- N_7x (the signings of N′(B) bad at some e′ with largest prime 7 whose level of 7 has exactly one full group, and this group has a single element) has at most 26 signings; each of them is bad at 7^l·5^(i_1) for a live level l of 7, and then",
 "- N_7x has at most 26 signings (at most 20: Remark N14′); each of them is bad at 7^l·5^(i_1) for the first live level l of 7 (as returned: \"for a live level l of 7\"; the first referee's change 1), and then")
rep('Lemma N14: 30, with the pointer to Remark N14\'',
 "So **|N′(B)| ≤ 34**; |N′(B)| ≤ 30 if N_5 = ∅; and |N′(B)| > 32 only if",
 "So **|N′(B)| ≤ 34**; |N′(B)| ≤ 30 if N_5 = ∅ (at most 22: Remark N14′); and |N′(B)| > 32 only if")
rep('new statements after Lemma N14: Remark N14\', Statement N12+',
 "(34 is attained: part 3.)\n",
 "(34 is attained: part 3.)\n\n" + REMARK_N14P + "\n\n" + STATEMENT_N12P + "\n")
rep('Lemma S6: Given (third report, change 3)',
 "**Lemma S6 (six elements).** *Given: Lemma T, (8.2) to (8.6), β(6) = 11/32.*",
 "**Lemma S6 (six elements).** *Given: Lemma T, Lemma G, (8.2) to (8.6), β(6) = 11/32.* (Lemma G added after the third referee's report, its change 3: the cases (4,1,1), (3,2,1), (2,2,2) and (4,2) pass from equal slices to N(·) by it.)")
rep('new statements after Lemma S6: Remarks 66, 66\'',
 "its 3-split is (4,1,1), (2,2,2) or (3,3), and at most 8 signings of K with sum 0 are bad at some d with 3^(j_1) | d.\n",
 "its 3-split is (4,1,1), (2,2,2) or (3,3), and at most 8 signings of K with sum 0 are bad at some d with 3^(j_1) | d.\n\n" + REMARK_66 + "\n\n" + REMARK_66P + "\n")
rep('Theorem A14: Given (second report, changes 1 and 2; third report, changes 1 and 4)',
 "*Given: Lemma T; (8.2) to (8.9); Lemma N; (8.11); Lemma N12 with its proof; Lemmas 7s, 9; Lemma X with (C), (D) of its proof; Lemma B of T13; β(6), β(8); N1's Theorem 5 with the rows of its proof; T12's Theorem A with the counts for III in its rows (7,5), (5,5,2); (G), (H), (γ); Fact Q; Lemmas R14, N14, S6, 11s.*",
 "*Given: Lemma T; (F2); (8.2) to (8.9); Lemma N; N1's Theorem 1; (8.11); Lemma N12 and Statement N12⁺; Lemmas 7s, 9; Lemma X with (C), (D) of its proof; Lemma B of T13; β(6), β(8); N1's Theorem 5 with the rows of its proof; T12's Theorem A with the counts for III in its rows (7,5), (5,5,2) and with the numbers for a class of five in the first paragraph of its proof (which cites Lemma X's first sentence and E3(5) = 3/16); (G), (H), (γ); Fact Q; Lemmas R14, N14, S6, 11s.* (Changed after the reports. As returned the line had \"Lemma N12 with its proof\" where Statement N12⁺ now stands, and it lacked (F2), which now enters through Statement N12⁺, N1's Theorem 1 and the numbers for a class of five.)")
rep('table: the row (8,4,2)', "| (8,4,2) | 460 | 96 | 590 | 576 |", "| (8,4,2) | 460 | 96 | 590 | 576; 584‡ |")
rep('table: the row (7,4,3)', "| (7,4,3) | 312 | 216 | 562 | 180 |", "| (7,4,3) | 312 | 216 | 562 | 180; 184‡ |")
rep('table: the row (6,6,2)', "| (6,6,2) | 450 | 120 | 604 | 594 |", "| (6,6,2) | 450 | 120; 112† | 604; 596† | 594; 596‡ |")
rep('table: caption (third report, change 6)',
 "for (14) it is the largest N′ met.)",
 "for (14) it is the largest N′ met. Added after the reports: † the numbers of Remark 66, which is the third referee's, beside the numbers as returned; ‡ met by the third referee (its report, section 4: for (6,6,2) and (8,4,2) on Z_945, for (7,4,3) on Z_135) and recounted by me (part 3, at its end). The entries 240 for (8,6) and 330 for (8,3,3) come from the first run of `rowsrch.py` part 0 (`rowsrch-0.first-run-with-II-0-for-10-4.out`, the run told in part 7), not from the three runs whose summaries part 3 prints; that run is included in this column, which the caption as returned did not say: the third referee's change 6.)")
rep('new statement after Corollary D: Remark D\'',
 "Every multiset without 4046 has at most 4044, and 4044 is attained (on Z_135: part 3).\n",
 "Every multiset without 4046 has at most 4044, and 4044 is attained (on Z_135: part 3).\n\n" + REMARK_DP + "\n")
rep('proof of Lemma N14, q = 7: the missing step (first report, change 1)',
 "*q = 7.* e′ = 7^l·5^k with k = 0 or, by Lemma R14 (i), k = i_1; x has order 5^k. There are at most two full groups at level l.",
 "*q = 7.* e′ = 7^l·5^k with k = 0 or, by Lemma R14 (i), k = i_1; x has order 5^k. By Lemma R14 (ii), for d = e′, l is the first live level of 7. So every e′ with largest prime 7 has the same l, one structure of level l decides between (A), (B), (C), and these exclude each other. (These two sentences added after the first referee's report, its change 1, in its words: by (F3) fourteen elements can have two live levels of 7; the counts of (A), (B), (C) are for one level and one structure, and N_7c, N_7x are unions over the live levels.) There are at most two full groups at level l.")
rep('proof of Lemma 11s: N1\'s L_5, L_7, L_11 (third report, change 5)',
 "**Proof of Lemma 11s.** Bad = X ∪ L_5 ∪ L_7 ∪ L_11 (N1's Lemma 2).",
 "**Proof of Lemma 11s.** Bad = X ∪ L_5 ∪ L_7 ∪ L_11 (N1's Lemma 2). (Added after the third referee's report, its change 5: X, L_5, L_7, L_11 are N1's, as its part 1 has them: X = \"bad at some 3^i, i ≥ 1, and not at 1\"; L_5 = L_(5,i) for the first live level i of 5; L_7 = L_(7,i) and L_11 = L_(11,i) for the one live level of 7, of 11; each empty if the prime has no live level. Read as \"bad at some d whose largest prime is q\" at any level, the numbers below fail, by the referee's test.)")
rep('proof of Theorem A14, opening: nine elements (second and third report, change 1)',
 "of nine: at most 96, at most 30 with a sum other than ±3, and \"bad plus other sum\" at most 126 (Lemma 9), |N| ≤ 26;",
 "of nine: at most 96 (N1's Theorem 1); at most 30 with a sum other than ±3 and \"bad plus other sum\" at most 126 (Lemma 9 (b)), |N| ≤ 26;")
rep('row (9,5): the sources of the two bounds',
 "with b, o for C_9 as above (b + o ≤ 96, o ≤ 30):",
 "with b, o for C_9 as above (b + o ≤ 96 by N1's Theorem 1, o ≤ 30 by Lemma 9 (b)):")
rep('row (10,2,2): Statement N12+ in place of the passage (second report, change 2)',
 "Now η is bad at e_1 and at e_2 and its sum is not 0. By the proof of Lemma N12, applied to A and to the divisor e_r: (F2) brings η down to a divisor e′_r | e_r, e′_r > 1, all of whose levels are live for A, and that proof shows e′_r = 5^(i) or 7^l·5^(i), where i is the first live level of 5 of A and l the live level of 7 of A (the largest prime 11 is impossible; with largest prime 5, e′ = 5^i; with largest prime 7, e′ = 7^l·5^k with k = i, since \"in each of (i) to (iv), k ≥ 1\"). Let g be the smaller of e′_1, e′_2;",
 "Now η is bad at e_1 and at e_2 and its sum is not 0. By Statement N12⁺, for A and for the divisor e_r, η is bad at a divisor e′_r of e_r equal to 5^(i) or 7^l·5^(i), where i is the first live level of 5 of A and l the live level of 7 of A (r = 1, 2). (As returned, the passage that is now the proof of Statement N12⁺ stood here: the second referee's change 2.) Let g be the smaller of e′_1, e′_2;")
rep('row (10,2,2), III: N1\'s own test of its rows (second report, optional point 6)',
 "(the row (6,2,2): 15 + 4; the rows (7,3) and (4,3,3) have 18, all others less).",
 "(the row (6,2,2): 15 + 4; the rows (7,3) and (4,3,3) have 18, all others less; N1's part 3 has these numbers, \"its numbers for II and III together\", as a column of its table of tests: the second referee's pointer, added after its report; I read that table).")
rep('row (6,6,2): pointer to Remark 66',
 "(With 20 in both orders the row would be 450 + 168 + 34 = 652.)",
 "(With 20 in both orders the row would be 450 + 168 + 34 = 652.) (Added after the third referee's report: the pairs number at most 56, not 60, so III has at most 112 and the row is 596, attained: Remark 66.)")
rep('end of part 2: the new proofs',
 "All counts are even, so \"not 4046\" is \"at most 4044\". ∎\n\n## 3. The tests",
 "All counts are even, so \"not 4046\" is \"at most 4044\". ∎\n\n" + NEW_PROOFS + "\n\n## 3. The tests")
rep('part 3, first paragraph: what is recounted (first report, change 4)',
 "and every record, and in the tests of the rows every multiset that is set against a statement, is recounted exactly; `test_cross.py` alone sets counts by hash against a statement",
 "and every record of the searches for the whole count, and in the tests of the rows every multiset that is set against a statement, is recounted exactly; the records of the annealing for N′ are hash counts and were not recounted; a hash can only take more signings for bad, so \"nothing above 34\" stands (changed after the first referee's report, its change 4, the last two clauses in its words: the text as returned said \"every record\"; the best multiset of each modulus of that run has since been recounted exactly: the end of this part); `test_cross.py` alone sets counts by hash against a statement")
rep('part 3: the label of E2 in the printed lines (second report, change 3)',
 "E2, E1 spread to Z_945 with the seven pairs in seven classes modulo 7: " + E2L + " on Z_945: count14.count 4046, eng.values 4046, t14lib 4046: EQUAL",
 new_label_line[0])
rep('part 3: note on the label',
 "34 (N′: 32 at 5 and the two signings with fourteen equal signs at 7).\n",
 "34 (N′: 32 at 5 and the two signings with fourteen equal signs at 7). (The label of E2 in the first block was changed after the second referee's report, its change 3: `named.py` printed \"E2, E1 spread to Z_945 with the seven pairs in seven classes modulo 7\", which E2 is not; the label in the program was corrected and the program run again, with no other line changed; its output as returned is kept as `named.as-returned.out`.)\n")
rep('part 3: the annealing for N prime is by hash',
 "an annealing for N′ itself met 34 and nothing above (on Z_55 and Z_77, where 7 or 5 is missing, 32 and 2).",
 "an annealing for N′ itself met 34 and nothing above (on Z_55 and Z_77, where 7 or 5 is missing, 32 and 2). (Hash counts; the best multiset of each of its seven moduli was recounted exactly after the first referee's report, with the same numbers: the end of this part.)")
rep('part 3: srchS.py, what its objective is (second report, change 4)',
 "objective \"II outside F_0 and N′\" on moduli with 3 ∥ n, where the bound is 420 + 8, and \"III outside F_0 and N′\" where it is 152;",
 "objective \"II outside F_0 and N′\", that is \"bad at some d with 3 ∥ d, outside F_0 and N′\", where the bound is 420 + 8 (the text as returned said \"on moduli with 3 ∥ n\", which is wrong: four of the eight moduli of these runs are divisible by 9; the second referee's change 4), and \"III outside F_0 and N′\" where it is 152;")
rep('end of part 3: the new tests',
 "**What the tests cannot show.** No modulus is exhausted for fourteen elements.",
 NEW_TESTS + "\n\n**What the tests cannot show** (as returned). No modulus is exhausted for fourteen elements.")

rep('part 4: what was read after the reports',
 "`check_mixed.py`, `eng2.py`, the authors' libraries of this morning: not opened.\n",
 "`check_mixed.py`, `eng2.py`, the authors' libraries of this morning: not opened.\n- **Read after the reports** (for the credits and for the added statements; the first referee's change 3 and the third's change 2 name the places): Q3's Remark 6.1 with its proof; N1's Lemma 5 with its proof, the statement of its Theorem 1, its definition of L_5, L_7, L_11 in its part 1, and the table of its part 3 for Theorem 5; T13's Lemma F (statement), the proof of its (Fc), the first lines of the proof of its (B7), the statement of its Lemma A7, and the item \"Fifteen elements\" of its part 7 with the lines of `fifteen.py` printed there; in T12's part 3 the lines on its second referee's larger values (for Remark 66′); the three referees' reports, whole. What stands in these places is what the reports say of them; I found no difference. Of the referees' programs and outputs I read nothing; the multisets that the reports name were recounted by my own programs.\n")
rep('part 5: a quotation of T12 (third report, change 7)',
 "with the remark that there \"the common divisor must be followed\" (Lemma S6 does that),",
 "with the remark that the rows with two classes of even size \"need the common divisor to be followed\" (Lemma S6 does that; the quotation was not T12's wording as returned and is corrected after the third referee's report, its change 7),")
rep('part 5: Q3\'s and T13\'s (first report, change 3)',
 "(Lemma 9 (a)), which Lemma 11s repeats for eleven elements.\n",
 "(Lemma 9 (a)), which Lemma 11s repeats for eleven elements.\n- **Q3's and T13's, for the divisors prime to 3** (added after the first referee's report, its change 3; I read the places: part 4). Lemma R14 (ii) is Q3's Remark 6.1 for q = 7 (\"if two levels i < i′ of q are live and L_(q,i′) ≠ ∅, then m ≥ 3q − 2\"; \"for q = 7, m ≥ 19\"), read for every divisor as T12's Lemma R reads its proof; T13's (B7) uses it for thirteen elements (\"13 < 19\"). For Lemma R14 (i): T13's Lemma F (Fc), with its proof, makes the same continuation of the proof of Remark 6.1 for thirteen elements: every subclass has at least two elements, the one that holds G′ at least five, \"G′ outside G would need 15 elements\", a pair forms one subclass; there the event is not empty (structure ((5,2,2,2,2); 0)). Lemma R14 (i) is that argument for fourteen elements at divisors prime to 3, where the event is empty. And the item \"Fifteen elements\" of T13's part 7, its point (b), with the lines of its `fifteen.py` printed there, has for fourteen elements, unproved there: at pure powers of 5 with sum not 0, 32 for (4,4,2,2,2), 30 for (6,2,2,2,2), 20 for (5,1,1,1,1) with (1,1,1,1,1), 18 for (3,3,1,1,1) with (1^5); at 7, 20 for (8,1^6) (nine elements at a power of 5 with (5,1,1,1,1)); and \"at 11 two signings with ((4,1,…,1); 0), which need five classes of 5\". The text as returned credited only T12's item, for the 30 and the 32.\n")
rep('part 5, Mine: Lemma R14, Lemma N14 (first report, change 3)',
 "Lemma R14; Lemma N14 with the bound 34 and the statement \"N_5 ≠ ∅ excludes N_7x and N_11\";",
 "Lemma R14 (i) for fourteen elements; Lemma N14: the full list, the proofs, the cross statement and the 34 (reworded after the first referee's report, in its words; the three sources are named in the item above: Q3's Remark 6.1 with T12's Lemma R, T13's (Fc), T13's numbers for fourteen elements);")
rep('part 5, Mine: Lemma S6 (third report, change 2)',
 "Lemma S6; Lemma 11s (a corollary of N1's lemmas);",
 "Lemma S6, which carries N1's Lemma 5 (six elements on Z_(3^a), proved by the same seven 3-splits) to every odd modulus through Lemma T and (8.2) to (8.6); new are the case (4,1,1), \"bad only at d with 3^(j_1) | d\" and the count 8 of (b) (this credit added after the third referee's report, its change 2, in its words; I read N1's Lemma 5 with its proof: it goes through the same seven 3-splits, with the same conclusions for (3,3) and (2,2,2), and has (4,1,1) empty by parity on a power of 3); Lemma 11s (a corollary of N1's lemmas);")
rep('part 5, Mine: E2 (second report, change 3)',
 "the multisets E1 and E1b (found by the search), E2 (E1 spread to Z_945 so that the seven pairs take seven classes modulo 7, which Lemma N14's case (B) says adds the two signings with equal signs);",
 "the multisets E1 and E1b (found by the first search) and E2 (changed after the second referee's report, its change 3: E2 came out of the second search, which started from E1 spread to Z_945; reduced modulo 135 it is another multiset with 4044, not E1; what sent me to Z_945 is Lemma N14's case (B): seven pairs in seven classes modulo 7 add the two signings with equal signs; E1 spread literally in that way has 4046 too, by the referee's count and by mine);")
rep('part 5: the referees\'',
 "Fact Q is elementary and surely classical; I claim nothing for it.\n",
 "Fact Q is elementary and surely classical; I claim nothing for it.\n- **The referees'** (added after the reports). The first referee's: the step with Lemma R14 (ii) in the case q = 7 of Lemma N14; the definitions of N_7c, N_7x, N_11; Remark N14′ with its multiset on Z_385; the example on Z_75 under Lemma R14; the account of T12's proof used in the proof of Statement N12⁺. The second referee's: the wording of Statement N12⁺; the three statements of Remark D′ with the arguments for (1) and (2) and a sketch for (3) (the proof of (3) as it stands is made from the sketch by me); that E2 is not E1 spread, and the example of E1 spread literally. The third referee's: Remark 66 with its multiset on Z_945; Remark 66′ with its multiset on Z_135; the multisets with 584 and 184; and, with the second, the missing citation of N1's Theorem 1.\n")
rep('part 6, item 2: now a statement',
 "A referee should check that this is what that proof gives, for the given e and not only for some e.",
 "A referee should check that this is what that proof gives, for the given e and not only for some e. (After the reports: it is now Statement N12⁺; the first and the second referee checked this point and found that the proof gives it for the given e.)")
rep('part 6, item 7 (first report, change 1)',
 "7. **Lemma R14** (short; its part (ii) is not used in the proof of Lemma N14 as written).",
 "7. **Lemma R14** (short; part (ii) is used in the case q = 7 of Lemma N14). (Changed after the first referee's report, its change 1: as returned the bracket said that part (ii) is not used; it has to be used.)")
rep('part 6: item 11',
 "10. That the texts I rest on are right: I checked none of their proofs line by line (part 4).\n",
 "10. That the texts I rest on are right: I checked none of their proofs line by line (part 4).\n11. (Added after the reports.) What was added after the reports, read by nobody: first Remark D′ (3), whose proof I made from the second referee's sketch; then Remark N14′ and Remark 66, each a referee's argument that nobody had read, by its own words, written out by me; Remark 66′; the proof of Statement N12⁺ as I wrote it; the step that N_7c and N_7x exclude each other, on which the 22 rests.\n")
rep('part 7: the largest size of N_7x (first report, change 6)',
 "the true largest size of N_7x (26 is a bound from (8.9); what was met beside an empty N_5 is in the lines of `test_cross.py`);",
 "the true largest size of N_7x (not done in the text as returned, where 26 is a bound from (8.9); it is 20, by Remark N14′, added after the first referee's report: its change 6 and its point E);")
rep('part 7: the numbers met (third report, change 6)',
 "the row (6,6,2) at 604, met at 594; the row (8,4,2) at 590, met at 576)",
 "the row (6,6,2) was proved at 604 and met at 594 in the text as returned, and is 596, attained, by Remark 66; the row (8,4,2) is proved at 590, met at 576 by me and at 584 by the third referee; changed after its report, its change 6)")
rep('part 7: readings',
 "No referee has read anything. Nothing in Lean.",
 "No referee had read anything when the text was returned; three have read it since, one look each (part 0). Nothing in Lean.")
REV_MIN = round((time.time() - max(os.path.getmtime(F + f) for f in ('report-referee-t14a.md', 'report-referee-t14b.md', 'report-referee-t14c.md'))) / 60)
rep('part 7: the process of the revision',
 "the others are checked against the outputs by that program each time it runs.\n",
 "the others are checked against the outputs by that program each time it runs.\n- **Process of the revision after the reports.** The text was changed by one program (`revise.py`) from the copy as returned, which is read-only and stays as it was; the program asserts that each old stretch stands exactly once there, writes every replacement, old words and new, into `revision-log.txt`, and the line differences into `result.changes-after-referees.diff`; the verdicts in part 0 are read by it from the reports, the blocks of output lines from the output files, and the numbers that the new sentences name are checked by it against those files. New runs (all through the cap script): `named2.py`, `nprime_recount.py`, `named.py` again with the label corrected; `test_e.py` twice and `srchE.py` three times (the first two say nothing, as told at the end of part 3); `test_d.py` in its three modes and `srch2.py` twice on moduli that 945 does not divide; `test_66.py` three times; and one short trial each of `test_e.py` and `test_66.py`, not saved. **Slips of process in the revision:** (1) a trial of `test_66.py` of about fifteen seconds was started while three runs of mine were going: four processes for that time; the rule is three. (2) Lists of running processes showed me again a program name of the other role with its arguments; I opened nothing of it. From the time stamp of the last of the three report files to this run of `revise.py`: " + str(REV_MIN) + " minutes (two readings by command).\n")
rep('part 7: files',
 "the pieces in `parts/`; `result.md` (this text).",
 "the pieces in `parts/`; `result.md` (this text). Added in the revision: `result.as-returned.md` (the text as the referees read it; read-only), `revise.py`, `revision-log.txt`, `result.changes-after-referees.diff`; the programs `named2.py`, `nprime_recount.py`, `test_e.py`, `srchE.py`, `test_d.py`, `test_66.py` and the edits `edit9.py` to `edit13.py`, with the trial copy `revise_dry.py` (its three trial outputs were removed); the outputs `named-after-reports.out`, `named.as-returned.out` (and `named.out` anew), `nprime-recount.out`, `test-e-*.out`, `srchE-*.out`, `test-d-*.out`, `test-66-*.out`, `srch2-not945-*.out`.")

PART8 = r"""

## 8. Changes after the three referees' reports (read by nobody yet)

The reports are `../report-referee-t14a.md` (the first referee: Lemmas R14 and N14 and what the row (10,2,2) takes from T12's proof of Lemma N12), `../report-referee-t14b.md` (the second: the row (10,2,2), Fact Q, the opening of the proof of Theorem A14, Theorem B14, Corollary D) and `../report-referee-t14c.md` (the third: the 23 other rows, Lemmas S6 and 11s). None found a gap that changes a statement or a number; their verdicts are quoted in part 0. Each change below is marked where it stands. No number of Theorems A14 and B14 is changed.

**The first referee's required changes.**
1. *The missing step in the case q = 7 of Lemma N14.* Added to the proof, in the referee's words: "By Lemma R14 (ii), for d = e′, l is the first live level of 7. So every e′ with largest prime 7 has the same l, one structure of level l decides between (A), (B), (C), and these exclude each other." In the statement "for a live level l of 7" is now "for the first live level l of 7"; part 6, item 7 now says that part (ii) is used.
2. *Definitions in the statement of Lemma N14.* N_7c, N_7x, N_11 are now defined before the first use, in the referee's words; the bracket that defined N_7x in its item is gone.
3. *Credits.* The title of Lemma R14 and part 5 now name Q3's Remark 6.1 (for R14 (ii)), T13's Lemma F (Fc) with its proof (for R14 (i)) and the item "Fifteen elements" of T13's part 7 with the lines of its `fifteen.py` (for the numbers 32, 30, 20, 18, the 20 of (8,1^6) and the two signings at 11); "Mine" reads as the referee words it. I read the three places (part 4); they say what the report says.
4. *Part 3, "every record … is recounted exactly".* Reworded in the referee's words; and the best multiset of each of the seven moduli of the annealing for N′ is now recounted exactly (end of part 3: no difference).
5. *"Given" lines.* Lemma R14: Lemma G added. Lemma N14: (8.8) taken out; (H) and the fact on two elements added.
6. *Part 7, the largest size of N_7x.* Taken with the referee's point E as Remark N14′: it is 20.
Its optional sentence for the row (10,2,2) ("every step of that proof after its first sentence is about an arbitrary such e′; l is unique by (F3)") stands in the proof of Statement N12⁺.

**The second referee's required changes.**
1. *N1's Theorem 1 and (F2).* N1's Theorem 1 is in the "Given" of part 1 and of Theorem A14; the list of numbers reads, in the referee's words, "of nine: at most 96 (N1's Theorem 1); at most 30 with a sum other than ±3 and 'bad plus other sum' at most 126 (Lemma 9 (b))"; the row (9,5) names the two sources. (F2) is in the line of Theorem A14.
2. *Statement N12⁺.* Written out as a statement of part 1 with its "Given", in the referee's words; its proof (end of part 2) is the passage that stood in the row (10,2,2), which now cites the statement.
3. *E2 is not "E1 spread to Z_945".* Changed in part 0, in the label printed in part 3 (the program's label corrected and the program run again) and in part 5, with the referee's sentence. The referee's example of E1 spread literally was counted by me: 4046 (end of part 3); so was E2 reduced modulo 135: 4044, and no map x ↦ ux + t carries E1 onto it.
4. *`srchS.py`.* "on moduli with 3 ∥ n" replaced by what the program does: "bad at some d with 3 ∥ d".
5. *Part 0, "with no slack".* Now names the bound 15 + 4 of N1's row (6,2,2) and through it β(6), (8.4), (8.8), not β(10).
Its optional point 6 (N1's own test of the numbers for II and III together) is cited in the row (10,2,2).

**The third referee's required changes.**
1. *The row (9,5) and N1's Theorem 1.* As the second referee's change 1.
2. *Credit for Lemma S6.* Part 5 now has the referee's wording on N1's Lemma 5; I read that lemma with its proof (part 4): it is as the report says.
3. *"Given" of Lemma S6.* Lemma G added.
4. *"In four places their proofs".* Part 0 now counts five; the line of Theorem A14 names the numbers for a class of five and what T12 cites for them.
5. *Lemma 11s.* The proof now says that X, L_5, L_7, L_11 are N1's, at which levels, and that the numbers fail for another reading.
6. *The column "largest met" and part 7.* The caption says that the first run of `rowsrch.py` part 0 is included; the referee's larger values 596, 584, 184 stand in the table beside mine (recounted by me); part 7 follows.
7. *A quotation.* T12's words are now quoted as they stand: "need the common divisor to be followed".

**What the referees drew and the text had not** (each a statement of its own in part 1, with its proof at the end of part 2 and its tests at the end of part 3; read by nobody).
- Remark N14′ (the first referee's point E): taken whole. The numbers 26 and 30 of Lemma N14 stay, with 20 and 22 beside them.
- Remark D′ (the second referee's three consequences): taken whole; for (3) the report has a sketch, and the proof is mine: it adds the step that P′ cannot be a whole class of two of B and uses Statement N12⁺ for "5^(i_1) | e".
- Remark 66 (the third referee's part E): taken whole; the table keeps 120 and 604 with 112 and 596 beside them. Remark 66′, on the row (6,6) of T12's Theorem A: taken as a remark about that text.
- Under Lemma R14: the first referee's example on Z_75 (from the table of its verdicts) that the hypothesis 3 ∤ d cannot be dropped in (i); recounted by me (end of part 3).
- Nothing that the reports drew is left out.

**Found by me while doing this.** (1) The first run of the new annealing `srchE.py` found nothing and would have looked like a confirmation; it and a second run are kept and named as saying nothing (end of part 3). (2) In "What the tests cannot show" the heading now says "(as returned)", because the paragraph speaks of the tests of the text as returned. (3) The bracket on Lemma R14 in part 0 ("Lemma R of T12 for fourteen elements") was a credit of the same kind as the lemma's title and is changed with it. I found nothing else wrong; I changed nothing else of substance."""
rep('end of the text: part 8',
 "the pieces in `parts/`; `result.md` (this text).",
 None)   # placeholder, handled below: part 8 is appended after the files line
REPS.pop()

# the numbers of runs named in part 7
assert len(glob.glob(D + 'test-e-1*.out')) == 2 and len(glob.glob(D + 'srchE-*.out')) == 3 and len(glob.glob(D + 'test-66-*.out')) == 3 and len(glob.glob(D + 'srch2-not945-*.out')) == 2 and len(glob.glob(D + 'test-d-*.out')) == 3
# ---------- apply, log, write
out = src; log = []
for name, old, new in REPS:
    k = src.count(old); assert k == 1, (name, 'old stretch stands %d times in the text as returned' % k)
    k2 = out.count(old); assert k2 == 1, (name, 'old stretch stands %d times in the text being made' % k2)
    out = out.replace(old, new); log.append((name, old, new))
assert out.rstrip().endswith("`srch2-not945-*.out`."), out[-200:]
out = out.rstrip('\n') + PART8 + '\n'
left = re.findall(r'@@\w+@@', out); assert not left, left
open(D + 'result.md', 'w').write(out)
with open(D + 'revision-log.txt', 'w') as f:
    f.write('revise.py: %d replacements made in result.as-returned.md (sha256 %s), each old stretch found exactly once; then part 8 appended.\n' % (len(log), hashlib.sha256(src.encode()).hexdigest()))
    for i, (name, old, new) in enumerate(log, 1):
        f.write('\n===== replacement %d: %s\n----- old (%d characters):\n%s\n----- new (%d characters):\n%s\n' % (i, name, len(old), old, len(new), new))
    f.write('\n===== appended at the end: part 8 (%d characters)\n%s\n' % (len(PART8), PART8))
a = src.splitlines(keepends=True); b = out.splitlines(keepends=True)
diff = list(difflib.unified_diff(a, b, 'result.as-returned.md', 'result.md', n=0))
open(D + 'result.changes-after-referees.diff', 'w').write(''.join(diff))
print('result.md written: %d characters (as returned: %d); replacements %d; lines changed or added in the diff: %d; minutes since the last report: %d' % (len(out), len(src), len(log), sum(1 for l in diff if l.startswith('+') and not l.startswith('+++')), REV_MIN))
