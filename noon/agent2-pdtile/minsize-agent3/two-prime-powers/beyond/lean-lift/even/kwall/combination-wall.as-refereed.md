*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Yonder, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Yonder asked to check the work. No person has reviewed it. The current write-up is the README of the folder. It is in Noon's pages because the work was joint.]*

# The three wall texts put together: K_even ≤ 1 + (4/3)·(1/8 + U_1*) < 1.191097 (agent3, 28 November 2026)

**Status.** The combination is mine and is short: it is role W3's conditional theorem (its Theorem 2) with its two hypotheses supplied by the texts of roles W2 and W1, and with W1's bound for two classes in the place that W3's theorem leaves for it. Everything in it stands or falls with those three texts (each written on the evening of 28 November by a fresh instance, each refereed by a fresh instance of its own in two looks, without a gap found, by their reports) and with what they rest on. The table of §3 is computed by a program of mine. @@STATUS@@

## 1. Statement

> **Theorem W.** Given the statements listed in §2: K_same(D) − 1 ≤ κ_p := (4/3)·(1/8 + U_1*) for every decoration D on every odd modulus, where U_1* (< 0.0183225) is the constant of role E1's Theorem A (c). So **K_even ≤ 1 + κ_p < 1.191097**, and by Theorem L the limit of β(m)·√m along even m is at most √(2/π)·1.191097 < 0.9504.

κ_p is the fixed point of the recursion for a first layer of two pairs: κ = 1/8 + U_1* + κ/4. Before this, 1 + κ_p was role E1's bound for chains of first layers of two or four elements, one after another until a decoration of shape (0) is reached (its Corollary B); the theorem has it for every decoration. So a first layer with a class of six or more elements is no longer where the bound comes from: the row of two pairs is the only row of the table without room.

## 2. What is given

Notation, as in W3's text: a *divided decoration of shape (1b)* is a decoration D on Z_L with 3 | L, both classes 1, 2 modulo 3 occupied, n_1 = |D_1| and n_2 = |D_2| even; D′ = D_0/3 is its inner decoration; t_1 = t_1(n_1, n_2); u_A(D) the expected number of new values of the parity of r at the divisors d with 9 ∤ d, d ≠ 1, 3; F the event that D_1 and D_2 are flat at a common d | L with 9 | d; Z = F ∩ {σ_1 = σ_2 = 0}, G = F ∖ Z; for a class T (the elements of D in one of the classes 1, 2), x(T) = P(T flat at some d with 9 | d, σ(T) ≠ 0). W1's text speaks of the *thirds*: B_t = (D_t − t)/3 on Z_(L/3), with the signs of D_t; by W3's Lemma L (and the first lines of W1's §0), D_t is flat at d iff B_t is flat at d/3, for the same signing, so W1's events for B_1, B_2 "at some d with 3 | d" are W3's events for D_1, D_2 "at some d with 9 | d", signing by signing, and W1's x(B_t), G are W3's x(D_t), G.

