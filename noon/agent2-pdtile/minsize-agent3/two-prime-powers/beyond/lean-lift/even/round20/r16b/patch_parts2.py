"""one-off edit of the text parts: Lemma F for a group with at most four elements in each class; Lemma S20 (0)."""
def edit(p, pairs):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, s.count(old), old[:70]); s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
edit('part1.md', [
("""**Lemma F (sub-multisets of one full group (4,4,4,4,4) of 5).** *Given: (F1) in both directions, (F2), Lemma G (i), (iii), Fact E, (D7).* Let B be one full group (4,4,4,4,4) at level i of 5, U a sub-multiset of B and U_t = U ∩ c_t.""",
 """**Lemma F (a group of 5 with at most four elements in each class).** *Given: (F1) in both directions, (F2), Lemma G (i), (iii), Fact E, (D7).* Let G_0 be a multiset on an odd modulus that lies in one class modulo 5^(i−1) and has at most four elements in each of the five classes c_1, …, c_5 modulo 5^i (one full group (4,4,4,4,4) at level i is the case used most), U a sub-multiset of G_0 and U_t = U ∩ c_t."""),
("""In particular **N′(B) = (Pure_i(B) \\ F_0(B)) ∪ E(B) with |Pure_i(B) \\ F_0(B)| = 2·4^5 + 2 = 2050**, and for sizes (4,4,4,4,2), |Pure_i(U) \\ F_0(U)| = 2·4^4 = 512.""",
 """In particular, for B one full group (4,4,4,4,4) at level i: **N′(B) = (Pure_i(B) \\ F_0(B)) ∪ E(B) with |Pure_i(B) \\ F_0(B)| = 2·4^5 + 2 = 2050**; and for sizes (4,4,4,4,2), |Pure_i(U) \\ F_0(U)| = 2·4^4 = 512."""),
("""**Lemma S20 (S under the full group (4,4,4,4,4); no hypothesis).** *Given: Proposition 1, Lemma D, Lemma F, Lemma N18 (a) and "N_17 = ∅" of T18, (F3).* Let B (of the row) be one full group (4,4,4,4,4) at level i of 5.""",
 """**Lemma S20 (S under the structure of 5; no hypothesis).** *Given: Proposition 1, Lemma D, Lemma F, Lemma N18 (a) and "N_17 = ∅" of T18, (F1), (F3), (Z).*
- (0) Let B be of the row and let A = C ∪ P be one full group (4,4,4,4,2) at a level i of 5 (A lies in one class modulo 5^(i−1) and meets five classes modulo 5^i, in 4, 4, 4, 4 and 2 elements; nothing is asked of P′). Then an η that is η(ε_1) = η(ε_2) for two different signings of S lies in E_x(A), and **|S| ≤ 544**. The same with A′ and η′ in the place of A and η.

In (a) and (b), B (of the row) is one full group (4,4,4,4,4) at level i of 5."""),
("""- (iii) *(Every other B.)* **GIVEN (HU) and (HN):** |S| ≤ 544, |Y| ≤ 18 and |N′(B)| ≤ 2106, so B has at most 31712 + 544 + 72 + 2106 = **34434**.""",
 """- (iii) *(Every other B.)* **GIVEN (HU) and (HN):** |S| ≤ 544, |Y| ≤ 18 and |N′(B)| ≤ 2106, so B has at most 31712 + 544 + 72 + 2106 = **34434**. ((HU) is not needed if A or A′ is one full group (4,4,4,4,2) at a level of 5: there |S| ≤ 544 is Lemma S20 (0).)"""),
])
s = open('part2.md', encoding='utf-8').read()
a = s.index("**Proof of Lemma S20.** (a) Let P ∪ P′ = c_5."); b = s.index("\n\n(b) Let C meet all five classes.")
new = """**Proof of Lemma S20.** *Two facts on eighteen elements, from T18.* By Lemma N18 (a) for a multiset A of eighteen elements: |E(A)| ≤ 32, and every signing of E(A) is bad at an e′ > 1 prime to 15 with its top levels live for A. The largest prime of such an e′ is at least 7, at most 17 by (F3) (q − 1 ≤ 17), and not 17 (N_17(A) = ∅): it is 7, 11 or 13; if it is 7, e′ is a power of 7. E_x(A) is the set of the signings of the two kinds 11 and 13: |E_x(A)| ≤ 6 + 2 = 8; and if E_x(A) ≠ ∅, no signing outside F_0(A) is bad at a power of 7, so every signing of E(A) is in E_x(A) and |E(A)| ≤ 8.

(0) Lemma F with G_0 = U = A: the five sizes are even and not 0, so N′(A) = (Pure_i(A) \\ F_0(A)) ∪ E(A) and |Pure_i(A) \\ F_0(A)| = 512 (F.3). Let ε_1 ≠ ε_2 in S have the same η, and let ε_r be bad at 3^(j_0)·e_r. By Lemma D, η is bad at e′_1 | e_1 and at e′_2 | e_2, each greater than 1 with its top levels live for A, and at no common divisor of e_1 and e_2. *If 5 divides e′_1 and e′_2:* v_5(e′_r) = i by (F.1), so by (F.2) η has five equal sums on the classes of A and is bad at 5^i ((F1), x = 1); 5^i divides e_1 and e_2: excluded. *If 5 divides exactly one of them,* say e′_1: η is bad at 5^i as before, with five equal sums 2u, u = ±1 (not 0; the class of two allows no more), so its sum is ±10; e′_2 is prime to 15; if e′_2 were a power of 7, the sum of η would be divisible by 7 ((Z)); so the largest prime of e′_2 is 11 or 13, and η ∈ E_x(A). *If 5 divides neither:* both are prime to 15, and they are not both powers of 7 (of two powers of 7 one divides the other, and it would be a common divisor of e_1 and e_2 at which η is bad); so one of them has largest prime 11 or 13, and η ∈ E_x(A). Hence η is one-to-one on the signings of S whose η is outside E_x(A), and at most two-to-one on the others (Proposition 1): |S| ≤ |N′(A)| + |E_x(A)|. If E_x(A) = ∅ this is at most 512 + 32; otherwise |E(A)| ≤ 8 and it is at most 512 + 8 + 8. So |S| ≤ 544. S is defined symmetrically in P and P′.

(a) Let P ∪ P′ = c_5. A = C ∪ P has the classes c_1, …, c_4 (four each) and P (two): (0) applies, and |S| ≤ 544. *The signings ε ∈ S with η(ε) ∈ Pure_i(A):* η(ε) has five equal sums 2u, u = ±1: σ_ε(c_t) = 2u for t ≤ 4 and −σ_ε(P) = 2u, so τ = −2u, and ε = −u on P and on P′ (σ(P′) = τ): the pattern Q5. τ ≠ 0, so ε is determined by η(ε) (Proposition 1), and there are at most |Pure_i(A) \\ F_0(A)| = 512 of them. *The others* have η(ε) ∈ E(A); by (0) η is one-to-one on them outside E_x(A) and at most two-to-one over E_x(A): they number at most |E(A)| + |E_x(A)|, at most 32 if E_x(A) = ∅ and at most 8 + 8 otherwise."""
s = s[:a] + new + s[b:]
open('part2.md', 'w', encoding='utf-8').write(s)
edit('part2.md', [
("""**Proof of Lemma F.** (F.1) (The first paragraph of R14a's proof of its Lemma H1, for five classes of four.)""", """**Proof of Lemma F.** (F.1) (The first paragraph of R14a's proof of its Lemma H1, for five classes of at most four.)"""),
("""For U = B (five classes of four): common sum 2u""", """For five classes of four: common sum 2u"""),
("""(iii) |S| ≤ 544 (Lemma I20, given (HU)); |Y| ≤ 18""", """(iii) |S| ≤ 544 (Lemma I20, given (HU); Lemma S20 (0) if A or A′ is one full group (4,4,4,4,2) at a level of 5); |Y| ≤ 18"""),
])
edit('part45.md', [
("""- **Lemma S20 (a)** (544 without a least-divisor lemma: the signings with η in Pure_i are counted through the pattern Q5, and among the others η is two-to-one only over the at most 8 signings of the kinds 11 and 13, whose presence leaves at most 8 in E(A)): mine as far as I know; I did not search R10, R8 or T19 for the same count.""",
 """- **Lemma S20 (0), (a)** (544 without a least-divisor lemma: by Lemma D a signing η with two preimages in S is bad at two divisors with live top levels of which neither divides the other; under the group (4,4,4,4,2) of A these are not both multiples of 5 and not both powers of 7, so η is of the kinds 11 or 13 of T18's Lemma N18 (a), at most 8 signings, whose presence leaves at most 8 in E(A)): mine as far as I know; I did not search R10, R8 or T19 for the same count."""),
])
edit('part67.md', [
("""1. **Lemma S20 (a)**, the count |S| ≤ 512 + 32 without a least-divisor lemma: (i) that a signing with η ∈ Pure_i(A) has τ ≠ 0 and so one preimage; (ii) the step "η is bad at e′_1 and e′_2, neither dividing the other, both prime to 15, so one of them has largest prime 11 or 13": it needs that e′_r can be taken with its top levels live for A (Lemma D takes it by (F2) inside e_r) and that T18's Lemma N18 (a) sorts by exactly such e′ (it does since its first referee's change 1); (iii) the use of N18 (a)'s last clause to get |E(A)| ≤ 8 when a signing of the kinds 11, 13 exists.""",
 """1. **Lemma S20 (0)**, the count |S| ≤ 512 + 32 without a least-divisor lemma (it carries Theorem R20 (ii), and it was put into this general form late): (i) the three cases for e′_1, e′_2, in particular "5 divides exactly one of them" (the sum ±10 against (Z) for a power of 7); (ii) that e′_r can be taken with its top levels live for A (Lemma D takes it by (F2) inside e_r) and that T18's Lemma N18 (a) sorts by exactly such e′ (it does since its first referee's change 1); (iii) the use of N18 (a)'s last clause to get |E(A)| ≤ 8 when a signing of the kinds 11, 13 exists; (iv) that Lemma F holds for G_0 = A, which need not lie inside a full group (4,4,4,4,4)."""),
])
print('parts edited (second)')
