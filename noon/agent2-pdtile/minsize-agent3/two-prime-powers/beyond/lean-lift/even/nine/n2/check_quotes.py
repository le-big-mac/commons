"""Checks that the words this revision quotes from the referee's report and from the three texts stand there
(white space normalised)."""
import io, re
def norm(t): return re.sub(r'\s+', ' ', t)
rep = norm(io.open('../report-referee-n2.md', encoding='utf-8').read())
t3 = norm(io.open('../../quarter/three/result.md', encoding='utf-8').read())
t1 = norm(io.open('../../quarter/one/result.md', encoding='utf-8').read())
t2 = norm(io.open('../../quarter/two/result.md', encoding='utf-8').read())
res = norm(io.open('result.md', encoding='utf-8').read())
Q = [
 (rep, "I found no error and no counterexample. Every proof was read line by line and every statement holds. Both lists and all tables were reproduced with programs of my own, and no number differs. About 47 million counts of nine-element multisets from the definition gave none above 96 and no non-critical one above 94. The required changes concern the standing of G1, the list of statements, and the credits."),
 (rep, "B has nine elements, n is odd, X = ∪_(i≥1) Bad_(3^i). If every level of 3 is trivial, X = ∅. Otherwise, with r the class sizes at the first non-trivial level i_0: |X|/512 ≤ g(r) + ∏_t (c(r_t) + E3(r_t)), with g = 0 for two classes. This is T3(r), since one class is odd and so ∏ c(r_t) = 0."),
 (rep, "By Lemma 1 (p = 3, x = 1), Bad_(3^i) is \"in every class modulo 3^(i−1) the three subclass sums are equal\"."),
 (rep, "For i < i_0 this is \"sum of all signs = 0\": empty."),
 (rep, "For i = i_0 with two classes both sums must be 0, impossible; with three classes the share is g(r)."),
 (rep, "For i > i_0 it is the intersection over the classes t of \"bad at 3^(i−i_0)\" for the class divided by 3^(i_0), which has r_t ≤ 8 elements. So the union over i > i_0 lies in an intersection of events on disjoint signs, each of share at most c(r_t) + E3(r_t) by the second sentence of Proposition 3 as stated. ∎"),
 (rep, "Proposition 3 of the third text as stated, for at most eight elements. The exception of Remark 3.2 enters only through E3(6), E3(8)."),
 (rep, "BB(1), …, BB(8) = 0, 1/2, 1/4, 3/8, 1/4, 3/8, 7/32, 11/32"),
 (rep, "Proposition 5 supposes BB(r) ≤ 1/2 for all r < 9, and its ω(R) = 1/2 uses BB(2), BB(3), BB(4)."),
 (rep, "is the case list for six elements and the conclusions (5,2,2), (6,3)"),
 (rep, "I did not find Theorem 2, Corollary 4, the per-structure table or Theorem 8 in the three texts"),
 (rep, "looked by search and read the passages named; a search is not a reading"),
 (rep, "Holds, with a change in what it is Given (changes 1 and 2)"), (rep, "Holds, with the same change in its Given"),
 (rep, "Holds as written; it is missing from the list of statements (change 4)"),
 (rep, "Reproduced; it is the list of the theorem, with the terms of G1, G2, G3"), (rep, "Reproduced, all 381024 and all 489888 configurations"),
 (rep, "I read §0 to §4 and Remark 6.1, and did not referee Propositions 3, 5 and Theorem 6 again. §5 I only glanced at. I did not read §7 and §9 to §11, nor §8 beyond its first lines."),
 (rep, "Only the passages named in change 3, lines 60–125 and 316–330 of the second, and search hits."),
 (rep, "I read `lib.py`, `bounds9.py` and the first 60 lines of `critical.py`, and only the assertions of `test_main.py`. No other program was read and none was rerun. `parts/` and the diff were not read."),
 (rep, "The clock times in the text. Ten to twelve elements beyond the map's numbers. Deep trees are covered by generation only, apart from the depth-two families."),
 (rep, "The six gaps of the first reader are repaired correctly in the text as it stands."),
 (t3, "Hence the share of signings bad at some power of 3 (1 included) is at most c(m) + E3(m), for every multiset on every Z_n"),
 (t3, "in every group at level j of A the three subclasses have equal η-sums"), (t3, "sizes of one parity"),
 (t3, "B mod 3^j is A mod 3^j with three more elements in the class of b_0"),
 (t3, "by \"the root\" B mod 3^j is one group (6, 1, 1)"),
 (t3, "Above level j: the single element is alone in its group"), (t3, "Two trivial facts"),
 (t3, "BB(3..12) = 1/4, 3/8, 1/4, 3/8, 7/32, 11/32"), (t3, "(BB(1) = 0, BB(2) = 1/2)"),
 (t3, "the recursion term of ITS OWN class sizes modulo 3 after stripping"),
 (t1, "two complex numbers of modulus 1 with sum 1 are e^(±iπ/3)"), (t1, "x^(c−b), x^(c′−b) are the two primitive cube roots of unity"),
 (t1, "one class modulo 3^(i−1) that splits at level i into classes of sizes (4, 1, 1)"),
 (t2, "If a class at depth i is a single element, no signing is bad at p^(i′) for any i′ > i"),
]
bad = 0
for src, q in Q:
    ok = norm(q) in src
    if not ok: bad += 1; print('NOT FOUND:', q[:90])
print('quotations checked against their sources:', len(Q), '; not found:', bad)
# the referee's words that are used in result.md: are they there as quoted?
inres = [q for src, q in Q if src is rep and norm(q) in res]
print('of the', sum(1 for src, q in Q if src is rep), 'strings of the report,', len(inres), 'stand word for word in result.md')
for src, q in Q:
    if src is rep and norm(q) not in res: print('   in the report but not word for word in result.md:', q[:80])
