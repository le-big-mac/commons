# K_odd − c* < 4.84·10^(−14); the structure of a decoration at its single primes; and K_odd = c* reduced to one inequality about "systems of singles" (28 November 2026, a fresh instance, role S; briefs: `../brief-kodd3-COMMON.md`, `../brief-kodd3-s.md`)

**Status.** One instance, between 17:23 and 18:11 UTC (machine clock). Refereed by one fresh instance (the next paragraph); nothing in Lean; nothing searched in print (no network). The proofs are by hand; they stand on the base text (`../../kodd/result.final.md`) and on Road A (`../../kodd2/a/result.md`); Road B's Corollary Y⁺ (whose proof I did not read) is no longer used by Theorem 6 or Theorem 7, because the referee's Lemma 4 (a′) replaces it in the case list (it remains only in the second half of Lemma 4 (a), which nothing uses); §4 says exactly what is used. Every statement of mine was tested by exact counts with programs of my own (§3): no failure. The numerical theorem (Theorem 6) rests on a complete case list made by a program (`num2b.py`, `num3b.py`; first form: `num2.py`, `num3.py`); it is the newest and least reread part, and a referee should attack it first (§6). **K_odd = c\* is NOT proved**; it is reduced to one explicit inequality (Conjecture N), tested exactly on 180,654 systems without a failure, and proved here only in special cases.

**Refereed.** One fresh instance refereed the text as returned (`result.as-returned.md`) on 28 November 2026, briefed to assume that it is wrong (its report: `../report-referee-s.md`; its programs: `../referee-s/`). Its verdict, in its words: “I found no gap, no wrong step and no decoration or system that breaks a claimed bound. The case lists recompute to the same fractions with a program of my own, and every exact test passed. Two changes are required (one a dependence that can be removed, one a wrong exponent in Theorem 7); the rest is wording.” What it did not read or check is in section 5 of its report; in short, in its words: “The cited texts were not refereed again. I read the statements used, and the proofs of Lemma T, Proposition S, and Road A's Lemmas 1 to 3 and Theorems A, B once.”; “Road B's Corollary Y⁺ (2): statement only.”; “I did not read `t1.py`, `t3.py`, `sys3.py`, `sysdec.py`, `num.py` or the `part*.md` files, and I reran none of the author's runs.”; “The full S_7 list: only the two groups and a random sample.”; “No decoration with a coincidence (28 elements or more) was counted by signings.”; “Theorem 1 with four compatible primes: only on Z_1155 and Z_3465.”; “No type ns at primes above 11 on real decorations.”; “Twice a short trial run of mine (15 s and 20 s) ran as a fourth process beside three; all other runs kept to three.” It required eight changes. All eight are made and are listed in the new last section, “Changes after the referee's report” (§9: each with its place, the old wording and the new wording). Its change 1 is an argument of its own (Lemma 4 (a′), which frees Theorem 6 of Road B); I checked it line by line and by exact counts, reran the case lists with it (the same minima), and took it into the text, marked as the referee's. The referee has read the changes in a second look (28 November 2026): all eight made, nothing else changed, the proof of Lemma 4 (a′) right; its verdict: pass with sentences to replace, which are made.

## 1. What is claimed

