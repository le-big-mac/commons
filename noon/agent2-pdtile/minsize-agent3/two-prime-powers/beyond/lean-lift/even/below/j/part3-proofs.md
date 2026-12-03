*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 3. The proofs

**Two facts used throughout.**

(F1) For d | n and a primitive d-th root of unity ζ: ε is bad at d iff S_ε(ζ) = 0. (Φ_d is the minimal polynomial of ζ over ℚ, and S_ε has integer coefficients. Another choice of the representatives of the elements modulo n changes S_ε by a multiple of X^n − 1, which Φ_d divides; and ζ^b depends on b modulo d only.)

(F2) For h ≥ 1 signs and an integer v, the number of the 2^h signings with sum v is C(h, (h+v)/2) if v ≡ h (mod 2) and |v| ≤ h, and 0 otherwise; so it is at most M(h) = c_h·2^h, and it is 0 unless v ≡ h (mod 2). c_h is not increasing in h ≥ 1: c_(2k−1) = c_(2k), because C(2k−1, k−1) = C(2k, k)/2, and c_(2k+2) = c_(2k)·(2k+1)/(2k+2). The first values: c_1 = c_2 = 1/2, c_3 = c_4 = 3/8, c_5 = c_6 = 5/16, c_7 = c_8 = 35/128.

**Proof of Lemma J1.** Let ε be a signing of B, η its part on D (read as a signing of D′: the element b′ of D′ carries the sign of its element b of D), and T the sum of its signs on H. Let d | M and let ζ be a primitive d-th root of unity. ζ^b depends on b modulo d only, hence on b modulo M only. For b ∈ H, ζ^b = ζ^x. For b ∈ D with its element b′ ≡ b − x (mod M) of D′, ζ^b = ζ^x·ζ^(b′). So

  S_ε(ζ) = ζ^x·(T + Q_η(ζ)),  Q_η(X) = Σ_(b′ ∈ D′) η_(b′) X^(b′),

and since ζ^x ≠ 0, by (F1):

(a) ε is bad at d iff T = −Q_η(ζ).

Nothing was used of x but that the elements of H are congruent to x modulo M: the class need not be the class of 0, and its elements need not be equal in Z_n. Nothing was used of D but that it is the rest: its elements may be repeated, may be congruent to each other modulo M, and may be congruent to x modulo proper divisors of M (none is ≡ x modulo M, since H is the whole class; the proof would not need that either).

(b) If ε is bad at some d | M, then by (a) the number −Q_η(ζ) is the integer T, and ζ is an M-th root of unity: T ∈ V_η(D′). Conversely, if T ∈ V_η(D′), there is an M-th root of unity ζ with Q_η(ζ) = −T; ζ is a primitive d-th root of unity for exactly one d | M, and ε is bad at this d by (a). This is (i).

(c) The value at ζ = 1 is v_1(η) = −Q_η(1) = −Σ_(b ∈ D) η_b. So T = v_1(η) iff the m signs of ε add up to 0, that is, iff ε ∈ F_0(B). With (b) this is (ii). (If T is at once v_1(η) and the value at another divisor, the signing has sum 0 and is not in Bad_M(B) ∖ F_0(B); V_η(D′) is a set, so nothing is counted twice.)

(d) The signs on H and the signs on D are different signs, so a signing ε is a pair (η, signing of H), and for a fixed η the conditions T = v for different v exclude each other. By (b), (c) and (F2), counting the signings of H for each η and each v:

  |Bad_M(B) ∖ F_0(B)| = Σ_η Σ_(v ∈ V_η(D′), v ≠ v_1(η)) C(h, (h+v)/2),  |Bad_M(B)| = Σ_η Σ_(v ∈ V_η(D′)) C(h, (h+v)/2),

with the binomial coefficient read as 0 where (F2) says so. This is (iii); no parity of m was used.

