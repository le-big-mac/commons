def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part1.md', "(T20's column III has 5856 for III \\ F_0. 4944 is attained, by the brief's multiset; in case (C2a) 4848 = 6·808 is attained with N′(X) = ∅ and 4872 was met with N′(X) ≠ ∅: part 3. Whether 4968 or anything above 4944 occurs I do not know.)",
    "(T20's column III has 5856 for III \\ F_0. 4944 is attained, by the brief's multiset. Nothing above 4944 occurs, given one more text: Lemma A⁺.)")
rep('part1.md', "From R14a (final): Fact E16, for Lemma C (b2) only.", "From R14a (final): Fact E16, for Lemma C (b2) only; Lemma U16, for Lemma A⁺ only (road U).")
rep('part1.md', "For the second road only: T14's Remark N14′", "For the road N only: T14's Remark N14′")
rep('part6.md', "The 602 is far above what was met (526), and the 136 of kind (b2) is the plain number of T16's Lemma N16 (e): kind (b2) was met with at most 16 signings.",
    "The 602 is far above what was met (@MAXWP@), and the 136 of kind (b2) is the plain number of T16's Lemma N16 (e); kind (b2) is not small: it was met with 112 signings (under (10,4,2,2,2), on a multiset that lives on Z_15).")
rep('part4.md', "Fact E16: statement read, proof not (used for 16 in place of 136 in Lemma C (b2); the theorem's number does not change without it by more than 2).",
    "Fact E16: statement read, proof not (used for 16 in place of 136 in Lemma C (b2); the theorem's number does not change without it by more than 2). Lemma U16: statement read, proof not (road U only; carried to ten elements by padding, Lemma A⁺).")
rep('part5.md', "- **Lemma C** (H) is R10's proof of its Lemma H, steps (H0), (U1), (U2), for the structure (4,4,4,4,4) of twenty elements, with sub-multisets of ten and sixteen elements beside fourteen; the counts 10 and 16 are mine.",
    "- **Lemma C** (H) is R10's proof of its Lemma H, steps (H0), (U1), (U2), for the structure (4,4,4,4,4) of twenty elements, with sub-multisets of ten and sixteen elements beside fourteen; the counts 10 and 16 are mine. **Lemma C′** is R10's Lemma S⁺ (its first referee's product over the five classes) for this row.\n- **Lemma A⁺**: the least divisor is R14a's Lemma U16; the padding to ten elements and the argument with the sign patterns of the three pairs are mine (found when a construction for 4968 failed: part 7).")
rep('part6.md', "(C2a) bounded (4896 of 4968)", "(C2a) bounded (4896 of 4968)") if False else None
print('text fixes made')
