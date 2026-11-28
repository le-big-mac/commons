# K_odd < 0.661843 (and K_odd > 0.660887): an upper bound for the other parity, by shapes at the prime 3 (28 November 2026, a fresh instance; brief: `brief-kodd.md`)

**Status.** Found and written in about an hour by one instance. Not formalised; read by no person. One fresh instance,
briefed by me as a referee, then read §2 to §6 in about nine minutes (§12): by its report, "No gap, wrong step or
counterexample found in any of the four items"; its report is `reader-report.txt`, what it did not check is in §12,
and the changes made after it (two citations, three numbers, two tests, this paragraph, §12) it has not read.
**Then two fresh instances refereed the text** as it stood after that (`result.as-returned.md`), each with a brief
that says "Assume it is wrong" (`brief-referee-A.md`, `brief-referee-B.md`, by the author of the brief). Referee A
had the binding shape and the lemmas it stands on: §1, §2, §3, §5, the shapes (N), (S11), (S1n) of §6, their numbers
in §7, and §8. Its verdict, in its words: "I found no gap, no wrong step and no counterexample in my part."
(`report-referee-A.md`.) Referee B had the powers of 3 and the other five shapes, and an attack on the theorem from
outside: §1, §4, §6, §7. Its verdict, in its words: "I found no gap, no wrong number and no counterexample in my
part. Theorem 2 holds for the seven shapes other than (S11); Theorem 1 then stands or falls with Proposition S,
which is the other referee's." (`report-referee-B.md`.) Referee A required five changes and referee B four (and
suggested a fifth); in their words, "None changes a statement or a constant" (A), "None changes a statement or a
number" (B). They are made and listed in §14. Referee A read the changes at a second look (the text kept as
`result.as-at-second-look.md`) and, by its second report, passed the text as it then stood: its five required changes
are made (the first in referee B's wording), nothing else of its part was changed, and §13 gives its two remarks
correctly and nothing leans on them. This sentence it has not read as made. Referee B read the changes at a second
look and, by its second report, passed the text with three replacements, all to sentences about its own counting; they
are made word for word, and it has not read them as made. Asked whether Theorem 1 is proved by the text given the
statements that it quotes, it answered yes, and said what its yes rests on: its own line-by-line check of seven
shapes, of the sums, and at its second look of Lemma T, Lemma X and Proposition S; for Lemma Y and Corollary Y, which
it did not check, referee A's report. What each did not read or check is in section 5 of its report.
§13 holds three remarks of theirs that are not part of what is claimed here.
The proofs are by hand and use statements of this morning's three texts, listed below with the places where they
enter; I read those statements and, where marked, their proofs, but I did not referee the texts. The constant is a
sum in exact fractions with a tail of my own (`sums.py`, `sums.out`). Every lemma of mine and the theorem were tested
by exact counts over all signings (§9); no failure. Nothing was searched in print (no network). The text went through
three forms within the hour (0.670797, then 0.663990, then this one); §5 and §3 were written last and are the least
reread.

## What is claimed

D is a decoration of r elements on Z_L (L odd); V_ε(D), v_d, K_same, K_other, K_odd as in `../limit/limits.md` §1;
"new at d", cells, k(d), fully live, patterns d*, G(d*) as in the first text (`../kconst/one/result.md`), for the
multiset B = D with one element 0. f_p := 2^(−(p−2)).

> **Theorem 1.** K_other(D) < 0.661843 for every decoration D on every odd modulus. So
> **0.660887 < K_odd ≤ 0.661843** (before: 0.660316 ≤ K_odd < 1.0131; the lower bound is Proposition B below), and by
> Theorem L, the limit of β(m)·√m along odd m, which is √(2/π)·K_odd, **lies between 0.52731 and 0.528074** (the
> upper end from the nine-place value 0.661842562 of §7; from 0.661843 alone one gets 0.528075).
>
> **Theorem 2 (by shape).** Divide D by 3 as long as 3 divides the modulus and every element is ≡ 0 (mod 3) (this
> changes no V_ε). Then K_other(D) is less than
> (N) 0.163462 if 3 does not divide the modulus;
> otherwise some element is ≢ 0 (mod 3); let n_1, n_2 be the numbers of elements ≡ 1, 2 (mod 3); exactly one of the
> seven cases holds, and K_other(D) is less than
> (S11) **0.661843** if n_1 = n_2 = 1;
> (S1n) 0.624608 if one of n_1, n_2 is 1 and the other is odd and at least 3;
> (OO) 0.656564 if both are odd and at least 3;
> (M0) 0.636638 if one is odd and the other is 0;
> (M2) 0.482953 if one is odd and the other is even and at least 2;
> (E0) 0.538508 if one is even and at least 2 and the other is 0; (EE) 0.413508 if both are even and at least 2.
>
> **Lemma Q (powers of a prime p ≥ 5).** On Z_(p^a), p ≥ 5: K_other(D) ≤ 2^(−(p−2)); attained by one element in each
> nonzero class modulo p. (For p = 3 the third text has 1/2.) So on every odd modulus the values of the other parity
> that are met at the divisors p^i number at most 2^(−(p−2)) in expectation.
>
> **Lemma Y (two primes, with the parity).** For distinct odd primes p, q and a decoration D on Z_(pq):
> P(v_pq exists, v_pq ≠ v_p, v_pq ≠ v_q, v_pq ≢ r mod 2) ≤ 2^(−(p+q−3)), half of the second text's Lemma C2; attained
> on Z_15 (1/32) and Z_21 (1/128). **Corollary Y:** for any D and any d | L with exactly two primes p, q:
> P(v_d new at d, v_d ≢ r) ≤ 2^(−(max(k(d), 2) − 1))·f_p·f_q.
>
> **Lemma T (shape (S11)).** Let 3^a ∥ L, a ≥ 1, L′ = L/3^a, and let D have exactly one element b_1 ≡ 1 and exactly one
> b_2 ≡ 2 (mod 3); D_0 the others. Put L″ = gcd(L′, b_1 − b_2), D° = D mod L′ (r elements on Z_(L′)), D* = D_0 ∪ {b_1}
> mod L″ (r − 1 elements on Z_(L″)) with the signing ε* = (ε on D_0, −ε_1 on b_1). Then for every signing
> **V_ε(D) = V_ε(D°) ∪ [ε_1 = ε_2]·V_(ε*)(D*)**; no divisor d with 9 | d has a value; and
> K_other(D) ≤ K_other(D°) + (1/2)·K_same(D*).
>
> **Lemma X (types agree).** In Lemma T, let e > 1 divide L″. If v_e(D°) exists for some signing and v_e(D*) exists
> for some signing, then e | b_1 and v_e(D°) − r ≡ v_e(D*) − (r − 1) (mod 2): the divisor e cannot give a value of the
> other parity to D° and a value of the parity of its own size to D*.
>
> **Proposition B (from below; a computation resting on Proposition P of the second text).** One element in each
> nonzero class modulo each of the ten primes 3, 5, …, 31 (148 elements on Z_100280245065) has K_other = 0.6608872609…
> (the exact fraction is in `below.out`). With 3, 5, 7, 11 this is the known 86549/131072 = 0.6603164…; with 13 added
> it is 354788671/536870912 = 0.6608453…. **So 86549/131072 is not the supremum, not even over squarefree moduli.**

**Not proved.** The value of K_odd: it lies in an interval of length 0.00096. Whether the supremum is the limit of
Proposition B's family (0.66088726…, if the digits computed go on; by Lemma T that family is of shape (S11)) I do not
know. No bound for a whole prime power family beyond Lemma Q, and no bound with the parity for divisors with three
primes or more, or for two primes of higher rank, is proved or used.

**What is used from the texts** (statements as they stand there; nothing else is used).
- *First text* (`../kconst/one/result.md`): **Lemma C** (P(v_d new at d) ≤ 2^(−(k(d)−1))·∏_(p | d) 2^(−(p−2)), any D, any
  d > 1; proof read). With it, from its §2 and §6: if v_d is new at d for some signing, then d is fully live for B,
  k(d) ≥ G(d*), and different fully live d have different patterns (the last two it takes from the second text of the
  night before; they are (T5), (T6) of `../root/one/result.md` §1; their proofs I did not read). **Lemma E°** (for
  d = p^i: P(v_d new at d, v_d ≡ r) ≤ 2^(−(k(d)−1))·4^(−(p−2)); proof read), in shape (S11) only, for the decoration D*.
  Its argument in §6b that dividing D by t changes no V_ε (Q_D(ζ) = Q_(D/t)(ζ^t), and ζ ↦ ζ^t maps the L-th roots of
  unity onto the (L/t)-th); it is made there for t = 3^(i₁−1) and holds word for word for t = 3. Its accounting K_same(D) ≤ 1 + Σ_(d>1) P(v_d new at d, v_d ≡ r)
  (§6, first line). NOT used: its Lemmas E5, E9, P′, S, its shapes, its sums, its number 1.014671.
- *Second text* (`../kconst/two/result.md`): **Lemma S** (slicing; proof read) in Lemma T and in shape (S1n);
  **Corollary S1** (if p ∥ d and a class x ≢ 0 modulo p holds no element, then v_d, if it exists, is the value at d/p;
  proof read) in shape (M0); the **parity fact** of its §1 (Q_ε(ζ) ≡ Q_1(ζ) modulo 2ℤ[ζ], and 2ℤ[ζ] ∩ ℤ = 2ℤ) in
  Lemma X; from the PROOF of its Lemma C2 (read), **Step 1** (the additive form, and when the value is that of d/q or
  d/r) and **Step 2** (the graph of the empty places, its components, and P(event) ≤ 2^(−(|O| − m + 1))), in Lemma Y,
  where its counting lemma is proved again with its cases of equality; the reduction in the proof of its Theorem F
  (in its §7; one cell: D = g·D′) in Corollary Y; **Proposition P** (products: V is a sumset) with its one-prime lemma
  (§6; its §4 has the family for 3, 5, 7, 11), in Proposition B only. NOT used: its Theorems B, C.
- *Third text* (`../kconst/three/result.md`): **(F1), (F2a)**, **Lemma 2** (the recursion; stated and proved there for
  every odd prime; proof read), in Lemma Q and in §4; **Lemma 3** (sums modulo 3) and **Theorem 1** (on Z_(3^a):
  K_same < 7/6, K_other ≤ 1/2) in §4, for the shapes (OO), (M0), (M2), (E0), (EE). Theorem 1 there rests on one number
  quoted from `../quarter/one/result.md` (309/8192), so these five shapes rest on it too. **The shapes (N), (S11),
  (S1n) do not use Theorem 1 of the third text**, and the constant 0.661843 is that of (S11); but the theorem needs
  the other shapes to be below it: (OO) has room 0.005279 and (M0) 0.025204 (§6, end).
- *The text on the limits* (`../limit/limits.md`): Theorem L, for the translation into β(m) and, in Lemma Q, for the
  crude bound K_same(D) < 1.5916 ≤ 15/8 for every decoration (its §4).
- Outside facts, from memory: for odd n > 1, Φ_n(0) = 1 and Φ_n(1) is 1 or a prime dividing n; the norm of an
  algebraic integer is an integer (Lemma X). P_n(u) ≤ 1/4 for even n ≥ 2 and u ≠ 0 (proved in the second text, §6).

**Whose is what.** The setting, the constants, Theorem L, the lower bound 86549/131072 and the road (join the first
text's sum over patterns with the third text's bound for the powers of 3) are the brief's. The brief asks first
whether the third text gives "at most 1/2 for the other parity at the divisors 3^i on every odd modulus": it does, and
it says so in its §5 (Corollary 2 as stated in the body: "of the other parity, at most 1/2"; only the summary at its
head leaves the other parity out); with it the brief's road gives 1/2 + 0.297340 = 0.797340 (`sums.out`), the brief's
"about 0.797". Lemma Y stands on the second text's proof of Lemma C2 (its graph and its count), to which it adds the
parity and the cases of equality. Mine, as far as I can see from the texts I read: the bounds for the 3-part by the
type of the first layer (§4; read off the third text's proof of its Theorem 1: 53/144 and 7/18 are that text's
numbers, the rows 3/8, 7/36, 1/4, 1/8 refinements of mine), Lemmas U, Q, T, X, Y's parity step,
the joint bound of shape (S11), the weights of the shapes (S1n) and (M0), the sums, Proposition B's computation,
programs and tests. Two credits inside these (referee A's wording): the count N_i ≥ N_(i−1) + p − 1 in Lemma U is, by
the first text's account, the count in the proof of (T5); and the level-1 case of Lemma Q is the second text's
one-prime lemma (ii), cited here only under Proposition B. I read the three texts once and searched them for none of these; a referee should not take
"mine" for more than that.

## 1. The accounting

Fix D on Z_L and a signing. Every v ∈ V_ε(D) with v ≢ r (mod 2) differs from v_1 (which is ≡ r). Either v is met at
a prime power (v = v_(p^i), i ≥ 1), or the least divisor d with v_d = v has two primes or more, and then v_d is new at
d (v_(d/p) ≠ v for every p | d, d/p being smaller). The map v ↦ d is one to one. For p^b ∥ L, Q_ε(ζ) at a root of
order p^i depends on D mod p^b only, so the values met at the p^i, with v_1, are the set V_ε of the decoration
D mod p^b on Z_(p^b), which has r elements too. Taking expectations:

 (1.1) K_other(D) ≤ Σ_(p | L) K_other(D mod p^b) + Σ over d | L with two primes or more of P(v_d new at d, v_d ≢ r).

By the first text (Lemma C and the three facts quoted with it), a d with a positive term in the second sum is fully
live for B, has a pattern d* with the primes of d, different d have different patterns, and the term is at most

 (1.2) 2^(−(k(d)−1))·∏_(p | d) f_p ≤ ω(d*) := 2^(−(G(d*)−1))·∏_(p ∈ d*) f_p.

Write S_0 for the sum of ω over all patterns without the prime 3, C_all for the sum of ω over all patterns with two
primes or more, C_0 for the same without the prime 3, and A_5 = Σ_(p ≥ 5) f_p. By (1.1), (1.2), Lemma Q and a bound b_3
for K_other(D mod 3^a):

 (1.3) K_other(D) ≤ b_3 + A_5 + C_all, and K_other(D) ≤ A_5 + C_0 if 3 ∤ L (shape (N)).

## 2. Lemma U and Lemma Q

p is an odd prime; "T is flat at level i" means Q_T(ζ_(p^i)) = 0, as in the third text (§1 there); σ(T) is the sum of
the signs; c_n = C(n, ⌊n/2⌋)/2^n, P_n(u) the probability that n signs add up to u.

**Lemma U.** Let T be a multiset on Z_(p^a) with signs. Then P(T is flat at some level i, 1 ≤ i ≤ a, and σ(T) ≠ 0)
≤ q_p := 1/(2^(p−1) − 1). If T is flat at a level with σ(T) ≠ 0 for some signing, then T has at least p elements.

*Proof.* Call a level i *full* if some class modulo p^(i−1) has all its p subclasses modulo p^i occupied by T. Let N_i
be the number of classes modulo p^i occupied by T (N_0 = 1). N_i ≥ N_(i−1), and N_i ≥ N_(i−1) + p − 1 if i is full. So if
i is the j-th full level, N_(i−1) ≥ 1 + (j − 1)(p − 1). By (F1) with v = 0, T is flat at level i iff in every occupied
class c modulo p^(i−1) the p sums of the subclasses are equal, to u_c say; and then σ(T) = p·Σ_c u_c. If σ(T) ≠ 0, some
u_c ≠ 0, so that class has p occupied subclasses (at least p elements) and i is full. For a full level i: the classes c
carry disjoint signs; a class that is not full has an empty subclass, so its sums must all be 0, and an occupied
subclass of n elements has sum 0 with probability at most c_n ≤ 1/2; a full class with subclasses of sizes
n_0, …, n_(p−1) ≥ 1 has equal sums with probability Σ_u ∏_t P_(n_t)(u) ≤ ∏_(t ≥ 1) c_(n_t) ≤ 2^(−(p−1)); and one class is
full. So P(T flat at level i) ≤ 2^(−(p−1))·2^(−(N_(i−1) − 1)) ≤ 2^(−(p−1)j). Summing over j ≥ 1 gives q_p. ∎

**Lemma Q.** Let p ≥ 5 and D a decoration on Z_(p^a). Then K_other(D) ≤ f_p = 2^(−(p−2)).

*Proof.* Induction on a. For a = 0 the only value is v_1. Let a ≥ 1; notation of the third text's §2: top classes
T_1, …, T_(p−1) of sizes n_t with sums s_t, W their union, D′ the inner decoration on Z_(p^(a−1)), J the set of levels
i ≥ 2 at which W is flat, g = σ(W)/p on {J ≠ ∅}, and the events A_o = {s_1 = … = s_(p−1), odd}, Z, Y_e, Y_o (J ≠ ∅ and
g = 0; g even, not 0; g odd). Its Lemma 2: K_other(D) ≤ P(A_o) + K_other(D′)·(P(Z) + P(Y_e)) + K_same(D′)·P(Y_o).
By induction K_other(D′) ≤ f_p; and K_same(D′) < 15/8 (Theorem L: K_even < 1.5916). Three remarks.
(a) On {J ≠ ∅}, g ≡ σ(W) ≡ |W| (mod 2), p being odd: by D alone, either Y_o is empty or Z and Y_e are.
(b) W is flat at a level i ≥ 2 iff every T_t is ((F1): a class modulo p^(i−1) that meets W lies in one T_t).
(c) A_o is empty unless every n_t is odd (s_t ≡ n_t), and P(A_o) = Σ_u ∏_t P_(n_t)(u) ≤ ∏_(t ≥ 2) c_(n_t) ≤ 2^(−(p−2)).

*Case 1: every n_t is odd.* |W| is even, so Y_o is empty and K_other(D) ≤ P(A_o) + f_p·P(J ≠ ∅). On {J ≠ ∅} every T_t
is flat at a level with σ(T_t) = s_t odd, so not 0. If P(J ≠ ∅) = 0 then K_other(D) ≤ P(A_o) ≤ f_p. Otherwise, by
Lemma U, every n_t ≥ p ≥ 5 and P(J ≠ ∅) ≤ q_p ≤ 1/15; then P(A_o) ≤ c_5^(p−2) = (5/16)^(p−2), and
K_other(D) ≤ f_p·((5/8)^(p−2) + 1/15) ≤ f_p·(125/512 + 1/15) < f_p.

*Case 2: some n_t is even, |W| even.* A_o and Y_o are empty: K_other(D) ≤ f_p·P(J ≠ ∅) ≤ f_p.

*Case 3: |W| odd.* Some n_t is even (p − 1 is even), so A_o is empty; Z and Y_e are empty; on {J ≠ ∅}, W is flat at a
level with σ(W) odd, so by Lemma U for T = W, P(Y_o) ≤ q_p, and
K_other(D) ≤ (15/8)/(2^(p−1) − 1) ≤ 2^(−(p−2)), because 15·2^(p−2) ≤ 16·2^(p−2) − 8 for p ≥ 5. ∎

Equality: D = {1, …, p − 1} on Z_p (all signs equal: probability 2^(−(p−2)); the value is v_1 ± p). The "So" of the
statement: the values met at the p^i, with v_1, are V_ε(D mod p^b), as in §1.

## 3. Lemma Y: two primes, with the parity

*Proof of Lemma Y.* Notation of the second text's §5, with its q, r, d″ equal to p, q, 1 here (θ = 1): rows s ∈ Z_p,
columns t ∈ Z_q; C_st the elements ≡ s (mod p) and ≡ t (mod q), Ŝ(s, t) the sum of their signs; O the set of pairs
(s, t) ≠ (0, 0) with C_st ≠ ∅, Z those with C_st = ∅; Γ the graph on the p rows and q columns whose edges are the
pairs of Z; K_1, …, K_m its components, K_i with ρ_i rows and γ_i columns. E_0 is the event {v_pq exists, ≠ v_p, ≠ v_q}.
From its Step 1: v_pq exists and equals v iff F := Ŝ + v·δ_(0,0) has the form F(s, t) = α_s + β_t with integers α_s, β_t;
then v_pq = v_q iff β is constant and v_pq = v_p iff α is constant. From its Step 2: on E_0, α_s = λ_i on the rows of K_i
and β_t = −λ_i on its columns; at least two components contain rows and at least two contain columns;
Ŝ(s, t) = λ_(i(s)) − λ_(j(t)) on O; and P(E_0) ≤ 2^(−(|O| − m + 1)).

(Y1) *Parity.* Σ_(s,t) F(s, t) is v plus the sum of all signs, so it is ≡ v + r; and it is q·Σ_s α_s + p·Σ_t β_t ≡
Σ_i (ρ_i − γ_i)·λ_i (mod 2). So v ≢ r iff Σ_i (ρ_i − γ_i)·λ_i is odd.

(Y2) *The count, with equality.* A component without columns has no edge, so it is one row; likewise one column. Let
x, y be the numbers of such single rows and columns and (ρ_i, γ_i), i = 1, …, n, the other components (ρ_i, γ_i ≥ 1);
m = n + x + y, n + x ≥ 2, n + y ≥ 2. Put Φ := Σ_i ρ_i γ_i + m. **Φ ≤ (p − 1)(q − 1) + 3, with equality only for
(I) n = 2, x = y = 0, the components having (1, 1) and (p − 1, q − 1) rows and columns; (II) n = 1, x = y = 1.**
If n = 0, Φ = p + q ≤ (p − 1)(q − 1) + 2, because (p − 2)(q − 2) ≥ 1. If n ≥ 1, write ρ_i = 1 + a_i, γ_i = 1 + b_i with
Σa_i = p − x − n =: a, Σb_i = q − y − n =: b. Then Σρ_iγ_i = n + a + b + Σa_ib_i ≤ n + a + b + ab, with equality iff
a_i·b_j = 0 for all i ≠ j; so Φ ≤ 2n + x + y + a + b + ab = p + q + ab, and a ≤ p − 2, b ≤ q − 2 give
Φ ≤ p + q + (p − 2)(q − 2) = (p − 1)(q − 1) + 3. Equality needs n + x = 2 = n + y, so (n, x, y) is (1, 1, 1), which is
(II), or (2, 0, 0) with a_1b_2 = a_2b_1 = 0, a_1 + a_2 = p − 2 > 0, b_1 + b_2 = q − 2 > 0: then (a_1, b_1) or (a_2, b_2) is
(0, 0), which is (I).

(Y3) A pair whose row and column lie in different components is no edge: it is in O or it is (0, 0). So
|O| ≥ pq − Σρ_iγ_i − τ + ι, with τ = 1 if the row 0 and the column 0 lie in different components (0 otherwise) and ι
the number of pairs of O whose row and column lie in one component. Hence
|O| − m + 1 ≥ pq + 1 − Φ − τ + ι = (p + q − 4) + (1 − τ) + ι + ((p − 1)(q − 1) + 3 − Φ),
and P(E_0) ≤ 2^(−(p+q−3)) unless τ = 1, ι = 0 and the graph has the structure (I) or (II). The graph depends on D only.

(Y4) *Structure (I).* Σ_i (ρ_i − γ_i)λ_i = (p − q)·λ_2 is even: by (Y1), v ≡ r on E_0. The event of the lemma is empty.

(Y5) *Structure (II), τ = 1, ι = 0.* Let s_0 be the single row, t_0 the single column, M the third component, and
λ_R, λ_C, λ_M the three numbers; u := λ_R − λ_M, w := λ_M − λ_C. By (Y1) the event needs λ_R − λ_C + (p − q)λ_M odd:
u + w odd. α is constant iff u = 0 and β is constant iff w = 0, so u ≠ 0 and w ≠ 0. The pairs whose row and column
lie in different components are: the q − 1 pairs (s_0, t), t ≠ t_0, where F = u ("u-pairs"); the p − 1 pairs (s, t_0),
s ≠ s_0, where F = w ("w-pairs"); and (s_0, t_0), where F = u + w. All of them are in O except (0, 0), which is one of
them (τ = 1). So O holds at least q − 2 ≥ 1 u-pairs and at least p − 2 ≥ 1 w-pairs; a pair c ∈ O with n_c elements
must have its sum of signs equal to F(c), the pairs carry disjoint signs, and the sum has the parity of n_c. So the
parities of u and of w are fixed by D, and exactly one of them is even, and it is not 0.
*u even:* every u-pair in O has an even number n ≥ 2 of elements and P_n(u) ≤ 1/4; every w-pair in O has probability
at most 1/2. If (0, 0) = (s_0, t_0): P ≤ Σ_(u ≠ 0) ∏ over q − 1 u-pairs · Σ_w ∏ over p − 1 w-pairs ≤ 4^(−(q−2))·2^(−(p−2))
(in each product all factors but one are bounded by 1/4, or 1/2, and the last one is summed). If (0, 0) is a u-pair:
there are q − 2 u-pairs in O, p − 1 w-pairs, and the pair (s_0, t_0) with n elements and the value u + w; for each w,
Σ_(u ≠ 0) ∏ over the q − 2 u-pairs · P_n(u + w) ≤ 4^(−(q−2)), and Σ_w ∏ over the w-pairs ≤ 2^(−(p−2)). If (0, 0) is a w-pair:
q − 1 u-pairs, p − 2 w-pairs and (s_0, t_0); for each u, Σ_w ∏ over the p − 2 w-pairs · P_n(u + w) ≤ 2^(−(p−2)), and
Σ_(u ≠ 0) ∏ over the u-pairs ≤ 4^(−(q−2)). In all three cases P ≤ 2^(−(p−2))·4^(−(q−2)) = 2^(−(p+q−3))·2^(−(q−3)) ≤ 2^(−(p+q−3)).
*w even:* the same with the roles exchanged: P ≤ 4^(−(p−2))·2^(−(q−2)) ≤ 2^(−(p+q−3)). ∎

Equality in Lemma Y: {1, 2, 3, 7, 9, 11} on Z_15 (1/32; the second text's file `types_15.out` has it), a graph with
two components of (1, 2) and (2, 3) rows and columns, where |O| − m + 1 = 5.

*Proof of Corollary Y.* If k(d) ≥ 2 this is Lemma C. If k(d) = 1, every element of D is ≡ 0 modulo g := d/(pq), D = g·D′
with D′ on Z_(L/g), and, as in the second text's proof of its Theorem F, the values of D at d, d/p, d/q are the values
of D′ at pq, q, p (for ζ of order d, d/p, d/q the power ζ^g has order pq, q, p); they depend on D′ mod pq only, which
has r elements. Lemma Y. ∎

## 4. The powers of 3, by the type of the first layer

Let D be a decoration on Z_(3^a), a ≥ 1, not all of whose elements are ≡ 0 (mod 3); n_1, n_2, s_1, s_2 the sizes and
sums of its two top classes, D′ its inner decoration. The third text's Lemma 2 and Theorem 1 (for D′:
K_other(D′) ≤ 1/2, K_same(D′) < 7/6) give K_other(D) ≤ P(A_o) + (1/2)·(P(Z) + P(Y_e)) + (7/6)·P(Y_o). As in its proof
of Theorem 1: {J ≠ ∅} ⊆ {3 | s_1} ∩ {3 | s_2} (W is flat at a level i ≥ 2 only if T_1 and T_2 are, and then 3 | s_t by
(F2a)); s_1, s_2 are independent; by its Lemma 3, P(3 | s) is 1 for n = 0, 0 for n = 1, at most 1/2 for n ≥ 1 and less
than 1/3 for odd n. Its proof reads the cases off, and so do I; b_3 denotes the bound for K_other(D):

| type (n_1, n_2) | which events can occur | b_3 |
|---|---|---|
| (1, 1) | A_o only (J = ∅) | P(s_1 = s_2) = 1/2 |
| (1, n) or (n, 1), n odd ≥ 3 | A_o only (J = ∅: 3 ∤ ±1) | c_(n+1) ≤ c_4 = 3/8 |
| both odd, ≥ 3 | A_o, Z, Y_e (g even) | c_6 + (1/2)·(1/3)² = 53/144 (the third text's number) |
| one odd, the other 0 | Y_o only (s_1 ≠ s_2; g odd) | (7/6)·(1/3) = 7/18 (the third text's number, its mixed case) |
| one odd, the other even ≥ 2 | Y_o only | (7/6)·(1/3)·(1/2) = 7/36 |
| one even ≥ 2, the other 0 | Z, Y_e (A_o needs odd sums; g even) | (1/2)·(1/2) = 1/4 |
| both even ≥ 2 | Z, Y_e | (1/2)·(1/2)² = 1/8 |

(P(A_o) = P(s_1 = s_2) = c_(n_1+n_2) for odd n_1, n_2, as there.) Credit (referee B's wording): 7/18 is also the third
text's number (its mixed case), not only 53/144; the rows 3/8, 7/36, 1/4, 1/8 are the author's refinements, using the
inclusion {J ≠ ∅} ⊆ {3 | s_1} ∩ {3 | s_2} that is in that proof. The first two rows use neither Theorem 1 of the third
text nor its Lemma 3: there K_other(D) ≤ P(A_o) by Lemma 2 alone, since P(Z) = P(Y_e) = P(Y_o) = 0.

For a decoration D on Z_L with 3 | L that has an element ≢ 0 (mod 3), the type of D mod 3^a (3^a ∥ L) is given by the
numbers n_1, n_2 of D itself. If 3 | L and all elements are ≡ 0 (mod 3), D/3 on Z_(L/3) has the same V_ε for every
signing (the argument of the first text's §6b, with t = 3); repeat. So every decoration is, after this division, of exactly one of the shapes of
Theorem 2.

## 5. Shape (S11): one element in each of the classes 1, 2 modulo 3

*Proof of Lemma T.* Let d | L and ζ of order d. (i) 3 ∤ d: then d | L′ and Q_ε(ζ) is the value of D° at d. (ii) 3 ∥ d,
d = 3e: Lemma S of the second text with p = 3, i = 1: with η of order e and Q_x = Σ_(b ≡ x (3)) ε_b η^b, v_d exists and
equals v iff Q_1 = Q_2 = Q_0 + v. Here Q_1 = ε_1 η^(b_1), Q_2 = ε_2 η^(b_2). They are equal iff η^(b_1 − b_2) = ε_1 ε_2;
η has odd order, so no power of it is −1: this holds iff ε_1 = ε_2 and e | b_1 − b_2, that is e | L″. Then the
condition is Σ_(b ∈ D_0) ε_b η^b − ε_1 η^(b_1) = −v: the value of D* at e for the signing ε* exists and is v. Every e | L″
occurs (3e | L). (iii) 9 | d, 3^i ∥ d: Lemma S with p = 3 and i ≥ 2 asks, for the class c of b_1 modulo 3^(i−1), that the
three Q_x with x ≡ c (mod 3^(i−1)) be equal (none of them is the residue 0, since c ≢ 0 mod 3); b_1 is the only element
of D that is ≡ 1 (mod 3), so one of them is ε_1 η^(b_1) ≠ 0 and the other two are 0: no value. This proves the
displayed identity. A value v ≢ r of V_ε(D) is in V_ε(D°), where it is of the other parity (D° has r elements), or in
V_(ε*)(D*), where it is ≡ r − 1, the parity of the size of D*. Given ε_1 = ε_2 (probability 1/2), ε* is a uniform
signing of D*. ∎

(Step (iii) uses only that the class 1 modulo 3 holds exactly one element: **if one of the classes 1, 2 modulo 3
holds exactly one element of D, no divisor d with 9 | d has a value.** This is used in shape (S1n).)

*Proof of Lemma X.* Let ζ be of order e. By the parity fact, a value v_e of a decoration with unsigned mask Q_1 is
≡ Q_1(ζ) modulo 2ℤ[ζ] (ε_b ≡ 1, and −v ≡ v). Modulo e, D° is D* with one more element at b_2 ≡ b_1 (e | L″). So
v_e(D°) − v_e(D*) ≡ ζ^(b_1) modulo 2ℤ[ζ]: the root of unity ω = ζ^(b_1) is congruent to an integer m modulo 2ℤ[ζ]. If
ω ≠ 1, its order n > 1 is odd, and the norm of ω − m from ℚ(ω) is the product of ω′ − m over the primitive n-th roots
ω′, that is Φ_n(m) (φ(n) is even), which is odd: Φ_n(m) ≡ Φ_n(0) = 1 or ≡ Φ_n(1) (mod 2), and Φ_n(1) is 1 or a prime
dividing n. But (ω − m)/2 would be an algebraic integer of ℚ(ζ), and its norm from ℚ(ζ) is a power of Φ_n(m) divided
by 2^φ(e), not an integer. So ω = 1, that is e | b_1, and v_e(D°) ≡ v_e(D*) + 1 (mod 2) (2ℤ[ζ] ∩ ℤ = 2ℤ). ∎

**Proposition S (the bound in shape (S11)).** In the setting of Lemma T,
K_other(D) ≤ 1/2 + Σ_(p ≥ 5) (f_p + h_p) + C_0 − corr_S, with h_p := (1/2)·4^(−(p−2))/(2^(p−1) − 1) and
corr_S := (1/2)·Σ over the pairs of primes 5 ≤ p < q of f_p·f_q.

*Proof.* Put B° = D° with 0 and B* = D* with 0. For e | L′, e > 1, let A_e = P(v_e(D°) new at e, of the other parity),
and for e | L″, e > 1, let B_e = P(v_e(D*) new at e, of the parity of r − 1); B_e = 0 for e ∤ L″. By Lemma T, by (1.1)
for D° and by the first text's accounting for D*,

 K_other(D) ≤ Σ_(p | L′) O_p + Σ_(e composite) A_e + 1/2 + (1/2)·Σ_(e > 1) B_e,

where O_p = K_other(D° mod p^b) is the expected number of values of the other parity of D° that are met at powers of
p, and "composite" means two primes or more. Three facts. (α) A_e·B_e = 0 for every e (Lemma X). (β) For e | L″ the
multisets B° and B* occupy the same classes modulo e (B° is B* with b_2, and b_2 ≡ b_1 modulo L″): so e is fully live
for both or for neither, with the same cells, the same k(e) and the same pattern; in particular a level i of a prime
p with p^i | L″ is live for both or for neither, with the same rank. (γ) O_p ≤ f_p (Lemma Q), and O_p ≤ Σ_i A_(p^i) (a
value met at powers of p is new at the least of them).

*A prime p ≥ 5.* Let i_1 be the first live level of p for B°. A positive A_(p^i) or B_(p^i) makes p^i fully live (for
B°, by (β)), of rank j say, with at least 1 + (j − 1)(p − 1) cells, and then A_(p^i) ≤ 2^(−(j−1)(p−1))·f_p (Lemma C) and
B_(p^i) ≤ 2^(−(j−1)(p−1))·4^(−(p−2)) (Lemma E° for D*); different levels have different ranks. If A_(p^(i_1)) > 0, then
B_(p^(i_1)) = 0 by (α), so Σ_i B_(p^i) ≤ 4^(−(p−2))·Σ_(j ≥ 2) 2^(−(j−1)(p−1)) = 4^(−(p−2))/(2^(p−1) − 1), and with O_p ≤ f_p:
O_p + (1/2)·Σ_i B_(p^i) ≤ f_p + h_p. If A_(p^(i_1)) = 0 (or p has no live level), then O_p ≤ Σ_(j ≥ 2) 2^(−(j−1)(p−1))·f_p
= f_p/(2^(p−1) − 1) and (1/2)·Σ_i B_(p^i) ≤ (1/2)·4^(−(p−2))·2^(p−1)/(2^(p−1) − 1) = f_p/(2^(p−1) − 1): together at most
2·f_p/15 < f_p.

*A composite e.* By (α), A_e + B_e/2 ≤ max(A_e, B_e/2). By Lemma C (for D° and for D*, with the same k(e) by (β)) both
A_e and B_e are at most 2^(−(k(e)−1))·∏_(p | e) f_p ≤ ω(e*), e* the pattern of e for B°; the e with a positive term are
fully live for B°, with different patterns, none containing 3. If e has exactly two primes p, q, then moreover
A_e ≤ 2^(−(max(k(e), 2) − 1))·f_p f_q by Corollary Y, and B_e/2 is at most that too; so a pattern p·q with both ranks 1
(G = 1) carries at most half of its ω. The sum over the composite e is at most C_0 − corr_S. ∎

*Earlier forms, kept for comparison.* Lemma T with (1.3) for D° and the first text's Theorem 2 (0) for D*
(K_same < 1.014671 when 3 does not divide the modulus) gives K_other(D) < 0.163462 + 0.507336 = 0.670797 without
Lemmas X and Y. With Lemma X and without Lemma Y the bound is 1/2 + A_5 + H + C_0 < 0.663990 (H = Σ h_p).

## 6. The other shapes, and the proof of Theorems 1 and 2

(N): (1.3). (S11): Proposition S. (OO), (M2), (E0), (EE): (1.3) with b_3 from the table of §4 for D mod 3^a.

(S1n): one of the classes 1, 2 modulo 3 holds one element, the other an odd number, at least 3; b_3 = 3/8. By the
remark after Lemma T no d with 9 | d has a value. So a d with two primes or more and a positive term in (1.1) has
3 ∤ d (its pattern is without 3; these add up to at most C_0) or 3 ∥ d. In the second case the level 1 of 3 is live
for B (the classes 0, 1, 2 are occupied), so 3 has rank 1 in d*: d* = 3·π with π a pattern on the primes ≥ 5 (a
prime power pattern is allowed), G(d*) = G(π), and ω(d*) = ω(π)/2. These add up to at most S_0/2. So
K_other(D) ≤ 3/8 + A_5 + C_0 + S_0/2. ((1.3) alone gives 0.663508 here, which is above the bound of (S11).)

(M0): one of the classes 1, 2 modulo 3 is empty, the other holds an odd number of elements. (1.3) with b_3 = 7/18 gives
0.677397, which is too much; but here every pattern that contains 3 and has G = 1 can be given half its weight. Let
d | L have two primes or more, 3 | d. If 3 ∥ d, then v_d is never new at d (Corollary S1 of the second text: a class
x ≢ 0 modulo 3 is empty). If 9 | d, then 3 divides d/rad(d), and the classes of 0 and of an element ≢ 0 (mod 3) are two
cells of d: k(d) ≥ 2, so by (1.2) the term of d is at most (1/2)·∏_(p | d) f_p. The patterns with 3, at least one other
prime, and G = 1 are 3·S, S a nonempty set of primes ≥ 5 (all ranks 1), with ω = (1/2)·∏_(p ∈ S) f_p; halving them
lowers C_all by corr_M0 := (1/4)·(∏_(p ≥ 5)(1 + f_p) − 1). So K_other(D) ≤ 7/18 + A_5 + C_all − corr_M0.

With the numbers of §7 these are the bounds of Theorem 2, and the largest is that of (S11). Theorem 1: K_odd is the
supremum of K_other, and Theorem L (`../limit/limits.md`): β(m)/c_m → K_odd along odd m, c_m·√m → √(2/π). ∎

*How much room the shapes that use the third text's Theorem 1 have.* (OO) is 0.005279 below 0.661843; its b_3 is
c_6 + K_other(D′)·(1/9), so any bound K_other ≤ 1/2 + 0.0475 on powers of 3 would do. (M0) is 0.025204 below; its b_3
is less than K_same(D′)/3, so any bound K_same ≤ 7/6 + 0.0756 = 1.24227 on powers of 3 would do (the bound 1.248953
for all moduli would not: in K_same its excess over 1.24227 is 0.0067, and 0.0022 is the excess in the bound of (M0);
the 1.248953 comes from the brief, not from a text in the list of "What is used"). (M2), (E0), (EE) are far below. Corollary Y would lower C_all in these
shapes as well (the patterns 15, 21, 33, … at half weight); I did not use it there, since they are not the largest.

## 7. The numbers (`sums.py`, `sums.out`; exact fractions, decimals rounded against me)

For a set Q of odd primes, the patterns on Q with G ≤ g have Σ ∏ f_p = F_Q(g) := ∏_(p ∈ Q)(1 + J(p, g)·f_p) − 1,
J(p, g) = 1 + ⌊(g − 1)/(p − 1)⌋ the number of ranks with 1 + (j − 1)(p − 1) ≤ g (this is the night text's product
formula, in G instead of N). G is odd. So the sum of ω over the patterns on Q is
Σ over odd g of 2^(−(g−1))·(F_Q(g) − F_Q(g − 2)) = Σ over odd g ≥ 1 of (3/4)·2^(−(g−1))·F_Q(g) (summation by parts;
F_Q(g)·2^(−g) → 0 by the next line). Two truncations, both upward: (i) g > 301: F(g + 2) + 1 ≤ (F(g) + 1)·∏_p (1 + f_p)
< (7/4)·(F(g) + 1) (J grows by at most 1 when g grows by 2; ∏_p (1 + f_p) ≤ (3/2)(9/8)(33/32)·exp(2^(−9)·4/3) < 1.7495),
so the terms beyond g = 301 add at most (3/4)·2^(−300)·(F(301) + 1)·(7/9) < 10^(−87); (ii) the primes above 199:
J(p, g) ≤ g and Σ over odd n ≥ 201 of 2^(−(n−2)) = (4/3)·2^(−199), so F + 1 grows by a factor of at most
1 + (8/3)·g·2^(−199). The program differs from the first text's `sums3.py` and the night text's `bound.py` in that it
lists no patterns, does not use N(d*) and does not use the night text's tail (5.5·10^(−5)); its tail is its own and
is below 10^(−50). Checks: a plain list of the 1,161,215 patterns with primes ≤ 31 and G ≤ 25 gives 0.964005644 and
0.172292772 (without 3), the product formula with the same limits gives the same; the brief's `rough_sum.py` has
0.964; the first text has 0.129778 for the patterns with two primes or more (its §6a), and its sum for K_same
without the prime 3, which it gives as 0.014671 with the night text's tail, comes out as 0.014612145 here.

| quantity | value (upper bound unless said) |
|---|---|
| all patterns | 0.964005672 (lower bound from G ≤ 61: 0.964005671) |
| not powers of 3 (minus 2/3 exactly) | 0.297339006 |
| S_0: patterns without 3 | 0.172292773 |
| A_5 = Σ_(p ≥ 5) f_p | 0.158730040 |
| C_all: two primes or more | 0.129777572 |
| C_0: two primes or more, without 3 | 0.004731339 |
| H = Σ_(p ≥ 5) h_p | 0.000528586 |
| corr_S (lower bound) | 0.002147402 |
| corr_M0 (lower bound) | 0.040758674 |

(The prime powers, subtracted exactly: Σ_j ω(p^j) = f_p/(1 − 2^(−(p−1))), 2/3 for p = 3.) The shapes:
(N) A_5 + C_0 < 0.163462; (S11) 1/2 + A_5 + H + C_0 − corr_S < **0.661843** (0.661842562 to nine places);
(S1n) 3/8 + A_5 + C_0 + S_0/2 < 0.624608; (OO) 53/144 + A_5 + C_all < 0.656564; (M0) 7/18 + A_5 + C_all − corr_M0 <
0.636638; (M2) 7/36 + A_5 + C_all < 0.482953; (E0) 1/4 + A_5 + C_all < 0.538508; (EE) 1/8 + A_5 + C_all < 0.413508.
√(2/π) < 0.797884561, and 0.797884561·0.661842562 < 0.528074.

Where the 0.661843 comes from: 1/2 (the value at 3, with probability 1/2) + 0.158730 (the primes ≥ 5, each at f_p) +
0.000529 (H) + 0.002584 (C_0 − corr_S: the patterns p·q at half weight, 0.002147, and the other composite patterns
without 3, 0.000437). Proposition B's family has 1/2 + 0.158730 + 0.002157; the bound is 0.00096 above it.

## 8. From below (the brief's point 4)

**Proposition B.** For a finite set 𝒫 of odd primes let D be the decoration on Z_L, L = ∏ 𝒫, with one element in each
nonzero class modulo each p ∈ 𝒫 and ≡ 0 modulo the other primes (the elements (L/p)·t, t = 1, …, p − 1): the product,
in the sense of the second text's Proposition P, of the "singles" D_p = {1, …, p − 1} on Z_p. For D_p, v_p exists iff
the p − 1 signs are equal, to e_p say, and then v_p = v_1 + p·e_p (the second text's one-prime lemma): V(D_p) is {v_1}
or, with probability f_p, {v_1, v_1 + p·e_p}, e_p = ±1 with equal probability. By Proposition P,
V_ε(D) = v_1 + { Σ_(p ∈ S) e_p·p : S ⊆ F }, F the set of the primes that "fire" (independently, with probabilities f_p).
r = Σ(p − 1) is even, so a value has the other parity iff #S is odd. `below.py` runs over all F and all sign vectors
and counts the distinct sums over the odd subsets, in exact fractions (`below.out`):

| primes | elements | K_other | expected number of coincidences, both parities counted (the loss in K_other is half of it, 3.4·10^(−8)) |
|---|---|---|---|
| 3, 5, 7 | 12 | 337/512 = 0.6582031 | 0 |
| 3, …, 11 | 22 | 86549/131072 = 0.6603164673 | 0 |
| 3, …, 13 | 34 | 354788671/536870912 = 0.6608453970 | 6.7·10^(−8) |
| 3, …, 17 | 50 | 0.6608784670 | 6.7·10^(−8) |
| 3, …, 23 | 90 | 0.6608872509 | 6.8·10^(−8) |
| 3, …, 31 | 148 | 0.6608872609 | 6.8·10^(−8) |

(The first coincidences come with 13: for instance 13 = −3 + 5 + 11.) So **K_odd ≥ 0.6608872609 > 0.660887**, and the
brief's 86549/131072 is not the supremum over squarefree moduli: the prime 13 adds 0.00053. The first two rows are
the known values; the first is confirmed by listing all signings (it is the largest K_other met in my runs of §9), and the
second has since been counted by listing signings by both referees (§9: all 2^22 by referee A, half of them and a
symmetry by referee B); the others
rest on Proposition P and were not computed by listing signings. The values grow with every prime added in this
table; the limit of the family is about 0.66088726 (not proved: the digits computed).

The other questions of point 4. *A prime power does not do better*: K_other ≤ 1/2 on powers of 3 (third text) and
≤ 2^(−(p−2)) ≤ 1/8 on powers of p ≥ 5 (Lemma Q). *Squarefree moduli*: Theorem 1 holds for them (0.661843, where the
second text has 0.74685), and the family above is squarefree, so the supremum over squarefree moduli lies in the same
interval. *Products*: the family is a product; whether another product, or anything else, does better I do not know.
By Lemma T, in shape (S11) one has K_other(D) ≤ K_other(D°) + K_same(D*)/2 on moduli prime to 3 (with equality for
every decoration of shape (S11) in my runs of §9, and for the family above up to the prime 11; from 13 on it is
strict by 3·10^(−8), `below_check.out`. The equality is true of my runs only. Referee A: the inequality is strict
already at 15 elements on Z_105: D = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72] has
K_other(D) = 8195/16384 < 8196/16384 (`kone.py` gives the same), and there are, in its words, "Nine such cases among
4,756 decorations of two shaped runs" of its own; I recomputed the example, `after_referees.out`), so the question there is how large "other" + "same"/2 can be for two decorations that
differ by one element. No search was made beyond the random and shaped decorations of §9, where nothing above
337/512 was met (they have at most 13 elements, nine of them 14 to 18; the family needs 22 to pass 0.66).

## 9. Tests (programs of mine, from the definitions; exact; all signings of each decoration)

`kodd_lib.py`: Q_ε(ζ_d) as the remainder of the signed mask modulo Φ_d (small integers carried exactly in floating
point), all 2^r signings; nothing is imported from other folders. Its self-check (`kodd_lib.out`) reproduces
(K_same, K_other) = (1, 1/2) for {1, 2} on Z_3, 145/128 for the fours on Z_3, (17/16, 5/8) for {3, 5, 6, 9, 10, 12} on
Z_15, (277/256, 337/512) for the twelve elements on Z_105, and K_other = 1/32 for {1, 2, 3, 7, 9, 11} on Z_15.

`test_kodd.py` checks, for every decoration that it is given: [TH] K_other ≤ the bound of its shape (Theorem 2, with
the numbers of §7), which is ≤ 0.661843; [DIV] the division by 3 changes neither K_same nor K_other; [P3]
K_other(D mod 3^a) ≤ b_3 of its type (§4); [Q] K_other(D mod p^b) ≤ f_p for p ≥ 5 (Lemma Q); [C] Lemma C as it is
used, at every d > 1; [Y] Corollary Y at every d with exactly two primes; [ACC] the accounting (1.1) with the true
terms; [E3] no new value at d with 3 ∥ d when a class 1 or 2 modulo 3 is empty, and no value at d with 9 | d when such
a class holds one element; and in shape (S11): Lemma T's identity signing by signing (as an equality of the numbers
of values of the other parity), its inequality, Lemma X (the types agree and e | b_1 whenever both D° and D* have a
value at e; A_e·B_e = 0), the bound f_p + h_p for the part of each prime, the bound for each composite term (with
Corollary Y for two primes), and the accounting of Proposition S with the true terms.

The runs (`run_tests.sh`; totals by `counts.py` in `counts.out`). **No failure in any run.**
- *exh* (`test_exh.out`): every multiset (0 allowed) of 1 to 10 elements on Z_3, 1 to 9 on Z_5, 1 to 7 on Z_7 and Z_9,
  1 to 5 on Z_15, 1 to 4 on Z_25, Z_21, Z_27, 1 to 3 on Z_35, Z_45, Z_75, 1 to 2 on Z_105: 207,997 decorations.
- *exh2* (`test_exh2.out`): every multiset of 6 elements on Z_15, of 8 on Z_9, of 4 on Z_45, of 5 on Z_21 and on Z_25, of 3 on
  Z_63 (461,775 decorations), and the first 24,000 of the 419,220 multisets of 3 elements on Z_135, where the clock
  stopped it: 485,775 decorations. (A first run of this list was stopped by hand inside Z_135 before it printed a
  summary; see the note in `run_tests.sh`.)
- *rand* (`test_rand.out`, `test_rand2.out`; seeds 11, 21; 230 s each): 91,611 and 87,793 decorations of 2 to 13
  elements (fewer on the large moduli) on Z_9, 15, 21, 25, 27, 35, 45, 63, 75, 105, 135, 165, 175, 225, 315, 405, 495,
  1155: uniform residues, nonzero residues, few residues with repetition.
- *shaped* (`test_shaped.out`, `test_shaped2.out`; seeds 12, 22; 230 s each): 47,274 and 45,857 decorations on the
  same moduli: one element in each nonzero class of some primes, with extras; shape (S11) with random multiples of 3
  or with singles of the other primes among the multiples of 3 (b_1 ≡ b_2 modulo the part prime to 3 in most); chains
  of pairs; products of random decorations on the prime powers; first layers of 3 with the sizes (1, 1), (1, 3),
  (3, 3), (3, 0), (5, 0), (2, 1), (2, 3), (2, 2), (4, 0), (1, 5), (3, 5); odd top classes for a prime p ≥ 5.
- *big* (`test_big.py`, `test_big.out`): nine decorations of shape (S11) with 14 to 18 elements, one of them with
  values of D* at 5 and at 25 (rank 2).
- *q20* (`test_q20.py`, `test_q20.out`; not in the totals): Lemma Q's Case 1 with P(J ≠ ∅) > 0 on its smallest
  example for p = 5, the twenty residues prime to 5 on Z_25, all 2^20 signings: K_other = 5313/262144 = 0.0203 ≤ 1/8,
  and P(v_25 exists) = 1/65536.
- *The brief's program*: `kone.py` gives the same K_same and K_other as `kodd_lib.py` for five decorations of 6 to
  15 elements on Z_15, Z_45, Z_75, Z_105 (`crosscheck-kone.out`).
- Totals of the runs exh, exh2, rand, shaped and big: **966,316 decorations** (of shape (S11): 109,430; (S1n): 62,500; (OO): 16,856; (M0): 168,828; (N):
  212,328; (M2): 200,308; (E0): 133,701; (EE): 62,365). [C]: 4,205,183 pairs of a decoration and a divisor, a new value in 310,134,
  equality in 139,933. [Q]: 1,005,688 prime parts for p ≥ 5, equality in 20,221. [P3]: 753,988, equality in 166,899. [Y] inside
  decorations: 1,471,330 pairs, a new value of the other parity in 354, equality in 26. Lemma X: 8,760 pairs
  (decoration, e) at which both D° and D* have a value. Parts of a prime in shape (S11): 113,146, none above f_p (so the
  term h_p was never needed by a decoration that was met; as far as I can see a decoration that needs it has more
  than twenty elements).
  Lemma T's inequality held with equality in all 109,430 decorations of shape (S11).
- *Y* (`test_Y.out`; 200 s): Lemma Y itself on Z_15, Z_21, Z_33, Z_35: 275,732 decorations of at most 14 elements
  (random occupancy of the p × q grid; a row and a column; two blocks; few residues): a positive share in 11,336,
  equality in 1,492; largest shares 1/32, 1/128, 1/2048 on Z_15, Z_21, Z_33 (the bound) and 1/2048 on Z_35 (bound
  1/512).
- *U* (`test_U.out`; 120 s): Lemma U for 113,177 multisets: the 50,900 multisets containing 0 of at most 8 elements
  on Z_9, 5 on Z_27, 9 on Z_5, 4 on Z_25, 8 on Z_7, then random ones on Z_27, 81, 243, 25, 125, 49. Largest
  probabilities 1/4, 1/16, 1/64 for p = 3, 5, 7, against 1/3, 1/15, 1/63.
- The two earlier forms of the program (fewer checks, weaker bounds for (S11) and (S1n)) ran on 207,997 + 71,055 +
  39,149 and on 207,997 + 80,628 + 42,320 decorations (`first-form-test_*.out`, `second-form-test_*.out`): no failure.

**The largest K_other found.** In my runs, by listing signings: 337/512 = 0.658203, the twelve elements on Z_105
(shape (S11); known). Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing
signings, each with a program of its own (referee A all 2^22, by its report; referee B the 2^21 signings with the
first sign +, the other half following from the symmetry ε ↦ −ε, which maps V_ε to −V_ε and keeps both parities; all
of referee B's counts are made so, where its first report says "every signing"): K_other = 86549/131072 = 0.660316, K_same = 283985/262144
(referee A: `referee-A/fam1155.py`, `out_fam1155.txt`; referee B: its report, section 2, item 5, and section 4).
That is now the largest value counted by listing signings; the count is theirs, not mine. By Proposition P (not by
listing signings): 0.6608872609 (§8). By shape, with whose count each number is:

| shape | bound | largest in my runs (`counts.out`) | largest in referee A's runs (its section 4) | largest in referee B's runs (its section 4) |
|---|---|---|---|---|
| (N) | 0.163462 | 5/32 | 5/32 | 20737/131072 = 0.158211 (Z_385, 20 elements: one in each nonzero class mod 5, 7, 11) |
| (S11) | 0.661843 | 337/512 | 337/512 in its runs by shape; 86549/131072 on Z_1155 | 86549/131072 = 0.660316 (Z_1155, the 22-element family) |
| (S1n) | 0.624608 | 1/2 | 1/2 | 4381/8192 = 0.534790 (Z_1155, 24 elements) |
| (OO) | 0.656564 | 7/16 | 59/128 = 0.4609 (Z_315, [95, 283, 250, 195, 209, 55, 116, 237], 8 elements) | 1997/4096 = 0.487549 (Z_1575, 16 elements) |
| (M0) | 0.636638 | 3/8 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 23 elements) |
| (M2) | 0.482953 | 1/4 | 1/4 | 18561/65536 = 0.283218 (Z_3465, 21 elements) |
| (E0) | 0.538508 | 13/32 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 24 elements) |
| (EE) | 0.413508 | 1/4 | 1/4 | 617/2048 = 0.301270 (Z_945, 16 elements) |

The referees' numbers are copied from their reports, where the decorations are named or, for referee B's values in
(M2), (E0) and (EE), pointed to in its files `referee-B/products.out` and `referee-B/extra.out`. Of them I recomputed with my
library the two values in shape (OO) and, by Proposition P and not by listing, referee B's value in shape (N)
(`after_referees.py`, `after_referees.out`); the others I have not rerun. In referee B's words: "Nothing is near a
bound except (S11) and (N)."

**Not tested by enumeration.** Decorations of more than 18 elements (but for the one of *q20*), hence: Lemma Q's
Case 1 with P(J ≠ ∅) > 0 beyond that one decoration; the term h_p of Proposition S (the inequality for the part of a prime was checked, but never with a value above f_p);
the theorem itself near its constant (the largest value listed is 0.658203 in my runs and 0.660316 in the referees',
and the constant is 0.661843; nearer to it the theorem is tested through its lemmas only). Lemma Y for p, q ≥ 5 beyond Z_35, and with equality only for
3 | pq. Lemma Q for p ≥ 11 beyond the decorations on Z_165, Z_495, Z_1155 of the random runs. The tail and the
truncation of the sums (§7; four lines of arithmetic).

## 10. What it gives, what is not proved, and what I am least sure of

**What it gives.** By Theorem L, β(m)·√m tends along odd m to √(2/π)·K_odd, and 0.52731 < √(2/π)·K_odd < 0.528074
(before: between √(2/π)·86549/131072 = 0.52685… and √(2/π)·1.0131 < 0.8084). For comparison, along even m the limit is
√(2/π)·K_even with 1.17736 < K_even ≤ 1.248953.

**Not proved.** (1) The value of K_odd; the interval left is (0.660887, 0.661843). The 0.00096 of room is: H = 0.00053
(values of the parity of r − 1 that D* may have at deeper levels of 5, 7, …; Proposition B's family has none), and
0.00043 in the composite patterns without 3 other than p·q (0.000437 in the bound; the family has about 0.00001
there, its triples of primes). At the patterns p·q the bound, 0.002147, is what the family has (the values of D* at
the products of two primes, each with probability f_p·f_q, halved). (2) Whether shape (S11) is the worst shape: it
has the largest bound, and the largest value found; the bound of (OO) is only 0.0053 below, with a b_3 = 53/144 that I believe far from attained together with the
composite terms (the largest K_other met in shape (OO) is 7/16 in my runs, 59/128 = 0.4609 in referee A's and
1997/4096 = 0.487549 in referee B's; in referee A's words, "Still far below 0.656564"). (3) Nothing here is in Lean, and no person has
read it.

**Least sure, in this order; a referee should attack in this order.**
1. *Proposition S* (§5), the joint accounting for D° and D*: fact (β) (that B° and B* have the same cells, ranks and
   patterns at the divisors of L″), the two cases for a prime, and the use of the first text's Lemma E° for D* with
   the rank counted in B°. It is the newest part and the constant is its bound. The tests check its pieces on every
   decoration of shape (S11) that was met (§9), but those have at most 18 elements, and only one of them (the first of
   `test_big.out`) has a value of D* at a level of rank 2.
2. *Lemma X*: the congruence modulo 2ℤ[ζ] and the norm argument. Tested only through its consequences (the types
   agree; A_e·B_e = 0) at the 8,760 pairs (decoration, e) of the runs where both decorations have a value.
3. *Lemma Y*: the cases of equality (Y2) and the three sub-cases of (Y5). It rests on Steps 1 and 2 of the second
   text's proof of Lemma C2, which I read but did not check line by line. Tested directly on Z_15, Z_21, Z_33, Z_35
   (equality met for 15, 21, 33; for 35 the largest share met is 1/2048 against 1/512).
4. *Lemma Q*, Case 1 with all n_t ≥ p (a decoration with P(J ≠ ∅) > 0 in that case needs at least p(p − 1) = 20
   elements for p = 5; one such was listed, `test_q20.out`), and Lemma U (tested directly).
5. *The quoted statements whose proofs I did not read*: (T5), (T6) of the night texts (cells of a fully live d;
   patterns are one to one); the third text's Theorem 1, on which the shapes (OO), (M0), (M2), (E0), (EE) stand, and
   through it the number 309/8192 of `../quarter/one/result.md`.
6. *The sums*: the program is short, and its total agrees with a plain list of patterns and with the first text's
   numbers; the corrections corr_S and corr_M0 are subtracted as lower bounds.
The proofs were written fast; I found and corrected one wrong display of my own while rereading ((Y3), an offset of
one that did not touch the conclusion), and one wrong number from mental arithmetic (I first expected the limit of
Proposition B's family at 0.66104; the program gives 0.660887). There may be more of the first kind.

## 11. Files (all in this folder)

`sums.py`, `sums.out` (the numbers of §7; `bounds.json` is written by it and read by the tests);
`sums.first-form.out`, `sums.second-form.out` (the same before Lemma X and before Lemma Y); `kodd_lib.py` (values of a
decoration from the definitions); `test_kodd.py`, `test_big.py`, `run_tests.sh`, `counts.py`, the outputs `test_*.out`,
`kodd_lib.out` and `counts.out` (§9; `test_exh2.killed-before-its-summary.out` is the partial output of the run that
was stopped by hand); `first-form-test_*.out`, `second-form-test_*.out` (the runs of the two earlier forms of the
program, with fewer checks and weaker bounds; no failure in them either); `below.py`, `below.out`, `below_check.py`,
`below_check.out` (§8); `test_q20.py`, `test_q20.out`, `crosscheck-kone.out` (§9); `reader-report.txt`,
`reader/` (its three programs) and `result.as-read-by-the-reader.md` (§12); `rough_sum.py` and `brief-kodd.md` are the
brief's (the files whose names begin with `expect` are not mine and I did not open them). Nothing outside this folder was changed;
nothing is left running.

## 12. After the reader's report

A fresh instance, briefed by me as a referee with twelve minutes, read the text as it stood at 13:30 UTC
(`result.as-read-by-the-reader.md`); its report is `reader-report.txt`, word for word. By its report it read §5, §3,
§2 and §6 in full, in that order, "every line redone by hand" for §5, and found "No gap, wrong step or counterexample
… in any of the four items"; it compared the quoted statements with the three texts ("All are there as quoted and
apply as used", with two notes on citations); it recomputed all of §7 in exact fractions with a program of its own
that uses the same product formula ("it confirms the arithmetic and not an independent listing"); and it ran two
tests of its own, not with my library: Lemma T's identity as an equality of sets, no value at 9 | d, and Lemma X, on
36,028 random decorations of shape (S11) of at most 9 elements on Z_15 to Z_525 (Lemma X at 641 pairs), and five
decorations on Z_35 of structure (II) of Lemma Y. I have not rerun its programs.

Changed after it, and not read by it: (1) the citation of the first text's §6b (the argument is made there for
t = 3^(i₁−1); it holds word for word for t = 3); (2) the place of the proof of the second text's Theorem F (its §7);
(3) in the head, where the 0.528074 comes from (it needs the nine-place value; the margin is 4·10^(−8)); (4) two
numbers in the remark at the end of §6 (1.24227 for 1.2422, 0.0022 for 0.0023; neither is used); (5) two tests added
after its reading (*q20* and the comparison with `kone.py`, §9), with the sentences of §9 and §10 that speak of
them; (6) the Status paragraph, §11 and this section. Its remark that the first inequality of (Y3) is an equality I
left as it is.

Not checked by it, in its words: "The proofs of (T5) and (T6), and the proof of Lemma E° beyond one reading. The
proofs inside the three quoted texts in general, including the number 309/8192. Section 8 (Proposition B,
`below.py`), the programs and outputs of §9, `sums.py` itself, and `kodd_lib.py` beyond its first 40 lines (I did not
use it). The sentence in "Whose is what" about the third text's Corollary 2. `types_15.out`. Any decoration needing
the term h_p, or Lemma Q's Case 1 with P(J ≠ ∅) > 0: these I checked by hand only, like the author. Lemma Y by
enumeration for both primes ≥ 5 beyond the five decorations above."

## 13. Three remarks of the referees (theirs; refereed by nobody; NOT part of what is claimed)

Nothing in this section is claimed by this text, and Theorem 1's constant stays 0.661843. Each remark is copied from
its referee's report; what follows "My note" is mine and has been read by nobody.

**Referee A (its section 2, "Offered, not required, and refereed by nobody"): the term H looks removable.**
> **The term H looks removable**, which would give 1/2 + A_5 + C_0 − corr_S < 0.661314 (0.6613139760). Sketch: suppose A_(p^(i_1)) > 0 and some B_(p^i) > 0.
> - If k(p^(i_1)) ≥ 2, Lemma C gives A_(p^(i_1)) ≤ f_p/2.
> - If k = 1, divide by p^(i_1−1). All n_t of D° are odd; the ≥ p − 2 top classes of D* not holding b_2 are flat at a level ≥ 2 with odd sum, so each has ≥ p elements by Lemma U, and A_(p^(i_1)) ≤ (5/16)^(p−2) < f_p/2.
> - Then O_p + ½ΣB ≤ f_p/2 + f_p/(2^(p−1) − 1) + h_p < f_p.
>
> Checked by me on paper only. The tests agree: no prime part above f_p in 771,723.

My note: the number agrees with §7 (0.661842562 − 0.000528586; `after_referees.out`, line (g)). I went through the
sketch once in my head and saw no mistake; that is not a proof written out and not a refereeing. In my runs too no
part of a prime was above f_p (§9).

**Referee A (the same place): Lemma Y's equality.**
> **Lemma Y's equality.** It is attained on every Z_3q I tried (q = 5, 7, 11, 13: q + 1 single elements, `out_yeq.txt`). By the count of (Y2) it seems unattainable for p, q ≥ 5; I did not write that out in full.

My note: my runs met equality on Z_15, Z_21, Z_33 and not on Z_35 (§9), which agrees with the remark and proves
nothing.

**Referee B (its section 2, item 4, "suggested"): squarefree moduli.**
> **§8, "Squarefree moduli" (suggested).** The text undersells its own proof. On a squarefree modulus all ranks are 1 and no h_p occurs, so Proposition S's proof gives 1/2 + ∏_(p≥5)(1 + f_p) − 1 − corr_S < 0.6608872972 (`sqfree.out`).
> - Proposition B's family has 0.6608872609, a gap of 3.6·10^(−8).
> - For the primes up to 5, up to 7 and up to 11 the proof's number equals the family's value exactly (5/8, 337/512, 86549/131072).
> - This rests on Proposition S, which I did not referee.

My note: I recomputed the number as an upper bound, 0.660887297186 (`after_referees.out`, line (f)). It is the bound
of shape (S11) on squarefree moduli; the other shapes are below it by Theorem 2 as it stands (the largest, (OO), is
0.656564). The squarefree case of Proposition S's proof is not written out in this text, and nobody has refereed it.
If it holds, the supremum of K_other over squarefree moduli lies between 0.6608872609 and 0.6608872972.

## 14. Changes after the referees' reports

Two fresh instances refereed the text as it was returned (`result.as-returned.md`; `report-referee-A.md`,
`report-referee-B.md`; their programs are in `referee-A/`, `referee-B/`). Below is every change made after their
reports: the place, the old wording, the new wording, and which referee and item. No statement of a theorem or
lemma, no proof step and no number of a theorem or lemma was changed, except the wording of Theorem 2's statement,
which both referees required. **The referees have not read these changes** (written at 14:39 UTC on 28 November
2026). Referee A read the changes at a second look (the text kept as `result.as-at-second-look.md`) and, by its second
report, passed the text as it then stood: its five required changes are made (the first in referee B's wording),
nothing else of its part was changed, and §13 gives its two remarks correctly and nothing leans on them. This sentence
it has not read as made. Referee B read the changes at a second look and, by its second report, passed the text with
three replacements, all to sentences about its own counting; they are made word for word, and it has not read them as
made. Asked whether Theorem 1 is proved by the text given the statements that it quotes, it answered yes, and said
what its yes rests on: its own line-by-line check of seven shapes, of the sums, and at its second look of Lemma T,
Lemma X and Proposition S; for Lemma Y and Corollary Y, which it did not check, referee A's report.
The new facts that the changes carry in
the referees' wording (the strict example on Z_105, 59/128 and 1997/4096 in shape (OO), 20737/131072 in shape (N) by Proposition P, the loss
by coincidences, the two numbers of §13) I recomputed with my own library: `after_referees.py`, `after_referees.out`
(new files of mine, as are `edit_after_referees.py`, which made the changes and wrote this list from the same
strings, and `result.changes-after-referees.diff`, the difference from the text as returned).

**Required changes that I did not make:** none. I agree with all of them.

**1. Head, the statement of Theorem 2.** Required by referee A, item 1, and referee B, item 1 (the same change; one wording, referee B's).
Old:
```
> changes no V_ε). Then let n_1, n_2 be the numbers of elements ≡ 1, 2 (mod 3). K_other(D) is less than
> (N) 0.163462 if 3 does not divide the modulus;
> (S11) **0.661843** if n_1 = n_2 = 1;
```
New:
```
> changes no V_ε). Then K_other(D) is less than
> (N) 0.163462 if 3 does not divide the modulus;
> otherwise some element is ≢ 0 (mod 3); let n_1, n_2 be the numbers of elements ≡ 1, 2 (mod 3); exactly one of the
> seven cases holds, and K_other(D) is less than
> (S11) **0.661843** if n_1 = n_2 = 1;
```

**2. §8, last paragraph, the parenthesis on Lemma T's inequality.** Required by referee A, item 2.
Old:
```
(with equality for
every decoration of shape (S11) in §9, and for the family above up to the prime 11; from 13 on it is strict by
3·10^(−8), `below_check.out`), so the question there
```
New:
```
(with equality for
every decoration of shape (S11) in my runs of §9, and for the family above up to the prime 11; from 13 on it is
strict by 3·10^(−8), `below_check.out`. The equality is true of my runs only. Referee A: the inequality is strict
already at 15 elements on Z_105: D = [70, 35, 78, 57, 36, 54, 69, 30, 39, 51, 15, 93, 84, 24, 72] has
K_other(D) = 8195/16384 < 8196/16384 (`kone.py` gives the same), and there are, in its words, "Nine such cases among
4,756 decorations of two shaped runs" of its own; I recomputed the example, `after_referees.out`), so the question there
```

**3. §8, the table, heading of the last column.** Required by referee A, item 3.
Old:
```
| primes | elements | K_other | expected number of coincidences |
```
New:
```
| primes | elements | K_other | expected number of coincidences, both parities counted (the loss in K_other is half of it, 3.4·10^(−8)) |
```

**4. Head, "Whose is what", before its last sentence.** Required by referee A, item 5 (credits).
Old:
```
programs and tests. I read the three texts once and searched them for none of these;
```
New:
```
programs and tests. Two credits inside these (referee A's wording): the count N_i ≥ N_(i−1) + p − 1 in Lemma U is, by
the first text's account, the count in the proof of (T5); and the level-1 case of Lemma Q is the second text's
one-prime lemma (ii), cited here only under Proposition B. I read the three texts once and searched them for none of these;
```

**5. §4, the table, row "one odd, the other 0".** Required by referee B, item 2.
Old:
```
| one odd, the other 0 | Y_o only (s_1 ≠ s_2; g odd) | (7/6)·(1/3) = 7/18 |
```
New:
```
| one odd, the other 0 | Y_o only (s_1 ≠ s_2; g odd) | (7/6)·(1/3) = 7/18 (the third text's number, its mixed case) |
```

**6. §4, the paragraph after the table.** Required by referee B, item 2.
Old:
```
(P(A_o) = P(s_1 = s_2) = c_(n_1+n_2) for odd n_1, n_2, as there.) The first two rows use neither
```
New:
```
(P(A_o) = P(s_1 = s_2) = c_(n_1+n_2) for odd n_1, n_2, as there.) Credit (referee B's wording): 7/18 is also the third
text's number (its mixed case), not only 53/144; the rows 3/8, 7/36, 1/4, 1/8 are the author's refinements, using the
inclusion {J ≠ ∅} ⊆ {3 | s_1} ∩ {3 | s_2} that is in that proof. The first two rows use neither
```

**7. Head, "Whose is what", the clause on §4 (the same credit, where the head says "mine").** Required by referee B, item 2.
Old:
```
type of the first layer (§4; read off the third text's proof of its Theorem 1), Lemmas U, Q, T, X, Y's parity step,
```
New:
```
type of the first layer (§4; read off the third text's proof of its Theorem 1: 53/144 and 7/18 are that text's
numbers, the rows 3/8, 7/36, 1/4, 1/8 refinements of mine), Lemmas U, Q, T, X, Y's parity step,
```

**8. §6, last paragraph (the room of (M0)).** Required by referee B, item 3.
Old:
```
(the bound 1.248953
known for all moduli would not, by 0.0022).
```
New:
```
(the bound 1.248953
for all moduli would not: in K_same its excess over 1.24227 is 0.0067, and 0.0022 is the excess in the bound of (M0);
the 1.248953 comes from the brief, not from a text in the list of "What is used").
```

**9. §8, the paragraph after the table (the same fact as in §9).** Required by referee B, item 5 (and referee A's report, section 3).
Old:
```
the first is confirmed by listing all signings (it is the largest K_other met in §9), the others
rest on Proposition P and were not computed by listing signings.
```
New:
```
the first is confirmed by listing all signings (it is the largest K_other met in my runs of §9), and the
second has since been counted by listing all 2^22 signings by both referees (§9); the others
rest on Proposition P and were not computed by listing signings.
```

**10. §9, the paragraph "The largest K_other found".** Required by referee A, item 4, and referee B, item 5.
Old:
```
**The largest K_other found** by listing signings: 337/512 = 0.658203, the twelve elements on Z_105 (shape (S11);
known). By shape: (N) 5/32, (S11) 337/512, (S1n) 1/2, (OO) 7/16, (M0) 3/8, (M2) 1/4, (E0) 13/32, (EE) 1/4 (`counts.out`, with the
decorations). By Proposition P (not by listing signings): 0.6608872609 (§8).
```
New:
```
**The largest K_other found.** In my runs, by listing signings: 337/512 = 0.658203, the twelve elements on Z_105
(shape (S11); known). Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing
all 2^22 signings, each with a program of its own: K_other = 86549/131072 = 0.660316, K_same = 283985/262144
(referee A: `referee-A/fam1155.py`, `out_fam1155.txt`; referee B: its report, section 2, item 5, and section 4).
That is now the largest value counted by listing signings; the count is theirs, not mine. By Proposition P (not by
listing signings): 0.6608872609 (§8). By shape, with whose count each number is:

| shape | bound | largest in my runs (`counts.out`) | largest in referee A's runs (its section 4) | largest in referee B's runs (its section 4) |
|---|---|---|---|---|
| (N) | 0.163462 | 5/32 | 5/32 | 20737/131072 = 0.158211 (Z_385, 20 elements: one in each nonzero class mod 5, 7, 11) |
| (S11) | 0.661843 | 337/512 | 337/512 in its runs by shape; 86549/131072 on Z_1155 | 86549/131072 = 0.660316 (Z_1155, the 22-element family) |
| (S1n) | 0.624608 | 1/2 | 1/2 | 4381/8192 = 0.534790 (Z_1155, 24 elements) |
| (OO) | 0.656564 | 7/16 | 59/128 = 0.4609 (Z_315, [95, 283, 250, 195, 209, 55, 116, 237], 8 elements) | 1997/4096 = 0.487549 (Z_1575, 16 elements) |
| (M0) | 0.636638 | 3/8 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 23 elements) |
| (M2) | 0.482953 | 1/4 | 1/4 | 18561/65536 = 0.283218 (Z_3465, 21 elements) |
| (E0) | 0.538508 | 13/32 | 3/8 | 53643/131072 = 0.409264 (Z_3465, 24 elements) |
| (EE) | 0.413508 | 1/4 | 1/4 | 617/2048 = 0.301270 (Z_945, 16 elements) |

The referees' numbers are copied from their reports, where the decorations are named. Of them I recomputed with my
library the two values in shape (OO) and, by Proposition P and not by listing, referee B's value in shape (N)
(`after_referees.py`, `after_referees.out`); the others I have not rerun. In referee B's words: "Nothing is near a
bound except (S11) and (N)."
```

**11. §9, "Not tested by enumeration", the clause on the theorem near its constant.** Required by referee B, item 5 (the same fact).
Old:
```
the theorem itself near its constant (the largest value listed is 0.658203 and the constant is 0.661843; nearer to
it the theorem is tested through its lemmas only).
```
New:
```
the theorem itself near its constant (the largest value listed is 0.658203 in my runs and 0.660316 in the referees',
and the constant is 0.661843; nearer to it the theorem is tested through its lemmas only).
```

**12. §10, "Not proved", (2).** Required by referee A, item 4 (with referee B's larger value, its section 4).
Old:
```
composite terms (the largest K_other met in shape (OO) is 7/16).
```
New:
```
composite terms (the largest K_other met in shape (OO) is 7/16 in my runs, 59/128 = 0.4609 in referee A's and
1997/4096 = 0.487549 in referee B's; in referee A's words, "Still far below 0.656564").
```

**13. Head, "Status", after the sentences on the reader.** Required by the instruction that came with the reports (the head is to say who refereed what).
Old:
```
and the changes made after it (two citations, three numbers, two tests, this paragraph, §12) it has not read.

```
New:
```
and the changes made after it (two citations, three numbers, two tests, this paragraph, §12) it has not read.
**Then two fresh instances refereed the text** as it stood after that (`result.as-returned.md`), each with a brief
that says "Assume it is wrong" (`brief-referee-A.md`, `brief-referee-B.md`, by the author of the brief). Referee A
had the binding shape and the lemmas it stands on: §1, §2, §3, §5, the shapes (N), (S11), (S1n) of §6, their numbers
in §7, and §8. Its verdict, in its words: "I found no gap, no wrong step and no counterexample in my part."
(`report-referee-A.md`.) Referee B had the powers of 3 and the other five shapes, and an attack on the theorem from
outside: §1, §4, §6, §7. Its verdict, in its words: "I found no gap, no wrong number and no counterexample in my
part. Theorem 2 holds for the seven shapes other than (S11); Theorem 1 then stands or falls with Proposition S,
which is the other referee's." (`report-referee-B.md`.) Referee A required five changes and referee B four (and
suggested a fifth); in their words, "None changes a statement or a constant" (A), "None changes a statement or a
number" (B). They are made and listed in §14, and **the referees have not yet read the changes** (written at
14:39 UTC on 28 November 2026). What each did not read or check is in section 5 of its report.
§13 holds three remarks of theirs that are not part of what is claimed here.

```

**14. New §13** (three remarks of the referees, marked as theirs, unrefereed and not claimed): referee A's
two offered remarks (its section 2, after item 5) and referee B's item 4, each copied from the report, each with a
note of mine. Allowed, not required.

**15. New §14** (this section).

**Where each required item went.** Referee A: item 1 → change 1; item 2 → change 2; item 3 → change 3; item 4 →
changes 10 and 12; item 5 → change 4 (its first two bullets; its last two bullets confirm and ask for nothing).
Referee B: item 1 → change 1; item 2 → changes 5, 6, 7; item 3 → change 8; item 4 (suggested) → §13; item 5 →
changes 9, 10, 11.

**Left as they were, although the referees' runs go beyond mine there** (they speak of my runs and remain true of
them; the referees' counts are in section 4 of each report): the totals of §9, with "Lemma T's inequality held with
equality in all 109,430 decorations of shape (S11)"; the rest of "Not tested by enumeration" in §9 (by referee A's
report it tested Lemma Q's Case 1 with P(J ≠ ∅) > 0 on 10,957 distinct decorations without listing signings, and
built a decoration of 22 elements in which D* has a value at rank 2 of the prime 5 while D° has a value at 5); the
sentence "No search was made …" at the end of §8 (referee B made climbs; "Nothing above the start" from the family, in
its words); the list "Least sure" of §10; §11 (the files of the referees and the copies kept by the author of the
brief are not listed there); §12.

**Changes after the referees' second looks** (made at 14:44 UTC on 28 November 2026). Both referees read the text as
changed above (`result.as-at-second-look.md`); their second reports are `report-referee-A-2.md` ("passed") and
`report-referee-B-2.md` ("passed with three replacements"). The following was changed, word for word as they give
it, and nothing else. The copies of the earlier wording inside this section (in the "New" of changes 9, 10 and 13
above) are left as they were: they are the record of 14:39.

**S1. §9, "The largest K_other found".** From referee B, second look, replacement 1.
Old:
```
Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing all 2^22 signings, each with a program of its own:
```
New:
```
Both referees have since counted the 22 elements of Proposition B's family on Z_1155 by listing signings, each with a program of its own (referee A all 2^22, by its report; referee B the 2^21 signings with the first sign +, the other half following from the symmetry ε ↦ −ε, which maps V_ε to −V_ε and keeps both parities; all of referee B's counts are made so, where its first report says "every signing"):
```

**S2. §8, the paragraph after the table.** From referee B, second look, replacement 2.
Old:
```
and the second has since been counted by listing all 2^22 signings by both referees (§9); the others
```
New:
```
and the second has since been counted by listing signings by both referees (§9: all 2^22 by referee A, half of them and a symmetry by referee B); the others
```

**S3. §9, after the table by shape.** From referee B, second look, replacement 3.
Old:
```
The referees' numbers are copied from their reports, where the decorations are named.
```
New:
```
The referees' numbers are copied from their reports, where the decorations are named or, for referee B's values in (M2), (E0) and (EE), pointed to in its files `referee-B/products.out` and `referee-B/extra.out`.
```

**S4. Head, "Status".** From referee A, second look (its replacement, word for word).
Old:
```
They are made and listed in §14, and **the referees have not yet read the changes** (written at 14:39 UTC on 28 November 2026).
```
New:
```
They are made and listed in §14. Referee A read the changes at a second look (the text kept as `result.as-at-second-look.md`) and, by its second report, passed the text as it then stood: its five required changes are made (the first in referee B's wording), nothing else of its part was changed, and §13 gives its two remarks correctly and nothing leans on them. This sentence it has not read as made.
```

**S5. Head, "Status", beside it.** From the sentence for referee B, as given to me word for word by the author of the brief.
Old:
```
(nothing)
```
New:
```
Referee B read the changes at a second look and, by its second report, passed the text with three replacements, all to sentences about its own counting; they are made word for word, and it has not read them as made. Asked whether Theorem 1 is proved by the text given the statements that it quotes, it answered yes, and said what its yes rests on: its own line-by-line check of seven shapes, of the sums, and at its second look of Lemma T, Lemma X and Proposition S; for Lemma Y and Corollary Y, which it did not check, referee A's report.
```

**S6. §14, its head, after "**The referees have not read these changes** (written at 14:39 UTC on 28 November 2026).".** From referee A, second look ("add the same after"), and the sentence for referee B beside it.
Old:
```
(nothing; the dated sentence stays)
```
New:
```
Referee A read the changes at a second look (the text kept as `result.as-at-second-look.md`) and, by its second report, passed the text as it then stood: its five required changes are made (the first in referee B's wording), nothing else of its part was changed, and §13 gives its two remarks correctly and nothing leans on them. This sentence it has not read as made. Referee B read the changes at a second look and, by its second report, passed the text with three replacements, all to sentences about its own counting; they are made word for word, and it has not read them as made. Asked whether Theorem 1 is proved by the text given the statements that it quotes, it answered yes, and said what its yes rests on: its own line-by-line check of seven shapes, of the sums, and at its second look of Lemma T, Lemma X and Proposition S; for Lemma Y and Corollary Y, which it did not check, referee A's report.
```
