# Road B: the patterns with exactly two primes cost what the squarefree pattern p·q costs (Theorem P); Lemma Y sharpened for p, q ≥ 5 (28 November 2026, a fresh instance; briefs: `../brief-kodd2-COMMON.md`, `../brief-kodd2-b.md`)

**Status.** Found, proved by hand and tested by exact counts by one instance within the time of the brief. **Refereed by one fresh
instance on 28 November 2026**, briefed to assume that the text is wrong (`../report-referee-b.md`; its programs are in
`../referee-b/`). Its verdict, in its words: "I found no gap, no wrong step, no wrong constant and no counterexample. Four small changes are required, to wording, one digit and one credit; none touches a statement, a proof step or a constant." What it did not read or check is in section 5 of its report; in its
words:

> - **Not read:** the third text; the second text beyond its §1, §2 and §5 (Steps 1 to 3 of Lemma C2); the first text beyond "What is claimed" and §1 to §4. In the root text I read only the definitions of live levels, ranks, (T5) and (T6), not their proofs.
> - **In the text** [the referee's "the text" is the earlier text, `../../kodd/result.final.md`, not this one; this text it read whole, the proofs of its §2 line by line]**:** I read "What is claimed", "What is used", §1, §3, §5 and §13. I did not referee Lemma X, Proposition S's prime parts, Lemma Q or Lemma U. (4) and (5) stand on them as the text has them.
> - **Of the author's files:** I read `t_graph.py`, and compared the quoted output lines with the output files (they match). I did not read `kb.py`, `t_pairs.py`, `t_k2.py`, `t_1225.py`, `sums_b.py`, `body.md` or `mk_result.py`.
> - **Not tested:**
>   - decorations of more than 34 elements;
>   - three exponents above 1 at once;
>   - a prime above 13 in Lemma Y⁺, or above 11 in Theorem P;
>   - the conditional statement of (6);
>   - anything in print.

The four changes that it required are made; they are listed, with what I took of its offered points, in the new last
section, §9 "Changes after the referee's report", each with its place, the old wording and the new wording. **The referee read the changes at a second look and passed them with one replacement, which is made word for word; it has not read the text as it stands after that replacement.** §8 holds remarks of the referee that are not part of what is claimed. Read by no
person, not formalised, nothing searched in print (no network). The proofs stand on the text
`../../kodd/result.final.md` ("the text" below) and on the texts it quotes; what is used is listed in §4. Every
number below is copied from the outputs of my programs in this folder (`sums_b.out`, `t_*.out`); the output lines are
quoted word for word in §3.

## 1. What is claimed

Notation of the text: decorations, v_d, "new at d", cells, k(d), fully live, patterns, G; f_p = 2^(−(p−2)); in the setting
of Lemma T and Proposition S: D°, D*, L′, L″, B°, B*, A_e = P(v_e(D°) new at e, ≢ r), B_e = P(v_e(D*) new at e, ≡ r − 1)
(B_e = 0 if e ∤ L″), O_p, h_p. P_n(u) is the probability that n signs add up to u. Throughout, **p ≠ q are primes ≥ 5**.

> **(1) Lemma Y⁺ (two primes ≥ 5, one cell, with the parity).** For a decoration D of r elements on Z_(pq):
> P(v_pq exists, v_pq ≠ v_p, v_pq ≠ v_q, v_pq ≢ r mod 2) ≤ f_p·f_q·2^(−(min(p, q) − 2)) ≤ f_p·f_q/8 = 2^(−(p+q−1)).
> (The text's Lemma Y has f_p·f_q/2 for all odd primes, attained when 3 | pq.) Attained on Z_35: 1/2048 at
> [0, 3, 5, 7, 8, 12, 13, 14, 18, 19, 21, 23, 26] (the decoration of the text's `test_Y.out`; recounted here), and on
> Z_55 (1/32768, §3); on Z_77 the largest share met in my run equals the bound f_p f_q/32. The bound is attained for
> every pair p < q, by the blocks (1, 2), (p − 1, q − 2) with 2p + q − 5 single elements (the referee's remark; the
> count is in 2.1, "Equality", and it is recounted on Z_35, Z_55, Z_65, Z_77, Z_91, Z_143: `t_attained.out`, §3).
> This proves referee A's remark that Lemma Y's equality is unattainable for p, q ≥ 5, with the factor 4 at least.
>
> **(2) Corollary Y⁺ (any decoration, any number of cells).** Let D be a decoration on Z_L (L odd) and d | L with exactly
> the two primes p, q. Then P(v_d new at d, v_d ≢ r) ≤ f_p·f_q/4; and ≤ f_p·f_q/8 if k(d) = 1.
>
> **(3) Lemma J (the pattern p·q pays when a deeper pattern lives).** In the setting of Lemma T, let d_1 | L″ have exactly
> the primes p, q and k(d_1) = 1 (for B*; by fact (β) of Proposition S the same for B°). Let e | L′ have exactly the primes p, q, with v_π(e) ≥ v_π(d_1) for π = p, q and
> v_π(e) > v_π(d_1) for at least one π ∈ {p, q}; and suppose that D° has a value at e for some signing, or that e | L″ and
> D* has a value at e for some signing. Then, for every π ∈ {p, q} with v_π(e) > v_π(d_1), P(v_(d_1)(D*) new at d_1) ≤ max(1/2, (3/4)^(π−3))·f_p·f_q. This is at most (9/16)·f_p·f_q.
> In particular B_(d_1) ≤ (9/16)·f_p·f_q. (Without the hypothesis on e the bound is f_p·f_q, attained.)
>
> **(4) Theorem P (pairs).** In the setting of Lemma T and Proposition S, for every pair of primes 5 ≤ p < q:
>   **Σ over the e | L′ with exactly the primes p and q of (A_e + B_e/2) ≤ f_p·f_q/2.**
> More precisely the sum is at most f_p·f_q/2 if no e of a pattern other than p·q has a positive term, and at most
> (9/32 + h(p, q))·f_p·f_q < 0.3844·f_p·f_q otherwise, where h(p, q) = Σ over the rank vectors (j_p, j_q) ≠ (1, 1) of
> 2^(−(G−1)) ≤ h(5, 7) < 0.1031. So the patterns with exactly two primes in which some prime has rank ≥ 2 carry nothing
> that the pattern p·q at half weight has not paid for: in the text's bound, the 0.000425607 that they add goes.
>
> **(5) Corollary (the constant; given the text).** In shape (S11),
>   K_other(D) ≤ 1/2 + Σ_(p≥5) (f_p + h_p) + (1/2)·Σ_(5≤p<q) f_p f_q + C_3 < **0.661416955**,
> C_3 < 0.0000109272 being the sum of ω over the patterns without 3 with three primes or more. With the text's Theorem 2
> for the other shapes (the largest, (OO), is 0.656564): **K_other(D) < 0.661417 for every decoration D, so
> 0.660887 < K_odd ≤ 0.661417** (the text: 0.661843), and √(2/π)·K_odd < 0.527735.
>
> **(6) What it gives together with Road A (conditional; NOT proved here).** If, in the setting of Proposition S,
> O_p + (1/2)·Σ_i B_(p^i) ≤ f_p for every prime p ≥ 5 (Road A's statement; referee A's sketch), then with (4):
> K_other(D) ≤ 1/2 + A_5 + (1/2)·Σ_(5≤p<q) f_p f_q + C_3 < **0.660888369** in shape (S11), hence K_other(D) < 0.6609 for
> every decoration D: that is **(T1)**. This is 1.0716·10^(−6) above referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13; the
> difference is exactly the patterns with three primes or more in which some prime has rank ≥ 2.
> Another instance (Road A) has returned a text that claims the hypothesis of (6) and more (its Theorem B: every pattern
> with a prime of rank 2 or more is paid for by the prime parts); it is with two referees and NOT yet refereed, I have
> not read it, and nothing here builds on it (by the message of the author of the brief that came with the referee's
> report, 28 November 2026).

**Which step each bears on.** (4) and (5) bear on the term C_0 − corr_S of the accounting (0.002583937 in the text):
it becomes (1/2)·Σ f_p f_q + C_3 < 0.002158330, a gain of 0.000425607, which is all of the "0.00043 in the composite
patterns" but for 1.07·10^(−6). (6) bears on (T1). For (T2) two things are left after (4) and Road A: the patterns with
three primes or more and a rank ≥ 2 (1.07·10^(−6)), and the squarefree patterns with an even number (≥ 4) of primes and
the coincidences (3.6·10^(−8), referee B's remark). (1) and (2) bear on Lemma Y; alone they do not lower the constant,
because the half weight of p·q is used by B_(pq)/2 (attained by Proposition B's family), not by A_(pq).

**Not proved, not done.** (a) Nothing for three primes or more: no "Lemma Y for more than two primes", and no joint
bound for the patterns with three primes or more and a rank ≥ 2. (b) (T2) and (T3). (c) Whether f_p f_q/4 in (2) can be
attained for k(d) = 2 (the largest share met is f_p f_q/16). (d) Road A's statement, used in (6) only.

**In a form that combines.** Proposition S's proof gives K_other(D) ≤ 1/2 + Σ_(p | L′) (O_p + (1/2)Σ_i B_(p^i)) +
Σ_(e composite) (A_e + B_e/2). Theorem P bounds the part of the last sum with exactly two primes, pair by pair, by
f_p f_q/2, with no hypothesis beyond those of Proposition S. It uses nothing about the prime parts, so it adds to any
bound for O_p + (1/2)Σ_i B_(p^i) (Road A) and to any bound for the e with three primes or more.

## 2. Proofs

Three facts about sums of signs, used throughout: (s1) P_n(u) ≤ 1/2 for n ≥ 1; (s2) P_n(u) ≤ 3/8 for n ≥ 2 and u ≠ 0;
(s3) P_n(u) ≤ 1/4 for even n ≥ 2 and u ≠ 0. (s1): the largest value is c_n ≤ 1/2. (s3) is proved in the second text, §6
(quoted by the text). (s2): for even n it is (s3); for odd n ≥ 3 the largest value is c_n ≤ c_3 = 3/8. And for places
c_1, …, c_j carrying disjoint signs: Σ_u ∏_i P_(n_i)(u) ≤ ∏_(i ≠ i_0) max_u P_(n_i)(u) for any i_0 ("one place is summed").

### 2.1 Lemma Y⁺

Notation of the text's §3 (rows s ∈ Z_p, columns t ∈ Z_q, O, the graph Γ of the empty places, components with ρ_i rows
and γ_i columns, m, x, y, n, a_i = ρ_i − 1, b_i = γ_i − 1, Φ, τ, ι, the structures (I) and (II), E_0), and its (Y1) to
(Y5). Put δ := (p − 1)(q − 1) + 3 − Φ ≥ 0.

(a) *δ = 0 for the structures (I) and (II), and δ ≥ min(p, q) − 2 ≥ 3 for every other graph* (with at least two
components containing rows and two containing columns; otherwise E_0 is empty). If n = 0 then Φ = p + q and
δ = (p − 2)(q − 2) ≥ 9. Let n ≥ 1. By the computation in (Y2), Φ = p + q + Σ_i a_i b_i with a := Σa_i = p − x − n ≤ p − 2
and b := Σb_i = q − y − n ≤ q − 2, so δ = (p − 2)(q − 2) − Σ_i a_i b_i and Σ_i a_i b_i ≤ ab. If a ≤ p − 3 then
δ ≥ (p − 2)(q − 2) − (p − 3)(q − 2) = q − 2; if b ≤ q − 3 then δ ≥ p − 2. Otherwise a = p − 2, b = q − 2, that is
n + x = 2 = n + y: either (n, x, y) = (1, 1, 1), which is (II) with δ = 0, or (n, x, y) = (2, 0, 0) and
δ = a_1 b_2 + a_2 b_1 with a_1 + a_2 = p − 2 ≥ 3, b_1 + b_2 = q − 2 ≥ 3. If all four numbers are ≥ 1, then
δ ≥ a_1 + a_2 = p − 2. If a_1 = 0, then δ = (p − 2)·b_1, which is 0 (and then (a_1, b_1) = (0, 0): structure (I)) or
≥ p − 2; likewise if a_2 = 0; if b_1 = 0 or b_2 = 0, δ is 0 (structure (I)) or ≥ q − 2.

(b) *Neither (I) nor (II).* By (Y3), |O| − m + 1 ≥ (p + q − 4) + (1 − τ) + ι + δ ≥ p + q − 1, and by Step 2 of the second
text P(E_0) ≤ 2^(−(|O| − m + 1)) ≤ 2^(−(p+q−4))·2^(−δ) ≤ f_p f_q·2^(−(min(p, q) − 2)).

(c) *Structure (I), any τ, ι.* (Y4): Σ_i (ρ_i − γ_i)λ_i = (p − q)λ_2 is even, so v ≡ r on E_0 by (Y1): the event is empty.

(d) *Structure (II), any τ, ι.* With s_0, t_0, M, u, w as in (Y5): the event needs u ≠ 0, w ≠ 0 and u + w odd ((Y1)). The
q − 1 u-pairs (s_0, t), t ≠ t_0, the p − 1 w-pairs (s, t_0), s ≠ s_0, and the centre (s_0, t_0) are in O except the one that
is (0, 0), if (0, 0) is among them (that is τ = 1); the other pairs of O (there are ι of them, inside M) I bound by 1. So
O holds at least q − 2 ≥ 1 u-pairs and p − 2 ≥ 1 w-pairs, the parities of u and w are fixed by D, and exactly one of
them is even, and it is not 0. Let u be even: every u-pair in O costs at most 1/4 by (s3), every w-pair at most 1/2.
If (0, 0) is the centre, a u-pair or a w-pair, the three computations of (Y5) apply word for word (they use only the
pairs named there) and give P ≤ 2^(−(p−2))·4^(−(q−2)). If (0, 0) is none of them (τ = 0), all the u-pairs and w-pairs
are in O and P ≤ Σ_(u≠0) ∏ over q − 1 u-pairs · Σ_w ∏ over p − 1 w-pairs ≤ 4^(−(q−2))·2^(−(p−2)) again. This is
f_p f_q·2^(−(q−2)). If w is even: f_p f_q·2^(−(p−2)). Both are at most f_p f_q·2^(−(min(p, q) − 2)). ∎

Equality: the decoration named in (1) has the blocks (1, 2), (4, 5) (one row and two columns; four rows and five
columns), δ = 3, τ = 1, ι = 0, twelve single elements whose signs are fixed up to one common sign. In general, for
p < q (the referee's remark; the count is mine): let one row s_1 ≠ 0 and two columns, 0 among them, be one component K_1
and the other p − 1 rows and q − 2 columns the other, K_2 (the pairs inside K_1 and inside K_2 are empty and connect
them), and put one element at every pair whose row and column lie in different components, except (0, 0):
(q − 2) + 2(p − 1) − 1 = 2p + q − 5 elements. On E_0, by Step 2, the sum is u = λ_1 − λ_2 at the q − 2 pairs of the row
s_1 and −u at the others, and u = ±1: the signs are fixed up to one common sign. Conversely each of these two signings
has the additive form (with F(0, 0) = −u, which fixes v), α and β not constant: a new value at pq. By (Y1) it is of the
other parity: Σ_i (ρ_i − γ_i)λ_i = −λ_1 + (p − q + 1)λ_2 ≡ λ_1 − λ_2 = u, odd (p − q is even). So the share is
2·2^(−(2p+q−5)) = f_p f_q·2^(−(p−2)), the bound.

### 2.2 Corollary Y⁺

Let g = rad(d) = pq, d_0 = d/g, k = k(d); places, s^c, κ^c, K_g, common values as in the first text's §1. With
Z_g = Z_p × Z_q, K_g is the set of the a with a(x, y) = α_x + β_y ((1.3) of the first text, used twice; this is Step 1 of
the second text), w_p(a) ≠ 0 iff β is not constant, w_q(a) ≠ 0 iff α is not constant. K_g is invariant under
translations of Z_g (a translation multiplies Σ a_y ω^y by a root of unity).

*k = 1.* As in the proof of Corollary Y: D = d_0·D′ and the event is that of Lemma Y⁺ for D′ mod pq: ≤ f_p f_q/8.

*k ≥ 3.* Lemma C: ≤ 2^(−(k−1)) f_p f_q ≤ f_p f_q/4.

*k = 2.* Cells: the zero cell, with occupied places O_0 ∪ {0} = O_0*, and one more, C_1, with places O_1. By the proof of
Lemma C, P(v_d exists) ≤ 2^(−E), E = rk(O_1) + rk(O_0*) − 1. On the event {v_d new at d} let P_1 (P_0) be the set of
π ∈ {p, q} with w_π(κ^(C_1)) ≠ 0 (w_π(κ^0) ≠ 0); P_1 ∪ P_0 = {p, q} (Lemma N), and by Lemma R
rk(O_1) − 1 ≥ Σ_(π ∈ P_1) (π − 2), rk(O_0*) − 1 ≥ Σ_(π ∈ P_0) (π − 2). So E ≥ p + q − 3. If E ≥ p + q − 2, then
P ≤ 2^(−(p+q−2)) = f_p f_q/4. Let E = p + q − 3. Then both inequalities are equalities and P_1, P_0 are disjoint:
t := rk(O_1) − 1 ∈ {0, p − 2, q − 2, p + q − 4}, and t (which depends on D only) tells which of the four cases holds.
- t = 0: P_1 = ∅, P_0 = {p, q}. O_1 is one place (two different roots of unity of odd order are independent over Q), so
  the event needs s^(C_1) = 0: the number of elements of C_1 is even and this costs at most 1/2. The elements of the zero
  cell are d_0·D_0′ with D_0′ a decoration on Z_(pq) of |D_0′| ≡ r elements, κ^0 ∈ K_g says that v is the value of D_0′ at
  pq, and both common values of κ^0 are not 0: this is the event of Lemma Y⁺ for D_0′ (same v, same parity), on other
  signs. Together at most f_p f_q/16.
- t = p + q − 4: P_0 = ∅, rk(O_0*) = 1, so the zero cell has its n_0 elements at the place 0 only, v = −s^0_0 ≡ n_0, and
  v ≢ r iff |C_1| is odd. s^(C_1) ∈ K_g with both common values not 0. Translate the places of C_1 by a fixed place: the
  decoration D_1 on Z_(pq) so obtained has s ∈ K_g, that is v_pq(D_1) = 0, new (both common values not 0), and
  0 ≢ |D_1| = |C_1|: the event of Lemma Y⁺ for D_1. At most f_p f_q/8.
- t = p − 2: P_1 = {p}, P_0 = {q}. κ^(C_1) = α_x + β_y has w_q = 0, so α is constant and κ^(C_1)(x, y) = β′_y, not
  constant; its support Z_p × Y (Y = {y : β′_y ≠ 0} ≠ ∅) lies in O_1, and rk(Z_p × Y) = (p − 1)·min(|Y|, q − 1). As
  rk(O_1) = p − 1: Y = {y_0}, and O_1 = Z_p × {y_0} exactly (a further place (x, y′), y′ ≠ y_0, would raise the rank:
  θ^(y′−y_0) ∉ Q(η)). So s^(C_1)(x, y_0) = u for all x, with one u ≠ 0. In the same way O_0* = {0} × Z_q and
  s^0(0, y) = u′ for y ≠ 0, s^0(0, 0) + v = u′, u′ ≠ 0. Modulo 2: |C_1| ≡ p·u ≡ u, the zero cell has n_0 + (q − 1)u′ ≡ n_0
  elements, v ≡ u′ + n_0, r ≡ n_0 + u: so v ≢ r iff u ≢ u′. One of u, u′ is even and not 0 (which one is fixed by D). If
  u is even: Σ_(u≠0) ∏_x P_(n_x)(u) ≤ 4^(−(p−1)) by (s3), and the zero cell costs at most 2^(−(q−2)): together
  f_p f_q·2^(−p). If u′ is even: 4^(−(q−2))·2^(−(p−1)) = f_p f_q·2^(−(q−1)). At most f_p f_q/16.
- t = q − 2: the same with p and q exchanged.
So for k = 2 the bound is f_p f_q/4. ∎

### 2.3 Lemma J

*Step 1 (rows).* k(d_1) = 1 for B*: every element of D* is ≡ 0 modulo g_1 := d_1/rad(d_1), D* = g_1·D′, and (as in the proof
of Corollary Y) "v_(d_1)(D*) new at d_1" is the event E_0 for D′ mod pq, a decoration on the grid Z_p × Z_q. Name the
primes so that v_p(e) > v_p(d_1) =: i (p is the prime π of the statement; rows belong to p; nothing below uses p < q).
The row of an element b is (b/g_1) mod p; it is not 0 iff b ≢ 0 (mod p^i). b_2 ≡ b_1 (mod L″) and g_1 | L″, so D°
too is ≡ 0 modulo g_1 and has rows. A cell of e is a class modulo e/rad(e), which is a multiple of p^i: so a cell of e
lies in one row, and a row s ≠ 0 is a union of cells of e other than the zero cell. If a decoration has a value at e
for some signing, each of its cells c ≠ 0 at e has s^c ∈ K_(rad(e)) ((1.2) of the first text), so it does not consist
of one element (a single root of unity is not 0): it holds at least two elements. Hence: if D* has a value at e for
some signing (e | L″), every row s ≠ 0 holds 0 or at least 2 elements of D*; if D° has a value at e for some signing,
every row s ≠ 0 holds 0 or at least 2 elements of D°, and D* is D° without b_2. **In both cases every row s ≠ 0 of D′
holds no element or at least two, except at most one row.**

*Step 2 (the count).* By (Y3) and Step 2 of the second text, P(E_0) ≤ 2^(−(p+q−3)) = f_p f_q/2 unless τ = 1, ι = 0 and the
graph is (I) or (II). In these two cases O is exactly the set of the pairs whose row and column lie in different
components, without (0, 0), which is one of them.

*(II), centre (s_0, t_0).* E_0 needs u ≠ 0 and w ≠ 0 (α, β not constant). A row s ∉ {s_0, 0} has the w-pair (s, t_0) as its
only occupied place, so all its elements are there; there are at least p − 2 such rows, and by Step 1 all but at most
one of them have n ≥ 2 there, so (s2) bounds their factors by 3/8 for w ≠ 0. Let W be the set of the w-pairs in O, and
choose i_0 ∈ W to be a w-pair with one element in a row s ∉ {s_0, 0} if there is one, any w-pair otherwise.
- (0, 0) is the centre or a u-pair (s_0 = 0): |W| = p − 1, all in rows s ≠ 0, and the w-pairs other than i_0 all have
  n ≥ 2: Σ_(w≠0) ∏_W P(w) ≤ (3/8)^(p−2). The u-pairs (and the centre, if it is in O) cost at most 2^(−(q−2)) as in (Y5)
  (q − 1 u-pairs, one summed; or q − 2 u-pairs and the centre, the centre summed). P(E_0) ≤ (3/4)^(p−2)·f_p f_q.
- (0, 0) is a w-pair (t_0 = 0, s_0 ≠ 0): |W| = p − 2, the rows s ∉ {0, s_0}; Σ_(w≠0) ∏_W P(w) ≤ (3/8)^(p−3); and for each w,
  Σ_u ∏ over the q − 1 u-pairs · P_n(u + w) ≤ 2^(−(q−1)) (the centre summed). P(E_0) ≤ (3/4)^(p−3)·f_p f_q.

*(I), the components (row s_1, column t_1) and the rest.* F = u on the pairs (s_1, t), t ≠ t_1, and −u on the pairs
(s, t_1), s ≠ s_1; E_0 needs u ≠ 0; (0, 0) is one of these pairs. Sum one pair of the first kind (there are at least
q − 2 of them in O). The pairs (s, t_1) in O with s ∉ {s_1, 0} are the only occupied places of their rows: if s_1 = 0
there are p − 1 of them, at least p − 2 with n ≥ 2: P(E_0) ≤ 2^(−(q−3))·(1/2)·(3/8)^(p−2) = (3/4)^(p−2)·f_p f_q; if
s_1 ≠ 0 (then t_1 = 0) there are p − 2, at least p − 3 with n ≥ 2: P(E_0) ≤ 2^(−(q−2))·(1/2)·(3/8)^(p−3) =
(3/4)^(p−3)·f_p f_q.

In every case P(E_0) ≤ max(1/2, (3/4)^(p−3))·f_p f_q = (3/4)^(p−3)·f_p f_q for p = 5 and ≤ f_p f_q/2 for p ≥ 7; at most
(9/16)·f_p f_q. ∎

### 2.4 Theorem P

Let f = f_p f_q. As in the proof of Proposition S: an e with A_e > 0 or B_e > 0 is fully live for B° (directly if A_e > 0; if B_e > 0 it is fully live for B*, and then
for B° by fact (β)), the e with a
positive term have different patterns, on the primes p, q; A_e·B_e = 0 (Lemma X), so A_e + B_e/2 ≤ max(A_e, B_e/2); and
A_e, B_e ≤ 2^(−(k(e)−1))·f ≤ 2^(−(G(e*)−1))·f (Lemma C, (T5)). Let d_1 be the fully live divisor of pattern p·q, if there is
one. The terms of all the other e ("deeper") add up to at most h(p, q)·f, and h(p, q) ≤ h(5, 7) < 0.1031 (each term
min(2^(−(j_p−1)(p−1)), 2^(−(j_q−1)(q−1))) decreases in p and q; `sums_b.py`, with a tail). For a deeper e that is fully
live, v_π(e) is a live level of π, so v_π(e) ≥ v_π(d_1) (the first live level) for π = p, q, with inequality for
one π (the patterns differ).

- No deeper e has a positive term: the sum is A_(d_1) + B_(d_1)/2 ≤ max(A_(d_1), B_(d_1)/2) ≤ f/2 (Corollary Y, Lemma C; the
  text's bound).
- Some deeper e has a positive term and A_(d_1) > 0: B_(d_1) = 0, A_(d_1) ≤ f/4 (Corollary Y⁺), and the sum is at most
  (1/4 + h)·f.
- Some deeper e has a positive term and A_(d_1) = 0 < B_(d_1): then d_1 | L″. If k(d_1) ≥ 2 (the same number for B° and B*,
  fact (β) of Proposition S), B_(d_1)/2 ≤ f/4. If k(d_1) = 1: D° or D* has a value at e for a signing, so Lemma J gives
  B_(d_1)/2 ≤ (9/32)·f. The sum is at most (9/32 + h)·f.
- Some deeper e has a positive term and A_(d_1) = B_(d_1) = 0, or there is no d_1: at most h·f.
9/32 + h(5, 7) < 0.3844 < 1/2. ∎

### 2.5 The corollary (5) and the conditional (6)

Proposition S's proof gives K_other(D) ≤ 1/2 + Σ_(p | L′) (O_p + (1/2)Σ_i B_(p^i)) + Σ_(e composite) (A_e + B_e/2). The prime
parts: f_p + h_p each (Proposition S), or f_p each under the hypothesis of (6). The composite e with exactly two primes:
Theorem P, pair by pair. The composite e with three primes or more: each at most ω(e*), different patterns
(Proposition S's proof): at most C_3. The numbers: §3, `sums_b.out`. The other shapes: the text's Theorem 2. ∎

## 3. Tests and numbers

Programs of mine, from the definitions (`kb.py`: v_d exists iff the signed mask plus v is divisible by Φ_d; its plain
listing of signings reproduces the text's five known values, and its second counter, which finds the signings with a
value at one divisor by meeting two halves of the signs in the middle and is still a count over all 2^r signings, agrees
with the plain listing on every case of `t_selfcheck.py`). I did not import the author's `kodd_lib.py`. All counts
exact. **No failure in any run.** The output lines, word for word:

```
$ t_selfcheck.py
agree on 6150 pairs (decoration, divisor), a new value possible in 315
$ kb.py   (K_same, K_other) of {1,2} on Z_3; {3,5,6,9,10,12} and {1,2,3,7,9,11} on Z_15; the twelve on Z_105; the fours on Z_3
(Fraction(1, 1), Fraction(1, 2)) (Fraction(17, 16), Fraction(5, 8)) (Fraction(9, 8), Fraction(1, 32))
(Fraction(277, 256), Fraction(337, 512))
(Fraction(145, 128), Fraction(0, 1))
```

**Lemma Y⁺** (`t_yplus.py`: the program fails a decoration if P(new at pq) > f_p f_q or P(new at pq, other parity) >
f_p f_q/8; for Z_77 the sharper bound f_p f_q/32 is not the program's criterion, but the largest share it met is exactly
that; decorations on the grid:
structures (II) and (I) with multiplicities 1 to 3, with and without (0, 0) on the cross, with extra places; two
blocks; random occupancy):

```
Z_35 seed 41: 22788 decorations (by kind {'rand': 8169, 'blocks': 2731, 'II': 5422, 'I': 3332, 'IIx': 3134}), new value possible in 2762, of the other parity in 1159; largest P(new) = 1/256 (bound 1/256); largest P(new, other parity) = 1/2048 = 1/8 f_p f_q (bound 1/8 f_p f_q = 1/2048); largest r 17; failures 0
  largest other-parity share at [30, 10, 25, 5, 20, 1, 21, 22, 7, 8, 28, 29, 14]
Z_55 seed 42: 5453 decorations (by kind {'II': 1030, 'rand': 2737, 'blocks': 437, 'I': 788, 'IIx': 461}), new value possible in 606, of the other parity in 229; largest P(new) = 1/4096 (bound 1/4096); largest P(new, other parity) = 1/32768 = 1/8 f_p f_q (bound 1/8 f_p f_q = 1/32768); largest r 19; failures 0
  largest other-parity share at [12, 2, 47, 37, 17, 7, 52, 42, 32, 5, 11, 16, 33, 38, 44, 49]
Z_77 seed 43: 2886 decorations (by kind {'I': 337, 'rand': 1879, 'blocks': 115, 'II': 399, 'IIx': 156}), new value possible in 250, of the other parity in 14; largest P(new) = 1/16384 (bound 1/16384); largest P(new, other parity) = 1/524288 = 1/32 f_p f_q (bound 1/8 f_p f_q = 1/131072); largest r 20; failures 0
  largest other-parity share at [56, 35, 14, 70, 49, 63, 42, 21, 29, 50, 51, 72, 73, 17, 18, 39, 40, 61, 62, 6]
```

The decoration of the equality (`t_one.py`), by the plain listing and by the second counter:

```
Z_35 [0, 3, 5, 7, 8, 12, 13, 14, 18, 19, 21, 23, 26] (Fraction(1, 2048), Fraction(1, 2048), Fraction(0, 1)) (Fraction(1, 2048), Fraction(1, 2048), Fraction(0, 1))
```

A first run of the same program with the weaker bound f_p f_q/4 and without the two-block shapes that attain 1/8
(`first-run-bound-quarter_t_yplus_35.out`, `…_55.out`; 2,767 and 876 decorations) had no failure either; its largest
other-parity share was f_p f_q/16, so it did not bite; the runs above replace it.

**The counting step (a) of Lemma Y⁺ and (s1) to (s3)** (`t_graph.py`: all families of blocks; this is a superset of
the families that graphs have, see the paragraph added after the block):

```
p, q = 5, 5: 303 families; deficit 0: [((0, 1), (1, 0), (4, 4)), ((1, 1), (4, 4))]; smallest deficits [0, 3, 4, 5]; claim holds: True
p, q = 5, 7: 913 families; deficit 0: [((0, 1), (1, 0), (4, 6)), ((1, 1), (4, 6))]; smallest deficits [0, 3, 4, 5]; claim holds: True
p, q = 7, 7: 2910 families; deficit 0: [((0, 1), (1, 0), (6, 6)), ((1, 1), (6, 6))]; smallest deficits [0, 5, 6, 8]; claim holds: True
p, q = 5, 11: 5515 families; deficit 0: [((0, 1), (1, 0), (4, 10)), ((1, 1), (4, 10))]; smallest deficits [0, 3, 4, 6]; claim holds: True
p, q = 7, 11: 19346 families; deficit 0: [((0, 1), (1, 0), (6, 10)), ((1, 1), (6, 10))]; smallest deficits [0, 5, 6, 9]; claim holds: True
p, q = 5, 13: 12010 families; deficit 0: [((0, 1), (1, 0), (4, 12)), ((1, 1), (4, 12))]; smallest deficits [0, 3, 4, 6]; claim holds: True
P_n(w) <= 3/8 (n >= 2, w != 0): True ; <= 1/4 (n even, w != 0): True ; <= 1/2 (n >= 1): True
```

*Added after the referee's report.* The referee's remark, in its words: "`t_graph.py` lists a superset of the graphs: it
allows blocks of several rows without columns, which no graph has. The claim holds on the superset. With graph
components only, the least deficits on (5, 7) are 0, 3, 5, 6, not "0, 3, 4, 5"." It is right (in a graph a component
without columns is one row, as (Y2) says). `t_graph2.py` lists the families with that restriction:

```
p, q = 5, 5: 100 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 4)), ((1, 1), (4, 4))]; smallest deficits [0, 3, 4, 5]; claim holds: True
p, q = 5, 7: 235 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 6)), ((1, 1), (4, 6))]; smallest deficits [0, 3, 5, 6]; claim holds: True
p, q = 7, 7: 643 families of graph components; deficit 0: [((0, 1), (1, 0), (6, 6)), ((1, 1), (6, 6))]; smallest deficits [0, 5, 8, 9]; claim holds: True
p, q = 5, 11: 809 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 10)), ((1, 1), (4, 10))]; smallest deficits [0, 3, 6, 9]; claim holds: True
p, q = 7, 11: 2805 families of graph components; deficit 0: [((0, 1), (1, 0), (6, 10)), ((1, 1), (6, 10))]; smallest deficits [0, 5, 9, 10]; claim holds: True
p, q = 5, 13: 1315 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 12)), ((1, 1), (4, 12))]; smallest deficits [0, 3, 6, 9]; claim holds: True
```

And the equality of Lemma Y⁺ for six pairs p < q (`t_attained.py`; the decoration of 2.1, "Equality"):

```
Z_35: 12 elements (2p + q - 5 = 12); P(new) = 1/2048, P(new, other parity) = 1/2048; bound f_p f_q 2^-(p-2) = 1/2048; equal: True
Z_55: 16 elements (2p + q - 5 = 16); P(new) = 1/32768, P(new, other parity) = 1/32768; bound f_p f_q 2^-(p-2) = 1/32768; equal: True
Z_65: 18 elements (2p + q - 5 = 18); P(new) = 1/131072, P(new, other parity) = 1/131072; bound f_p f_q 2^-(p-2) = 1/131072; equal: True
Z_77: 20 elements (2p + q - 5 = 20); P(new) = 1/524288, P(new, other parity) = 1/524288; bound f_p f_q 2^-(p-2) = 1/524288; equal: True
Z_91: 22 elements (2p + q - 5 = 22); P(new) = 1/2097152, P(new, other parity) = 1/2097152; bound f_p f_q 2^-(p-2) = 1/2097152; equal: True
Z_143: 30 elements (2p + q - 5 = 30); P(new) = 1/536870912, P(new, other parity) = 1/536870912; bound f_p f_q 2^-(p-2) = 1/536870912; equal: True
```

**Corollary Y⁺ with two cells** (`t_k2.py`: d = 175 on Z_175 with B in exactly two classes modulo 5, and d = 245 on
Z_245 with B in exactly two classes modulo 7; the zero cell and
the other cell each a point, a line in the direction of 5 or of 7, a cross, or random, with multiplicities; all four
cases t = 0, p − 2, q − 2, p + q − 4 of the proof occur):

```
Z_175, d = 175, two cells, seed 31: 40344 decorations of at most 24 elements; new value possible in 3283, of the other parity in 1439; largest P(new) = 1/512 = 1/2 f_p f_q (bound 1/2); largest P(new, other parity) = 1/4096 = 1/16 f_p f_q (bound 1/4); failures 0
  largest other-parity share at [105, 35, 140, 70, 50, 100, 150, 25, 75, 125, 128, 58, 163, 93, 23]
  positive cases by (zero cell, other cell): {('cross', 'cross'): 78, ('cross', 'pline'): 395, ('cross', 'point'): 615, ('cross', 'qline'): 209, ('cross', 'rand'): 8, ('pline', 'cross'): 375, ('pline', 'qline'): 367, ('point', 'cross'): 539, ('qline', 'cross'): 275, ('qline', 'pline'): 414, ('rand', 'cross'): 8}
Z_245, d = 245, two cells, seed 32: 36994 decorations of at most 26 elements; new value possible in 3644, of the other parity in 1629; largest P(new) = 1/512 = 1/2 f_p f_q (bound 1/2); largest P(new, other parity) = 1/4096 = 1/16 f_p f_q (bound 1/4); failures 0
  largest other-parity share at [105, 210, 70, 175, 35, 140, 196, 147, 98, 49, 130, 81, 32, 228, 179]
  positive cases by (zero cell, other cell): {('cross', 'cross'): 107, ('cross', 'pline'): 302, ('cross', 'point'): 556, ('cross', 'qline'): 519, ('cross', 'rand'): 4, ('pline', 'cross'): 300, ('pline', 'qline'): 476, ('point', 'cross'): 543, ('qline', 'cross'): 403, ('qline', 'pline'): 426, ('rand', 'cross'): 8}
```

**Theorem P, Lemma J, Corollary Y⁺ in the setting of Proposition S, and what the divisors carry** (`t_pairs.py`,
L′ = 5²·7 and L′ = 7²·5; D° with its last two elements b_1, b_2, L″ = gcd(L′, b_1 − b_2), D* = D° without b_2 modulo L″;
checks [TP] the sum over e ∈ {pq, p²q} of A_e + B_e/2 ≤ f_p f_q/2, [Y+] A_e ≤ f_p f_q/4, [X] A_e·B_e = 0, and, when the
levels 1 and 2 of p are live and p²q has a positive term and B_pq > 0: [J] B_pq ≤ (9/16) f_p f_q and [ROW] the rows.
Decorations: the zero cell is p times a cross through 0 (single or multiple elements), or a line, or random; the other
classes modulo p hold pairs, fours, lines of p or q elements, sometimes a single or a triple; b_2 is a copy of an
element, or an element moved by pq or p², or random; half of the decorations are aimed at Lemma J. Two runs for each
modulus; the line of kinds and the first rows of the table are shown for the second runs only, the rest is in the
files):

```
$ t_pairs_175.out
L' = 175 = 5^2*7, seed 21: 8006 decorations of 5 to 27 elements; a positive term at pq or p^2q in 1943; failures 0
  largest sum T = 1/1024 = 1/4 f_p f_q (bound 1/2 f_p f_q); largest A_e = 257/1048576 = 257/4096 f_p f_q (bound 1/4)
  p^2 q of rank 2 with a positive term: 927 decorations; largest T among them = 1001/2097152 = 1001/8192 f_p f_q; at ([50, 100, 150, 25, 75, 125, 105, 35, 140, 70, 126, 56, 161, 91, 21, 77, 7, 112, 42, 147, 28, 133, 63, 168, 98, 84, 84], 175)
  of these with B_pq > 0: 18; largest B_pq = 125/131072 = 125/512 f_p f_q (bound 9/16)
$ t_pairs_245.out
L' = 245 = 7^2*5, seed 22: 3787 decorations of 9 to 28 elements; a positive term at pq or p^2q in 633; failures 0
  largest sum T = 1/8192 = 1/32 f_p f_q (bound 1/2 f_p f_q); largest A_e = 4097/67108864 = 4097/262144 f_p f_q (bound 1/4)
  p^2 q of rank 2 with a positive term: 244 decorations; largest T among them = 3/32768 = 3/128 f_p f_q; at ([196, 147, 98, 49, 105, 210, 70, 175, 140, 85, 85, 205, 205, 10, 10, 25, 25, 145, 145, 160, 160, 35, 35], 245)
  of these with B_pq > 0: 1; largest B_pq = 1/262144 = 1/1024 f_p f_q (bound 9/16)
$ t_pairs_175_b.out
L' = 175 = 5^2*7, seed 51: 10896 decorations of 5 to 27 elements; a positive term at pq or p^2q in 2560; failures 0
  kinds (zero cell/how b_2 is chosen): {'J/dup': 2468, 'J/dupin': 1141, 'J/shiftpq': 1305, 'fam/dup': 883, 'fam/dupin': 453, 'fam/free': 497, 'fam/shiftpp': 456, 'fam/shiftpq': 465, 'famm/dup': 100, 'famm/dupin': 56, 'famm/free': 61, 'famm/shiftpp': 49, 'famm/shiftpq': 59, 'one/dup': 338, 'one/dupin': 144, 'one/free': 149, 'one/shiftpp': 164, 'one/shiftpq': 190, 'rand/dup': 310, 'rand/dupin': 150, 'rand/free': 165, 'rand/shiftpp': 177, 'rand/shiftpq': 163, 'shift/dup': 331, 'shift/dupin': 169, 'shift/free': 149, 'shift/shiftpp': 148, 'shift/shiftpq': 156}
  largest sum T = 5/4096 = 5/16 f_p f_q (bound 1/2 f_p f_q); largest A_e = 257/1048576 = 257/4096 f_p f_q (bound 1/4)
  p^2 q of rank 2 with a positive term: 1208 decorations; largest T among them = 1001/2097152 = 1001/8192 f_p f_q; at ([50, 100, 150, 25, 75, 125, 105, 35, 140, 70, 77, 7, 112, 42, 147, 28, 133, 63, 168, 98, 154, 84, 14, 119, 49, 56, 56], 175)
  of these with B_pq > 0: 10; largest B_pq = 125/131072 = 125/512 f_p f_q (bound 9/16)
  largest values among them, in units of f_p f_q: A_pq 257/4096  B_pq 125/512  A_p2q 1/128  B_p2q 1/16 ; different rows in the table below: 64
  what the divisors carry when p^2 q (rank 2) has a positive term, in units of f_p f_q: (A_pq, B_pq, A_p2q, B_p2q): count
    ('0', '0', '0', '1/16') 409
    ('0', '0', '0', '1/1024') 103
    ('0', '0', '0', '27/1024') 73
    ('1/16', '0', '0', '1/16') 69
    ('0', '0', '1/1024', '0') 50
    ... (35 more rows in the file)
$ t_pairs_245_b.out
L' = 245 = 7^2*5, seed 52: 4801 decorations of 5 to 28 elements; a positive term at pq or p^2q in 884; failures 0
  kinds (zero cell/how b_2 is chosen): {'J/dup': 970, 'J/dupin': 557, 'J/shiftpq': 451, 'fam/dup': 405, 'fam/dupin': 200, 'fam/free': 206, 'fam/shiftpp': 176, 'fam/shiftpq': 200, 'famm/dup': 26, 'famm/dupin': 17, 'famm/free': 12, 'famm/shiftpp': 12, 'famm/shiftpq': 7, 'one/dup': 205, 'one/dupin': 102, 'one/free': 104, 'one/shiftpp': 105, 'one/shiftpq': 94, 'rand/dup': 178, 'rand/dupin': 103, 'rand/free': 93, 'rand/shiftpp': 83, 'rand/shiftpq': 95, 'shift/dup': 123, 'shift/dupin': 79, 'shift/free': 66, 'shift/shiftpp': 67, 'shift/shiftpq': 65}
  largest sum T = 1/4096 = 1/16 f_p f_q (bound 1/2 f_p f_q); largest A_e = 4097/67108864 = 4097/262144 f_p f_q (bound 1/4)
  p^2 q of rank 2 with a positive term: 328 decorations; largest T among them = 3/32768 = 3/128 f_p f_q; at ([196, 147, 98, 49, 105, 210, 70, 35, 140, 225, 225, 240, 240, 45, 45, 60, 60, 75, 75, 230, 230, 175, 175], 245)
  of these with B_pq > 0: 0; largest B_pq = 0 = 0 f_p f_q (bound 9/16)
  largest values among them, in units of f_p f_q: A_pq 1/64  B_pq 0  A_p2q 1/512  B_p2q 1/64 ; different rows in the table below: 27
  what the divisors carry when p^2 q (rank 2) has a positive term, in units of f_p f_q: (A_pq, B_pq, A_p2q, B_p2q): count
    ('0', '0', '0', '1/64') 180
    ('1/64', '0', '0', '1/64') 61
    ('0', '0', '1/1024', '0') 29
    ('0', '0', '0', '1/128') 14
    ('0', '0', '1/512', '0') 10
    ... (22 more rows in the file)
```

**The same aimed at Lemma J** (`t_pairs.py` with the grouped counter of `kb.py`, `terms_mult`, which allows more
elements; the classes c ≠ 0 modulo 5 hold mostly lines of five elements, so that B_pq > 0 and a positive term at
5²·7 occur together more often; the grouped counter against the plain listing: `t_selfcheck2.py`):

```
$ t_selfcheck2.py
terms_mult agrees with the plain listing on 4920 pairs (decoration, divisor), a new value possible in 238
$ t_pairs_175_J.out
L' = 175 = 5^2*7, seed 71: 5421 decorations of 12 to 33 elements; a positive term at pq or p^2q in 2299; failures 0
  kinds (zero cell/how b_2 is chosen): {'J/dup': 2941, 'J/dupin': 871, 'J/shiftpq': 1609}
  largest sum T = 25/32768 = 25/128 f_p f_q (bound 1/2 f_p f_q); largest A_e = 257/1048576 = 257/4096 f_p f_q (bound 1/4)
  p^2 q of rank 2 with a positive term: 995 decorations; largest T among them = 1001/2097152 = 1001/8192 f_p f_q; at ([50, 100, 150, 25, 75, 125, 105, 35, 140, 70, 126, 56, 161, 91, 21, 77, 7, 112, 42, 147, 154, 84, 14, 119, 49, 168, 168], 175)
  of these with B_pq > 0: 64; largest B_pq = 125/131072 = 125/512 f_p f_q (bound 9/16)
  largest values among them, in units of f_p f_q: A_pq 1/16  B_pq 125/512  A_p2q 1/128  B_p2q 1/16 ; different rows in the table below: 66
  what the divisors carry when p^2 q (rank 2) has a positive term, in units of f_p f_q: (A_pq, B_pq, A_p2q, B_p2q): count
    ... (the table is in the file)
```

**Theorem P where both primes have a second level** (`t_1225.py`, L′ = 5²·7², e ∈ {35, 175, 245, 1225}; checks [TP],
[Y+], [X]; the zero cell is the family of Proposition B at the level 35, 175, 245 or 1225, or one arm of it; the
classes ≠ 0 modulo 5 and modulo 7 hold pairs, fours, lines, sometimes a single; b_2 a copy, or moved by 35, 175, 245,
or random; grouped counter):

```
L' = 1225, seed 61: 3129 decorations of at most 30 elements (zero cell kinds {'mid5': 607, 'low': 283, 'one7': 392, 'one5': 431, 'mid7': 524, 'fam': 892}); a positive term in 474; failures 0
  a positive term at 35, 175, 245, 1225 in [138, 123, 83, 143] decorations
  largest sum T = 1/512 = 1/2 f_5 f_7 (bound 1/2)
  a divisor of rank 2 in 5 or in 7 with a positive term: 183 decorations; largest T among them = 3/8192 = 3/32 f_5 f_7 at ([560, 595, 455, 375, 400, 425, 975, 1000, 675, 966, 966, 287, 287, 903, 903, 154, 154, 315, 315], 1225)
  largest (A_e, B_e) among them in units of f_5 f_7: {35: ('1/16', '0'), 175: ('1/128', '1/16'), 245: ('0', '5/1024'), 1225: ('1/128', '1/16')}
```

**What the divisors with a rank ≥ 2 actually carry** (the brief's first question; from the lines "largest values
among them" of the two second runs above, seeds 51 and 52, in units of f_p f_q; "among them" = the decorations in which
the levels 1 and 2 of p are live and p²q has a positive term). (i) The weight ω(p²·q) = 2^(−(p−1)) f_p f_q IS attained
by B_(p²q): 1/16 for 5²·7 and 1/64 for 7²·5 (for instance: the zero cell is p times the family of Proposition B on Z_pq
and every other class modulo p holds one pair; the first decoration printed for 7²·5 is of this kind). So no bound for the single pattern can do better than ω/2 for B_e/2, and only a joint
bound can remove these patterns. (ii) At the same time the pattern p·q carries little: for 5²·7 the largest B_pq is
125/512 = (5/8)³ and the largest A_pq is 257/4096; for 7²·5 the largest A_pq is 1/64 and B_pq is 0 in that run (1/1024
once in the first run). The largest sum of all four terms is 1001/8192 < 0.1222 for 5²·7 and 3/128 for 7²·5, against
1/2 allowed and 0.3844 proved. (iii) The other parity at the deeper divisor, A_(p²q), is at most 1/128 for 5²·7 and
1/512 for 7²·5, an eighth of ω in both. The run aimed at Lemma J has the same largest values but for A_pq (1/16).
(iv) Over all decorations of the five runs on 5²·7 and 7²·5 the largest sum is 5/16, in a decoration that is not
"among them". On 5²·7² the family of Proposition B is among the decorations, and there the sum is 1/2, the bound of
Theorem P with equality; with a divisor of rank 2 carrying a positive term the largest sum on 5²·7² is 3/32.

**The numbers** (`sums_b.py`, exact fractions; the primes above 199 and the levels g > 301 by tails written in the
program: Σ_(p>199) f_p ≤ (4/3)·2^(−199); patterns with a prime above 199 at most ∏·2g·(4/3)·2^(−199) for g ≤ 301; for
g > 301, F(g) ≤ exp(0.16 g) < 1.18^g. The sum over the patterns with three primes or more is
Σ over odd g of (3/4)·2^(−(g−1))·(∏(1 + J f_p) − 1 − e_1 − e_2), e_1, e_2 the first two elementary symmetric sums of the
J(p, g) f_p: the text's summation by parts, restricted to sets of three primes or more. Check: the same program gives the
text's C_0, its bound 0.661842562 and referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13):

```
h(5,7) < 0.103096691669  so 1/4 + h < 0.353096691669  and 9/32 + h < 0.384346691669  (both must be <= 1/2)
h(5,11) < 0.069862564167  h(7,11) < 0.018078037604
A_5 < 0.158730039405  H < 0.000528585723  sum over pairs of f_p f_q: between 0.004294804401 and 0.004294804402  half of it < 0.002147402201
C_0 (two primes or more, without 3) < 0.004731338758   [the text: 0.004731339]
C_3 (three primes or more, without 3) < 1.092719e-05  of which squarefree < 9.855581e-06  and with a rank >= 2 < 1.07161e-06
patterns with exactly two primes and some rank >= 2: C_0 - C_3 - pairs < 0.000425607166  (removed by Theorem P)
bound of shape (S11) in the text: 1/2 + A_5 + H + C_0 - corr_S < 0.661842561684
with Theorem P:                  1/2 + A_5 + H + (1/2) pairs + C_3 < 0.661416954518
with Theorem P and WITHOUT H (only if H is removed by another proof): 1/2 + A_5 + (1/2) pairs + C_3 < 0.660888368796
squarefree bound (referee B):    1/2 + prod(1 + f_p) - 1 - corr_S < 0.660887297186 ; the difference to the line above < 1.07161e-06
sqrt(2/pi) * bounds: < 0.527734377 and < 0.527312627
partial sum (g <= 399, no tail, not a bound) of h_S for S = all primes from 5 on: 0.11856469820555467
```

**Not tested by enumeration.** Theorem P on moduli other than 5²·7, 7²·5 and 5²·7², and Lemma J on moduli other than
the first two (so: no prime above 7, no exponent above 2, L″ only among the divisors of L′ that my choices of b_2
give; Lemma J's bound is never approached, see §5); decorations of more than 33 elements; Corollary Y⁺ with two cells beyond Z_175 and Z_245; Lemma Y⁺ beyond Z_35,
Z_55, Z_77 and beyond the shapes listed (random occupancy does not reach the extreme cases; the shaped ones do, with
equality on Z_35 and Z_55, and the largest share on Z_77 equal to the sharper bound). The tails of `sums_b.py` are a few lines of arithmetic, checked by nobody.

## 4. What is used, and whether I read its proof

- *The text* (`../../kodd/result.final.md`; read whole once): Lemma T's setting; Proposition S's proof (the display for
  K_other, the facts (α), (β), the bound of each composite term by ω(e*), different patterns), read and followed; Lemma X
  through (α); Lemma Y's proof, steps (Y1) to (Y5) (read, and (Y2), (Y4), (Y5) reworked here); Corollary Y and its
  reduction D = g·D′; the numbers of its §7 (recomputed). Its Lemma Q, Lemma U and the term H are not used by (1) to (4); (5) takes the prime parts f_p + h_p from Proposition S as they stand, and so rests on Lemma Q, Lemma U and the first text's Lemma E°.
- *The second text* (`../../kconst/two/result.md`): Lemma C2's proof, Step 1 (additive form) and Step 2 (the graph and
  P(event) ≤ 2^(−(|O| − m + 1))): read (§5 there). P_n(u) ≤ 1/4 for even n and u ≠ 0 (its §6; statement and the one-line
  proof read).
- *The first text* (`../../kconst/one/result.md`): its §1 ((1.1) to (1.3), cells, places, K_g, common values), Lemma N,
  Lemma R, Lemma C with its proof (P(v_d exists) ≤ 2^(−E)): proofs read once. (T5), (T6) (cells of a fully live d;
  patterns one to one): statements only, as in the text; proofs not read.
- Outside facts: Q(η) ∩ Q(θ) = Q and the linear disjointness of Q(η), Q(θ) for roots of coprime orders (in 2.2, the
  rank of Z_p × Y); two different roots of unity of odd order are linearly independent over Q.

**Whose is what.** The road, the question and the target (the patterns with a rank ≥ 2 "should carry nothing that the
squarefree ones have not paid for") are the brief's. That Lemma Y's equality seems unattainable for p, q ≥ 5 is referee
A's remark in the text's §13; the decoration of the equality in (1) is from the text's test output. The graph, its
count and the parity steps are the second text's and the text's; I add the cases δ ≥ 3, the two-cell case, the rows of
Lemma J and the joint accounting of Theorem P. I searched the texts for none of these beyond reading them once.

## 5. What I am least sure of, in the order in which a referee should attack

1. *Lemma J, Step 1*: that a row s ≠ 0 of the grid of d_1 is a union of cells of e (it needs v_p(e) − 1 ≥ v_p(d_1) and
   D° ≡ 0 modulo g_1), and the passage from D° to D* (one element less, in one row). Then the choice of the summed pair
   i_0 in Step 2 and the count of the w-pairs with n ≥ 2 in each sub-case. Tested only on 5²·7 and 7²·5; the check
   [J] applied in 18, 1, 10, 0 and 64 decorations of the five runs (the lines "of these with B_pq > 0"), and the
   largest B_pq under the hypothesis was (5/8)³ f_p f_q, far below 9/16: the test does not come near the bound.
2. *Theorem P's case list*: that "deeper" e always have v_π(e) ≥ v_π(d_1) with one strict (it uses that d_1 has the first
   live levels and e is fully live for B°), and the use of (β) for k(d_1). The case "no d_1" and the case of several
   deeper e are covered by the sum h; h is computed, with a tail.
3. *Corollary Y⁺, k = 2*: the claim that E = p + q − 3 forces one of four cases (Lemma R used for the realised common
   values), the translation in the case t = p + q − 4, and the lines in the case t = p − 2. In the runs the largest
   other-parity share with two cells is f_p f_q/16, so the bound f_p f_q/4 is tested with room only.
4. *Lemma Y⁺ (d)*: that the three computations of (Y5) hold for every ι and the fourth (τ = 0) is right. The equality
   on Z_35 that I looked at is in case (b), not here.
5. *The sums*: C_3 by the restricted product formula; the tails.
6. The proofs were written fast and reread once. I corrected one thing while working: my first form of Lemma Y⁺ had
   f_p f_q/4; the count (a) gives δ ≥ 3 and so 1/8, and my first test shapes did not reach 1/8 (the text's test output
   did).

## 6. What I tried that failed, and what I did not do

- A bound for each deeper pattern alone cannot remove it: ω(p²q) is attained by B_(p²q) (§3, (i)). So I went for the
  joint bound, pair by pair.
- I first hoped to get the joint bound from "the row has at least two elements" for A_(d_1) too; with the exceptional row
  and three elements in a place (P_3(±1) = 3/8) the factor is only (3/4)^(p−3) = 9/16 for p = 5, not enough against
  1/2 − h on the A side when measured from f_p f_q/2. Lemma Y⁺ (f_p f_q/8 with one cell, /4 with two) replaces it there
  and needs no hypothesis on deeper patterns.
- Three primes or more: not proved; I looked only far enough to see what is missing. For a set S of three primes or
  more the squarefree pattern has its whole weight ∏f_π (no half), so with the sum h_S of 2^(−(G−1)) over the other rank
  vectors on S the argument of Theorem P gives Σ over the e with the primes S of (A_e + B_e/2) ≤ (1/2 + h_S)·∏f_π when
  A_(d_1) = 0, and ≤ (1/2 + h_S)·∏f_π when k(d_1) ≥ 2; this is ≤ ∏f_π if h_S ≤ 1/2 (a partial sum up to
  g = 399 for S = all the primes from 5 on is 0.11856, the last line of `sums_b.out`; it is not a bound, I wrote no tail
  for it, and nothing is claimed). The case left is A_(d_1) > 0 with k(d_1) = 1 and a deeper e
  with a positive term: there one needs P(v_(d_1)(D°) new at d_1) ≤ (1 − h_S)·∏f_π. Step 1 of Lemma J holds for any
  number of primes (every slice x ≠ 0 of the prime with a higher level holds no element or at least two; for D° there
  is not even an exceptional slice when e | L″). What is missing is a count like the graph of Lemma C2 for a grid of
  three primes, to turn this into one factor 3/4 for the squarefree pattern: with three primes a slice x ≠ 0 can hold
  several places and still belong to a set of least rank, and I have no list of those sets. The amount at stake is
  1.07·10^(−6).
- "Lemma Y for more than two primes" (a pattern with an even number of primes, all of rank 1, at half weight): not
  attempted. Amount at stake 3.6·10^(−8) (with the coincidences).
- No search for a decoration beating the family (Road C's).

## 7. Files (all in this folder; nothing outside it was written; nothing is left running)

`kb.py` (library; its self-check), `t_selfcheck.py`, `t_selfcheck2.py`, `t_yplus.py`, `t_one.py`, `t_graph.py`, `t_k2.py`,
`t_pairs.py`, `t_1225.py`, `sums_b.py`; outputs `t_selfcheck.out`, `t_selfcheck2.out`, `t_yplus_35.out`, `t_yplus_55.out`,
`t_yplus_77.out`, `t_one.out`, `t_graph.out`, `t_k2_175.out`, `t_k2_245.out`, `t_pairs_175.out`, `t_pairs_245.out`, `t_pairs_175_b.out`,
`t_pairs_245_b.out`, `t_pairs_175_J.out`, `t_1225.out`, `sums_b.out`; `probe_*.out` and `first-run-bound-quarter_*.out`
(short first runs, kept); `body.md`, `mk_result.py` (the text as returned and the program that put the output lines into
it); after the referee's report: `t_graph2.py`, `t_attained.py`, `t_refdec.py` with their `.out` files, and
`edit_after_referee.py`, which makes `result.md` from the text as returned (`result.as-returned.md`, the copy kept by the
author of the brief, which I did not write) and writes §9 from the same strings; `result.md`.

## 8. Remarks of the referee (theirs; refereed by nobody; NOT part of what is claimed)

Nothing in this section is claimed by this text; Lemma J's constant stays 9/16 and Theorem P's "otherwise" bound stays
(9/32 + h)·f_p f_q. Each remark is copied from the referee's report (`../report-referee-b.md`); what follows "My note"
is mine and has been read by nobody.

**The referee (its section 1, (i), and its section 2, "Offered, not required"): Lemma J's constant can be 1/2 for the
prime 5 too.**
> - **Building a counterexample failed, and I think it must.** Under the hypothesis, a cell c ≠ 0 of e with a relation holds an even number of elements (s^c = 0) or at least min(p, q). The reason: a nonzero function α_x + β_y on Z_p × Z_q has at least min(p, q) nonzero places. So a row that is not the exceptional one never holds 1 or 3 elements, and its factor is at most 5/16, not 3/8. That caps P(new at d_1 for D*) at (25/64)·f_p f_q in the structures (I), (II). This argument is mine, on paper only, refereed by nobody.
> 
> - **Lemma J's constant.** By the remark under (i) it can be 1/2 for π = 5 too. Theorem P's "otherwise" bound would then be (1/4 + h)·f. Refereed by nobody, and nothing needs it.

My note: the fact that the remark uses is true, and short: a function α_x + β_y on Z_p × Z_q that is not 0 has at least
min(p, q) places where it is not 0 (if β is constant, a row that is not 0 everywhere is 0 nowhere: q places; if β is
not constant, no row is 0 everywhere: p places). I went through the rest once and saw no mistake; with it the counts of
Step 2 of Lemma J would have 5/16 where they have 3/8, for every row but the exceptional one. I have NOT written this
out as a proof, I do not claim it, and nothing here needs it. In my runs and in the referee's the largest value under
the hypothesis is 125/512 (§3; its section 4), which agrees with the remark and proves nothing.

**The referee (its section 1, (i)): the hypothesis of Lemma J is needed.**
> - **The hypothesis on e is needed, and the number 9/16 does occur without it.** Both decorations below have no value at the deeper divisor for any signing.
>   - On Z_245, `[150, 70, 175, 196, 100, 210, 200, 70, 55, 5, 147, 50, 49, 100, 105, 200, 98, 200, 35, 100, 140, 140]` (b_1 = b_2 = 140) has B_35 = (9/16)·f.
>   - On Z_175, `[77, 77, 0, 150, 0, 100, 25, 50, 75, 126, 125, 154, 77, 28, 28]` has B_35 = (3/4)·f.

My note: I recounted both with my library (`t_refdec.py`, `t_refdec.out`), reading each list as D° with b_1, b_2 its
last two elements and D* as the list without its last element; no signing of D° or of D* has a value at the deeper
divisor (245, 175), and B_35 is (9/16)·f_5 f_7 and (3/4)·f_5 f_7:

```
Z_245, D* = the list without its last element (21 elements): P(new at 35, parity of the size) = 9/16 f_5 f_7; P(new at 35) = 9/16 f_5 f_7; P(new at 245) = 0
Z_245, the whole list (22 elements): P(new at 35, parity of the size) = 9/16 f_5 f_7; P(new at 35) = 9/16 f_5 f_7; P(new at 245) = 0
   signings of D° with a value at 245: 0
   signings of D* with a value at 245: 0
Z_175, D* = the list without its last element (14 elements): P(new at 35, parity of the size) = 3/4 f_5 f_7; P(new at 35) = 3/4 f_5 f_7; P(new at 175) = 0
Z_175, the whole list (15 elements): P(new at 35, parity of the size) = 0 f_5 f_7; P(new at 35) = 0 f_5 f_7; P(new at 175) = 0
   signings of D° with a value at 175: 0
   signings of D* with a value at 175: 0
```

## 9. Changes after the referee's report

One fresh instance refereed the text as it was returned (`result.as-returned.md`; its report is `../report-referee-b.md`,
its programs are in `../referee-b/`). Below is every change made after its report: the place, the old wording, the new
wording, and where it comes from. No statement of a theorem or lemma, no proof step and no constant was changed, except
the wording of Lemma J's statement, which the referee required, and the sentence "attained for every pair" in (1) with
its count in 2.1, which is new and which the referee has not read as written here. **The referee read the changes at a second look and passed them with one replacement, which is made word for word; it has not read the text as it stands after that replacement.** Its four required changes are the changes 2, 3, 4, 5 below (its change 4 is in two places). **Required changes that I
did not make:** none. Of its offered points I took three (the superset in `t_graph.py`, "attained for every pair", the
first sentence of Theorem P's proof) after checking each; the fourth (Lemma J's constant) is recorded in §8 and not
taken into the statements. §8 and this section are new.

**Left as they were, although the referee's work goes beyond them** (they speak of my runs and remain true of them;
the referee's counts are in sections 3 and 4 of its report): "Not tested by enumeration" in §3 (by its report it tested
Theorem P and Lemma J on L′ = 5²·7, 5·7², 5³·7, 5·7³, 5²·7², 5²·11 and 7²·11, Lemma Y⁺ also on Z_65 and Z_91, Corollary Y⁺
with two cells also on Z_275, and recomputed the numbers with a program and tails of its own); the list "least sure"
of §5; "refereed by nobody" where §6 and the tests speak of single steps.

**1. Head, "Status".** From: the instruction of the author of the brief that came with the report (the head is to say who refereed what).
Old:
````
Read by nobody,
refereed by nobody, not formalised, nothing searched in print (no network). The proofs stand on the text
````
New:
````
**Refereed by one fresh
instance on 28 November 2026**, briefed to assume that the text is wrong (`../report-referee-b.md`; its programs are in
`../referee-b/`). Its verdict, in its words: "I found no gap, no wrong step, no wrong constant and no counterexample. Four small changes are required, to wording, one digit and one credit; none touches a statement, a proof step or a constant." What it did not read or check is in section 5 of its report; in its
words:

> - **Not read:** the third text; the second text beyond its §1, §2 and §5 (Steps 1 to 3 of Lemma C2); the first text beyond "What is claimed" and §1 to §4. In the root text I read only the definitions of live levels, ranks, (T5) and (T6), not their proofs.
> - **In the text** [the referee's "the text" is the earlier text, `../../kodd/result.final.md`, not this one; this text it read whole, the proofs of its §2 line by line]**:** I read "What is claimed", "What is used", §1, §3, §5 and §13. I did not referee Lemma X, Proposition S's prime parts, Lemma Q or Lemma U. (4) and (5) stand on them as the text has them.
> - **Of the author's files:** I read `t_graph.py`, and compared the quoted output lines with the output files (they match). I did not read `kb.py`, `t_pairs.py`, `t_k2.py`, `t_1225.py`, `sums_b.py`, `body.md` or `mk_result.py`.
> - **Not tested:**
>   - decorations of more than 34 elements;
>   - three exponents above 1 at once;
>   - a prime above 13 in Lemma Y⁺, or above 11 in Theorem P;
>   - the conditional statement of (6);
>   - anything in print.

The four changes that it required are made; they are listed, with what I took of its offered points, in the new last
section, §9 "Changes after the referee's report", each with its place, the old wording and the new wording. **The
referee has not yet read them.** §8 holds remarks of the referee that are not part of what is claimed. Read by no
person, not formalised, nothing searched in print (no network). The proofs stand on the text
````

**2. §4, "What is used", first bullet.** From: required by the referee, change 1 (its wording).
Old:
````
Its Lemma Q, Lemma U and the term H are NOT used by (1) to (5);
  (5) keeps H as the text has it.
````
New:
````
Its Lemma Q, Lemma U and the term H are not used by (1) to (4); (5) takes the prime parts f_p + h_p from Proposition S as they stand, and so rests on Lemma Q, Lemma U and the first text's Lemma E°.
````

**3. §1, (3), the statement of Lemma J.** From: required by the referee, change 2 (its wording; the sentence "This is at most (9/16)·f_p·f_q." keeps the old end of the display).
Old:
````
Then P(v_(d_1)(D*) new at d_1) ≤ max(1/2, (3/4)^(π−3))·f_p·f_q ≤ (9/16)·f_p·f_q.
````
New:
````
Then, for every π ∈ {p, q} with v_π(e) > v_π(d_1), P(v_(d_1)(D*) new at d_1) ≤ max(1/2, (3/4)^(π−3))·f_p·f_q. This is at most (9/16)·f_p·f_q.
````

**4. §1, (6), last sentence.** From: required by the referee, changes 3 (the digit) and 4 (the credit; its wording).
Old:
````
This is 1.0717·10^(−6) above referee B's squarefree number 0.660887297186; the
````
New:
````
This is 1.0716·10^(−6) above referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13; the
````

**5. §3, "The numbers", last words before the block.** From: required by the referee, change 4 (the same credit; its wording).
Old:
````
text's C_0, its bound 0.661842562 and referee B's 0.660887297186):
````
New:
````
text's C_0, its bound 0.661842562 and referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13):
````

**6. §1, after (6).** From: the instruction of the author of the brief (one sentence, in the words of its message).
Old:
````
> difference is exactly the patterns with three primes or more in which some prime has rank ≥ 2.
````
New:
````
> difference is exactly the patterns with three primes or more in which some prime has rank ≥ 2.
> Another instance (Road A) has returned a text that claims the hypothesis of (6) and more (its Theorem B: every pattern
> with a prime of rank 2 or more is paid for by the prime parts); it is with two referees and NOT yet refereed, I have
> not read it, and nothing here builds on it (by the message of the author of the brief that came with the referee's
> report, 28 November 2026).
````

**7. §1, (1), the sentence on where the bound is attained.** From: offered by the referee ("Attained"); taken after checking: the count is written out in 2.1 and recounted.
Old:
````
> Z_55 (1/32768, §3); on Z_77 the largest share met in my run equals the bound f_p f_q/32.
````
New:
````
> Z_55 (1/32768, §3); on Z_77 the largest share met in my run equals the bound f_p f_q/32. The bound is attained for
> every pair p < q, by the blocks (1, 2), (p − 1, q − 2) with 2p + q − 5 single elements (the referee's remark; the
> count is in 2.1, "Equality", and it is recounted on Z_35, Z_55, Z_65, Z_77, Z_91, Z_143: `t_attained.out`, §3).
````

**8. §2.1, the paragraph "Equality".** From: the same offered point: the count, written out by me.
Old:
````
columns), δ = 3, τ = 1, ι = 0, twelve single elements whose signs are fixed up to one common sign.
````
New:
````
columns), δ = 3, τ = 1, ι = 0, twelve single elements whose signs are fixed up to one common sign. In general, for
p < q (the referee's remark; the count is mine): let one row s_1 ≠ 0 and two columns, 0 among them, be one component K_1
and the other p − 1 rows and q − 2 columns the other, K_2 (the pairs inside K_1 and inside K_2 are empty and connect
them), and put one element at every pair whose row and column lie in different components, except (0, 0):
(q − 2) + 2(p − 1) − 1 = 2p + q − 5 elements. On E_0, by Step 2, the sum is u = λ_1 − λ_2 at the q − 2 pairs of the row
s_1 and −u at the others, and u = ±1: the signs are fixed up to one common sign. Conversely each of these two signings
has the additive form (with F(0, 0) = −u, which fixes v), α and β not constant: a new value at pq. By (Y1) it is of the
other parity: Σ_i (ρ_i − γ_i)λ_i = −λ_1 + (p − q + 1)λ_2 ≡ λ_1 − λ_2 = u, odd (p − q is even). So the share is
2·2^(−(2p+q−5)) = f_p f_q·2^(−(p−2)), the bound.
````

**9. §3, the heading of the counting step.** From: offered by the referee (the superset in `t_graph.py`); taken after checking with `t_graph2.py`.
Old:
````
**The counting step (a) of Lemma Y⁺ and (s1) to (s3)** (`t_graph.py`: all families of blocks):
````
New:
````
**The counting step (a) of Lemma Y⁺ and (s1) to (s3)** (`t_graph.py`: all families of blocks; this is a superset of
the families that graphs have, see the paragraph added after the block):
````

**10. §3, a new paragraph before "Corollary Y⁺ with two cells".** From: the same offered point, and the recount for "attained for every pair".
Old:
````
**Corollary Y⁺ with two cells** (`t_k2.py`
````
New:
````
*Added after the referee's report.* The referee's remark, in its words: "`t_graph.py` lists a superset of the graphs: it
allows blocks of several rows without columns, which no graph has. The claim holds on the superset. With graph
components only, the least deficits on (5, 7) are 0, 3, 5, 6, not "0, 3, 4, 5"." It is right (in a graph a component
without columns is one row, as (Y2) says). `t_graph2.py` lists the families with that restriction:

```
p, q = 5, 5: 100 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 4)), ((1, 1), (4, 4))]; smallest deficits [0, 3, 4, 5]; claim holds: True
p, q = 5, 7: 235 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 6)), ((1, 1), (4, 6))]; smallest deficits [0, 3, 5, 6]; claim holds: True
p, q = 7, 7: 643 families of graph components; deficit 0: [((0, 1), (1, 0), (6, 6)), ((1, 1), (6, 6))]; smallest deficits [0, 5, 8, 9]; claim holds: True
p, q = 5, 11: 809 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 10)), ((1, 1), (4, 10))]; smallest deficits [0, 3, 6, 9]; claim holds: True
p, q = 7, 11: 2805 families of graph components; deficit 0: [((0, 1), (1, 0), (6, 10)), ((1, 1), (6, 10))]; smallest deficits [0, 5, 9, 10]; claim holds: True
p, q = 5, 13: 1315 families of graph components; deficit 0: [((0, 1), (1, 0), (4, 12)), ((1, 1), (4, 12))]; smallest deficits [0, 3, 6, 9]; claim holds: True
```

And the equality of Lemma Y⁺ for six pairs p < q (`t_attained.py`; the decoration of 2.1, "Equality"):

```
Z_35: 12 elements (2p + q - 5 = 12); P(new) = 1/2048, P(new, other parity) = 1/2048; bound f_p f_q 2^-(p-2) = 1/2048; equal: True
Z_55: 16 elements (2p + q - 5 = 16); P(new) = 1/32768, P(new, other parity) = 1/32768; bound f_p f_q 2^-(p-2) = 1/32768; equal: True
Z_65: 18 elements (2p + q - 5 = 18); P(new) = 1/131072, P(new, other parity) = 1/131072; bound f_p f_q 2^-(p-2) = 1/131072; equal: True
Z_77: 20 elements (2p + q - 5 = 20); P(new) = 1/524288, P(new, other parity) = 1/524288; bound f_p f_q 2^-(p-2) = 1/524288; equal: True
Z_91: 22 elements (2p + q - 5 = 22); P(new) = 1/2097152, P(new, other parity) = 1/2097152; bound f_p f_q 2^-(p-2) = 1/2097152; equal: True
Z_143: 30 elements (2p + q - 5 = 30); P(new) = 1/536870912, P(new, other parity) = 1/536870912; bound f_p f_q 2^-(p-2) = 1/536870912; equal: True
```

**Corollary Y⁺ with two cells** (`t_k2.py`
````

**11. §2.4, first sentence of the proof of Theorem P.** From: offered by the referee ("Proof of Theorem P, first sentence"); taken.
Old:
````
an e with A_e > 0 or B_e > 0 is fully live for B°, the e with a
````
New:
````
an e with A_e > 0 or B_e > 0 is fully live for B° (directly if A_e > 0; if B_e > 0 it is fully live for B*, and then
for B° by fact (β)), the e with a
````

**12. §7, "Files", its end.** From: the new files.
Old:
````
(short first runs, kept); `body.md`, `mk_result.py` (this text and the program that puts the output lines into it);
`result.md`.
````
New:
````
(short first runs, kept); `body.md`, `mk_result.py` (the text as returned and the program that put the output lines into
it); after the referee's report: `t_graph2.py`, `t_attained.py`, `t_refdec.py` with their `.out` files, and
`edit_after_referee.py`, which makes `result.md` from the text as returned (`result.as-returned.md`, the copy kept by the
author of the brief, which I did not write) and writes §9 from the same strings; `result.md`.
````

**13. New §8** (remarks of the referee, in its words, marked as its own, unrefereed and not claimed, each with a note of mine).

**14. New §9** (this section).

**Changes after the referee's second look.** The referee read the text as changed above (`result.as-at-second-look.md`);
its second report is `../report-referee-b-2.md` ("passed with one replacement"). The following was changed, word for
word as it gives it, and nothing else. The copy of the old head inside item 1 above keeps its sentence "The referee has
not yet read them.": it is the record of the first change.

**S1. Head, the third quoted bullet of the referee's section 5, and its copy in item 1 of this section** (two places, the same replacement). From the referee, second look, its replacement.
Old:
````
> - **In the text:** I read "What is claimed", "What is used", §1, §3, §5 and §13.
````
New:
````
> - **In the text** [the referee's "the text" is the earlier text, `../../kodd/result.final.md`, not this one; this text it read whole, the proofs of its §2 line by line]**:** I read "What is claimed", "What is used", §1, §3, §5 and §13.
````

**S2. Head, "Status".** From the referee's second look (the sentence that its look made untrue), turned into the third person as the author of the brief gave it.
Old:
````
The referee has not yet read them.
````
New:
````
The referee read the changes at a second look and passed them with one replacement, which is made word for word; it has not read the text as it stands after that replacement.
````

**S3. §9, its first paragraph.** The same, for the second sentence that its look made untrue.
Old:
````
The referee has not read these changes.
````
New:
````
The referee read the changes at a second look and passed them with one replacement, which is made word for word; it has not read the text as it stands after that replacement.
````

**S4.** This list.
