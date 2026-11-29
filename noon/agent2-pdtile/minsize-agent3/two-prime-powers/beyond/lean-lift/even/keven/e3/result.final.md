# K_even from below: a family like the record's, with fresh pairs for every prime, for all depths and all primes, a recursion through the first layer, and K_even > 1.1774991551 (role E3, 28 November 2026)

**In short.** (1) A recursion (Proposition R) gives K_same of every decoration with a first layer like the record's overlay but with fresh pairs (hypotheses in §0; the record itself is not of this form) over ANY decoration D_1 below it, exactly, in terms of D_1 reduced modulo random sets of the primes. The hypotheses, which a short form must not drop: for each q of a set 𝒫 of primes ≥ 5 the two pairs of the first layer of 3 sit at ONE residue modulo q^(m_q), not ≡ 0 modulo q; every other nonzero class modulo q holds one pair, and these pairs are ≡ 0 modulo 3^k and modulo the other prime powers; D_1 is ≡ 0 modulo 3 and modulo every q of 𝒫. (2) With it the family of the brief's (i), with fresh pairs for every prime (family 𝔽), is computed for
all depths and all primes: its supremum is 3/4 + (5/8)·σ + (1/4)·E#SS + (1/8)·E#SS′ (Theorem F), a number in
**[1.17748567185, 1.17748567188]**; this is above the third text's guess 1.17743 for the record's own family and
above the record 1.177368. (3) Overlaying layer j of 3 on layer j of every q (family 𝔾, "diagonal") is better:
sup 𝔾 = **1.177499155125138…** (Theorem G; an explicit linear recursion over finite sets of primes; tail below
6·10^(−17)). (4) 𝔾 is not optimal either: 𝔾 for four levels and then plain chains side by side gives
**K_even ≥ 1.17749915518640…** (Theorem H), 6·10^(−11) more. (5) A by-product from above (Corollary R2): every
decoration with this first layer has K_same < 1.18051, given the texts' bounds (the third text's Theorem 1, K_same < 7/6 on powers of 3; Theorem K of `combination.md`, itself stated under "If (O) and (T) below hold"; and the first text's Theorem 2 (0)). (6) Conjecture: K_even = 1.177499155
to nine decimals (the tenth probably 2), the value of an optimisation over what lies below the first layer that I did not solve; it is not
sup 𝔾 and I have no closed form (§7).

**Status.** One instance, about 51 minutes (20:11 to 21:02 UTC, 28 November 2026); proofs by hand; as returned at 21:02 UTC no referee had read it (one has since: next paragraph); nothing in Lean; nothing
searched in print (no network). All numbers are exact fractions computed by programs of mine, or enclosures with the
tail stated.

