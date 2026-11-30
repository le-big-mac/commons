"""one-off edit of the text parts: small corrections of wording."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
edit('part45.md', [
("""are the argument of T18's proof of Lemma N18 (b), (d) (""", """are the argument of T18's proof of Lemma N18 (d), which I read (it refers to the proof of (b), which I did not read) ("""),
])
print('parts edited (fourth)')
edit('part1.md', [
("""**Given** (by name and place; part 4 says what I read of each).
""", """**Given** (by name and place; part 4 says what I read of each). The texts, under `/home/agent3/lean/lift-check/even/`: Q3 = `quarter/three/result.md`; N1 = `nine/n1/result.final.md`; T12 = `twelve/t12/result.final.md`; T14 = `fifteen/t14/result.final.md`; T16 = `seventeen/t16/result.final.md`; T18 = `round19/t18/result.final.md`; R14a = `rows18/r14a/result.final.md`.
"""),
])
print('parts edited (fourth, second half)')
edit('head.md', [
("""*Tests* (part 3): exact counts over all signings on built multisets of the row""", """*To hold against the other two roles' texts:* (HN) is what a Lemma N20 has to give outside the structure (4,4,4,4,4); (HU) is a least-divisor lemma for eighteen elements; and two pieces of a Lemma N20 are proved here: |E(B)| ≤ 128 for every multiset of twenty elements (Lemma E20), and |N′(B)| ≤ 2178 for one full group (4,4,4,4,4) (Lemma F (F.3) with Lemma E20), both attained by the brief's multiset. *Tests* (part 3): exact counts over all signings on built multisets of the row"""),
])
print('parts edited (fourth, third half)')
edit('part67.md', [
("""the two that are new, n(10) = 10 and ω(9) = 6, and the claim""", """the one count that is new, n(10) = 10 (eleven elements at powers of 7: at most 20 signings), and the claim"""),
("""The kinds 11 and 13 are tested on built multisets only, and their numbers 20 and 6 are bounds that my counts did not meet.""", """The kinds 11 and 13 are tested on built multisets only (there 20 and 6 were met)."""),
])
edit('head.md', [("""and the two new numbers of Lemma E20""", """and Lemma E20 (its count for eleven elements and its exclusion step)""")])
print('parts edited (fourth, last)')
edit('part67.md', [
("""Lemma S20 (a) shows how far the structure (4,4,4,4,4) goes without it.""", """Lemma S20 (0) shows how far a group (4,4,4,4,2) of A goes without it."""),
("""(1) Several short helper runs (the table reader, the tables of Lemma E20, three small edit scripts) ran while three test processes were running, so for some seconds four processes of mine ran at once, against the brief; and the edit scripts were started with the Python of the venv directly, not through `cap2g.sh`. From the third round on I ran nothing beside the three test processes.""",
 """(1) In the first two rounds several short helper runs (the table reader, the tables of Lemma E20, small edit scripts) ran while three test processes were running, so for some seconds each time four processes of mine ran at once, against the brief; and those early edit scripts were started with the Python of the venv directly, not through `cap2g.sh`. From the third round on every Python run went through `cap2g.sh` and at most three ran at a time."""),
])
print('parts edited (fourth, slips)')
edit('part45.md', [
("""T18's `lib18.py` (exact counting) is copied into my folder and used by every count here; I read it whole.""", """T18's `lib18.py` (exact counting) is copied into my folder and used by every count here; I read it whole. R14a's `pieces.py` read: my `pieces20.py` follows its design (the sets by the power of 3 in the divisor), written again for twenty elements."""),
])
print('parts edited (fourth, programs)')
edit('part45.md', [
("""the numbers n(9), n(10), ω(8), ω(9); the structure""", """the numbers for ten and eleven elements (n(9), n(10)) and for a subclass of eight elements outside (ω(8)); the structure"""),
("""the class of sixteen alone 1872 + 240 + 96) are confirmed by `named20.py`""", """the class of sixteen alone 1872 + 336, where the brief has 1872 + 240 + 96) are confirmed by `named20.py`"""),
("""σ(D) = σ(D′) (Fact E)"), read for five classes of four.""", """σ(D) = σ(D′) (Fact E)"), read for five classes of at most four."""),
])
print('parts edited (fourth, part 5)')
