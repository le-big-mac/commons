"""one-off edit of part1.md and part2.md: item (v) of Theorem R20 (no hypothesis when |N'(B)| <= 1562)."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
edit('part1.md', [
("""- (iv) So, **GIVEN (HN) and (HU), every multiset""", """- (v) *(No hypothesis.)* If |N′(B)| ≤ 1562, then B has at most 31712 + 1088 + 72 + 1562 = 34434. In particular if no level of 5 is live for B: then N′(B) = E(B) and |N′(B)| ≤ 128.
- (iv) So, **GIVEN (HN) and (HU), every multiset"""),
("""Without the two hypotheses what is proved is (i), (ii) and the lemmas: the row is closed for the multisets that are one full group (4,4,4,4,4) at a level of 5, and for the others it is reduced to |S| + 4·|Y| + |N′(B)| ≤ 2722.""", """Without the two hypotheses what is proved is (i), (ii), (v) and the lemmas: the row is closed for the multisets that are one full group (4,4,4,4,4) at a level of 5 and for those with |N′(B)| ≤ 1562; **what is left is exactly: the multisets B of the row that are not one full group (4,4,4,4,4) at a level of 5 and have |N′(B)| > 1562; for them |S| + 4·|Y| + |N′(B)| ≤ 2722 is to be shown** (|Y| ≤ 18, and Y = ∅ unless the class of sixteen has 3-split (6,6,4))."""),
("""*Given: Proposition 1, Lemmas W20, F, E20, S20, H20, I20; the hypotheses (HN), (HU) in items (iii) and (iv) only; for "attained" the count of part 3.*""", """*Given: Proposition 1, Lemmas W20, F, E20, S20, H20, I20; T18's |N′| ≤ 544 for eighteen elements (items (iii), (v)); the hypotheses (HN), (HU) in items (iii) and (iv) only; for "attained" the count of part 3.*"""),
])
edit('part2.md', [
("""(iii) |S| ≤ 544 (Lemma I20, given (HU)); |Y| ≤ 18 (Lemma W20); |N′(B)| ≤ 2106 (HN). (iv) (ii) and (iii); the brief's multiset: part 3. ∎""", """(iii) |S| ≤ 544 (Lemma I20, given (HU)); |Y| ≤ 18 (Lemma W20); |N′(B)| ≤ 2106 (HN). (v) η maps S′ into N′(A), at most two-to-one (Proposition 1), and |N′(A)| ≤ 544 (T18's Lemma N18): |S| ≤ |S′| ≤ 1088; with |Y| ≤ 18: 31712 + 1088 + 72 + 1562 = 34434. If no level of 5 is live for B: a signing of N′(B) is bad at some e′ > 1 prime to 3 with its top levels live ((F2)), so 5 ∤ e′, e′ is prime to 15, and the signing is in E(B); |E(B)| ≤ 128 (Lemma E20). (iv) (ii) and (iii); the brief's multiset: part 3. ∎"""),
])
print('parts edited')
