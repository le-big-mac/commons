"""one-off edit of the text parts: item (v) of Theorem R20 after item (iv), in the statement and in the proof; one reference."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
s = open('part1.md', encoding='utf-8').read()
a = s.index("- (v) *(No hypothesis.)* If |N′(B)| ≤ 1562"); b = s.index("- (iv) So, **GIVEN (HN) and (HU), every multiset"); c = s.index("\n\n**Remark R20′")
assert a < b < c
item_v = s[a:b]; item_iv = s[b:c]
s = s[:a] + item_iv + "\n" + item_v.rstrip("\n") + s[c:]
open('part1.md', 'w', encoding='utf-8').write(s)
edit('part2.md', [
("""(v) η maps S′ into N′(A), at most two-to-one (Proposition 1), and |N′(A)| ≤ 544 (T18's Lemma N18): |S| ≤ |S′| ≤ 1088; with |Y| ≤ 18: 31712 + 1088 + 72 + 1562 = 34434. If no level of 5 is live for B: a signing of N′(B) is bad at some e′ > 1 prime to 3 with its top levels live ((F2)), so 5 ∤ e′, e′ is prime to 15, and the signing is in E(B); |E(B)| ≤ 128 (Lemma E20). (iv) (ii) and (iii); the brief's multiset: part 3. ∎""",
 """(iv) (ii) and (iii); the brief's multiset: part 3. (v) η maps S′ into N′(A), at most two-to-one (Proposition 1), and |N′(A)| ≤ 544 (T18's Lemma N18): |S| ≤ |S′| ≤ 1088; with |Y| ≤ 18: 31712 + 1088 + 72 + 1562 = 34434. If no level of 5 is live for B: a signing of N′(B) is bad at some e′ > 1 prime to 3 with its top levels live ((F2)), so 5 ∤ e′, e′ is prime to 15, and the signing is in E(B); |E(B)| ≤ 128 (Lemma E20). ∎"""),
])
edit('part45.md', [("""(used in Lemma I20 and Remark R20′ (4) only)""", """(used in Lemma I20 and Theorem R20 (v) only)""")])
print('parts edited (third)')
edit('part1.md', [("""for Lemma I20 only: |N′| ≤ 544 for eighteen elements""", """for Lemma I20 and Theorem R20 (v) only: Lemma N18's |N′| ≤ 544 for eighteen elements""")])
print('parts edited (third, second half)')
