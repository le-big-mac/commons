"""one-off: Remark R22'' with the class of four modulo 7 (text edits only)"""
s = open('r1b.md').read()
old = "B is one full group (4,4,4,4,2,2,2) at a level of 7 with (α) or (β) of N22's Lemma A22 at 11 (and 13);"
new = "B is one full group (4,4,4,4,2,2,2) at a level l of 7 with (α) or (β) of N22's Lemma A22 at 11 (and 13), and **P ∪ P′ is one of its classes of four modulo 7^l** as well;"
assert s.count(old) == 1; s = s.replace(old, new)
old = "*Given: Theorem R22 with its proof; Lemma H22; Lemma Z18; T18's Lemma 666 (\"1248 needs three different split levels\"); T20's Remark R1 (i); N22's Lemma N22 (d), (e).*"
new = "*Given: Theorem R22 with its proof; Lemma H22; Lemma Z18; Lemma I22; Lemma U20 (c); Fact E20⁺; Lemma N20h; T18's Lemma 666 (\"1248 needs three different split levels\"); T20's Remark R1 (i); N22's Lemma N22 (d), (e); (F1).*"
assert s.count(old) == 1; s = s.replace(old, new)
open('r1b.md', 'w').write(s)
t = open('r2b.md').read()
old = "|N′(B)| = 8206: Lemma N22 (d). The modulus:"
new = "|N′(B)| = 8206: Lemma N22 (d). *The class modulo 7^l* (R16a's Remark R20‴ (1) one size up; the argument of case (γ) with 7 for 5). B is one group at level l of 7 with sizes (4,4,4,4,2,2,2), and A = B \\ P′, A′ = B \\ P are one full group (4,4,4,2,2,2,2) each, necessarily at the same level l (they lie in one class modulo 7^(l−1) and have at least six classes modulo 7^l); so P′ lies inside a class d_b of four of B, and P inside a class d_a of four. Suppose d_a ≠ d_b. η is injective on S (Exc(A) = ∅) and |S| = |N′(A)|, so every signing of N′(A) is η(ε) for some ε ∈ S. N′(A) ⊂ (Pure_i(A) \\ F_0) ∪ E(A) with 1920 signings in the first set, so E(A) has 128 signings outside it; by Fact E20 (ii) these are signings bad at 7^l, with seven equal sums s = ±2 on the classes of A and sum ±14. Let ε ∈ S with η(ε) one of them; ε is bad at 3^(j_0)·e for some e, and η(ε), η′(ε) are bad at e (Proposition 1). η′(ε) has the sum of η(ε), ±14, so it is not in Pure_i(A′) (sums ±10): it is in E(A′), of the kind 7 (Remark E20′), and bad at 7^l (Fact E20⁺: the least divisor prime to 15 of a signing of the kind 7 is the power of 7 of the first live level, which is l for A′): seven equal sums s′ on the classes of A′. A class d_t other than d_a, d_b lies in C: s = σ(d_t) = s′; from η′(ε): σ(d_a ∩ C) = s; from η(ε): σ(d_a ∩ C) − σ(P) = s, so σ(P) = 0 = σ(P′); from η(ε): σ(d_b ∩ C) = s. So ε has seven equal sums s on the classes of B modulo 7^l and is bad at 7^l ((F1), x = 1): ε ∈ N′(B), against ε ∈ S. So d_a = d_b = P ∪ P′. (The runs agree: the multisets of part 3 in case (α) whose pairs do not fill a class of four modulo 7 have 131370, 128 less.) The modulus:"
assert t.count(old) == 1; t = t.replace(old, new)
open('r2b.md', 'w').write(t)
print('text fixed (3)')

