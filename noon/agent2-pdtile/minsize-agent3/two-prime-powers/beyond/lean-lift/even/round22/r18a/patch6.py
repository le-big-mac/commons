def rep(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, s.count(old), old[:70])
    open(f, 'w').write(s.replace(old, new))

rep('r1c.md', "the two classes of four of four equal elements each", "each of the two classes of four made of two pairs of equal elements, the four elements congruent modulo 3^5 = 243, two values each (4618, 4618, 244, 244 and 7292, 7292, 8021, 8021)")

rep('r1c.md', "is all that it uses of U:", "and the even number of its elements are all that it uses of U:")

rep('r1c.md', "T18's Lemma E666 (2) (|S′| ≤ 8 if the eighteen are one full group (4,4,4,4,2) at a level of 5); the counts of part 3.", "T18's Lemma E666 (2) (|S′| ≤ 8 if the eighteen are one full group (4,4,4,4,2) at a level of 5); for 130636 also Lemma Z18, Remark I22′ (1154) and Theorem R22 (i) with N22's Lemma N22 (b) (8206); the counts of part 3.")

rep('r1c.md', "R16a's Lemma N20h (2048) with Lemma U20 (c); N22's Lemma N22 (b) (8206)", "R16a's Lemma N20h (2048) with Lemma U20 (c) (Exc(A) = ∅; through it Fact E20⁺ and R16a's Remark E20′, its first referee's, added after its reports); N22's Lemma N22 (b) (8206)")

rep('r1c.md', "the same, and T18's Lemma E666 (1) (96), Lemma V20, Remark I22′ (1154)", "the same without Lemma L5 (and for (14,2,2) Fact Z14 or R14a's Lemma U16), and T18's Lemma E666 (1) (96), R16a's Fact E20 (ii) (128), Lemma V20, Remark I22′ (1154)")

rep('r1c.md', "Lemma Z18 with R10's 1368, R8's 1248 (T16's Remark P86′), Fact Z14 with R14a's Lemma U16; T20's Remark R1 (i), (iii) (a referee's remark there); Lemma U20 (b) (120); N22's Lemma N22 (b) (7714)", "Lemma Z18 in full: T18's second numbers in three rows, Lemma 666, the 96 of Lemma E666 (1), R10's 1368, R8's 1248 (T16's Remark P86′), Fact Z14 with R14a's Lemma U16 and T16's Lemma N16 (e) (136); T20's Remark R1 (i), (iii) (a referee's remark there); Lemma U20 (b) (120); Lemma I22 (b) with Lemma U20 (c) where A is one full group (6,4,4,4,2); N22's Lemma N22 (b) (7714)")

rep('r1c.md', "Lemma Z18 as in (iii); Lemma I22 (b)", "Lemma Z18 as in (iii) (for (10,4,4) R10's Lemma W (2) can stand for the 1368); Lemma I22 (b)")

rep('r1c.md', "R14a's Statement 10⁺ (\"at most 36 unless C_10 has 3-split (6,2,2)\")", "R14a's Statement 10⁺ with its numbers by 3-split (in the words of step (3) of R14a's proof of its Lemma W: \"at most 36 unless C_10 has 3-split (6,2,2)\")")

rep('r1c.md', "and at most 6006 + 136 + 4·572 = 8430 unless moreover its class of ten has 3-split (6,2,2).", "and at most 6006 + 136 + 4·572 = 8430 unless moreover its class of ten has 3-split (6,2,2) (R14a's Remark T (a), its second referee's, has the like for the row of eighteen).")

rep('r1c.md', "where j ≥ 5 is the highest of the three split levels of the classes of six.", "where j ≥ 5 is the highest of the three split levels of the classes of six. (\"Congruent\" cannot read \"equal\": by the first referee's count at its second look, by its two counters, the multiset of (1) with P = {31348, 48358} and P′ = {18713, 1703} has twenty-two different values and 836930; the two elements of each pair differ modulo 11 only.) (Counted again by my two programs after the second looks: `after3.py`, part 3.)")

rep('r1c.md', "and Z(C) is the disjoint union of E and III(C) \\ F_0(C)", "and Z(C) is the disjoint union of T18's set E for C (three equal class sums other than 0, as in the proof of Lemma Z18) and III(C) \\ F_0(C)")

rep('r1c.md', "T18's Lemma K6 and Lemma 666 as they stand; (8.6); the counts of part 3.", "Lemma T; T18's Lemma K6 and Lemma 666 as they stand; (8.6); for (3) N22's Lemma N22 (e); the counts of part 3.")

rep('r1c.md', "found that the two agree wherever both state something", "found nothing in one that contradicts the other; where both state a number for the same set, the two are equal or one is smaller (U20's for |S| and for |N′| of the multisets that are not heavy; this text's form of the least divisor of the kind 13 is the sharper one)")

rep('r1c.md', "a signing of the kind 11 or 13 puts at least nine elements into one class modulo 7^(l_1)).*", "a signing of the kind 11 or 13 puts at least nine elements into one class modulo 7^(l_1)); for case (δ) Lemma I22 (a) and Lemma H22 (b) with its proof.*")

rep('r1c.md', "so this clause rests on a remark that no other referee has read", "so this clause rested on a remark that no other referee had read; what is taken from it is the first part of its proof, down to \"s is (6,3,3,3,3), (5,4,3,3,3) or (4,4,4,3,3)\", which this text's second referee read line by line at its second look and found to hold; the 80 needs only Lemma E666 (1) and the values 0, 4, 6, 8 of Lemma N12")

rep('r2c.md', "and if σ(K_c) = σ(K_b), then v^c − v^b = (v^c − v^a) + (v^a − v^b) is 0 or ±(4,4,4,4,4) with sum 0: v^c = v^b.", "and if σ(K_c) = σ(K_b), then v^c − v^b = (v^c − v^a) + (v^a − v^b) is 0 or ±(4,4,4,4,4) with sum 0: v^c = v^b; likewise v^c = v^a if σ(K_c) = σ(K_a).")

rep('r2c.md', "on the classes of A^c modulo 5^i (Tool 1).", "on the classes of A^c modulo 5^i ((F1) with x = 1, A^c being one group at level i; this is T18's Tool 1).")

rep('r2c.md', "M(η) has two members", "M(η) has at least two members")

rep('r2c.md', "the other is prime to 3, so it is a multiple of 5", "every other member is prime to 3, so it is a multiple of 5")

rep('r2c.md', "(for j < j_1, c would be bad at e by Lemma T for C)", "(if C had 3-split (18), or for j < j_1, c would be bad at e by Lemma T for C)")

rep('r3c.md', "yes (the clause with 8458 for a full group (4,4,2,2,2): no)", "yes (the clause with 8458 for a full group (4,4,2,2,2): by no program of mine; the first referee's `t1044s.py` asserts it at its second look on 1050 classes with such a union, 130 and 8458 met)")

rep('r0.md', "(the two agree wherever both state something; I did not open that text)", "(nothing in one contradicts the other; where both state a number for the same set it is equal or one text's is smaller; I did not open that text)")