(e) Let m be even. Then h ≡ r (mod 2), because h + r = m. **(This is the place of the parity.)** In the two sums of (d) a value v contributes only if v ≡ h (mod 2), that is, only if v ≡ r (mod 2), and then at most M(h). The value v_1(η) always belongs to V_η(D′), and v_1(η) ≡ r (mod 2) (it is minus a sum of r signs). **(This is the place of the value at 1: it is one of the values that K_same counts, for every η.)** So the inner sum is at most M(h)·(#{v ∈ V_η(D′) : v ≡ r (mod 2)} − 1) in the first sum and at most M(h)·#{v ∈ V_η(D′) : v ≡ r (mod 2)} in the second. Summed over the 2^r signings η, #{v ∈ V_η(D′) : v ≡ r (mod 2)} gives 2^r·K_same(D′), by the definition of K_same. With M(h)·2^r = c_h·2^h·2^r = c_h·2^m this is (iv). ∎

**Proof of Theorem J.** *(J2).* A divisor of n is prime to 3 iff it divides L. So N(B) = Bad_L(B) and N′(B) = N(B) ∖ F_0(B) = Bad_L(B) ∖ F_0(B), and for a divisor M of L, N′_M(B) = Bad_M(B) ∖ F_0(B) by its definition. Lemma J1 (iv): |N′_M(B)| ≤ c_h·(K_same(D′) − 1)·2^m. D′ is a decoration on Z_M, and M is prime to 3. If r ≥ 1, K_same(D′) − 1 ≤ s by the hypothesis on s, and with s = 0.009271, K_same(D′) − 1 < 0.009271 by Theorem V (a); c_h·2^m > 0, so the inequality is strict. If r = 0 (every element lies in the class; so always when M = 1), D′ is empty, Q_η = 0, V = {0} = {v_1}, K_same(D′) = 1, and the bound is 0: N′_M(B) is empty, which is less than 0.009271·c_m·2^m. (So nothing is asked of Theorem V (a) for the decoration without elements.)

*(J3).* B has an element; let x be its residue modulo L and h ≥ 1 the size of its class. By (F2), c_h ≤ c_1 = 1/2, so (J2) gives |N′(B)| < 0.009271·(1/2)·2^m = 0.0046355·2^m. |N′(B)| is a whole number, so |N′(B)| ≤ ⌊0.0046355·2^m⌋. *Evenness (added after the reports; the even number is referee jb's change 1).* Negating all signs turns S_ε into −S_ε, so the negative of a signing is bad at exactly the divisors at which the signing is bad, and its signs add up to 0 exactly if those of the signing do. So Bad_M(B), F_0(B) and N′(B) = Bad_L(B) ∖ F_0(B) are closed under negating all signs (for the sets of bad signings and for N(A) this is T24's (H): "sets of bad signings, and N(A), are closed under negating all signs"), and no signing is its own negative (m ≥ 1). So |N′(B)| is even; and an even whole number k below x = 0.0046355·2^m has k/2 below x/2, so k ≤ 2·⌊x/2⌋ = 2·⌊0.0046355·2^(m−1)⌋. (Z(r) = C(r, r/2) = 2·C(r − 1, r/2 − 1) is even for even r ≥ 2, so with an even NP(r) the number NU(r) = Z(r) + NP(r) of T24's Rules is even too.) If a class modulo L has at least 3 elements, c_h ≤ c_3 = 3/8 and 0.009271·3/8 = 0.003476625; at least 5: c_5 = 5/16 and 0.009271·5/16 = 0.0028971875.

*(J4).* Take M = n and x the element; its class modulo n is the h copies of x. Bad_n(B) is the set of all bad signings. Lemma J1 (iv): their number is at most c_h·K_same(D′)·2^m, and D′ is a decoration on the odd modulus n: K_same(D′) ≤ 1.182174603146 < 1.182175 by Theorem V (b) if r ≥ 1, and K_same(D′) = 1 if r = 0. ∎

**Proof of Corollary J5.** (i) *A bound for c_h.* For k ≥ 1 put f(k) = C(2k, k)/4^k = c_(2k) and g(k) = (k + 1/4)·f(k)². f(k+1)/f(k) = (2k+1)/(2k+2), so

  g(k+1)/g(k) = (4k+5)(2k+1)²/((4k+1)(2k+2)²) = (16k³ + 36k² + 24k + 5)/(16k³ + 36k² + 24k + 4) > 1,

and g(k) → 1/π (Wallis: k·f(k)² → 1/π). An increasing sequence is below its limit: f(k)² < 1/(π(k + 1/4)), that is, c_h < √(2/(π(h + 1/2))) for even h = 2k. For odd h = 2k − 1, c_h = c_(2k) < √(2/(π(h + 3/2))). So c_h < √(2/(π(h + 1/2))) for every h ≥ 1. If h + 1/2 ≥ λ·m with λ = (2/π)·1.182175², then 1.182175²·c_h² < 1.182175²·2/(π(h + 1/2)) ≤ 1/m, and (J4) gives a share below 1/√m.

(ii) c_h is not increasing (F2), so the set of the h with 1.182175·c_h < 1/√m is an upper set of {1, …, m}; its least element h₀(m) is found by `jtable.py` in exact fractions (the test 1.182175²·c_h²·m < 1), which also asserts that the set found is an upper set.

(iv) is arithmetic in exact fractions (`jrev.py`, `jrev.out`, part 3). ∎

**Proof of Remark J7** (added after the reports; the remark and the argument by four roots of unity are referee jb's; the reduction to (8.2) and (8.4) follows the coordinator's pointer to those items). Let x be the element of multiplicity h = m − r, r ≤ 3, let a_1, …, a_r be the other elements, ε a signing bad at d, ζ a primitive d-th root of unity, u_i = ζ^(a_i − x) (a root of unity of odd order), T the sum of the signs on the copies of x and η_i the sign of a_i. By Lemma J1 (i), T + Σ η_i u_i = 0. So |T| ≤ r, and T ≡ h ≡ r (mod 2), because m is even.

- If r = 0: T = 0, and T is the sum of all the signs. If |T| = r ≥ 1: r numbers of absolute value 1 have a sum of absolute value r only if they are equal, so every η_i u_i is −T/r, which is 1 or −1; u_i has odd order, so u_i = 1 and η_i = −T/r; the signs of ε add up to T + r·(−T/r) = 0.
- Otherwise r = 2 and T = 0, or r = 3 and T = ±1. For r = 2, T = 0: η_1 u_1 + η_2 u_2 = 0 says that η is a signing of the two elements a_1, a_2 that is bad at d; by (8.2) η_1 = −η_2, and the signs of ε add up to T + 0 = 0. For r = 3, T = ±1: the four elements x, a_1, a_2, a_3 with the signs T, η_1, η_2, η_3 have the signed sum ζ^x·(T + Σ η_i u_i) = 0 at ζ, a signing bad at d; by (8.4) its signs add up to 0, and T + Σ η_i is also the sum of the signs of ε.

So every bad signing has sum 0; the signings of sum 0 are bad at 1, and there are C(m, m/2) of them. *Without (8.2) and (8.4):* if four complex numbers z_1, …, z_4 of absolute value 1 add up to 0, they are two pairs of opposite numbers. (If z_1 + z_2 = 0, then z_3 + z_4 = 0. Otherwise w = z_1 + z_2 = −z_3 − z_4 ≠ 0, and two numbers of absolute value 1 with the sum w are (w/|w|)·e^(±iφ) with 2·cos φ = |w|, 0 ≤ φ < π/2: the pair is determined by w, so {z_1, z_2} = {−z_3, −z_4}.) Applied to T = ±1, η_1 u_1, η_2 u_2, η_3 u_3: T is opposite to one η_i u_i, so u_i = 1 and η_i = −T, and the two others are opposite, so u_j = ±u_k, hence u_j = u_k (odd order) and η_j = −η_k: the signs add up to 0. Two numbers of absolute value 1 with sum 0 are opposite, which does the case r = 2. The counts: `jrev.out`, part 2. ∎

**Proof of Remark R.** *From the statement of Lemma 2 (added after the reports; this footing is referee ja's, checked by me line by line as it is written here).* Let B_L be B read modulo L: the m elements of B as elements of Z_L (L is odd). For d | L, whether a signing is bad at d depends on the elements modulo d only ((F1)), and so do the cells of d (the nonempty classes modulo d/rad(d)), the numbers k_b modulo rad(d), "p-full" and "fully live": they are the same for B on Z_n and for B_L on Z_L. Let ε ∈ N′(B): it is bad at some e | L and its sum is not 0. Then ε is a bad signing of B_L. `quarter/two`'s Lemma 2 is stated for every multiset on every odd modulus: "A bad signing is bad at 1 or at some fully live d > 1". Applied to B_L on Z_L: ε is bad at 1 or at some fully live d > 1 with d | L. It is not bad at 1. So ε is bad at a divisor d of L that is fully live for B_L, hence for B; d | L*, and N′(B) ⊂ N′_(L*)(B). The other inclusion holds because L* | L. Now (J2) with M = L*. (Test 3 asserts the conclusion of this paragraph, "the signings of N′(B) are exactly the signings of sum ≠ 0 that are bad at some fully live divisor of L", on 1010 multisets.)

*A second way, by the step inside the proof of Lemma 2 (the proof as the text was returned; the step is the plan's, its statement 5).* Let ε ∈ N′(B): it is bad at some e | L and its sum is not 0. Among the divisors of e at which ε is bad let d be one that is minimal for divisibility. d > 1, because ε is not bad at 1. Let p | d. If no cell of d were p-full, ε would be bad at d/p (the step that the proof of `quarter/two`'s Lemma 2 shows for a d at which ε is bad: "Suppose no cell of d is p-full. Then … ε is bad at d/p"; there d is the least divisor at which ε is bad, and the step itself uses only that ε is bad at d), and d/p divides e: against the choice of d. So d is fully live, d | L, hence d | L*: N′(B) ⊂ N′_(L*)(B). The other inclusion holds because L* | L. Now (J2) with M = L*. ∎
