s = open('part1.md').read()
# the condition
a = s[s.index("*The condition.*"):s.index("**Given**")]
b = """*The conditions.* m_0 = the largest divisor of n all of whose primes are among 5, 7, 11, 13. **(K): p ≡ p′ and q ≡ q′ modulo m_0.** Every multiset in which each of the two small classes is one element taken twice satisfies (K); so do all multisets of nine pairs, among them every multiset named in the brief's table for this row and in T18's parts on (14,2,2). (K) says nothing about the class of fourteen and nothing about the pairs modulo powers of 3. The proof uses less. For a multiset A call e′ an *active divisor of A* if e′ > 1, 3 ∤ e′, all levels of e′ are live for A, and some signing of A outside F_0(A) is bad at e′. **(K°): (i) p ≡ p′ and q ≡ q′ modulo every active divisor of C; and (ii) p ≡ p′ modulo every active divisor of C ∪ P, or q ≡ q′ modulo every active divisor of C ∪ Q.** (K) implies (K°) (Theorem 2, first sentence). (K°) is weaker in substance: a pair may differ modulo a prime power that no live level uses (for example modulo 25 when only level 1 of 5 is live, or modulo 11 when 11 has no live level).

"""
s = s.replace(a, b, 1)
a = s[s.index("**Theorem 1 (the row (14,2,2), in general).**"):s.index("**Theorem 2")]
b = """**Theorem 1 (the row (14,2,2), in general).** *Given: Lemmas D, U (1).* For every multiset B of eighteen elements with first split (14,2,2):

|Bad(B) \\ F_0(B)| ≤ 6006 + |N′(B)| + |S′_2 \\ N′(B)| + |S′_0 \\ N′(B)| + |III\\*|, and |III\\*| ≤ 4·|U(C)| + |X_N|, |X_N| ≤ 4·|V(C) ∩ N′(C)|; so |III\\*| ≤ 4·|V(C)|.

"""
s = s.replace(a, b, 1)
a = s[s.index("**Theorem 2 (the row (14,2,2) under (K): closed, and exact).**"):s.index("**Theorem 3")]
b = """**Theorem 2 (the row (14,2,2) under (K°), in particular under (K): closed, and exact).** *Given: Theorem 1; Lemmas D, U, V; (F2), (F3), (G); T14's Fact Q (not needed under (K) itself).* (K) implies (K°). Let B have first split (14,2,2). If (K°) (i) holds, then X_N = ∅; if (K°) (ii) holds, then S′_0 ⊂ N′(B). So if B satisfies (K°):

|Bad(B) \\ F_0(B)| ≤ 6006 + 4·|U(C)| + |S′_2 \\ N′(B)| + |N′(B)| ≤ 6006 + 2968 = **8974**,

that is **B has at most 57594 bad signings** (10 below 57604). 57594 is attained (T18's multiset [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691] on Z_2835, which satisfies (K): part 3). So the largest number of bad signings of a multiset with first split (14,2,2) and (K°) is exactly 57594, and **a multiset with first split (14,2,2) and more than 57594 bad signings, if there is one, violates (K°)**: one of its two small classes is not a congruent pair modulo some active divisor. The 2968 comes about in two ways only: 4·572 + 680 (when S\\*(C) = ∅) and 4·580 + 648 (when S\\*(C) ≠ ∅).

"""
s = s.replace(a, b, 1)
s = s.replace("By Theorems 2 and 3 a multiset with first split (14,2,2) and more than 57604 bad signings, if there is one, **violates (K) and has |N′(B)| > 288**;", "By Theorems 2 and 3 a multiset with first split (14,2,2) and more than 57604 bad signings, if there is one, **violates (K°) (hence (K)) and has |N′(B)| > 288**;")
s = s.replace("it would suffice to bound the two sets that (K) empties:", "it would suffice to bound the two sets that (K°) empties:")
s = s.replace("(S′_0 \\ N′(B) is the set that T14's and T16's \"injectivity\" step handles in their rows (10,2,2) and (12,2,2), with a statement on the divisors of a signing of N′ that no text has for sixteen elements; X_N has no like in those rows, where it is covered by the crude \"+ N′\" of the class.)", "(S′_0 \\ N′(B) is the set that T14's and T16's \"injectivity\" step handles in their rows (10,2,2) and (12,2,2), with a statement on the divisors of a signing of N′ that no text has for sixteen elements; X_N is the part of III\\* whose signing of C lies in N′(C): those rows bound the like of 4·|U| + |X_N| by 4·|V|, which here is too much.)")
assert "Remark 2′" not in s[s.index("**Theorem 3"):] 
open('part1.md', 'w').write(s)
t = open('part2.md').read()
a = t[t.index("**Proof of Theorem 2.**"):t.index("**Proof of Theorem 3.**")]
b = """**Proof of Theorem 2.** *A step used three times.* Let A be C or C ∪ P or C ∪ Q, and θ a signing of A outside F_0(A) that is bad at some e prime to 3. By (F2), started at e, θ is bad at a divisor e′ of e all of whose levels are live for A, and e′ > 1 because the sum of θ is not 0: e′ is an active divisor of A, and e′ | e. By (F3) a prime with a live level for A (at most sixteen elements) is at most 16; e′ is odd and prime to 3; so the primes of e′ are among 5, 7, 11, 13, and e′ divides m_0. Hence (K) implies (K°). If the two elements of a pair are congruent modulo e′, then under a signing with opposite signs on that pair its two terms cancel at every root of order e′.
*X_N = ∅ under (K°) (i).* Let ε = (η, π, κ) ∈ III(B) \\ F_0(B) with η ∈ N′(C). By Lemma D (3) π and κ have opposite signs. By the step (A = C, θ = η), η is bad at an active divisor e′ of C; by (i) both pairs cancel there: ε is bad at e′, 3 ∤ e′, so ε ∈ N′(B) and ε ∉ III\\*.
*S′_0 ⊂ N′(B) under (K°) (ii).* Let ε = (η, π, κ) ∈ S′_0, bad at 3^(j_0)·e, and y a root of order e; π, κ have opposite signs, σ(η) = σ(ε) ≠ 0, and the three slices at y are equal (Lemma T). If the slice of P is 0, all three are 0 and ε is bad at e: ε ∈ N′(B). Otherwise π(p)·(y^p − y^(p′)) = κ(q)·(y^q − y^(q′)) ≠ 0; with the negative terms moved to the other side this is an equation u + u′ = w + w′ between roots of unity of odd order, and Fact Q gives y^p = y^q and y^(p′) = y^(q′), or y^p = y^(q′) and y^(p′) = y^q (the third pairing would make the slice of P zero): **P and Q are congruent, as multisets, modulo e.** Let p ≡ p′ modulo every active divisor of C ∪ P (the other half of (ii) is the same with P and Q exchanged). By (G), θ = (η, −π) is a signing of C ∪ P bad at e, with sum σ(η) ≠ 0. By the step (A = C ∪ P), θ is bad at an active divisor e′ of C ∪ P with e′ | e; p ≡ p′ (mod e′), so the terms of P cancel and η is bad at e′; and q ≡ q′ (mod e′) because Q is congruent to P modulo e, hence modulo e′; so the terms of Q cancel too and ε is bad at e′: ε ∈ N′(B). (Under (K) itself Fact Q is not needed: both pairs are congruent modulo e′ | m_0.)
*The number.* By Theorem 1 with X_N = ∅ and S′_0 \\ N′(B) = ∅: |Bad(B) \\ F_0| ≤ 6006 + 4·|U(C)| + |S′_2 \\ N′(B)| + |N′(B)|. If S\\*(C) = ∅ (in particular if the 3-split of C is not (10,2,2)): |U(C)| ≤ 572 (Lemma U (3)) and the last two terms are at most 680 (Lemma V (1)): 4·572 + 680 = 2968. If S\\*(C) ≠ ∅: |U(C)| ≤ 580 (Lemma U (3)) and the last two terms are at most 648 (Lemma V (3)): 4·580 + 648 = 2968. So |Bad(B) \\ F_0| ≤ 8974 and B has at most 48620 + 8974 = 57594 bad signings. T18's multiset has 57594 (part 3; its pieces are 6006, 4·572, 136, 544). ∎

"""
t = t.replace(a, b, 1)
open('part2.md', 'w').write(t)
print(len(s), len(t), 'Remark 2' in s, 'Remark 2' in t)
