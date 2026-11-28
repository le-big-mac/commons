# Role T: the parity for any number of primes (even patterns at half weight), the equality case of Lemma R, and rigidity at composite divisors. K_odd ≤ 0.6608872951355, and K_odd = c* unless a decoration with a SHARED single beats the family (28 November 2026, a fresh instance; briefs: `../brief-kodd3-COMMON.md`, `../brief-kodd3-t.md`)

**Status.** Found, proved by hand and tested by exact counts by one instance inside the time of the brief (the clock times are in §8). **Refereed by one fresh instance on 28 November 2026** (which used three parallel copies of itself for the computing), briefed to assume that the text is wrong; its report is `../report-referee-t.md`, its programs are in `../referee-t/`. Its verdict, in its words: "I found no gap, no wrong step and no counterexample in any numbered statement. Every proof was read line by line against the quoted statements as they stand, and every statement that can be reached by exact counts was tested with programs written from the definitions. What must change is credits, one outdated sentence about another text, several reported "largest values met" that understate what is attained, four output lines with a false "<", and test descriptions that lack their kind." What it did not read or check (its section 5, in its words; its numbers are those of the text as returned: its "Theorem 7", "Proposition 9", "Proposition 10" are Theorem 9, Proposition 10, Proposition 11 here):

> - **Not re-refereed:** the quoted texts. I read the statements and proofs used at their place of use (Lemma N, R, C; Lemma T, X, Proposition S, (Y2), Corollary Y; Road A's Lemma 1 and Theorems A, B; Road C's C1 (a) to (c)). Not read: the proofs of Road A's Lemmas 2 and 3, Road B beyond the statement of Lemma Y⁺, the second and third texts.
> - **Not tested:**
>   - Theorem 1 for four primes from 5 on, or five primes or more.
>   - Step 1's exclusion of pairwise disjoint slices; no run exercises it, it stands on the reading.
>   - Theorem 2 by counts on trees of four lines (Z_5005), and beyond the multiplicities named.
>   - Corollary 3 with four primes inside a shape-(S11) decoration.
>   - Lemma 8, Theorem 7 and Proposition 10 on actual decorations; they need more than 20 elements.
>   - Proposition 9 beyond three primes.
> - **Author's programs not read:** `t_share.py` (evidence only) and the assembling scripts.
> - **Not searched:** nothing in print (no network). The text's own caution that Theorem 1 "may well be known" stands.

Its six required changes are made. They are listed, with everything else that was changed, in the new last section, §10 "Changes after the referee's report" (each with its place, the old wording and the new wording); §9 holds remarks of the referee that are not claimed here. **The referee has read the changes in a second look (28 November 2026): all six made, nothing else changed; its verdict: pass, with six sentences to replace, which are made; it has not read them as made.** No statement, constant or proof step was changed beyond what it required (the statements changed in wording are (6)(b), (6)(d), the "Given" clause and parenthesis of (11), and the parenthesis at the end of (2), which reports the shares met; three statements and their references were renumbered). The text as returned is kept, untouched, as `result.as-returned.md` (the coordinator's copy). Not in Lean; read by no person; nothing searched in print (no network). The proofs stand on the texts named in §4. Every number below is copied by a program from the outputs of my programs in this folder (§3 quotes the output lines word for word). No failure in any run. The part asked of role T is items (1) to (4); my role closed early enough to go on, as the brief allows, to items (5) to (11), which bear directly on "is K_odd = c*?"; they were written last and are the least reread (§6).

## 1. What is claimed

Notation of the texts (decorations, v_d, "new at d", cells, k(d), K_g, rk_g, A(O), slices σ_x, common values w_p: first text §1, §3; f_p = 2^(−(p−2)); P_n(u) the probability that n signs add up to u; in shape (S11): D°, D*, L′, L″, b_1, b_2, A_e, B_e, part_p of Proposition S and Road A; "single structure at p", with its j = j_p, as Road A defines it). New notation:

- g is odd and squarefree, S its set of primes, n = #S, Z_g = ∏_(p ∈ S) Z_p. A **p-line** is a coset of the subgroup of order p (p points that differ in the p-coordinate only); 1_ℓ is its indicator. A **tree of lines** is a union T = ∪_(p ∈ S) ℓ_p of one p-line for each p ∈ S that is connected (the lines can be ordered so that each meets the union of the earlier ones). A point of T on two or more of the lines is a **multiple point**, the others are **simple**. For u ∈ Q^S: a_u := Σ_p u_p·1_(ℓ_p) and C_z(u) := a_u(z) = Σ over the lines through z of u_p.
- NC(Q) := 1/2 + Σ over the odd-sized T ⊆ Q of ∏_(p ∈ T) f_p + (1/2)·Σ over the nonempty even-sized T ⊆ Q of ∏_(p ∈ T) f_p = (3·∏_(p ∈ Q)(1 + f_p) − ∏_(p ∈ Q)(1 − f_p))/4, for a set Q of primes ≥ 5; NC_∞ its limit over all primes ≥ 5. (This is the family's value "without coincidences" of Road C's C1 (d).) K_Q := K_other(D_Q) is the family's value for a set Q of odd primes (Road C's notation D_𝒫), K_P for the odd primes up to P; c* = sup K_Q.