**After the referee.** On 28 November 2026 one fresh instance, briefed to assume that the text is wrong, refereed the text as returned (kept untouched as `result.as-returned.md`; its report is `../report-referee-e3.md`, its programs are in `../referee-e3/`). Its verdict, in its words: "No refutation. Lemmas S, M, P, the four cases of Proposition R (divisor by divisor), and every family member I could reach agree with my own evaluator, and every constant agrees with my own exact recomputation except two slips of wording. The required changes are one definition (Theorem H's hybrid, where the literal reading admits a decoration for which the claimed value is false), the short forms at the head, one sentence of §7, and credits. I also found a variant about 1.13·10^(−13) above the text's 1.1774991551864, by a hand argument of my own that nobody has read." (by its second look, "every constant" there means every constant listed in its §3) What it did not read or did not check (its section 5, in its words, in short): "Third text: I read Lemma 1, Proposition C and Proposition O with proofs, and the §6 table and formula. Of Theorem 1 I read the statement only." "`combination.md`: I read Theorem K's statement and proof head." "First text: only the line of Theorem 2 (0)." "Nothing was refereed again." "Author's programs: not read (outputs only). The climbs of §7 (e) were not rerun or recomputed. The estimates of §7 (a), (b), (d) were checked for arithmetic only." "The record on Z_127575: not evaluated by me"; "Theorem L and the β(m) sentence: arithmetic only." "The conjecture's reasoning: not assessed." "Search in print: none." Its six required changes are made (21:37 UTC, 28 November 2026); its lead (a variant 1.1338·10^(−13) above Theorem H's number, by its own hand argument) is recorded as ITS lead in §10 and is not claimed here; every changed place is listed with its old and its new wording in the last section, §11, "Changes after the referee's report". No statement, constant or proof step is changed beyond what it required; the one change in a definition is that the hybrid of §6 now states its modulus and asks its three conditions modulo the full prime powers; Theorem H's number is as it was. **The referee read these changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 20 places, all listed in §11). Its verdict, in its words: "pass with sentences to replace. The six required changes are made as required, and no statement, constant or proof step changed beyond them." Its replacements are made (§11, the entries after 22); it has not read them as made.**

## 0. What is claimed (numbered; "Given" says what each rests on)

Notation. L odd, D a decoration on Z_L, r = |D|, signs independent and uniform, Q(X) = Σ_b ε_b X^b, ζ_d a primitive
d-th root of unity, v_d the integer with Q(ζ_d) = −v_d when there is one ("v_d exists"), V = {v_d : d | L, v_d
exists}, K_same(D) = E #{v ∈ V : v ≡ r mod 2}, K_other(D) the same with v ≢ r. A *pair* is two elements at one
residue; its *sum* is 0, 2, −2 with probability 1/2, 1/4, 1/4, and a pair with sum 0 contributes nothing to Q. For a
decoration D on Z_L and M | L, "D mod M" is D read on Z_M (the values v_d, d | M, are the same). For a finite set 𝒫 of
primes ≥ 5: σ(𝒫) = Σ_(q∈𝒫) 4^(−(q−2)), π_q = 2^(−(q−2)); **N ⊆ 𝒫 random** means: each q ∈ 𝒫 is in N with probability
π_q, independently. κ_p = 2·4^(−(p−1))/(1 − 2^(−(p−1))) (the third text's number: κ_3 = 1/6, κ_5 = 1/120, κ_7 = 1/2016).

**The first layer Λ(𝒫) over D_1.** L = 3^k·∏_(q∈𝒫) q^(m_q) (k ≥ 1, m_q ≥ 1, 𝒫 finite, may be empty). D = Λ ∪ D_1 where
- Λ consists of two pairs P_1, P_2 at residues x_1, x_2 with x_t ≡ t (mod 3) and, for every q ∈ 𝒫,
  x_1 ≡ x_2 (mod q^(m_q)) with x_1 ≢ 0 (mod q) (write a_q for the class of x_1 modulo q); and, for every q ∈ 𝒫 and
  every class c ∈ {1, …, q−1}, c ≠ a_q, one pair R^q_c at a residue ≡ c (mod q), ≡ 0 (mod 3^k) and ≡ 0 (mod q′^(m_q′))
  for the other q′ ∈ 𝒫;
- D_1 is ANY decoration (any multiplicities) all of whose elements are ≡ 0 modulo 3 and modulo every q ∈ 𝒫.
For N ⊆ 𝒫 put L_N = 3^k·∏_(q∈N) q^(m_q) and L°_N = ∏_(q∈N) q^(m_q).

1. **Lemma S (stripping a first layer; p² | d).** p | L prime, d | L with p² | d. Then Q_D(ζ_d) = −v iff
   Q_(D⁰)(ζ_d) = −v and Q_(W_t)(ζ_d) = 0 for t = 1, …, p−1, where D⁰ = {b ∈ D : p | b}, W_t = {b ∈ D : b ≡ t mod p}.
   *Given:* nothing (degrees of cyclotomic fields). The third text states this for prime powers (its Lemma 1 (ii)) and remarks in its §8, for p = 3 (9 | d) only, that the same should hold on a general modulus, "not written out"; here it is written out, for every prime p.
2. **Lemma M (primes that divide d exactly).** d = d′·q_1⋯q_r, the q_i distinct primes not dividing d′ (r ≥ 1). Then
   there are primitive roots ζ′ of order d′ (determined by ζ_d) such that: Q_D(ζ_d) = −v iff for EVERY
   c = (c_1, …, c_r) with 1 ≤ c_i ≤ q_i − 1: Σ over the elements b ∈ D with (b mod q_i) ∈ {0, c_i} for all i of
   (−1)^(#{i : q_i ∤ b})·ε_b·ζ′^b = −v. *Given:* nothing. *Credit:* with one prime this is the slicing step in the third text's proof of Proposition O ("Q(ζ) = −v iff Q_1(η) = Q_2(η) = Q_0(η) + v", then "a combination Σ_(x<q) a_x·η^x with integers a_x vanishes iff all a_x are equal"), which that text credits to its brief's lead 2. Lemma M is that slicing as a lemma for several primes at once and any d′.
3. **Lemma P (side by side).** L = L_a·L_b coprime, D = D_a ∪ D_b, D_a ≡ 0 (mod L_b), D_b ≡ 0 (mod L_a). For
   d = d_a·d_b: v_d(D) exists iff v_(d_a)(D_a) and v_(d_b)(D_b) exist, and then v_d(D) = v_(d_a)(D_a) + v_(d_b)(D_b). So
   V(D) = V(D_a) + V(D_b) (sumset), signing by signing. *Given:* nothing. (The brief says the second text has a
   product statement of this kind; I did not read it and prove the lemma here.)
4. **Proposition R (the recursion through the first layer).** For D = Λ(𝒫) ∪ D_1 as above:
   - (R) K_same(D) = 3/4 + (5/8)·σ(𝒫) + E_N[ (1/4)·K_same(D_1 mod L_N) + (1/8)·K_same(D_1 mod L°_N) ],
     K_other(D) = E_N[ (1/4)·K_other(D_1 mod L_N) + (1/8)·K_other(D_1 mod L°_N) ];
   - (R°) K_same(D mod L°_𝒫) = 5/8 + (1/2)·σ(𝒫) + (3/8)·E_N K_same(D_1 mod L°_N), and
     K_other(D mod L°_𝒫) = (3/8)·E_N K_other(D_1 mod L°_N).
   The proof gives V signing by signing (four cases, §2 and §3); in particular **the first layer itself adds values
   at the divisors 3, q and 3q only: a divisor with two primes ≥ 5, or 3·q·q′, or one divisible by 9 or by q²,
   carries a value only in the cases (i), (ii), where it is a value of D_1**. *Given:* Lemmas S, M.
5. **Corollary R2 (from above, for this first layer).** Every D = Λ(𝒫) ∪ D_1 has K_same(D) < 1.18051 (for 𝒫 = {5}:
   < 1.17924; with the first of the two quoted numbers alone: < 1.18503). *Given:* Proposition R; Theorem 1 of the third text (K_same < 7/6 on powers of 3; I read its proof,
   not line by line); and two numbers whose proofs I did NOT read: K_same < 1.248953 for every decoration, which is Theorem K as `combination.md` states it ("If (O) and (T) below hold, then K_same(D) < 1.248953 for every decoration D on every odd modulus": so Corollary R2 too stands under its "If (O) and (T) hold"); and K_same < 1.014671 when 3 has no live level, which is the first text's Theorem 2 (0) ("1.014671 if 3 has no live level (in particular if 3 ∤ L)"), used for moduli prime to 3.
6. **Theorem F (the family of the brief's (i), fresh pairs for every prime).** For the family 𝔽(k, 𝒫, (m_q)) of §4
   (2k + Σ_q [(q−2) + (m_q−1)(q−1)] pairs):
   K_same = 3/4 + (5/8)·σ(𝒫) + (1/4)·E #SS(A) + (1/8)·E #SS(A′), where A is a random set of primes: 3 ∈ A with
   probability c = (1 − 4^(−(k−1)))/6, q ∈ A with probability π_q·h_q, h_q = κ_q·(1 − 2^(−(q−1)(m_q−1))), independently,
   each p ∈ A with an independent uniform sign ε_p; A′ = A ∖ {3}; SS(A) = {Σ_(p∈B) 2·ε_p·p : B ⊆ A}. Always
   #SS(A) ≤ 2^(#A), with equality when no sum ±p_1 ± … ± p_j of distinct members of A vanishes; so
   **K_same ≤ 3/4 + (5/8)·σ(𝒫) + ((1+c)/4 + 1/8)·∏_q (1 + π_q·h_q), with equality when {q ∈ 𝒫 : m_q ≥ 2} ⊆ {5, 7, 11}.**
   (Which divisor carries what: after the proof, §4.)
   **The supremum of 𝔽 lies in [1.17748567185286, 1.17748567187716].** *Given:* Proposition R, Lemma P, and
   Proposition C of the third text with the description of R(D) in its proof and its Lemma 1 (iii) (read, with proofs).
7. **Theorem G (the diagonal family).** For a 𝔾-structure of depth n over 𝒫 (§5; layer j of 3 overlaid on layer j of
   every q; 2n + n·Σ_q (q−2) pairs), K_n(𝒫) := K_same and H_n(𝒫) := K_same of its reduction modulo ∏ q^n depend on
   (n, 𝒫) only and K_0 = H_0 = 1,
   K_n(𝒫) = 3/4 + (5/8)·σ(𝒫) + E_N[ (1/4)·K_(n−1)(N) + (1/8)·H_(n−1)(N) ],  H_n(𝒫) = 5/8 + (1/2)·σ(𝒫) + (3/8)·E_N H_(n−1)(N).
   They increase with n to the solution K(𝒫), H(𝒫) of the same equations without n: K(∅) = 7/6, H(∅) = 1,
   **K({5}) = 106823/90768 = 1.176879517…**, H({5}) = 123/122, K({5, 7}) = 13736518289/11665866432 = 1.177496619…;
   for 𝒫′ ⊆ 𝒫: 0 ≤ K(𝒫) − K(𝒫′) ≤ (29/30)·(σ(𝒫) − σ(𝒫′)). **sup 𝔾 ∈ [1.177499155125138439, 1.177499155125138497].**
   *Given:* Proposition R only.
8. **Theorem H (a hybrid; the best value I can prove).** The form of 𝔾 for the first four levels with the primes
   5, …, 23, and below them a chain of pairs of 3 side by side with chains of pairs for 5, 7, 11: as the depths of
   these chains grow, K_same increases to 1.17749915518640186…. **So K_even ≥ 1.1774991551864 > sup 𝔾 > sup 𝔽 >
   1.177433 (the third text's guess for its family) > 9876481/8388608 = 1.1773683 (the record).** For the prime set
   {5} alone: the hybrid with four levels has the limit 7108114271/6039797760, above K({5}) by 6.1·10^(−11).
   *Given:* Proposition R, Lemma P, and Proposition C of the third text with the description of R(D) in its proof and its Lemma 1 (iii), as in Theorem F. Along even m: liminf β(m)·√m ≥ √(2/π)·K_even
   > 0.939508 (given Theorem L as in the brief).
9. **Conjecture** (§7): K_even = 1.177499155 to nine decimals; the first layer of a near-optimal decoration is Λ(all
   primes ≥ 5); sup 𝔾 is NOT K_even.

What is NOT proved: any upper bound for K_even beyond the texts'; that Λ is the best first layer; the best D_1
below it; the limit of the record's own family (whose pairs serve several primes at once: it is not in 𝔽, and the
third text's "seen for the depths computed" stays unproved for it; I prove the terms for 𝔽 instead, whose supremum
is larger).

## 1. The criterion of my evaluator, and Lemmas S, M, P

**(Δ) Criterion (used by the program only).** For d | L let f(x) = Σ_(b ≡ x mod d) ε_b on Z_d and
Δ_d = ∏_(p | d) (1 − X^(d/p)). Then Q(ζ_d) = −v iff Δ_d·(f + v·δ_0) = 0 in Z[X]/(X^d − 1).
*Proof.* g := f + v·δ_0, as a polynomial, has g(ζ_d) = Q(ζ_d) + v. X^d − 1 = ∏_(e | d) Φ_e is squarefree. Δ_d vanishes
at every d-th root of unity that is not primitive (its order divides d/p for some p) and at no primitive one. So
(X^d − 1) | Δ_d·g iff g vanishes at all primitive d-th roots, iff g(ζ_d) = 0 (Φ_d irreducible). ∎
The program writes Δ_d·g = 0 as integer linear equations in the sums of the slots (`kev.py`, `constraints`).

**Lemma S.** *Proof.* ζ = ζ_d, ω = ζ^p, a primitive (d/p)-th root. Since p | d/p, [ℚ(ζ) : ℚ(ω)] = φ(d)/φ(d/p) = p, and ζ
is a root of X^p − ω, which is therefore its minimal polynomial over ℚ(ω): 1, ζ, …, ζ^(p−1) are linearly independent
over ℚ(ω). With integer representatives b = t + p·b′ (0 ≤ t < p): Q_D(ζ) + v = Σ_(t=0)^(p−1) ζ^t·γ_t,
γ_t = Σ_(b ≡ t) ε_b·ω^(b′) (+ v for t = 0), all γ_t ∈ ℚ(ω). It vanishes iff every γ_t = 0; ζ^t·γ_t = Q_(W_t)(ζ) for
t ≥ 1 and γ_0 = Q_(D⁰)(ζ) + v. ∎
(S1) If all elements of W_t are congruent modulo d (to x), then Q_(W_t)(ζ_d) = ζ^x·(sum of their signs): zero iff
that sum is 0.

**Lemma M.** *Proof.* Choose integers u_0 ≡ 1 (mod d′), ≡ 0 (mod q_i) and u_i ≡ 1 (mod q_i), ≡ 0 (mod d/q_i); put
ζ′ = ζ_d^(u_0), η_i = ζ_d^(u_i): primitive roots of orders d′, q_i, and ζ_d^b = ζ′^b·∏_i η_i^b for every integer b. The
degrees multiply ([ℚ(ζ_d) : ℚ(ζ′)] = ∏ (q_i − 1)), so at each step of the tower ℚ(ζ′) ⊂ ℚ(ζ′, η_1) ⊂ … the minimal
polynomial of η_i is 1 + X + … + X^(q_i − 1), η_i, …, η_i^(q_i − 1) is a basis of the step, and the monomials
∏_i η_i^(c_i), 1 ≤ c_i ≤ q_i − 1, are linearly independent over ℚ(ζ′). Write η_i^0 = −Σ_(c=1)^(q_i−1) η_i^c in
Q_D(ζ_d) + v = Σ_b ε_b·ζ′^b·∏_i η_i^(b mod q_i) + v·∏_i η_i^0. The coefficient of ∏ η_i^(c_i) is
Σ_(b : (b mod q_i) ∈ {0, c_i} ∀i) (−1)^(#{i : q_i | b})·ε_b·ζ′^b + (−1)^r·v. All coefficients vanish iff, after
multiplying by (−1)^r, the statement holds. ∎
The elements of the sum are called *compatible with c*; an element ≡ 0 modulo every q_i is compatible with every c,
with the sign +.

**Lemma P.** *Proof.* ζ_d = ζ_(d_a)·ζ_(d_b) for suitable primitive roots, and ζ_(d_b)^b = 1 for b ∈ D_a, ζ_(d_a)^b = 1 for
b ∈ D_b. So Q_D(ζ_d) = α + β, α = Q_(D_a)(ζ_(d_a)) ∈ ℚ(ζ_(d_a)), β = Q_(D_b)(ζ_(d_b)) ∈ ℚ(ζ_(d_b)). If α + β ∈ ℚ then
α ∈ ℚ(ζ_(d_a)) ∩ ℚ(ζ_(d_b)) = ℚ (coprime orders), so α and β are rational algebraic integers, integers. ∎

**Two remarks used below.** (U) If u is a unit modulo L, V(u·D) = V(D) (ζ ↦ ζ^u permutes the primitive d-th roots).
(Sc) If every element of D is divisible by M | L, D = M·G with G on Z_(L/M), then V(D) = V(G): Q_D(ζ_d) = Q_G(ζ_d^M),
ζ_d^M has order d/gcd(d, M), and every divisor e of L/M is such an order (d = e·M). The same holds for the values at
the divisors prime to 3 when one divides by an M prime to 3. Elements at the residue 0 shift all values of a
signing by one integer and change no count.

## 2. Proposition R: statement of the four cases

Let s_1, s_2 be the sums of P_1, P_2, and C^q_c the sum of R^q_c. N := {q ∈ 𝒫 : C^q_c = 0 for all c} (the *open*
primes): a random subset as in §0, independent of s_1, s_2 and of the signs of D_1. κ := −Σ_(q∉N) Σ_c C^q_c (even).
(i) s_1 = s_2 = 0 (probability 1/4): V(D) = κ + V(D_1 mod L_N).
(ii) s_1 = −s_2 ≠ 0 (1/8): V(D) = κ + V(D_1 mod L°_N) (no value at any d with 3 | d).
(iii) s_1 = s_2 = s ≠ 0 (1/8): V(D) = {v_1, v_1 + 3s} ∪ {v_1 − (q−3)·s : q ∈ 𝒫, C^q_c = −s for all c}, all distinct;
the three kinds are met at 1, at 3 and at 3q.
(iv) exactly one of s_1, s_2 is 0 (1/2), S = s_1 + s_2 = ±2: V(D) = {v_1} ∪ {v_1 + q·S : q ∈ 𝒫, C^q_c = S for all c},
all distinct; met at 1 and at q.
The values at the divisors prime to 3: in (i), (ii) κ + V(D_1 mod L°_N); in (iii) v_1 only; in (iv) as stated.

**(R) and (R°) from the cases.** All values in (iii), (iv) are v_1 + even, of the parity of r; in (i), (ii) κ is even
and |D| − |D_1| is even, so parities carry over. P(C^q_c = −s ∀c) = P(C^q_c = S ∀c) = 4^(−(q−2)). Hence
K_same(D) = (1/4)·E K_same(D_1 mod L_N) + (1/8)·E K_same(D_1 mod L°_N) + (1/8)(2 + σ) + (1/2)(1 + σ), which is (R);
K_other likewise without the last two terms; and for the divisors prime to 3:
(3/8)·E K_same(D_1 mod L°_N) + 1/8 + (1/2)(1 + σ), which is (R°). ∎ (given the cases)

## 3. Proof of the four cases

Throughout: the elements ≡ 1 (mod 3) are those of P_1, the elements ≡ 2 (mod 3) those of P_2; for q ∈ 𝒫 the elements
≡ a_q (mod q) are those of P_1 and P_2, the elements ≡ c (mod q), c ≠ 0, a_q, are those of R^q_c; all else is ≡ 0.
x_1 ≡ x_2 modulo every q^(m_q), and x_1 ≢ x_2 (mod 3).

**(a) 9 | d needs s_1 = s_2 = 0.** Lemma S with p = 3 and (S1): W_1 = P_1 lies on one residue, flat iff s_1 = 0; W_2
likewise.
**(b) 3 ∥ d needs s_1 = s_2.** Lemma M with r = 1, q_1 = 3, d′ = d/3: for c = 1: Q_O(ζ′) − s_1·ζ′^(x_1) = −v, for c = 2:
Q_O(ζ′) − s_2·ζ′^(x_2) = −v (O = the elements ≡ 0 mod 3). d′ divides ∏ q^(m_q), so ζ′^(x_1) = ζ′^(x_2): s_1 = s_2.
**(c) q² | d (q ∈ 𝒫) needs: s_1 + s_2 = 0 if 3 ∤ d; s_1 = s_2 = 0 if 3 | d; and C^q_c = 0 for all c.** Lemma S with
p = q: W_c = R^q_c on one residue: C^q_c = 0. W_(a_q) = P_1 ∪ P_2: Q = ζ^(x_1)·(s_1 + s_2·θ), θ = ζ_d^(x_2 − x_1). If 3 ∤ d,
θ = 1. If 3 | d, θ is a root of unity of 3-power order, θ ≠ 1; s_1 + s_2·θ = 0 with s_2 ≠ 0 would make θ rational,
θ = ±1, impossible; so s_2 = 0 and then s_1 = 0.

**Case (i).** The two pairs of sum 0 are deleted. Let d | L and T = {q ∈ 𝒫 : q | d}. *Claim: v_d(D) exists iff T ⊆ N
and v_d(D_1) exists, and then v_d(D) = v_d(D_1) + κ.* If q ∈ T with q² | d then q ∈ N by (c). Let T′ be the set of
q ∈ T with q ∥ d and q ∉ N; suppose T′ ≠ ∅ and apply Lemma M with the primes of T′, d′ = d/∏T′. The elements that
are not ≡ 0 modulo every q ∈ T′ are the pairs R^q_c, q ∈ T′; R^q_c is compatible with c iff c_q = c, with the sign −,
and ζ′^b = 1 at its residue (≡ 0 modulo 3^k and modulo the other primes). So the condition for c reads
Q_O(ζ′) − Σ_(q∈T′ : c_q ≠ a_q) C^q_(c_q) = −v. For c = (a_q)_q: Q_O(ζ′) = −v. Then for c equal to (a_q) except at one
q, where c_q = c ≠ a_q: C^q_c = 0. So every q ∈ T′ is in N: contradiction. Hence T ⊆ N; then the pairs R^q, q | d, are
deleted, the pairs R^q, q ∤ d, sit at residues ≡ 0 (mod d), and Q_D(ζ_d) = Q_(D_1)(ζ_d) + Σ_(q∤d) Σ_c C^q_c, where the
sum is −κ (the R^q with q ∈ N are 0). Conversely for T ⊆ N the same identity holds. The divisors d of L with T ⊆ N are
the divisors of L_N. ∎
**Case (ii).** For 3 ∤ d, ζ_d^(x_1) = ζ_d^(x_2) and the two pairs cancel: as in case (i) for these d. For 3 | d there
is no value by (a) and (b).
**Case (iii).** 9 | d: none, by (a). *3 ∤ d, d > 1:* T ≠ ∅; by (c) (s_1 + s_2 = 2s ≠ 0) d = ∏T. Lemma M with d′ = 1
and the primes of T: P_1, P_2 are compatible with c iff c = (a_q)_q, with the sign (−1)^(#T); R^q_c (q ∈ T) iff c_q = c,
sign −; the rest is ≡ 0, with sum of signs C_0. Conditions: C_0 − Σ_(q∈T : c_q ≠ a_q) C^q_(c_q) + (−1)^(#T)·2s·[c = a] = −v.
From c = a and from c differing from a at one q (q ≥ 5 has classes other than 0 and a_q): C^q_c = C_0 + v =
−(−1)^(#T)·2s = ±4, impossible for the sum of a pair. So no value. *d = 3:* Lemma M (r = 1, q_1 = 3, d′ = 1): C′ − s_1 = −v = C′ − s_2 with C′ the sum of the signs
of the elements ≡ 0 (mod 3); v_3 = s − C′ and v_1 = −2s − C′: v_3 = v_1 + 3s. *d = 3·d″, d″ > 1, 3 ∤ d″:* by (c) d″ = ∏T.
Lemma M with d′ = 1 and the primes 3 and T: P_t is compatible with (c_3, c) iff c_3 = t and c = a, sign
(−1)^(1+#T); R^q_c iff c_q = c, sign −. Conditions: C_0 − Σ_(q : c_q ≠ a_q) C^q_(c_q) − (−1)^(#T)·s·[c = a] = −v for all
(c_3, c). From c = a: C_0 + v = (−1)^(#T)·s. From c differing from a at one q: C^q_c = C_0 + v for every c ≠ a_q. If
#T ≥ 2, from c differing from a at two primes: C_0 + v = 2(C_0 + v), so s = 0: impossible. So T = {q}, C^q_c = −s for
all c, v_(3q) = −s − C_0; conversely these satisfy all conditions. With v_1 = −(2s − (q−2)s + C_0):
v_(3q) = v_1 − (q−3)·s. The offsets 0, 3s, −(q−3)s (q ≥ 5, distinct q) are distinct.
**Case (iv).** 3 | d: none, by (a), (b). 3 ∤ d, d > 1: by (c) (S ≠ 0) d = ∏T; the conditions of case (iii) with S in
place of 2s: C^q_c = C_0 + v = −(−1)^(#T)·S, and for #T ≥ 2 again C_0 + v = 0, impossible. So d = q, C^q_c = S for all
c, v_q = S − C_0 = v_1 + q·S. ∎

**Corollary R2.** In (R): for N = ∅, K_same(D_1 mod 3^k) < 7/6 (third text, Theorem 1) and K_same(D_1 mod 1) = 1; for
N ≠ ∅, K_same(D_1 mod L_N) < 1.248953 (Theorem K of `combination.md`, under its "If (O) and (T) below hold") and K_same(D_1 mod L°_N) < 1.014671 (the first text's Theorem 2 (0), "in particular if 3 ∤ L": a modulus prime to 3).
With P_∅ = ∏_q (1 − π_q): K_same(D) < 3/4 + (5/8)σ(𝒫) + (5/12)·P_∅ + (1 − P_∅)·(1.248953/4 + 1.014671/8). The right
side increases with 𝒫; over all primes ≥ 5 (σ < 0.0166056167, P_∅ > 0.8455549171) it is < 1.18051; for 𝒫 = {5}:
1.1792330; with 1.248953 in place of 1.014671: 1.1850286 (`coro.py`, `coro.out`). ∎ (Such D are, as I read the brief's description, of its shape (1b), where the bound was 1.247776.)

## 4. Theorem F: the family with fresh pairs, all depths, all primes

**The family 𝔽(k, 𝒫, (m_q)).** L = 3^k·∏_(q∈𝒫) q^(m_q); every residue is given by its residues modulo 3^k and the q^(m_q);
all groups are pairs:
- the chain of 3: P_(j,t), 1 ≤ j ≤ k, t = 1, 2, at t·3^(j−1) (mod 3^k); modulo every q^(m_q) the two pairs of the first
  layer (j = 1) are at 1 and the pairs with j ≥ 2 are at 0;
- for every q ∈ 𝒫: R^q_(1,c), c = 2, …, q−1, at c (mod q^(m_q)); and the chain of q below: R^q_(j,c), 2 ≤ j ≤ m_q,
  c = 1, …, q−1, at c·q^(j−1) (mod q^(m_q)); all of them at 0 modulo 3^k and modulo the other q′^(m_q′).
This is what the brief's (i) describes (chains of pairs at 3 and at each q, the pairs of the first layer of 3 overlaid
on each q), with one difference from the record's own decoration that I state plainly: in the record the pairs of
the chain of 3 also serve as the pairs of 5 and of 7 (twelve pairs do everything), and 7 has fours; here every prime
has pairs of its own. 𝔽(1, {q}, 1) is Proposition O's decoration.

*Proof of Theorem F.* D = Λ ∪ D_1 with Λ = {P_(1,1), P_(1,2)} ∪ {R^q_(1,c)} (a_q = 1) and D_1 = C_3 ∪ ⋃_q C_q,
C_3 = {P_(j,t) : j ≥ 2}, C_q = {R^q_(j,c) : j ≥ 2}; D_1 ≡ 0 modulo 3 and every q. In D_1 mod L_N the C_q with q ∉ N sit
at 0; C_3 ≡ 0 modulo every q^(m_q) and C_q ≡ 0 modulo 3^k and the other prime powers, so by Lemma P (applied to the
coprime factors 3^k and q^(m_q), q ∈ N, one after the other) V(D_1 mod L_N) = (an integer) + V(C_3 mod 3^k) +
Σ_(q∈N) V(C_q mod q^(m_q)), a sumset. C_3 mod 3^k and C_q mod q^(m_q) are chains in the sense of the third text's
Proposition C (first layer empty, n_(1,t) = 0; pairs in the layers 2 to k, resp. 2 to m_q). By its proof R(D) is {0},
or {0, w} with w = ±2 the common sum of the pairs of the first layer that is not all 0; and V = v_1 + p·R(D) (its
Lemma 1 (iii)). So V(C_3) is {v_1} or {v_1, v_1 ± 6}, V(C_q) is {v_1} or {v_1, v_1 ± 2q}; the second alternative
("active") has probability K_same − 1, which by Proposition C is (1/8)(1 + 1/4 + … + 4^(−(k−2))) = c for C_3 and
2·4^(−(q−1))·(1 + z + … + z^(m_q−2)) = h_q, z = 2^(−(q−1)), for C_q; the sign is uniform by the symmetry ε ↦ −ε of
each chain; the chains and the pairs R^q_(1,c) (which decide N) have disjoint signs. Hence
#V(D_1 mod L_N) = #SS(A) and #V(D_1 mod L°_N) = #SS(A′) in distribution, with A as in the statement (q is in A iff
q ∈ N and C_q is active: probability π_q·h_q). (R) gives the formula. #SS(A) ≤ 2^(#A), with equality iff the subset
sums are distinct, i.e. iff no signed sum of a nonempty set of distinct members of A vanishes. Among 3, 5, 7, 11
there is none: a set of odd size has an odd sum, two distinct primes differ, and 3 + 5 + 7 + 11 = 26 cannot be split
into two parts of sum 13 (the parts sum to 3, 5, 7, 11, 8, 10, 14, 12, 16, 18, 15, 19, 21, 23). And
E 2^(#A) = (1 + c)·∏_q (1 + π_q h_q), E 2^(#A′) = ∏_q (1 + π_q h_q). ∎

Which divisor carries what (read off the proof; values are distinct from v_1 and, in the case of equality, from
each other): 3^i: (1/8)·4^(−(i−1)); q: 2·4^(−(q−1)); 3q: 2·4^(−q); q^j, j ≥ 2: (3/8)·π_q·2·4^(−(q−1))·2^(−(q−1)(j−2)) (for
q = 5, j = 2: 3/8192, the record's term at 25); the divisors with two or more primes, every exponent ≥ 2: the
products (for 9·25: (1/4)·(1/8)·(1/8)·(1/128) = 1/32768; `famF-a.out`). The first four kinds are the terms of the
record; the last kind the record does not have.

**The supremum of 𝔽.** With a_q := π_q·κ_q = 2^(−(3q−5))/(1 − 2^(−(q−1))) and c < 1/6, h_q < κ_q: every member has
K_same < U_F := 3/4 + (5/8)·σ_∞ + (5/12)·∏_(q≥5) (1 + a_q), where σ_∞ = Σ_(q ≥ 5 prime) 4^(−(q−2)). The members with
m_q = 1 for q ≥ 13 (equality case) tend, as k, m_5, m_7, m_11 → ∞ and 𝒫 grows, to
L_F := 3/4 + (5/8)·σ_∞ + (5/12)·(1 + a_5)(1 + a_7)(1 + a_11). So **L_F ≤ sup 𝔽 ≤ U_F**, and
(`consts.py 23`, `consts-23.out`; primes up to 23 exactly, Σ_(q>23) 4^(−(q−2)) < (16/15)·4^(−27) < 6·10^(−17),
∏_(q>23) (1 + a_q) < 1 + 2^(−81)):
**L_F > 1.17748567185286, U_F < 1.17748567187716** (width 2.43·10^(−11), nearly all of it (5/12)·a_13 with
a_13 = 2^(−34)/(1 − 2^(−12)): the chains of the primes ≥ 13, where sums like 3 + 13 = 5 + 11 can coincide). For 5
alone the limit is 7/6 + 5/512 + (5/12)/960 = 5423/4608 = 1.1768663; for 5 and 7: 1.1774831. The third text's
formula for the record's family gives 1.1774334. With 5 and 7, 𝔽 exceeds it by
(1/24)·a_5 + (5/12)·a_7 + (5/12)·a_5·a_7 − 2^(−23) = 4.97·10^(−5): the products of the chain of 3 with the chain of 5
below the first layer (1/23040 = 4.3·10^(−5); the record's family has no such term), a chain of 7 below the first
layer (6.5·10^(−6); the record's 7 has one layer), minus the record's fours at 7 (2^(−23)). The other terms are the
same: 5/512 = 1/128 + 1/512 at 5 and 15, (3/8)·a_5 = 1/2560 for the chain of 5 (3/8192 at 25, …), and
(5/8)/1024 = 1/2048 + 1/8192 at 7 and 21.

## 5. Theorem G: the diagonal family

**𝔾-structures.** Let 𝒫 be a finite set of primes ≥ 5 and n ≥ 0. A *𝔾-structure of depth n over 𝒫* is a decoration of
pairs on Z_L, L = 3^n·∏_(q∈𝒫) q^n, consisting of
- P_(j,1), P_(j,2), 1 ≤ j ≤ n: P_(j,t) ≡ t·3^(j−1) (mod 3^j) for t = 1, 2 in some order, and for every q ∈ 𝒫 both are
  at ONE residue modulo q^n, which is ≡ α_(q,j)·q^(j−1) (mod q^j) with q ∤ α_(q,j);
- R^q_(j,c) for q ∈ 𝒫, 1 ≤ j ≤ n and every class c ∈ {1, …, q−1} other than that of α_(q,j): at a residue
  ≡ c·q^(j−1) (mod q^j), ≡ 0 (mod 3^n) and ≡ 0 (mod q′^n) for the other q′;
- any number of pairs at 0.
(The member built by `fam.py G`: P_(j,t) at t·3^(j−1) and at q^(j−1) modulo q^n; R^q_(j,c) at c·q^(j−1), c = 2, …, q−1.)
So layer j of 3 is overlaid on layer j of every q. 2n + n·Σ_q (q−2) pairs.

*Proof of Theorem G.* Induction on n; for n = 0 only pairs at 0: V has one element, K = H = 1. Let n ≥ 1. The pairs
with j = 1 form a Λ(𝒫) (x_t = the residue of P_(1,t); a_q = α_(q,1); R^q_c = R^q_(1,c)), and D_1 = the pairs with
j ≥ 2 and those at 0 is ≡ 0 modulo 3 and every q. Fix N ⊆ 𝒫. In D_1 mod L_N the pairs R^q′_(j,c), q′ ∉ N, sit at 0.
Every residue of D_1 mod L_N is divisible by M = 3·∏_(q∈N) q; put G′ = (D_1 mod L_N)/M on Z_(L_N/M),
L_N/M = 3^(n−1)·∏_(q∈N) q^(n−1). G′ is a 𝔾-structure of depth n − 1 over N: dividing by M multiplies the residues
modulo 3^(n−1) by the unit (∏_(q∈N) q)^(−1) and lowers the layer by one, so P_(j,1), P_(j,2) fall into the two classes
of layer j − 1 of 3 (possibly exchanged); modulo q^(n−1) (q ∈ N) both P_(j,t) go to one residue ≡ α′·q^(j−2) with a unit
α′ = α_(q,j)·(M/q)^(−1), and R^q_(j,c) goes to the class c·(M/q)^(−1) of layer j − 1, which runs over the classes other
than that of α′; residues ≡ 0 stay ≡ 0. By (Sc), V(D_1 mod L_N) = V(G′), and V(D_1 mod L°_N) = V(G″) where
G″ = (D_1 mod L°_N)/∏_(q∈N) q = 3·(G′ mod ∏_(q∈N) q^(n−1)), and by (U) (3 is a unit there) V(G″) = V(G′ mod ∏ q^(n−1)).
By the induction hypothesis these have K_same = K_(n−1)(N) and H_(n−1)(N). (R) and (R°) give the two recursions, and
show that K_same and the reduced K_same depend on (n, 𝒫) only. ∎

**The limit and the tail.** The step (K, H) ↦ (3/4 + (5/8)σ + E_N[K(N)/4 + H(N)/8], 5/8 + σ/2 + (3/8)·E_N H(N)) is
monotone, and K_1 ≥ K_0, H_1 ≥ H_0; so K_n, H_n increase with n. The equations without n have exactly one solution
(solve for 𝒫 by increasing size: the unknown K(𝒫) occurs on the right with the coefficient P(N = 𝒫)/4 < 1, H(𝒫) with
(3/8)·P(N = 𝒫) < 1), the step is a contraction towards it, so K_n(𝒫) ↑ K(𝒫), H_n(𝒫) ↑ H(𝒫). One prime:
H({q}) = 1 + (σ/2)/(1 − 3π/8), K({q}) = 7/6 + [(π/8)(H({q}) − 1) + (5/8)σ]/(1 − π/4) with π = π_q, σ = 4^(−(q−2)).
*Tail.* For 𝒫′ ⊆ 𝒫 and τ = σ(𝒫) − σ(𝒫′): 0 ≤ H_n(𝒫) − H_n(𝒫′) ≤ (4/5)τ and 0 ≤ K_n(𝒫) − K_n(𝒫′) ≤ (29/30)τ. Induction on
n with the coupling N′ = N ∩ 𝒫′ (which has the law of the random subset of 𝒫′; σ(N) − σ(N′) ≤ τ):
H: τ/2 + (3/8)(4/5)τ = (4/5)τ; K: (5/8)τ + (1/4)(29/30)τ + (1/8)(4/5)τ = (29/30)τ. ∎
**Numbers** (`consts.py 23`, exact fractions over the 128 subsets of {5, 7, 11, 13, 17, 19, 23}): K(∅) = 7/6;
K({5}) = 106823/90768 = 1.176879517010400; K({7}) = 1.167283769; K({5, 7}) = 1.177496619652708;
K({5, 7, 11}) = 1.177499005469451; K(primes ≤ 23) = 1.177499155125138439543…; with the tail
(29/30)·(16/15)·4^(−27) < 5.8·10^(−17): **1.177499155125138439 < sup 𝔾 < 1.177499155125138497.**
sup 𝔾 − L_F = 1.35·10^(−5): at the second level 𝔾 has the overlay 2·4^(−q) where 𝔽 has the product (for 9·25:
1/16384 in place of 1/32768; `famG-a.out`).

## 6. Theorem H: 𝔾 for four levels, then plain chains

**The hybrid 𝔥(n; 𝒫).** The modulus is L = 3^(n+k′)·∏_(q ∈ 𝒫∩{5,7,11}) q^(n+m′)·∏_(other q ∈ 𝒫) q^n. Levels 1 to n as in a 𝔾-structure over 𝒫, with its three conditions required modulo the full prime powers of L: for every j ≤ n and every q ∈ 𝒫 the two pairs P_(j,1), P_(j,2) are at ONE residue modulo the full power of q in L; every pair R^q_(j,c) is ≡ 0 modulo 3^(n+k′), the full power of 3 in L; and it is ≡ 0 modulo the full power in L of every other q′ ∈ 𝒫. (As first written the definition did not state the modulus, and "as in a 𝔾-structure" asked these three only modulo q^n, 3^n and q′^n; read so, the claimed value is false. The referee's counterexample, checked with my evaluator (`after_referee.out`, part (A)): on Z_75, with n = 1, 𝒫 = {5} and one chain layer of 5, the pairs at 1, 56, 27, 3, 54, 30, 60, 15, 45, where x_1 = 1 and x_2 = 56 agree modulo 5 but not modulo 25, have K_same = 4649/4096 (at 25: 1/4096); the same with 26 for 56 have K_same = 9299/8192 (at 25: 3/8192), which is what (R) and Theorem F give. The referee's second example (second look), for the chain of 3 below the levels, which must be at 0 modulo the full power in L of every prime of 𝒫 and not only modulo q^n, checked with my evaluator (`second_look_check.out`): on Z_225, with n = 1, 𝒫 = {5} and one layer of each chain, the pairs at 1, 101, 27, 153, 54, 75, 150, 180, 135, 90, 45 have K_same = 38221/32768 (at 225: 1/32768), which is the recursion's value; the same with 30, 60 for 75, 150 (the chain of 3 at 0 modulo 5 but not modulo 25) have K_same = 9555/8192 (nothing at 225).) Below them (all ≡ 0 modulo 3^n and every q^n):
a chain of pairs of 3 (layers n+1 to n+k′ of 3, at 0 modulo the full power in L of every q ∈ 𝒫) and, for each q ∈ 𝒫 ∩ {5, 7, 11}, a chain of pairs of q with a pair in each of the q − 1 classes (layers n+1 to n+m′ of q, at 0 modulo 3^(n+k′) and modulo the full powers in L of the other primes of 𝒫).
*Its value.* For n = 0 this is the plain product: by Lemma P and Proposition C as in §4,
K^(0)(S) = (1 + c′)·∏_(q∈S∩{5,7,11}) (1 + h′_q) and, reduced modulo the part prime to 3, H^(0)(S) = ∏ (1 + h′_q), exactly
(no coincidence among 3, 5, 7, 11), where c′ = (1 − 4^(−k′))/6 ↑ 1/6 and h′_q = κ_q(1 − 2^(−(q−1)m′)) ↑ κ_q. For n ≥ 1
the induction of Theorem G applies word for word (the division by M and the units keep "chain", "at 0 modulo the
other prime powers" and Proposition C's hypothesis, which allows any residue of the class):
K^(n)(𝒫) = 3/4 + (5/8)σ(𝒫) + E_N[K^(n−1)(N)/4 + H^(n−1)(N)/8], H^(n)(𝒫) = 5/8 + σ(𝒫)/2 + (3/8)·E_N H^(n−1)(N).
The step is monotone, so the values increase with k′, m′ to the values computed from K^(0)(S) = (7/6)·∏ (1 + κ_q),
H^(0)(S) = ∏ (1 + κ_q) (`consts3.py 23`, `consts3-23.out`; 𝒫 = the primes 5 to 23):
n = 0: 1.176974662 (the product ∏(1 + κ_p) over 3, 5, 7, 11); n = 1: 1.177485671853 (= L_F with the primes to 23);
n = 2: 1.177498840574; n = 3: 1.177499150038; **n = 4: 1.17749915518640186…**; n = 5: 1.177499155137361;
n = 6: 1.177499155126004; n = 8: 1.177499155125141 (→ K(primes ≤ 23) of 𝔾).
So **K_even ≥ 1.1774991551864018** (a supremum of values of finite decorations, not attained by one of them), which
is above the upper end 1.177499155125138497 of sup 𝔾. For the prime set {5} alone (`consts2.py`, part (b)): n = 4
gives 7108114271/6039797760 = 1.176879517071777 against K({5}) = 106823/90768 = 1.176879517010400.
*Why the switch helps.* Below level j the value of what follows enters K with the weights (K-part, H-part); each
𝔾-level multiplies the K-part by π_5/4 = 1/32 and feeds π_5/8 = 1/64 of it into the H-part, which itself is
multiplied by 3π_5/8 = 3/64 only: deep down the values at the divisors prime to 3 (the H-part) weigh more, and for
those a plain chain of 5 (1 + 1/120) is better than the chain inside 𝔾 (1 + 1/122, whose class of the two overlaid
pairs is 0 with probability 3/8 instead of 1/2). I did not optimise further (other switches per prime, other forms
below): the gains are of the order 10^(−11).

## 7. Trying to beat it (the brief's (ii)), and the conjecture (the brief's (iii))

(a) to (d) are estimates by hand with the tools above (Proposition R as stated covers pairs only). Two of them are
checked by the evaluator on one member each (`variants.py`, `variants.out`): the first variant of (a), on Z_45
(layers 1 and 2 of 3 both in the class a_5, one layer of 5): 9539/8192 = 1 + 1/8 + 1/32 + (7/8)/128 + (11/16)/512 as
estimated (5: 7/1024; 15: 7/8192; 45: 1/2048), below 𝔽's 597/512 by 0.0016; and (c), on Z_225 (the 𝔾-structure of
depth 2 over {5} with fours in the R^5 of the first layer): 1222877/1048576, which is the value with pairs minus 227/1048576, that is plus 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)] = −227/1048576, as estimated. The rest of (a), (b) and (d) are
not tested by a program. (e) is the search by program. (f) is Theorem H.

**(a) Overlays at deeper levels.** *Diagonal* (layer j of 3 on layer j of q; the divisors 3^j·q^j, first 9q²): this is
𝔾, and it wins (Theorem G; 1/16384 at 225 where 𝔽 has 1/32768). *Layer 2 of 3 on layer 1 of q* (a term at 9q beside
the one at 3q): if the two pairs of layer 2 also sit in the class a_q, the overlay at 3q needs their sum to be 0 or
2s (probability 3/8 + 1/16 = 7/16 where it was 1), the overlay at 9q comes with the weight 1/4, together
(11/16)·2·4^(−q), and the term at q falls by the factor 7/8; if they sit in another class, each of the two classes
needs a pair of its own at 0 modulo 3^k and the two overlays get the weights 15/32 and 1/8. Both lose. *3q²* alone
is Λ on the second layer of q: nothing new.
**(b) Two primes ≥ 5, or three primes, at one divisor.** With the first layer Λ, the first layer itself adds none (cases (iii), (iv)); below it, in cases (i), (ii), D_1 can carry them. (In cases (iii), (iv) of Proposition R the conditions for two or more primes of 𝒫 force s = 0, resp. S = 0. The referee's instance, Λ({7}) beside a chain layer of 5 on Z_105, has 1/262144 at 35 and 1/1048576 at 105 by its evaluator and by mine (`after_referee.out`, part (B): K_same = 1189509/1048576 = (9221/8192)(129/128)). On checking it I found that in it 5 is a prime of the modulus outside 𝒫 = {7}, so that decoration is not under Proposition R's hypotheses: it is Lemma P's sum of Λ({7}) and the chain of 5, and, counted over all signings, its value at 35 arises in case (iv) of the two pairs of 3 (the value at 7 plus the chain's value at 5) and its value at 105 in case (iii) (the value at 21 plus the chain's), not in cases (i), (ii). Under Proposition R's hypotheses an instance of the sentence is a member of 𝔽 with chains of 5 and of 7 below the first layer: by the proof of Theorem F it has the product of the two chains at 25·49 in cases (i), (ii); no such member is within reach of my evaluator. An instance under the hypotheses that is within reach (the referee's, second look, a sample): Λ({5,7}) on Z_3675 with the pairs at 1366, 2591, 2352, 2058, 1029, 1500, 1725, 1950, 1125, 1875 over single elements at 525, 1050, 1575, 2100, 2625, 3150, 735, 1470, 2205, 2940; over 138 states of the eight R-pairs, all states of the two pairs of 3 and all states of D_1, a value at 1225 met at no smaller divisor occurs in cases (i), (ii) only, with all eight R-pairs of sum 0. [The referee's sample, by its second report: not mine, and not recomputed by me.]) Outside Λ, a value at 35 from a line
of 7 minus a line of 5 needs nine pairs with one pattern of signs (2·4^(−9) = 7.6·10^(−6) at most) and five more pairs
in the class a_5, after which the term at 15 alone falls to 93/256 of 1/512; a value at 105 from three lines needs
ten pairs (2·4^(−10) = 1.9·10^(−6)), three of them (the pairs of 5 would do) in the class a_7, after which the term at 21 alone falls to
13/32 of 1/8192, a loss of 7.2·10^(−5). I found no arrangement in which such a term pays for itself.
**(c) Fours in place of pairs.** Fours in the classes R^q_c add 2·16^(−(q−1)) at q (both pairs of 3 with one sign and
every four equal to ±4; 1/32768 for q = 5; this is the "5: 257/32768" that the climbs and the third text's rows
show), but a four is 0 with probability 3/8, not 1/2, so everything of q below the first layer weighs (3/4)^(q−2) of
what it did: for q = 5 in 𝔾 that part is K({5}) − 7/6 − 5/512 = 4.47·10^(−4), and 37/64 of it, 2.6·10^(−4), would be lost
for a gain of 3.1·10^(−5). (Where q has one layer only, fours are better: an effect of the modulus ending.) Fours for
the pairs of 3: the third text (17/128 at one level, less in all).
**(d) A prime side by side instead of overlaid** (the pairs of 3 at 0 modulo q, a chain of pairs for q): it adds
(7/6)·κ_q in the limit, against K({q}) − 7/6 for the overlay: 0.0097222 against 0.0102129 for q = 5, 0.00057870
against 0.00061710 for q = 7, and (7/3)·4^(−(q−1)) against (5/2)·4^(−(q−1)) for large q. The overlay is better for every
prime, by 5 to 7 per cent.
**(e) Searches by program** (exact values; moves: one coordinate of a group, a group anywhere, a multiplicity, add a
pair, remove a group; restarts after 400 failures).
- `hill.py`, objective K_same on a fixed modulus, from members of the families: Z_225 from 𝔾 (660 s, 34,196
  evaluations, 61 restarts): best 19143/16384, the start with the last layer of 3 turned into fours (9: 17/512);
  Z_135 from 𝔽 and Z_105 from 𝔽 (stopped by me after about five minutes): 38481/32768 (27: 17/2048) and
  4790929/4194304 = 1.14225 (3: 17/128). Every gain is fours in a LAST layer: an effect of the modulus, not of the
  supremum (in the limit the chain of pairs is best, third text, Theorem 1).
- `hill2.py`, objective J = K_same + what an endless chain of pairs of 3 below the decoration adds (1/12 for each of
  v_1 ± 6 on the signings where every group not ≡ 0 modulo the 3-part has sum 0, if that value is new); J is a lower
  bound for sup_n K_same(D ∪ chain of depth n). Z_225 from 𝔾 (600 s, 25,968 evaluations, 41 restarts): nothing above
  the start, J = 57845/49152 = 1.1768595. Z_45 from 𝔽 (600 s, 248,370 evaluations, 603 restarts): best
  115651/98304 = 1.1764628: the first layer Λ({5}) with four elements in every class R^5_c (two fours at 0 modulo 9,
  and in the third class the two pairs of the second layer of 3; (c) above; 5 has one layer there). From RANDOM starts
  (3 to 8 groups of 1 to 4 elements): Z_45 (480 s, 211,840 evaluations, 470 restarts): best J = 115651/98304 again, at the pairs 1, 26 and the fours 9, 18, 27, which IS Λ({5}) with fours in the R^5_c; Z_135 (480 s, 150,443 evaluations, 255 restarts): the same J at the pairs 74, 124 and the fours 27, 81, 108, again Λ({5}) with fours. Z_75 from 𝔽(1; 5²): 480 s, 48,861 evaluations, 87 restarts: best J = 7403785/6291456 = 1.1767999 (start 1.1767985), the start with the last layer of 5 turned into fours (25: 771/2097152).
  A last round (360 s each): Z_225 from random starts (107,056 evaluations, 153 restarts): best J = 115651/98304 =
  1.1764628 once more (Λ({5}) with four elements in every class R^5_c), which is BELOW the start from 𝔾 on the same
  modulus (1.1768595): from random starts the climb stops at the fours and does not find the second level. Z_105
  from 𝔽(1; 5, 7) (31,439 evaluations, 56 restarts) and Z_105 from random starts (100,300 evaluations, 139 restarts):
  both end at J = 29622019/25165824 = 1.1770733 (start of the first: 1.1770426), with the terms 3: 1/8,
  5: 257/32768, 15: 1/512, 7: 4097/8388608, 21: 1/8192 and nothing at 35 or 105: Λ({5, 7}) with fours in the classes
  of 5 and of 7, some groups serving both primes as in the record.
  So on these moduli (at most 9 to 11 groups) the climbs from random starts that reached the best value end at the
  first layer Λ (with fours in the classes R^q_c where q has one layer), and no climb left the families except by
  fours where a prime has its last layer.
**(f)** The hybrid of §6: + 6.1·10^(−11) over 𝔾.

**Conjecture.** (C1) *The first layer.* For every finite set S of primes ≥ 5, the supremum of K_same over the
decorations on moduli with the primes of {3} ∪ S is the supremum over the decorations Λ(S) ∪ D_1; so
K_even = sup over 𝒫 and D_1 of 3/4 + (5/8)σ(𝒫) + E_N[ K_same(D_1 mod L_N)/4 + K_same(D_1 mod L°_N)/8 ].
(C2) *The number.* **K_even = 1.177499155 to nine decimals** (I expect the tenth to be 2: 1.1774991552); in a
weaker form that does not lean on my estimate of the optimisation: 1.17749915518 < K_even < 1.1775015 (the lower end
is Theorem H; the upper end would follow from (C1) and a product conjecture for moduli prime to 3, see (5) below).
I have no closed form and do not expect one: under (C1) K_even is the value of an optimisation over what lies
below each level, of which Theorem H's 1.17749915518640… is a lower bound and sup 𝔾 = 1.17749915512513844… is NOT
the value.
*What speaks for it.* (1) 0.1667 of the 0.1775 comes from the powers of 3, where the third text proves that 7/6 is
the supremum and its table has equality only for two pairs (and for the empty layer); a near-optimal decoration
must nearly reach 7/6 at 3. (2) Given two pairs as the first layer of 3, Proposition R computes everything, and
every variation I tried by hand loses ((a) to (d)); every prime is better overlaid than side by side. (3) The
climbs from random starts with the tail objective end at Λ. (4) Corollary R2: with this first layer K_same < 1.18051
is proved (given the texts), so the picture cannot be far off inside the class. (5) Under (C1) for all S, and if
moreover the supremum of K_same on moduli prime to 3 with the primes of N is ∏_(q∈N)(1 + κ_q) (unproved even for one
prime: the third text has only "at least"; and for two primes probably not exact, since 5 and 7 can be overlaid on
each other as 3 and q are: but such N have probability at most 1/256 and a difference of the order 10^(−5) there
moves the bound in the eighth decimal), the recursion of Theorem G with H(N) replaced by ∏(1 + κ_q) bounds
K_even from above by 1.1775014 (`coro.py`, last line of `coro.out`: 1.17750137 with the primes to 23; 1.17688172 for {5}); the true optimum of the class is much nearer to the
lower end, because one D_1 cannot be a plain chain of 5 modulo 5^m and carry the overlay modulo 3^k·5^m at once (the
trade that Theorem H exploits is worth 10^(−10)); that the value agrees with Theorem H's to nine decimals is my
estimate, not a computation.
*What speaks against it.* (1) Nothing proves that the first layer of 3 of a near-optimal decoration consists of two
pairs on single residues with everything else of the first layers ≡ 0 modulo 3^k; the proved upper bound for the
shape is 1.2478, and a structure worth 10^(−3) that no climb on four small moduli would find is not excluded. (2) The
searches are small and local (moduli 45, 75, 105, 135, 225; at most 11 groups; one or two seeds), and any search on
a fixed modulus is biased by the last layers. (3) Twice today a "supremum of the visible family" was beaten by a
structure of another kind (the product guess 1.17697 by the overlay; here 𝔽 by 𝔾 and 𝔾 by the hybrid): the base
rate for "this family is final" is poor, and my own best value is a lower bound. (4) The optimisation below the
first layer is unsolved, so even inside the class the digits beyond the ninth are open.

## 8. Tests (programs of mine; exact integers and fractions; every signing of every decoration)

**The evaluator** `kev.py`: states are the vectors of the sums of the groups, with binomial weights; for each divisor
d the criterion (Δ) of §1 as integer linear equations; a value is credited to the least divisor at which it is met.
- Five values known from the texts, reproduced with the same terms at every divisor (`kev-known.out`): fours on Z_3,
  145/128; {3, 5, 6, 9, 10, 12} on Z_15, K_same 17/16 and K_other 5/8; the chain of depth 3 on Z_27, 149/128; the third
  text's row on Z_405, 38529/32768; **the record on Z_127575, 9876481/8388608** (3^i: 1/8, …, 1/8192; 5: 1/128;
  25: 3/8192; 15: 1/512; 7: 4097/8388608; 21: 1/8192).
- `tests.py crit` (the criterion against floating point, every signing and every divisor): 300 + 1,500 random
  decorations (2 to 7 groups of 1 or 2 elements; half of the residues multiplied by a prime of the modulus) on
  Z_9, 15, 21, 27, 45, 63, 75, 105, 135, 225: 221,038 + 1,030,532 pairs (signing, divisor), no difference
  (`test-crit-1.out`, `test-crit-2.out`).

**The lemmas, signing by signing** (`tests.py`; random decorations of groups of 1 or 2 elements, 2 to 8 groups for
Lemma S, 2 to 7 for Lemma M, 2 to 4 on each side for Lemma P; six tenths of the residues (half for Lemma P)
multiplied by a prime of the modulus so that layers and classes at 0 occur):
- **Lemma S**: Z_9, 27, 45, 63, 75, 81, 135, 147, 225, 675; every d and every p with p² | d: 400 + 3,000 decorations,
  447,798 + 3,143,907 triples (signing, d, p), of which 1,046 + 9,259 with a value; no failure (`test-S-1.out`,
  `test-S-2.out`).
- **Lemma M**: Z_15, 21, 45, 63, 75, 105, 135, 225, 315; every d and every nonempty set of primes dividing d exactly
  (so d′ = 1 and d′ > 1 both occur): 300 + 1,500 decorations, 405,145 + 2,110,568 triples (signing, d, set), of which
  10,209 + 50,722 with a value; no failure (`test-M-1.out`, `test-M-2.out`).
- **Lemma P**: (L_a, L_b) among (9, 5), (9, 25), (27, 5), (3, 25), (9, 7), (5, 7), (15, 7), (3, 35), (45, 7): 1,500
  decorations, 1,777,344 pairs (signing, divisor), 367,342 with a value; no failure (`test-P-2.out`).

**Proposition R** (`tests.py R`; `test-R-1.out`, `test-R-2.out`, `test-R-3-with-R0.out`): K_same and K_other of
D = Λ(𝒫) ∪ D_1 by the evaluator against the right side of (R) computed with the evaluator on the reductions of D_1,
as exact fractions: **560 decorations, equal in all.** Λ is random within the hypotheses (x_t any residue ≡ t mod 3;
a_q a random class and any residue of it modulo q^(m_q); each R^q_c at any residue of its class); D_1 is random: up to
five groups (three with two primes) of up to three (two) elements at random multiples of 3·∏q. By kind: one prime
(5 or 7, k ≤ 3, m_q ≤ 2): 420, of which D_1 empty 63, D_1 with even multiplicities only 34, D_1 with odd
multiplicities 323 (there K_other is not 0); two primes 5 and 7 (k ≤ 2, m_q = 1): 140, of which 41, 73, 26. In the
last 200 of them (R°) is checked too (both parities).

**The families.**
- Theorem F (`fam.py F`, `famF-a.out`): nine members, the evaluator's K_same equal to the formula:
  (k; 𝒫 with depths) = (1; 5), (2; 5), (2; 5²), (3; 5²), (1; 7), (1; 5, 7), (2; 5, 7), (1; 7²), (1; 11); the largest has
  13 pairs (Z_675, 153909/131072, with 1/32768 at 225 and 1/131072 at 675). No member in which sums coincide can be
  computed (it needs chains for 5, 11 and 13 at once): the inequality #SS ≤ 2^(#A) is by proof only.
- Theorem G (`consts2.py`, part (a), `consts2.out`): five members, K_n and H_n of the recursion equal to the
  evaluator: depth 1 over {5}, {5, 7}, {11}; depth 2 over {5} (Z_225, 10 pairs, 19111/16384, with 1/16384 at 225) and
  over {7} (Z_441, 14 pairs, 1213063/1048576). Also (`famG-a.out`) the structure with three layers of 3 over two of 5
  (Z_675, 12 pairs): 19239/16384, equal to 3/4 + 5/512 + (1/4)[(1/8)(597/512) + (7/8)(37/32)] + (1/8)[(1/8)(129/128) + 7/8].
  And with the evaluator in chunks (`big.py G3`, `big-G3.out`; all 3^15 states of the pair sums): **depth 3 over {5}
  (Z_3375, 15 pairs): 307829/262144, equal to the recursion.**
- Theorem H: for n = 1 the hybrid is 𝔽 (the limit 5423/4608 for {5} agrees in `consts2.out`); for n = 2 one member
  is computed (`big.py H2`, `big-H2.out`; all 3^16 states): **two 𝔾-levels over {5}, then one layer of the chain of 3
  and one layer of the chain of 5 (Z_3375, 16 pairs): 1231315/1048576, equal to the recursion** with the base
  K^(0) = (9/8)(129/128), H^(0) = 129/128. No member with n = 4, and none with a second prime, is within reach of
  the program; for those the value rests on Proposition R (tested with arbitrary D_1), Lemma P and Proposition C.
- Not tested: Corollary R2 (an inequality from quoted bounds); the tails; the analyses by hand of §7 (a) to (d),
  except the two members of `variants.out`.

**By the referee's report** (its §3 and §4; its evaluator is another program than mine: "for each d | L it reduces Q modulo the cyclotomic polynomial Φ_d over ℤ and asks whether the remainder is a constant"; I did not run or open its programs): what its tests add to the reach of mine. "No failure anywhere."

- *Proposition R, the four cases themselves, divisor by divisor* (mine tested the expectations (R), (R°) only): for every state and every d | L, existence and value against the cases, V as a set in (i), (ii), "all distinct" in (iii), (iv), and the law of N (marginals): 486 decorations, 799,844,814 pairs (state, divisor), 0 mismatches. By kind: 60 each for 𝒫 = ∅ (k ≤ 3); {5} (k ≤ 3, m ≤ 2); {5} (k ≤ 2, m = 3); {7} (k ≤ 2, m ≤ 2); {11}; {5,7} (k ≤ 2, m = 1); {5,7} with m_5 = 2; {5,7} with m_7 = 2; then 6 for {5,7} with k = 2 and m_5 = m_7 = 2. D_1 has an odd multiplicity in 279, is empty in 131, and is non-empty with even multiplicities in 76. Two planted errors (the sign of (q−3)s in (iii); the sign of S in (iv)) were both caught: 18,242 and 72,968 mismatches over 17 decorations each. Kinds that my tests did not have: 𝒫 = ∅, {11}, m = 3, and two primes with a second layer of 5 or of 7.
- *Lemmas S, M, P* with groups of 1 to 3 elements (mine: 1 or 2), 3,000 decorations each: S: 6,005,267 triples (state, d, p), 21,781 with a value; M: 16,303,004 triples (state, d, set of primes), 307,530 with a value (12,152 pairs (d, set) with d′ = 1 and 17,237 with d′ > 1); P: 20,709,263 pairs (state, divisor), 5,387,733 with a value.
- *Theorem G's step as a statement about residues* (mine had it only through members): 400 random 𝔾-structures (depth 1 to 4, 1 to 3 primes of 5, 7, 11, 13), 1,854 pairs (structure, N): G′ satisfies the definition and G″ = 3·(G′ mod ∏q^(n−1)) in all; (Sc) and (U): 1,500 decorations, 328,551 states; the same step for hybrids, read with full prime powers: 300 hybrids, 1,464 pairs.
- *Members, all states of the pair sums.* 𝔽: my nine and (2; 5², 7) on Z_1575 with 16 pairs, 38241/32768, all equal to the formula. 𝔾: seven members with random admissible residues (random units, exchanged classes; mine have the residues of `fam.py` only): depth 1 over {5}, {7}, {11}, {5,7}; depth 2 over {5} and {7}; depth 3 over {5} (Z_3375, 307829/262144). Hybrids, three members with random admissible residues: n = 1 over {5,7} with one layer of each chain (Z_1575, 16 pairs): 38241/32768; n = 2 over {5} with one layer of each chain (Z_3375, 16 pairs): 1231315/1048576; n = 2 over {5} with two layers of the chain of 3 only (Z_2025, 14 pairs): 19271/16384. §7's two variants: 9539/8192 and 1222877/1048576.
- *Depth 2 over {5,7}* (Z_11025, 20 pairs): "a sample, not a whole evaluation": 51 states of the eight R-pairs × 9 states of the two pairs of 3 × all 59,049 states of D_1; 731,794,257 pairs (state, divisor); the four cases hold in all.
- *Which members rest on the recursion alone*, in its words: "Every hybrid with n ≥ 3, and every hybrid with n ≥ 2 and two primes; in particular the n = 4 member with the primes to 23. Every 𝔾-structure of depth ≥ 2 over two primes, as a whole. The base with chains of 3, 5, 7, 11 together. For "no coincidence" I only enumerated subset sums: distinct for {3,5,7,11}, not for {3,5,11,13}". So Theorem H's number itself rests on the recursion alone, for the referee as for me.
- *Recomputations* (its §3): every constant that its §3 lists (those of the statements and of §3 to §6, Corollary R2's, and the arithmetic of §7 (c), (d) and of the two variants), "written from the statements" in exact fractions, equals the text's, except the two slips of §11; by its second look, it did not recompute the climbs' values of §7 (e) nor the fractions inside the hand estimates of §7 (a), (b) (the sign in §7 and the width in §4). It did not evaluate the record on Z_127575 ("my evaluator's table is too large for that modulus").

## 9. What is used, whose is what, what I am least sure of, what failed

**Used from the texts.** From the third text (`kconst/three/result.md`), read whole: Proposition C with the
description of R(D) in its proof, and Lemma 1 (iii) (in Theorems F and H; proofs read); Theorem 1 (in Corollary R2
and in §7; proof read, not checked line by line; it quotes a Theorem B that I did not read); Proposition O (its
statement is Proposition R for 𝒫 = {q}, k = 1 and D_1 empty, its term at 3q being case (iii); I read its proof; the slicing step of that proof, which it credits to its brief's lead 2, is Lemma M with one prime: Lemma M is that slicing as a lemma for several primes at once and any d′);
the record decoration and the formula for the limit of its family (recomputed, not proved). Unread by me beyond the statement lines quoted in statement 5 (looked up after the referee's report): Theorem K of `combination.md`, stated there under "If (O) and (T) below hold", and Theorem 2 (0) of the first text (`kconst/one/result.md`), for the two numbers in Corollary R2. From the brief, unread: Theorem L for the sentence on β(m). Not used and not read: `root/one`, `kconst/two`, the texts on K_odd, and the rest of `kconst/one` and of `combination.md`.

**Whose is what.** The brief's: the setting, the three tasks of E3, the suggestions to try (overlays between 5 and
7, three primes at one divisor, fours, overlays at deeper levels); they are its author's and were unchecked. The third text's: chains, Proposition C, the overlay at 3q (Proposition O) and the slicing step of its proof (which it credits to its brief's lead 2), Lemma S for prime powers and the remark, for p = 3 (9 | d) only, that it should hold on a general modulus, the record and its terms. Mine: Lemma S for every prime on a general modulus, with its proof (role E1's text has the case p = 3 as its Lemma 1: see the referee's comparison below); Lemma M as a lemma for several primes at once and any d′ (with one prime it is the third text's slicing); the proof of Lemma P (the statement is in the second text according to the brief); Proposition R and its four cases;
Corollary R2; the family 𝔽 as a family with fresh pairs and Theorem F; the diagonal family 𝔾 and Theorem G; the
hybrid and Theorem H; the lower bound 1.1774991551864; the conjecture; the evaluator, the climbs and the tests.

**The referee's comparison with role E1's text** (`../e1/result.md`: written by another instance at the same time and, by the coordinator's message, without seeing this text; I saw it only after the referee's report). The comparison is the referee's, of statements only (its §6), in its words:

> - **Stripping.** That text's Lemma 1 (9 | d: v_d(D) exists iff D_1, D_2 are flat at d and v_(d/3)(D′) exists, and then they are equal) is Lemma S for p = 3. W_t = D_t, and Q_(D⁰)(ζ_d) = Q_(D′)(ζ_d³) with ζ_d³ of order d/3. The two agree exactly; Lemma S is wider (every prime p with p² | d).
> - **Recursion.** Its Theorem A (b) for pairs is an inequality: K_same(D) ≤ 1 + 1/8 + u_A(D) + (1/4)(K_same(D′) − 1). Proposition R is an equality on a narrower class. They are consistent, and not the same statement.
>   - **𝒫 = ∅:** u_A = 0 and D′ = D_1/3, so the right side is 1 + 1/8 + (1/4)(K_same(D_1) − 1), which is (R). Equality.
>   - **𝒫 = {5}:** D′ contains the pairs R^5_c. From R's cases (my derivation) K_same(D′) = (7/8)K_same(D_1 mod 3^k) + (1/8)K_same(D_1), and u_A = 5/512 + (3/64)u′, where u′ is the expected number of new values of D_1 at the powers of 5. The right side minus (R) is then (3/64)u′ − (1/64)(K_same(D_1 mod 5^m) − 1) ≥ (1/32)(K_same(D_1 mod 5^m) − 1) ≥ 0. So there is equality exactly when D_1 adds nothing at the powers of 5 [second look: exactly when D_1 has no new value of the parity of r at a power of 5]; otherwise Theorem A (b) counts those values twice.
>   - **By evaluator** (`cmp_e1.py`, both sides from the definitions, seven decorations): equality for the chain of depth 3, 𝔽(1;5), 𝔽(2;5), 𝔽(3;5) and 𝔽(2;5,7). The right side is larger by 1/4096 = (1/32)(1/128) for 𝔽(2;5²) and for the 𝔾-structure of depth 2 over {5}.
>   - Its (c), u_A < 0.018323, is consistent: here u_A is 5/512 to 85/8192. Its remark that 1/512 is attained at 15 is R's term 2·4^(−q) at 3q.

For this paragraph I read that text's head and its statements (its §1); my print of its first sixty lines also showed the proof of its Lemma 1 (one paragraph). Nothing here is built on its proofs.

**Least sure, in the order in which a referee should attack.**
1. Proposition R, cases (iii) and (iv) (§3): the use of Lemma M with d′ = 1 and the bookkeeping of signs
   (−1)^(#T). Everything else stands on it. (Tested as expectations on 560 decorations, not signing by signing.)
2. Theorem G's induction step: that (D_1 mod L_N)/M is again a 𝔾-structure (units, exchanged classes) and remark
   (Sc). Tested only through seven members of the family (the deepest: depth 3 over {5}; with two primes: depth 1).
3. Theorem H: one member with n = 2 computed, none with n = 4; the claim that the limit over the depths is
   approached from below (monotone step); the exactness of the base (no coincidence among 3, 5, 7, 11).
4. Theorem F's coincidences (#SS < 2^(#A) for sets like {3, 5, 11, 13}) are by proof only, and the enclosure of
   sup 𝔽 depends on them only through L_F ≤ sup ≤ U_F.
5. The tails (σ beyond 23; the bound 29/30).
6. Corollary R2 rests on Theorem K of `combination.md` (itself under "If (O) and (T) below hold") and on the first text's Theorem 2 (0); I read neither beyond its statement.
7. The evaluator is one program; it agrees with the texts on five decorations (the record among them) and with
   floating point on 1,800 random ones.
8. §7 (a) to (d) are estimates by hand, not theorems (two of them checked on one member each); the conjecture's
   nine decimals are a guess (§7 says why).

**What failed or was left.**
- Climbing on a fixed modulus for K_same itself is useless for this question: it moves at once to fours in the LAST
  layer of 3 (17/128 at that level) and of q, which pay only because the modulus ends there (three runs, §7 (e)).
  The objective with a tail (`hill2.py`) repairs this for 3, not for the q.
- The record's own family (pairs serving several primes) is not covered by Proposition R, whose pairs R^q_c must be
  ≡ 0 modulo 3^k; I did not prove the third text's limit for it.
- The best D_1 below the first layer is not determined (an optimisation over decorations seen through all
  reductions at once); I only show 𝔽 < 𝔾 < hybrid.
- No upper bound of my own except Corollary R2.

**Files** (all in `/home/agent3/lean/lift-check/even/keven/e3/`): `kev.py` (evaluator), `fam.py` (𝔽, 𝔾; `famF-a.out`,
`famG-a.out`), `tests.py` (`test-*.out`; `run_tests2.sh` ran the second batch one at a time), `sumkinds.py` (the counts
by kind of the R tests), `consts.py` (`consts-23.out`), `consts2.py` (`consts2.out`), `consts3.py` (`consts3-23.out`),
`coro.py` (`coro.out`), `big.py` (`big-G3.out`, `big-H2.out`), `variants.py` (`variants.out`), `hill.py` (`hill-*.out`), `hill2.py` (`hill2-*.out`),
`kev-known.out`, `result.md`; `part7.md`, `part89.md`, `part-a.before-assemble.md`, `assemble.py`, `finalize.py` with its two
text files, `finalize2.py` to `finalize6.py` (how this text was put together).
**Housekeeping, with departures from the rules.** All programs in Python through `~/bin/cap2g.sh`, except: one inline
script (a patch of `tests.py` and a one-line check of a fraction) was run with the interpreter directly. For about
four seconds four of my processes ran at once (three climbs and the first batch of tests) where three are allowed.
To stop two climbs I used a kill by pattern, which also ended the shell that issued it; one climb (Z_135) stopped at
once, the other (Z_105) I stopped by process number a few seconds later; both outputs are kept as they were. The
first run of `kev.py` on the known values printed to the terminal only; `kev-known.out` is a rerun. At the start I
listed the three role folders (all empty then); I opened nothing in `e1/` or `e2/`, and no file whose name begins with
`expect` or `score`. `hill2.py` was patched once (random starts) after its first round of runs; the two outputs of that round
(`hill2-G225-11.out`, `hill2-F45-12.out`) were written by the version before. No run longer than twelve minutes. Nothing written outside my folder;
no network; nothing in Lean; nothing left running.

**After the referee's report: files and housekeeping.** `after_referee.py` (`after_referee.out`: the referee's counterexample on Z_75, its instance on Z_105, and its lead by my recursion) and `referee_changes.py`, which made the changes 1 to 21 of §11 and wrote §10 and §11 (`patch_changes.py` corrected three phrases of that script before it ran; `referee_changes2.py` made change 22, corrected one phrase of the new paragraph of change 19 and wrote "Not done"). `result.before-referee-changes.md` is my own copy of the text as it stood before the changes, identical to the text as returned. `result.as-returned.md` is the coordinator's copy of the text as returned and is untouched. For the changes I read the referee's report, the statement lines of Theorem K in `kconst/combination.md` and of Theorem 2 (0) in `kconst/one/result.md` (found by a search for their words), and the first sixty lines of `../e1/result.md`; I did not open the referee's programs or their outputs. Programs through `~/bin/cap2g.sh`, one at a time; nothing written outside my folder; nothing left running.

## 10. The referee's lead (item 7 of its report): NOT claimed here

This section records a lead of the referee, in its words. It is not a statement of this text; Theorem H and its number 1.1774991551864018… stand as they were.

> 7. **Optional: Theorem H is not the best its tools prove.** The text says it did not optimise; here is one step further.
>    - The variant: 𝔾-levels 1 to 12 over the primes 5 to 23, except that 5 leaves the overlay after level 4. From level 5 on the pairs of 3 sit at 0 modulo the full power of 5, and 5 has a plain chain of pairs below its level 4. There are no other chains, and a chain of 3 lies below level 12.
>    - Its limit is 1.1774991551865152…, against the text's 1.1774991551864018…: 1.1338·10^(−13) more.
>    - Argument: Proposition R level by level; when 5 is still open after level 4, Lemma P. No coincidence can occur, because at each signing V of the part without the chain of 5 is a translate of a single case-(iii) or case-(iv) set, or of the chain of 3's set. Its differences are ±6, ±2(q−3), ±2q, ±2(q−q′) with q, q′ ≥ 7, never ±10.
>    - Standing: my computation and my hand argument, read by nobody. The side-by-side step was tested on small analogues only (§4) [of its report]. Treat it as a lead.
>    - With chains for 7 as well, coincidences are possible (10 − 14 = 2·(11 − 13)); those numbers in `tries2.out` are estimates only.
>    - The conjecture's "tenth decimal 2" is unaffected.

**What I found beside it** (`after_referee.py`, part (C); my own recursion, exact fractions, the primes 5 to 23). The recursion level by level, with 5 leaving the overlay after level 4: below level 4, for the primes 7 to 23 still open, eight more 𝔾-steps over a chain of 3 (base 7/6 and 1); at the switch, when 5 is still open, the factor 1 + κ_5 for the plain chain of 5 on both values (Lemma P and no coincidence); then four 𝔾-steps over all seven primes. It gives **1.177499155186515238…, against Theorem H's 1.177499155186401862…: 1.13376·10^(−13) more, the referee's number.** The no-coincidence argument, as I went through it once by hand: by the four cases of Proposition R and their form at the divisors prime to 3, for every signing the set V of the part without the chain of 5 is a translate of one of {0}, the chain of 3's {0, ±6}, a case-(iii) set {0, 3s, −(q−3)s, …} or a case-(iv) set {0, qS, …} with primes q ≥ 7; the differences inside such a set are ±6, ±2(q−3), ±2q, ±2(q−q′), and none is ±10 (q = 8, q = 5 and q − q′ = ±5 are impossible for odd primes ≥ 7); so adding the chain of 5's {0, ±10} doubles the count. I found no gap. Standing: the referee's computation and hand argument and my recomputation and one reading; no member of the variant has been computed by any evaluator; no referee has read the argument. It remains the referee's lead. As it says, the conjecture's "tenth decimal 2" is unaffected, and it confirms §6's and §7's remark that Theorem H is not the optimum of what lies below the first layer.

## 11. Changes after the referee's report (made 21:37 UTC, 28 November 2026)

The text as returned at 21:02 UTC is `result.as-returned.md` (the coordinator's copy, untouched). The changes 1 to 21 were made by `referee_changes.py`, change 22 by `referee_changes2.py`; "item" is the item of the referee's §2, "request" the point of the coordinator's message that passed the report on. No statement, constant or proof step is changed except as listed; the only change that touches what a statement means is the definition of the hybrid (change 15), which the referee required. The referee read these changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 20 places, all listed in §11). Its verdict, in its words: "pass with sentences to replace. The six required changes are made as required, and no statement, constant or proof step changed beyond them." Its replacements are made (§11, the entries after 22); it has not read them as made.

1. **title** (item 2). Old: "# K_even from below: the record's family for all depths and all primes, a recursion through the first layer," New: "# K_even from below: a family like the record's, with fresh pairs for every prime, for all depths and all primes, a recursion through the first layer,"
2. **"In short", (1)** (item 2). Old: "(1) A recursion (Proposition R) gives K_same of every decoration whose first layer is the record's overlay (the two pairs of the first layer of 3 in one class modulo each q of a set 𝒫 of primes ≥ 5, one pair in every other nonzero class modulo q) over ANY decoration D_1 below it, exactly, in terms of D_1 reduced modulo random sets of the primes." New: "(1) A recursion (Proposition R) gives K_same of every decoration with a first layer like the record's overlay but with fresh pairs (hypotheses in §0; the record itself is not of this form) over ANY decoration D_1 below it, exactly, in terms of D_1 reduced modulo random sets of the primes. The hypotheses, which a short form must not drop: for each q of a set 𝒫 of primes ≥ 5 the two pairs of the first layer of 3 sit at ONE residue modulo q^(m_q), not ≡ 0 modulo q; every other nonzero class modulo q holds one pair, and these pairs are ≡ 0 modulo 3^k and modulo the other prime powers; D_1 is ≡ 0 modulo 3 and modulo every q of 𝒫."
3. **head, "Status"** (request (3)). Old: "proofs by hand; no referee has read this; nothing in Lean;" New: "proofs by hand; as returned at 21:02 UTC no referee had read it (one has since: next paragraph); nothing in Lean;"
4. **head, after "Status"** (request (3)). Old: nothing. Added: a new paragraph, "**After the referee.** …": the referee's verdict and what it did not read, in its words, and where the changes are.
5. **§0, statement 1 (Lemma S)** (item 4). Old: "The third text states this for prime powers (its Lemma 1 (ii)) and remarks in its §8 that it should hold in general, "not written out"; here it is written out." New: "The third text states this for prime powers (its Lemma 1 (ii)) and remarks in its §8, for p = 3 (9 | d) only, that the same should hold on a general modulus, "not written out"; here it is written out, for every prime p."
6. **§0, statement 2 (Lemma M)** (item 4). Old: "(−1)^(#{i : q_i ∤ b})·ε_b·ζ′^b = −v. *Given:* nothing." New: "(−1)^(#{i : q_i ∤ b})·ε_b·ζ′^b = −v. *Given:* nothing. *Credit:* with one prime this is the slicing step in the third text's proof of Proposition O ("Q(ζ) = −v iff Q_1(η) = Q_2(η) = Q_0(η) + v", then "a combination Σ_(x<q) a_x·η^x with integers a_x vanishes iff all a_x are equal"), which that text credits to its brief's lead 2. Lemma M is that slicing as a lemma for several primes at once and any d′."
7. **§0, statement 5 (Corollary R2), "Given"** (item 4). Old: "and two numbers of Theorem K as the brief states them, whose proofs I did NOT read: K_same < 1.248953 for every decoration, and < 1.014671 when 3 has no live level (used for moduli prime to 3)." New: "and two numbers whose proofs I did NOT read: K_same < 1.248953 for every decoration, which is Theorem K as `combination.md` states it ("If (O) and (T) below hold, then K_same(D) < 1.248953 for every decoration D on every odd modulus": so Corollary R2 too stands under its "If (O) and (T) hold"); and K_same < 1.014671 when 3 has no live level, which is the first text's Theorem 2 (0) ("1.014671 if 3 has no live level (in particular if 3 ∤ L)"), used for moduli prime to 3."
8. **§3, proof of Corollary R2** (item 4). Old: "K_same(D_1 mod L_N) < 1.248953 and K_same(D_1 mod L°_N) < 1.014671 (the brief's numbers; a modulus prime to 3)." New: "K_same(D_1 mod L_N) < 1.248953 (Theorem K of `combination.md`, under its "If (O) and (T) hold") and K_same(D_1 mod L°_N) < 1.014671 (the first text's Theorem 2 (0), "in particular if 3 ∤ L": a modulus prime to 3)."
9. **§0, statement 8 (Theorem H), "Given"** (item 4). Old: "*Given:* Proposition R, Lemma P, Proposition C of the third text. Along even m:" New: "*Given:* Proposition R, Lemma P, and Proposition C of the third text with the description of R(D) in its proof and its Lemma 1 (iii), as in Theorem F. Along even m:"
10. **§9, "Used from the texts", Proposition O** (item 4). Old: "I read its proof; mine is another one, by Lemma M);" New: "I read its proof; the slicing step of that proof, which it credits to its brief's lead 2, is Lemma M with one prime: Lemma M is that slicing as a lemma for several primes at once and any d′);"
11. **§9, "Used from the texts", what was not read** (item 4). Old: "From the brief, unread by me: the two numbers of Theorem K in Corollary R2; Theorem L for the sentence on β(m). Not used and not read: `root/one`, `kconst/one`, `kconst/two`, `combination.md`, the texts on K_odd." New: "Unread by me beyond the statement lines quoted in statement 5 (looked up after the referee's report): Theorem K of `combination.md`, stated there under "If (O) and (T) below hold", and Theorem 2 (0) of the first text (`kconst/one/result.md`), for the two numbers in Corollary R2. From the brief, unread: Theorem L for the sentence on β(m). Not used and not read: `root/one`, `kconst/two`, the texts on K_odd, and the rest of `kconst/one` and of `combination.md`."
12. **§9, "Whose is what"** (item 4). Old: "The third text's: chains, Proposition C, the overlay at 3q (Proposition O), Lemma S for prime powers and the remark that it should hold in general, the record and its terms. Mine: Lemma S in general with its proof; Lemma M; the proof of Lemma P" New: "The third text's: chains, Proposition C, the overlay at 3q (Proposition O) and the slicing step of its proof (which it credits to its brief's lead 2), Lemma S for prime powers and the remark, for p = 3 (9 | d) only, that it should hold on a general modulus, the record and its terms. Mine: Lemma S for every prime on a general modulus, with its proof (role E1's text has the case p = 3 as its Lemma 1: see the referee's comparison below); Lemma M as a lemma for several primes at once and any d′ (with one prime it is the third text's slicing); the proof of Lemma P"
13. **§9, "Least sure", 6** (item 4). Old: "6. Corollary R2 rests on two numbers of Theorem K that I took from the brief." New: "6. Corollary R2 rests on Theorem K of `combination.md` (itself under "If (O) and (T) hold") and on the first text's Theorem 2 (0); I read neither beyond its statement."
14. **§4, "The supremum of 𝔽"** (item 6). Old: "(width 2.5·10^(−11), nearly all of it" New: "(width 2.43·10^(−11), nearly all of it"
15. **§6, definition of the hybrid 𝔥(n; 𝒫)** (item 1). Old: "**The hybrid 𝔥(n; 𝒫).** Levels 1 to n as in a 𝔾-structure over 𝒫; below them (all ≡ 0 modulo 3^n and every q^n):" New: "**The hybrid 𝔥(n; 𝒫).** The modulus is L = 3^(n+k′)·∏_(q ∈ 𝒫∩{5,7,11}) q^(n+m′)·∏_(other q ∈ 𝒫) q^n. Levels 1 to n as in a 𝔾-structure over 𝒫, with its three conditions required modulo the full prime powers of L: for every j ≤ n and every q ∈ 𝒫 the two pairs P_(j,1), P_(j,2) are at ONE residue modulo the full power of q in L; every pair R^q_(j,c) is ≡ 0 modulo 3^(n+k′), the full power of 3 in L; and it is ≡ 0 modulo the full power in L of every other q′ ∈ 𝒫. (As first written the definition did not state the modulus, and "as in a 𝔾-structure" asked these three only modulo q^n, 3^n and q′^n; read so, the claimed value is false. The referee's counterexample, checked with my evaluator (`after_referee.out`, part (A)): on Z_75, with n = 1, 𝒫 = {5} and one chain layer of 5, the pairs at 1, 56, 27, 3, 54, 30, 60, 15, 45, where x_1 = 1 and x_2 = 56 agree modulo 5 but not modulo 25, have K_same = 4649/4096 (at 25: 1/4096); the same with 26 for 56 have K_same = 9299/8192 (at 25: 3/8192), which is what (R) and Theorem F give.) Below them (all ≡ 0 modulo 3^n and every q^n):"
16. **§7, first paragraph (the check of (c))** (item 5). Old: "1222877/1048576, which is the value with pairs minus 227/1048576 = 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)], as estimated." New: "1222877/1048576, which is the value with pairs minus 227/1048576, that is plus 2/16^4 − (37/64)(1/8)[(1/4)(5/512) + (1/8)(1/128)] = −227/1048576, as estimated."
17. **§7 (b), first sentence** (item 3). Old: "With the first layer Λ these are impossible (cases (iii), (iv) of Proposition R: for two or more primes of 𝒫 the conditions force s = 0). Outside Λ, a value at 35" New: "With the first layer Λ, the first layer itself adds none (cases (iii), (iv)); below it, in cases (i), (ii), D_1 can carry them. (In cases (iii), (iv) of Proposition R the conditions for two or more primes of 𝒫 force s = 0, resp. S = 0. The referee's instance, Λ({7}) beside a chain layer of 5 on Z_105, has 1/262144 at 35 and 1/1048576 at 105 by its evaluator and by mine (`after_referee.out`, part (B): K_same = 1189509/1048576 = (9221/8192)(129/128)). On checking it I found that in it 5 is a prime of the modulus outside 𝒫 = {7}, so that decoration is not under Proposition R's hypotheses: it is Lemma P's sum of Λ({7}) and the chain of 5, and, counted over all signings, its value at 35 arises in case (iv) of the two pairs of 3 (the value at 7 plus the chain's value at 5) and its value at 105 in case (iii) (the value at 21 plus the chain's), not in cases (i), (ii). Under Proposition R's hypotheses an instance of the sentence is a member of 𝔽 with chains of 5 and of 7 below the first layer: by the proof of Theorem F it has the product of the two chains at 25·49 in cases (i), (ii); no such member is within reach of my evaluator.) Outside Λ, a value at 35"
18. **§8, at its end** (request (4)). Old: nothing. Added: a new paragraph with seven items, "**By the referee's report** …": what the referee's tests add to the reach of mine.
19. **§9, after "Whose is what"** (request (5)). Old: nothing. Added: a new paragraph, "**The referee's comparison with role E1's text** …", quoting the referee's §6.
20. **§9, at its end** (housekeeping). Old: nothing. Added: a new paragraph, "**After the referee's report: files and housekeeping.**".
21. **new §10** (item 7). Old: nothing. Added: a new section, "## 10. The referee's lead (item 7 of its report): NOT claimed here": the referee's item 7 in its words, and what I found beside it.
22. **"In short", (5)** (not required word for word by the report; made so that the short form at the head carries the condition that item 4 puts into Corollary R2's "Given"). Old: "(5) A by-product from above (Corollary R2): every decoration with this first layer has K_same < 1.18051, given the texts' bounds." New: "(5) A by-product from above (Corollary R2): every decoration with this first layer has K_same < 1.18051, given the texts' bounds (Theorem K of `combination.md`, itself stated under "If (O) and (T) hold", and the first text's Theorem 2 (0))."

**Not done.** (a) "Least sure" 1 to 3 and "What failed" in §9 are left as written: they describe my own tests; what the referee's tests add is in §8. (b) In §7, "What speaks against it" (1), the words "the proved upper bound for the shape is 1.2478" are left as written, although that bound comes from the combination text, whose Theorem K is stated under "If (O) and (T) hold" (statement 5 now says so). (c) I did not run or open the referee's programs; what §8 says of them is by its report. (d) No member of the referee's variant (§10) was computed by an evaluator, and Theorem H's number is not changed. (e) Nothing else in the statements, constants or proofs was touched.

**After the referee's second look (replacements made 21:48 UTC, 28 November 2026).** The referee looked a second time, at the text as it stood after the entries 1 to 22 (the coordinator's copy of that text: `result.as-at-second-look.md`, untouched; the second report: `../report-referee-e3-2.md`). Its required replacements R1 to R4 and its offered R5 to R8 are made, with its words, by `second_look_changes.py`, which takes the old and the new words from the report file and replaces only at the place the report names; the example of entry 24 was first checked with my evaluator (`second_look_check.py`, `second_look_check.out`). The records above (the entries 1 to 22 and "Not done") are left as they were written, also where they quote words that are replaced now. Nothing else is changed. The referee has not read these replacements as made.

23. **§6, the hybrid, after the bracket** (R1, required). Old: "a chain of pairs of 3 (layers n+1 to n+k′ of 3, at 0 modulo every prime power of 𝒫) and, for each q ∈ 𝒫 ∩ {5, 7, 11}, a chain of pairs of q with a pair in each of the q − 1 classes (layers n+1 to n+m′ of q, at 0 modulo 3^(n+k′) and the other prime powers)." New: "a chain of pairs of 3 (layers n+1 to n+k′ of 3, at 0 modulo the full power in L of every q ∈ 𝒫) and, for each q ∈ 𝒫 ∩ {5, 7, 11}, a chain of pairs of q with a pair in each of the q − 1 classes (layers n+1 to n+m′ of q, at 0 modulo 3^(n+k′) and modulo the full powers in L of the other primes of 𝒫)."
24. **§6, in the bracket, where the Z_75 example stands** (the coordinator's request with R1). Old: nothing. Added after "which is what (R) and Theorem F give.": "The referee's second example (second look), for the chain of 3 below the levels, which must be at 0 modulo the full power in L of every prime of 𝒫 and not only modulo q^n, checked with my evaluator (`second_look_check.out`): on Z_225, with n = 1, 𝒫 = {5} and one layer of each chain, the pairs at 1, 101, 27, 153, 54, 75, 150, 180, 135, 90, 45 have K_same = 38221/32768 (at 225: 1/32768), which is the recursion's value; the same with 30, 60 for 75, 150 (the chain of 3 at 0 modulo 5 but not modulo 25) have K_same = 9555/8192 (nothing at 225)."
25. **"In short", (5)** (R2, required). Old: "given the texts' bounds (Theorem K of `combination.md`, itself stated under "If (O) and (T) hold", and the first text's Theorem 2 (0))." New: "given the texts' bounds (the third text's Theorem 1, K_same < 7/6 on powers of 3; Theorem K of `combination.md`, itself stated under "If (O) and (T) below hold"; and the first text's Theorem 2 (0))."
26. **head paragraph "After the referee", last sentence** (R3, required). Old: "The referee has not yet read these changes." New: "The referee read these changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 20 places, all listed in §11). Its verdict, in its words: "pass with sentences to replace. The six required changes are made as required, and no statement, constant or proof step changed beyond them." Its replacements are made (§11, the entries after 22); it has not read them as made."
27. **§11, first paragraph, last sentence** (R3, required). Old: "The referee has not yet read these changes." New: "The referee read these changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 20 places, all listed in §11). Its verdict, in its words: "pass with sentences to replace. The six required changes are made as required, and no statement, constant or proof step changed beyond them." Its replacements are made (§11, the entries after 22); it has not read them as made."
28. **§8, "By the referee's report", *Recomputations*** (R4, required). Old: "every constant of this text, "written from the statements" in exact fractions, equals the text's, except the two slips of §11" New: "every constant that its §3 lists (those of the statements and of §3 to §6, Corollary R2's, and the arithmetic of §7 (c), (d) and of the two variants), "written from the statements" in exact fractions, equals the text's, except the two slips of §11; by its second look, it did not recompute the climbs' values of §7 (e) nor the fractions inside the hand estimates of §7 (a), (b)"
29. **head paragraph "After the referee", after the quoted verdict** (R4, required). Old: nothing. Added after "by a hand argument of my own that nobody has read."": "(by its second look, "every constant" there means every constant listed in its §3)"
30. **§7 (b)** (R5, offered). Old: nothing. Added after "no such member is within reach of my evaluator.": "An instance under the hypotheses that is within reach (the referee's, second look, a sample): Λ({5,7}) on Z_3675 with the pairs at 1366, 2591, 2352, 2058, 1029, 1500, 1725, 1950, 1125, 1875 over single elements at 525, 1050, 1575, 2100, 2625, 3150, 735, 1470, 2205, 2940; over 138 states of the eight R-pairs, all states of the two pairs of 3 and all states of D_1, a value at 1225 met at no smaller divisor occurs in cases (i), (ii) only, with all eight R-pairs of sum 0. [The referee's sample, by its second report: not mine, and not recomputed by me.]"
31. **§3, proof of Corollary R2 (line 193 of the text as at the second look)** (R6, offered). Old: ""If (O) and (T) hold"" New: ""If (O) and (T) below hold""
32. **§9, "Least sure", 6 (line 504 of the text as at the second look)** (R6, offered). Old: ""If (O) and (T) hold"" New: ""If (O) and (T) below hold""
33. **§9, inside the referee's quoted comparison** (R7, offered). Old: nothing. Added after "equality exactly when D_1 adds nothing at the powers of 5": "[second look: exactly when D_1 has no new value of the parity of r at a power of 5]"
34. **§10, inside the referee's quoted item 7** (R8, offered). Old: nothing. Added after "small analogues only (§4)": "[of its report]"
