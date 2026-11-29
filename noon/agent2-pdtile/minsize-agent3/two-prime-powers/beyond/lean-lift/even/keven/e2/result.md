# Role E2: outside shape (1b) every decoration has K_same < 1.176773, below the record 1.177368 of shape (1b); so K_even is the supremum over shape (1b) alone. Given Theorems K and Q, the first text's Lemmas N and C with its sums, and the third text; with K_odd also: < 1.173886 (28 November 2026, evening; a fresh instance)

**Status.** Written by one instance in one sitting (begun at 20:11 UTC by the machine's clock, this text closed at 21:01 UTC); not formalised; as returned, no referee and no person had read it (one referee has since: next paragraph); nothing searched in print (no network). Proofs by hand; every lemma tested by exact counts over all signings with programs written here (section 3; no failure), Lemma 4 and Lemma 6 (c) only indirectly (Lemma 4 through Lemma 5, Lemma 6 (c) through the bounds for P(F_ε ≠ ∅)). The result is **conditional on what section 4 lists as Given**, most of all on Theorem K (K_same < 1.248953 for every decoration), on the first text's Lemmas N and C with its count of cells and its sums, on the third text's recursion and Theorem 1, and on Theorem Q of `quarter/one` (shares of bad signings). **K_odd (today's chain of texts, which I did not read) is not needed**: Lemma 7 gives K_other ≤ 0.687022 from the same tools; with K_odd ≤ 0.660888 in its place four lines of the table improve (the numbers in brackets). **The smallest margin is 0.0006** (1.176773 against 1.177368; 0.0034 with K_odd).

**After the referee.** On 28 November 2026 one fresh instance, briefed to assume that the text is wrong, refereed the text as returned (kept untouched as `result.as-returned.md`; its report is `../report-referee-e2.md`, its programs are in `../referee-e2/`). Its verdict, in its words: "I found no gap. Every numbered statement holds as proved, conditional on the texts it names, and every constant and table line agrees with my own recomputation. Two things do need changing: the credits for Lemmas 1, 2 and 7, and one hypothesis of Theorem 3." What it did not read or check, in its words, in short (its section 5): "The quoted texts' proofs. I read only what is used, and did not referee it"; "β(7) = 7/32, Lemma R of `quarter/one` and the tail 5.5·10⁻⁵ are taken as stated"; "The other K_odd texts. Not opened; the bracketed numbers are checked as arithmetic only"; "The author's programs. Not read and not rerun"; "Searches reach 15 elements and the primes 3, 5, 7 (11 and 13 only in the runs on Lemma 4 and the shares). Every bound except those of OO with a single element, (β) n = 2 and Lemma 3 is far above what any decoration reached. So for the binding line the tests confirm the steps, not the constant"; "Print. Nothing searched (no network)". Its required changes (its 2.1 to 2.7) are made; they are listed, each with its place, the old wording and the new, in the new last section 9, "Changes after the referee's report". No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (its 2.3: the types are now named); besides that, in section 1 the credit inside the statement of Lemma 7 and in Corollary 4 (iii) is reworded, the sentence on rounding is added to the constants, and the value of the decoration of 2.10 is added to the remark "From below". What the changes say in short: **Lemmas 1 and 2 are not new** (they are Corollaries S2 and S1 of the second text for p = 3, which I had not read), and **Lemma 7 goes the way of the K_odd base text in its frame and its binding case** (its Theorem 2 and Lemma T, which I had not read), less far; section 5 now says so. The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 16 places). Its verdict, in its words: "pass with sentences to replace. No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis." Its replacements are made (section 9); it has not read them as made.

**Errors found in the brief or the texts.** None. One trap that I fell into and that a reader of the first text may share: the weight 1/8 of the pattern 3 in shape (1c) is attained as P(v_d new at d) by {1, 3, 4, 6, 7} on Z_9 (three single elements at 1, 4, 7 and {3, 6}), but K_same of that decoration is 17/16, not 9/8: in half of the event v_9 = v_1 (`extras_e2.out`). "New at d" does not compare with v_1.

## 1. What is claimed

**Setting and notation.** As in the brief. D is a decoration of r elements on Z_L, L = 3^a·M odd, 3 ∤ M; signs independent and uniform; v_d = v_d(D) the integer with Q_ε(ζ_d) = −v_d when there is one; V_ε(D) the set of these values; [r] the class of r modulo 2. For a ≥ 1: D_t (t = 0, 1, 2) is the part of D that is ≡ t (mod 3), n_t = |D_t|, r_0 = n_0. A sub-multiset T **vanishes at d** (for a signing) if Σ_(b∈T) ε_b ζ_d^b = 0. "D mod M" is D read modulo M, a decoration of r elements on Z_M; its values are the v_d(D), d | M. For a decoration C, K_other(C) is the expected number of values ≢ |C|.

**Normal form.** If 3 | L and every element is ≡ 0 (mod 3), D/3 on Z_(L/3) has the same V_ε for every signing (the first text, §6b). After finitely many divisions: either 3 ∤ L, or 3 | L and n_1 + n_2 ≥ 1. In the second case D is of exactly one of four **types**: **(β)** exactly one of the classes 1, 2 is occupied (write T for it and n = |T|); **OO** both occupied, n_1, n_2 odd; **mixed** both occupied, one odd and one even; **EE** both occupied, both even. In the first text's shapes: EE is shape (1b); OO and mixed are shape (1a) with one cell; (β) is shape (1c) or (0) (or (1a) and (1c) at once); 3 ∤ L is shape (0). (Its §6b; for (β): level 1 is not live, and if 3 has a live level 3^(i₁), i₁ ≥ 2, the classes of 0 and of T are two cells of it.) **So "not of shape (1b)" means: 3 ∤ L, or type (β), OO or mixed in the normal form.** These are the shapes of role E2.

