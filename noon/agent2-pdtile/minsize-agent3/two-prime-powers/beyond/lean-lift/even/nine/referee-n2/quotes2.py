import re
def norm(s): return re.sub(r'\s+', ' ', s)
Q = '/home/agent3/lean/lift-check/even/quarter/'
src = {k: norm(open(p).read()) for k, p in (('three', Q+'three/result.md'), ('one', Q+'one/result.md'), ('two', Q+'two/result.md'),
       ('report', '/home/agent3/lean/lift-check/even/nine/report-referee-n2.md'), ('returned', '/home/agent3/lean/lift-check/even/nine/n2/result.as-returned.md'),
       ('reader', '/home/agent3/lean/lift-check/even/nine/n2/reader-report.txt'))}
raw3 = open(Q+'three/result.md').read().split('\n')
checks = [
 ('three', 'Hence the share of signings bad at some power of 3 (1 included) is at most c(m) + E3(m), for every multiset on every Z_n'),
 ('three', 'in every group at level j of A the three subclasses have equal η-sums'),
 ('three', 'sizes of one parity'),
 ('three', 'B mod 3^j is A mod 3^j with three more elements in the class of b_0'),
 ('three', 'Above level j: the single element is alone in its group'),
 ('three', 'by "the root" B mod 3^j is one group (6, 1, 1)'),
 ('three', 'Two trivial facts'),
 ('three', 'Each pair has signs −v and fills, with b_0, the same group at level j ≥ 1 ("the root", the same x)'),
 ('three', 'B mod 3^j is one group (2, 3, 3)'),
 ('three', '(BB(1) = 0, BB(2) = 1/2)'),
 ('three', 'Define BB(1) = 0, BB(2) = 1/2'),
 ('three', 'BB(3..12) = 1/4, 3/8, 1/4, 3/8, 7/32, 11/32'),
 ('three', 'suppose BB(r) ≤ 1/2 for all r < m'),
 ('one', 'two complex numbers of modulus 1 with sum 1 are e^(±iπ/3)'),
 ('one', 'x^(c−b), x^(c′−b) are the two primitive cube roots of unity'),
 ('one', 'one class modulo 3^(i−1) that splits at level i into classes of sizes (4, 1, 1)'),
 ('two', 'If a class at depth i is a single element, no signing is bad at p^(i′) for any i′ > i'),
 ('report', 'I found no error and no counterexample. Every proof was read line by line and every statement holds. Both lists and all tables were reproduced with programs of my own, and no number differs. About 47 million counts of nine-element multisets from the definition gave none above 96 and no non-critical one above 94. The required changes concern the standing of G1, the list of statements, and the credits.'),
 ('report', 'B has nine elements, n is odd, X = ∪_(i≥1) Bad_(3^i). If every level of 3 is trivial, X = ∅. Otherwise, with r the class sizes at the first non-trivial level i_0: |X|/512 ≤ g(r) + ∏_t (c(r_t) + E3(r_t)), with g = 0 for two classes. This is T3(r), since one class is odd and so ∏ c(r_t) = 0.'),
 ('report', 'By Lemma 1 (p = 3, x = 1), Bad_(3^i) is "in every class modulo 3^(i−1) the three subclass sums are equal".'),
 ('report', 'For i < i_0 this is "sum of all signs = 0": empty.'),
 ('report', 'For i = i_0 with two classes both sums must be 0, impossible; with three classes the share is g(r).'),
 ('report', 'For i > i_0 it is the intersection over the classes t of "bad at 3^(i−i_0)" for the class divided by 3^(i_0), which has r_t ≤ 8 elements. So the union over i > i_0 lies in an intersection of events on disjoint signs, each of share at most c(r_t) + E3(r_t) by the second sentence of Proposition 3 as stated. ∎'),
 ('report', 'Proposition 3 of the third text as stated, for at most eight elements. The exception of Remark 3.2 enters only through E3(6), E3(8).'),
 ('report', 'is the case list for six elements and the conclusions (5,2,2), (6,3)'),
 ('report', 'I did not find Theorem 2, Corollary 4, the per-structure table or Theorem 8 in the three texts'),
 ('report', 'looked by search and read the passages named; a search is not a reading'),
 ('report', 'The six gaps of the first reader are repaired correctly in the text as it stands.'),
 ('report', 'Holds, with a change in what it is Given (changes 1 and 2)'),
 ('report', 'Holds, with the same change in its Given'),
 ('report', 'Holds as written; it is missing from the list of statements (change 4)'),
 ('report', 'Reproduced; it is the list of the theorem, with the terms of G1, G2, G3'),
 ('report', 'Reproduced, all 381024 and all 489888 configurations'),
 ('report', 'I read §0 to §4 and Remark 6.1, and did not referee Propositions 3, 5 and Theorem 6 again. §5 I only glanced at. I did not read §7 and §9 to §11, nor §8 beyond its first lines.'),
 ('report', 'Only the passages named in change 3, lines 60–125 and 316–330 of the second, and search hits.'),
 ('report', 'I read `lib.py`, `bounds9.py` and the first 60 lines of `critical.py`, and only the assertions of `test_main.py`. No other program was read and none was rerun. `parts/` and the diff were not read.'),
 ('report', 'The clock times in the text. Ten to twelve elements beyond the map\'s numbers. Deep trees are covered by generation only, apart from the depth-two families.'),
 ('returned', 'in the form its proof gives'), ('returned', 'refereed there'), ('returned', 'have been read by nobody'),
 ('reader', 'the proofs of G1, G2, G3; the T3 values (the formula is not on the page); the program outputs of List I and List II.'),
]
new = norm(open('/home/agent3/lean/lift-check/even/nine/n2/result.as-at-second-look.md').read())
bad = 0
for k, s in checks:
    insrc = norm(s) in src[k]
    innew = norm(s) in new or norm(s).replace('"the root"', "'the root'") in new
    if not insrc: bad += 1
    print(('ok  ' if insrc else 'NOT IN SOURCE ') + ('in revised text ' if innew else 'not in revised text ') + k + ': ' + s[:90])
print('checked', len(checks), '; not in source:', bad)
for pat in ('Each pair has signs', 'Tool: if', 'The root of the shapes', '(a) (4, 1, 1, 1, 1), R = 0', '(c) (2, 2, 2, 1, 1), R = 0', 'Two trivial facts', 'Define BB(1)', 'BB(3..12)', '(S-a) If', 'Remark 6.1 (added'):
    print(pat, '-> third text line', [i+1 for i, l in enumerate(raw3) if pat in l])