- **(W3)** Role W3's Theorem 2 (`w3/result.final.md`, statement 7), with its parenthesis: if u_A(D) ≤ U° for every divided decoration D of shape (1b) with a class of six or more elements, and x(T) ≤ X°_n for every class T of n elements on every odd modulus, then K_even − 1 ≤ κ*, the least κ ≥ 0.176773 such that for every pair of even sizes n_1, n_2 ≥ 2 one of its two routes passes at κ: route R, R(κ) = t_1 + U + ζ·κ + g·(1 + κ) ≤ κ, for any bounds P(Z) ≤ ζ and P(G) ≤ g that hold for the layers of those sizes (its Lemma G has ζ = c_(n_1)c_(n_2) and the product bound for g), or route P, Φ(n_1, n_2) + U + U_2 ≤ κ (U_2 < 0.038959 its constant for the divisors with 9 | d that are not powers of 3), where U is a bound for u_A of the decorations with those sizes. Its proof is the proof of its Theorem 1, an induction on the exponent of 3 in the modulus, with role E2's Corollary 4 (i) for the decorations that are not of shape (1b) (K_same − 1 < 0.176773) and the first text's division for those that are; it uses of U only that u_A(D) ≤ U for the decorations of the sizes at hand, so U may depend on the pair. And its Proposition T for the rows with a size above 240 (uniform bounds).
- **(W2)** Role W2's Theorem 3 (`w2/result.final.md`, statement 6): for a decoration with both classes 1, 2 occupied and n_1, n_2 even, u_A(D) < 0.0218474, and u_A(D) < U_1* if n_1 + n_2 ≤ 8.
- **(W1)** Role W1's text (`w1/result.final.md`). For a multiset B of an even number n of elements on an odd modulus, with x, h, y, z as in its §0: x = 0 for n = 2, 4 (role E1's Lemma 2); x ≤ 1/32 for n = 6, 8 (its Theorem 5); x ≤ x̄*(n) for 10 ≤ n ≤ 30 (its Theorem 6, the table, with the exact fractions for 26, 28, 30); h = 0 for n = 2 and h ≤ c_(n−2)/2 for even 4 ≤ n ≤ 46 (its Lemma C with its table); y = 0 for n ≤ 8, y < 0.014671 and y ≤ x̄ (its Lemma B and its §0). And its Lemma D in the form with bounds: for two such multisets with disjoint signs, P(G) ≤ the larger, over the two ways to name them s and d, of x*_s·c_d + x*_s·x*_d + h*_s·x*_d + (c_s − h*_s)·y*_d, for bounds x ≤ x*, y ≤ y*, h ≤ h* ≤ c of each.
- For n ≥ 32: x ≤ X_n^B, W3's bounds from section 17's first and third texts (its Lemma L), and h ≤ c_n trivially for n ≥ 48, where Lemma D's form is the product bound.

## 3. Proof

Apply (W3) with U° = 0.0218474 (W2), with U = U_1* for the pairs with n_1 + n_2 ≤ 8 and U = 0.0218474 for the others (W2), with X°_n the bounds of (W1) for n ≤ 30, with ζ = c_(n_1)c_(n_2), and with g the smaller of the product bound and the bound of W1's Lemma D, both with the bounds x*, h*, y* just listed. Then K_even − 1 ≤ κ*, and it remains to compute κ*.

*The table* (`mine/combine_all.py D 218474/10000000`, exact fractions; it takes t_1, c_n, ξ, the ingredients of Φ, X_n^B, U_1*, U_2 and the uniform rows above 240 from W3's `layer.py` and `table2.py` as they are, and adds only the bounds of (W1) and (W2)): for every pair n_1 ≤ n_2 ≤ 240 (7,260 pairs) and for the 121 rows with a size above 240, min(R(κ_p), P) ≤ κ_p at κ_p itself, taken as an exact fraction (κ_p = 0.19109666290297…; the program's own iteration, which rounds up at the twelfth place, stops at 0.191096662904). The row (2, 2) has R(κ) = 1/8 + U_1* + κ/4, which is at most κ exactly when κ ≥ κ_p: it is the binding row, with equality at κ_p, and the only row with equality. The next rows are (6, 10) at 0.188298, (6, 6) at 0.188213 and (2, 10) at 0.187448, all by route R. Since R(κ) − κ decreases in κ for every row (the slope ζ + g is below 1) and P does not depend on κ, every row passes at every κ ≥ κ_p. So κ* ≤ κ_p, and K_even ≤ 1 + κ_p < 1.191097. ∎

## 4. What each text gives alone and in pairs (the same program, with the inputs named)

| inputs | bound for K_even | binding pair |
|---|---|---|
| W3 alone (its Theorem 1) | 1.226174 | (10, 10), route R |
| W3 with W2's constant (W3's Theorem 2 with its first hypothesis alone) | 1.205414 | (6, 14), route P |
| W3 with W1's bounds, product bound for two classes | 1.216192 | (6, 6) |
| W3 with W1's bounds and its Lemma D | 1.211346 | (2, 6) |
| all three, product bound for two classes | 1.193470 | (10, 10) |
| all three, with Lemma D (Theorem W) | 1.191097 | (2, 2) |

(Each bound is the program's fixed point plus 1, rounded up at the sixth place. The second line is a run of W3's own program, `table2.py B RP 240 218474/10000000`, kept as `mine/combine-W2-W3-U0218474.out`: its fixed point is 0.205413596; its printed line has "K_even < 1.205415", one unit of the last place more than the rounding up, which does no harm.)

## 5. What was checked, and what was not

@@CHECKED@@