Constants (all rounded up; `sums_e2.out`; the table of Theorem 3 and the six numbers of Lemma 7 in 2.11 are computed from the unrounded sums R₁ and Λ₅, in exact fractions with the whole allowance for the tail, and rounded up once at the end; four of them, 1.169863 and 1.161846 in the table and 0.344106 and 0.328470 in 2.11, do not follow from the six-digit constants printed here, which would give 1.16986319, 1.16184601, 0.34410650, 0.32847013 (by the referee's report); nothing depends on it): σ₀ = 0.014671 (the first text's sum of shape (0)); K̄ = 1.248953 (Theorem K); κ_odd = 0.660888 (≥ K_odd); Λ₅ < 0.172351, the sum over the patterns without the prime 3 of 2^(−(G−1))·∏_p 2^(−(p−2)); R₁ < 0.086204, the same sum over the patterns that contain 3 with rank 1 and at least one more prime (R₁ is half of Λ₅ up to the allowance for the tail); S̄ = 1/2 + σ₀ = 0.514671; Σ′(1c) < 0.082285, the first text's weights of shape (1c) summed over the patterns that are not powers of 3; b₇ = 905/4096 = 0.220948; κ₁ = Λ₅ + S̄ < 0.687022 (Lemma 7).

> **Lemma 1 (a layer; every D, 9 | d).** v_d(D) exists iff D_1 vanishes at d, D_2 vanishes at d and v_d(D_0) exists; then v_d(D) = v_d(D_0) = v_(d/3)(D_0/3).
>
> **Lemma 2 (the level 3m; every D, 3 ∤ m, m | M).** v_(3m)(D) exists iff (i) Q_(D_1)(η) = Q_(D_2)(η) for η of order m, and (ii) the decoration D⁺ = (D_0 ∪ D_1) mod M with the signing ε′ = (ε on D_0, −ε on D_1) has a value at m; then v_(3m)(D) = v_m(D⁺)[ε′]. If one of D_1, D_2 is empty: whenever v_(3m)(D) exists, v_m(D) exists and is equal.
>
> **Theorem 1 (reduction in type (β)).** Let D be of type (β) and F_ε = { d : 9 | d | L, T vanishes at d } (it depends on the signs of T only). Then for every signing
> V_ε(D) = V_ε(D mod M) ∪ { v_d(D_0) : d ∈ F_ε, v_d(D_0) exists }.
>
> **Lemma 3 (the values of the other parity at one level of 3).** Let C be a decoration on Z_L, i ≥ 1 with 3^i | L, 𝓜 any set of divisors of M, and N = #{ v ≢ |C| (mod 2) : v = v_(3^i·m)(C) for some m ∈ 𝓜 }. Then E N ≤ S̄ = 1/2 + σ₀ < 0.514671. (Given: Lemmas 1, 2; σ₀; Lemma C with the patterns for Λ₅; Theorem K; Theorem Q. E N = 1/2 for {1, 2} on Z_3, i = 1, 𝓜 = {1}: the bound is within σ₀ of the best possible.)
>
> **Lemma 4 (relations with few terms).** Let g > 1 be odd and squarefree and a ≠ 0 a rational relation between the g-th roots of unity (a ∈ K_g of the first text's §1) with exactly t nonzero coordinates. Then t ≥ 3 and t ≠ 4; if t = 3, a is constant on a coset of the subgroup of order 3 of Z_g and 0 elsewhere; if t = 5, the same with the subgroup of order 5.
>
> **Lemma 5 (two to five elements).** Let T be a multiset of n elements of Z_L with a signing that vanishes at some d | L, d > 1.
> (0) n = 2 or 4: at every residue modulo d the signs of T add up to 0; in particular σ(T) = 0.
> (a) n = 3: the signing is constant (all signs equal), and the residues of T modulo d are x, x + d/3, x + 2d/3.
> (b) n = 5: either **(I)** the signing is constant and the residues modulo d are x + j·d/5, j = 0, …, 4; or **(II)** it is not constant, 3 | d, and for some x the signs at each of the residues x, x + d/3, x + 2d/3 (mod d) add up to one number u = ±1, and at every other residue to 0.
>
> **Lemma 6 (levels of 3; v_3(d) is the exponent of 3 in d).** (a) n = 3: all d at which T vanishes (for any signing) have the same v_3(d) ≥ 1; the probability that T vanishes somewhere is at most 1/4. (b) n = 5: the signings that are not constant and vanish somewhere have probability at most 3/16, and all d at which one of them vanishes have the same v_3(d) ≥ 1; the constant signings have probability 1/16. (c) n = 5 and i ≥ 1 fixed: the probability that T vanishes at some d with v_3(d) = i is at most 3/16.
>
> **Lemma 7 (the other parity, every decoration).** K_other(C) ≤ κ₁ := Λ₅ + 1/2 + σ₀ < 0.687022 for every decoration C on every odd modulus. (Given: Lemmas 1, 2, 3, 6 with what they are given. It does not depend on the texts on K_odd, by which the supremum is 0.660887…. But its frame (the normal form, the cases by (n_1, n_2)) and its binding case are theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T have them and go further; in the other cases the steps differ; see section 5.)
>
> **Theorem 3 (the bounds).** Let D be in normal form with 3 | L and of type (β), OO or mixed. Then K_same(D) is less than the number in the table. (Given: section 4. κ is any number with K_other(C) ≤ κ for every decoration C: with κ₁ = 0.687022 of Lemma 7 the first number of the last column, with κ_odd = 0.660888 the number in brackets.)
>
> | type | case | K_same(D) − 1 is less than | K_same(D) < |
> |---|---|---|---|
> | (β) | n = 1 | σ₀ | 1.014671 |
> | (β) | n = 2; n = 4 | σ₀ + c_n·(K̄ − 1), c_2 = 1/2, c_4 = 3/8 | 1.139148; 1.108029 |
> | (β) | n ≥ 6 even | 17/192 + Σ′(1c) | 1.170827 |
> | (β) | n = 3 | σ₀ + S̄/4 | 1.143339 |
> | (β) | n = 5 | σ₀ + κ/16 + 3·S̄/16 | 1.154111 (1.152478) |
> | (β) | n ≥ 7 odd | σ₀ + b₇·κ | 1.166467 (1.160693) |
> | OO | n_1 = 1 or n_2 = 1 | σ₀ + R₁ | 1.100875 |
> | OO | (3, 3) | σ₀ + R₁ + (K̄ − 1/2)/16 | 1.147685 |
> | OO | (3, 5), (5, 3) | σ₀ + R₁ + 3·K̄/64 | 1.159420 |
> | OO | (5, 5) | σ₀ + R₁ + 13·K̄/256 | 1.164299 |
> | OO | one class 3 or 5, the other ≥ 7 | σ₀ + R₁ + b₇·K̄/4 | 1.169863 |
> | OO | both ≥ 7 | σ₀ + R₁ + b₇²·K̄ | 1.161846 |
> | mixed | the odd class has 1 element | σ₀ + R₁ | 1.100875 |
> | mixed | … 3 elements | σ₀ + R₁ + S̄/8 | 1.165209 |
> | mixed | … 5 elements | σ₀ + R₁ + (κ/16 + 3·S̄/16)/2 | 1.170595 (1.169778) |
> | mixed | … ≥ 7 elements | σ₀ + R₁ + b₇·κ/2 | **1.176773** (1.173886) |
>
> **Corollary 4.** (i) Every decoration that is not of shape (1b) has K_same < 1.176773 < 9876481/8388608 = 1.177368… ≤ K_even (with K_odd: < 1.173886). So **K_even = sup { K_same(D) : D of shape (1b) }**: the shapes (1c), (1a), (0) do not matter for K_even. (ii) K_even ≤ 1.247776 (the combination text's bound for shape (1b); before: 1.248953, which came from shape (1c)). (iii) K_odd ≤ 0.687022 by Lemma 7 (by the brief, today's texts have K_odd = 0.660887…; Lemma 7 does not depend on them, but its number does not come by a second road: its frame and its binding case, which gives the number, are those of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5).
>
> **From below (a remark, proved in 2.10).** For a pair at one element x ≡ 1 (mod 3) added to 3·D′: K_same ≥ (1 + K_same(D′))/2. So the supremum over type (β) (shape (1c)) is at least (1 + K_even)/2 ≥ 18265089/16777216 = 1.088684. With the line n = 2 of the table (whose proof gives σ₀ + (K_same(D_0) − 1)/2): for a pair in the class, the supremum lies between (1 + K_even)/2 and (1 + K_even)/2 + σ₀. I do not know the suprema of the three types; the search of section 3 found nothing above 1.0887. The decoration of 2.10 itself, with x = 1 (the pair {1, 1} with 3·(the record), 26 elements on Z_382725), has K_same = 18334211/16777216 = 1.092804, by the referee's report, which evaluated it on Z_382725; that exceeds (1 + record)/2 = 18265089/16777216 by 34561/8388608. (My own check, made after the report, is not an evaluation on Z_382725: by 2.10 and Theorem 1 the value is half the record plus half the expected number of values of the parity of r of D mod 175 when the two signs at 1 do not cancel; that number is 4228865/4194304 by `below_e2.py`, over the 3^13 states of the thirteen pairs, which gives the same 18334211/16777216, and K_same(D mod 175) = 16919043/16777216, as in the referee's output `../referee-e2/rbelow.out`.) By the referee: "The value lies inside the stated interval [(1 + K_even)/2, (1 + K_even)/2 + σ₀]. Nothing proved changes."

**Not proved.** The suprema of K_same over the types (β), OO, mixed (between about 1.09 and my bounds); anything about shape (1b).

## 2. Proofs

**2.1 Lemma 1.** Let ζ have order d, 9 | d. ζ³ has order d/3 and [Q(ζ) : Q(ζ³)] = φ(d)/φ(d/3) = 3; ζ is a root of X³ − ζ³; so 1, ζ, ζ² is a basis of Q(ζ) over Q(ζ³). For an integer v,
Q_D(ζ) + v = (Q_(D_0)(ζ) + v) + ζ·A_1 + ζ²·A_2, A_t = Σ_(b ∈ D_t) ε_b ζ^(b−t),
and Q_(D_0)(ζ) + v, A_1, A_2 lie in Q(ζ³) (3 | b for b ∈ D_0, 3 | b − t for b ∈ D_t; 3 | L, so this does not depend on the representative). So Q_D(ζ) = −v iff A_1 = A_2 = 0 and Q_(D_0)(ζ) = −v; and A_t = ζ^(−t)·Q_(D_t)(ζ). Last, Q_(D_0)(ζ) = Q_(D_0/3)(ζ³). ∎

**2.2 Lemma 2.** (The slicing of the third text's Proposition O, for a general D.) Let ζ have order 3m, ξ = ζ^u, η = ζ^w with u ≡ 1 (mod 3), u ≡ 0 (mod m), w ≡ 0 (mod 3), w ≡ 1 (mod m): orders 3 and m, ζ^b = ξ^b·η^b. So Q_D(ζ) = Q_0(η) + ξ·Q_1(η) + ξ²·Q_2(η) with Q_t(η) = Σ_(b ∈ D_t) ε_b η^b. Q(ζ) has degree 2 over Q(η), so 1, ξ are independent over Q(η), and ξ² = −1 − ξ: Q_D(ζ) = −v iff Q_1(η) = Q_2(η) and Q_0(η) + v = Q_1(η). The second equation says Q_0(η) − Q_1(η) = −v: the decoration D⁺ with the signing ε′ has the value v at m. If D_2 is empty (or D_1): Q_1(η) = Q_2(η) = 0, hence Q_D(η) = Q_0(η) = −v. ∎

**2.3 Theorem 1.** The divisors of L are of three kinds. d | M: the values of D mod M. 3 ∥ d: by Lemma 2 (one class empty) the value, if it exists, is v_(d/3)(D), a value of D mod M. 9 | d: by Lemma 1 the value exists iff T vanishes at d (the empty class always does) and v_d(D_0) exists, and is v_d(D_0). ∎

**2.4 The accounting (every D in normal form with 3 | L).** For every signing
#(V_ε(D) ∩ [r]) ≤ #(V_ε(D mod M) ∩ [r]) + N₁ + N₂,
N₂ = #{ v ≡ r : v ≠ v_1(D), v = v_d(D) for some d with 9 | d }, N₁ = #{ v ≡ r : v is met at some d with 3 ∥ d, at no d | M and at no d with 9 | d }.
(A) E #(V_ε(D mod M) ∩ [r]) = K_same(D mod M) < 1 + σ₀: 3 ∤ M, shape (0) of the first text's Theorem 2.
(B) By Lemma 1, the values at the d with 9 | d are the v_d(D_0), d ∈ F_ε := { d : 9 | d, D_1 and D_2 vanish at d }; F_ε depends on the signs of D_1 ∪ D_2 only, the v_d(D_0) on those of D_0 only. v_1(D) = v_1(D_0) − σ(D_1) − σ(D_2).
(C) In type (β): N₁ = 0 (Lemma 2). In types OO and mixed: **E N₁ ≤ R₁.** Proof: let v be counted in N₁ and d the least divisor with v_d = v. Every divisor at which v is met has the form 3m′, m′ | M; so d = 3m, v_(d/3) ≠ v (d/3 | M) and v_(d/p) ≠ v for p | m (d/p < d): v_d is new at d. If m = 1: v_3 exists only if σ(D_1) = σ(D_2) (Lemma 2 with m = 1), so n_1 ≡ n_2, type OO, and v_3 = σ(D_1) − σ(D_0) ≡ n_1 + n_0 ≢ r: not counted. So m > 1. By the first text (its Lemma N and §6) d is fully live for B with a pattern d*, different d have different patterns, k(d) ≥ G(d*), and by its Lemma C, P(v_d new at d) ≤ 2^(−(G(d*)−1))·∏_(p | d) 2^(−(p−2)). The pattern contains 3 with rank 1 (both classes 1, 2 are occupied, so level 1 is live and is the first live level; v_3(d) = 1) and the primes of m. Summing over these patterns gives R₁. ∎

**2.5 Lemma 4.** Induction on the number of primes of g. Notation of the first text's §1: for a prime p | g, g′ = g/p, Z_g = Z_p × Z_(g′), a_x the slice x of a (a function on Z_(g′)), σ_x(a) its value in Q(θ); a ∈ K_g iff σ_0(a) = … = σ_(p−1)(a) =: w ((1.3) there). For g = p: θ = 1, a is constant on Z_p, t = p; so t ≥ 3, t = 3 only for p = 3, t = 5 only for p = 5, never 4: the claims hold. Let g have at least two primes, the lemma hold for g′, and p be any prime of g.
*w = 0.* Every slice lies in K_(g′). A nonzero slice has at least 3 nonzero coordinates (induction). If t ≤ 5 there is exactly one nonzero slice a_x; it has t nonzero coordinates, so t ∈ {3, 5} and a_x is constant on a coset of the subgroup of order t of Z_(g′); in Z_g this is a coset of the subgroup of order t.
*w ≠ 0.* Every slice is nonzero, so t ≥ p ≥ 3. Let t ≤ 5 and t_x ≥ 1 the number of nonzero coordinates of the slice x. For two slices x, x′ the difference a_x − a_(x′) lies in K_(g′) (σ_x = σ_(x′)) and has at most t_x + t_(x′) nonzero coordinates. If t_x = t_(x′) = 1 the difference has at most 2, so it is 0: the two slices are equal. p = 5: t = 5, all t_x = 1, all slices equal: a is constant on a coset of the subgroup of order 5. p = 3: (t_x) is (1,1,1), (2,1,1), (3,1,1) or (2,2,1) up to order. (1,1,1): the three slices are equal, a is constant on a coset of the subgroup of order 3, t = 3. In the other three there are slices x, x′ with t_x = 1 and t_(x′) ∈ {2, 3}; their difference is not 0 (different numbers of nonzero coordinates) and has at most t_(x′) + 1 ≤ 4 nonzero coordinates, hence exactly 3 (induction: at least 3, not 4), and then it is constant on a coset of the subgroup of order 3 of Z_(g′); but 3 ∤ g′. Contradiction. So for t ≤ 5 only t = 3 and t = 5 occur, in the form claimed. (If g′ = 1 in a step — it is not, g has two primes — K_1 = 0.) ∎

**2.6 Lemma 5.** Fix d, g = rad(d), d₀ = d/g, and the cells and places of the first text's §1 for the multiset T (a cell is a class modulo d₀; the element b of the cell c has the place y = ((b mod d) − c)/d₀ ∈ Z_g; s^c_y is the sum of the signs at the place y of the cell c). By its (1.1), (1.2) with v = 0: T vanishes at d iff s^c ∈ K_g for every cell c. The number of nonzero coordinates of s^c is at most the number of elements of the cell. By Lemma 4 a cell with s^c ≠ 0 has t_c ≥ 3 of them, t_c ∈ {3, 5} if t_c ≤ 5. With n ≤ 5 at most one cell has s^c ≠ 0.
(0) n ∈ {2, 4}. Suppose a cell has s^c ≠ 0: t_c = 3 (n < 5), s^c = u ≠ 0 on three places and 0 on the others. n = 2 is too small. n = 4: three places hold one element each; the fourth element lies at one of them (sizes (2,1,1): the sums are 0 or ±2 at one place and ±1 at the others, not equal), or at another place of the cell (a fourth nonzero coordinate), or in another cell (which then has s ≠ 0 with one nonzero coordinate). All impossible. So every s^c = 0.
(a), (b) n odd: the sum of all s^c_y is odd, so exactly one cell c* has s ≠ 0, and all places of the other cells, and all places of c* outside the coset, have the sum 0, hence an even number of elements.
t = 5 (n = 5): five places y₀ + j·g/5 with one element each and the common sum u = ±1: the signing is constant, and the residues modulo d are c* + d₀·(y₀ + j·g/5) = x + j·d/5. This is (I).
t = 3: three places y₀ + j·g/3 with the common sum u ≠ 0; residues x + j·d/3 modulo d. n = 3: one element each, u = ±1, the signing is constant: (a). n = 5: the two other elements lie together at one place outside the three, with opposite signs (the sizes at the three places are (1,1,1), u = ±1); or at the three places, sizes (3,1,1) with u = ±1 at the single places and so also at the triple place (sizes (2,2,1) would give sums of two parities; one extra element at the three places and one outside is excluded by the even number outside). In both cases the signing is not constant (a pair of opposite signs; three signs with the sum ±1). This is (II). ∎

**2.7 Lemma 6.** (a) By Lemma 5 (a) the residues modulo d are x + j·d/3: two elements of T differ by ±d/3 modulo d, so v_3(d) = 1 + v_3(b − b′) for any two elements, a number fixed by T. Only the two constant signings vanish: 2/8.
(b), (c) Let a signing that is not constant vanish at d, i = v_3(d) ≥ 1. By (II) the three residues x + j·d/3 are congruent modulo 3^(i−1) and pairwise different modulo 3^i, and elements at one residue modulo d are congruent modulo 3^i. So the partition of T into classes modulo 3^i has sizes (3,1,1) (the triple place holds three elements, or the pair lies in the class of one of the three) or (2,1,1,1) (the pair lies in a fourth class). *Sizes (3,1,1)*, classes {a, a′, a″}, {y}, {z}: in either form of (II) the signing satisfies ε_y = ε_z = ε_a + ε_(a′) + ε_(a″); there are 2·3 = 6 such signings. *Sizes (2,1,1,1)*, classes {u, u′}, {x}, {y}, {z}: two elements at one residue modulo d lie in one class modulo 3^i, so the pair is {u, u′} and ε_x = ε_y = ε_z, ε_u = −ε_(u′): 4 signings. So at most 6 of the 32 signings are non-constant and vanish at a d of this level. *Only one level.* Suppose non-constant signings vanish at d and at d′ with i = v_3(d) < i′ = v_3(d′). The three triple residues at d′ are congruent modulo 3^(i′−1), hence modulo 3^i: a class modulo 3^i with at least three elements. So the sizes modulo 3^i are (3,1,1) and the triple at d′ is {a, a′, a″}; then y and z do not lie at the triple residues of d′ (they are not ≡ a modulo 3^i), so they are the pair of (II) at d′ and are congruent modulo d′, hence modulo 3^i; but they lie in different classes modulo 3^i. Contradiction. This proves (b). (c): if some non-constant signing vanishes at a d with v_3(d) = i, then not all five elements are congruent modulo 3^i, and no constant signing vanishes at such a d ((I) puts all five residues in one class modulo d/5, hence modulo 3^i): at most 6/32. Otherwise only the two constant signings can: 2/32. ∎

**2.8 Lemma 3.** For 1 ≤ j ≤ i let C^(j) = { b/3^(j−1) : b ∈ C, 3^(j−1) | b }, a decoration on Z_(L/3^(j−1)), and E = C^(i). Lemma 1 for C^(j) at the divisor 3^(i−j+1)·m, j = 1, …, i − 1 (it is divisible by 9), one after the other: v_(3^i·m)(C) exists iff for every j < i the two classes (C^(j))_1, (C^(j))_2 vanish at 3^(i−j+1)·m, and v_(3m)(E) exists; then they are equal. Put λ = |C| − |E|, the number of elements in these classes.
*λ odd.* One of these classes has an odd number of elements, and every value counted in N needs it to vanish at some divisor: an event G on its signs with P(G) ≤ 1/4 (one element: never; three, five: Lemma 6; ≥ 7: Theorem Q, β(m) ≤ 1/4 for odd m ≥ 5). The values counted are values of E, and v ≢ |C| means v ≡ |E|. The signs of E are disjoint from those of the class. So E N ≤ P(G)·K_same(E) ≤ K̄/4 < 0.312239 (Theorem K).
*λ even.* N ≤ #{ v ≢ |E| : v = v_(3m)(E), m ∈ 𝓜 }. Write E_0, E_1, E_2 for the classes of E modulo 3, e_t their sizes. By Lemma 2, v_(3m)(E) = v_m(E⁺)[ε′] for m in F′ := { m : Q_(E_1)(η_m) = Q_(E_2)(η_m) }, with E⁺ = (E_0 ∪ E_1) mod M of e_0 + e_1 elements and ε′ uniform on it.
 – e_2 even: v ≢ |E| iff v ≢ |E⁺|. So N ≤ #(V_(ε′)(E⁺) ∖ [|E⁺|]) and E N ≤ K_other(E⁺) ≤ Λ₅ < 0.172351. (E⁺ lives on Z_M, 3 ∤ M. A value v ≢ |E⁺| is not v_1; at the least divisor d > 1 where it is met it is new; by the first text's Lemma N, §6 and Lemma C, d is fully live with a pattern without 3, different d have different patterns, and P(v_d new at d) ≤ 2^(−(G−1))·∏ 2^(−(p−2)).)
 – e_2 odd: v ≢ |E| iff v ≡ |E⁺|. So N ≤ [F′ ≠ ∅]·#(V_(ε′)(E⁺) ∩ [|E⁺|]) ≤ [F′ ≠ ∅] + (#(V_(ε′)(E⁺) ∩ [|E⁺|]) − 1), the last bracket being ≥ 0 (v_1 is there). So E N ≤ P(F′ ≠ ∅) + K_same(E⁺) − 1 < 1/2 + σ₀. Here F′ ≠ ∅ says that the multiset E_1 ∪ E_2 modulo M (not empty), with the signing (ε on E_1, −ε on E_2), vanishes at some m | M (m = 1: the sum is 0): never for one element; for two elements only if the two signs agree in the one way that cancels, probability at most 1/2; for three or more at most 3/8 (Theorem Q).
The largest of the three numbers is 1/2 + σ₀. ∎

**2.9 Theorem 3.** By 2.4, K_same(D) − 1 < σ₀ + E N₁ + E N₂, with E N₁ = 0 in type (β) and E N₁ ≤ R₁ in types OO, mixed. It remains to bound E N₂, where N₂ counts the values v ≡ r, v ≠ v_1(D), among the v_d(D_0), d ∈ F_ε (2.4 (B)). Throughout, K_same(D_0) < K̄ (Theorem K) and K_other(D_0) ≤ κ (Lemma 7, or K_odd); P_van(T) is the probability that T vanishes at some d | L, at most β(|T|).
Facts on P_van, from Lemmas 5, 6 and Theorem Q: 0 for one element; ≤ 1/2 for an even number (two: the signs must be opposite; ≥ 4: 3/8); ≤ 1/4 for 3 and for 5 (5: constant 1/16, not constant 3/16); ≤ b₇ for odd n ≥ 7 (β(7) = 7/32; β(n) ≤ b(n) ≤ 905/4096 for odd 9 ≤ n ≤ 25 by the table of `quarter/one`, the largest being b(15); β(n) < 1/√n ≤ 1/√27 < 0.1925 for odd n ≥ 27).

*Type (β), n even.* r ≡ r_0. n = 2, 4: on F_ε ≠ ∅, σ(T) = 0 (Lemma 5 (0)), so v_1(D) = v_1(D_0), which is a value ≡ r_0 of D_0 and is not counted: N₂ ≤ [σ(T) = 0]·(#(V(D_0) ∩ [r_0]) − 1), E N₂ ≤ c_n·(K_same(D_0) − 1) < c_n·(K̄ − 1). n ≥ 6 (this argument holds for every even n; it does not use 2.4): if 3 has no live level, K_same(D) < 1 + σ₀ (shape (0)). Otherwise D has shape (1c), and as in §2 of the combination text, K_same(D) − 1 ≤ E #W₃ + Σ over the patterns d* that are not powers of 3 of ω_(1c)(d*) < E #W₃ + Σ′(1c), where W₃ is the set of the values ≡ r, ≠ v_1, met at some 3^i, and E #W₃ = K_same(D mod 3^a) − 1 (the third text's Corollary 2). For D mod 3^a on Z_(3^a) the third text's Lemma 2 applies with the first layer W = T (one top class, the other empty) and inner decoration D′: its event A_e is empty (its E_1 says that the sums of the two top classes are equal, and one of them is the empty sum 0), its g = σ(T)/3 is even, so Y_o is empty; Z ⊆ {σ(T) = 0}, P(Z) ≤ c_n; Y_e ⊆ {T is flat at some level ≥ 2, σ(T) ≠ 0}, of probability X(B) ≤ ξ(n) for B = (T − t)/3 (its §3, with the quoted Theorem B). With K_same(D′) < 7/6 (its Theorem 1): E #W₃ < c_n/6 + 7·ξ(n)/6, which is 1/12, 1/16, 17/192, 63/768 for n = 2, 4, 6, 8 and at most (63/256)/6 + (7/6)(309/8192) < 0.085023 for n ≥ 10: at most 17/192.

*Type (β), n odd.* r ≢ r_0: N₂ counts values of the other parity of D_0. n = 1: F_ε = ∅. n = 3: F_ε ≠ ∅ only for the two constant signings of T (probability ≤ 1/4), and then F_ε lies in one level, F_ε ⊆ { 3^i·m } with i = i(T) ≥ 2 (Lemma 6 (a)); given the signs of T, Lemma 3 for C = D_0 (r_0 = |C|) and 𝓜 = { m : 3^i·m ∈ F_ε } gives E N₂ ≤ S̄. So E N₂ ≤ S̄/4. n = 5: for the constant signings (1/16) N₂ ≤ #(V(D_0) ∖ [r_0]), expectation ≤ κ; for the others that vanish (≤ 3/16) F_ε lies in one level (Lemma 6 (b)) and Lemma 3 gives S̄: E N₂ ≤ κ/16 + 3·S̄/16 (S̄ < κ, and the two probabilities are at most 1/16 and 3/16). n ≥ 7: E N₂ ≤ P_van(T)·K_other(D_0) ≤ b₇·κ.

*Type OO.* r ≡ r_0: N₂ counts values ≡ r_0 of D_0 other than v_1(D) = v_1(D_0) − σ(D_1) − σ(D_2); so E N₂ ≤ P(F_ε ≠ ∅)·K̄, and F_ε ≠ ∅ needs D_1 and D_2 to vanish at a common d.
 – a class with one element: F_ε = ∅.
 – (3, 3): both signings constant; P(F_ε ≠ ∅) ≤ 1/16. Reversing all signs of D_2 keeps F_ε and exchanges {σ(D_1) + σ(D_2) = 0} with its complement inside {F_ε ≠ ∅}; on the first event v_1(D_0) = v_1(D) is not counted. So E N₂ ≤ P(F_ε ≠ ∅)·((K̄ − 1)/2 + K̄/2) ≤ (K̄ − 1/2)/16.
 – (3, 5): D_1 (three elements) vanishes only at the level i(D_1), with probability ≤ 1/4; D_2 must vanish at a d of that level: ≤ 3/16 (Lemma 6 (c)). P(F_ε ≠ ∅) ≤ 3/64.
 – (5, 5): the signing of D_1 is constant (1/16) and D_2 vanishes somewhere (≤ 1/4), or it is one of the non-constant vanishing signings (≤ 3/16), all at one level, and D_2 vanishes at that level (≤ 3/16): P(F_ε ≠ ∅) ≤ 1/64 + 9/256 = 13/256.
 – one class with 3 or 5, the other with n ≥ 7: P(F_ε ≠ ∅) ≤ (1/4)·b₇. Both ≥ 7: ≤ b₇².

*Type mixed.* Let T_o, T_e be the odd and the even class. r ≢ r_0. F_ε ≠ ∅ needs T_e to vanish somewhere (probability ≤ 1/2, on its own signs) and T_o to vanish at the same d. T_o with one element: F_ε = ∅. Three: T_o constant (≤ 1/4), F_ε in the level i(T_o), and given the signs of T_o ∪ T_e Lemma 3 gives S̄: E N₂ ≤ (1/2)(1/4)·S̄. Five: E N₂ ≤ (1/2)·(κ/16 + 3·S̄/16) as in type (β). ≥ 7: E N₂ ≤ (1/2)·b₇·κ. ∎

*Corollary 4.* (i) The table; 3 ∤ L is the first text's shape (0), < 1.014671; the record is the third text's §6. (ii) Theorem K's proof (the combination text, §3) takes the largest of four numbers; three of them are now below 1.176773 and the fourth, for shape (1b), is 1.247776. (Theorem 3 and Lemmas 3, 7 use Theorem K's 1.248953 for inner decorations; that is no circle, Theorem K is proved without this text.) (iii) is Lemma 7.

**2.10 From below.** Let D = {x, x} ∪ 3·D′ on Z_L with x ≡ 1 (mod 3), s the sum of the two signs at x. If s = 0 (probability 1/2), Q_D = Q_(3D′) at every root of unity, so V_ε(D) = V_ε(3·D′) = V_ε(D′), and r ≡ |D′|; if s = ±2 there is at least the value v_1 ≡ r. So K_same(D) ≥ K_same(D′)/2 + 1/2. With the third text's record D′ (24 elements on Z_127575): K_same ≥ (1 + 9876481/8388608)/2 = 18265089/16777216 (26 elements on Z_382725; by this argument; not computed when this text was returned. With x = 1 the decoration has K_same = 18334211/16777216 = 1.092804, more than this bound by 34561/8388608: by the referee's report; see the remark "From below" in section 1.) ∎

**2.11 Lemma 7.** Induction on the number of elements. The division by 3 of the normal form changes neither V_ε nor the number of elements. If all elements are 0, K_other = 0. If 3 ∤ L: K_other(C) ≤ Λ₅ (the bracket in 2.8, case "e_2 even"). Let C be in normal form with 3 | L, with classes C_0, C_1, C_2 of sizes e_0, e_1, e_2, and let the lemma hold for decorations with fewer elements (C_0 is one). A value ≢ |C| is met (A) at some d | M, or (B) at some d with 3 ∥ d, or (C) at some d with 9 | d. The expected number of values of kind (A) is at most K_other(C mod M) ≤ Λ₅. Let X be the expected number of values of kinds (B), (C) that are not of kind (A). It is enough to show X ≤ S̄.
 – *One of C_1, C_2 is empty*, the other is T with n elements. (B): every value at such a d is of kind (A) (Lemma 2). (C): the values are v_d(C_0), d ∈ F_ε (Lemma 1), and need T to vanish somewhere. n even: probability ≤ 1/2, and v ≢ |C| ≡ |C_0|: X ≤ K_other(C_0)/2 ≤ κ₁/2 < 0.343511. n odd: probability ≤ 1/4, and v ≡ |C_0|: X ≤ K̄/4 < 0.312239.
 – *Both occupied.* (B): by 2.8 with i = 1 (then λ = 0 and E = C), the expected number is at most Λ₅ if e_2 is even; the same if e_1 is even (pass to −C, which has the same values for every signing and the classes 1, 2 exchanged); and at most P(F′ ≠ ∅) + σ₀ if both are odd, with P(F′ ≠ ∅) ≤ 1/2 for e_1 = e_2 = 1 and ≤ 3/8 otherwise (four elements or more; Theorem Q). (C) needs C_1 and C_2 to vanish at a common d. EE: probability ≤ (1/2)(1/2), v ≢ |C_0|: X ≤ Λ₅ + κ₁/4 < 0.344106. Mixed: probability ≤ (1/2)(1/4), v ≡ |C_0|: X ≤ Λ₅ + K̄/8 < 0.328470. OO with a single element in one class: no value of kind (C); X ≤ 1/2 + σ₀ = S̄. OO with at least three elements in both: probability ≤ (1/4)(1/4), v ≢ |C_0|: X ≤ 3/8 + σ₀ + κ₁/16 < 0.432610.
So X ≤ S̄ in every case (the six numbers: `sums_e2.out`) and K_other(C) ≤ Λ₅ + S̄ = κ₁. ∎ (The binding case is OO with single elements in the classes 1, 2; there K_other is 1/2 for {1, 2} on Z_3 and 337/512 for the twelve elements on Z_105.)


## 3. Tests

All by programs written here from the definitions; nothing imported from other folders. `kev.py`: Q_ε(ζ_d) as the remainder of the signed polynomial modulo Φ_d, all 2^r signings at once, exact integers. It reproduces values of the texts: 145/128 (fours on Z_3), 17/16 ({3, 5, 6, 9, 10, 12} on Z_15), 37/32 (the chain of depth 2 on Z_9), 38529/32768 (the third text's 16 elements on Z_405), K_other({1, 2}) = 1/2 (`kev.out`), and 277/256 with K_other = 337/512 and the terms 1/16, 1/64, 1/256 at 15, 21, 35 for the twelve elements on Z_105 (`extras_e2.out`). **No failure in any run.**

- **Lemmas 1, 2** (`test_e2.py T1`, `T1.out`): 72,749 random decorations of 2 to 10 elements on Z_9, 27, 45, 63, 81, 135, 189, 225, 315, 405, 675, 945 (uniform; built from the subgroups of orders 3, 5, 7, 9; layered by powers of 3); 272,457 pairs of a decoration and a divisor d with 9 | d and 163,748 with 3 ∥ d; in 215,745 of these 436,205 pairs some signing has a value. In every pair the two sides of the lemma were compared signing by signing (existence and value). In 136,163 of the pairs with 3 ∥ d one of the classes 1, 2 is empty, and there every value at d is the value at d/3 (Theorem 1 is Lemma 1 with this).
- **Lemma 3** (`test_e2.py T2`, `T2.out`): 39,561 decorations (the same generator, and aimed ones: one or three elements in each of the classes 1, 2 and multiples of 3 besides), 108,759 pairs of a decoration and a level i, with 𝓜 = all divisors of M (a smaller 𝓜 gives a smaller N); E N > 0 in 20,966; the largest E N met is 1/2; never above 0.514671.
- **Lemmas 5, 6** (`test_e2.py T3`, `T3.out`): 848,452 multisets: every multiset of three and of five elements containing 0 on Z_9, Z_15, Z_27, Z_45 (1,578 and 225,540; a shift changes nothing), the rest planted on Z_135, 225, 315, 405, 675, 945, 1215 (a triple x, x + d/3, x + 2d/3 with two more elements at its residues; a triple and a pair; five in a coset of order 5; uniform). Three elements: 144,731, of them 98,833 with a vanishing signing: only constant signings vanish, never at a d prime to 3, always at one level of 3. Five elements: 703,721, of them 475,541 with a vanishing signing; 391,051 with one that is not constant (six such signings in 311,563 multisets, four in 79,488, never more; always at one level of 3, never at a d prime to 3); 111,393 with a constant one; 26,903 with both kinds. Lemma 5 (0) (`extras_e2.py`): 263,143 multisets of two and of four elements containing 0 on Z_9, 15, 27, 45, 63, 105, of them 95,339 with a signing that vanishes at some d > 1; every class sum is 0 in all of them. Lemma 4 is tested only through Lemma 5, and Lemma 6 (c) only through the bounds for P(F_ε ≠ ∅) of the next item.
- **Theorem 3 and the steps of its proof** (`shape_e2.py`: seeds 21, 22, 23; a family run, seed 31; two runs aimed at classes of seven elements, seeds 41, 42; added up by `counts_e2.py`, `counts_e2.out`): 36,528 decorations of at most 14 elements on the same moduli (and Z_15, Z_21, Z_105 in the family run), brought to normal form and sorted by case: uniform ones; aimed ones (a class 1 or 2 built to vanish at a divisor with 9 | d — a triple; a triple with a pair; a triple with two more elements; five in a coset of order 5; two pairs; seven as (5,1,1), (3,3,1) or a triple with two pairs — over an inner decoration that is random or has single elements in its own classes 1, 2); mutations of the best decoration of each case found so far (a light hill-climb); and 242 variants of "one element in each nonzero class modulo 3, 5, 7". For each: K_same − 1 below the number of its line of the table, **in the sharper version with κ_odd** (the numbers in brackets); K_same(D mod M) − 1 < σ₀; E N₂ at most the bound of 2.9 for its case (with κ_odd); P(F_ε ≠ ∅) at most the bound of its case; and in types OO and mixed, the expected number of values met only at divisors 3m at most R₁. By case, with (in brackets) the numbers of decorations with P(F_ε ≠ ∅) > 0 and with E N₂ > 0: (β) n = 1: 1,982; n = 2: 2,951; n = 4: 2,168; n ≥ 6 even: 1,520; n = 3: 3,804 (2,264; 844); n = 5: 2,534 (1,597; 586); n ≥ 7 odd: 5,207 (3,462; 1,631); OO with a single element in a class: 2,732; (3, 3): 958 (528; 165); (3, 5): 1,088 (633; 246); (5, 5): 367 (226; 157); (3, ≥ 7): 1,279 (834; 195); (5, ≥ 7): 624 (381; 138); both ≥ 7: none; mixed by the odd class, 1: 2,000; 3: 2,790 (1,535; 616); 5: 1,538 (841; 334); ≥ 7: 2,031 (1,563; 788); 3 ∤ L: 955. A value met only at divisors 3m occurs in 142 of the decorations of types OO and mixed.
- **Lemma 7** (`test_e2.py T4`, `T4.out`): 1,764 decorations (the generator of T1, on the same moduli and Z_3, 15, 21, 35, 105, and variants with multiplicities of "one element in each nonzero class modulo 3, 5, 7"); K_other > 0 in 612, above 1/2 in 65; the largest met is 1331/2048 = 0.649902; never above 0.687022. (The twelve elements on Z_105 have 337/512 = 0.658203: `extras_e2.out`.) The six numbers of its induction step are printed by `sums_e2.py`.
- **The largest K_same met, by type** (the same runs; not a proof of anything): (β): 69/64 = 1.078125 ({1, 1} with 3·(the chain of pairs of depth 2), on Z_27; it is (1 + 37/32)/2, equality in 2.10); with three elements in the class 137/128; with five 135/128; with an odd class of seven or more 67/64 in (β) and 263/256 in types OO and mixed. OO: 277/256 = 1.082031 (the twelve elements on Z_105, known from the first text; computed in `extras_e2.out`, the random runs reached 17/16). Mixed: 67/64 = 1.046875. Nothing above 1.0887. (The decoration of 2.10, which none of these runs evaluated, has 18334211/16777216 = 1.092804 by the referee's report: the largest value known to me outside shape (1b).)
- **The sums** (`sums_e2.py`, `sums_e2.out`): the 16,581 patterns with N ≤ 33 one by one (their number agrees with the product formula of the first text of the night), exact fractions; the patterns with 35 ≤ N ≤ 61 at 2^(−(N−2)) by that formula (2.317·10⁻⁶ for all of them together) and those with N ≥ 63 by its tail 5.5·10⁻⁵, both added whole to every sum. The program prints the first text's own three sums as its `sums3.out` does (0.014670, 0.223050, 0.248952; the texts quote them rounded up once more, and I use the quoted 0.014671 and 1.248953). The powers of 3 listed in shape (1c) add up to 1/6 − 3.9·10⁻¹¹, so Σ′(1c) is the first text's sum less these.
- **Single decorations quoted** (`extras_e2.py`, `extras_e2.out`): {1, 3, 4, 6, 7} on Z_9 (K_same = 17/16; P(v_9 exists) = 1/8, of which 1/16 with v_9 = v_1); {10, 25, 40, 9, 18, 27, 36} on Z_45 (K_same = 33/32, all of it at 45); {1, 4, 7, 2, 5, 8} on Z_9 (33/32).
- **The referee's tests** (by its report, section 4; its programs are in `../referee-e2/`; of them I read only the first lines of `rbelow.py` and its output `rbelow.out`, and ran none; "No failure in any run"). What they add to the reach of mine:
    - *Theorem 3, every line and every step, and Lemma 7:* "635,088 evaluations, not deduplicated, of decorations of at most 15 elements on Z_9, 15, 21, 27, 45, 63, 81, 105, 135, 189, 225, 315, 405, 675, 945" ("192,457 random; 165,857 and 137,096 from hill-climbs inside each case, starting from the author's best and from structures of mine; 139,678 from a climb on K_other"), each checked against "the table line with κ₁" (mine were checked with κ_odd), and with type OO with both classes ≥ 7, which I had not tested. By case, its evaluations and the largest K_same it met: (β) n = 1: 54,254, 129/128; n = 2: 41,306, 139/128; n = 4: 27,536, 273/256; n ≥ 6 even: 20,688, 541/512; n = 3: 23,570, 4369/4096; n = 5: 34,658, 135/128; n ≥ 7 odd: 34,570, 67/64; OO with a single element: 112,614, 277/256; (3, 3): 16,339, 133/128; (3, 5): 18,100, 265/256; (5, 5): 11,365, 525/512; 3 or 5 with ≥ 7: 12,309, 263/256; both ≥ 7: 8,393, 2089/2048; mixed by the odd class, 1: 106,070, 17/16; 3: 43,303, 67/64; 5: 28,489, 33/32; ≥ 7: 19,548, 263/256; 3 ∤ L: 1,124, 1; EE (Lemma 7 and Lemma 1 only): 20,852. "The largest E N₁ is 5/64 against R₁ = 0.086204." "The largest K_other is 337/512 (bound 0.687022); the largest X is 0.503906 (bound 0.514671)."
    - *Searches that beat two of my "largest met":* "My searches beat two of the author's "largest met": mixed 17/16 (its 67/64) and (β) 139/128 (its 69/64). Neither is a claim of the theorem." Among its hand-built larger decorations ("17 decorations of 11 to 26 elements on Z_9, Z_105, Z_315, and the 26 elements of 2.10 on Z_382725"): "The largest outside shape (1b) is the 1.092804 of 2.5" (the decoration of 2.10).
    - *Lemma 3 near 1/2:* "721,153 pairs (decoration, level) from 185,559 random and 229,143 climbing decorations. E N > 0 in 157,159 and ≥ 1/2 in 126,375. The largest is 129/256 = 0.503906 (14 elements on Z_15) against 0.514671." (Mine: the largest met was 1/2.)
    - *Lemma 4 directly* (mine tested it only through Lemma 5): "Exact left kernels for every set of at most five residues containing 0 on Z_15, 21, 33, 35; at most four on Z_39, 55; at most three on Z_105 (143,001 sets). Plus 1,477,244 random or planted sets of four and five on Z_105, 165, 195, 1155." And for Lemma 6 (c), which mine tested only through P(F_ε ≠ ∅): over the 840,779 multisets of five elements among its 1,218,923 multisets for Lemmas 5, 6, "never more than 6 of the 32 signings at one level".
    - *The shares at the binding line:* "137,433 multisets of 7, 9, 11, 13, 15 elements, by climbing; none above b(m). For seven elements the largest share is 7/32 (the example of `quarter/one`). A class t + 9·B′ with that B′ attains 7/32 for the event the line needs, so the slack of the binding line is in the factor κ₁, not in b₇."
    - *Its limits, in its words:* "Searches reach 15 elements and the primes 3, 5, 7 (11 and 13 only in the runs on Lemma 4 and the shares). Every bound except those of OO with a single element, (β) n = 2 and Lemma 3 is far above what any decoration reached. So for the binding line the tests confirm the steps, not the constant."

**What the tests do not reach.** (1) In the cases with a class of seven or more elements only classes built from triples and pairs were planted ((5,1,1), (3,3,1), a triple with two pairs); the bound P_van ≤ b₇ is Theorem Q's, and the planted classes do not come near it (by hand their largest probability of vanishing is 5/32, for (5,1,1)); type OO with both classes ≥ 7 was not tested; and the table's own numbers with κ₁ are weaker than the ones tested. (2) Every bound is 0.08 or more above the largest value met in its case, so the tests would not see a bound that is wrong by less; what they do test sharply are the identities (Lemmas 1, 2), the structure (Lemmas 5, 6: the counts 6 and 4 are attained), the probabilities P(F_ε ≠ ∅) and Lemma 3 (1/2 attained). (3) Decorations of more than 14 elements, and moduli with primes beyond 7. (4) The constants σ₀, K̄, κ_odd, Theorem Q's numbers and the tail are taken from the texts.

## 4. What is used from the texts, and whether I read its proof

- **The first text** (`kconst/one/result.md`; read whole, its §1 to §6b line by line, §7 on only for the statements): the setting (1.1) to (1.3) with K_g and the common values (in Lemmas 4, 5); Lemma N ("new at d" implies fully live); Lemma C; that a fully live d has a pattern, k(d) ≥ G(d*), and that different d have different patterns (it quotes these from `quarter/two`, Lemma 5, and `root/one`, (T5), (T6); I read the statements only); Theorem 2 (0): K_same < 1.014671 when 3 has no live level (σ₀); the weights and the sum of shape (1c) (§6b); the normal form (division by 3) and the criterion for silence. Its sums were recomputed here.
- **The combination text** (`kconst/combination.md`; read whole): Theorem K, K_same < 1.248953 for every decoration (K̄), and its §2 (the accounting with the powers of 3 taken out), used for type (β) with n ≥ 6 even; 1.247776 for shape (1b) in Corollary 4 (ii).
- **The third text** (`kconst/three/result.md`; §1 to §6 read once, proofs followed, nothing recomputed): Lemma 1 and Lemma 2 (the recursion), Theorem 1 (K_same < 7/6 on Z_(3^a)), Corollary 2 (both parities), its ξ(n) with the quoted Theorem B of `quarter/one` (309/8192; not read), the slicing in the proof of Proposition O (Lemma 2 here is that slicing for a general decoration), the record 9876481/8388608.
- **`quarter/one/result.md`** (not read; statements found by search, numbers read from its `table.out`): Theorem Q: β(m) ≤ b(m), β(m) ≤ 3/8 for m ≥ 3, β(m) ≤ 1/4 for odd m ≥ 5; β(7) = 7/32; b(9), …, b(25) for odd m (the largest is b(15) = 905/4096). For three and five elements I do not use it (Lemmas 5, 6). Beyond its table the binding line needs (section 6, item 1): the separate paragraph "β(7) = 7/32" (the table's b(7) is 15/64); the refined W′ of its Lemma R for m = 9, 11, 13; b(15), the largest, at the first entry the table leaves unrefined; and from 27 on `root/one`, Theorem 5. The first three are stated as proved in `quarter/one`, the last in `root/one`; they were not refereed again: by its report the referee of this text read Theorem Q with its proof and the paragraph on β(7) and took them as stated, and I read, after the report, the statement of Theorem Q and the paragraph on β(7), not Lemma R.
- **`root/one/result.md`** (its §1, §4 and the statement of Theorem 5 read): patterns, G, N, the product formula, the tail 5.5·10⁻⁵; β(m) < 1/√m for odd m (used for odd m ≥ 27).
- **The second text** (`kconst/two/result.md`, refereed this morning): **not opened when this text was returned.** After the referee's report I read its §2 (Lemma S0, Lemma S, Corollaries S1, S2). Lemmas 1 and 2 here are its Corollaries S2 and S1 for p = 3 (section 5). Nothing of it enters the proofs here, which were written without it.
- **K_odd** (the brief: "K_odd = c* = 0.6608872609803322…", from `kodd`, `kodd2`, `kodd3`, `kodd4`): K_other(C) ≤ 0.660888 for every decoration C. **I did not read these texts** (one search for the number 0.66088 that printed file names only, and one search in `kodd4/n1/result.md` that showed me one line of it, not used). **Not needed for Corollary 4**: Lemma 7 stands in its place; K_odd gives only the four numbers in brackets. After the referee's report I read, of `kodd/result.final.md`, the statement of Theorem 2, Lemma T with its proof and the paragraph "Earlier forms, kept for comparison": Lemma 7 goes their way in its frame and its binding case (section 5), and still does not depend on them.
- The brief's Lemma 1 of `kodd2/a` ("a class other than that of 0 with exactly one element forbids every value at a deeper level") is, for the prime 3, the case n = 1 of Lemma 1 here; I did not read it.

## 5. Whose is what

- *The brief's:* the question, the setting, the three roles, the remark that nobody had looked at shape (1c). Its suggestions for E2 were only the question.
- *The first text's:* shapes, weights, Lemmas N, C and the sums; the remark in its "roads tried and left" that for 9 | d, "v_d(D) exists iff the elements ≡ 1 and ≡ 2 mod 3 vanish at ζ_d and v_(d/3)(D_0/3) exists" — that is Lemma 1 here, stated there without proof and not used there ("not carried out"). It was not the only earlier form: the second text has the statement with a proof, for every prime (next item). *The third text's:* the recursion on the first layer for powers of 3 (its Lemmas 1, 2), of which Theorem 1 and 2.4 here are the form for every odd modulus in the types where it is easy; the slicing at 3q.
- *The second text's* (`kconst/two/result.md`, §2): Lemmas 1 and 2 are Corollaries S2 and S1 of the second text (`kconst/two/result.md` §2) for p = 3, which I had not read; the proofs here are my own and are the same computation. What I had and had not read: when this text was returned I had not opened the second text at all; of it I knew the two lines of the brief, which name its product statement and its bound on squarefree moduli, not its slicing. The slicing at 3q I took from the third text's proof of Proposition O (which credits it to "lead 2 of the brief"), and the statement of Lemma 1 from the first text's remark quoted above. After the referee's report I read its §2. Corollary S1 ("Let p ∥ d. v_d exists and equals v iff there is u ∈ ℤ[η] with Q_x = u for every x ≢ 0 (mod p) and Q_0 = u − v.") has Lemma 2's last sentence too: "if some class x ≢ 0 modulo p holds no element of D, then v_d, if it exists, is the value at d/p". Corollary S2 ("Let p² | d. v_d exists and equals v iff Σ_(b ≡ x (p)) ε_b ζ^b = 0 for every x ≢ 0 (mod p) and Σ_(b ≡ 0 (p)) ε_b ζ^b = −v") is there "Tested; not used below".
- *The K_odd base text's* (`kodd/result.final.md`; read only after the referee's report: the statement of its Theorem 2, its Lemma T with the proof, its paragraph "Earlier forms, kept for comparison"): the frame and the binding case of Lemma 7. Its Theorem 2 bounds K_other by the same normal form and the same cases by (n_1, n_2) (seven shapes; the largest number, 0.661843, for n_1 = n_2 = 1). Its Lemma T treats single elements in the classes 1, 2 by the same slicing, with V_ε(D) = V_ε(D°) ∪ [ε_1 = ε_2]·V_(ε*)(D*) and K_other(D) ≤ K_other(D°) + (1/2)·K_same(D*). Its "earlier forms" paragraph gives for that case, the binding case of Lemma 7, 0.163462 + 0.507336 = 0.670797 from the same two ingredients (its bound for moduli prime to 3 and the first text's 1.014671), which is sharper than the 0.687022 of Lemma 7. In its other shapes that text goes otherwise: by its §6 it uses its sum (1.3), K_other(D) ≤ b_3 + A_5 + C_all (a bound b_3 for D mod 3^a and sums over patterns), with refinements for two shapes; the induction of 2.11 on the inner decoration at the divisors with 9 | d is not in that §6 (by the referee's second look, which read its (1.1) to (1.3) and its §6 only then; neither it nor I read `kodd2`, `kodd3`, `kodd4`). The referee's remark, arithmetic only, not required and not made here (no number of this text is changed): "with 0.163462 in place of Λ₅ the lemma would give 0.678133 and the binding line 1.175791".
- *The same statements in role E1's text* (`../e1/result.md`, written this evening at the same time, from the same brief and the same texts, without seeing this one; I read its statements after the referee's report and build on none of its proofs). The comparison that follows is that of E1's referee (section 6 of `../report-referee-e1.md`, which "read its statements only, not its proofs"), not mine; in its words, where "its" is this text and "E2" is this text. *The stripping lemma:* "Its Lemma 1 is the same statement as E1's Lemma 1, with the middle term v_d(D₀) that E1 has in Proposition C (ii). They agree exactly." *The level 3m:* "Its Lemma 2 is E1's (★) with F̃ (its D⁺ with the signs of D₁ reversed); its last sentence is E1's Proposition C (i). They agree." *Two or four elements:* "Its Lemma 5 (0) says the signs add up to 0 at every residue modulo d, for d > 1. That is stronger than E1's Lemma 2, which E1's proof also gives without stating it. The two agree where they overlap." *The layer in one class:* "Its Theorem 1 is the set equality that E1's (i) to (iii) give as an inequality." "Numbers that agree exactly. n = 1: 1.014671. n = 2: 1.139148. n = 4: 1.108029. The same formula σ₀ + c_n·(K̄ − 1), and the same σ₀ = 0.014671, K̄ = 1.248953, κ_odd = 0.660888." *Three elements:* "Both have constant signs and probability at most 1/4." "For n = 3, E1 has 1.179893 with K_odd granted; E2 has 1.143339 without K_odd, because all divisors at which three elements vanish have one level of 3. E2's is the sharper bound; the two do not contradict each other." So Lemma 1, Lemma 2, Lemma 5 (0) and the lines n = 1, 2, 4 of the table are in both texts, and both are after the second text for Lemmas 1 and 2.
- *Role E3's text* (`../e3/result.md`; I read its numbered statements after the referee's report; no referee compared it with this one, and the two sentences here are my reading of its statements only): its Lemma S ("stripping a first layer; p² | d") is the layer lemma for every prime p, of which Lemma 1 here is the case p = 3. It states K_even ≥ 1.17749915518640… (its Theorem H), above the third text's record; this text does not use that: Corollary 4 is stated and proved with the third text's record 9876481/8388608.
- *Mine:* Theorem 1 and the accounting 2.4; Lemma 3; Lemmas 4, 5, 6 (short vanishing sums; surely known in print in other words — vanishing sums of at most five roots of unity — I searched nothing; by the referee, from memory and unverified, "Lemmas 4 to 6 are in the classical literature on vanishing sums of roots of unity"); Theorem 3, Corollary 4, 2.10; the programs and tests. Of Lemmas 1 and 2 only the proofs as written here, which are the second text's computation. Lemma 7: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T go the same way in its frame and its binding case and further. The constant R₁ is the first text's weights summed over a subfamily.

## 6. What I am least sure of, in the order in which a referee should attack

1. **The margin of the binding line.** Mixed type with an odd class of seven or more elements: 1.176773 against the record 1.177368, **0.0006 to spare** (0.0034 with K_odd). The line is σ₀ + R₁ + b₇·κ₁/2 with κ₁ = Λ₅ + 1/2 + σ₀. It rests on b₇ = 905/4096 (Theorem Q's table, which I did not check, and β(7) = 7/32): with b₇ above 0.2226 it would pass the record; and on σ₀, Λ₅, R₁ (the first text's Lemma C, its sums and the tail). A referee should first decide whether Theorem Q's numbers for odd m ≥ 7 are what I take them to be (shares of signings that vanish at some divisor). (It has: by the referee's report, "In `quarter/one`, β(m) is the supremum over odd moduli of the share of signings with Φ_d dividing the signed mask for some d ∣ n, d = 1 included. So "the class vanishes at some divisor" is bounded by it.") **What the line takes from `quarter/one` beyond its table** (by the referee's report; its arithmetic I checked from the fractions of `table.out`: `check24.py`): the threshold for b₇ is 0.222681. *n = 7:* Theorem Q's table has b(7) = 15/64, which would give 1.181385, above the record; the line needs the separate paragraph "β(7) = 7/32" (in the referee's words "a norm argument that drops the term e* = 35"). *n = 9, 11, 13:* it needs the refined W′ of that text's Lemma R; unrefined, t̄ + W is 0.238281, 0.230469, 0.229004, all above the threshold. *n = 15:* the maximum 905/4096 sits here, at the first entry the table leaves unrefined. *n ≥ 27:* this text uses `root/one`, Theorem 5 (β(m) < 1/√m for odd m); by the referee, "Theorem Q alone would also do (t̄(m) + 0.118569 ≤ 0.196060)". These are stated as proved in `quarter/one` (Theorem 5 in `root/one`); they are used as stated there and were not refereed again, neither by the referee of this text ("I did not referee them") nor by me. The referee's remark, not required and not made: "with a refined b(15) the factor would be 7/32 and the line 1.176018". The next lines: mixed with five (1.170595), (β) with n ≥ 6 even (1.170827, 0.0065 to spare; it rests on the third text: ξ(6) = 1/32, c_6 = 5/16, 7/6, and on the first text's sum), OO (1.169863).
1a. **Lemma 7**, written last (after the tests of Theorem 3 had run with κ_odd): the split into kinds (A), (B), (C), the parities in each case, the passage to −C, and that the induction closes (the six numbers).
2. **Lemma 3**, the parity bookkeeping (which of |E|, |E⁺| the counted values agree with) and the case λ odd (the odd class must vanish, P ≤ 1/4, then K̄/4). Tested, and 1/2 is attained, but the proof was written once.
3. **Lemma 6 (b), (c)** (one level; 3/16) and through it the cases (3, 5), (5, 5) and "five". Lemma 5's proof by cells: that exactly one cell has s ≠ 0 and the list of sizes.
4. **2.4 (C)**: that a value met only at divisors 3m is new at its least divisor and that the pattern has 3 with rank 1; and the use of the first text's weights there (Lemma C without parity).
5. **The use of the third text's Lemma 2** in a layer with one empty top class (n ≥ 6 even): A_e empty, Y_o empty, P(Z) ≤ c_n, P(Y_e) ≤ ξ(n).
6. **Type OO, (3, 3)**: the reversal of the signs of D_2 (1/2 of the event has σ(D_1) + σ(D_2) = 0).
7. The claim that the types (β), OO, mixed, EE and "3 ∤ L" are all, and that EE is exactly shape (1b) (the first text's §6b).

## 7. What I tried that failed, and what is left

- **Weights pattern by pattern do not go further.** In the shapes (1c) and (1a) the first text's weights are attained one at a time with the parity of r: 1/8 for the pattern 3 as P(new) ({1, 3, 4, 6, 7} on Z_9, see the head), 1/32 for the pattern 15 by {10, 25, 40, 9, 18, 27, 36} on Z_45 (computed), and 1/64 for the pattern 45 in type OO by {10, 40, 25, 20, 11, 2, 38, 29} on Z_45 (a triple in the class 1, five single elements in one class modulo 9 inside the class 2, spread over the classes modulo 5; K_same = 65/64, all of it at 45; `extra45.out`). The sums 1.248953 and 1.223051 are large because no decoration attains several of these together; only an argument over all divisors at once (here: F_ε for all d with 9 | d) removes that.
- **The powers of 3 alone** (the third text's recursion with one empty top class) give at most 1/8 for an odd class and 17/192 for an even one, and with the first text's other weights 1.207285 for odd n: not enough; this is why Theorem 1 and Lemma 3 were needed.
- **For an odd class of 7 or more elements** I have no structure (no analogue of Lemmas 5, 6), only Theorem Q and K_odd. A bound for the expected number of levels of 3 at which an odd class vanishes would put S̄ in the place of κ there and widen the margin of the binding line (0.0006). Before Lemma 7 these lines stood on K_odd; with the crude K_other ≤ 1/2 + (Lemma C for every pattern that is not a power of 3) < 0.797397 they fail (1.190854 and 1.188966; `sums_e2.out`).
- **Not done:** the true suprema of the three types (my guess, unproved, and weakened after the referee's report: for (β) with a pair in the class, somewhere in the interval from (1 + K_even)/2 to (1 + K_even)/2 + σ₀ of section 1, and not at its lower end, since the decoration of 2.10 already exceeds (1 + record)/2 by 0.0041; "(1 + K_even)/2 or close", as this sentence had it, said too much; OO near the 277/256 family); a sharper Lemma 3 (the truth may be 1/2); shape (0) beyond the first text's 1.014671; and nothing on shape (1b), which by Corollary 4 is where K_even lives.

## 8. Files and housekeeping

In `/home/agent3/lean/lift-check/even/keven/e2/`: `kev.py` (`kev.out`), `sums_e2.py` (`sums_e2.out`), `test_e2.py` (`T1.out`, `T2.out`, `T3.out`, `T4.out`), `shape_e2.py` (`shape-21.out`, `shape-22.out`, `shape-23.out`, `shape-family-31.out`, `shape-seven-41.out`, `shape-seven-42.out`), `counts_e2.py` (`counts_e2.out`), `extras_e2.py` (`extras_e2.out`), `extra45.py` (`extra45.out`), five one-off patch scripts (`patch1.py` to `patch5.py`: two cases added to `shape_e2.py` before its runs, the family generator, a fix of the counting, the classes of seven, the test T4), `fix1.py`, `fix2.py`, `fix3.py`, `fix3b.py`, `fix4.py`, `fix5.py`, `fix6.py` (wording; Lemma 7 put in) and the parts `part1.md`, `part2.md` of this text, `result.md`. All programs ran through `~/bin/cap2g.sh` with the interpreter of the brief, at most three at a time, the longest 420 seconds. Three departures, for the record: by a mistake in a shell line the interpreter was once started directly, not through the cap, with an empty script (it did nothing); and a first start of `shape_e2.py` (seed 21, before the patch) was stopped after a few seconds and its output removed; and the search for 0.66088 ran over every `.md` file below `even/` (outside `keven/`) and printed names only: three of the names printed begin with `expect` or `score`, so the search program read those files, though I saw nothing of them and did not open them. I wrote only in this folder; no network; nothing in Lean; I did not read the folders `e1`, `e3`; nothing of mine is left running. **After the referee's report** (the changes of section 9, made between 21:45 and 21:52 UTC on 28 November by the clock of the machine): `fix7.py` (it made the changes and wrote section 9 from its own list of them), `fix7_prep.py`, `fix7_prep2.py`, `fix7_prep3.py`, `fix7_prep4.py` (corrections of wordings inside `fix7.py` before its last run), `below_e2.py` (`below_e2.out`; the check of the decoration of 2.10 through its identity), `check24.py` (`check24.out`; the arithmetic of the referee's 2.4 and of its two remarks that are not required: the same numbers); `part1.md`, `part2.md` are the parts of the text as returned and were not brought up to date; `result.as-returned.md` is the coordinator's copy of the text as returned and was not touched. Read after the report: the report, the output `../referee-e2/rbelow.out` and the first lines of `rbelow.py`; §2 of `kconst/two/result.md`; of `kodd/result.final.md` the statements of Theorem 2 and Lemma T, the proof of Lemma T and the "earlier forms" paragraph; of `quarter/one/result.md` the statement of Theorem Q and the paragraph on β(7); section 6 of `../report-referee-e1.md`; the statements of `../e1/result.md` and the head and numbered statements of `../e3/result.md`. All of these ran through `~/bin/cap2g.sh`, one at a time.

## 9. Changes after the referee's report

The report is `../report-referee-e2.md` (a fresh referee, briefed to assume that the text is wrong; it read the text as it stood before this section, kept as `result.as-returned.md`). Its verdict is at the head. It requires seven changes (its 2.1 to 2.7); all are made, word for word where it gives words. The coordinator asked for three additions besides (the paragraph at the head, the referee's tests in section 3, the comparison with role E1's text in section 5). **No statement, constant or proof step is changed, except the hypothesis of Theorem 3 (2.3)**; in section 1 the credit inside the statement of Lemma 7 and in Corollary 4 (iii) is reworded, the sentence on rounding is added to the constants and the value of the decoration of 2.10 to the remark "From below". Of the two ways the referee offers for the rounding (2.6) I chose the sentence; no number is reprinted. Its remarks marked "not required" (0.163462 in place of Λ₅; a refined b(15)) are recorded as its remarks and not made. The list is written by `fix7.py` from the replacements it made, in the order in which it made them (not everywhere the order of the text); "old" and "new" are the wordings replaced and put in. The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 16 places). Its verdict, in its words: "pass with sentences to replace. No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis." Its replacements are made (section 9); it has not read them as made.

**1. The title.** Required by: 2.7, second point (the title).

Old:

> Given Theorems K and Q; with K_odd also: < 1.173886 (28 November 2026, evening; a fresh instance)

New:

> Given Theorems K and Q, the first text's Lemmas N and C with its sums, and the third text; with K_odd also: < 1.173886 (28 November 2026, evening; a fresh instance)

**2. Head, Status.** Required by: 2.7, first point ("every lemma tested"), and the coordinator's (2).

Old:

> not formalised; no referee and no person has read it; nothing searched in print (no network). Proofs by hand; every lemma tested by exact counts over all signings with programs written here (section 3; no failure).

New:

> not formalised; as returned, no referee and no person had read it (one referee has since: next paragraph); nothing searched in print (no network). Proofs by hand; every lemma tested by exact counts over all signings with programs written here (section 3; no failure), Lemma 4 and Lemma 6 (c) only indirectly (Lemma 4 through Lemma 5, Lemma 6 (c) through the bounds for P(F_ε ≠ ∅)).

**3. Head, a new paragraph after Status.** Required by: the coordinator's (2).

Old: nothing there. New (added): the paragraph "**After the referee.**" as it stands there.

**4. Section 1, Constants.** Required by: 2.6 (rounding; of the two ways offered I chose the sentence, and reprinted no number).

Old:

> Constants (all rounded up; `sums_e2.out`):

New:

> Constants (all rounded up; `sums_e2.out`; the table of Theorem 3 and the six numbers of Lemma 7 in 2.11 are computed from the unrounded sums R₁ and Λ₅, in exact fractions with the whole allowance for the tail, and rounded up once at the end; four of them, 1.169863 and 1.161846 in the table and 0.344106 and 0.328470 in 2.11, do not follow from the six-digit constants printed here, which would give 1.16986319, 1.16184601, 0.34410650, 0.32847013 (by the referee's report); nothing depends on it):

**5. Section 1, statement of Lemma 7, the parenthesis.** Required by: 2.2 (credit for Lemma 7).

Old:

> (Given: Lemmas 1, 2, 3, 6 with what they are given. Nothing of the texts on K_odd, by which the supremum is 0.660887….)

New:

> (Given: Lemmas 1, 2, 3, 6 with what they are given. It does not depend on the texts on K_odd, by which the supremum is 0.660887…. But the road is theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T go the same way and further; see section 5.)

**6. Section 1, Theorem 3, first sentence.** Required by: 2.3 (the hypothesis of Theorem 3).

Old:

> > **Theorem 3 (the bounds).** Let D be in normal form with 3 | L. Then K_same(D) is less than the number in the table.

New:

> > **Theorem 3 (the bounds).** Let D be in normal form with 3 | L and of type (β), OO or mixed. Then K_same(D) is less than the number in the table.

**7. Section 1, Corollary 4 (iii).** Required by: 2.2 (credit for Lemma 7), a sentence that leaned on the old credit.

Old:

> (iii) K_odd ≤ 0.687022 by Lemma 7 (by the brief, today's texts have K_odd = 0.660887…; this is a second, cruder road to a bound, which does not use them).

New:

> (iii) K_odd ≤ 0.687022 by Lemma 7 (by the brief, today's texts have K_odd = 0.660887…; Lemma 7 does not depend on them, but it is not a second road: it goes the way of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5).

**8. Section 1, the remark "From below", last sentence.** Required by: 2.5 (the value of the decoration of 2.10).

Old:

> I do not know the suprema of the three types; the search of section 3 found nothing above 1.0887.

New:

> I do not know the suprema of the three types; the search of section 3 found nothing above 1.0887. The decoration of 2.10 itself, with x = 1 (the pair {1, 1} with 3·(the record), 26 elements on Z_382725), has K_same = 18334211/16777216 = 1.092804, by the referee's report, which evaluated it on Z_382725; that exceeds (1 + record)/2 = 18265089/16777216 by 34561/8388608. (My own check, made after the report, is not an evaluation on Z_382725: by 2.10 the value is half the record plus half the expected number of values of D mod 175 when the two signs at 1 do not cancel; that number is 4228865/4194304 by `below_e2.py`, over the 3^13 states of the thirteen pairs, which gives the same 18334211/16777216, and K_same(D mod 175) = 16919043/16777216, as in the referee's output `../referee-e2/rbelow.out`.) By the referee: "The value lies inside the stated interval [(1 + K_even)/2, (1 + K_even)/2 + σ₀]. Nothing proved changes."

**9. 2.10, last sentence.** Required by: 2.5.

Old:

> (26 elements on Z_382725; by this argument, not computed). ∎

New:

> (26 elements on Z_382725; by this argument; not computed when this text was returned. With x = 1 the decoration has K_same = 18334211/16777216 = 1.092804, more than this bound by 34561/8388608: by the referee's report; see the remark "From below" in section 1.) ∎

**10. Section 3, the item "The largest K_same met, by type", its end.** Required by: 2.5.

Old:

> Mixed: 67/64 = 1.046875. Nothing above 1.0887.

New:

> Mixed: 67/64 = 1.046875. Nothing above 1.0887. (The decoration of 2.10, which none of these runs evaluated, has 18334211/16777216 = 1.092804 by the referee's report: the largest value known to me outside shape (1b).)

**11. Section 7, "Not done".** Required by: 2.5 (the guess weakened).

Old:

> the true suprema of the three types (my guess, unproved: (β) is (1 + K_even)/2 or close, from 2.10 and the search; OO near the 277/256 family);

New:

> the true suprema of the three types (my guess, unproved, and weakened after the referee's report: for (β) with a pair in the class, somewhere in the interval from (1 + K_even)/2 to (1 + K_even)/2 + σ₀ of section 1, and not at its lower end, since the decoration of 2.10 already exceeds (1 + record)/2 by 0.0041; "(1 + K_even)/2 or close", as this sentence had it, said too much; OO near the 277/256 family);

**12. Section 3, a new last item of the list.** Required by: the coordinator's (3).

Old: nothing there. New (added): the item "**The referee's tests**" with its six sub-items, as it stands there.

**13. Section 4, the item on `quarter/one/result.md`.** Required by: 2.4 (what the binding line takes from `quarter/one`).

Old:

> b(9), …, b(25) for odd m (the largest is b(15) = 905/4096). For three and five elements I do not use it (Lemmas 5, 6).

New:

> b(9), …, b(25) for odd m (the largest is b(15) = 905/4096). For three and five elements I do not use it (Lemmas 5, 6). Beyond its table the binding line needs (section 6, item 1): the separate paragraph "β(7) = 7/32" (the table's b(7) is 15/64); the refined W′ of its Lemma R for m = 9, 11, 13; b(15), the largest, at the first entry the table leaves unrefined; and from 27 on `root/one`, Theorem 5. All of these are stated as proved in `quarter/one`; they were not refereed again: by its report the referee of this text read Theorem Q with its proof and the paragraph on β(7) and took them as stated, and I read, after the report, the statement of Theorem Q and the paragraph on β(7), not Lemma R.

**14. Section 4, a new item before the item on K_odd.** Required by: 2.1 (credits for Lemmas 1 and 2).

Old: nothing there. New (added): the item "**The second text**" as it stands there.

**15. Section 4, the item on K_odd, its end.** Required by: 2.2 (credit for Lemma 7).

Old:

> **Not needed for Corollary 4**: Lemma 7 stands in its place; K_odd gives only the four numbers in brackets.

New:

> **Not needed for Corollary 4**: Lemma 7 stands in its place; K_odd gives only the four numbers in brackets. After the referee's report I read, of `kodd/result.final.md`, the statement of Theorem 2, Lemma T with its proof and the paragraph "Earlier forms, kept for comparison": Lemma 7 goes their way (section 5), and still does not depend on them.

**16. Section 5, the item on the first text, the clause on Lemma 1.** Required by: 2.1 (credits for Lemmas 1 and 2).

Old:

> that is Lemma 1 here, stated there without proof and not used there ("not carried out").

New:

> that is Lemma 1 here, stated there without proof and not used there ("not carried out"). It was not the only earlier form: the second text has the statement with a proof, for every prime (next item).

**17. Section 5, the item "Mine", now five items.** Required by: 2.1 (credits for Lemmas 1 and 2), 2.2 (credit for Lemma 7) and the coordinator's (4) (the comparison with role E1's text is one of the new items).

Old:

> - *Mine:* Lemma 1 with its proof and Lemma 2 in this generality; Theorem 1 and the accounting 2.4; Lemma 3; Lemmas 4, 5, 6 (short vanishing sums; surely known in print in other words — vanishing sums of at most five roots of unity — I searched nothing); Lemma 7 (a bound for K_odd by the layers of 3, cruder than today's value); Theorem 3, Corollary 4, 2.10; the programs and tests. The constant R₁ is the first text's weights summed over a subfamily.

New:

> - *The second text's* (`kconst/two/result.md`, §2): Lemmas 1 and 2 are Corollaries S2 and S1 of the second text (`kconst/two/result.md` §2) for p = 3, which I had not read; the proofs here are my own and are the same computation. What I had and had not read: when this text was returned I had not opened the second text at all; of it I knew the two lines of the brief, which name its product statement and its bound on squarefree moduli, not its slicing. The slicing at 3q I took from the third text's proof of Proposition O (which credits it to "lead 2 of the brief"), and the statement of Lemma 1 from the first text's remark quoted above. After the referee's report I read its §2. Corollary S1 ("Let p ∥ d. v_d exists and equals v iff there is u ∈ ℤ[η] with Q_x = u for every x ≢ 0 (mod p) and Q_0 = u − v.") has Lemma 2's last sentence too: "if some class x ≢ 0 modulo p holds no element of D, then v_d, if it exists, is the value at d/p". Corollary S2 ("Let p² | d. v_d exists and equals v iff Σ_(b ≡ x (p)) ε_b ζ^b = 0 for every x ≢ 0 (mod p) and Σ_(b ≡ 0 (p)) ε_b ζ^b = −v") is there "Tested; not used below".
> - *The K_odd base text's* (`kodd/result.final.md`; read only after the referee's report: the statement of its Theorem 2, its Lemma T with the proof, its paragraph "Earlier forms, kept for comparison"): the road of Lemma 7. Its Theorem 2 bounds K_other by the same normal form and the same cases by (n_1, n_2) (seven shapes; the largest number, 0.661843, for n_1 = n_2 = 1). Its Lemma T treats single elements in the classes 1, 2 by the same slicing, with V_ε(D) = V_ε(D°) ∪ [ε_1 = ε_2]·V_(ε*)(D*) and K_other(D) ≤ K_other(D°) + (1/2)·K_same(D*). Its "earlier forms" paragraph gives for that case, the binding case of Lemma 7, 0.163462 + 0.507336 = 0.670797 from the same two ingredients (its bound for moduli prime to 3 and the first text's 1.014671), which is sharper than the 0.687022 of Lemma 7. The referee's remark, arithmetic only, not required and not made here (no number of this text is changed): "with 0.163462 in place of Λ₅ the lemma would give 0.678133 and the binding line 1.175791".
> - *The same statements in role E1's text* (`../e1/result.md`, written this evening at the same time, from the same brief and the same texts, without seeing this one; I read its statements after the referee's report and build on none of its proofs). The comparison that follows is that of E1's referee (section 6 of `../report-referee-e1.md`, which "read its statements only, not its proofs"), not mine; in its words, where "its" is this text and "E2" is this text. *The stripping lemma:* "Its Lemma 1 is the same statement as E1's Lemma 1, with the middle term v_d(D₀) that E1 has in Proposition C (ii). They agree exactly." *The level 3m:* "Its Lemma 2 is E1's (★) with F̃ (its D⁺ with the signs of D₁ reversed); its last sentence is E1's Proposition C (i). They agree." *Two or four elements:* "Its Lemma 5 (0) says the signs add up to 0 at every residue modulo d, for d > 1. That is stronger than E1's Lemma 2, which E1's proof also gives without stating it. The two agree where they overlap." *The layer in one class:* "Its Theorem 1 is the set equality that E1's (i) to (iii) give as an inequality." "Numbers that agree exactly. n = 1: 1.014671. n = 2: 1.139148. n = 4: 1.108029. The same formula σ₀ + c_n·(K̄ − 1), and the same σ₀ = 0.014671, K̄ = 1.248953, κ_odd = 0.660888." *Three elements:* "Both have constant signs and probability at most 1/4." "For n = 3, E1 has 1.179893 with K_odd granted; E2 has 1.143339 without K_odd, because all divisors at which three elements vanish have one level of 3. E2's is the sharper bound; the two do not contradict each other." So Lemma 1, Lemma 2, Lemma 5 (0) and the lines n = 1, 2, 4 of the table are in both texts, and both are after the second text for Lemmas 1 and 2.
> - *Role E3's text* (`../e3/result.md`; I read its numbered statements after the referee's report; no referee compared it with this one, and the two sentences here are my reading of its statements only): its Lemma S ("stripping a first layer; p² | d") is the layer lemma for every prime p, of which Lemma 1 here is the case p = 3. It states K_even ≥ 1.17749915518640… (its Theorem H), above the third text's record; this text does not use that: Corollary 4 is stated and proved with the third text's record 9876481/8388608.
> - *Mine:* Theorem 1 and the accounting 2.4; Lemma 3; Lemmas 4, 5, 6 (short vanishing sums; surely known in print in other words — vanishing sums of at most five roots of unity — I searched nothing; by the referee, from memory and unverified, "Lemmas 4 to 6 are in the classical literature on vanishing sums of roots of unity"); Theorem 3, Corollary 4, 2.10; the programs and tests. Of Lemmas 1 and 2 only the proofs as written here, which are the second text's computation. Lemma 7: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T go the same way and further. The constant R₁ is the first text's weights summed over a subfamily.

**18. Section 6, item 1, after the sentence "A referee should first decide …".** Required by: 2.4 (what the binding line takes from `quarter/one`).

Old: nothing there. New (added): the passage from "(It has: by the referee's report" to "the line 1.176018"." as it stands there.

**19. Section 8, last sentence.** Required by: housekeeping (not asked by the referee; needed to keep section 8 true).

Old:

> I wrote only in this folder; no network; nothing in Lean; I did not read the folders `e1`, `e3`; nothing of mine is left running.

New:

> I wrote only in this folder; no network; nothing in Lean; I did not read the folders `e1`, `e3`; nothing of mine is left running. **After the referee's report** (the changes of section 9, made between 21:45 and 21:52 UTC on 28 November by the clock of the machine): `fix7.py` (it made the changes and wrote section 9 from its own list of them), `fix7_prep.py`, `fix7_prep2.py`, `fix7_prep3.py`, `fix7_prep4.py` (corrections of wordings inside `fix7.py` before its last run), `below_e2.py` (`below_e2.out`; the check of the decoration of 2.10 through its identity), `check24.py` (`check24.out`; the arithmetic of the referee's 2.4 and of its two remarks that are not required: the same numbers); `part1.md`, `part2.md` are the parts of the text as returned and were not brought up to date; `result.as-returned.md` is the coordinator's copy of the text as returned and was not touched. Read after the report: the report, the output `../referee-e2/rbelow.out` and the first lines of `rbelow.py`; §2 of `kconst/two/result.md`; of `kodd/result.final.md` the statements of Theorem 2 and Lemma T, the proof of Lemma T and the "earlier forms" paragraph; of `quarter/one/result.md` the statement of Theorem Q and the paragraph on β(7); section 6 of `../report-referee-e1.md`; the statements of `../e1/result.md` and the head and numbered statements of `../e3/result.md`. All of these ran through `~/bin/cap2g.sh`, one at a time.

### After the referee's second look (28 November 2026, made at 22:01 UTC by the clock of the machine)

The second look is `../report-referee-e2-2.md` (the text it read is kept by the coordinator as `result.as-at-second-look.md`). Its verdict is in the first paragraph of this section and at the head. Its section (6) gives nine replacements, R1a to R4e, each with place, old words and new words; all are made, word for word, by `fix8.py`, which wrote this list from the strings it replaced (it stops and writes nothing unless each old string stands exactly once, in the section named, outside the record above). **As the referee asks, it is recorded here that the words on the credit for Lemma 7 which it gave at its first look ("the road is that of the K_odd base text"; "go the same way and further") are changed at its second look (R4a to R4e):** in its words, "my own sentence "the road is that of the K_odd base text" went too far. At first look I had not read how that text proves its other shapes." The entries 5, 7, 15 and 17 of the list above record the first-look wordings and are left as they were. Before R4d was made I read (1.1) to (1.3) and §6 of `kodd/result.final.md`. Two more sentences are replaced at the coordinator's word (what the referee has read). The referee's remark, offered and not required, recorded as its remark and not made: ""beyond its table" in §4 and §6 is loose for n = 9, 11, 13, 15. The table's own entries there are what the line uses (refined by Lemma R at 9, 11, 13; unrefined at 15). Only β(7) = 7/32 lies outside the table. That looseness is also mine." No statement, constant or proof step is changed. The referee has not read these replacements as made.

**R1a. §4, item on `quarter/one`.** Corrects, in the referee's words: "Mine (my 2.4 ended so, after naming `root/one`)".

Old:

> All of these are stated as proved in `quarter/one`; they were not refereed again:

New:

> The first three are stated as proved in `quarter/one`, the last in `root/one`; they were not refereed again:

**R1b. §6 item 1.** Corrects, in the referee's words: "Mine".

Old:

> All of these are stated as proved in `quarter/one`; they are used as stated there

New:

> These are stated as proved in `quarter/one` (Theorem 5 in `root/one`); they are used as stated there

**R2. §3, the referee's tests, Lemma 4 sub-item.** Corrects, in the referee's words: "The author's (my report has the phrase under "Of the fives")".

Old:

> over its 1,218,923 multisets for Lemmas 5, 6,

New:

> over the 840,779 multisets of five elements among its 1,218,923 multisets for Lemmas 5, 6,

**R3. §1, "From below".** Corrects, in the referee's words: "The author's".

Old:

> by 2.10 the value is half the record plus half the expected number of values of D mod 175

New:

> by 2.10 and Theorem 1 the value is half the record plus half the expected number of values of the parity of r of D mod 175

**R4a. §1, Lemma 7, parenthesis.** Corrects, in the referee's words: "Mine".

Old:

> But the road is theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T go the same way and further; see section 5.

New:

> But its frame (the normal form, the cases by (n_1, n_2)) and its binding case are theirs: found again without reading `kodd/result.final.md`, whose Theorem 2 and Lemma T have them and go further; in the other cases the steps differ; see section 5.

**R4b. §1, Corollary 4 (iii).** Corrects, in the referee's words: "The author's, built on mine".

Old:

> but it is not a second road: it goes the way of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5

New:

> but its number does not come by a second road: its frame and its binding case, which gives the number, are those of `kodd/result.final.md`, Theorem 2 and Lemma T, less far; section 5

**R4c. §5, item on the K_odd base text.** Corrects, in the referee's words: "Mine".

Old:

> its paragraph "Earlier forms, kept for comparison"): the road of Lemma 7.

New:

> its paragraph "Earlier forms, kept for comparison"): the frame and the binding case of Lemma 7.

**R4d. §5, the same item, before "The referee's remark" (an insertion).** Corrects, in the referee's words: "Mine".

Old: nothing there (an insertion).

New:

> In its other shapes that text goes otherwise: by its §6 it uses its sum (1.3), K_other(D) ≤ b_3 + A_5 + C_all (a bound b_3 for D mod 3^a and sums over patterns), with refinements for two shapes; the induction of 2.11 on the inner decoration at the divisors with 9 | d is not in that §6 (by the referee's second look, which read its (1.1) to (1.3) and its §6 only then; neither it nor I read `kodd2`, `kodd3`, `kodd4`).

**R4e (1). §5 "Mine".** Corrects, in the referee's words: "Mine".

Old:

> whose Theorem 2 and Lemma T go the same way and further.

New:

> whose Theorem 2 and Lemma T go the same way in its frame and its binding case and further.

**R4e (2). §4 K_odd item.** Corrects, in the referee's words: "Mine".

Old:

> Lemma 7 goes their way (section 5)

New:

> Lemma 7 goes their way in its frame and its binding case (section 5)

**R4e (3). head paragraph "After the referee".** Corrects, in the referee's words: "Mine".

Old:

> **Lemma 7 goes the way of the K_odd base text**

New:

> **Lemma 7 goes the way of the K_odd base text in its frame and its binding case**

**the coordinator's sentence (head). head paragraph "After the referee", last sentence.**

Old:

> **The referee has not yet read the changes.**

New:

> The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 16 places). Its verdict, in its words: "pass with sentences to replace. No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis." Its replacements are made (section 9); it has not read them as made.

**the coordinator's sentence (section 9). section 9, first paragraph, last sentence.**

Old:

> The referee has not read any of this.

New:

> The referee read the changes at a second look on 28 November 2026 (by its own diff of the text as returned against this text, 16 places). Its verdict, in its words: "pass with sentences to replace. No statement, constant or proof step is wrong or changed beyond Theorem 3's hypothesis." Its replacements are made (section 9); it has not read them as made.
