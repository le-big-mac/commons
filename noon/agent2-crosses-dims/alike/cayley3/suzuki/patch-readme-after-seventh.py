"""patch-readme-after-seventh.py -- the mends that the checker's seventh look asked of the write-up, put into its maker make-readme-sz8.py
(17 December 2026).  Every pattern is asserted to stand once before anything is written; a copy of the maker as it stood is kept
(make-readme-sz8.before-seventh.py.txt).  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); R = []
# the seventh report is read too, and its quotations held
R.append(("REP = open('/home/agent2/cayley-census/cubic/reader/check-B-sixth-report.md', encoding='utf-8').read(); HC = rd('hold-checker.out')\n",
          "REP = open('/home/agent2/cayley-census/cubic/reader/check-B-sixth-report.md', encoding='utf-8').read(); HC = rd('hold-checker.out')\n"
          "REP7 = open('/home/agent2/cayley-census/cubic/reader/check-B-seventh-report.md', encoding='utf-8').read()\n"
          "for q in ('Nothing I found changes a headline. Every figure I could hold agrees.', 'In the other 5 they are roots modulo both primes (multiplicity 28); no proof that they are eigenvalues is given, and none is needed.',\n"
          "          'The vectors that count each class in each coset have rank 11 of 11 for a subgroup of order 13 and for one of order 7. So every irreducible representation has a vector fixed by each.',\n"
          "          'The 18 classes of sets that do not generate give graphs in pieces; each piece is a Cayley graph of a proper subgroup, which is solvable with 7 dividing its order at most once (the ATLAS list), so the section on solvable groups, or the count of 14, rules it out.',\n"
          "          'the same by my subgroups; the subgroups of 24 elements, which your control does not use, add none; no filled graph is refused.',\n"
          "          'A filled graph on 14 × an odd number of points comes from a group of twice an odd number of elements; such a group is solvable (a subgroup of index 2 of odd order; Feit and Thompson, on trust), so by the statement on solvable groups 49 divides its order.',\n"
          "          'Then G/N either is a group of maps y → ay + b modulo 7, and no Cayley graph of G with three neighbours can be filled; or it has a non-abelian simple normal subgroup whose order 7 divides.',\n"
          "          'The census agrees where this says more than the solvable statement: no filled graph at 420, 1260, 2100, 3780, 4620 (6,001 graphs).'):\n"
          "    assert q in REP7, 'not in the seventh report: ' + q[:50]\n"
          "assert int(sz.group(1)) - int(sz.group(3)) + int(sz.group(2)) - int(sz.group(4)) == 18 and 'under conjugation alone: the checker 565 and 255' in HC and '| PGL(2,13) | 169 (78, 91) | 479, 172 | 479, 172 | 327 + 97 = 424 | 320 | 42 | 36 | solver not asked |' in REP7\n"))
# 3: my account of its look
R.append(('''  It tried the equation in whole numbers: on the 336 symmetries of the Coxeter graph with 49 subgroups whose order 7 does not divide
  ("holds in all {tr.group(1)} trials"); on {rnd.group(1)} generating sets of that group taken at random, {rnd.group(2)} of them filled by the solver: no filled
  set is refused, and {rnd.group(4)} of the {rnd.group(5)} unfilled ones are, {rnd.group(6)} of them graphs that have all three eigenvalues; on larger graphs of its making
  with reflections; and on subgroups whose order 7 does divide,''',
          '''  It tried the equation in whole numbers on the 336 symmetries of the Coxeter graph with 49 subgroups whose order 7 does not divide
  ("holds in all {tr.group(1)} trials") and on larger graphs of its making with reflections. It tried the conclusion, by determinants modulo a
  prime (one that is not 0 is a proof; a 0 is not), on {rnd.group(1)} generating sets of that group taken at random, {rnd.group(2)} of them filled by the
  solver: no filled set is refused, and {rnd.group(4)} of the {rnd.group(5)} unfilled ones are. And it tried it on subgroups whose order 7 does divide,'''))
R.append(('''  generate the group ({k1.group(4)} and {k2.group(4)} under conjugation alone): my numbers. Its verdict:''',
          '''  generate the group: my numbers (so are its classes under conjugation alone, generating or not: 565 and 255). Its verdict:'''))
R.append(('''has −1 as an eigenvalue because 1_A − 1_C is an eigenvector."), and by the lemma''',
          '''has −1 as an eigenvalue because 1_A − 1_C is an eigenvector."; at its next look it put the second sentence more carefully: "In the other 5
  they are roots modulo both primes (multiplicity 28); no proof that they are eigenvalues is given, and none is needed."), and by the lemma'''))
R.append(('''It did not read this write-up; that is asked of it next. No person has read any of it.''',
          '''At a seventh look, no longer blind, it read this write-up as it then stood, with the print-outs (`../reader/brief-check-B-seventh.md`,
`../reader/check-B-seventh-report.md`): "Nothing I found changes a headline. Every figure I could hold agrees." It recounted the three
control groups with programs of its own and came to the table's figures (the fillings of PGL(2,13) it did not search again); it would not sign a dozen sentences as I had worded them, found
one of my examples wrong, and named two things that were missing: the graphs of Sz(8) that are in several pieces, and the second 2 of 84.
All of that is mended below, in its words where they are quoted. The mends it has not seen. No person has read any of it.'''))
# 1, 2: in short
R.append(('''The method is an old one (Etienne 1987, as Zhou's
  paper of 2016 tells it), used here on the middle layer.''',
          '''The method is not new: Zhou's Theorem 5.3 (2016)
  uses it for total perfect codes and calls itself the counterpart of a proposition of Etienne (1987), which I have not read.'''))
R.append(('''  it has {N} Cayley graphs with three neighbours up to its own symmetries, and **none of them can be filled**: each lacks those
  eigenvalues on the cosets of some such subgroup (exact ranks modulo two primes).''',
          '''  it has {N} connected Cayley graphs with three neighbours up to its own symmetries, and **none of them can be filled**: each lacks
  those eigenvalues on the cosets of some such subgroup (exact ranks modulo two primes). Its Cayley graphs in several pieces cannot
  be filled either.'''))
R.append(('''So a counter-example to "84" among groups whose order 3 does not divide would have to be solvable with 49 dividing its order, or be
built on a Suzuki group and not be Sz(8) itself. Whether 84 is a law is still open.''',
          '''- **The second 2.** 84 is 14 x 6, and the count forces neither the 3 nor the second 2. A filled Cayley graph on 14 times an odd number of
  points would come from a solvable group; so, by the statement before, 49 divides its number of points.

So a counter-example to "84" must have a multiple of 49 points, or come from a group that is not solvable and whose order 3 does not
divide: one built on a Suzuki group and not Sz(8) itself. Whether 84 is a law is still open.'''))
# 2: provenance
R.append(('''but its proof is theirs and Etienne's: a projection onto the functions that are
constant on the parts, which commutes with the adjacency matrix. What I add is the use on the middle layer of three and the remark that
a count of points in a coset is a whole number.''',
          '''but its proof is Zhou's and, by the head of their proof, Bailey, Cameron and Zhou's: a projection onto the
functions that are constant on the parts, which commutes with the adjacency matrix. What I do not find in those two theorems is the use
on the middle layer of three, with the remark that a count of points in a coset is a whole number.'''))
# 1: connected; the graphs in pieces
R.append(('''**{N} Cayley graphs**: {szc.group(1)} sets of three involutions and {szc.group(2)} of an involution and an element with its inverse up to conjugation;
{sz.group(1)} and {sz.group(2)} up to all symmetries; {sz.group(3)} and {sz.group(4)} of those generate the group.''',
          '''**{N} connected Cayley graphs**: {szc.group(1)} sets of three involutions and {szc.group(2)} of an involution and an element with its inverse up to
conjugation; {sz.group(1)} and {sz.group(2)} up to all symmetries; {sz.group(3)} and {sz.group(4)} of those generate the group. The other {int(sz.group(1)) - int(sz.group(3)) + int(sz.group(2)) - int(sz.group(4))} do not, and for them
the checker's sentence is right: "The 18 classes of sets that do not generate give graphs in pieces; each piece is a Cayley graph of a
proper subgroup, which is solvable with 7 dividing its order at most once (the ATLAS list), so the section on solvable groups, or the
count of 14, rules it out."'''))
# 4: what "has" means
R.append(('''What they mean. Of the {N} graphs, {len(m1)} have -1 and {len(roots)} have the roots on the 2240 cosets of a subgroup of order 13; none has both.''',
          '''What they mean. A full rank proves that an eigenvalue is missing; a rank that is short modulo two primes is no proof that it is
there, and no verdict here leans on a short rank. With "has" in that sense: of the {N} graphs, {len(m1)} have -1 and {len(roots)} have the roots on the
2240 cosets of a subgroup of order 13; none has both.'''))
# 5: the lines that failed; the fixed vectors
R.append(('''Lines S3 and S8 failed: I had thought it likelier than not that some graph would have both eigenvalues, from three groups of another
make. S4 held: on every graph the cosets of a subgroup of order 7 give the same verdicts as those of order 13, as they must if every
irreducible representation of Sz(8) has a vector fixed by each (worked out from character values that I remembered; not otherwise checked).''',
          '''Three lines did not hold: S3 (I had thought it likelier than not that some graph would have both eigenvalues, from three groups of
another make), S8 (at 0.40) and S5 (at 0.10: that some graph can be filled). S4 held: on every graph the cosets of a subgroup of order 7
give the same verdicts as those of order 13, as they must if every irreducible representation of Sz(8) has a vector fixed by each. I had
worked that out from character values that I remembered; the checker has since shown it without them: "The vectors that count each
class in each coset have rank 11 of 11 for a subgroup of order 13 and for one of order 7. So every irreducible representation has a
vector fixed by each."'''))
# 6: S need not generate
R.append(('''(S need not generate G: if it does not, the same argument holds in the subgroup it generates, which is solvable and whose order 7
divides at most once.)''',
          '''(S need not generate G: the lemma does not ask it, and the choices gone through are all triples of such maps, whatever they
generate.)'''))
# 7: the reckoning by hand, whole
R.append(('''and -1 - root 2 would need |z|^2 = 3 + 2 root 2, which is not in
the field of the seventh roots of unity.''',
          '''and for t = 0 the number -1 - root 2 would need |z|^2 = 3 + 2 root 2,
which is not in the field of the seventh roots of unity; for t = 1 or 2 it would need |z| = t + 1 + root 2, more than the 3 - t that
|z| can reach.

**A sharper form, the checker's.** At its seventh look the checker worked out by hand, and I have gone through it and find it right
(nobody else has read it): let 7 divide |G| once and let N be the largest normal subgroup of G whose order 7 does not divide. "Then G/N
either is a group of maps y → ay + b modulo 7, and no Cayley graph of G with three neighbours can be filled; or it has a non-abelian
simple normal subgroup whose order 7 divides." The reason, in my words: a smallest normal subgroup M of G/N has an order that 7
divides, so it is simple; if it has 7 elements, the elements that commute with it are M times a normal subgroup of order prime to 7,
which must be trivial, so G/N moves M as maps y → ay + b and the cosets of a subgroup of index 7 in the same way, and the 848 choices
apply. So "solvable" can be weakened to: G/N has no non-abelian simple normal subgroup. "The census agrees where this says more than
the solvable statement: no filled graph at 420, 1260, 2100, 3780, 4620 (6,001 graphs)." If moreover 3 does not divide |G|, the simple
subgroup is a Suzuki group whose order 7 divides: Sz(8), Sz(512) and so on.

## The second 2

84 is 14 x 6. The count of the layers forces 14, and what is not forced is the 3 and one more 2. For the 2 the checker's sentence
does it, given the section before: "A filled graph on 14 × an odd number of points comes from a group of twice an odd number of
elements; such a group is solvable (a subgroup of index 2 of odd order; Feit and Thompson, on trust), so by the statement on solvable
groups 49 divides its order." So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49.'''))
# 8, 9, 11: what this does not show
R.append(('''- That 84 is a law. Solvable groups with 49 dividing their order are not touched (above 5000 elements; below, the census has none), nor
  groups with a Suzuki group among their composition factors other than Sz(8) itself, such as its double covers, its products with other
  groups, or Sz(32) times a group that brings the 7.''',
          '''- That 84 is a law. Groups with 49 dividing their order are not touched (above 5000 elements; below, the census has no filled graph on
  a number of points that 3 does not divide), nor groups with a Suzuki group among their composition factors other than Sz(8) itself,
  such as its double covers and its products with groups whose order 7 does not divide. (An example that stood here, Sz(32) times a
  group that brings the 7, was wrong where a solvable group brings the 7 once: the checker showed that the 848 choices settle it.)
- What rests on trust: the classification of the finite simple groups (for the Suzuki groups), the ATLAS's list of maximal subgroups
  (for "no sharper test" and for the graphs in pieces), Hall's and Galois's theorems as quoted, the theorem of Feit and Thompson, and
  that the census is complete.'''))
for old, new in R: assert s.count(old) == 1, (s.count(old), old[:70])
t = s
for old, new in R: t = t.replace(old, new)
ast.parse(t); open(D + 'make-readme-sz8.before-seventh.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('%d mends written into the maker' % len(R))