# Remark M, rewritten by 3-split
s = open('r1b.md').read()
a = s.index("**14. Remark M")
new = """**14. Remark M (the margins, and what each case rests on).** *Given: the proof of Theorem R22.* The cases close with 0 to spare (case (α) of (ii)), 508 (the other cases of (ii)), 108 ((iii)) and 192 ((iv)). With e_Z := the largest excess of |Z(C)| over 8432 (96 by Lemma Z18): (ii) outside case (α) needs e_Z ≤ 223, (iii) needs e_Z ≤ 123, (iv) needs e_Z ≤ 144. By the 3-split of C: for (10,4,4) and (8,6,4), (ii) stands with T18's table alone (excesses 172 and 146; in case (α) 8402 and 8400), whereas (iii) and (iv) need R10's Lemma W (2) with the argument of its Lemma III (66) and R8's 1248 (50; with T18's 1344 it would be 146, 2 too many for (iv)). For (14,2,2) every case needs Fact Z14 (with T18's 2456 in the place of 4·580, case (α) would read 6006 + 8 + 2456 = 8470 and the excess elsewhere would be 166 or 302); given it, (ii) stands with "at most two-to-one" alone (8342 in case (α), excess 166), and (iii), (iv) need R14a's Lemma U16 (30). (iv) needs Lemma NH with at most 7690 in the place of 7498; (iii) needs T20's Remark R1 (iii) (1928) with Lemma U20 (b) (120): with the 2048 of Remark R1 (i) and 120 it would read 131510, 12 too many.
"""
s = s[:a] + new
open('r1b.md', 'w').write(s)
t = open('r2b.md').read()
a = t.index("**Proof of Remark M.**")
new = """**Proof of Remark M.** The inequalities 4·e_Z + 1156 ≤ 2048, 4·e_Z + 2048 + 7714 ≤ 10254 and 4·e_Z + 2180 + 7498 ≤ 10254 (10254 = 2048 + 8206) give 223, 123 and 144. The excesses: 96 for (6,6,6); for (14,2,2): 6006 + 136 + 2320 = 8462 (30), 6006 + 272 + 2320 = 8598 (166), 6006 + 136 + 2456 = 8598 (166), 6006 + 272 + 2456 = 8734 (302); for (10,4,4): 8498 (66), and 6960 + 204 + 1440 = 8604 (172) by T18's row; for (8,6,4): 8482 (50), and 7056 + 178 + 1344 = 8578 (146). In case (α): 6960 + 2 + 1440 = 8402, 7056 + 1344 = 8400, 6006 + 16 + 2320 = 8342. `tab18.py` asserts these sums. ∎
"""
t = t[:a] + new
open('r2b.md', 'w').write(t)
# the arithmetic of Remark M into tab18.py
u = open('tab18.py').read()
old = "print('all sums asserted')"
new = """# Remark M
assert (2048 - 1156) // 4 == 223 and (10254 - 2048 - 7714) // 4 == 123 and (10254 - 2180 - 7498) // 4 == 144
assert 6006 + 272 + 2320 - 8432 == 166 and 6006 + 136 + 2456 - 8432 == 166 and 6006 + 272 + 2456 - 8432 == 302 and 6006 + 8 + 2456 == 8470
assert 6960 + 204 + 1440 - 8432 == 172 and 7056 + 178 + 1344 - 8432 == 146 and 6960 + 2 + 1440 == 8402 and 7056 + 1344 == 8400 and 6006 + 16 + 2320 == 8342
assert 8462 - 8432 == 30 and 8498 - 8432 == 66 and 8482 - 8432 == 50 and 87516 + 4 * 8528 + 2168 + 7714 == 131510
assert 131498 - 130990 == 508 and 131498 - 131390 == 108 and 131498 - 131306 == 192 and 87516 + 4 * 8528 + 2180 + 7498 == 131306 and 10254 - 2180 - 4 * 96 == 7690
assert 131498 - 128 == 131370 and 2048 - 4 * 96 == 1664
print('all sums asserted')"""
assert u.count(old) == 1
open('tab18.py', 'w').write(u.replace(old, new))
print('Remark M rewritten; tab18.py extended')
