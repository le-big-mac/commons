"""Role K23, after the second looks.  Makes result.md from result.as-at-second-look.md (which stays untouched): the
replacements of revise5_repl.txt (every old text must stand exactly once), the last list at the end of part 8;
asserts that every quotation in the list below stands in the report it is quoted from, and that the names and
numbers of T23 and O23 as revised stand in the copies frozen for the second looks; writes the sha256."""
import hashlib
R = '/home/agent3/lean/lift-check/even/round23/'
txt = open('result.as-at-second-look.md').read(); n = 0
for b in open('revise5_repl.txt').read().split('\n#####\n'):
    if not b.strip(): continue
    old, new = b.split('\n=====>\n'); old = old.strip('\n'); new = new.strip('\n')
    assert txt.count(old) == 1, (txt.count(old), old[:80])
    txt = txt.replace(old, new); n += 1
txt = txt.rstrip('\n') + '\n\n' + open('part8-last.md').read().rstrip('\n') + '\n'
K2 = open(R + 'report-referee-k23-2.md').read(); T2 = open(R + 'report-referee-t23a-2.md').read()
QK = ['said of the paragraph "q = 17 or 19", where f is stripped; the report\'s sentence is short by these words: for q = 13 the two signings of X(B) have f = 11^b',
      '*Given: (X3), (X4); Proposition M2 (a), (b), with the first lines of the proof of (b) (Lemma A23 (A3) and, for the exponents i_p, Lemma K (K2)); (F2).*',
      'two things of this text stand too, each credited to this text: T23\'s Remark X is (X4) here, **equal**, with a proof of its own (',
      'T23\'s Remark S0′ is the remark in (A3) here with its scope, **equal** (its (c) adds that the two signings "S_3 against the rest" are not bad at 11^a·3^(i_3) for a > a_11). Only here: Lemma H as a statement; (X3) and (X5); the referee\'s (X1′).',
      'adds 943676 for sets that are not pairwise disjoint (its Proposition D′, its second referee\'s; 943612 and 943374 by which pair meets): **compatible**, sharper in T23; here only the crude 943702.',
      'by its Proposition E′ (its second referee\'s): the two 947054 are **equal**, by one argument up to its last line (Z_23 ⊂ Z_11; |Z_13^0| ≤ 944; X ≠ ∅ only in (Ξ1), T23\'s (e2); there my referee takes |Z_13^0| ≤ 90 from the table, and T23 shows Z°_13 = ∅ from (v), which gives its 946112 in that sub-case); 947058 and 947056 are **compatible** with them, weaker; none is claimed attained.',
      'it has the line for sets that are not pairwise disjoint too (its second referee\'s change 1; the same line as in the proof of Proposition 4 here): **equal**. T23 as revised adds its Proposition 3′, the exact count on every set Π for a multiset with (i) to (iv) and the conditions among (v) to (viii) for the primes of Π: **compatible**, further in T23; its largest value (a ≤ 1, b = 0, h ≤ 1, S_3 ⊄ T_19) is the number of Proposition 4 here.',
      'M by this text alone, and so β(23) by this text alone (Remark F: only GIVEN O23\'s Theorem O23);',
      '(Σ_(b∈T) ε_b·x^b = 0 is the statement; a sum with integer coefficients that is 0 at one root of order d″ is 0 at every root of that order, as in Q3\'s Lemma G (i) with its "(bad at d″)").',
      'T23 as revised has 947054 as well (its Proposition E′, its second referee\'s, with at most 946112 when X ≠ ∅). None of the three numbers is claimed attained',
      'The other texts as returned (and, where an item says "as revised", as revised after their referees\' reports: `result.as-at-second-look.md` beside each): T23',
      'T23\'s (x) as returned said "T_19 does not contain S_3" and meant, as here, that it does not contain both elements of S_3; as revised it says so in the words of (x) here',
      'T23\'s Corollary and the paragraph on the kind here: **equal** for the systems with 3, 5, 7 among their primes, which are those of the setting M (947100, with (iv) to (x)); T23\'s Corollary speaks of every system of the kind, by its cases outside the setting M.',
      'O23 as revised adds its Theorem O23′ (the same 936492, with sharper side numbers: 904914 + |N′(D)| and 923980 in its case (O2), 934398 in the first half of (O3)); Theorem O23 stands as returned. Nothing here states a number outside the setting M.',
      'none of them used here. In the texts as revised: "Remark F" stands in each of the four for its own account; T23\'s "Remark X" is (X4) here, and "Proposition X" stands for other statements here and in O23; T23\'s "Proposition 3′" has no like here.',
      'with which O23\'s (O2) reads 904946 + 8206 = 913152 (O23 as revised says so itself, in its Corollary N, and has 913120 with its Proposition R2);',
      'All nine changes are made as I asked, and nothing that should have stayed was changed.',
      'After the five required replacements the text, and what I read as new in it — (X5), (G iii′) and Remark F — may stand as it is.',
      'Every step is as I meant it.', 'This is not an independent reading.', '(X5), read as new — holds with a replacement.', '(G iii′), read as new — holds.',
      'The scope in the remark in (A3) — holds.',
      'I tested it: on six multisets of twenty-two elements with classes (2^11) that do not split, 2050 signings are bad at 11 and 2048 at every 11^a with a ≥ 2, a level that is not live',
      'Remark F against the three other texts as revised — holds with replacements',
      'Against the texts as returned, each "equal" and "compatible" is right. Against the texts as revised, three sentences are out of date.',
      'The sums in the text (607, 60, 409, 116) are the sums of its five output lines. Those first lines stand in the output files, and the error files are empty.']
QT = ['too wide as worded: for the two signings of X(B), at the divisor 13^a·11^b·3^(i_3), the cofactor is 11^b; it is 1 for every other signing',
      'Lemma A23 (A3) and Lemma K for the exponents (the first lines of the proof of Proposition M2 (b))', 'proof uses the exponents, not those statements',
      "K23's (X1′): holds with a replacement.", 'The proof is right step by step', "K23's (X5): holds as written.", 'Everything holds.', 'may stand as it is after replacements 5 and 7.']
for q in QK: assert q in txt and q in K2, ('my referee', q[:60], q in txt, q in K2)
for q in QT: assert q in txt and q in T2, ("T23's first referee", q[:60], q in txt, q in T2)
T = open(R + 't23/result.as-at-second-look.md').read(); O = open(R + 'o23/result.as-at-second-look.md').read()
for s in ['Remark X', 'Remark S0′', 'Proposition D′', 'Proposition E′', 'Proposition 3′', '943676', '943612', '943374', '947054', '946112', 'S_3 against the rest', 'does not contain both elements of S_3']:
    assert s in T, ('T23 as revised', s)
for s in ['Theorem O23′', '936492', '904914', '923980', '934398', 'Corollary N', '913152', '913120', 'Proposition R2']:
    assert s in O, ('O23 as revised', s)
open('result.md', 'w').write(txt)
h = hashlib.sha256(txt.encode()).hexdigest()
open('result.after-second-looks.sha256', 'w').write(h + '  result.md\n')
print('result.md: %d bytes, %d lines; replacements made: %d; quotations checked: %d of my referee, %d of T23\'s first referee; names and numbers found in the frozen copies: 12 of T23, 9 of O23; sha256 %s' % (len(txt.encode()), txt.count('\n'), n, len(QK), len(QT), h))