**Notation.** D is a decoration of r elements on Z_L (L odd); "element" means a member of the multiset (two elements may have the same residue). V_ε(D), v_d, v_1 = −Σε_b, K_other, f_p = 2^(−(p−2)) (f_3 = 1/2) as in the texts. For a prime p | L, **D has the single structure at p (at level j_p)** if p^(j_p+1) | L, every element is ≡ 0 (mod p^(j_p)) and each class t·p^(j_p) (mod p^(j_p+1)), t = 1, …, p − 1, holds exactly one element (Road A's definition; here also for p = 3, where with j_3 = 0 it is shape (S11)). These p − 1 elements are the **p-singles**, A_p. For a signing, p is **flat** if the p-singles have equal signs; e_p is then that sign. Two such primes p, q are **compatible** if A_p ∩ A_q = ∅ (no element is a single of both). For a set 𝒱 of primes, a **𝒱-divisor** is a divisor of L all of whose primes are in 𝒱 (1 is one), and W_ε(D; 𝒱) is the set of values of D met at 𝒱-divisors.
K_fam(𝒱) := E[number of different sums Σ_(p∈T) e_p·p over the T ⊆ F with #T odd], where each p ∈ 𝒱 is in F with probability f_p and the e_p are uniform signs, all independent (= K_other of the family's member on 𝒱; = (1/2)·E[σ(F); F ≠ ∅], Road C's C1 (a)). For a finite set S of primes ≥ 5: SQ(S) = 1/2 + Σ over the nonempty U ⊆ S of w(U), with w({p}) = f_p, w({p, q}) = f_p f_q/2, w(U) = ∏_(p∈U) f_p for #U ≥ 3 (Road A's SQ); SQ = sup SQ(S); **G(S) := SQ(S) − K_fam({3} ∪ S)** ≥ 0.

> **Theorem 1 (structure; the brief's step (i)).** Let D be a decoration on Z_L (L odd) and 𝒱 a set of primes at each of which D has the single structure (3 allowed). Let d | L, i_p = v_p(d), e_0 = d/∏_(p∈𝒱) p^(i_p).
> (a) If i_p ≥ j_p + 2 for some p ∈ 𝒱, then v_d exists for no signing. (This is Road A's Lemma 1.)
> (b) Otherwise let T = {p ∈ 𝒱 : i_p = j_p + 1}. For every signing and every integer v: **v_d exists and equals v if and only if** (b1) every p ∈ T is flat; (b2) the primes of T are pairwise compatible; (b3) for every p ∈ T the p-singles are pairwise congruent modulo e_0 (to a_p, say); (b4) Q_ε(η) − Σ_(p∈T) p·e_p·η^(a_p) = −v for one (equivalently every) primitive e_0-th root of unity η. (The primes of 𝒱 with 1 ≤ i_p ≤ j_p play no part: the value at d is the value at d/p^(i_p).)
> (c) In particular, if d is a 𝒱-divisor (e_0 = 1): v_d exists iff the primes of T are flat and pairwise compatible, and then **v_d = v_1 + Σ_(p∈T) e_p·p**. Hence for every signing W_ε(D; 𝒱) = { v_1 + Σ_(p∈T) e_p·p : T a set of flat, pairwise compatible primes of 𝒱 }, and such a value is ≢ r (mod 2) iff #T is odd.
>
> **Corollary 2 (the family's law).** In Theorem 1 let 𝒱 be finite. (a) If the primes of 𝒱 are pairwise compatible, then (the set of flat primes, their signs) has the family's law, and E #{v ∈ W_ε(D; 𝒱) : v ≢ r} = K_fam(𝒱), coincidences and parities included. (Applied to the family's member itself this gives K_other(D_𝒱) = K_fam(𝒱) without the second text's Proposition P.) (b) In general E #{v ∈ W_ε(D; 𝒱) : v ≢ r} = N(𝒮) ≤ Σ over the odd sets T of pairwise compatible primes of ∏_(p∈T) f_p, where 𝒮 = (A_p)_(p∈𝒱) is the "system" of D and N is defined before Proposition 5.
>
> **Theorem 3 (the accounting with the single primes taken out). Given the base text's Lemma T (for (3.1)), and for (3.2), (3.3) also its Lemma X and Corollary Y and the first text's Lemma C (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p, and for (3.3) Road A's Lemma 1 (through Theorem 1 (a)).** Setting of Proposition S (D of shape (S11) on Z_L, L′, L″, D°, D\*, A_e, B_e, O_p, part_p = O_p + (1/2)Σ_i B_(p^i) as in Road A); 𝒫 the primes of L′; S ⊆ 𝒫 a finite set of primes ≥ 5 at which D has the single structure; 𝒱 = {3} ∪ S; an "S-divisor" is a divisor all of whose primes are in S. Then
> (3.1) K_other(D) ≤ E #{v ∈ W_ε(D; 𝒱) : v ≢ r} + Σ_(p∈𝒫∖S) part_p + Σ over the composite e | L′ that are not S-divisors of (A_e + B_e/2);
> (3.2) K_other(D) ≤ E #{v ∈ W_ε(D; 𝒱) : v ≢ r} + SQ(𝒫) − SQ(S) − (1/4)·Σ f_p over the p ∈ 𝒫 ∖ S without the single structure;
> (3.3) if moreover the primes of 𝒱 are pairwise compatible: **K_other(D) ≤ K_fam({3} ∪ S) + SQ(𝒫) − SQ(S) = SQ(𝒫) − G(S)**.
> (With S = ∅, (3.3) is the consequence K_other ≤ SQ(𝒫) of Road A's Theorem B, and (3.2) is the form in Road A's Corollary E. Inside S nothing is lost: the family's coincidences and its parities for 4, 6, … primes are in K_fam.)
>
> **Lemma 4 (terms that vanish; the brief's "composite values are lost: check"). Given the base text's Lemma T; for (a′), Road A's Lemma 1 (through Theorem 1 (a)); and, for the second half of (a) only, Road B's Corollary Y⁺ (2).** Same setting; q, x ∈ 𝒫 primes ≥ 5 with the single structure. (a) If b_1 or b_2 is a q-single ("q is incompatible with 3"), then q^(j_q+1) ∤ L″, so B_e = 0 for every e with v_q(e) ≥ j_q + 1; with Road B's Corollary Y⁺ (2), A_e + B_e/2 ≤ f_q f_y/4 for every e with exactly the primes q and y (y ≥ 5 any prime of 𝒫). **(a′) (the referee's, checked by me.)** If moreover y has the single structure, A_e = B_e = 0 for every e with exactly the primes q, y. (So Theorem 6 uses the first half of (a) and (a′), and not Road B.) (b) If q and x are incompatible, then A_e = B_e = 0 for every e with v_q(e) = j_q + 1 and v_x(e) = j_x + 1: every pattern with all ranks 1 that contains q and x has the term 0.

**Systems.** A *system* 𝒮 on a finite set 𝒱 of odd primes: for each p ∈ 𝒱 a set A_p of p − 1 elements of a ground set carrying independent uniform signs; flat, e_p, compatible as above; H the graph of the incompatible pairs; **N(𝒮) := E[number of different sums Σ_(p∈T) e_p·p over the sets T of flat, pairwise compatible primes with #T odd]**. For 𝒰 ⊆ 𝒱, N(𝒰) is N of the sub-system. If H has no edge, N(𝒮) = K_fam(𝒱). Every system is the system of a decoration on Z_(∏𝒱) (the element x has the residue t modulo p if it is the t-th single of p, and 0 otherwise), and then N(𝒮) = K_other of that decoration (Theorem 1 (c); every divisor is a 𝒱-divisor).

> **Proposition 5 (one prime against its neighbours).** For a system on 𝒱, q ∈ 𝒱, nb(q) the set of primes incompatible with q, R = 𝒱 ∖ {q}, R_0 = R ∖ nb(q):
> (\*) **N(𝒱) ≤ N(R) + N(R_0 ∪ {q}) − N(R_0)**, with equality if nb(q) = ∅. Also N(𝒰) ≥ K_fam(I) for every set I ⊆ 𝒰 of pairwise compatible primes.
> So N(𝒮) ≤ U(H), where U is defined by recursion on the graph alone: U = K_fam(𝒱) if H has no edge; otherwise U(𝒱) = min over the q with a neighbour of [U(R) + U(R_0 ∪ q) − max over the edgeless I ⊆ R_0 of K_fam(I)]. If all edges of H meet in one prime q ("a star"), N(𝒮) ≤ K_fam(𝒱 ∖ q) + K_fam(𝒱 ∖ nb(q)) − K_fam(𝒱 ∖ nb(q) ∖ q).
>
> **Theorem 6 (the number). Given the base text's Theorem 2 for the shapes other than (S11), its Lemma T, Lemma X and Corollary Y, the first text's Lemma C (through Road A's (P0), (P2)), Road A's Lemmas 1, 3 and Theorems A, B with its bound for Ω_p, and Road C's C1 (a) (the σ-formula, which the programs use for K_fam) and C1 (b):** with S_7 = {5, 7, 11, 13, 17, 19, 23}, for every decoration D on every odd modulus
>   **K_other(D) ≤ SQ − G(S_7) < 0.66088726098038062**,  G(S_7) = 350156715564427853/2^83 = 3.6205355808767…·10^(−8),
> hence **0.660887260980332245 < c\* ≤ K_odd < 0.66088726098038062: K_odd − c\* < 4.84·10^(−14)** (before: 3.62·10^(−8)). Equivalently K_other(D) ≤ K_fam(3, 5, …, 23) + (SQ − SQ(S_7)) for every D: what is left of the room is only the patterns that contain a prime ≥ 29, counted as in Road A's bound. (Intermediate forms, each by its own complete case list: SQ − G({5, 7, 11, 13}) = SQ − 19/2^29 < 0.66088726179548, room 8.2·10^(−10); SQ − G({5, 7, 11, 13, 19}), room 3.0·10^(−10); SQ − G({5, 7, 11, 13, 17, 19}) < 0.66088726098757, room 7.3·10^(−12).) By Theorem L the limit of β(m)·√m along odd m is √(2/π)·K_odd with K_odd in this interval.
>
> **Conjecture N (NOT proved; the brief's step (ii)).** For every system 𝒮 on a finite set 𝒱 of odd primes with 3 ∈ 𝒱: N(𝒮) ≤ K_fam(𝒱). (In words: no decoration made of singles that share elements beats the family on the same primes.) Proved here: when H has no edge (equality); and N(𝒮) ≤ U(H) (Proposition 5), which, with the deficits of Lemma 4, sufficed in every configuration of the case lists of Theorem 6 (U(H) alone exceeds K_fam(𝒱) for some graphs, for instance for the two edges 5–13 and 7–11 on {5, 7, 11, 13}: `ucheck.out`). Tested exactly: §3.
>
> **Theorem 7 (what is left). Given the same texts as Theorem 6: if Conjecture N holds, then K_other(D) ≤ c\* for every decoration D, that is K_odd = c\*.** No "parity for four or more primes" is needed for this: inside the set of single primes the parities are exact by Theorem 1, and outside it the deficit f_p/4 of Road A's Theorem A pays. More precisely, for every D of shape (S11) and every odd P ≥ 5, Conjecture N gives K_other(D) ≤ c\* + 0.008·(4/3)·2^(−P).

**Not proved.** Conjecture N, hence K_odd = c\*. Nothing new about the shapes other than (S11), about primes without the single structure (Road A's deficit f_p/4 is used as it is), or about the parity of even patterns outside the single primes (role T's part; not needed above). [Added after the second look: another instance has since claimed a proof of Conjecture N for every finite set of odd primes (`../../kodd4/n1/result.md`), which I have not read; by the referee's second look that statement, as stated, contains the hypothesis that the proof of Theorem 7 uses.]

## 2. Proofs

### 2.1 Theorem 1

**Lemma P (peeling one single prime).** Let D have the single structure at p (level j), d | L with d = p^(j+1)·d′, p ∤ d′. Let c_1, …, c_m be integers ≡ 0 (mod p^(j+1)), w_1, …, w_m integers, and R(X) = Σ_b ε_b X^b + Σ_k w_k X^(c_k). Let ζ be a primitive d-th root of unity, ζ = ω·η with ω of order p^(j+1) and η of order d′. Then for an integer v: **R(ζ) = −v iff (i) p is flat, (ii) the p-singles are pairwise congruent modulo d′, and (iii) R(η) − p·e_p·η^a = −v**, a being any p-single.

*Proof.* Put ϖ = ω^(p^j), a primitive p-th root of unity. Every exponent b occurring in R is ≡ 0 (mod p^j); if b ≡ t·p^j (mod p^(j+1)) then ω^b = ϖ^t. So R(ζ) + v = Σ_(t=0)^(p−1) ϖ^t·C_t with C_t ∈ ℚ(η): C_t = ε_(a_t)·η^(a_t) for t ≥ 1 (a_t the one element of the class t), and C_0 = v + R_0(η), R_0 the part of R with exponents ≡ 0 (mod p^(j+1)) (the weighted terms are all there). Since p ∤ d′, ϖ has degree p − 1 over ℚ(η) with minimal polynomial 1 + X + … + X^(p−1); so Σ ϖ^t C_t = 0 iff C_0 = C_1 = … = C_(p−1). For s, t ≥ 1, C_s = C_t means η^(a_t − a_s) = ε_(a_s)ε_(a_t) = ±1; η has odd order, so no power of it is −1: the signs are equal and a_s ≡ a_t (mod d′). That is (i), (ii) (p − 1 ≥ 2). Given them, R(η) = R_0(η) + (p − 1)·e_p·η^a, and C_0 = C_1 reads v + R_0(η) = e_p η^a, that is R(η) − p·e_p·η^a = −v. ∎

*Proof of Theorem 1.* (a) is Road A's Lemma 1 (second sentence), for the decoration D and the prime p. (b) *Lower levels.* Let m = ∏ p^(i_p) over the p ∈ 𝒱 ∖ T (there 0 ≤ i_p ≤ j_p), d = m·d′. Every element is ≡ 0 (mod m). For ζ of order d write ζ = ζ_1ζ_2 with ζ_1 of order m and ζ_2 of order d′ (m and d′ are coprime); then ζ^b = ζ_2^b for every element b, so Q_ε(ζ) = Q_ε(ζ_2): v_d exists iff v_(d′) does, with the same value. So let d = d′ = e_0·∏_(p∈T) p^(j_p+1).
*Induction.* Order T = {p_1, …, p_k}, write ζ = ω_1⋯ω_k·η_0 (ω_l of order p_l^(j_l+1), η_0 of order e_0), ζ_i = ω_(i+1)⋯ω_k·η_0, of order d_i := d/∏_(l≤i) p_l^(j_l+1), and R_i(X) = Σ_b ε_b X^b − Σ_(l≤i) p_l·e_(p_l)·X^(a_l) (a_l a p_l-single). Claim, for i = 0, …, k: Q_ε(ζ) = −v iff p_1, …, p_i are flat, for each l ≤ i the p_l-singles are pairwise congruent modulo d_l, and R_i(ζ_i) = −v. For i = 0 this is the definition. Step i → i + 1: if the conditions for l ≤ i hold, then for each l ≤ i the p_l − 1 ≥ 2 singles of p_l lie in one class modulo p_(i+1)^(j_(i+1)+1) (which divides d_l); every element is ≡ 0 modulo p_(i+1)^(j_(i+1)), and a class t·p^j (mod p^(j+1)) with t ≠ 0 holds one element only; so that class is the class of 0: a_l ≡ 0 (mod p_(i+1)^(j_(i+1)+1)). Hence Lemma P applies to p_(i+1), with the weighted terms −p_l e_(p_l) X^(a_l), the root ζ_i and d′ = d_(i+1), and gives the claim for i + 1. For i = k: Q_ε(ζ) = −v iff all p ∈ T are flat, the p_l-singles are pairwise congruent modulo d_l = e_0·∏_(l′>l) p_(l′)^(j_(l′)+1) for each l, and R_k(η_0) = −v, which is (b4).
*The congruences are (b2) and (b3).* If the p_l-singles are pairwise congruent modulo q^(j_q+1) for a later q ∈ T, they are ≡ 0 modulo q^(j_q+1) (as just shown), while the q-singles are not: A_(p_l) ∩ A_q = ∅; and they are congruent modulo e_0. Conversely, if A_p ∩ A_q = ∅, a p-single is not a q-single, so it lies in the class of 0 modulo q^(j_q+1) (every element is ≡ 0 modulo q^(j_q), and the other classes hold q-singles only); so with (b2) and (b3) the p_l-singles are ≡ 0 modulo every q^(j_q+1), q ∈ T ∖ {p_l}, and pairwise congruent modulo e_0, hence modulo d_l. (b4) for one η is (b4) for all: it says that Φ_(e_0) divides a polynomial with integer coefficients.
(c) e_0 = 1, η = 1: (b3) is empty and (b4) reads Σε_b − Σ_(p∈T) p e_p = −v, that is v = v_1 + Σ_(p∈T) e_p p. Every 𝒱-divisor falls under (a) (no value), or under (b) with some T; and for every set T of primes of 𝒱 the divisor ∏_(p∈T) p^(j_p+1) of L has exactly this T. p is odd, so v − v_1 ≡ #T, and v_1 ≡ r. ∎

*Proof of Corollary 2.* (a) The sets A_p are pairwise disjoint, so the events "p flat" are independent, each of probability 2·2^(−(p−1)) = f_p, and the signs e_p of the flat primes are independent and uniform; by Theorem 1 (c) the values of the other parity in W_ε are v_1 + the different sums over the odd T ⊆ F. (b) Theorem 1 (c) and the definition of N; the number of different sums is at most the number of odd sets T of flat pairwise compatible primes, and such a T (disjoint A_p) is flat with probability ∏f_p. ∎

### 2.2 Theorem 3 and Lemma 4

D has the single structure at 3 with j_3 = 0 (shape (S11)), and at p ≥ 5 exactly when D° has (the residues modulo p^(j+1) are the same). By the proof of the base text's Lemma T: a divisor d of L with 3 ∤ d has the value of D° at d; d = 3e has a value iff ε_1 = ε_2, e | L″ and D\* (with ε\*) has a value at e, the same value; 9 | d: none. So W_ε(D; 𝒱) = {values of D° at the S-divisors of L′} ∪ [ε_1 = ε_2]·{values of D\* at the S-divisors of L″}.

*(3.1).* Fix a signing and a value v ≢ r of V_ε(D) that is not in W_ε. (i) If v ∈ V_ε(D°): let e be the least divisor of L′ with v_e(D°) = v; e is not an S-divisor, and v is new at e for D°. If e = p^i is a prime power, then p ∉ S and v is one of the values of the other parity of D° met at powers of p (their expected number is O_p); otherwise e is composite, not an S-divisor, and the event is that of A_e. (ii) Otherwise ε_1 = ε_2 and v ∈ V_(ε\*)(D\*), v ≡ r − 1; the least e | L″ with v_e(D\*) = v is not an S-divisor (e = 1 is one), v is new at e for D\*: the event of B_e, e = p^i with p ∉ S or e composite and not an S-divisor. Different v give different pairs (decoration, e). Given ε_1 = ε_2 (probability 1/2), ε\* is uniform. Taking expectations gives (3.1).

*(3.2).* This is the bookkeeping of Road A's Theorem B with the S-divisors left out. A composite e with A_e + B_e > 0 is fully live for B°, with a pattern on the primes of e, different e having different patterns, and A_e·B_e = 0 ((P2), (α) there). If all ranks are 1, the pattern is the set U of the primes of e, U ⊄ S, #U ≥ 2, and A_e + B_e/2 ≤ w(U) (Lemma C; Corollary Y for two primes). If some prime p has rank ≥ 2, then p^(i_1(p)+1) | e and D° or D\* has a value at e, so p has not the single structure (Road A's Theorem A: with it no such e has a value), p ∉ S, and by Road A's Lemma 3 part_p ≤ (137/240)·f_p; give e to one such p; the patterns given to p add up to at most Ω_p ≤ 0.0214862·f_p (Road A). So for p ∈ 𝒫 ∖ S: part_p plus what is given to p is at most f_p, and at most (3/4)·f_p if p has not the single structure (Theorem A's (3/4)·f_p, or 137/240 + 0.0214862 < 3/4). Summing: the last two sums of (3.1) are at most Σ_(p∈𝒫∖S) f_p + Σ_(U⊆𝒫, U⊄S, #U≥2) w(U) − (1/4)Σ_(no single structure) f_p = SQ(𝒫) − SQ(S) − (1/4)Σ f_p.
*(3.3).* Corollary 2 (a) for D on Z_L and 𝒱 = {3} ∪ S. ∎

*Proof of Lemma 4.* (a) If q^(j_q+1) divided L″, then b_1 ≡ b_2 modulo q^(j_q+1) (L″ | b_1 − b_2); one of them is a q-single, so the other lies in the same class t·q^(j_q), t ≠ 0, which holds one element: impossible. So q^(j_q+1) ∤ L″, and B_e = 0 by definition for every e ∤ L″. Road B's Corollary Y⁺ (2): A_e ≤ f_q f_y/4 for e with exactly the two primes q, y ≥ 5. (If 1 ≤ v_q(e) ≤ j_q, every element of D° and of D\* is ≡ 0 modulo q^(v_q(e)), the value at e is the value at e/q^(v_q(e)), never new: A_e = B_e = 0.) (a′) (The referee's argument; checked by me line by line, and by exact counts in §3.) Let e have exactly the primes q, y, both with the single structure. If q or y sits in e above its level j + 1, D° has no value at e (Theorem 1 (a)); if below it (but ≥ 1), the value at e is that of a smaller divisor, never new. Otherwise e = q^(j_q+1)·y^(j_y+1), and by Theorem 1 (c) for D with 𝒱 = {q, y} a value of D° at e is v_1 ± q ± y ≡ v_1 ≡ r (mod 2), q and y being odd: it is not of the other parity. So A_e = 0 in every case; and B_e = 0 by (a), q being of type 3. (b) Theorem 1 (b) for D with 𝒱 = {q, x} and d = e (the value of D° at e), and with 𝒱 = {3, q, x} and d = 3e (the value of D\* at e): T contains q and x, which are not compatible, so there is no value at any signing. ∎

### 2.3 Proposition 5

Let Ω_R be the union of the A_p, p ∈ R, B = A_q ∩ Ω_R, c = q − 1 − #B. Write W_o(𝒰), W_e(𝒰) for the sets of sums over the odd, the even (∅ included) sets T of flat pairwise compatible primes of 𝒰. A set T ∋ q of pairwise compatible primes is {q} ∪ T′ with T′ ⊆ R_0. So W_o(𝒱) = W_o(R) ∪ [q flat]·(e_q q + W_e(R_0)) and

 #W_o(𝒱) = #W_o(R) + [q flat]·φ_(e_q), φ_s := #((s·q + W_e(R_0)) ∖ W_o(R)).

Given the signs on Ω_R, q is flat with sign s with probability [B has the constant sign s]·2^(−c). φ_s ≤ ψ_s := #((s·q + W_e(R_0)) ∖ W_o(R_0)), because W_o(R) ⊇ W_o(R_0); and ψ_s depends only on the signs of the A_p, p ∈ R_0, which are disjoint from A_q ⊇ B: it is independent of the event "B has the constant sign s", of probability 2^(−#B). So N(𝒱) ≤ N(R) + Σ_(s=±1) 2^(−(q−1))·E ψ_s. For the sub-system on R_0 ∪ {q}, where q has no neighbour, the same computation is exact (B = ∅, W_o(R_0) in both places): N(R_0 ∪ q) = N(R_0) + Σ_s 2^(−(q−1))·E ψ_s. Subtract: (\*); if nb(q) = ∅ then R_0 = R and (\*) is an equality. N(𝒰) ≥ K_fam(I): W_o(𝒰) ⊇ W_o(I) signing by signing. The recursion: bound N(R) and N(R_0 ∪ q) from above by U and N(R_0) from below; for a star at q, R and R_0 ∪ q and R_0 have no edge. ∎

### 2.4 Theorem 6 (a case list)

Let S_k be a finite set of primes ≥ 5 and D of shape (S11). Each q ∈ S_k is of one **type**: *ns* (q ∤ L′, or D has not the single structure at q); *3* (single structure, b_1 or b_2 is a q-single); *good* (single structure, compatible with 3). Let H be the graph of the incompatible pairs of good primes. For ANY set S′ of good primes, (3.2), Proposition 5 and SQ(𝒫) ≤ SQ(𝒫 ∪ S_k) ≤ SQ give

 K_other(D) ≤ SQ − [SQ(S′) − U(H[S′] with 3 added as an isolated vertex)] − Δ,

where Δ is a sum of **deficits**, each w(U) minus a bound for the term of one pattern U ⊄ S′ (all ranks 1) with U ⊆ S_k: every pattern at most once. The deficits used, for q ∈ S_k ∖ S′: *ns*: f_q/4, for the pattern {q} (Theorem A: part_q ≤ (3/4)f_q; if q ∤ L′ the pattern is absent from SQ(𝒫) and the deficit is f_q). *3*: f_q f_x/4 for each pattern {q, x} with x of type 3 or good, namely x ∈ S′, or x ∈ S_k ∖ S′ smaller than q and of type 3 or good (Lemma 4 (a′), the referee's: the term of such a pattern is 0, so the deficit is in fact f_q f_x/2, of which the lists claim the half, as before; against a prime x of type ns nothing is claimed any more, so that Road B is not used). *good, with the set nb of its neighbours in S′*: f_q f_x/2 for {q, x}, x ∈ nb, and f_q f_x f_y for {q, x, y}, x, y ∈ S′ with x or y in nb (Lemma 4 (b)). These patterns are pairwise different: a pattern claimed by q contains q, and otherwise only primes of S′, except the {q, x} claimed by a q of type 3 for a smaller x ∉ S′, which x does not claim. So with

 m(S_k) := min over the configurations (types; graph H on the good primes) of max over S′ ⊆ {good primes} of [SQ(S′) − U(H[S′]) + Δ],

**K_other(D) ≤ SQ − m(S_k) for every D of shape (S11).** `num2b.py` lists every configuration and every S′, in exact fractions: for S_k = {5, 7, 11, 13} (224 configurations), {5, 7, 11, 13, 19} (2,256) and S_6 = {5, 7, 11, 13, 17, 19} (50,912): **m(S_k) = G(S_k)**, the minimum being at the configuration "all good, no edge" (where S′ = S_k, U = K_fam, Δ = 0). (These are the lists with the deficit of type 3 as now stated, `num2b.py`, `num2b.out`, `num3b.py`, `num3b.out`: the same three minima, the same m_2 and the same group 2 as in the first form of the lists, `num2.py`, `num3.py`, which claimed f_q f_x/4 also against a smaller prime x of type ns, through Road B; their outputs are kept.) For S_7 = S_6 ∪ {23} the list has two groups (`num3b.py`). Group 1: the configuration of S_6 is not "all good, no edge"; then, forgetting 23, the bound is at least m_2 := the least bound over the 50,911 other configurations of S_6 = 41901570857/2^60 = 3.6344·10^(−8) (at "all good, one edge 17–19"), and m_2 > G(S_7). Group 2: S_6 all good without edge, and 23 is ns (G(S_6) + f_23/4), or 3 (G(S_6) + (f_23/4)·Σ_(x∈S_6) f_x), or good without neighbour (G(S_7)), or good with a nonempty set nb ⊆ S_6 of neighbours (63 cases): the larger of [S′ = S_6 with the deficits of 23] and [S′ = S_7 with the star bound of Proposition 5]: in all 66 cases at least G(S_7), with equality only for "good without neighbour". So m(S_7) ≥ G(S_7), which is all that the theorem needs. (Equality holds too, the referee's remark: G(S′) ≤ G(S_7) for every S′ ⊆ S_7, by (3.3) for the family's member on {3} ∪ S_7.)
The shapes other than (S11) are below 0.656564 (base text, Theorem 2). Numbers (`sqnum.py`, `kbig.py`, own code): SQ < 0.66088729718573642562058462; SQ − G(S_7) < 0.660887260980380616854; c\* ≥ K_fam(3, …, 61) = 0.660887260980332245908305934… (the family's value grows with the set of primes, Road C's C1 (b); the digits agree with Road C's K_61); difference < 4.8371·10^(−14). ∎

### 2.5 Theorem 7

Assume Conjecture N. Let D be of shape (S11) (the other shapes are below 0.656564 < c\*), 𝒫 the primes of L′, P ≥ 5 odd, S = {p ∈ 𝒫 : 5 ≤ p ≤ P, single structure}, Q = 𝒫 ∖ S = Q_1 ∪ Q_2 (Q_1: the primes ≤ P, which have not the single structure; Q_2: the primes > P). By (3.2), Corollary 2 (b) and Conjecture N for the system of D on {3} ∪ S:

 K_other(D) ≤ K_fam({3} ∪ S) + SQ(𝒫) − SQ(S) − (1/4)·Σ_(q∈Q_1) f_q.

Order Q = {q_1 < q_2 < …}, S_i = S ∪ {q_1, …, q_(i−1)}. Then SQ(𝒫) − SQ(S) = Σ_i f_(q_i)·ρ(S_i), ρ(Y) := ∏_(x∈Y)(1 + f_x) − (1/2)Σ_(x∈Y) f_x (the patterns that contain q_i and otherwise primes of S_i). On the family's side, by Road C's C1 (a): K_fam(𝒱 ∪ q) − K_fam(𝒱) = f_q·γ, γ = P_𝒱(∅) + (1/2)·Σ_(F≠∅) P_𝒱(F)·(σ(F ∪ q) − σ(F)). With c(X) := 2^(#X) − σ(X) ≥ 0 one has σ(F ∪ q) − σ(F) = 2^(#F) − (c(F ∪ q) − c(F)) ≥ 2^(#F) − c(F ∪ q), so for 𝒱 = {3} ∪ Y

 γ ≥ (1/2)P(∅) + (1/2)E 2^(#F) − (1/2)E c(F ∪ q) = (3/4)∏_Y(1 + f_x) + (1/4)∏_Y(1 − f_x) − (1/2)E c(F ∪ q) = ρ(Y) − (1/2)·Σ_(U⊆Y, #U odd ≥ 3) ∏_U f − (1/2)E c(F ∪ q).

With s := Σ_(p≥5) f_p < 0.15874: the middle term is at most (sinh s − s)/2 < 0.00034. c(X) is at most the number of unordered pairs of different subsets of X with equal sums; such a pair is a set M ⊆ X with an even number ≥ 4 of primes (all are odd and different), a split of M into two parts of equal sum, and any common part; for #M = 4 at most one split has equal sums (a + d = b + c and d = a + b + c exclude each other), for #M ≥ 6 at most 2^(#M−1). So E c(F ∪ q) ≤ ∏_(all odd p)(1 + f_p)·[e_3 + 2e_4 + 32·e_5 + 64·e_6 + …] with e_n the n-th elementary symmetric sum of the f_p over all odd primes (f_3 = 1/2): e_3 ≤ s²/4 + s³/6 < 0.00697, 2e_4 < 0.00072, 32e_5 < 0.000451, the rest < 0.00003; the product is < 1.7495 (base text §7); so (1/2)E c(F ∪ q) < 0.0072 and **γ ≥ ρ(S_i) − 0.008**. Hence SQ(𝒫) − SQ(S) ≤ K_fam({3} ∪ 𝒫) − K_fam({3} ∪ S) + 0.008·Σ_(q∈Q) f_q, and, since 0.008 < 1/4,

 K_other(D) ≤ K_fam({3} ∪ 𝒫) + 0.008·Σ_(q∈Q_2) f_q ≤ c\* + 0.008·(4/3)·2^(−P).

(Σ_(q>P) f_q ≤ Σ over the odd n ≥ P + 2 of 2^(−(n−2)) = (4/3)·2^(−P) because P is odd; for an even P the bound would be (8/3)·2^(−P).) P is an arbitrary odd number ≥ 5. ∎

## 3. Tests (programs of mine, from the definitions; exact; no failure in any run)

**The instrument.** `slib.py`: Q_ε(ζ_d) = −v is decided as in the definition (the remainder of Σ ε_b X^(b mod d) modulo Φ_d is the constant −v), for all 2^r signings; nothing is imported from other folders. Its self-check (`slib.out`) reproduces (1, 1/2) for {1, 2} on Z_3, (17/16, 5/8) for {3, 5, 6, 9, 10, 12} on Z_15, 1/32 for {1, 2, 3, 7, 9, 11} on Z_15, (277/256, 337/512) for the twelve elements on Z_105 and 5/8 for {1, 2, 3, 9} on Z_15.

**Theorem 1, signing by signing** (`t1.py`; `t1_sq.out`, `t1_deep.out`, `t1_out.out`; 480 s each). Random decorations with the single structure at the primes of a set 𝒱 (singles disjoint, shared at random, or nested), levels j_p ≥ 0, on Z_15 … Z_1575 (squarefree; with prime powers; with primes outside 𝒱 carrying few residues, zeros, or several elements in each class); for EVERY divisor d and EVERY signing the existence and the value of v_d are compared with (a), (b): **113,852 decorations (19,044 + 62,206 + 32,602), 1,079,801 pairs (decoration, divisor), 0 failures.** By kind of pair: #T = 0: 282,724 (a value at some signing in 208,179); #T = 1: 343,177 (317,576), and 90,816 where the singles are not congruent modulo e_0 (no value, as predicted); #T = 2: 46,997 compatible and congruent (46,179), 148,178 incompatible (no value), 5,216 not congruent; #T = 3: 5,345 (5,333), 35,049 incompatible, 116 not congruent; #T = 4: 2,656, all incompatible; a level ≥ j_p + 2: 119,527 (no value). Pairs with e_0 > 1: 313,012 (a value in 87,436, so (b3), (b4) were met with values); pairs with a prime of 𝒱 at a level 1 ≤ i_p ≤ j_p: 114,088. Largest sizes: 16 elements (Z_165, Z_195, Z_385, Z_455), 15 (Z_105, Z_315, Z_525, Z_735, Z_1155, Z_1365, Z_1575).
*Corollary 2 on whole decorations* (same runs): of the 54,248 decorations in which every prime of L is in 𝒱 and 3 ∈ 𝒱 (11,076 + 43,172), K_other counted from the definition equals K_fam(𝒱) in 34,613 (among them every one with pairwise disjoint singles: a difference there would have been printed as a failure), is below it in 19,635 and above it in none.

**Theorem 3 on whole decorations of shape (S11)** (`t3.py`, `t3_7.out`; 300 s): 15,351 decorations of at most 15 elements on Z_(3M), M ∈ {25, 35, 55, 65, 125, 175, 245, 275, 385}, with S of 0, 1, 2 primes (6,542, 6,513, 2,296; in half of the cases S is made smaller than the set of single primes), the other primes of M with few residues, zeros, several elements in a class, or pairs: [W] E#{other-parity values at the divisors made of 3 and S} = K_fam({3} ∪ S) exactly; [ACC] (3.1) with the true terms O_p, A_e, B_e counted from D° and D\*; [T3] (3.3): **0 failures**; equality in (3.3) in 7,038; 2,149 positive composite terms with a prime outside S. Lemma 4 (b) is the kind "incompatible" of the runs of `t1.py` (185,883 pairs, 3 among the primes in many); Lemma 4 (a)'s first statement is three lines; its second is Road B's.

**Lemma 4 (a′), the referee's, by exact counts** (`t6.py`, `t6_31.out`; 150 s; added after the report): decorations of shape (S11) of at most 16 elements on Z_(3M), M ∈ {35, 55, 77, 175, 245, 275, 385}, with the single structure at two primes q, y of M (levels j ≥ 0), b_1 or b_2 a q-single: 8,135 decorations (y of type 3 too in 5,028, y good in 3,107; q and y sharing a single in 6,062), 10,988 pairs (decoration, e with exactly the primes q, y), D° having a value at e for some signing in 3,493 of them: **A_e = B_e = 0 in all**. Control (q and y good and compatible, b_1 ≡ b_2 modulo M): 1,040 decorations, 1,486 pairs; B_e > 0 in 1,040 and A_e > 0 in none, so the program does see a positive term where there is one. **The case lists with the deficit of type 3 claimed only against primes with the single structure** (`num2b.py`, `num3b.py`): m(S_k) = G(S_k) for {5, 7, 11, 13} (224 configurations), {5, 7, 11, 13, 19} (2,256) and S_6 (50,912), each at "all good, no edge"; m_2 = 41901570857/2^60 at the one edge 17–19; group 2 as before (66 cases, none below G(S_7)): the same numbers as in the first form.

**Systems** (`sys2.py`: E[N] exactly, by inclusion and exclusion over the sets of flat primes; `sysdec.py`: the link to decorations).
*The link to decorations* (`sysdec.py`, `sysdec.out`; 100 s): for 5,638 random systems on ten sets of primes ({3, 5}, {3, 7}, {5, 7}, {3, 5, 7}, {3, 5, 11}, {3, 5, 13}, {3, 7, 11}, {3, 11, 13}, {5, 7, 11}, {3, 5, 7, 11}; 5,059 of them with a shared single; at most 16 elements, up to two zeros added), K_other of the decoration, counted from the definition over all signings, equals E[N] of the system: no difference.
*Conjecture N*: every system on {3, 5} (2 systems with a shared element), {3, 5, 7} (39), {5, 7, 11} (174), {3, 5, 11} (39), {3, 5, 11, 13} (6,316; the first set with a coincidence) (`sys2_exh_small.out`, `sys2_exh_3_5_11_13.out`; all complete), and random systems (repetitions are possible) on {3, 5, 7, 11, 13} (112,485 evaluations), {3, 5, 11, 13, 19} (37,132), {3, 5, 7, 11, 13, 17} (12,250) and {3, 5, 7, 11, 13, 19} (12,217) (`sys2_rand_*.out`): **180,654 systems with a shared element, none above the family**; equal to it only the two on {3, 5}. The nearest: −1/512 on {3, 5, 7} (A_3 ⊂ A_5 ⊂ A_7), −5/2^23 on {3, 5, 11, 13} (11 and 13 share one element), −337/2^29 on {3, 5, 7, 11, 13} (the same), −321/2^37 on {3, 5, 11, 13, 19} (13 and 19 share one element), −21635/2^41 on {3, 5, 7, 11, 13, 17} (13 and 17 share one element), −346127/2^47 on {3, 5, 7, 11, 13, 19} (13 and 19 share one element).
*Proposition 5* (`sys3.py`): (\*) for every prime of 11,286 random systems on {3, 5, 7, 11} and 19,547 on {3, 5, 11, 13}: 123,332 cases, 0 failures (26,477 without neighbour: equality, as it must be; strict inequality in 7,084 of the others, all on {3, 5, 11, 13}).

*The case rule of Theorem 6 against exact values* (`t5.py`; `t5_5_7_11.out`, `t5_5_7_11_13.out`, `t5_5_11_13_19.out`): for random systems on {3} ∪ S_k (types 3 and good, any graph; no type ns), E[N], which is K_other of a decoration with 𝒫 = S_k, is compared with SQ(S_k) − max over S′ of [SQ(S′) − U(H[S′]) + deficits], the rule of 2.4 with the recursion U and the deficits of the types 3 and good: 50,061 systems on S_k = {5, 7, 11}, 32,213 on {5, 7, 11, 13}, 33,501 on {5, 11, 13, 19}: **115,775 systems, 0 failures**; equality in 35,979, also in configurations with a defect (for instance one edge 7–11 on {5, 7, 11, 13}), so the rule has no slack to give there. Up to four primes of type 3 and up to six edges occurred.

**The numbers** (exact fractions). `num.py` (`num.first-form.out`: only its first two blocks are used): K_fam from the definition (signs and odd subsets listed) equals the σ-formula and the texts' fractions for (3, 5), (3, 5, 7), (3, 5, 7, 11), (3, 5, 11, 13) = 21058579/33554432, (3, …, 13) = 354788671/536870912, and the two agree on (3, …, 19); G({5}) = G({5, 7}) = G({5, 7, 11}) = 0, G({5, 11, 13}) = 2^(−25), G({5, 7, 11, 13}) = 19/2^29, G(S_6) = 166934622757/2^62, G(S_7) = 350156715564427853/2^83. `num2.py` (`num2_4_5.out`, `num2_6.out`) and `num3.py` (`num3.out`): the first form of the case lists of 2.4; the lists as 2.4 now states them are `num2b.py`, `num3b.py` (above). `sqnum.py`: SQ between 0.66088729718573642562058461 and …462 (primes to 97, tail as in Road C's 2.2; Road C has the same digits). `kbig.py`: K_fam(3, …, 61) = 0.660887260980332245908305934237 (Road C's K_61 has the same digits).

**What the referee's tests add to this reach, by its report** (`../report-referee-s.md`, its sections 3 and 4; its programs are in `../referee-s/`; I have not run them, and the numbers are copied from the report). *Theorem 1*: “65,259 decorations, 675,385 pairs (decoration, divisor)”, among them a run with three compatible primes (“684 | 8,278 | up to 20 elements; 684 pairs with #T = 3”) and a run with **four compatible primes** (“14 | 280 | 22 elements, all 2^22 signings; 7 on Z_1155, 7 on Z_3465”): “The 7 on Z_1155 are the family's member, the only such decoration there. All 14 pairs with #T = 4 had values in 16 signings each, as predicted.” My runs had no four compatible primes. *(3.1) with the true terms*: “14,969 decorations of shape (S11), 28,799 cases (decoration, S)”, “Equality in all but 2 cases.”; “Lemma 4 (b) on the true terms: 2,292 cases. Lemma 4 (a): 7,359 cases. My stronger form (term 0): 2,638 cases.” *(3.2), Corollary 2 and the case rule on real decorations*: “32,164 decorations of shape (S11), up to 18 elements, on Z_(3^a·M) with M from 5 to 385”; “(3.2): 59,980 cases (decoration, S); equality in 12,180.”; “By kind: 24,966 decorations with a prime of type ns (which the author's rule test did not have), 11,936 with one of type 3, 654 with an edge, 520 with two or more good primes and no edge.” *The case lists, recomputed with a program of its own*: the three full lists (224, 2,256 and 50,912 configurations) have the least bound G(S_k) at “all good, no edge”, and the least over the other configurations is 169/2^28 (edge 11–13), 1349929/2^45 (edge 13–19) and 41901570857/2^60 (edge 17–19, “the text's m_2”); “S_7, group 2. 66 cases, each as the maximum over all S′. The least is G(S_7), at "good, no neighbour" only. Among the 63 neighbour sets the least is at {19}, above G(S_7) by 2.3718·10^(−12).”; “S_7, sample of the full list. 32,834 random configurations (repetitions possible), none below G(S_7). The full list (2^21 graphs on seven good primes alone) was not enumerated.”; “Lists with the type-3 deficit restricted as in change 1. Same minima for all three lists and group 2.” *Systems*: “Proposition 5 (\*): 32,575 cases (system, q) on 7,413 random systems over {3,5,7,11}, {3,5,7,11,13}, {3,5,11,13,19}. No system above K_fam.”; “Case rule against exact N: 4,914 systems on {3,5,7,11,13}, 4,522 on {3,5,11,13,19}, 404 on {3} ∪ S_6.” *Its limits* (its section 5, in its words): “The full S_7 list: only the two groups and a random sample.”; “No decoration with a coincidence (28 elements or more) was counted by signings.”; “Theorem 1 with four compatible primes: only on Z_1155 and Z_3465.”; “No type ns at primes above 11 on real decorations.”

**Not tested by counting.** (1) Theorem 6 near its constant: a decoration with a coincidence has at least 28 elements (Z_2145), beyond my lister; there the theorem is tested through Theorem 1 (to 16 elements), through (3.1) (to 15), and through the exact law of the systems. (2) Theorem 1 with four pairwise compatible primes in T (needs 22 elements, 2 + 4 + 6 + 10; not tested by me; the referee has since tested it on Z_1155 and Z_3465, by its report, above), and with primes ≥ 13 beyond Z_195, Z_455, Z_1365. (3) The case list itself is a program; its rule was tested against exact values of systems on at most five primes (`t5.py`), without the type ns and not at the primes 17, 19, 23, and not against the lists' own enumeration (that every configuration is visited). (4) Theorem 7's constants (hand arithmetic). (5) Road B's Corollary Y⁺ (2), used in the deficit of type 3, and Road A's bounds: not retested here.

## 4. What is used from the texts, and whether I read its proof

- **Base text** (`../../kodd/result.final.md`; §1 to §8 read once): the identity of **Lemma T** and its proof (read; I use the three cases 3 ∤ d, 3 ∥ d, 9 | d); **Proposition S's accounting** with (α) (Lemma X) and the bounds of composite terms (Lemma C of the first text, Corollary Y), through Road A's (P0), (P2) (proofs of Lemma X and Lemma Y read once, not checked; Lemma C's proof not read); **Theorem 2** for the shapes other than (S11) (statement only; not checked): Theorems 6 and 7 need "below c\*" there. §7's bound ∏(1 + f_p) < 1.7495.
- **Road A** (`../../kodd2/a/result.md`; read whole once): **Lemma 1** (proof read; it is Theorem 1 (a)); **Theorem A** (inequality, the (3/4)·f_p, and "with the single structure no e with p^(i_1+1) | e has a value"; proof read once); **Lemma 3** and the **bookkeeping of Theorem B** with Ω_p ≤ 0.0214862·f_p (proof read once; the number not recomputed); the definition of SQ(𝒫) and its monotonicity. Its §6 remark (unproved there) is the seed of Theorem 1: see §5.
- **Road B** (`../../kodd2/b/result.md`; only its §1 read): **Corollary Y⁺ (2)** (P(v_d new at d, v_d ≢ r) ≤ f_p f_q/4 for d with exactly two primes ≥ 5); **proof NOT read**. It now enters only the second half of Lemma 4 (a), which no other statement uses: in Theorem 6's case list (2.4) the deficit of the type 3 rests on the referee's Lemma 4 (a′) (Theorem 1 (c) and a parity), so **Theorems 6 and 7 do not depend on Road B**. (As returned, the list used Corollary Y⁺ (2) for that deficit.)
- **Road C** (`../../kodd2/c/result.md`; §1, §2, §6 read): C1 (a) (the σ-formula; recomputed from the definition on eight sets) and C1 (b) (monotonicity of the family; proof read) for c\* ≥ K_fam(3, …, 61); its enclosures of c\* and of U_∞ = SQ only for comparison with mine.
- The second text's Lemma S is not used: Lemma P proves what is needed (with weights). From memory: ℚ(η) and a primitive p-th root for p ∤ ord(η) (degree p − 1); e_n ≤ s^n/n!.

## 5. Whose is what

- **The brief's** (the coordinator's; "unchecked" by its own word): the road (i) to (iv); the form of the value v_1 + Σ e_p·p "exactly when every p | e is flat and some further condition holds"; the expectation that shared elements lose composite values; the limit argument (iv); the expansion of the room. Theorem 1 proves (i) and names the further condition (pairwise compatible); Lemma 4 is its "check"; Theorem 7 is (iv) made a proof given (ii); (ii) is Conjecture N, not proved.
- **Road A's §6 remark** (unproved and untested there, by its own word): "a value at a divisor e in which both sit at their first live level forces (Lemma S at p …) the p − 1 single elements of p to have equal signs and to be congruent modulo the part of e prime to p; if their common residue modulo q^(j_q+1) were not 0, they would be p − 1 ≥ 4 elements in a class that holds one". **That is the mechanism of Theorem 1**; steps (i), (ii) of Lemma P and the "class that holds one" argument are in that remark. Road A's Lemma 1 is Theorem 1 (a). Road A's Theorems A, B and Road C's C4 are the rigidity that Theorem 6 uses.
- **The base text's**: Lemma T is Lemma P for p = 3 without weights (D\* is "D with the singles of 3 replaced by one element of sign −e_3"); Proposition B's description of the family (Corollary 2 (a) gives it again).
- **Mine, as far as I can see from what I read**: Lemma P with the weighted term −p·e_p·η^a and the induction; the "if and only if" of Theorem 1 with compatibility and with e_0 > 1; Corollary 2; Theorem 3 (taking the single primes out of the accounting, so that coincidences and even patterns inside S cost nothing); Lemma 4; systems, Proposition 5 and the recursion U; the case list and Theorem 6; the reduction of Theorem 7 and the statement of Conjecture N; the programs and tests. I searched the texts for none of these beyond the places named; a referee should not take "mine" for more than that. (Whether a decoration with shared singles can beat the family is also role U's question; I did not read U's folder.)
- **After the referee's report: the two other texts of this round, and whose Lemma 4 (a′) is.** Lemma 4 (a′) is the referee's. Two other instances (roles U and T; `../u/result.md`, `../t/result.md`) wrote on the same question at the same time; by the coordinator's word the three texts were written without sight of each other (all three from the same common brief, which has the road (i) and points to Road A's §6 remark). What follows is the referees' comparison of STATEMENTS, not mine and not a comparison of proofs: section 6 of the report on this text (`../report-referee-s.md`, on U's text) and section 6 of the report on T's text (`../report-referee-t.md`, on all three); after the reports I read the head and the definitions of U's text and the first lines of T's numbered statements, and no proof of either. **All three state the same structure at the single primes.** In the words of the report on T's text: “T (Theorem 5, Corollary 6), S (Theorem 1 (c)) and U (U1 (c)) all state: the value is v_1 + Σ_(p∈T) e_p·p, exactly when every p ∈ T is flat and no element is a single of two primes of T. T calls this "aligned", S "compatible", U "unshared".”; “T says "new", S and U say "exists".”; “T and S allow levels j_p; U has level 0 only.”; “S also treats divisors with a part outside the single primes (its (b3), (b4)); T does not.” In the words of the report on this text: “U1 (c) is Theorem 1 (c) at level j = 0 on squarefree products”; “U1 (b) is Lemma P at level 0 without weights; the two conditions are the same identity.”; “S is more general: levels j_p ≥ 0, and several primes with a part e_0 > 1 in one statement.”; “U2 is S's "Systems" paragraph with Corollary 2”; “U5 for a single edge and S's star bound are the same expression; I checked the algebra.” (by the report on T's text, T's form for one shared pair is the same number too). The accounting, in the words of the report on T's text: “T's Proposition 7 and S's (3.2), (3.3) have the same form. T has NC(𝒫) − NC(S) where S has SQ(𝒫) − SQ(S). T's is smaller, by half the weight of the even patterns of four or more primes not inside S. Only T has that parity (its Theorem 2).” The number, in the words of the report on this text: “S: K_fam(3..23) + SQ − SQ(S_7) < 0.660887260980380617, room 4.84·10^(−14).”, “U8 (b): B_23 < 0.660887260980380652, room 4.85·10^(−14).”, “The main terms are identical.”, “They are consistent; S's is the smaller.”; and “U8 (c) reaches 29: K_odd − c\* < 9.6·10^(−15). S has no statement there.” The reduction: “S's Theorem 7 needs Conjecture N for every finite set of odd primes containing 3, and nothing else.”; “U8 (e) needs the same inequality only for initial segments {3, …, P}, plus an estimate (B_P − c\* < f_(P′)/4) that it does not prove for all P.”; “Only in U: the maximum on moduli with a given set of primes (U3, U6), and U8 (d).” So, of what the point above calls mine: the structure statement at the 𝒱-divisors (Theorem 1 (c)), the description of a decoration that is single at every prime of its modulus (Corollary 2 with the paragraph on systems), the bound for one shared pair, and a bound for K_odd of this size with the primes to 23, are each also in at least one of the two other texts, written in the same hour; by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is not in T's text; in U's text it is there for one single prime at level 0 (its U1 (b)); for several primes in one statement, and with levels, it is in this text only. Of the rest of that list, the report on this text sets two items against U's text: Lemma P (U1 (b) is it at level 0 without weights, so the weights are here only) and Theorem 7 (U8 (e) is a different reduction, quoted above). The others ((3.1), Proposition 5 with several neighbours and the recursion U, the case lists) the referees did not set against the other texts item by item, and I have not either.

## 6. What I am least sure of, in the order in which a referee should attack

1. **Theorem 6's case list (2.4)**: that the configurations are all (three types; any graph on the good primes); that the deficits claimed by different primes concern different patterns; the deficit of type 3 (Lemma 4 (a) with Road B's Y⁺ (2), unread); the treatment of a prime that does not divide L′; the recursion U in `num2.py` (the lower bound for N(R_0) by an edgeless subset); and the two groups for the prime 23 in `num3.py` (that forgetting 23 is allowed in group 1). The programs were written in minutes and read once; an earlier form of the list was wrong (§7). If only the list for {5, 7, 11, 13} is trusted, the theorem still gives K_odd − c\* < 8.2·10^(−10).
2. **(3.2)**: that Road A's bookkeeping survives when the S-divisors are taken out: that a prime of rank ≥ 2 is never in S, and that the terms left are exactly the patterns U ⊄ S.
3. **(3.1)**: the split of the values of D into those met at 𝒱-divisors and the others, through Lemma T.
4. **Theorem 1**, the induction: that the weighted elements a_l are ≡ 0 modulo the next prime's p^(j+1) (this uses p_l − 1 ≥ 2 singles in one class), and the equivalence with (b2), (b3). Tested signing by signing, but with at most three compatible primes in T.
5. **Proposition 5**: the independence of ψ_s and "B has the constant sign s".
6. **Theorem 7**: the constant 0.008 (hand arithmetic; anything below 1/4 does), and the formula for γ.
7. **Conjecture N** is not proved; the tests reach six primes. The recursion U(H) is not always ≤ K_fam: with 3 kept isolated it exceeds K_fam for 2 of the 63 graphs with an edge on {5, 7, 11, 13} (the largest excess, 224193/2^29, at the two edges 5–13, 7–11) and for 1,690 of the 32,767 on S_6 (`ucheck.py`, `ucheck.out`); so Proposition 5 alone does not prove Conjecture N even on these primes. In the case lists those graphs are covered by the deficits of Lemma 4.

## 7. What I tried that failed

- **A proof of Conjecture N by "making one prime fresh at a time".** With (\*) it would follow from: the gain of a fresh prime q, N(𝒮 + q) − N(𝒮), does not decrease when the system is enlarged. That is false for systems: R_0 = {3, 11} compatible, y = 19 sharing an element with 3 and one with 11, q = 5 fresh: the gain of 5 on R_0 is f_5·(1 + f_3 f_11), and on R_0 ∪ {19} it is smaller by f_5·P(3, 11, 19 flat with sign +), because 5 + 3 + 11 = 19 (by hand; not run). For the family alone (no shared elements) the same monotonicity, K(R ∪ q) − K(R) ≥ K(R_0 ∪ q) − K(R_0), held in the 152 triples on {3, 5, 7, 11} and {3, 5, 11, 13} that `sys3.py` lists; for sets of integers in general the number of subset sums is not supermodular ({0, 2, 4, 6, 8} with steps 1 and 3), and I have no proof for primes.
- **Choosing a maximal set of pairwise compatible single primes and paying the others by deficits only**: fails for two large incompatible primes close to each other (59 and 61: the lost patterns weigh about f_61·f_59/2 = f_61·2^(−58), while 61 is a sum of three different odd primes in 13 ways, each a coincidence of the family of weight about f_61·2^(−55)/8: a rough count of mine, not a computed loss); the bound must see the coincidences of D itself there, which is Conjecture N. In the list of Theorem 6 the pairs 17–19 and 19–23 are of this kind and are settled by the star bound of Proposition 5.
- **A first form of the case list** (`num.py`, function `best_bound`) took the minimum over the sets S′ instead of the maximum and gave nothing beyond {5, 7, 11, 13}; its output is kept as `num.first-form.out`, and only the checks of K_fam and the table of G(S) in it are used.
- A full list for S_7 in one run (2^21 graphs) is beyond a quarter of an hour in Python; hence the two groups.
- Not attempted: the parity of even patterns outside the single primes; anything on the other shapes; a list of signings of a decoration with a coincidence.

## 8. Files (all in `/home/agent3/lean/lift-check/even/kodd3/s/`; nothing outside it was written; nothing is left running)

`slib.py`, `slib.out` (values from the definition); `t1.py`, `t1_sq.out`, `t1_deep.out`, `t1_out.out` (Theorem 1); `t3.py`, `t3_7.out` (Theorem 3); `sys2.py`, `sys2_exh_small.out`, `sys2_exh_3_5_11_13.out`, `sys2_rand_3_5_7_11_13.out`, `sys2_rand_3_5_11_13_19.out`, `sys2_rand_3_5_7_11_13_17.out`, `sys2_rand_3_5_7_11_13_19.out` (Conjecture N); `ucheck.py`, `ucheck.out` (the recursion U against K_fam on every graph); `sysdec.py`, `sysdec.out` (systems against decorations); `sys3.py`, `sys3_3_5_7_11.out`, `sys3_3_5_11_13.out` (Proposition 5); `t5.py`, `t5_5_7_11.out`, `t5_5_7_11_13.out`, `t5_5_11_13_19.out` (the case rule against exact values); `num.py`, `num.first-form.out`; `num2.py`, `num2_4_5.out`, `num2_6.out`, `num3.py`, `num3.out` (the case lists); `sqnum.py`, `sqnum.out`, `kbig.py`, `kbig.out` (SQ and K_fam(3, …, 61)); `part1.md`, `part2.md`, `part3.md` (the pieces of the text as returned); `result.as-returned.md` (the text as returned; the coordinator's copy, untouched); `num2b.py`, `num2b.out`, `num3b.py`, `num3b.out` (the case lists with the deficit of type 3 claimed only against primes with the single structure); `t6.py`, `t6_31.out` (Lemma 4 (a′) by exact counts); `edit_after_referee.py` (which made the changes of §9 and wrote their list from the same strings); `quotecheck.py` (which looks up every quotation of the added parts in the two reports); `result.md` (this text). I did not open the files whose names begin with `expect` or `score`, nor the folders `t/` and `u/`.


## 9. Changes after the referee's report

One fresh instance refereed the text as returned (`result.as-returned.md`; its report: `../report-referee-s.md`; its programs: `../referee-s/`). Below is every change made after its report: the place, the old wording, the new wording, and which of its eight changes (or which instruction of the coordinator) it answers. No statement of a theorem, no constant and no proof step was changed beyond what the referee required: Lemma 4 has the new part (a′), which is the referee's; the deficit of the type 3 in the case list rests on it and is claimed only against primes with the single structure (the lists were rerun: the same numbers); Theorems 3 and 6 and Lemma 4 say what they are given; Theorem 7 has "odd P"; one number of 2.5 is 0.000451 for 0.00045; m(S_7) = G(S_7) is written as ≥ with the remark that gives equality. This list is written by `edit_after_referee.py` from the strings with which it made the changes. The referee has read the changes in a second look (28 November 2026): all eight made, nothing else changed, the proof of Lemma 4 (a′) right; its verdict: pass with sentences to replace, which are made.

**Required changes that I did not make:** none. I agree with all eight; change 1 I checked line by line (2.2, the proof of (a′)) and by exact counts (§3) before taking it.

**Left as they were:** §6 ("least sure") and §7, which are the record of the text as returned; in §6, item 1's doubt about Road B's Y⁺ (2) is now answered by Lemma 4 (a′), and its other doubts (that the configurations are all, that the claimed patterns differ, the recursion U, the two groups for 23) by the notes in section 1 of the referee's report and its recomputation of the lists. The counts of §3, which are of my runs. The head's first sentence (the time of writing of the text as returned). `num.first-form.out`, `num2_4_5.out`, `num2_6.out`, `num3.out` (the first form of the lists).

**1. Head, "Status", second sentence.** The coordinator's instruction that came with the report.

Old:
```
Refereed by nobody; nothing in Lean;
```
New:
```
Refereed by one fresh instance (the next paragraph); nothing in Lean;
```

**2. Head, "Status", what the proofs stand on.** Referee, change 1.

Old:
```
they stand on the base text (`../../kodd/result.final.md`), on Road A (`../../kodd2/a/result.md`) and, at one place, on Road B's Corollary Y⁺ (whose proof I did not read); §4 says exactly what is used.
```
New:
```
they stand on the base text (`../../kodd/result.final.md`) and on Road A (`../../kodd2/a/result.md`); Road B's Corollary Y⁺ (whose proof I did not read) is no longer used by Theorem 6 or Theorem 7, because the referee's Lemma 4 (a′) replaces it in the case list (it remains only in the second half of Lemma 4 (a), which nothing uses); §4 says exactly what is used.
```

**3. Head, a new paragraph after "Status".** The coordinator's instruction that came with the report.

Old:
```
(nothing; added after: and proved here only in special cases.)
```
New:
```
**Refereed.** One fresh instance refereed the text as returned (`result.as-returned.md`) on 28 November 2026, briefed to assume that it is wrong (its report: `../report-referee-s.md`; its programs: `../referee-s/`). Its verdict, in its words: “I found no gap, no wrong step and no decoration or system that breaks a claimed bound. The case lists recompute to the same fractions with a program of my own, and every exact test passed. Two changes are required (one a dependence that can be removed, one a wrong exponent in Theorem 7); the rest is wording.” What it did not read or check is in section 5 of its report; in short, in its words: “The cited texts were not refereed again. I read the statements used, and the proofs of Lemma T, Proposition S, and Road A's Lemmas 1 to 3 and Theorems A, B once.”; “Road B's Corollary Y⁺ (2): statement only.”; “I did not read `t1.py`, `t3.py`, `sys3.py`, `sysdec.py`, `num.py` or the `part*.md` files, and I reran none of the author's runs.”; “The full S_7 list: only the two groups and a random sample.”; “No decoration with a coincidence (28 elements or more) was counted by signings.”; “Theorem 1 with four compatible primes: only on Z_1155 and Z_3465.”; “No type ns at primes above 11 on real decorations.”; “Twice a short trial run of mine (15 s and 20 s) ran as a fourth process beside three; all other runs kept to three.” It required eight changes. All eight are made and are listed in the new last section, “Changes after the referee's report” (§9: each with its place, the old wording and the new wording). Its change 1 is an argument of its own (Lemma 4 (a′), which frees Theorem 6 of Road B); I checked it line by line and by exact counts, reran the case lists with it (the same minima), and took it into the text, marked as the referee's. **The referee has not yet read the changes.**
```

**4. §1, Theorem 3, a "Given" line.** Referee, change 3 (the line is my wording; the referee names what (3.2) uses).

Old:
```
> **Theorem 3 (the accounting with the single primes taken out).** Setting of Proposition S
```
New:
```
> **Theorem 3 (the accounting with the single primes taken out). Given the base text's Lemma T (for (3.1)), and for (3.2), (3.3) also its Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p.** Setting of Proposition S
```

**5. §1, Theorem 3, its parenthesis.** Referee, change 6.

Old:
```
> (With S = ∅ this is Road A's Theorem B. Inside S nothing is lost:
```
New:
```
> (With S = ∅, (3.3) is the consequence K_other ≤ SQ(𝒫) of Road A's Theorem B, and (3.2) is the form in Road A's Corollary E. Inside S nothing is lost:
```

**6. §1, Lemma 4, a "Given" line.** Referee, change 3.

Old:
```
> **Lemma 4 (terms that vanish; the brief's "composite values are lost: check").** Same setting; q, x ∈ 𝒫 primes ≥ 5 with the single structure. (a)
```
New:
```
> **Lemma 4 (terms that vanish; the brief's "composite values are lost: check"). Given the base text's Lemma T; and, for the second half of (a) only, Road B's Corollary Y⁺ (2).** Same setting; q, x ∈ 𝒫 primes ≥ 5 with the single structure. (a)
```

**7. §1, Lemma 4, the new part (a′).** Referee, change 1 (its sentence, word for word, after the label; the label and the sentence after it are mine).

Old:
```
(y ≥ 5 any prime of 𝒫). (b) If q and x are incompatible
```
New:
```
(y ≥ 5 any prime of 𝒫). **(a′) (the referee's, checked by me.)** If moreover y has the single structure, A_e = B_e = 0 for every e with exactly the primes q, y. (So Theorem 6 uses the first half of (a) and (a′), and not Road B.) (b) If q and x are incompatible
```

**8. §1, Theorem 6, its "Given" line.** Referee, changes 1 and 3.

Old:
```
Given the base text's Theorem 2 for the shapes other than (S11), Road A's Lemmas 1, 3 and Theorems A, B, and Road B's Corollary Y⁺ (2):**
```
New:
```
Given the base text's Theorem 2 for the shapes other than (S11), its Lemma T and Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)), Road A's Lemmas 1, 3 and Theorems A, B with its bound for Ω_p, and Road C's C1 (a) (the σ-formula, which the programs use for K_fam) and C1 (b):**
```

**9. §1, Theorem 7, its last sentence.** Referee, change 2.

Old:
```
and every P, Conjecture N gives
```
New:
```
and every odd P ≥ 5, Conjecture N gives
```

**10. §2.2, proof of Lemma 4: the proof of (a′).** Referee, change 1 (its argument; the write-up and the check are mine).

Old:
```
never new: A_e = B_e = 0.) (b) Theorem 1 (b) for D with 𝒱 = {q, x}
```
New:
```
never new: A_e = B_e = 0.) (a′) (The referee's argument; checked by me line by line, and by exact counts in §3.) Let e have exactly the primes q, y, both with the single structure. If q or y sits in e above its level j + 1, D° has no value at e (Theorem 1 (a)); if below it (but ≥ 1), the value at e is that of a smaller divisor, never new. Otherwise e = q^(j_q+1)·y^(j_y+1), and by Theorem 1 (c) for D with 𝒱 = {q, y} a value of D° at e is v_1 ± q ± y ≡ v_1 ≡ r (mod 2), q and y being odd: it is not of the other parity. So A_e = 0 in every case; and B_e = 0 by (a), q being of type 3. (b) Theorem 1 (b) for D with 𝒱 = {q, x}
```

**11. §2.4, the deficit of the type 3.** Referee, change 1.

Old:
```
*3*: f_q f_x/4 for each pattern {q, x}, x ∈ S′ or x ∈ S_k ∖ S′ smaller than q (Lemma 4 (a); if x ∤ L′ the pattern is absent: deficit f_q f_x/2).
```
New:
```
*3*: f_q f_x/4 for each pattern {q, x} with x of type 3 or good, namely x ∈ S′, or x ∈ S_k ∖ S′ smaller than q and of type 3 or good (Lemma 4 (a′), the referee's: the term of such a pattern is 0, so the deficit is in fact f_q f_x/2, of which the lists claim the half, as before; against a prime x of type ns nothing is claimed any more, so that Road B is not used).
```

**12. §2.4, after the sentence on the three full lists.** Referee, change 1 (the rerun that the coordinator asked for).

Old:
```
(nothing; added after: (where S′ = S_k, U = K_fam, Δ = 0).)
```
New:
```
(These are the lists with the deficit of type 3 as now stated, `num2b.py`, `num2b.out`, `num3b.py`, `num3b.out`: the same three minima, the same m_2 and the same group 2 as in the first form of the lists, `num2.py`, `num3.py`, which claimed f_q f_x/4 also against a smaller prime x of type ns, through Road B; their outputs are kept.)
```

**13. §2.4, the conclusion for S_7.** Referee, change 5.

Old:
```
So m(S_7) = G(S_7).
```
New:
```
So m(S_7) ≥ G(S_7), which is all that the theorem needs. (Equality holds too, the referee's remark: G(S′) ≤ G(S_7) for every S′ ⊆ S_7, by (3.3) for the family's member on {3} ∪ S_7.)
```

**14. §2.5, the choice of P.** Referee, change 2.

Old:
```
P ≥ 5, S = {p ∈ 𝒫
```
New:
```
P ≥ 5 odd, S = {p ∈ 𝒫
```

**15. §2.5, the last line.** Referee, change 2.

Old:
```
P is arbitrary. ∎
```
New:
```
(Σ_(q>P) f_q ≤ Σ over the odd n ≥ P + 2 of 2^(−(n−2)) = (4/3)·2^(−P) because P is odd; for an even P the bound would be (8/3)·2^(−P).) P is an arbitrary odd number ≥ 5. ∎
```

**16. §2.5, one number.** Referee, change 4.

Old:
```
32e_5 < 0.00045,
```
New:
```
32e_5 < 0.000451,
```

**17. §3, the paragraph on Theorem 3: Lemma 4 (a′) by exact counts, and the lists again.** Referee, change 1 (the check that the coordinator asked for; my program and runs).

Old:
```
(nothing; added after: Lemma 4 (a)'s first statement is three lines; its second is Road B's.)
```
New:
```
**Lemma 4 (a′), the referee's, by exact counts** (`t6.py`, `t6_31.out`; 150 s; added after the report): decorations of shape (S11) of at most 16 elements on Z_(3M), M ∈ {35, 55, 77, 175, 245, 275, 385}, with the single structure at two primes q, y of M (levels j ≥ 0), b_1 or b_2 a q-single: 8,135 decorations (y of type 3 too in 5,028, y good in 3,107; q and y sharing a single in 6,062), 10,988 pairs (decoration, e with exactly the primes q, y), D° having a value at e for some signing in 3,493 of them: **A_e = B_e = 0 in all**. Control (q and y good and compatible, b_1 ≡ b_2 modulo M): 1,040 decorations, 1,486 pairs; B_e > 0 in 1,040 and A_e > 0 in none, so the program does see a positive term where there is one. **The case lists with the deficit of type 3 claimed only against primes with the single structure** (`num2b.py`, `num3b.py`): m(S_k) = G(S_k) for {5, 7, 11, 13} (224 configurations), {5, 7, 11, 13, 19} (2,256) and S_6 (50,912), each at "all good, no edge"; m_2 = 41901570857/2^60 at the one edge 17–19; group 2 as before (66 cases, none below G(S_7)): the same numbers as in the first form.
```

**18. §3, a new paragraph before "Not tested by counting".** The coordinator's instruction that came with the report (what the referee's tests add; all of it by its report).

Old:
```
(nothing; added before: **Not tested by counting.**)
```
New:
```
**What the referee's tests add to this reach, by its report** (`../report-referee-s.md`, its sections 3 and 4; its programs are in `../referee-s/`; I have not run them, and the numbers are copied from the report). *Theorem 1*: “65,259 decorations, 675,385 pairs (decoration, divisor)”, among them a run with three compatible primes (“684 | 8,278 | up to 20 elements; 684 pairs with #T = 3”) and a run with **four compatible primes** (“14 | 280 | 22 elements, all 2^22 signings; 7 on Z_1155, 7 on Z_3465”): “The 7 on Z_1155 are the family's member, the only such decoration there. All 14 pairs with #T = 4 had values in 16 signings each, as predicted.” My runs had no four compatible primes. *(3.1) with the true terms*: “14,969 decorations of shape (S11), 28,799 cases (decoration, S)”, “Equality in all but 2 cases.”; “Lemma 4 (b) on the true terms: 2,292 cases. Lemma 4 (a): 7,359 cases. My stronger form (term 0): 2,638 cases.” *(3.2), Corollary 2 and the case rule on real decorations*: “32,164 decorations of shape (S11), up to 18 elements, on Z_(3^a·M) with M from 5 to 385”; “(3.2): 59,980 cases (decoration, S); equality in 12,180.”; “By kind: 24,966 decorations with a prime of type ns (which the author's rule test did not have), 11,936 with one of type 3, 654 with an edge, 520 with two or more good primes and no edge.” *The case lists, recomputed with a program of its own*: the three full lists (224, 2,256 and 50,912 configurations) have the least bound G(S_k) at “all good, no edge”, and the least over the other configurations is 169/2^28 (edge 11–13), 1349929/2^45 (edge 13–19) and 41901570857/2^60 (edge 17–19, “the text's m_2”); “S_7, group 2. 66 cases, each as the maximum over all S′. The least is G(S_7), at "good, no neighbour" only. Among the 63 neighbour sets the least is at {19}, above G(S_7) by 2.3718·10^(−12).”; “S_7, sample of the full list. 32,834 random configurations (repetitions possible), none below G(S_7). The full list (2^21 graphs on seven good primes alone) was not enumerated.”; “Lists with the type-3 deficit restricted as in change 1. Same minima for all three lists and group 2.” *Systems*: “Proposition 5 (\*): 32,575 cases (system, q) on 7,413 random systems over {3,5,7,11}, {3,5,7,11,13}, {3,5,11,13,19}. No system above K_fam.”; “Case rule against exact N: 4,914 systems on {3,5,7,11,13}, 4,522 on {3,5,11,13,19}, 404 on {3} ∪ S_6.” *Its limits* (its section 5, in its words): “The full S_7 list: only the two groups and a random sample.”; “No decoration with a coincidence (28 elements or more) was counted by signings.”; “Theorem 1 with four compatible primes: only on Z_1155 and Z_3465.”; “No type ns at primes above 11 on real decorations.”
```

**19. §3, "Not tested by counting", item (2).** Referee, change 7.

Old:
```
(2) Theorem 1 with four pairwise compatible primes in T (needs 20 elements or more), and with primes ≥ 13 beyond Z_195, Z_455, Z_1365.
```
New:
```
(2) Theorem 1 with four pairwise compatible primes in T (needs 22 elements, 2 + 4 + 6 + 10; not tested by me; the referee has since tested it on Z_1155 and Z_3465, by its report, above), and with primes ≥ 13 beyond Z_195, Z_455, Z_1365.
```

**20. §4, the point on Road B.** Referee, change 1.

Old:
```
Used only for the deficit of the type 3 in Theorem 6's case list (2.4). Without it that type would have no deficit and the list would have to treat "3 incompatible with q" through Proposition 5 instead; not done.
```
New:
```
It now enters only the second half of Lemma 4 (a), which no other statement uses: in Theorem 6's case list (2.4) the deficit of the type 3 rests on the referee's Lemma 4 (a′) (Theorem 1 (c) and a parity), so **Theorems 6 and 7 do not depend on Road B**. (As returned, the list used Corollary Y⁺ (2) for that deficit.)
```

**21. §5, a new point at its end.** Referee, change 8, and the coordinator's instruction (the comparison is the two referees'; the words in quotation marks are theirs).

Old:
```
(nothing; added after: er a decoration with shared singles can beat the family is also role U's question; I did not read U's folder.))
```
New:
```
- **After the referee's report: the two other texts of this round, and whose Lemma 4 (a′) is.** Lemma 4 (a′) is the referee's. Two other instances (roles U and T; `../u/result.md`, `../t/result.md`) wrote on the same question at the same time; by the coordinator's word the three texts were written without sight of each other (all three from the same common brief, which has the road (i) and points to Road A's §6 remark). What follows is the referees' comparison of STATEMENTS, not mine and not a comparison of proofs: section 6 of the report on this text (`../report-referee-s.md`, on U's text) and section 6 of the report on T's text (`../report-referee-t.md`, on all three); after the reports I read the head and the definitions of U's text and the first lines of T's numbered statements, and no proof of either. **All three state the same structure at the single primes.** In the words of the report on T's text: “T (Theorem 5, Corollary 6), S (Theorem 1 (c)) and U (U1 (c)) all state: the value is v_1 + Σ_(p∈T) e_p·p, exactly when every p ∈ T is flat and no element is a single of two primes of T. T calls this "aligned", S "compatible", U "unshared".”; “T says "new", S and U say "exists".”; “T and S allow levels j_p; U has level 0 only.”; “S also treats divisors with a part outside the single primes (its (b3), (b4)); T does not.” In the words of the report on this text: “U1 (c) is Theorem 1 (c) at level j = 0 on squarefree products”; “U1 (b) is Lemma P at level 0 without weights; the two conditions are the same identity.”; “S is more general: levels j_p ≥ 0, and several primes with a part e_0 > 1 in one statement.”; “U2 is S's "Systems" paragraph with Corollary 2”; “U5 for a single edge and S's star bound are the same expression; I checked the algebra.” (by the report on T's text, T's form for one shared pair is the same number too). The accounting, in the words of the report on T's text: “T's Proposition 7 and S's (3.2), (3.3) have the same form. T has NC(𝒫) − NC(S) where S has SQ(𝒫) − SQ(S). T's is smaller, by half the weight of the even patterns of four or more primes not inside S. Only T has that parity (its Theorem 2).” The number, in the words of the report on this text: “S: K_fam(3..23) + SQ − SQ(S_7) < 0.660887260980380617, room 4.84·10^(−14).”, “U8 (b): B_23 < 0.660887260980380652, room 4.85·10^(−14).”, “The main terms are identical.”, “They are consistent; S's is the smaller.”; and “U8 (c) reaches 29: K_odd − c\* < 9.6·10^(−15). S has no statement there.” The reduction: “S's Theorem 7 needs Conjecture N for every finite set of odd primes containing 3, and nothing else.”; “U8 (e) needs the same inequality only for initial segments {3, …, P}, plus an estimate (B_P − c\* < f_(P′)/4) that it does not prove for all P.”; “Only in U: the maximum on moduli with a given set of primes (U3, U6), and U8 (d).” So, of what the point above calls mine: the structure statement at the 𝒱-divisors (Theorem 1 (c)), the description of a decoration that is single at every prime of its modulus (Corollary 2 with the paragraph on systems), the bound for one shared pair, and a bound for K_odd of this size with the primes to 23, are each also in at least one of the two other texts, written in the same hour; by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is in this text only. The rest of that list (the weighted Lemma P, (3.1), Proposition 5 with several neighbours and the recursion U, the case lists, the form of Theorem 7) the referees did not set against the other texts item by item, and I have not either.
```

**22. §8, the list of files.** Mine (the new files).

Old:
```
`part1.md`, `part2.md`, `part3.md` (the pieces of this text); `result.md` (this text).
```
New:
```
`part1.md`, `part2.md`, `part3.md` (the pieces of the text as returned); `result.as-returned.md` (the text as returned; the coordinator's copy, untouched); `num2b.py`, `num2b.out`, `num3b.py`, `num3b.out` (the case lists with the deficit of type 3 claimed only against primes with the single structure); `t6.py`, `t6_31.out` (Lemma 4 (a′) by exact counts); `edit_after_referee.py` (which made the changes of §9 and wrote their list from the same strings); `quotecheck.py` (which looks up every quotation of the added parts in the two reports); `result.md` (this text).
```

**Where each required change went.** change 1 → entries 2, 7, 8, 10, 11, 12, 17, 20; change 2 → entries 9, 14, 15; change 3 → entries 4, 6, 8; change 4 → entry 16; change 5 → entry 13; change 6 → entry 5; change 7 → entry 19; change 8 → entry 21. The coordinator's instructions → entries 1, 3, 18, 21. Mine → entry 22.

**After the referee's second look** (made at 19:10 UTC on 28 November 2026; the referee's second report is `../report-referee-s-2.md`: "pass with sentences to replace"). The nine replacements of its section 5 are made word for word, each old string having been found exactly once in the place that the report names, and one sentence of the coordinator's is added; nothing else is changed. The copies of the earlier wording inside the "New" blocks of the entries above are left as they were: they are the record of the first round (so those blocks no longer agree in these places with the text as it stands; the number of such copies is given with each replacement). The text as it stood at the second look is kept, untouched, as `result.as-at-second-look.md`. This sub-list is written by `edit_after_second_look.py` from the strings with which it made the replacements. The referee has not read the replacements as made.

**S1. §5, new point.** Referee, second look, replacement 1. (1 copy of the old words left in the record above.)

Old:
```
by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is in this text only.
```
New:
```
by the same reports the part e_0 > 1 outside the single primes ((b3), (b4)) is not in T's text; in U's text it is there for one single prime at level 0 (its U1 (b)); for several primes in one statement, and with levels, it is in this text only.
```

**S2. §5, new point, last sentence.** Referee, second look, replacement 2. (1 copy of the old words left in the record above.)

Old:
```
The rest of that list (the weighted Lemma P, (3.1), Proposition 5 with several neighbours and the recursion U, the case lists, the form of Theorem 7) the referees did not set against the other texts item by item, and I have not either.
```
New:
```
Of the rest of that list, the report on this text sets two items against U's text: Lemma P (U1 (b) is it at level 0 without weights, so the weights are here only) and Theorem 7 (U8 (e) is a different reduction, quoted above). The others ((3.1), Proposition 5 with several neighbours and the recursion U, the case lists) the referees did not set against the other texts item by item, and I have not either.
```

**S3. §1, Theorem 3, "Given" line.** Referee, second look, replacement 3. (1 copy of the old words left in the record above.)

Old:
```
also its Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p.
```
New:
```
also its Lemma X and Corollary Y and the first text's Lemma C (through Road A's (P0), (P2)), Road A's Theorem A and Lemma 3 and its bound for Ω_p, and for (3.3) Road A's Lemma 1 (through Theorem 1 (a)).
```

**S4. §1, Theorem 6, "Given" line.** Referee, second look, replacement 4. (1 copy of the old words left in the record above.)

Old:
```
its Lemma T and Lemma X, the first text's Lemma C and Corollary Y (through Road A's (P0), (P2)),
```
New:
```
its Lemma T, Lemma X and Corollary Y, the first text's Lemma C (through Road A's (P0), (P2)),
```

**S5. §1, Lemma 4, "Given" line.** Referee, second look, replacement 5. (1 copy of the old words left in the record above.)

Old:
```
Given the base text's Lemma T; and, for the second half of (a) only, Road B's Corollary Y⁺ (2).
```
New:
```
Given the base text's Lemma T; for (a′), Road A's Lemma 1 (through Theorem 1 (a)); and, for the second half of (a) only, Road B's Corollary Y⁺ (2).
```

**S6. Head, Status.** Referee, second look, replacement 6.

Old:
```
rests on a complete case list made by a program (`num2.py`, `num3.py`);
```
New:
```
rests on a complete case list made by a program (`num2b.py`, `num3b.py`; first form: `num2.py`, `num3.py`);
```

**S7a. §2.4.** Referee, second look, replacement 7.

Old:
```
`num2.py` lists every configuration and every S′, in exact fractions:
```
New:
```
`num2b.py` lists every configuration and every S′, in exact fractions:
```

**S7b. §2.4.** Referee, second look, replacement 7.

Old:
```
the list has two groups (`num3.py`).
```
New:
```
the list has two groups (`num3b.py`).
```

**S8. §3, "The numbers".** Referee, second look, replacement 8.

Old:
```
`num2.py` (`num2_4_5.out`, `num2_6.out`) and `num3.py` (`num3.out`): the case lists of 2.4.
```
New:
```
`num2.py` (`num2_4_5.out`, `num2_6.out`) and `num3.py` (`num3.out`): the first form of the case lists of 2.4; the lists as 2.4 now states them are `num2b.py`, `num3b.py` (above).
```

**S9a. Head ("Refereed.").** Referee, second look, replacement 9. (1 copy of the old words left in the record above.)

Old:
```
**The referee has not yet read the changes.**
```
New:
```
The referee has read the changes in a second look (28 November 2026): all eight made, nothing else changed, the proof of Lemma 4 (a′) right; its verdict: pass with sentences to replace, which are made.
```

**S9b. §9, first paragraph.** Referee, second look, replacement 9.

Old:
```
**The referee has not yet read these changes.**
```
New:
```
The referee has read the changes in a second look (28 November 2026): all eight made, nothing else changed, the proof of Lemma 4 (a′) right; its verdict: pass with sentences to replace, which are made.
```

**SC. §1, the "Not proved." paragraph after Theorem 7, a sentence at its end.** The coordinator's addition (its sentence, word for word).

Old:
```
(nothing; added after: or about the parity of even patterns outside the single primes (role T's part; not needed above).)
```
New:
```
[Added after the second look: another instance has since claimed a proof of Conjecture N for every finite set of odd primes (`../../kodd4/n1/result.md`), which I have not read; by the referee's second look that statement, as stated, contains the hypothesis that the proof of Theorem 7 uses.]
```
