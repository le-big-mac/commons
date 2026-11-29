# one-off: inserts the statements and proofs of Lemma Y, Theorem 2, Corollary 5 into result.md
p = "/home/agent3/lean/lift-check/even/kpairs/p1/result.md"
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)

rep("# For every prime p ≥ 5 the supremum of K_same on powers of p is exactly 1 + κ_p (S_5 = 121/120); what follows for K′ and, given Theorem W, for K_even (role P1; a fresh instance, 29 November 2026)",
    "# For every prime p ≥ 5 the supremum of K_same on powers of p is exactly 1 + κ_p (S_5 = 121/120); the two parities jointly; products of primes ≥ 5; what follows for K′ and, given Theorem W, for K_even (role P1; a fresh instance, 29 November 2026)")

rep("I did not get to an inequality for several primes ≥ 5 together.",
    "Then one step towards several primes ≥ 5: **Theorem 2**, (K_same − 1)/κ_p + 2^(p−2)·K_other ≤ 1 for every decoration on a power of p ≥ 5 (equality for the single elements {1, …, p − 1} and for pairs over them), and with it **Corollary 5: given the second text's Proposition P, a product (side by side) of decorations on powers of distinct primes ≥ 5 has K_same ≤ ∏(1 + κ_q) < 1.0088356**; so products gain nothing over products of chains. Decorations that are not products (primes ≥ 5 laid over each other) are not covered: for them I have only Corollary 3.")

rep("Not claimed: anything about decorations on moduli with two primes ≥ 5 beyond Corollary 3;",
    """**6. Lemma Y (the levels added up, odd sizes).** Let p ≥ 5 be prime and B a multiset of an odd number of elements of Z_(p^b). Then Σ_(i=1)^b P(B is flat at level i) ≤ 1/(2^(p−1) − 1) (1/15 for p = 5). *Given:* (F1), (F2b), (F2c); Lemma X (b). (By its proof, Theorem P (a) of `quarter/one` has this number for the levels it calls live; see §5.)

**7. Theorem 2 (the two parities jointly).** Let p ≥ 5 be prime. For every a ≥ 0 and every decoration D on Z_(p^a):
 **(K_same(D) − 1)/κ_p + 2^(p−2)·K_other(D) ≤ 1.**
 Equality holds for {1, …, p − 1} on Z_p (0 and 2^(−(p−2))) and for a pair in every nonzero class modulo p over p·{1, …, p − 1} on Z_(p²) (2·4^(−(p−1)) and 2^(−(p−1))·2^(−(p−2))). *Given:* Theorem 1 with the inequality (I) of its proof for all classes even; Lemmas 1 and 2 of the third text; Lemma Y.

**8. Corollary 5 (products of primes ≥ 5).** *Given Proposition P of the second text* (`kconst/two/result.md`: for D = L_2·D_1 ∪ L_1·D_2 on Z_(L_1·L_2) with coprime L_1, L_2, V_ε(D) is the sumset V_(ε_1)(D_1) + V_(ε_2)(D_2), the two signings independent; statement read, proof not). Let q_1, …, q_m be distinct primes ≥ 5, D_i a decoration on Z_(q_i^(a_i)), L = ∏ q_i^(a_i) and D = ∪_i (L/q_i^(a_i))·D_i. Then
 K_same(D) ≤ Σ over the subsets S of {1, …, m} with |S| even of ∏_(i ∈ S) K_other(D_i)·∏_(i ∉ S) K_same(D_i) ≤ ∏_i (1 + κ_(q_i)) < ∏_(q ≥ 5)(1 + κ_q) = 1.0088355455….
 *Given further:* Theorems 1 and 2.

Not claimed: anything about decorations on moduli with two primes ≥ 5 that are not products, beyond Corollary 3;""")