> **(1) Theorem 1 (the equality case of the first text's Lemma R).** Let O ⊆ Z_g be nonempty with A(O) = S (every prime of g has a relation on O with a nonzero common value). Then rk_g(O) = 1 + Σ_(p ∈ S)(p − 2), the least value that Lemma R allows, **if and only if O = T ∖ N for a tree of lines T and a set N of multiple points of T.** In that case the relations on O are exactly the a_u with C_z(u) = 0 for all z ∈ N; they form a space of dimension n − #N. (Every such T ∖ N has A = S.) For n = 2 the trees are the crosses and this is the count (Y2) of the text's Lemma Y (structures (I), (II)); for n ≥ 3 there are trees that are not crosses.
>
> **(2) Theorem 2 (the parity, for any number of primes from 5 on).** Let every prime of g be ≥ 5 and let D be a decoration of r elements on Z_g. Then
>  **P(v_g is new at g and v_g ≢ r + n (mod 2)) ≤ (1/2)·∏_(p | g) f_p.**
> More exactly, with O* the set of occupied places together with 0: (i) if O* is not a tree of lines minus multiple points, then P(v_g new at g) ≤ (1/2)·∏f_p; (ii) if O* = T ∖ N, then at every signing with v_g new at g the mask is s + v_g·δ_0 = a_u with integers u_p ≠ 0, **v_g = v_1 + Σ_p u_p·p**, the parities of the u_p are fixed by D, v_g ≡ r + n if all of them are odd, and (iii) if one of them is even, P(v_g new at g) ≤ (1/2)·∏f_p. (For n = 2 this is the text's Lemma Y for p, q ≥ 5, by another proof; Road B's Lemma Y⁺ has the sharper 1/8 there. The share (1/8)·∏f_p of the "wrong" parity is attained for primes from 5 on: on Z_35 by [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20] (4 of the 8192 signings), on Z_55 by [11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10], and on Z_385, with three primes, by [231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175] (23 elements; 8 of the 8388608 signings). These are the referee's decorations; I recounted each by a plain listing of all signings (`recount.out`); by the referee's report all three are of case (i), two parallel lines joined by a crossing line (on Z_385 with the 11-line through 0 besides: the referee's correction, at its second look, of its own sentence). My own random runs met less (3/32 on Z_35, 1/16 on Z_385, Z_455 and Z_5005, 257/4096 by the tree formula) and understated what is attained; my own `tl.out` already had the share 1/8 on Z_35, in Road B's equality case. So the best constant is at least 1/8 for three primes from 5 on (for two primes it is 1/8, Road B); I do not know it for three primes or more, and the accounting does not need it.)
>
> **(3) Corollary 3 (the terms; this is what the brief asks of T).** In the setting of Proposition S let e | L′ be a divisor with n ≥ 2 primes (any levels), Π_e := ∏_(p | e) f_p. If k(e) = 1: **A_e ≤ Π_e/2 when n is even, and B_e ≤ Π_e/2 when n is odd.** For every k(e): **A_e + B_e/2 ≤ Π_e/2 when n is even** (and ≤ Π_e when n is odd, which is Proposition S's bound). So a pattern with an even number of primes from 5 on, all of rank 1, carries at most half its weight: for four or more primes this is new, for two it is Corollary Y.
>
> **(4) Corollary 4 (the constant; given Road A's Theorem B and the text's Theorem 2).** For every D of shape (S11), with 𝒫 the set of primes of L′: K_other(D) ≤ NC(𝒫) − (1/4)·Σ over the p ∈ 𝒫 at which D° has not the single structure of f_p, and NC(𝒫) < NC_∞ − f_p for every prime p ≥ 5 not in 𝒫. With the text's Theorem 2 for the other shapes: **K_other(D) < 0.6608872951355 for every decoration on every odd modulus, so 0.6608872609803 < c* ≤ K_odd ≤ NC_∞ < 0.6608872951355** (before: 0.6608872972). The room is now 3.4155·10^(−8), which is exactly the family's loss by coincidences: item 2 of the brief's list (2.05·10^(−9)) is gone.
>
> **(5) Theorem 5 (rigidity at a squarefree divisor; the brief's structure statement (i), with its "further condition").** Let g be odd and squarefree (3 allowed) and D a decoration on Z_g with exactly one element in each nonzero class modulo p, for every prime p | g. If some element of D is ≢ 0 modulo two different primes of g, then v_g is new at g for no signing. Otherwise v_g is new at g exactly at the signings at which every prime p | g is flat (its p − 1 elements ≢ 0 (mod p) have one sign e_p), and then **v_g = v_1 + Σ_(p | g) e_p·p**; so P(v_g new at g) = ∏f_p and v_g ≡ r + n.
>
> **(6) Corollary 6 (shape (S11) with single structures).** Let D be of shape (S11), S a set of primes ≥ 5 at each of which D° has the single structure, Σ_p the set of the p − 1 elements of D° that are ≢ 0 (mod p^(j_p+1)), and e_T := ∏_(p ∈ T) p^(j_p+1) for T ⊆ S. Call T **aligned** if the sets Σ_p, p ∈ T, are pairwise disjoint. Then: (a) a value of D°, or of D*, is new at a divisor all of whose primes are in S only if the divisor is an e_T with T aligned (for D*: moreover b_1, b_2 ∉ Σ_p for every p ∈ T); (b) for such T it is new exactly when every p ∈ T is flat, it is then v_1(D°) + Σ_(p ∈ T) e_p·p (for D*: v_1(D*) + Σ_(p ∈ T) e_p·p, with the same e_p), so A_(e_T) = ∏_(p ∈ T) f_p for #T odd and 0 for #T even, B_(e_T) = ∏f_p for #T even if moreover b_1, b_2 ∉ Σ_p for every p ∈ T, and 0 otherwise; (c) **at every signing the values of D met at the divisors of L composed of 3 and of primes of S all lie in the family's set { v_1 + Σ_(p ∈ T) e_p·p : T ⊆ F̂ }**, F̂ the set of flat primes of S ∪ {3} (3 is flat when ε_1 = ε_2, with e_3 = ε_1); (d) *the term when the value was already met elsewhere:* for aligned T ≠ T′ with the sets Σ_p (p ∈ T ∪ T′) pairwise disjoint, P(the values of D° at e_T and at e_T′ are both new and equal) = ∏_(p ∈ T ∪ T′) f_p · ρ(T, T′), with ρ(T, T′) the share of the sign vectors on T △ T′ with Σ_(T∖T′) σ_p·p = Σ_(T′∖T) σ_p·p: exactly the family's number. A decoration with these single structures cannot lower a coincidence; it can only lose a whole value (by making T or T′ not aligned) or, with a shared single, tie two signs.
>
> **(7) Proposition 7 (the family is best among decorations without shared singles).** Let D be of shape (S11), S as in (6), and suppose that the sets Σ_p (p ∈ S) and {b_1, b_2} are pairwise disjoint. Then
>  K_other(D) ≤ K_(S ∪ {3}) + NC(𝒫) − NC(S) − (1/4)·Σ over the p ∈ 𝒫 ∖ S without the single structure of f_p.
>
> **(8) Lemma 8 [in the text as returned: inside item (7)].** For every prime P ≥ 3: δ(P) := (NC_∞ − NC(primes from 5 to P)) − (c* − K_P), the family's loss by coincidences that involve a prime above P, satisfies 0 ≤ δ(P) < 0.0203·f_(P⁺), P⁺ the next prime. (Computed: δ(23) < 2.35·10^(−15), against f_29/4 = 1.86·10^(−9).)
>
> **(9) Theorem 9 [in the text as returned: item (8), "Theorem 7"] (what is left of "K_odd = c*").** Given the text's Theorem 2, Road A's Theorems A and B and Road C's C1: let D be a decoration with K_other(D) > c*. Then, after the division by 3, D is of shape (S11); let P be the largest prime such that every prime from 5 to P divides L′ and D° has the single structure at it; then **P ≥ 23, and two of the sets Σ_5, Σ_7, …, Σ_P, {b_1, b_2} have a common element** (a "shared single": an element of D° that is a single of two of these primes, or b_1 or b_2 being a single of one of them). Moreover b_1, b_2 ∉ Σ_p for every p ≤ 23, and two primes p, q ≤ P with Σ_p ∩ Σ_q ≠ ∅ have p + q ≥ 28. **So K_odd = c* if and only if no decoration with a shared single among its first primes beats the family; every decoration without one has K_other ≤ c*.**
>
> **(10) Proposition 10 [in the text as returned: item (9), "Proposition 9"] (exactly one shared pair).** In the setting of (7), let Q := S ∪ {3}, Σ_3 := {b_1, b_2}, and suppose that exactly one pair p ≠ q of Q has Σ_p ∩ Σ_q ≠ ∅. Then the bound of Proposition 7 holds with K_Q − Δ_pq(Q) in place of K_Q, where Δ_pq(Q) := K_Q − K_(Q∖{p}) − K_(Q∖{q}) + K_(Q∖{p, q}) is a number of the family alone. Computed (exact fractions, `supermod.out`): Δ_pq(Q) > 0 for all pairs when Q is the set of the odd primes up to 23, up to 29, up to 31 and up to 37. So, with (9): **a decoration that beats c* with P ≤ 37 (that is, P = 23, 29, 31 or 37) has at least two shared pairs among Σ_3, Σ_5, …, Σ_P.** (Not proved: Δ_pq(Q) ≥ 0 in general, and the case of several shared pairs.)
>
> **(11) Proposition 11 [in the text as returned: item (10), "Proposition 10"] (the smallest place with a coincidence: the primes 3, 5, 11, 13).** Given Road A's Theorems A and B, Road C's C1 (the family's value by its formula) and Proposition S's accounting: let L be an odd modulus whose primes are among 3, 5, 11, 13 (any exponents; Z_2145 and its multiples by these primes). **Every decoration D of shape (S11) on Z_L has K_other(D) ≤ 21058579/33554432, the family's value**, and a decoration of shape (S11) with a shared single, or without the single structure at 5, 11 or 13, is below it by at least 2^(−21) − 2^(−25) (shared) or 2^(−13) − 2^(−25) (no single structure). So the coincidence 3 + 13 = 5 + 11 cannot be avoided at a profit in shape (S11). (The other shapes: on the squarefree modulus Z_2145 they are below 0.619553 by Road C's Statement C5, of which that text, as it now stands, says: "refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made"; on a multiple of 2145 that is not squarefree the text's Theorem 2 gives only 0.656564 for them, which is above the family's 0.62759: there the other shapes are NOT excluded by anything I know.)

**Not proved.** K_odd = c*. What is missing is exactly the case of (9): a bound K_other(D) ≤ c* when single structures share elements (then the flat events of the two primes are tied, every pattern containing both is lost, and the coincidences that need opposite signs of the two are avoided). For ONE shared pair this is reduced to an inequality about the family alone, Δ_pq(Q) ≥ 0 (Proposition 10), which holds in exact computation for every pair of odd primes when Q is the set of the odd primes up to 23, 29, 31 or 37; for several shared pairs and for larger primes I have no proof. In the runs of `t_share.py` (§3; evidence, no theorem) no decoration with a shared single on Z_105, Z_165 or Z_385 is above the family, and the best ones are below it by exactly the weight of the odd sets that contain the two sharing primes (1/512, 1/8192, 1/131072). Also not done: the best constant in Theorem 2 (at least 1/8 for three primes from 5 on, see (2)); Theorem 2 with the prime 3 (the proof uses p ≥ 5). With the prime 3 my random runs on Z_105 and Z_1155 met 17/64 and 3/16 at most, but the share 1/2 IS attained: on Z_15 by [4, 6, 8, 12, 13, 14] and by the base text's [1, 2, 3, 7, 9, 11], on Z_21 by [7, 14, 1, 8, 9, 3, 18, 12, 6], on Z_105 by [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90] (8 of the 8192 signings have a new value, all of the wrong parity); the decorations are the referee's (the second on Z_15 is the base text's), each recounted by me by a plain listing of all signings (`recount.out`). So a Theorem 2 with the prime 3 cannot have a constant below 1/2; by the referee's report nothing above 1/2 was found.

**In a form that combines (for S and U).** Corollary 3 bounds the named terms A_e, B_e of Proposition S's accounting; with Road A's display, K_other(D) ≤ 1/2 + Σ_p part_p + Σ over composite e of (A_e + B_e/2), it gives Corollary 4. Theorem 5 and Corollary 6 are the brief's step (i); Proposition 7 is its steps (ii) to (iv) under the hypothesis "no shared single", where (ii) is trivial because the flat events are then independent and the realised sets are a subfamily of the family's. For U: Proposition 11 says that in shape (S11) nothing on Z_2145 or on a multiple of it by the primes 3, 5, 11, 13 exceeds the family's 21058579/33554432; what it leaves open there are the other shapes on moduli that are not squarefree. On a squarefree modulus a decoration with the single structure at every prime ≥ 5 of the modulus and no shared single IS the family plus elements ≡ 0.

## 2. Proofs

### 2.1 Trees of lines

(T0) Two lines of different directions share at most one point. For a p-line ℓ, 1_ℓ ∈ K_g, w_p(1_ℓ) = θ^t (t the common residue of ℓ modulo g/p) and w_q(1_ℓ) = 0 for q ≠ p: in the direction p every slice holds one point of ℓ; in a direction q ≠ p a slice is empty or holds the whole p-line, whose value is a root of unity times 1 + η + … + η^(p−1) = 0.

(T1) On a connected union U of lines of directions other than p the p-coordinate is constant, so a p-line meets U in at most one point. Hence in a tree each line meets the union of the earlier ones in exactly one point, #T = 1 + Σ(p − 1), and the graph Γ(T) (nodes: the lines and the multiple points; edges: incidence) is a tree: on a cycle a line would meet the connected union of the other lines of the cycle in two points. "Distance" is distance in Γ(T).

(T2) *The far-point lemma.* Let N be a set of multiple points and F = Σ_(z ∈ N) γ_z·C_z a linear form on Q^S. (a) If every nonzero coefficient of F belongs to a line through one point z_0 of T, then γ_z = 0 for all z ≠ z_0. (b) If every nonzero coefficient of F belongs to a line ℓ or to a line meeting ℓ in one of two points z, z̃ ∈ ℓ, then γ_t = 0 for all t ∉ {z, z̃}.
*Proof.* (a) Let z ≠ z_0 with γ_z ≠ 0 be at the largest distance from z_0. z lies on two lines or more; one of them is not on the path from z to z_0; call it m. The points of m other than z are farther from z_0 than z, so their γ is 0 and the coefficient of u_m in F is γ_z ≠ 0. So m passes through z_0, and then m is the path from z to z_0: contradiction. (b) Let t ∉ {z, z̃} with γ_t ≠ 0 be at the largest distance from the node ℓ, and m ≠ ℓ a line through t that is not on the path from t to ℓ. The points of m other than t are farther from ℓ than t, and none of them is z or z̃ (if t ∈ ℓ then m ∩ ℓ = {t}; if t ∉ ℓ they are at distance more than 1): their γ is 0, the coefficient of u_m is γ_t ≠ 0, so m meets ℓ in z or z̃. If t ∈ ℓ this contradicts m ∩ ℓ = {t}; if t ∉ ℓ, m would be on the path from t to ℓ. ∎

(T3) Consequences. The forms C_z, z ∈ N, are linearly independent (a vanishing combination has no nonzero coefficient; (a) with z_0 ∈ N). So W_N := { u : C_z(u) = 0 for z ∈ N } has dimension n − #N. No coordinate u_p vanishes on W_N (else u_p = Σγ_z C_z; by (a) with a point z_0 of ℓ_p, u_p = γ·C_(z_0), but C_(z_0) has two coefficients or more). For z ∈ T ∖ N, C_z does not vanish on W_N (else by (a) C_z = γ_z·C_z with z ∉ N). So a generic u ∈ W_N has every u_p ≠ 0 and a_u(z) ≠ 0 at every point of T ∖ N. u ↦ a_u is one to one (w_p(a_u) = u_p·θ^(t_p) by (T0)).

### 2.2 Proof of Theorem 1

*If.* Let O = T ∖ N. The a_u, u ∈ W_N, are relations on O, so rk_g(O) ≤ #T − #N − (n − #N) = 1 + Σ(p − 2). By (T3) and (T0), A(O) = S. Lemma R gives the other inequality; so there is equality and the relations on O are exactly these.

*Only if,* by induction on n. n = 1: a relation with w_p ≠ 0 is a nonzero constant, so O = Z_p, the line. Let n ≥ 2 and let **p be the largest prime of S** (so p ≥ 2n + 1), g′ = g/p, S′ = S ∖ {p}; notation of the proof of Lemma R: slices O_x ⊆ Z_(g′), U_x = span{θ^y : y ∈ O_x}, u_x = dim U_x, M = ∩U_x, m = dim M, O′ = ∪O_x. That proof has
 rk_g(O) = Σ_x u_x − m ≥ dim ΣU_x + (p − 2)m ≥ rk_(g′)(O′) + (p − 2) ≥ (p − 2) + 1 + Σ_(q ∈ A(O′))(q − 2) ≥ 1 + Σ_(q ∈ S)(q − 2).
Equality forces: (e1) m = 1; (e2) dim ΣU_x = Σu_x − (p − 1), and U_x ∩ U_x′ = M for x ≠ x′ (in "adding the spaces one at a time" each new space meets the sum of the earlier ones in exactly M, in every order); (e3) A(O′) = S′ and rk_(g′)(O′) is least. By induction O′ = T′ ∖ N′ with lines ℓ′_q (q ∈ S′), and W′ := K_(g′) ∩ Q^(O′) = { a_u : u ∈ W_(N′) }, of dimension n − 1 − #N′ ≤ n − 1.

*Step 1: exactly one point y_0 of O′ lies in two slices or more.* Let X(y) = { x : y ∈ O_x }. If #X(y) ≥ 2, then θ^y ∈ U_x ∩ U_x′ = M, so M = Q·θ^y; two different y would give two independent roots of unity in M. If no y has #X(y) ≥ 2, the O_x are disjoint; a generator w of M is the value of some b^x ∈ Q^(O_x), b^x ≠ 0, for every x, and the p − 1 differences b^x − b^(x_0) are linearly independent elements of W′: p − 1 ≤ n − 1, false. So there is exactly one such y_0; M = Q·θ^(y_0); put X_0 = X(y_0) and P_x = O_x ∖ {y_0}: pairwise disjoint, with union O′ ∖ {y_0}.

*Step 2: W′ = ⊕_x Ŵ_x, where Ŵ_x := { r ∈ W′ : supp r ⊆ P_x ∪ {y_0} }.* Independent: if Σ r_x = 0 then r_x vanishes on P_x (the others do), so it is supported on {y_0} and is 0. Dimensions: w_x := dim(W′ ∩ Q^(O_x)) = #O_x − u_x; dim Ŵ_x = w_x for x ∈ X_0, and = w_x + 1 for x ∉ X_0 (θ^(y_0) ∈ M ⊆ U_x gives a relation on O_x ∪ {y_0} that is not 0 at y_0). Σ#O_x = #O′ − 1 + #X_0, and by (e2) Σu_x − (p − 1) = rk(O′) = #O′ − dim W′; so Σ_x w_x = dim W′ − (p − #X_0) and Σ dim Ŵ_x = dim W′. Let π_x be the projections. For r ∈ W′ and z ∈ T′, z ≠ y_0:
 (#) (π_x r)(z) = r(z) if z ∈ P_x, and = 0 otherwise
(at z ∈ P_x the other components vanish; on O′ ∖ (P_x ∪ {y_0}) π_x r vanishes; on N′ all vanish).

*Step 3: for every q ∈ S′ and every x, the form u_q∘π_x on W′ is 0 or u_q* (W′ is identified with W_(N′) ⊆ Q^(S′)). Root Γ(T′) at y_0: the *upper point* of a line is its point nearest to y_0 (y_0 itself if it lies on the line), its other points (q − 1 ≥ 2 of them, none is y_0) are its *lower points*, the other lines through a lower point z are the *children* at z, Ch(z). Induction on the height. Let z be a lower point of ℓ′_q, Ch_x(z) the children c at z with u_c∘π_x = u_c (for the others u_c∘π_x = 0), χ = 1 if z ∈ P_x and 0 otherwise. By (#), C_z∘π_x = χ·C_z on W′ (both sides vanish if z ∈ N′). So on W′
 (*) u_q∘π_x = χ·u_q + E_z, E_z := χ·Σ_(c ∈ Ch(z)) u_c − Σ_(c ∈ Ch_x(z)) u_c.
If z is simple, E_z = 0 and the claim holds. Otherwise take a second lower point z̃ (with χ̃, E_z̃). The form F := (χ − χ̃)·u_q + E_z − E_z̃ vanishes on W_(N′), so F = Σ_(t ∈ N′) γ_t C_t, and by (T2)(b) γ_t = 0 for t ∉ {z, z̃}. The coefficient of F at a child c of z is χ − [c ∈ Ch_x(z)], and it equals γ_z for every c ∈ Ch(z). If γ_z = 0 (as when z ∉ N′): [c ∈ Ch_x(z)] = χ for all c, E_z = 0, u_q∘π_x = χ·u_q. If γ_z ≠ 0: z ∈ N′, χ = 0, Ch_x(z) = Ch(z), and (*) gives u_q∘π_x = −Σ_(Ch(z)) u_c = u_q on W′ (C_z = 0 there). This proves the claim. As Σ_x π_x is the identity and u_q does not vanish on W′ ((T3)), exactly one x =: x(q) has u_q∘π_x = u_q: π_x keeps the coordinates q with x(q) = x and kills the others.

*Step 4.* (i) Let z ∈ O′, z ≠ y_0, z ∈ P_(x_z). For x ≠ x_z the form Σ over the lines c through z with x(c) = x of u_c is C_z∘π_x, which vanishes on W′ by (#); by (T2)(a) and z ∉ N′ it is the zero form: every line through z has x(c) = x_z. (ii) Let z ∈ N′. For every x the same form vanishes on W′, so by (T2)(a) it is a multiple of C_z: the lines through z with x(c) = x are none or all. So all lines through z have one x(c). (iii) Let x ∉ X_0. Some r ∈ Ŵ_x has r(y_0) ≠ 0, and r = π_x r has u_c(r) = 0 unless x(c) = x: some line through y_0 has x(c) = x.

*Step 5.* Put T := (Z_p × {y_0}) ∪ ∪_q ({x(q)} × ℓ′_q). It is connected: a line ℓ′_q through y_0 meets the p-line; any other line is joined to y_0 in T′ by a chain of lines, consecutive ones meeting in points other than y_0, and by (i), (ii) they have the same x(·). O ⊆ T: (x, y_0) is on the p-line; for (x, z) ∈ O with z ≠ y_0, z ∈ P_x lies on some ℓ′_q and x = x(q) by (i). T ∖ O consists of multiple points: for (x, y_0) ∉ O this is (iii); a point (x(q), z), z ∈ ℓ′_q ∖ {y_0}, with z ∈ O′ is in O by (i), so if it is not in O then z ∈ N′, and by (ii) all lines of T′ through z lie in the slice x(q): a multiple point of T. ∎

### 2.3 Proof of Theorem 2

Let s_y be the signed sum and n_y the number of elements at the place y, O the occupied places other than 0, O* = O ∪ {0}, κ = s + v·δ_0, E the event that v_g is new at g. On E, κ ∈ K_g ∩ Q^(O*) and w_p(κ) ≠ 0 for every p (first text, Lemma N). So if E is not empty, A(O*) = S, and P(E) ≤ P(v_g exists) ≤ 2^(−(rk(O*) − 1)) (the count in the proof of Lemma C, one cell). **(i)** If rk(O*) − 1 > Σ(p − 2), this is at most (1/2)·∏f_p. Otherwise, by Theorem 1, O* = T ∖ N.

**(ii)** On E, κ = a_u with u ∈ W_N and u_p ≠ 0 (w_p(κ) = u_p θ^(t_p)). a_u takes integer values on T (s_y on O, 0 on N, s_0 + v at 0; v is a rational algebraic integer), so every u_p is an integer: take the lines off one at a time, each time a line that meets the rest in at most one point; it has a point on no other remaining line, where u_p is a_u minus coefficients already known. Summing all entries: v + (sum of the signs) = Σ_p u_p·p, that is v_g = v_1 + Σ_p u_p·p. For z ∈ T ∖ {0}: C_z(u) ≡ n_z (mod 2) (n_z = 0 on N). These congruences fix u modulo 2: if δ ∈ F_2^S, δ ≠ 0, had C_z(δ) = 0 for all z ≠ 0, take among the lines with δ_p = 1 one that meets the others in at most one point; it has p − 1 ≥ 2 points on no other such line, one of them is not 0, and there C_z(δ) = 1. So D fixes the parities ε_p of the u_p, and v_g − r ≡ Σu_p·p ≡ Σu_p ≡ n − #{p : ε_p = 0}. If every ε_p = 1, v_g ≡ r + n on E.

**(iii)** Let ε_(p_0) = 0 and ℓ := ℓ_(p_0). The signs at different places are independent, so
 P(E) ≤ Π := Σ over the u ∈ W_N with all u_p ≠ 0 and u_(p_0) even of ∏_(y ∈ O) P_(n_y)(C_y(u)).
Root Γ(T) at the line ℓ. For a line m ≠ ℓ its upper point is the one towards ℓ; its other points are its lower points (for ℓ all points are lower); the children at a multiple lower point z are the other lines through z. Define for a line m and t ≠ 0, and for a multiple lower point z with children m_1, …, m_j and any c,
 h_m(t) := ∏ over the simple lower points z ≠ 0 of m of P_(n_z)(t) · ∏ over the multiple lower points z of m of g_z(t),
 g_z(c) := Σ over t_1, …, t_j ≠ 0 of [z]·∏_i h_(m_i)(t_i), [z] := P_(n_z)(c + Σt_i) if z ∈ O; := 1 if c + Σt_i = 0 and 0 otherwise, if z ∈ N; := 1 if z = 0.
(All sums are finite: P_n(t) = 0 unless t is an integer with |t| ≤ n, and every line has a lower point other than 0.) Then Π = Σ over the even c ≠ 0 of h_ℓ(c). By the symmetry of P_n, h_m(−t) = h_m(t) and g_z(−c) = g_z(c). Weights: H_m := 2^(−φ(m))·∏ over the multiple lower points z of m of G_z, φ(m) the number of simple lower points other than 0; G_z := (1/2)·∏_i (2H_(m_i)) for z ≠ 0 and G_0 := ∏_i (2H_(m_i)). Each line brings a factor 2 into 2H_ℓ and each point of T other than 0 a factor 1/2: **2H_ℓ = 2^(n − (#T − 1)) = ∏f_p.**

*Generic bounds* (induction on the height): (G1) h_m(t) ≤ H_m; (G2) Σ_t h_m(t) ≤ 2H_m; (G3) g_z(c) ≤ G_z; (G4) Σ_c g_z(c) ≤ 2G_z if z ≠ 0. (G3): for z ∈ O bound [z] by 1/2 and use (G2) for the children; for z ∈ N, t_1 is determined by the others: at most H_(m_1)·∏_(i ≥ 2) 2H_(m_i); for z = 0, (G2). (G4): Σ_c [z] = 1 for z ∈ O and for z ∈ N. (G1): each simple factor is at most 1/2, and (G3). (G2): m has at least p − 1 ≥ 4 lower points and at most one of them is 0; sum the factor of one lower point z_1 ≠ 0 over t (Σ_t P_(n_(z_1))(t) = 1, or (G4)) and bound the others by 1/2 and by (G3).

*Three elementary facts.* (s3) P_n(c) ≤ 1/4 for even n ≥ 2 and c ≠ 0 (second text, §6). (s4) P_n(a) + P_n(b) ≤ 1/2 if a, b ≠ 0 and a ≠ ±b (the four values ±a, ±b are different). (s5) P_n(0) + P_n(b) ≤ 1/2 if |b| ≥ 4: for n = 2 it is 1/2 + 0, for n = 4 it is 3/8 + 1/16, for even n ≥ 6 P_n(0) ≤ 5/16 and P_n(4) ≤ (1 − P_n(0))/4 (because P_n(0) + 2P_n(2) + 2P_n(4) ≤ 1 and P_n(2) ≥ P_n(4)), together at most 1/4 + 15/64; for odd n, P_n(0) = 0 and P_n(b) ≤ 1/2 (it is 0 when b is even, and (s5) is used below only with b = ±2c, which is even).

*(L1) If z ∈ O is a multiple lower point and c ≠ 0 is an even integer, then g_z(c) ≤ (1/2)·G_z.* Let ρ(w) := Σ over t_1 + … + t_j = w of ∏ h_(m_i)(t_i)/(2H_(m_i)): symmetric, of total mass at most 1 by (G2). Then g_z(c)/∏(2H_(m_i)) = Σ_w ρ(w)·P_(n_z)(c + w) = ρ(0)·P_(n_z)(c) + Σ_(w > 0) ρ(w)·(P_(n_z)(c + w) + P_(n_z)(c − w)) ≤ ρ(0)/4 + (1/2)·Σ_(w > 0) ρ(w) ≤ 1/4: the first term by (s3) (it is 0 for odd n_z), the others by (s4), or by (s5) when c + w or c − w is 0 (the other is then ±2c, |2c| ≥ 4). And G_z = (1/2)·∏(2H_(m_i)).

*(L2) If z ∈ N is a multiple lower point with j ≥ 2 children and c ≠ 0, then g_z(c) ≤ (3/4)·G_z.* With μ_i := h_(m_i)/(2H_(m_i)) (symmetric, μ_i(0) = 0, every value ≤ 1/2 by (G1), mass ≤ 1 by (G2)) and μ′ the convolution of μ_2, …, μ_j (symmetric, mass ≤ 1, μ′(0) ≤ 1/2): g_z(c)/∏(2H_(m_i)) = Σ_(t > 0) μ_1(t)·(μ′(−c − t) + μ′(−c + t)). For t ≠ |c| the two arguments are nonzero, different and not opposite, so the bracket is at most 1/2; for t = |c| it is μ′(0) + μ′(±2c) ≤ (1 + μ′(0))/2 ≤ 3/4. So the sum is at most (1/2)·(1/2) + μ_1(|c|)·(1/4) ≤ 3/8.

Call a multiple lower point z **clean** if z ≠ 0 and no line below z (its children and their descendants) contains the place 0.
*(L) If z is clean and c ≠ 0 is even, then g_z(c) ≤ (3/4)·G_z. (H) If m ≠ ℓ is a line below a clean point and t ≠ 0 is even, then h_m(t) ≤ (3/4)·H_m.* By induction on the height, together. (H): m has at least 4 lower points, none is 0. If one is simple, it is occupied and its factor is at most 1/4 by (s3): a gain of 1/2. Otherwise all are clean multiple points and (L) gives (3/4)^4. (L): for z ∈ O, (L1); for z ∈ N with j ≥ 2, (L2); for z ∈ N with one child m_1, g_z(c) = h_(m_1)(−c) ≤ (3/4)·H_(m_1) = (3/4)·G_z by (H).

*The root.* (a) ℓ has a simple point z_1 ≠ 0. Then P_(n_(z_1))(c) ≤ 1/4 for even c ≠ 0 by (s3); ℓ has another point z_2 ≠ 0 (three points on ℓ are enough for this; p ≥ 5 is not needed in case (a)); sum the factor of z_2 over c and bound the rest by (G1), (G3): Π ≤ (1/2)·2H_ℓ. (b) ℓ has no simple point other than 0. If 0 is a simple point of ℓ, the other p_0 − 1 ≥ 4 points are clean multiple points. If not, all p_0 ≥ 5 points are multiple, and 0 lies at or below exactly one of them: at least 4 are clean. Sum the factor of one clean point over c ((G4)), use (L) for three others and (G3) for the rest: Π ≤ (3/4)³·2H_ℓ = (27/64)·∏f_p. In both cases P(E) ≤ (1/2)·∏f_p. (By the referee's reading, with which I agree, p ≥ 5 enters the proof in case (b) only: four clean points for (3/4)³ ≤ 1/2; case (a), (G2) and (H) need fewer points than the p − 1 ≥ 4 that they cite.)

Finally: the event {v_g new at g, v_g ≢ r + n} is empty in case (ii) with all ε_p = 1, and is contained in E otherwise. ∎

### 2.4 Proof of Corollaries 3 and 4

*Corollary 3.* If k(e) ≥ 2, Lemma C gives A_e, B_e ≤ Π_e/2. If k(e) = 1, every element of D° is ≡ 0 modulo g_1 := e/rad(e), D° = g_1·D′, and (as in the proof of the text's Corollary Y) the values of D° at e and at the e/p are the values of D′ at rad(e) and at the rad(e)/p, which depend on D′ mod rad(e) only, a decoration of r elements: A_e is the probability of Theorem 2 for it when n is even. For D* (r − 1 elements on Z_(L″), e | L″; by fact (β) of Proposition S, k(e) is the same for B* and B°): B_e = P(v_e(D*) new at e, v_e ≡ r − 1), and for odd n, "v ≡ r − 1" is "v ≢ (r − 1) + n": Theorem 2. Lastly A_e·B_e = 0 (Lemma X), so A_e + B_e/2 ≤ max(A_e, B_e/2) ≤ Π_e/2 for even n (B_e ≤ Π_e by Lemma C).

*Corollary 4.* From the proof of Road A's Theorem B: K_other(D) ≤ 1/2 + Σ_(p ∈ 𝒫) part_p + Σ_(p ∈ R) Ω_p + Σ over the composite e whose pattern has all ranks 1 of (A_e + B_e/2); these e have different patterns, one for each T ⊆ 𝒫 with two primes or more at most; part_p + Ω_p ≤ (137/240 + 0.0214862)·f_p ≤ (3/4)·f_p for p ∈ R, and part_p ≤ f_p, ≤ (3/4)·f_p without the single structure (Theorem A; a prime of R has not the single structure). With Corollary 3 each T costs ∏f_p for #T odd and half of it for #T even: the bound is NC(𝒫) − (1/4)·Σ f_p over the p ∈ 𝒫 without the single structure. NC(Q ∪ {q}) − NC(Q) = f_q·(3X_Q + Y_Q)/4 ≥ f_q (X_Q, Y_Q the two products; 3X + Y ≥ 4 + 2·Σf_p), so NC(𝒫) < NC_∞ − f_p for p ∉ 𝒫 (strictly, because 𝒫 is finite). The number: `nums.out`. The other shapes: below 0.656564 by the text's Theorem 2. ∎

### 2.5 Proof of Theorem 5

Let v_g be new at g at some signing; κ = s + v·δ_0 ∈ K_g with w_p(κ) ≠ 0 for every p (Lemma N). Fix p. For x ≠ 0 in Z_p the slice x holds exactly one element, of sign ε_x, at a place (x, y_x), and not the place 0; so σ_x(κ) = ε_x·θ^(y_x). By (1.3) these are equal for all x ≠ 0 (p − 1 ≥ 2 of them): θ^(y_x − y_x′) = ±1, so (odd order) y_x = y_x′ =: y(p) and ε_x = ε_x′ =: e_p. So p is flat and its p − 1 singles lie on the p-line ℓ_p through them. Let q ≠ p. The q − 1 ≥ 2 singles of q lie on ℓ_q, so they have one p-coordinate; if it were not 0, two elements would lie in one nonzero class modulo p. So ℓ_q lies in {x_p = 0}, for all p ≠ q: ℓ_q is the q-axis through 0, the singles of q are ≡ 0 modulo g/q. So no element is ≢ 0 modulo two primes; this proves the first sentence. In the other case all elements that are not singles are ≡ 0 (mod g), the singles of p sit on the p-axis, and κ = Σ_p e_p·1_(ℓ_p) + c·δ_0; then c·δ_0 ∈ K_g, c = 0, and summing the entries: v_g + (sum of signs) = Σ e_p·p, v_g = v_1 + Σ_p e_p·p. Conversely, if every element is ≢ 0 modulo at most one prime and every p is flat, then s + (Σe_p − s_0)·δ_0 = Σ e_p 1_(ℓ_p) ∈ K_g, so v_g = v_1 + Σ_(p | g) e_p p exists; the same for g/p (the singles of p go to the place 0) gives v_(g/p) = v_1 + Σ_(q ≠ p) e_q q ≠ v_g, and if v_(g/p) does not exist it is not v_g either: new. The flat events are independent with probabilities f_p; v_g − r ≡ Σe_p p ≡ n. ∎

### 2.6 Proof of Corollary 6

(a) Let a value of D° be new at e, all primes of e in S, p | e, i = v_p(e). If i ≤ j_p, every element is ≡ 0 (mod p^i) and for ζ of order e or e/p the power ζ^(p^i) has order e/p^i; so Q_ε takes the same values at the orders e and e/p, and v_e = v_(e/p): not new. If i ≥ j_p + 2, no value exists (Road A's Lemma 1). So e = e_T. Then k(e_T) = 1, D° = g_1·D′ with g_1 = ∏_(p ∈ T) p^(j_p), and D′ mod rad(e_T) has exactly one element in each nonzero class modulo each p ∈ T (multiplication by a unit permutes the nonzero classes), the singles being the elements of Σ_p. By Theorem 5 a new value needs that no element is in two of the Σ_p, p ∈ T. For D* on Z_(L″): if b_1 or b_2 is in Σ_p, then b_1 ≢ b_2 (mod p^(j_p+1)) (they are in different classes, or exactly one of them is ≡ 0), so p^(j_p+1) ∤ L″, every element of D* is ≡ 0 modulo the full power of p in L″, and by the first argument no value of D* is new at a divisor containing p. If b_1, b_2 ∉ Σ_p, then p^(j_p+1) | L″ and D* has the single structure at p with the same singles and the same signs (ε* = ε on D_0 ⊇ Σ_p). (b) Theorem 5 for D′ and for (D*)′; the parities: v_(e_T)(D°) − r ≡ #T, v_(e_T)(D*) − (r − 1) ≡ #T. (c) By Lemma T the values of D at the divisors d composed of 3 and S are the values of D° at the d prime to 3 and, when ε_1 = ε_2, of D* at the d/3 for 3 ∥ d. A value met at such a divisor is v_1 or new at a smaller one, so by (a), (b) it is v_1(D°) + Σ_T e_p p or v_1(D*) + Σ_T e_p p with T flat; and v_1(D*) = −(σ(D_0) − ε_1) = v_1(D) + 3ε_1 when ε_1 = ε_2. (d) By (b) the event is: all primes of T ∪ T′ flat, and Σ_T e_p p = Σ_(T′) e_p p; the flat events and signs are independent when the sets Σ_p are disjoint. ∎

### 2.7 Proof of Proposition 7, Lemma 8 and Theorem 9

*Proposition 7.* Fix a signing. A value of the other parity of D is met at a divisor composed of 3 and S ("an S-value"), or it is not. By (6)(c) the S-values lie in the family's set for (F̂, e), and under the hypothesis the pairs (F̂, e) have the family's law (the flat events depend on disjoint sets of signs: probability f_p, sign uniform; for 3: ε_1 = ε_2, probability 1/2 = f_3): the expected number of S-values of the other parity is at most K_(S ∪ {3}). A value that is not an S-value is a value of D° of the other parity, or (when ε_1 = ε_2) a value of D* of the parity of r − 1, met at no divisor composed of primes of S; at the least divisor e where it is met it is new, and e has a prime outside S. So
 K_other(D) ≤ K_(S ∪ {3}) + Σ_(p ∈ 𝒫 ∖ S) part_p + Σ over the composite e with a prime outside S of (A_e + B_e/2).
As in 2.4: the e with a positive term have different patterns; those with all ranks 1 cost at most the weight in NC of their set T ⊄ S; the others have a prime of rank ≥ 2, which is in R, and R ∩ S = ∅ (Theorem A); Σ_(p ∈ 𝒫∖S) part_p + Σ_(p ∈ R) Ω_p ≤ Σ_(p ∈ 𝒫∖S) f_p − (1/4)·Σ over those without the single structure. The weights of the T ⊆ 𝒫 with T ⊄ S add up to NC(𝒫) − NC(S). ∎

*Lemma 8.* By Road C's C1 (a), K_Q = (1/2)·Σ_(F ≠ ∅) P_Q(F)·σ(F) for a finite set Q ∋ 3 of odd primes, and in the same way NC(Q ∖ {3}) = (1/2)·Σ_(F ≠ ∅) P_Q(F)·2^(#F) (it is (∏(1 + f_p) − ∏(1 − f_p))/2 over Q). For a prime q above Q the loss Λ(Q) := NC − K grows by
 Λ(Q ∪ {q}) − Λ(Q) = (1/2)·f_q·Σ_(F ⊆ Q) P_Q(F)·(2^(#F) − (σ(F ∪ {q}) − σ(F))).
The bracket is between 0 and 2^(#F), and it is 0 unless two different subsets of F ∪ {q} have equal sums; their symmetric difference then has a vanishing signed sum, so it has an even number ≥ 4 of primes (C1 (e)), and F contains a set A of three primes or more. So the bracket is at most 2^(#F)·Σ over the A ⊆ F with #A ≥ 3 of 1, and E(2^(#F); A ⊆ F) = ∏_(a ∈ A) 2f_a·∏_(p ∈ Q∖A)(1 + f_p) ≤ (7/4)·∏_(a ∈ A) 2f_a (the product over all odd primes is below 1.7495, text §7). With τ := Σ over all sets A of three odd primes or more of ∏_(a ∈ A) 2f_a < 0.01734 (`tau.out`): the increase is at most (7/8)·τ·f_q, and δ(P) = Σ_(q > P) of the increases ≤ (7/8)·τ·(4/3)·f_(P⁺) < 0.0203·f_(P⁺) (the primes above P have Σf_q ≤ (4/3)·f_(P⁺)). ∎

*Theorem 9.* The shape: the text's Theorem 2 (the other shapes are below 0.656564 < c*). By Corollary 4, a prime p ≥ 5 that is not in 𝒫 or has not the single structure costs f_p/4 at least: K_other(D) ≤ NC_∞ − f_p/4, and NC_∞ − c* < 3.4156·10^(−8) < f_p/4 for p ≤ 23. So P ≥ 23. Let S be the primes from 5 to P and q = P⁺; q ∉ 𝒫, or D° has not the single structure at q. If the sets Σ_p (p ∈ S) and {b_1, b_2} were pairwise disjoint, Proposition 7 would give K_other(D) ≤ K_P + NC(𝒫) − NC(S) − [q ∈ 𝒫]·f_q/4 ≤ K_P + NC_∞ − NC(S) − f_q/4 = c* + δ(P) − f_q/4 < c* (if q ∉ 𝒫, NC(𝒫) ≤ NC_∞ − f_q; Lemma 8). So two of them meet. If b_1 or b_2 ∈ Σ_p for a p ≤ 23, then by (6)(a), (b) every T ⊆ S with p ∈ T and #T even has A_(e_T) = B_(e_T) = 0 instead of the weight ∏f/2: K_other(D) ≤ NC_∞ − (1/2)·f_p·Σ_(q ∈ S, q ≠ p) f_q, and this loss is more than the room for every p ≤ 23 (for p = 23 it is 3.784·10^(−8), `tau.out`; for smaller p it is larger). If Σ_p ∩ Σ_q ≠ ∅, no T ⊇ {p, q} is aligned, the pattern {p, q} alone loses (1/2)·f_p f_q, and (1/2)·f_p f_q exceeds the room when p + q ≤ 27. The last sentence: a decoration without a shared single among Σ_5, …, Σ_P, {b_1, b_2} has K_other ≤ c* by the argument above (or is of another shape). ∎

*Proposition 10.* By (6)(a), (b), (c) the values of D met at divisors composed of 3 and S lie in { v_1 + Σ_(p ∈ T) e_p p : T ⊆ F̂, T aligned }, and an aligned T does not contain both p and q. Let V_p, V_q, V_0 be the sets of the sums over the odd-sized T ⊆ F̂ without q, without p, without both. The values of the other parity in question lie in V_p ∪ V_q, and #(V_p ∪ V_q) ≤ #V_p + #V_q − #V_0 because V_0 ⊆ V_p ∩ V_q. On Q ∖ {q} no two of the sets Σ meet, so the flat primes and signs there have the family's law and E #V_p = K_(Q∖{q}); likewise E #V_q = K_(Q∖{p}), E #V_0 = K_(Q∖{p,q}). The rest of the proof of Proposition 7 is unchanged. The last sentence: with exactly one shared pair and P ∈ {23, 29, 31, 37}, K_other(D) ≤ K_P − Δ_pq + NC_∞ − NC(S) − f_(P⁺)/4 = c* + δ(P) − f_(P⁺)/4 − Δ_pq < c*. I computed Δ_pq(Q) for these four sets Q only. ∎

*Proposition 11.* Let 𝒫 ⊆ {5, 11, 13} be the primes of L′. As in 2.4, with the true terms: K_other(D) ≤ 1/2 + Σ_(p ∈ 𝒫)(part_p + [p ∈ R]·Ω_p) + Σ over the T ⊆ 𝒫 with two primes or more of (A_(e_T) + B_(e_T)/2), where part_p + [p ∈ R]·Ω_p ≤ f_p, and ≤ (3/4)·f_p without the single structure, and each T costs at most its weight in NC. Numbers (`z2145.out`): the family's value is K = 21058579/33554432 = NC({5, 11, 13}) − 2^(−25), and NC of every proper subset of {5, 11, 13} is below K. (a) If 𝒫 ≠ {5, 11, 13}: K_other(D) ≤ NC(𝒫) < K. If D° has not the single structure at some p ∈ 𝒫 = {5, 11, 13}: K_other(D) ≤ NC − f_13/4 = NC − 2^(−13). (b) If D° has the single structure at 5, 11, 13 and the sets Σ_5, Σ_11, Σ_13, {b_1, b_2} are pairwise disjoint: Proposition 7 with S = 𝒫 gives K_other(D) ≤ K_(S ∪ {3}) = K. (c) If two of them meet: if Σ_p ∩ Σ_q ≠ ∅, then by (6)(a) A_(e_T) = B_(e_T) = 0 for T = {p, q}, whose weight is f_p·f_q/2 ≥ f_11·f_13/2 = 2^(−21); if b_1 or b_2 ∈ Σ_p, then for T = {p, q} (q another of the three primes) B_(e_T) = 0 by (6)(a) and A_(e_T) = 0 by (6)(b) (an even T), the same loss at least. So K_other(D) ≤ NC − 2^(−21) < K. ∎

## 3. Tests (programs of mine, from the definitions; exact; the output lines word for word)

Everything is computed from the definitions with code of my own (`tl.py`): x^y modulo the cyclotomic polynomial Φ_d in exact integers; v_d exists iff the signed mask is an integer modulo Φ_d; "new at g" as v_g ≠ v_(g/p) for every p. Signings are counted exactly by matching the two halves of the signs through a random integer functional and then VERIFYING every candidate exactly (so nothing is lost and nothing false is counted); the self-check compares this with a plain listing. Ranks are exact (Gram matrix in integers, elimination in fractions, every relation verified against the table). Each run is one capped one-thread process; at most three ran at a time. **No failure in any run.**

**The library's self-check** (`tl.py`): the known shares, and the two-halves count against the plain listing.

```
$ tl.out
Z_15 [1,2,3,7,9,11]: (6, 0, 2, 2) (6, 0, 2, 2)
Z_35 Road B equality: (13, 0, 4, 4) (13, 0, 4, 4)
Z_35 family: (10, 4, 0, 4) (10, 4, 0, 4) 2^10/256 = 4
count_new agrees with the plain listing on 300 random decorations: True
```

**Theorem 1 and Lemma R** (`t_class.py`: for each set O it computes rk_g(O), the relations, A(O), and whether O is a tree of lines minus multiple points (the recogniser finds the lines from the common values of a generic relation and checks every clause of the definition and the dimension of the relation space). It fails a set if rk < 1 + Σ_(A(O))(p − 2), if A(O) = S with the least rank and O is not such a tree, or if O is such a tree without the least rank. On Z_15 it covers all subsets of 5 to 8 points only, not all sizes; that the equality sets have 6 or 7 points is not established by this run (it is true by the referee's run over all sizes, by its report), and the third line of `t_class_exh15.out` ("expected number …") is a fixed print of the program, not a check. "The recogniser finds the lines from a relation; it is sound when it says "tree". The "if" direction is never asserted by the program, only shown by the counts by kind." On Z_105, Z_385, Z_1155 the sets are RANDOM draws of the kinds: trees, trees minus multiple points, trees plus a point, trees minus a simple point, lines apart, a direction repeated, an extra line, supports of random combinations of n to n + 2 lines with coefficients ±1, ±2, two-block sets with lines.) "Equality … by kind" shows that sets of other kinds that happen to have the least rank were recognised as trees too.

```
$ t_class_exh15.out
Z_15, every subset of the sizes [5, 6, 7, 8]: 20878 sets; A(O) = all primes in 930; equality in Lemma R (with A(O) = all primes) in 30, by size {5: 0, 6: 15, 7: 15, 8: 0}; failures 0
  rank excess over the least rank among the sets with A(O) = all primes that are not equality sets: {1: 330, 2: 570}
  expected number of trees minus multiple points: crosses with centre: 15, without: 15
$ t_class_105.out
Z_105 (primes [3, 5, 7]), seed 11: 29852 sets by kind {'apart': 2305, 'block': 2228, 'combo': 4661, 'combo3': 2320, 'extra-line': 2237, 'tree': 4536, 'tree+pt': 2326, 'tree-N': 4682, 'tree-simple': 2257, 'twodir': 2300}
  A(O) = all primes in 20675; equality in Lemma R in 12464, by kind {'apart': 288, 'block': 545, 'combo': 908, 'combo3': 538, 'extra-line': 645, 'tree': 4536, 'tree+pt': 322, 'tree-N': 4682}; failures 0
  rank excess among the other sets with A(O) = all primes: {1: 4193, 2: 1367, 3: 1083, 4: 300, 5: 896, 6: 312, 7: 28, 8: 16, 10: 16}
$ t_class_385.out
Z_385 (primes [5, 7, 11]), seed 12: 22979 sets by kind {'apart': 1766, 'block': 1786, 'combo': 3522, 'combo3': 1712, 'extra-line': 1783, 'tree': 3574, 'tree+pt': 1749, 'tree-N': 3582, 'tree-simple': 1783, 'twodir': 1722}
  A(O) = all primes in 15951; equality in Lemma R in 9269, by kind {'apart': 95, 'block': 438, 'combo': 649, 'combo3': 386, 'extra-line': 451, 'tree': 3574, 'tree+pt': 94, 'tree-N': 3582}; failures 0
  rank excess among the other sets with A(O) = all primes: {1: 2236, 2: 1104, 3: 905, 4: 79, 5: 851, 6: 246, 7: 6, 8: 35, 9: 739, 10: 240, 11: 13, 12: 186, 13: 18, 14: 19, 18: 5}
$ t_class_1155.out
Z_1155 (primes [3, 5, 7, 11]), seed 13: 8249 sets by kind {'apart': 647, 'block': 623, 'combo': 1295, 'combo3': 648, 'extra-line': 686, 'tree': 1206, 'tree+pt': 637, 'tree-N': 1217, 'tree-simple': 629, 'twodir': 661}
  A(O) = all primes in 5363; equality in Lemma R in 2910, by kind {'block': 164, 'combo': 103, 'combo3': 64, 'extra-line': 134, 'tree': 1206, 'tree+pt': 20, 'tree-N': 1217, 'twodir': 2}; failures 0
  rank excess among the other sets with A(O) = all primes: {1: 857, 2: 182, 3: 737, 4: 68, 5: 215, 6: 68, 7: 1, 8: 36, 9: 186, 10: 64, 11: 2, 12: 31, 14: 4, 18: 2}
```

**Theorem 2, Lemma C and the tree formula, by counts over all signings** (`t_par.py`: decorations whose places are a random tree (random shape: random, cross, a line carrying the others, a path), with a random place 0, multiplicities 1 to 3 by line, multiple points empty or occupied ("tree"); the same with multiplicities designed from a coefficient vector u with entries ±1, ±2, 3 and with cancellations ("designed"); each of these with one or two extra elements ("+") or one element removed ("-"); lines with a direction repeated ("lines"). For each: the exact numbers of signings with v_g new at g, by parity; checks P(new) ≤ ∏f_p, P(new, v ≢ r + n) ≤ (1/2)·∏f_p, and, when the places are a tree minus multiple points, that the tree formula of 2.3 (in fractions) gives exactly the two counted shares. Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too in these runs (on Z_105 it is attained, `recount.out`; on Z_1155 nothing beyond these runs was counted). All decorations are RANDOM draws of the kinds named. The program SKIPS every draw with more than 40 elements and every draw with more than 200000 candidates (pairs of half-signings that agree in the test functional): the line "skipped (too many candidates)" counts the latter. These are the decorations with the most signings carrying a value at g (many repeated elements, many places whose sums can vanish together), so that kind is not tested here. And `t_par.py` and `t_dp.py` test only the two final bounds, P(new) ≤ ∏f_p and P(new, v ≢ r + n) ≤ (1/2)·∏f_p (`t_par.py` also the tree formula against the counts); they never test claim (i) as such, nor claim (iii) as such (P(new) ≤ ∏f_p/2 when an even number, not 0, of the u_p are even).)

```
$ t_par_35.out
Z_35 (primes [5, 7], n = 2), seed 26: 9992 decorations of at most 40 elements, by kind {'designed': 2897, 'designed+': 1028, 'designed-': 1034, 'lines': 948, 'tree': 2019, 'tree+': 1035, 'tree-': 1031}; skipped (too many candidates) 174
  a new value at g possible in 4135, of the parity v ≢ r + n in 1043; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 507); largest P(new at g, v ≢ r + n) = 3/32 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 4916 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (lines) [0, 21, 7, 28, 14, 0, 15, 30, 10, 25, 5, 20, 30, 16, 2, 23, 9]
$ t_par_385.out
Z_385 (primes [5, 7, 11], n = 3), seed 21: 813 decorations of at most 40 elements, by kind {'designed': 215, 'designed+': 75, 'designed-': 97, 'lines': 74, 'tree': 190, 'tree+': 68, 'tree-': 94}; skipped (too many candidates) 41
  a new value at g possible in 265, of the parity v ≢ r + n in 95; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 8); largest P(new at g, v ≢ r + n) = 1/16 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 405 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (designed) [0, 0, 231, 231, 77, 77, 88, 313, 138, 348, 173, 383, 208, 243, 68, 278, 103, 363, 308, 308, 308, 253, 198, 143, 154, 154]
$ t_par_455.out
Z_455 (primes [5, 7, 13], n = 3), seed 22: 599 decorations of at most 40 elements, by kind {'designed': 158, 'designed+': 67, 'designed-': 64, 'lines': 57, 'tree': 129, 'tree+': 61, 'tree-': 63}; skipped (too many candidates) 16
  a new value at g possible in 188, of the parity v ≢ r + n in 56; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 6); largest P(new at g, v ≢ r + n) = 1/16 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 287 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (designed) [91, 91, 182, 182, 273, 273, 273, 273, 429, 234, 39, 299, 244, 349, 454, 209, 314, 419, 69, 174, 279, 384, 34, 139, 364, 169, 0, 0]
$ t_par_5005.out
Z_5005 (primes [5, 7, 11, 13], n = 4), seed 23: 2158 decorations of at most 40 elements, by kind {'designed': 592, 'designed+': 140, 'designed-': 203, 'lines': 285, 'tree': 468, 'tree+': 190, 'tree-': 280}; skipped (too many candidates) 4
  a new value at g possible in 678, of the parity v ≢ r + n in 75; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 7); largest P(new at g, v ≢ r + n) = 1/16 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 1060 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (tree) [0, 3471, 1911, 3276, 4641, 1001, 1001, 2926, 4851, 1771, 3696, 616, 2541, 4466, 1386, 3311, 231, 2156, 4081, 2366, 3731, 91, 1456, 2821, 546, 4901, 611, 1326, 2041, 2756, 2002, 2002, 3003, 3003, 4004, 4004]
$ t_par_105.out
Z_105 (primes [3, 5, 7], n = 3), seed 25: 4950 decorations of at most 40 elements, by kind {'designed': 1402, 'designed+': 460, 'designed-': 469, 'lines': 507, 'tree': 1095, 'tree+': 511, 'tree-': 506}; skipped (too many candidates) 169
  a new value at g possible in 1848, of the parity v ≢ r + n in 690; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 63); largest P(new at g, v ≢ r + n) = 17/64 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 2497 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (designed) [49, 70, 70, 70, 91, 7, 28, 50, 65, 80, 95, 5, 20, 35, 35, 35]
$ t_par_1155.out
Z_1155 (primes [3, 5, 7, 11], n = 4), seed 24: 346 decorations of at most 40 elements, by kind {'designed': 94, 'designed+': 27, 'designed-': 38, 'lines': 35, 'tree': 78, 'tree+': 37, 'tree-': 37}; skipped (too many candidates) 14
  a new value at g possible in 108, of the parity v ≢ r + n in 37; failures 0
  largest P(new at g) = 1 prod f (bound 1; equality in 3); largest P(new at g, v ≢ r + n) = 3/16 prod f (bound 1/2; equality in 0)
  the tree formula agrees with the count of signings in all 172 decorations whose places are a tree minus multiple points
  largest wrong-parity share at (tree) [385, 385, 770, 770, 924, 825, 525, 735, 945, 0, 210, 420, 630, 840, 1050, 105, 315, 315, 315, 330, 660, 990, 165, 495, 231, 462, 693]
```

**Theorem 2 (iii) on trees of 4 to 7 lines** (`t_dp.py`: the exact tree formula, primes from 5 to 23; among them trees in which every point of the line of the least prime carries another line ("crowded"), with that line's coefficient even; the formula is the one checked against signings above).

```
$ t_dp.out
seed 31: 79218 trees of 4 to 7 lines, primes from 5 to 23; failures 0
   ('cross', 'not crowded', 'all odd'): 2707
   ('cross', 'not crowded', 'any'): 2588
   ('cross', 'not crowded', 'root even'): 5322
   ('cross', 'not crowded', 'root even cancel'): 2546
   ('crowd', 'crowded', 'all odd'): 3928
   ('crowd', 'crowded', 'any'): 3982
   ('crowd', 'crowded', 'root even'): 8008
   ('crowd', 'crowded', 'root even cancel'): 3916
   ('crowd', 'not crowded', 'all odd'): 4038
   ('crowd', 'not crowded', 'any'): 4015
   ('crowd', 'not crowded', 'root even'): 7882
   ('crowd', 'not crowded', 'root even cancel'): 3918
   ('rand', 'crowded', 'any'): 1
   ('rand', 'not crowded', 'all odd'): 2708
   ('rand', 'not crowded', 'any'): 2522
   ('rand', 'not crowded', 'root even'): 5266
   ('rand', 'not crowded', 'root even cancel'): 2718
   ('two-level', 'crowded', 'all odd'): 1325
   ('two-level', 'crowded', 'any'): 1302
   ('two-level', 'crowded', 'root even'): 2680
   ('two-level', 'crowded', 'root even cancel'): 1226
   ('two-level', 'not crowded', 'all odd'): 1377
   ('two-level', 'not crowded', 'any'): 1317
   ('two-level', 'not crowded', 'root even'): 2583
   ('two-level', 'not crowded', 'root even cancel'): 1343
  largest P(all u ≠ 0, sum of u ≢ n) / prod f among "other": 257/4096 = 0.062744 (bound 1/2); primes [5, 7, 11, 13, 19, 23], shape cross, mode root even, designed u {5: 4, 7: 1, 11: 1, 13: 1, 19: 1, 23: 1}, P(all u ≠ 0)/prod f = 257/4096
  largest P(all u ≠ 0, sum of u ≢ n) / prod f among "crowded root": 1/16 = 0.062500 (bound 1/2); primes [5, 7, 11, 13, 17, 23], shape crowd, mode root even, designed u {5: -2, 7: 1, 11: 1, 13: 1, 17: 1, 23: 1}, P(all u ≠ 0)/prod f = 1/16
```

**The referee's record decorations, recounted after its report** (`recount.py`: a plain listing of ALL signings, in blocks, with the tables of `tl.py`; no matching of halves. The first, the third and the fourth show the share 1/2 with the prime 3, outside Theorem 2; the second is the base text's equality case of Lemma Y; the last three show the share 1/8 for primes from 5 on, far below the bound 1/2 of Theorem 2).

```
$ recount.out
Z_15 [4, 6, 8, 12, 13, 14], r = 6: of 64 signings, 2 have v_g new at g, 2 of them with v_g ≢ r + n (mod 2); P(new) = 1/2 prod f, P(new, v ≢ r + n) = 1/2 prod f
Z_15 [1, 2, 3, 7, 9, 11], r = 6: of 64 signings, 2 have v_g new at g, 2 of them with v_g ≢ r + n (mod 2); P(new) = 1/2 prod f, P(new, v ≢ r + n) = 1/2 prod f
Z_21 [7, 14, 1, 8, 9, 3, 18, 12, 6], r = 9: of 512 signings, 4 have v_g new at g, 4 of them with v_g ≢ r + n (mod 2); P(new) = 1/2 prod f, P(new, v ≢ r + n) = 1/2 prod f
Z_105 [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90], r = 13: of 8192 signings, 8 have v_g new at g, 8 of them with v_g ≢ r + n (mod 2); P(new) = 1/2 prod f, P(new, v ≢ r + n) = 1/2 prod f
Z_35 [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20], r = 13: of 8192 signings, 4 have v_g new at g, 4 of them with v_g ≢ r + n (mod 2); P(new) = 1/8 prod f, P(new, v ≢ r + n) = 1/8 prod f
Z_55 [11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10], r = 17: of 131072 signings, 4 have v_g new at g, 4 of them with v_g ≢ r + n (mod 2); P(new) = 1/8 prod f, P(new, v ≢ r + n) = 1/8 prod f
Z_385 [231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175], r = 23: of 8388608 signings, 8 have v_g new at g, 8 of them with v_g ≢ r + n (mod 2); P(new) = 1/8 prod f, P(new, v ≢ r + n) = 1/8 prod f
```

**The elementary inequalities of 2.3** (`t_ineq.py`).

```
$ t_ineq.out
(s3) P_n(c) <= 1/4, n even <= 200, c != 0: True ; P_n(0) + P_n(4) <= 1/2, n even <= 400: True ; P_n(a) + P_n(b) <= 1/2 for a, b != 0, a != +-b, n <= 60: True
(L1) on 20000 random cases: largest value 1/4 (bound 1/4); (L2) on 480000 random cases: largest value 243/800 (bound 3/8)
```

**Theorem 5** (`t_struct.py`: RANDOM DRAWS, with repetition, of decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0. The numbers in the output lines are numbers of draws, not of different decorations: by the referee's report the 78111 draws on Z_15 are draws from 21 different decorations (63 with the zeros). With all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs. On Z_385 the family has 20 elements, so no listed decoration there has a new value ("0 new values checked"): on Z_385 the identity v_g = v_1 + Σ e_p·p was NOT tested by me, only the shares P(new) by the two-halves count).

```
$ t_struct_15.out
Z_15, seed 43: 78111 decorations with one element in each nonzero class modulo each of [3, 5] (by kind {'family': 31224, 'mixed': 15421, 'off-axis': 15876, 'shared': 15590}), 42021 of them the family (with 0 to 2 elements 0); signings listed for 78111 of them
  a new value at g in 42021 (exactly the family ones: True), each with P(new) = prod f; 393068 new values checked to be v_1 + sum e_p p with every prime flat; none of the parity v ≢ r + n; failures 0
$ t_struct_35.out
Z_35, seed 44: 19112 decorations with one element in each nonzero class modulo each of [5, 7] (by kind {'family': 7635, 'mixed': 3839, 'off-axis': 3811, 'shared': 3827}), 9069 of them the family (with 0 to 2 elements 0); signings listed for 19112 of them
  a new value at g in 9069 (exactly the family ones: True), each with P(new) = prod f; 84416 new values checked to be v_1 + sum e_p p with every prime flat; none of the parity v ≢ r + n; failures 0
$ t_struct_105.out
Z_105, seed 41: 10811 decorations with one element in each nonzero class modulo each of [3, 5, 7] (by kind {'family': 4279, 'mixed': 2205, 'off-axis': 2135, 'shared': 2192}), 4527 of them the family (with 0 to 2 elements 0); signings listed for 10811 of them
  a new value at g in 4527 (exactly the family ones: True), each with P(new) = prod f; 83832 new values checked to be v_1 + sum e_p p with every prime flat; none of the parity v ≢ r + n; failures 0
$ t_struct_385.out
Z_385, seed 42: 1612 decorations with one element in each nonzero class modulo each of [5, 7, 11] (by kind {'family': 636, 'mixed': 321, 'off-axis': 331, 'shared': 324}), 646 of them the family (with 0 to 2 elements 0); signings listed for 587 of them
  a new value at g in 646 (exactly the family ones: True), each with P(new) = prod f; 0 new values checked to be v_1 + sum e_p p with every prime flat; none of the parity v ≢ r + n; failures 0
```

**Evidence on shared singles (no theorem)** (`t_share.py`: K_other by listing all signings and all divisors, for decorations with one element in each nonzero class modulo each prime of g and at least one element that is not 0 modulo two primes).

```
$ t_share_105.out
Z_105: the family (12 elements) has K_other = 337/512 = 0.658203 (by listing signings)
  seed 51: 33735 decorations with one element in each nonzero class modulo each prime and at least one shared single; above the family: 0
   a single shared with the prime 3: 30218 decorations, largest K_other = 21/32 = 0.656250 at [43, 32, 66, 54, 30, 90, 0]
   shared among the primes from 5 on only: 3517 decorations, largest K_other = 21/32 = 0.656250 at [70, 35, 21, 72, 63, 84, 15, 45, 60, 75, 90]
$ t_share_165.out
Z_165: the family (16 elements) has K_other = 5137/8192 = 0.627075 (by listing signings)
  seed 52: 1943 decorations with one element in each nonzero class modulo each prime and at least one shared single; above the family: 0
   a single shared with the prime 3: 1748 decorations, largest K_other = 321/512 = 0.626953 at [139, 41, 27, 78, 90, 135, 15, 105, 75, 120]
   shared among the primes from 5 on only: 195 decorations, largest K_other = 321/512 = 0.626953 at [55, 110, 126, 132, 33, 99, 45, 90, 135, 15, 105, 150, 30, 75, 120]
$ t_share_385.out
Z_385: the family (20 elements) has K_other = 20737/131072 = 0.158211 (by listing signings)
  seed 53: 75 decorations with one element in each nonzero class modulo each prime and at least one shared single; above the family: 0
   shared among the primes from 5 on only: 75 decorations, largest K_other = 81/512 = 0.158203 at [26, 287, 333, 149, 260, 115, 195, 35, 350, 175, 0]
```

**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs). After the referee's report `tau.py` and `delta.py` print every bound rounded against the claim (upper bounds up, lower bounds down, through `rnd.py`) and nothing through floats, and were run again; their lines below are the new ones. The lines as returned, of which four had a "<" or an upper end that was rounded to nearest, and whose K_P were printed through floats (wrong in the last digits from P = 19 on), are kept in `tau.as-returned.out` and `delta.as-returned.out`. The proofs use only 0.01734, 0.0203 and 3.4156·10^(−8), which hold.

```
$ nums.out
primes 5 .. 73 ( 19 primes ); tail T < 1.4117215787571672e-22
NC = (3 X - Y)/4 = 1/2 + sum over odd sets of prod f + (1/2) sum over even nonempty sets of prod f
  0.660887295135456590301484 <= NC_inf <= 0.660887295135456590301761
  SQ (Road A, Road C: U_inf) between 0.660887297185736425620554 and 0.660887297185736425620906
  SQ - NC (the even sets of four or more primes, half their weight): between 2.050280e-09 and 2.050280e-09
  on the finite set: SQ_P - NC_P = 2.050279835319e-09, (1/2)(sum over even sets of >= 4 primes) = 2.050279835319e-09, equal: True
  c* (Road C, C1 (d), primes up to 73; quoted, not recomputed): [0.660887260980332245939973, 0.660887260980332245940468]
  NC_inf - c* between 3.415512e-08 and 3.415512e-08
  sqrt(2/pi) * NC_inf < 0.5273117693
  NC([5, 7, 11, 13]) = 354788689/536870912 = 0.660845430568
  NC([5, 11, 13]) = 5264645/8388608 = 0.627594590187
  NC([5, 7, 11]) = 86549/131072 = 0.660316467285
$ delta.out
P = 5: K_P by the formula 5/8, by listing flat sets and signs 5/8, equal True
P = 7: K_P by the formula 337/512, by listing flat sets and signs 337/512, equal True
P = 11: K_P by the formula 86549/131072, by listing flat sets and signs 86549/131072, equal True
P = 13: K_P by the formula 354788671/536870912, by listing flat sets and signs 354788671/536870912, equal True
room NC_inf - c*: between 3.415512434436e-08 (rounded down) and 3.415512434437e-08 (rounded up)
  P   K_P (exact, cut off)     NC(<=P) - K_P (loss inside; exact, cut off)   delta(P) = room - loss inside: [lower end rounded down, upper end rounded up]   f_(next prime)/4 (rounded down)   upper end of delta < f/4 (exact comparison)
   3  0.500000000000000000   0      [3.415512e-08, 3.415513e-08]      3.125000e-02      True
   5  0.625000000000000000   0      [3.415512e-08, 3.415513e-08]      7.812500e-03      True
   7  0.658203125000000000   0      [3.415512e-08, 3.415513e-08]      4.882812e-04      True
  11  0.660316467285156250   0      [3.415512e-08, 3.415513e-08]      1.220703e-04      True
  13  0.660845397040247917   3.352761e-08      [6.275116e-10, 6.275117e-10]      7.629394e-06      True
  17  0.660878466951857035   3.366065e-08      [4.944696e-10, 4.944697e-10]      1.907348e-06      True
  19  0.660886734127248992   3.415029e-08      [4.833741e-12, 4.833742e-12]      1.192092e-07      True
  23  0.660887250853886095   3.415512e-08      [2.341842e-15, 2.341843e-15]      1.862645e-09      True
  29  0.660887258927815512   3.415512e-08      [2.153661e-16, 2.153670e-16]      4.656612e-10      True
  31  0.660887260946298193   3.415512e-08      [1.122858e-18, 1.123631e-18]      7.275957e-12      True
  37  0.660887260977836987   3.415512e-08      [7.844498e-20, 7.921699e-20]      4.547473e-13      True
  41  0.660887260979808162   3.415512e-08      [1.606570e-20, 1.683771e-20]      1.136868e-13      True
  43  0.660887260980300955   3.415512e-08      [4.915046e-22, 1.263505e-21]      7.105427e-15      True
  47  0.660887260980331755   3.415512e-08      [-4.794378e-22, 2.925623e-22]      1.110223e-16      True
$ tau.out
tau: the primes up to 73 give more than 0.017336972509 (rounded down); with the tail, tau < 0.017336972510 (rounded up); (7/8) * tau * (4/3) < 0.020227 (rounded up; must be < 1/4)
room NC_inf - c* < 3.4155124345e-08 (rounded up);  f_23/4 = 2^-23 > 1.192092e-07, f_29/4 = 2^-29 > 1.862645e-09 (rounded down)
(1/2) f_23 * (f_5 + ... + f_19) = 20805/549755813888 > 3.784407e-08 (rounded down) ; (1/2) f_p f_q > room iff p + q <= 27
$ supermod.out
Q = odd primes up to 23 (8 primes): Delta_pq(Q) > 0 for all 28 pairs: True; the smallest ratio Delta_pq / (weight of the odd sets containing p and q) is 0.946564, at (p, q) = (17, 19)
Q = odd primes up to 29 (9 primes): Delta_pq(Q) > 0 for all 36 pairs: True; the smallest ratio Delta_pq / (weight of the odd sets containing p and q) is 0.946564, at (p, q) = (17, 19)
Q = odd primes up to 31 (10 primes): Delta_pq(Q) > 0 for all 45 pairs: True; the smallest ratio Delta_pq / (weight of the odd sets containing p and q) is 0.946564, at (p, q) = (17, 19)
Q = odd primes up to 37 (11 primes): Delta_pq(Q) > 0 for all 55 pairs: True; the smallest ratio Delta_pq / (weight of the odd sets containing p and q) is 0.946564, at (p, q) = (17, 19)
$ z2145.out
family on the primes 3, 5, 11, 13: K = 21058579/33554432 = 21058579/33554432; NC({5, 11, 13}) = 5264645/8388608; NC - K = 1/33554432 = 2^-25: True
f_13/4 = 1/8192 = 2^-13: True;  f_11 f_13 / 2 = 1/2097152 = 2^-21: True;  both exceed NC - K: True
  NC([5, 11]) = 5137/8192, below K by 17427/33554432
  NC([5, 13]) = 20497/32768, below K by 69651/33554432
  NC([11, 13]) = 1053697/2097152, below K by 4199427/33554432
  NC([5]) = 5/8, below K by 87059/33554432
  NC([11]) = 257/512, below K by 4215827/33554432
  NC([13]) = 1025/2048, below K by 4264979/33554432
```

**Not tested (by me; what the referee's tests add is in the next paragraph).** Theorem 1 beyond four primes and beyond the kinds of sets listed (on Z_15 every subset of 5 to 8 points; elsewhere random draws). Theorem 2 by counts of signings beyond four primes (Z_5005) and 40 elements; its case of a line without simple points for primes from 5 on (tree formula only). Corollary 3 inside decorations of shape (S11) (it is Theorem 2 through the text's reduction, which I did not test again). Corollary 6, Proposition 7, Theorem 9 and Propositions 10, 11 on decorations with levels above the first: not tested at all (Theorem 5 is, on squarefree moduli; and on Z_105 and Z_165 the runs of `t_share.py` agree with what Corollaries 4 and 6 give for a shared single there, the family's value minus the weight f_p·f_q/2 of the lost pair, 336/512 and 5136/8192: it is attained and not exceeded). Nothing was counted on Z_2145 itself. Lemma 8 beyond the table of `delta.out`. The digits of c* are Road C's.

**What the referee's tests add to the reach of mine (by its report, `../report-referee-t.md`, section 4; its programs and outputs are in `../referee-t/`; I have not rerun them).** In short: Theorem 1 over every subset of Z_15 and of Z_21 by brute force, and over every subset of Z_35, Z_105, Z_385, Z_1155 by a reduction (the chain of Lemma R's proof); Theorem 2's root case (b), which I tested through the tree formula only, by counts on five and on six primes; Theorem 5 on every decoration of its kind on Z_15, Z_21, Z_35, Z_105; and, among 8,260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on eight moduli that are not squarefree: Corollary 4 on all of them, Corollary 6 (a), (b), (c) on the 7,657 with the single structure at some prime, Proposition 7 on the 2,450 with nothing shared, Proposition 10 (its "Proposition 9") on the 2,608 with exactly one sharing pair. Its limits are in its section 5, quoted at the head. In its words (its numbers of statements are those of the text as returned):

> **Theorem 1 and Lemma R.** Ranks are exact: tensor basis with entries 0, ±1, rank modulo 2^61 − 1 under the Hadamard bound. A(O) is taken from ranks, and cross-checked against relations in fractions on all 32767 nonempty subsets of Z_15. The trees minus multiple points are built from the definition alone.
>
> | Modulus | Coverage | Equality sets | Trees minus N |
> |---|---|---|---|
> | Z_15 | every subset (32768), brute force | 30 (sizes 6: 15, 7: 15) | 30, identical |
> | Z_21 | every subset (2097152), brute force | 42 (sizes 8: 21, 9: 21) | 42, identical |
> | Z_35 | every subset, by reduction | 70 | 70, identical |
> | Z_105 | every subset, by reduction (two separate enumerations) | 5250 (sizes 11: 1260, 12: 2625, 13: 1365) | 5250, identical |
> | Z_385 | every subset, by reduction | 31570 | identical |
> | Z_1155 | every subset, by reduction over 14 class representatives | 4576110 | 4576110, every class recognised |
> | Z_1365 | 406 candidate classes | not totalled | every class recognised |
>
> - The reduction is the chain in Lemma R's proof, sliced by the largest prime. Every candidate's rank and A(O) were then computed directly.
> - Lemma R fails for no subset of Z_15 or Z_21.
> - "If" part directly: all 5250 sets on Z_105 (rank 10, A = S, relations of dimension 3 − #N, 10605 basis relations are a_u), and 400 random trees each on Z_1155 and Z_1365.
> - Without the reduction: 23472 sets of 11 to 24 points on Z_105 in 12 kinds.
>
> **Theorem 2.** Counts are by summing over integer masks with binomial weights. This was checked against a plain listing of all signings on 480 mixed decorations and on 421, 131 and 68 cross decorations on Z_15, Z_21 and Z_35; six named decorations were recounted by plain listing.
>
> - Trees minus multiple points (cases (ii), (iii)):
>
> | Modulus | What was run | Decorations | Largest share of ∏f in case (iii) |
> |---|---|---|---|
> | Z_35 | every cross through 0, multiplicities 1..4 | 21140 up to symmetry | 257/4096 |
> | Z_55 | the same, multiplicities 1..3 | 6930 | 1/16 |
> | Z_385 | all 19 shapes and positions of 0 | 21144 | 257/4096 |
> | Z_85085 (five primes) | root case (b), 0 simple on the 5-line | 4096 | 257/4096 |
> | Z_1616615 (six primes) | root case (b), all five points of the 5-line multiple | 8192 | 257/4096 |
>
>   The two large moduli give counts for the root case (b), which the author tested only through the tree formula. On Z_385, 64830 new masks were checked for (ii).
> - Not trees (case (i)): 2500, 1197 and 492 designed decorations on Z_35, Z_55, Z_385. The bound ∏f/2 is attained on Z_35 (4 cases). Two parallel lines joined by a crossing line: 12528, 5248 and 155808 decorations, largest wrong-parity share 1/8.
> - With the prime 3: Z_15 (6300 crosses), Z_21 (20790), Z_33 (2508), Z_105 (28056 trees); parallel lines on Z_15 (11340), Z_21 (15390), Z_105 (91296). The share 1/2 is attained and never exceeded.
> - (s3) for even n ≤ 400, (s4) for n ≤ 120, (s5) for n ≤ 400 and all b ≥ 4, in fractions.
> - My own recount by listing all signings, with a separate evaluator, of the five record decorations of item 3 (one each on Z_15, Z_105, Z_35, Z_55, Z_385): the same shares.
>
> **Theorem 5.** Every decoration of its kind on Z_15 (21), Z_21 (43), Z_35 (1045), Z_105 (58275), and 1195 different random ones on Z_385. Shared ones have no new value at any signing; the family is new exactly at the flat signings with v_g = v_1 + Σe_p·p.
>
> **Corollary 6 (a), (b), (c), Propositions 7 and 9, Corollary 4 on moduli that are not squarefree** (`c6_test.py`; all signings listed). The text says this was "not tested at all". The evaluator reproduces 337/512, 19/32, 5/8 and 21/32 from the texts.
>
> - 8260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on Z_75, Z_315, Z_525, Z_735, Z_825, Z_1575, Z_2625, Z_3675.
> - 7657 of them have the single structure at some prime, with j = 0, 1 or 2; b_1, b_2 are among the singles in part of them.
> - (6)(a), (b): 26985 pairs (decoration, divisor) for D° and 11376 for D*. New exactly at the aligned e_T when flat, with the stated value.
> - (6)(c): 65,064,546 pairs (signing, divisor) with a value, all in the family's set.
> - Proposition 7: 2450 decorations with nothing shared. Equality with the family's value in all 2357 where every prime has the single structure.
> - Proposition 9: 2608 decorations with exactly one sharing pair (pairs with 3 included).
> - Corollary 4's bound: all 8260, equality in 3988. With at most three primes NC = SQ, so this last check is Road A's bound again.


## 4. What is used from the texts, by name and place, and whether I read its proof

- **First text** (`../../kconst/one/result.md`): §1 ((1.1) to (1.3), places, K_g, slices, common values), Lemma N, Lemma R, Lemma C, each with its proof: read line by line (lines 121 to 219 of the file). Theorem 1 is the equality case of ITS Lemma R and follows its proof step by step; Theorem 2 (i) is the count in its proof of Lemma C. The rest of that text I did not read.
- **The text** (`../../kodd/result.final.md`): I read its lines 1 to 584 (head, "What is claimed", §1 to §11's beginning), not its §12 to §14. Used: Lemma T (statement and identity; proof read once), Lemma X through A_e·B_e = 0, the accounting of Proposition S (proof read once), fact (β), the reduction D = g·D′ in the proof of Corollary Y, (s3) (P_n(u) ≤ 1/4; quoted there from the second text), Theorem 2 for the shapes other than (S11) (statement only; not checked), the product ∏(1 + f_p) < 1.7495 of its §7.
- **Road A** (`../../kodd2/a/result.md`): §1 and §2 read once (not its §3 to §8). Used: the definition of the single structure; Lemma 1 (no value two levels down); Theorem A (with the single structure nothing deeper has a value; without it part_p ≤ (3/4)·f_p); from the PROOF of Theorem B its display, the set R, Ω_p ≤ 0.0214862·f_p and 137/240. I did not recompute its numbers. Its §6 I had not read when I wrote this text; after the referee's report I read the last remark of its §6 (credited in §5).
- **Road B** (`../../kodd2/b/result.md`): read whole once. Nothing of it is used in a proof; Lemma Y⁺ is quoted for comparison.
- **Road C** (`../../kodd2/c/result.md`): §1, §1a, 2.1 to 2.5 read once. Used: C1 (a) (the formula; I checked it against a direct listing of flat sets and signs for the primes up to 5, 7, 11, 13: `delta.out`), C1 (b) (monotone), C1 (e) (a vanishing signed sum has an even number, at least four, of primes), and the enclosure of c* of C1 (d) (its digits, quoted in `nums.py`, `delta.py`; not recomputed beyond K_P for P ≤ 47).
- The second and third texts and the text on the limits: not opened. The referees' folders: not opened. The other two instances' folders of this round: not opened.
- Outside facts, from memory: two different roots of unity of odd order are linearly independent over Q; a rational algebraic integer is an integer; the n-th odd prime is at least 2n + 1; Q(η) and Q(θ) are linearly disjoint for coprime orders (inside the first text's (1.3)).

## 5. Whose is what

- **The brief's** (unchecked suggestions of its author): the question; the roles; the target "a pattern with an even number of primes from 5 on, all of rank 1, at half its weight"; the sizes of the two parts of the room; the road (i) to (iv), in particular the structure statement (i) with "some further condition … that is implied in the family", and the expectation in (ii) that primes which share elements lose composite values. Theorem 5 and Corollary 6 say what the further condition is (pairwise disjoint singles: the family's places), Proposition 7 is (ii) to (iv) when nothing is shared, and Proposition 10 is its "check" for one shared pair.
- **The texts'**: Lemma R, its proof and its remark that equality holds for the union of the subgroups (first text); the count of Lemma C; Lemma Y with the structures (I), (II) (the text; for two primes these are the trees) and Lemma Y⁺ (Road B); the accounting and A_e·B_e = 0 (the text); the single structure, Lemma 1, Theorems A, B and the form K_other(D) ≤ SQ(𝒫) − (1/4)·Σf_p (Road A; the last is its referee A2's form); C1, the value "without coincidences" and its digits, and the rigidity C4 on squarefree moduli (Road C; my NC_∞ agrees with its enclosure [0.66088729513545659026, 0.66088729513545659141]). **Theorem 5 and Corollary 6 prove the remark at the end of Road A's §6 (unproved there), which I had not read; the argument is the same in its first step.** What I had and had not read when I proved them: I had read Road A's §1 and §2 and the common brief, which names "the unproved remark at the end of its §6 on how coincidences might be forced" and gives its own structure statement (i); I had not opened Road A's §6, and read the remark only after the referee's report. It says (marked there "NOT proved and NOT tested"), for two primes p, q with the single structure and a value at a divisor e where both sit at their first live level: the p − 1 singles of p have equal signs and are congruent modulo the part of e prime to p, and if their common residue modulo q^(j_q+1) were not 0 they would be p − 1 ≥ 4 elements in a class that holds one. That is the first step of 2.5. So the idea of that step is Road A's, and the remark goes on: "I would expect its values, hence its coincidences, to be the family's". What Theorem 5 and Corollary 6 add is the proof, the converse, the proof of the value v_1 + Σ e_p·p (which the brief's statement (i) gives and the remark expects), and D*.
- **Mine, as far as I can see**: trees of lines, the far-point lemma and Theorem 1; Theorem 2 with its recursion on the tree and the gains (L1), (L2), (L), (H); Corollaries 3, 4; the proofs of Theorem 5 and Corollary 6 (their first step is Road A's unproved remark: the credit is in the bullet above); Proposition 7; Lemma 8; Theorem 9; Propositions 10 and 11; the programs and tests. (That 2145 is the smallest place with a coincidence, its family value and the 2^(−25) are the brief's and Road C's referee's; I recomputed them.) What I searched: by a command, the four texts of the brief and the first text for "tree of lines" and "p-line": no hit. I searched nothing in print (no network); vanishing sums of roots of unity are a classical subject (Lam and Leung, Conway and Jones, de Bruijn, from memory), and **Theorem 1 may well be known or follow from known results; a search should be made before it is called new.**
- **What the comparison with the two other texts of this round shows (the referee's comparison of statements; its section 6).** Two other instances wrote on the same question at the same time, without seeing this text: role S (`../s/result.md`) and role U (`../u/result.md`). I did not see theirs while I wrote, and I have not opened them since; nothing here builds on them. By the referee's comparison (of statements only: "I did not read their proofs"), the structure statement at the primes with single elements (my Theorem 5 and Corollary 6) is stated by all three texts, so it is not mine alone (by the coordinator's word the three texts were written at the same time, none seeing another; all three instances had the same common brief, which gives the structure statement (i) and points to Road A's remark); the form with one shared pair (my Proposition 10) is the same number in all three; the parity (my Theorem 2) is in this text only; and the bounds for K_odd of the two other texts are stronger than mine. In the referee's words (its numbers of my statements are those of the text as returned: its "Theorem 7", "Proposition 9" are Theorem 9, Proposition 10 here):

> **Structure at primes with single elements: the three agree.**
>
> - T (Theorem 5, Corollary 6), S (Theorem 1 (c)) and U (U1 (c)) all state: the value is v_1 + Σ_(p∈T) e_p·p, exactly when every p ∈ T is flat and no element is a single of two primes of T. T calls this "aligned", S "compatible", U "unshared". For 3, e_3 is the common sign of b_1, b_2.
> - Differences of form only:
>   - T says "new", S and U say "exists". T's proof gives "exists" too.
>   - T and S allow levels j_p; U has level 0 only.
>   - S also treats divisors with a part outside the single primes (its (b3), (b4)); T does not.
> - Without sharing, T says the count of values is "at most" the family's; S (Corollary 2 (a)) and U (U2 (iii)) say "equal". My runs show equality.
>
> **The accounting.** T's Proposition 7 and S's (3.2), (3.3) have the same form. T has NC(𝒫) − NC(S) where S has SQ(𝒫) − SQ(S). T's is smaller, by half the weight of the even patterns of four or more primes not inside S. Only T has that parity (its Theorem 2).
>
> **One shared pair: the three agree exactly.**
>
> - T's K_Q − Δ_pq(Q), S's star formula with one neighbour, and U5's single-edge form are the same number.
> - Δ_(19,23) for the odd primes up to 23 is 2.3718·10^(−12), which is U6's "2.37·10^(−12)".
> - Δ_(23,29) for the primes up to 29 is 2.347·10^(−15), which is U6′'s "2.35·10^(−15)".
> - T's least ratio 0.946564 is U's "at most 0.054".
>
> **The primes 3, 5, 11, 13.**
>
> - Same family value 21058579/33554432 in T and U.
> - T (shape (S11) only): a shared single is below by at least 15/2^25. T's own Proposition 9 would give 19/2^25 for the pair (11, 13).
> - U3 (all shapes): below by 20/2^25 = 5/2^23, attained. Consistent; U's is sharper.
> - T says the other shapes on multiples that are not squarefree are "NOT excluded by anything I know". U3 claims they are, from the base text's proof restricted to the primes of the modulus. If U3 stands, T's caution is superseded.
>
> **The numbers for K_odd do not agree in strength.**
>
> | Text | Bound | Room above c\* |
> |---|---|---|
> | T | K_odd ≤ NC_∞ < 0.6608872951355 | 3.4155·10^(−8) |
> | S | K_odd < 0.66088726098038062 | 4.84·10^(−14) |
> | U | K_odd ≤ 0.6608872609803418 | 9.6·10^(−15) |
>
> - There is no contradiction; T's bound is the weakest.
> - T's Theorem 7 (a decoration above c\* has P ≥ 23 and a shared single) is a weaker necessary condition than what S and U claim to exclude by case lists: shared singles among the primes up to 23 (S) or 29 (U).
> - All three leave the same thing open: that shared singles never beat the family (T's Theorem 7, S's Conjecture N, U8 (e)).
> - The digits of c\*, K_fam up to 23 and up to 29, and S's G({5, 7, 11, 13}) = 19/2^29 (= T's 9/2^28 + 2^(−29)) agree.
> - T's parity is what U names as missing from its remaining room. Whether S's or U's case lists go through with NC in place of SQ, I did not check.

## 6. What I am least sure of, in the order in which a referee should attack

1. **Theorem 1, "only if", Steps 2 to 4**: the direct sum W′ = ⊕Ŵ_x (the count of dimensions from (e2)), the claim of Step 3 (the use of (T2)(b) and the comparison of coefficients at the children), and Step 4. My tests cover every subset of 5 to 8 points on Z_15; on Z_105, Z_385, Z_1155 they are over random draws of structured sets (trees, trees changed, supports of combinations of lines, blocks), which is where sets of small rank live, but they are not all sets. The choice of the largest prime is used once (Step 1).
2. **Theorem 2 (iii)**: the factorisation of Π along the tree, the weights (2H_ℓ = ∏f_p), (L1), (L2), and the root in case (b). With primes from 5 on a line all of whose points are multiple needs five primes or more, which no count of signings of mine reaches: that case is tested only through the tree formula (`t_dp.out`), and the tree formula is checked against counts of signings only up to four primes. The largest "wrong" share met for primes from 5 on is 1/8 of ∏f_p, attained on Z_35, Z_55 and Z_385 by the referee's decorations (recounted, `recount.out`), which are of case (i), not trees; my own runs met 3/32 at most. In case (iii), the one that the recursion proves, the largest met is 257/4096 (mine by the tree formula; the referee's by counts, by its report). So for primes from 5 on the bound 1/2 is not approached in any run, and a mistake of a factor up to 4 in the bound (up to 7 in the recursion of case (iii), where the largest met is 257/4096) would not show in the tests. (With the prime 3, outside the theorem, the share 1/2 is attained.)
3. **Proposition 7, Lemma 8, Theorem 9, Propositions 10 and 11** (written last, reread once): the split into S-values and the others and the use of Road A's proof of Theorem B for the primes outside S; the increment formula of Lemma 8; the three cases at the end of Theorem 9. None of these was tested on decorations of shape (S11) with levels above the first; Lemma 8's δ(P) was computed for P ≤ 47 and Δ_pq for four sets Q.
4. **Corollary 6 (a) for D***: the cases with b_1 or b_2 among the singles.
5. **Corollary 4** stands on Road A's Theorem B and the text's Theorem 2 as they are; its number is a product over the primes up to 73 with a tail of four lines (`nums.py`).
6. Theorem 5: short, and tested with all signings listed.

## 7. What I tried that failed, and what I did not do

- I first expected that the sets of least rank are the crosses, as for two primes. False from three primes on: a p-line with a q-line and an r-line through two different points of it has the least rank and a new value with probability ∏f_p. This is what led to trees.
- "A place with an even number of elements costs a further 1/2": true separately on the part of the event where its sum is 0 and on the part where it is not, but the two parts add up to the whole bound; without the structure (Theorem 1) there is no gain.
- The best constant of Theorem 2 for three primes or more from 5 on: not attempted. It is at least 1/8 (attained on Z_385 by the referee's decoration, recounted in `recount.out`; my own counts of signings on Z_385, Z_455, Z_5005 met 1/16 at most); for two primes Road B has 1/8, attained.
- The shared case of Theorem 9. Two crude counts fail: (i) dropping every coincidence that involves a sharing prime gives away about 0.015·(f_p + f_q), more than the (1/2)·f_p·f_q that sharing costs; (ii) bounding the second difference of the loss by counting every pair of further primes as if it made a relation with p and q gives 0.62·f_p·f_q against the 0.5·f_p·f_q available. What is needed is Δ_pq(Q) ≥ 0 for all Q, p, q (in exact computation, for Q the odd primes up to 23, 29, 31, 37, the ratio to the weight of the odd sets containing p and q is at least 0.9465) and the same for several shared pairs, where the union of the value sets over the maximal aligned sets has to be bounded by inclusion and exclusion; not done.
- No search for a decoration beating the family beyond the evidence runs of `t_share.py` (role U's).
- An incident: at 17:44 two of my background commands ran in the parent folder (a `cd` that did not carry into the background jobs) and wrote two files of 143 bytes with an error message there (`../t_class_385.out`, `../t_class_1155.out`). I removed these two files of mine at once and reran the jobs inside my folder; nothing else outside my folder was written.

## 8. Files (all in `/home/agent3/lean/lift-check/even/kodd3/t/`), and times

`tl.py` (library: cyclotomic tables, exact ranks and relations, A(O), the recogniser of trees, the two-halves count of signings, the tree formula), `tl.out`; `t_class.py` with `t_class_exh15.out`, `t_class_105.out`, `t_class_385.out`, `t_class_1155.out`; `t_par.py` with `t_par_35.out`, `t_par_105.out`, `t_par_385.out`, `t_par_455.out`, `t_par_1155.out`, `t_par_5005.out`; `t_dp.py`, `t_dp.out`; `t_ineq.py`, `t_ineq.out`; `t_struct.py` with `t_struct_15.out`, `t_struct_35.out`, `t_struct_105.out`, `t_struct_385.out`; `t_share.py` with `t_share_105.out`, `t_share_165.out`, `t_share_385.out`; `nums.py`, `nums.out`; `delta.py`, `delta.out`; `tau.py`, `tau.out`; `supermod.py`, `supermod.out`; `z2145.py`, `z2145.out`; `part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py` (they made the text as returned and put the output lines into it); after the referee's report: `recount.py`, `recount.out` (the referee's record decorations by a plain listing of all signings), `rnd.py` (rounding with a direction), `tau.py`, `delta.py` and their outputs as they are now, with the versions as returned kept as `tau.as-returned.py`, `tau.as-returned.out`, `delta.as-returned.py`, `delta.as-returned.out`; `edit_after_referee.py`, which makes `result.md` from `result.as-returned.md` (the text as returned, the coordinator's copy, which I did not write to) and writes §10 from the same strings; `result.md`. Nothing is left running.


Times (by `date`, UTC, 28 November 2026): the briefs were opened at 17:23; the text as returned was assembled at 18:11. The referee's report was opened at 18:50, and the changes after it were made between 18:50 and 18:57.

## 9. Remarks of the referee (theirs; NOT claimed here; refereed by nobody)

Nothing in this section is claimed by this text. Each remark is copied from the referee's report by the program; what follows "My note" is mine. The referee's numbers are those of the text as returned.

**On Theorem 2 with the prime 3** (its section 2, item 3):

> *Offered, from my reading only.* The text's proof gives 1/2 also when 3 | g, except when the 3-line is the only line with an even coefficient and has no simple point other than 0; there it gives 3/4.

My note: this is the referee's reading of my proof, not a statement of this text; I have not checked it and do not claim it. What is established about the prime 3 is only that the share 1/2 is attained (`recount.out`), so that no constant below 1/2 is possible there.

**On Theorem 5** (its section 1, the table):

> Its proof shows more: v_g *exists* at no signing when an element is ≢ 0 modulo two primes.

My note: 2.5 starts from a new value, but for x ≠ 0 the slices are single roots of unity, so every common value is nonzero as soon as a value exists at all; I see no mistake in the remark, but I have not written the stronger form out and it is not claimed here.

**On Δ_pq** (its section 3):

> - The pairs with the prime 3 are included in the Δ_pq runs. Δ_pq is not positive for every Q: Δ_(3,5)({3, 5}) = 0. Proposition 9's last sentence needs only Δ_pq > δ(P) − f_(P⁺)/4, a negative number.

My note: this agrees with what the text asks for in §7 (Δ_pq(Q) ≥ 0, not > 0, in general).

## 10. Changes after the referee's report

One fresh instance refereed the text as it was returned (`result.as-returned.md`); its report is `../report-referee-t.md`. Below is every change made after it: the place, where it comes from, the old wording and the new wording. **The referee has read the changes in a second look (28 November 2026): all six made, nothing else changed; its verdict: pass, with six sentences to replace, which are made; it has not read them as made.** No statement, constant or proof step was changed beyond what the report required; the changes of wording inside statements are 6a, 6b (Corollary 6 (b), (d): the referee's wording) 2a, 2b (the "Given" clause and the parenthesis of the proposition on the primes 3, 5, 11, 13), and 3a (the parenthesis at the end of item (2)). **Required changes that I did not make:** none. Its offered remark on Theorem 2 with the prime 3 is recorded in §9 as its remark and not taken into any statement.

**Renumbering (required change 6).** In the text as returned there were a "Proposition 7" and a "Theorem 7", item (8) was "Theorem 7" and "Lemma 8" sat inside item (7). Now the number of the item is the number of the statement: (8) Lemma 8 (its own item); (9) Theorem 9 [as returned: item (8), "Theorem 7"]; (10) Proposition 10 [as returned: item (9), "Proposition 9"]; (11) Proposition 11 [as returned: item (10), "Proposition 10"]. Items (1) to (7) keep their numbers. The names were replaced everywhere in the text as returned (18 occurrences of "Theorem 7", "Proposition 9", "Proposition 10", "Propositions 9 and 10", "Propositions 9, 10", by one pass of this program) and the three references "(5) to (10)", "with (8)", "the case of (8)" became "(5) to (11)", "with (9)", "the case of (9)" (changes 6k, 6l, 6m); the old numbers stand once in brackets at the four items (changes 6g to 6j). In the wordings below the OLD wording has the numbers as returned and the NEW wording the new numbers. Words quoted from the referee's report (head, §3, §5, §9) keep the referee's numbers, which are those of the text as returned.

**1a. §5 "Whose is what", the bullet "The texts'", its end.** From: required change 1 (the sentence in bold is the referee's wording).
Old:
````
(Road C; my NC_∞ agrees with its enclosure [0.66088729513545659026, 0.66088729513545659141]).
````
New:
````
(Road C; my NC_∞ agrees with its enclosure [0.66088729513545659026, 0.66088729513545659141]). **Theorem 5 and Corollary 6 prove the remark at the end of Road A's §6 (unproved there), which I had not read; the argument is the same in its first step.** What I had and had not read when I proved them: I had read Road A's §1 and §2 and the common brief, which names "the unproved remark at the end of its §6 on how coincidences might be forced" and gives its own structure statement (i); I had not opened Road A's §6, and read the remark only after the referee's report. It says (marked there "NOT proved and NOT tested"), for two primes p, q with the single structure and a value at a divisor e where both sit at their first live level: the p − 1 singles of p have equal signs and are congruent modulo the part of e prime to p, and if their common residue modulo q^(j_q+1) were not 0 they would be p − 1 ≥ 4 elements in a class that holds one. That is the first step of 2.5. So the idea of that step is Road A's; what Theorem 5 and Corollary 6 add is the proof, the converse, the value v_1 + Σ e_p·p, and D*.
````

**1b. §5, the bullet "Mine, as far as I can see".** From: required change 1.
Old:
````
Corollaries 3, 4; Theorem 5; Corollary 6; Proposition 7; Lemma 8; Theorem 7; Propositions 9 and 10; the programs and tests.
````
New:
````
Corollaries 3, 4; the proofs of Theorem 5 and Corollary 6 (their first step is Road A's unproved remark: the credit is in the bullet above); Proposition 7; Lemma 8; Theorem 9; Propositions 10 and 11; the programs and tests.
````

**1c. §4, the bullet "Road A".** From: required change 1.
Old:
````
I did not recompute its numbers.
````
New:
````
I did not recompute its numbers. Its §6 I had not read when I wrote this text; after the referee's report I read the last remark of its §6 (credited in §5).
````

**2a. §1, item (10), the "Given" clause.** From: required change 2.
Old:
````
Given Road A's Theorems A and B: let L be an odd modulus whose primes are among 3, 5, 11, 13
````
New:
````
Given Road A's Theorems A and B, Road C's C1 (the family's value by its formula) and Proposition S's accounting: let L be an odd modulus whose primes are among 3, 5, 11, 13
````

**2b. §1, item (10), the parenthesis on Road C's C5.** From: required change 2 (the quoted words are Road C's Statement C5 as it now stands, read by me after the report).
Old:
````
they are below 0.619553 by Road C's Statement C5, which by that text is refereed by nobody; on a multiple
````
New:
````
they are below 0.619553 by Road C's Statement C5, of which that text, as it now stands, says: "refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made"; on a multiple
````

**3a. §1, item (2), the parenthesis at its end.** From: required change 3 (decorations of the referee, recounted by me by a plain listing of all signings: `recount.out`).
Old:
````
The largest share of the "wrong" parity met in my runs for primes from 5 on is (3/32)·∏f_p on Z_35, (1/16)·∏f_p on Z_385, Z_455 and Z_5005, and (257/4096)·∏f_p by the tree formula; for three primes or more I do not know the best constant, and the accounting does not need it.)
````
New:
````
The share (1/8)·∏f_p of the "wrong" parity is attained for primes from 5 on: on Z_35 by [21, 7, 28, 14, 1, 22, 8, 29, 30, 10, 25, 5, 20] (4 of the 8192 signings), on Z_55 by [11, 22, 33, 44, 1, 12, 23, 34, 35, 25, 15, 5, 50, 40, 30, 20, 10], and on Z_385, with three primes, by [231, 77, 308, 154, 176, 22, 253, 99, 275, 220, 165, 110, 55, 210, 35, 245, 70, 280, 105, 315, 140, 350, 175] (23 elements; 8 of the 8388608 signings). These are the referee's decorations; I recounted each by a plain listing of all signings (`recount.out`); by the referee's report all three are of case (i), two parallel lines joined by a crossing line. My own random runs met less (3/32 on Z_35, 1/16 on Z_385, Z_455 and Z_5005, 257/4096 by the tree formula) and understated what is attained; my own `tl.out` already had the share 1/8 on Z_35, in Road B's equality case. So the best constant is at least 1/8 for three primes from 5 on (for two primes it is 1/8, Road B); I do not know it for three primes or more, and the accounting does not need it.)
````

**3b. §1, "Not proved", its last sentence.** From: required change 3 (the same; `recount.out`).
Old:
````
Also not done: the best constant in Theorem 2; Theorem 2 with the prime 3 (in my runs on Z_105 and Z_1155 the bound 1/2 held, largest share 17/64; the proof uses p ≥ 5).
````
New:
````
Also not done: the best constant in Theorem 2 (at least 1/8 for three primes from 5 on, see (2)); Theorem 2 with the prime 3 (the proof uses p ≥ 5). With the prime 3 my random runs on Z_105 and Z_1155 met 17/64 and 3/16 at most, but the share 1/2 IS attained: on Z_15 by [4, 6, 8, 12, 13, 14] and by the base text's [1, 2, 3, 7, 9, 11], on Z_21 by [7, 14, 1, 8, 9, 3, 18, 12, 6], on Z_105 by [70, 35, 91, 56, 42, 63, 84, 15, 30, 45, 60, 75, 90] (8 of the 8192 signings have a new value, all of the wrong parity); the decorations are the referee's (the second on Z_15 is the base text's), each recounted by me by a plain listing of all signings (`recount.out`). So a Theorem 2 with the prime 3 cannot have a constant below 1/2; by the referee's report nothing above 1/2 was found.
````

**3c. §6, item 2, its last sentence.** From: required change 3.
Old:
````
The largest "wrong" share met for primes from 5 on is 3/32 of ∏f_p (on Z_35; 17/64 on Z_105 and 3/16 on Z_1155, with the prime 3), so the bound 1/2 is never approached and a mistake of a factor up to 5 in the proof would not show in the tests.
````
New:
````
The largest "wrong" share for primes from 5 on is 1/8 of ∏f_p, attained on Z_35, Z_55 and Z_385 by the referee's decorations (recounted, `recount.out`), which are of case (i), not trees; my own runs met 3/32 at most. In case (iii), the one that the recursion proves, the largest met is 257/4096 (mine by the tree formula; the referee's by counts, by its report). So for primes from 5 on the bound 1/2 is never approached, and a mistake of a factor up to 4 in the proof would not show in the tests. (With the prime 3, outside the theorem, the share 1/2 is attained.)
````

**3d. §7, the third bullet.** From: required change 3.
Old:
````
- The best constant of Theorem 2 for three primes or more from 5 on (at most 1/16 in the counts of signings on Z_385, Z_455, Z_5005; for two primes Road B has 1/8, attained): not attempted.
````
New:
````
- The best constant of Theorem 2 for three primes or more from 5 on: not attempted. It is at least 1/8 (attained on Z_385 by the referee's decoration, recounted in `recount.out`; my own counts of signings on Z_385, Z_455, Z_5005 met 1/16 at most); for two primes Road B has 1/8, attained.
````

**4a. §3, "The numbers", the heading sentence.** From: required change 4.
Old:
````
**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs).
````
New:
````
**The numbers** (`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions; the tails are in the programs). After the referee's report `tau.py` and `delta.py` print every bound rounded against the claim (upper bounds up, lower bounds down, through `rnd.py`) and nothing through floats, and were run again; their lines below are the new ones. The lines as returned, of which four had a "<" or an upper end that was rounded to nearest, and whose K_P were printed through floats (wrong in the last digits from P = 19 on), are kept in `tau.as-returned.out` and `delta.as-returned.out`. The proofs use only 0.01734, 0.0203 and 3.4156·10^(−8), which hold.
````

**4b. §3, the quoted output of `tau.py`.** From: required change 4 (the program prints rounded against the claim; rerun).
Old:
````
tau: primes up to 73 give 0.017336972509; with the tail tau < 0.017336972509; (7/8) * tau * (4/3) < 0.020226 (must be < 1/4)
room NC_inf - c* < 3.4155124344e-08;  f_23/4 = 1.192093e-07, f_29/4 = 1.862645e-09
(1/2) f_23 * (f_5 + ... + f_19) = 3.784407e-08 ; (1/2) f_p f_q > room iff p + q <= 27
````
New:
````
tau: the primes up to 73 give more than 0.017336972509 (rounded down); with the tail, tau < 0.017336972510 (rounded up); (7/8) * tau * (4/3) < 0.020227 (rounded up; must be < 1/4)
room NC_inf - c* < 3.4155124345e-08 (rounded up);  f_23/4 = 2^-23 > 1.192092e-07, f_29/4 = 2^-29 > 1.862645e-09 (rounded down)
(1/2) f_23 * (f_5 + ... + f_19) = 20805/549755813888 > 3.784407e-08 (rounded down) ; (1/2) f_p f_q > room iff p + q <= 27
````

**4c. §3, the quoted output of `delta.py`.** From: required change 4 (no floats; ends rounded outward; rerun).
Old:
````
P = 5: K_P by the formula 5/8, by listing flat sets and signs 5/8, equal True
P = 7: K_P by the formula 337/512, by listing flat sets and signs 337/512, equal True
P = 11: K_P by the formula 86549/131072, by listing flat sets and signs 86549/131072, equal True
P = 13: K_P by the formula 354788671/536870912, by listing flat sets and signs 354788671/536870912, equal True
room NC_inf - c*: between 3.415512434e-08 and 3.415512434e-08
  P   K_P                      NC(<=P) - K_P (loss inside)   delta(P) = room - loss inside, upper end   f_(next prime)/4   delta < f/4
   3  0.500000000000000000   0.000000e+00                 [3.415512e-08, 3.415512e-08]      3.125000e-02      True
   5  0.625000000000000000   0.000000e+00                 [3.415512e-08, 3.415512e-08]      7.812500e-03      True
   7  0.658203125000000000   0.000000e+00                 [3.415512e-08, 3.415512e-08]      4.882812e-04      True
  11  0.660316467285156250   0.000000e+00                 [3.415512e-08, 3.415512e-08]      1.220703e-04      True
  13  0.660845397040247917   3.352761e-08                 [6.275117e-10, 6.275117e-10]      7.629395e-06      True
  17  0.660878466951857035   3.366065e-08                 [4.944696e-10, 4.944696e-10]      1.907349e-06      True
  19  0.660886734127248965   3.415029e-08                 [4.833741e-12, 4.833741e-12]      1.192093e-07      True
  23  0.660887250853886110   3.415512e-08                 [2.341842e-15, 2.341843e-15]      1.862645e-09      True
  29  0.660887258927815524   3.415512e-08                 [2.153662e-16, 2.153669e-16]      4.656613e-10      True
  31  0.660887260946298238   3.415512e-08                 [1.122858e-18, 1.123630e-18]      7.275958e-12      True
  37  0.660887260977837010   3.415512e-08                 [7.844499e-20, 7.921699e-20]      4.547474e-13      True
  41  0.660887260979808211   3.415512e-08                 [1.606570e-20, 1.683770e-20]      1.136868e-13      True
  43  0.660887260980300928   3.415512e-08                 [4.915047e-22, 1.263505e-21]      7.105427e-15      True
  47  0.660887260980331792   3.415512e-08                 [-4.794378e-22, 2.925622e-22]      1.110223e-16      True
````
New:
````
P = 5: K_P by the formula 5/8, by listing flat sets and signs 5/8, equal True
P = 7: K_P by the formula 337/512, by listing flat sets and signs 337/512, equal True
P = 11: K_P by the formula 86549/131072, by listing flat sets and signs 86549/131072, equal True
P = 13: K_P by the formula 354788671/536870912, by listing flat sets and signs 354788671/536870912, equal True
room NC_inf - c*: between 3.415512434436e-08 (rounded down) and 3.415512434437e-08 (rounded up)
  P   K_P (exact, cut off)     NC(<=P) - K_P (loss inside; exact, cut off)   delta(P) = room - loss inside: [lower end rounded down, upper end rounded up]   f_(next prime)/4 (rounded down)   upper end of delta < f/4 (exact comparison)
   3  0.500000000000000000   0      [3.415512e-08, 3.415513e-08]      3.125000e-02      True
   5  0.625000000000000000   0      [3.415512e-08, 3.415513e-08]      7.812500e-03      True
   7  0.658203125000000000   0      [3.415512e-08, 3.415513e-08]      4.882812e-04      True
  11  0.660316467285156250   0      [3.415512e-08, 3.415513e-08]      1.220703e-04      True
  13  0.660845397040247917   3.352761e-08      [6.275116e-10, 6.275117e-10]      7.629394e-06      True
  17  0.660878466951857035   3.366065e-08      [4.944696e-10, 4.944697e-10]      1.907348e-06      True
  19  0.660886734127248992   3.415029e-08      [4.833741e-12, 4.833742e-12]      1.192092e-07      True
  23  0.660887250853886095   3.415512e-08      [2.341842e-15, 2.341843e-15]      1.862645e-09      True
  29  0.660887258927815512   3.415512e-08      [2.153661e-16, 2.153670e-16]      4.656612e-10      True
  31  0.660887260946298193   3.415512e-08      [1.122858e-18, 1.123631e-18]      7.275957e-12      True
  37  0.660887260977836987   3.415512e-08      [7.844498e-20, 7.921699e-20]      4.547473e-13      True
  41  0.660887260979808162   3.415512e-08      [1.606570e-20, 1.683771e-20]      1.136868e-13      True
  43  0.660887260980300955   3.415512e-08      [4.915046e-22, 1.263505e-21]      7.105427e-15      True
  47  0.660887260980331755   3.415512e-08      [-4.794378e-22, 2.925623e-22]      1.110223e-16      True
````

**5a. §3, the description of `t_struct.py`.** From: required change 5.
Old:
````
**Theorem 5** (`t_struct.py`: decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0; with all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs).
````
New:
````
**Theorem 5** (`t_struct.py`: RANDOM DRAWS, with repetition, of decorations with exactly one element in each nonzero class modulo each prime of g, the family's places or with elements shared between primes, with 0 to 2 elements 0. The numbers in the output lines are numbers of draws, not of different decorations: by the referee's report the 78111 draws on Z_15 are draws from 21 different decorations (63 with the zeros). With all signings listed (at most 16 elements) every new value is compared with v_1 + Σ e_p·p and the flat signs. On Z_385 the family has 20 elements, so no listed decoration there has a new value ("0 new values checked"): on Z_385 the identity v_g = v_1 + Σ e_p·p was NOT tested by me, only the shares P(new) by the two-halves count).
````

**5b. §3, the description of `t_class.py`.** From: required change 5 (the two sentences in quotation marks are the referee's).
Old:
````
Exhaustive on Z_15 over all subsets of 5 to 8 points (the equality sets have 6 or 7); on Z_105, Z_385, Z_1155: trees,
````
New:
````
On Z_15 it covers all subsets of 5 to 8 points only, not all sizes; that the equality sets have 6 or 7 points is not established by this run (it is true by the referee's run over all sizes, by its report), and the third line of `t_class_exh15.out` ("expected number …") is a fixed print of the program, not a check. "The recogniser finds the lines from a relation; it is sound when it says "tree". The "if" direction is never asserted by the program, only shown by the counts by kind." On Z_105, Z_385, Z_1155 the sets are RANDOM draws of the kinds: trees,
````

**5c. §3, the description of `t_par.py`, its end.** From: required change 5.
Old:
````
Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too.)
````
New:
````
Z_105 and Z_1155 contain the prime 3 and are outside Theorem 2; they are run to see, and the bound held there too in these runs (it is attained there, `recount.out`). All decorations are RANDOM draws of the kinds named. The program SKIPS every draw with more than 40 elements and every draw with more than 200000 candidates (pairs of half-signings that agree in the test functional): the line "skipped (too many candidates)" counts the latter. These are the decorations with the most signings carrying a value at g (many repeated elements, many places whose sums can vanish together), so that kind is not tested here. And `t_par.py` and `t_dp.py` test only the two final bounds, P(new) ≤ ∏f_p and P(new, v ≢ r + n) ≤ (1/2)·∏f_p (`t_par.py` also the tree formula against the counts); they never test claim (i) as such, nor claim (iii) as such (P(new) ≤ ∏f_p/2 when an even number, not 0, of the u_p are even).)
````

**5d. §3, "Not tested", its beginning.** From: required changes 5 and 6 ("Not tested" can now cite the referee's tests).
Old:
````
**Not tested.** Theorem 1 beyond four primes and beyond the kinds of sets listed (exhaustive only on Z_15).
````
New:
````
**Not tested (by me; what the referee's tests add is in the next paragraph).** Theorem 1 beyond four primes and beyond the kinds of sets listed (on Z_15 every subset of 5 to 8 points; elsewhere random draws).
````

**5e. §6, item 1.** From: required change 5.
Old:
````
The tests are exhaustive only on Z_15; on Z_105, Z_385, Z_1155 they are over structured sets
````
New:
````
My tests cover every subset of 5 to 8 points on Z_15; on Z_105, Z_385, Z_1155 they are over random draws of structured sets
````

**6a. §1, item (6), (b).** From: required change 6 (the referee's wording).
Old:
````
B_(e_T) = ∏f_p for #T even and 0 for #T odd;
````
New:
````
B_(e_T) = ∏f_p for #T even if moreover b_1, b_2 ∉ Σ_p for every p ∈ T, and 0 otherwise;
````

**6b. §1, item (6), (d).** From: required change 6 (the referee's wording).
Old:
````
P(the values at e_T and at e_T′ are both new and equal)
````
New:
````
P(the values of D° at e_T and at e_T′ are both new and equal)
````

**6c. 2.3, (s5), its end.** From: required change 6.
Old:
````
together at most 1/4 + 15/64; for odd n both are 0.
````
New:
````
together at most 1/4 + 15/64; for odd n, P_n(0) = 0 and P_n(b) ≤ 1/2 (it is 0 when b is even, and (s5) is used below only with b = ±2c, which is even).
````

**6d. 2.3, "The root", case (a).** From: required change 6.
Old:
````
ℓ has another point z_2 ≠ 0 (p_0 ≥ 5); sum the factor of z_2 over c
````
New:
````
ℓ has another point z_2 ≠ 0 (three points on ℓ are enough for this; p ≥ 5 is not needed in case (a)); sum the factor of z_2 over c
````

**6e. 2.3, "The root", after case (b).** From: required change 6 (the referee's reading of where p ≥ 5 enters).
Old:
````
In both cases P(E) ≤ (1/2)·∏f_p.
````
New:
````
In both cases P(E) ≤ (1/2)·∏f_p. (By the referee's reading, with which I agree, p ≥ 5 enters the proof in case (b) only: four clean points for (3/4)³ ≤ 1/2; case (a), (G2) and (H) need fewer points than the p − 1 ≥ 4 that they cite.)
````

**6f. 2.4, proof of Corollary 4.** From: required change 6.
Old:
````
so NC(𝒫) ≤ NC_∞ − f_p for p ∉ 𝒫.
````
New:
````
so NC(𝒫) < NC_∞ − f_p for p ∉ 𝒫 (strictly, because 𝒫 is finite).
````

**6g. §1, the list of statements: Lemma 8 gets its own item.** From: required change 6 (numbering).
Old:
````
>  K_other(D) ≤ K_(S ∪ {3}) + NC(𝒫) − NC(S) − (1/4)·Σ over the p ∈ 𝒫 ∖ S without the single structure of f_p.
> **Lemma 8.** For every prime P ≥ 3:
````
New:
````
>  K_other(D) ≤ K_(S ∪ {3}) + NC(𝒫) − NC(S) − (1/4)·Σ over the p ∈ 𝒫 ∖ S without the single structure of f_p.
>
> **(8) Lemma 8 [in the text as returned: inside item (7)].** For every prime P ≥ 3:
````

**6h. §1, the item of Theorem 7.** From: required change 6 (numbering).
Old:
````
> **(8) Theorem 7 (what is left of "K_odd = c*").**
````
New:
````
> **(9) Theorem 9 [in the text as returned: item (8), "Theorem 7"] (what is left of "K_odd = c*").**
````

**6i. §1, the item of Proposition 9.** From: required change 6 (numbering).
Old:
````
> **(9) Proposition 9 (exactly one shared pair).**
````
New:
````
> **(10) Proposition 10 [in the text as returned: item (9), "Proposition 9"] (exactly one shared pair).**
````

**6j. §1, the item of Proposition 10.** From: required change 6 (numbering).
Old:
````
> **(10) Proposition 10 (the smallest place with a coincidence: the primes 3, 5, 11, 13).**
````
New:
````
> **(11) Proposition 11 [in the text as returned: item (10), "Proposition 10"] (the smallest place with a coincidence: the primes 3, 5, 11, 13).**
````

**6k. head, "Status".** From: required change 6 (numbering).
Old:
````
to items (5) to (10), which bear directly
````
New:
````
to items (5) to (11), which bear directly
````

**6l. §1, item (9) as returned (Proposition 9), "So, with (8)".** From: required change 6 (numbering).
Old:
````
So, with (8): **a decoration that beats c*
````
New:
````
So, with (9): **a decoration that beats c*
````

**6m. §1, "Not proved".** From: required change 6 (numbering).
Old:
````
What is missing is exactly the case of (8): a bound
````
New:
````
What is missing is exactly the case of (9): a bound
````

**S1. head, "Status".** From: the coordinator's instruction (3): who refereed what; the verdict and the list are copied from the report by this program.
Old:
````
**Refereed by nobody; not in Lean; read by no person; nothing searched in print (no network).** The proofs stand on the texts named in §4.
````
New:
````
**Refereed by one fresh instance on 28 November 2026** (which used three parallel copies of itself for the computing), briefed to assume that the text is wrong; its report is `../report-referee-t.md`, its programs are in `../referee-t/`. Its verdict, in its words: "I found no gap, no wrong step and no counterexample in any numbered statement. Every proof was read line by line against the quoted statements as they stand, and every statement that can be reached by exact counts was tested with programs written from the definitions. What must change is credits, one outdated sentence about another text, several reported "largest values met" that understate what is attained, four output lines with a false "<", and test descriptions that lack their kind." What it did not read or check (its section 5, in its words; its numbers are those of the text as returned: its "Theorem 7", "Proposition 9", "Proposition 10" are Theorem 9, Proposition 10, Proposition 11 here):

> - **Not re-refereed:** the quoted texts. I read the statements and proofs used at their place of use (Lemma N, R, C; Lemma T, X, Proposition S, (Y2), Corollary Y; Road A's Lemma 1 and Theorems A, B; Road C's C1 (a) to (c)). Not read: the proofs of Road A's Lemmas 2 and 3, Road B beyond the statement of Lemma Y⁺, the second and third texts.
> - **Not tested:**
>   - Theorem 1 for four primes from 5 on, or five primes or more.
>   - Step 1's exclusion of pairwise disjoint slices; no run exercises it, it stands on the reading.
>   - Theorem 2 by counts on trees of four lines (Z_5005), and beyond the multiplicities named.
>   - Corollary 3 with four primes inside a shape-(S11) decoration.
>   - Lemma 8, Theorem 7 and Proposition 10 on actual decorations; they need more than 20 elements.
>   - Proposition 9 beyond three primes.
> - **Author's programs not read:** `t_share.py` (evidence only) and the assembling scripts.
> - **Not searched:** nothing in print (no network). The text's own caution that Theorem 1 "may well be known" stands.

Its six required changes are made. They are listed, with everything else that was changed, in the new last section, §10 "Changes after the referee's report" (each with its place, the old wording and the new wording); §9 holds remarks of the referee that are not claimed here. **The referee has not yet read the changes.** No statement, constant or proof step was changed beyond what it required (the statements changed in wording are (6)(b), (6)(d) and the "Given" clause and parenthesis of (11); three statements and their references were renumbered). The text as returned is kept, untouched, as `result.as-returned.md` (the coordinator's copy). Not in Lean; read by no person; nothing searched in print (no network). The proofs stand on the texts named in §4.
````

**S2. §3, after "Not tested".** From: the coordinator's instruction (4); the quoted lines are copied from the report by this program.
Old:
````
The digits of c* are Road C's.
````
New (my sentences; they are followed at that place by 46 lines quoted from the report, which are not repeated here):
````
The digits of c* are Road C's.

**What the referee's tests add to the reach of mine (by its report, `../report-referee-t.md`, section 4; its programs and outputs are in `../referee-t/`; I have not rerun them).** In short: Theorem 1 over every subset of Z_15 and of Z_21 by brute force, and over every subset of Z_35, Z_105, Z_385, Z_1155 by a reduction (the chain of Lemma R's proof); Theorem 2's root case (b), which I tested through the tree formula only, by counts on five and on six primes; Theorem 5 on every decoration of its kind on Z_15, Z_21, Z_35, Z_105; Corollary 6 (a), (b), (c), Proposition 7, Proposition 10 (its "Proposition 9") and Corollary 4 on 8,260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on eight moduli that are not squarefree. Its limits are in its section 5, quoted at the head. In its words (its numbers of statements are those of the text as returned):
````

**S3. §5 "Whose is what", a new last bullet.** From: the coordinator's instruction (5); the quoted lines are copied from the report by this program.
Old:
````
a search should be made before it is called new.**
````
New (my sentences; they are followed at that place by 38 lines quoted from the report, which are not repeated here):
````
a search should be made before it is called new.**
- **What the comparison with the two other texts of this round shows (the referee's comparison of statements; its section 6).** Two other instances wrote on the same question at the same time, without seeing this text: role S (`../s/result.md`) and role U (`../u/result.md`). I did not see theirs while I wrote, and I have not opened them since; nothing here builds on them. By the referee's comparison (of statements only: "I did not read their proofs"), the structure statement at the primes with single elements (my Theorem 5 and Corollary 6) is stated by all three texts, so it is not mine alone (by the coordinator's word the three texts were written at the same time, none seeing another; all three instances had the same common brief, which gives the structure statement (i) and points to Road A's remark); the form with one shared pair (my Proposition 10) is the same number in all three; the parity (my Theorem 2) is in this text only; and the bounds for K_odd of the two other texts are stronger than mine. In the referee's words (its numbers of my statements are those of the text as returned: its "Theorem 7", "Proposition 9" are Theorem 9, Proposition 10 here):
````

**S2b. §3, a new block before "The elementary inequalities".** From: required change 3 (each decoration recounted by all signings before it is cited).
New: the block with the seven lines of `recount.out` that stands at that place above; nothing was removed.

**S4. §8, "Files".** From: the new files.
Old:
````
`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py` (they make this text and put the output lines into it); `result.md`. Nothing is left running.
````
New:
````
`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py` (they made the text as returned and put the output lines into it); after the referee's report: `recount.py`, `recount.out` (the referee's record decorations by a plain listing of all signings), `rnd.py` (rounding with a direction), `tau.py`, `delta.py` and their outputs as they are now, with the versions as returned kept as `tau.as-returned.py`, `tau.as-returned.out`, `delta.as-returned.py`, `delta.as-returned.out`; `edit_after_referee.py`, which makes `result.md` from `result.as-returned.md` (the text as returned, the coordinator's copy, which I did not write to) and writes §10 from the same strings; `result.md`. Nothing is left running.
````

**S5. §8, the line of times.** From: the clock (`date`).
Old:
````
this text was assembled at 18:11.
````
New:
````
the text as returned was assembled at 18:11. The referee's report was opened at 18:50, and the changes after it were made between 18:50 and 18:57.
````

**S6. New §9** (remarks of the referee, in its words, marked as its own and not claimed, each with a note of mine) **and new §10** (this section).

**After the referee's second look (28 November 2026).** The referee read the text as changed above (kept, untouched, as `result.as-at-second-look.md`, the coordinator's copy); its second report is `../report-referee-t-2.md`, with the verdict, in its words: "pass, with six sentences to replace." The six replacements of its section 6 are made, word for word as it gives them (the strings are taken from the report by `edit_after_second_look.py`; number 2 is two places, number 3 is two places), and the sentence on what the referee has read is replaced at the head and in the first paragraph of this section, in the coordinator's words. Nothing else was changed. The old and new wordings recorded above in this section keep the words that they had: they are the record of the first changes. The figure 257/4096 in the second place of number 2 was looked up before it was written: it is the largest share of the "wrong" parity in my `t_dp.out` (the tree formula) and the largest share in case (iii) in four rows of the table of the referee's first report (by counts). **The referee has not read these replacements as made.** The second report was opened at 19:10 and the replacements were made by 19:12 UTC (by `date`).

**Second look, 1. §3, description of `t_par.py`.**
Old:
````
and the bound held there too in these runs (it is attained there, `recount.out`).
````
New:
````
and the bound held there too in these runs (on Z_105 it is attained, `recount.out`; on Z_1155 nothing beyond these runs was counted).
````

**Second look, 2, first place. §6, item 2.**
Old:
````
The largest "wrong" share for primes from 5 on is 1/8 of ∏f_p, attained
````
New:
````
The largest "wrong" share met for primes from 5 on is 1/8 of ∏f_p, attained
````

**Second look, 2, second place. §6, item 2.**
Old:
````
So for primes from 5 on the bound 1/2 is never approached, and a mistake of a factor up to 4 in the proof would not show in the tests.
````
New:
````
So for primes from 5 on the bound 1/2 is not approached in any run, and a mistake of a factor up to 4 in the bound (up to 7 in the recursion of case (iii), where the largest met is 257/4096) would not show in the tests.
````

**Second look, 3, first place. Head, "Status".**
Old:
````
the statements changed in wording are (6)(b), (6)(d) and the "Given" clause and parenthesis of (11);
````
New:
````
the statements changed in wording are (6)(b), (6)(d), the "Given" clause and parenthesis of (11), and the parenthesis at the end of (2), which reports the shares met;
````

**Second look, 3, second place. The first paragraph of §10.**
Old:
````
and 2a, 2b (the "Given" clause and the parenthesis of the proposition on the primes 3, 5, 11, 13).
````
New:
````
2a, 2b (the "Given" clause and the parenthesis of the proposition on the primes 3, 5, 11, 13), and 3a (the parenthesis at the end of item (2)).
````

**Second look, 4. §5, bullet "The texts'", last sentence.**
Old:
````
So the idea of that step is Road A's; what Theorem 5 and Corollary 6 add is the proof, the converse, the value v_1 + Σ e_p·p, and D*.
````
New:
````
So the idea of that step is Road A's, and the remark goes on: "I would expect its values, hence its coincidences, to be the family's". What Theorem 5 and Corollary 6 add is the proof, the converse, the proof of the value v_1 + Σ e_p·p (which the brief's statement (i) gives and the remark expects), and D*.
````

**Second look, 5. §3, "What the referee's tests add", the "In short" sentence.**
Old:
````
Corollary 6 (a), (b), (c), Proposition 7, Proposition 10 (its "Proposition 9") and Corollary 4 on 8,260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on eight moduli that are not squarefree.
````
New:
````
and, among 8,260 random decorations of shape (S11), not necessarily different, with at most 16 elements, on eight moduli that are not squarefree: Corollary 4 on all of them, Corollary 6 (a), (b), (c) on the 7,657 with the single structure at some prime, Proposition 7 on the 2,450 with nothing shared, Proposition 10 (its "Proposition 9") on the 2,608 with exactly one sharing pair.
````

**Second look, 6. Item (2), the parenthesis.**
Old:
````
by the referee's report all three are of case (i), two parallel lines joined by a crossing line.
````
New:
````
by the referee's report all three are of case (i), two parallel lines joined by a crossing line (on Z_385 with the 11-line through 0 besides: the referee's correction, at its second look, of its own sentence).
````

**Second look, the sentence on what the referee has read, first place. Head, "Status".**
Old:
````
The referee has not yet read the changes.
````
New:
````
The referee has read the changes in a second look (28 November 2026): all six made, nothing else changed; its verdict: pass, with six sentences to replace, which are made; it has not read them as made.
````

**Second look, the sentence on what the referee has read, second place. The first paragraph of §10.**
Old:
````
The referee has not read these changes.
````
New:
````
The referee has read the changes in a second look (28 November 2026): all six made, nothing else changed; its verdict: pass, with six sentences to replace, which are made; it has not read them as made.
````