rep("\n## 3. Tests (mine;",
    """
**Lemma Y.** Put ξ_o = 2^(−(p−1)), λ = 1/(2^(p−1) − 1) = ξ_o/(1 − ξ_o), and S(B) for the sum. Induction on n, then b, with the notation of Lemma X. If b = 0, S = 0. If the root does not branch: B is not flat at level 1 (σ(B) is odd, (F2b)), and S(B) = S(B′_j). If it branches: P(flat at level 1) = Σ_u ∏_j P_(n_j)(u), which is 0 unless all p classes are odd, and then at most ∏_(j ≤ p−2) c_(n_j) ≤ ξ_o; for i ≥ 2, P(B flat at level i) = ∏_j P(B′_j flat at level i − 1). Some class j_0 is odd. If not all classes are odd: S(B) ≤ Σ_(i ≥ 2) P(B′_(j_0) flat at level i − 1) = S(B′_(j_0)) ≤ λ. If all are odd: for i ≥ 2 the product is at most P(B′_0 flat at level i − 1)·P(U(B′_1)), and P(U(B′_1)) = X(B′_1) ≤ ξ_o (an odd sum is not 0; Lemma X (b)); so S(B) ≤ ξ_o + ξ_o·S(B′_0) ≤ ξ_o·(1 + λ) = λ. ∎

**Theorem 2.** Write α = κ_p, β = 2^(−(p−2)), Ψ(D) = (K_same(D) − 1)/α + K_other(D)/β; β/α = 2^(p−1) − 1 by (κ). Induction on a; Ψ = 0 for a = 0. Let a ≥ 1, Ψ′ = Ψ(D′) ≤ 1. The two lines of the third text's Lemma 2, divided by α and by β and added:

 Ψ(D) ≤ P(A_e)/α + P(A_o)/β + P(Z)·Ψ′ + P(Y_e)·(Ψ′ + 1/α) + P(Y_o)·(K_other(D′)/α + K_same(D′)/β).

*k even* (k the number of odd n_t; then Y_o is empty, as in Theorem 1): Ψ(D) ≤ (P(A_e) + α·P(Z) + (1 + α)·P(Y_e))/α + P(A_o)/β. For k = 0 this is the left side of (I) over α, at most 1 (proof of Theorem 1). For 0 < k < p − 1: A_e, A_o are empty and Ψ(D) ≤ (1 + 1/α)·P(J ≠ ∅) ≤ (1 + 1/α)·4^(−(p−1)) < 4^(−(p−1)) + 1/2 < 1. For k = p − 1: A_e is empty; if some n_t < p then P(J ≠ ∅) = 0 and Ψ(D) ≤ P(A_o)/β ≤ 1; otherwise Ψ(D) ≤ (5/8)^(p−2) + (1 + 1/α)·4^(−(p−1)) < 1.
*k odd.* Here Lemma 2 is too coarse (its last term allows 3/2 − 2^(−(p−1))), and I count level by level. (DET) For every decoration and every level j the parity of ρ_j on E_j does not depend on the signing: ρ_1 = s_1 ≡ n_1, and ρ_j(D) = ρ_(j−1)(D′) + σ(W)/p with σ(W)/p ≡ |W| (mod 2) (the third text's Lemma 1). For D with k odd: E_1(D) is empty (the n_t have both parities) and g is odd, so by Lemma 1 the elements of R(D) other than 0 are among the ρ_(i−1)(D′) + g with i ∈ J and E_(i−1)(D′), and such an element is even iff ρ_(i−1)(D′) is odd. So for every signing
 #(even elements of R(D) other than 0)/α + #(odd elements of R(D))/β ≤ Σ_(i ∈ J) [E_(i−1)(D′)]·w_(i−1),  w_j := 1/α if ρ_j(D′) is odd on E_j(D′), 1/β if it is even.
The signs of W and D′ are disjoint: Ψ(D) ≤ Σ_(i=2)^a P(i ∈ J)·P(E_(i−1)(D′))·w_(i−1). If ρ_(i−1)(D′) is odd on E_(i−1)(D′), that event puts an odd element into R(D′): P(E_(i−1)(D′)) ≤ K_other(D′) ≤ β (Theorem 1) and the factor is at most β/α = 2^(p−1) − 1; if it is even the factor is at most 1/β = 2^(p−2) ≤ 2^(p−1) − 1. And i ∈ J makes B_(t_0) flat at level i − 1 for an odd class t_0: Σ_(i=2)^a P(i ∈ J) ≤ Σ_(j ≥ 1) P(B_(t_0) flat at level j) ≤ 1/(2^(p−1) − 1) (Lemma Y). So Ψ(D) ≤ 1.
*Equality.* {1, …, p − 1}: K_same = 1, K_other = β. Pairs over p·{1, …, p − 1}: P(A_e) = 2·4^(−(p−1)); every pair has sum 0 with probability 2^(−(p−1)) and then the values of the inner decoration stay: K_other = 2^(−(p−1))·β; Ψ = (1 − 2^(−(p−1))) + 2^(−(p−1)) (computed for p = 5: 1/128 and 1/128). ∎

**Corollary 5.** By Proposition P, applied m − 1 times, V_ε(D) = V(D_1) + … + V(D_m) with independent signings, and r = Σ r_i. A sum v = Σ v^(i) has v ≡ r iff the number of i with v^(i) ≢ r_i is even. So #V_same(D) ≤ Σ_(|S| even) ∏_(i ∈ S) #V_other(D_i)·∏_(i ∉ S) #V_same(D_i), and by independence K_same(D) ≤ f := Σ_(|S| even) ∏_(i ∈ S) b_i·∏_(i ∉ S) (1 + a_i), a_i = K_same(D_i) − 1, b_i = K_other(D_i). For each i, f is an affine function of the pair (a_i, b_i) with coefficients ≥ 0, and by Theorem 2 the pair lies in the triangle with corners (0, 0), (α_i, 0), (0, β_i) (α_i = κ_(q_i), β_i = 2^(−(q_i−2))): f is at most its value at (α_i, 0) or at (0, β_i). So f ≤ max over the splittings {1, …, m} = C ∪ T of F(C, T) := ∏_(i ∈ C)(1 + α_i)·E(T), E(T) := Σ_(S ⊆ T, |S| even) ∏_(i ∈ S) β_i. Claim: F(C, T) ≤ F(C ∪ {q}, T ∖ {q}) for q the least prime of T; then F(C, T) ≤ F({1, …, m}, ∅) = ∏(1 + α_i). Proof: with T′ = T ∖ {q}, E(T) = E(T′) + β_q·O(T′), O(T′) = Σ_(S ⊆ T′, |S| odd) ∏ β_i ≤ sinh(s), s = Σ_(i ∈ T′) β_i. The primes of T′ are distinct and above q, the j-th of them at least q + 2j: s ≤ 2^(−q)·(1 + 1/4 + 1/16 + …) = (4/3)·2^(−q) ≤ 1/24, sinh(s) ≤ 1.002·s, and β_q·O(T′) ≤ 2^(−(q−2))·1.002·(4/3)·2^(−q) < 5.4·4^(−q) < 8·4^(−q) = 2·4^(−(q−1)) < α_q. As E(T′) ≥ 1: E(T) ≤ E(T′)·(1 + α_q). ∎
(By the second text's Theorem A, as stated there, products of chains of pairs reach ∏(1 + κ_q) in the limit for a set of primes of which no signed sum of a nonempty subset vanishes; its example is {3, 5, 7, 11}. I did not read its proof.)

## 3. Tests (mine;""")
open(p, "w").write(s)
print("ok")
