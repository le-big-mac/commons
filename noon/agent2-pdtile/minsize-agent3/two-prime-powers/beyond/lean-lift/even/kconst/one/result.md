# Conjecture E: proved except in one shape (type EE at the first level of 3 with at least six elements in one of its two classes, and a second live level of 3); K_even < 1.2680 in general; a bound for composite divisors (28 November 2026, a fresh instance; road: lead 1 of `brief-kconst.md`)

**Errors found in the texts or in the brief.** One inaccuracy in the brief, none in the texts I used. The brief's table
of types and its sentences on Z_9 ("every decoration of 4 to 11 elements on Z_15", "On Z_9 with 8 and 10 elements: …
OO 3/128 at 9") rest on `ktype.py`, which runs over the residues 1, …, n − 1 only: decorations containing the
element 0 are left out. With 0 allowed entries are exceeded: {0, 0, 1, 2, 4, 5, 7, 8} on Z_9 has 8 elements, is of
type OO, and d = 9 adds 1/32 > 3/128 to K_same (`extras.out`; the two zeros shift every value and change no count,
so this is {1, 2, 4, 5, 7, 8} with 6 elements); and, found by the referee, {0, 0, 0, 1, 3, 4, 6, 7} on Z_9 has 8
elements, is of type mixed, and d = 9 adds 1/16, where the row of `ktype-more.out` has 0 (`after_referee.out`; I had
this decoration without its zeros, 5 elements, in `extras.out`, and did not see that three zeros make it a row of the
table). No result of the brief or of mine depends on it.

**Status.** Not formalised; read by no person. One fresh instance, briefed as a
referee by the author of the brief, has read the text as it was returned (`../report-referee-one.md`; the returned
text is kept as `../one-result.as-returned.md`). By its report: "I found no gap, no wrong number and no decoration
that breaks a bound. Every proof in §1 to §7c was read line by line and each computation inside a proof redone by
hand"; of the sums, "Every number of §6a, §6b, §7b, §7c is confirmed as an upper bound; each is 5.6 to 5.9·10⁻⁵ above
my value, which is the text's tail allowance" (a program of another method, which does not use the first text's
tail); the constants and the exact values quoted were recomputed; and the lemmas, the weights of every shape and
the shapes were tested on 2,111,047 decorations of its own, counted once in each of its 35 runs (the runs overlap; at least 1,922,897 are distinct), with no failure. It required two changes, none to a
result, and offered two; what was done is in §11. Not checked by it, in its words: the first text and the text on
the limits were read whole by it and not refereed by it ("neither refereed"), of the second text it read "lines 75
to 194"; the first text's tail "not
rechecked; my sums do not need it"; "his test programs and their random-run outputs not read; none of his programs
run"; "Lemma P′ for p ≥ 13 (no case at all), for p = 11 beyond three hand-built decorations with one cell, for p = 7 beyond one cell and two cases with two cells, and for k ≥ 4 (4,310 cases, none positive); Lemma R on Z_35 and beyond is not exhaustive from the
definitions"; print: "nothing searched, no network; I cannot say whether Lemma R is known"; the brief's record on Z_2835 was not
recomputed. The changes of §11 were made after its report. The referee read them at a second look
(`../report-referee-one-2.md`, Part I) and, by that report, passed the text as it then stood; it required two
replacements in this paragraph, both caused by sentences of its own first report (the count of its decorations
and the reach of its tests of Lemma P′), and offered the clause on Z_2835; they are made here word for word, and it
has not read them as made. (So the sentence "no referee has read the text since" at the head of §11 describes the
text before that second look.) The work began at 08:32 UTC and the text was closed at
09:36 UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′, §7b and §7c were found after 09:05 and were the
least reread by me. The proofs are by hand. The constants are
sums over patterns in exact fractions (patterns with N(d*) ≤ 61, or ≤ 33 and the first text's weights beyond), plus
the first text's bound 5.5·10^(−5) for the patterns with N ≥ 63 (its §4) and its constant 17/128 (its Lemma E′).
Every lemma was tested by exact counts over all signings with programs written here from the definitions (§8); no
failure. Nothing was searched in print (no network). Outside facts used, from memory: cyclotomic fields of coprime
orders are linearly disjoint (φ(ab) = φ(a)φ(b)); Hölder's inequality for three and for four sequences. No theorem on vanishing
sums of roots of unity is used.

## What is claimed

D is a decoration of r elements on Z_L (L odd), B is D with one element 0 added, v_d (d | L) is the integer with
Q_ε(ζ_d) = −v_d when there is one. For d > 1: g = rad(d), d₀ = d/g, a **cell** of d is a class modulo d₀ occupied by
B, the **zero cell** is the class of 0 (always a cell), k(d) is the number of cells. **v_d is new at d** if v_d
exists and v_d ≠ v_(d/p) for every prime p | d (v_(d/p) not existing counts as different). A value that the brief
credits to d (met at d and at no smaller divisor) is new at d. Live levels, fully live divisors, ranks and patterns
are those of the first text (`../root/one/result.md`, §1, §4), for the multiset B.

> **Lemma C (composite divisors; any D, any d > 1).**
> P(v_d is new at d) ≤ 2^(−(k(d)−1)) · ∏ over the primes p | d of 2^(−(p−2)).
> (More: if some signing has v_d new at d, then P(v_d exists) is at most this number.) So 15 costs 1/16, 21: 1/64,
> 35: 1/256, 105: 1/512 (the first text counts 1/8, 1/32, 1/32, 1/32); all four are attained (the fourth, as the
> referee saw, by the twelve elements on Z_105 with one element in each nonzero class modulo 3, 5 and 7).
>
> **Lemma R (rank).** Let g be odd and squarefree, ω a primitive g-th root of unity, O a nonempty set of residues
> modulo g, and A(O) the set of primes p | g such that some rational relation Σ_(y ∈ O) a_y ω^y = 0 has a nonzero
> p-common value (§1). Then dim_Q span{ω^y : y ∈ O} ≥ 1 + Σ over p ∈ A(O) of (p − 2).
>
> **Lemma E° (prime powers with the parity).** For d = p^i: P(v_d new at d, v_d ≡ r mod 2) ≤ 2^(−(k(d)−1))·4^(−(p−2));
> ≤ 17/128 if p = 3 and k(d) = 1. (The first text's Lemmas E, E′ for decorations.) **Lemma E5:** for d = 5^i of
> pattern 5 the bound is 257/32768. **Lemma E9:** if n_1, n_2 ≥ 2 are even, for d = 3^i of pattern 9 it is 17/512.
>
> **Lemma P′ (a composite d with the parity; type EE).** Let the numbers n_1, n_2 of elements of D that are ≡ 1, 2
> (mod 3) be even, p ≥ 5 a prime, d = 3·p^j | L, k = k(d). Then
> P(v_d new at d, v_d ≡ r mod 2) ≤ 2^(−(k−1))·max( (5 + 4(k−1))·4^(−(p−1)), [k ≥ 2]·4^(−(p−2))/2 ) ≤ 5·4^(−(p−1)).
> (For d = 15: 5/256 against the 1/16 of Lemma C, which is attained in the parity of r in types OO and mixed.)
>
> **Theorem 1.** K_even < 1.267958. (Before: 1.5916.) By Theorem L: lim β(m)·√m < 1.0117 along even m (before: 1.2699).
>
> **Theorem 2 (Conjecture E, shape by shape).** Let 3^(i₁) be the first live level of 3 for B, if there is one, and
> k₃ the number of cells of 3^(i₁). Then K_same(D) is less than
> (0) 1.014671 if 3 has no live level (in particular if 3 ∤ L);
> (1a) 1.223051 if the level 3^(i₁) is silent: no signing has v_(3^(i₁)) existing with the parity of r (in particular
> if both classes 1, 2 modulo 3 are occupied and n_1, n_2 are not both even: types OO and mixed);
> (1c) 1.248953 if k₃ ≥ 2;
> (1b) 1.267958 in the remaining shape (k₃ = 1, not silent; then all of D is ≡ 0 modulo 3^(i₁−1), and after
> division by 3^(i₁−1) both n_1, n_2 are even and at least 2). In this shape: 1.233630 if 3 has no second live level;
> 1.252332 if n_1, n_2 ≤ 4 after the division (pairs or fours at the first level of 3; §7b, §7c). Either condition
> alone is enough.
> **So K_same(D) < 1.2524 < √(π/2) = 1.253314… for every decoration except those of shape (1b) that have a second
> live level of 3 and n_1 ≥ 6 or n_2 ≥ 6**; in particular Conjecture E holds, with C = 1.2337, for every decoration
> on Z_L with 9 ∤ L, and with C = 1.1767 for squarefree L.

**Not proved: Conjecture E itself.** Left: shape (1b) with at least two live levels of 3 and at least six
elements in one of the two classes at the first level. There the bound is 1.267958, too large by 0.0147. (The
decorations of shape (1b) named in the brief and in the first text's §8 have n_1, n_2 ≤ 4, so the theorem covers
them: the fours on Z_3, the overlay on Z_15 and the records on Z_135 and Z_2835 by `brief_decs.out`, the chains with
pairs at 1 and 2 by their descriptions.)

> **Missing statement (M).** If n_1, n_2 ≥ 2 are even, then for every d = 3·5^j | L:
> P(v_d new at d, v_d ≡ r mod 2) ≤ 1/256. (Lemma P′ has 5/256; the largest value met in the tests is 1/512.)
> With (M) the sum of shape (1b) falls to 0.252333 and **Conjecture E follows with C = 1.2524.** (It is needed only
> when n_1 ≥ 6 or n_2 ≥ 6; for n_1, n_2 ≤ 4 see §7b and §7c.) Equally good: any other gain of
> 0.0147 in that shape, for instance at the patterns 27 and 45 (weights 1/64 each; see §9).

**Whose is what.**
- *From the brief:* the setting, decorations, V, K_same, Conjecture E, the data. *Lead 1* (types at 3; a bound for
  composite fully live d that keeps a factor; "needs a full cell with a common value other than 0 for every prime
  of d"), used and changed: the factor kept for a composite d is one factor 2^(−(p−2)) for EVERY prime of d (Lemma
  C), and it comes from a rank bound (Lemma R), not from a count of cells; a parity factor for composite d holds
  only by type (Lemma P′); and the types are read at the first live level of 3, with the number of cells there
  (shapes (1a), (1b), (1c)), not from n_1, n_2 alone. *Lead 2's* slicing statement ("believed; check it") is the
  form for a whole decoration, with v, of the second text's statement (1) (next item but one); here it is used inside
  a cell, for one prime of a squarefree order: (1.2), (1.3). Leads 3, 4, 5 are not used.
- *From the first text* (`../root/one/result.md`, refereed), as they stand: patterns, G(d*), N(d*), the tail bound
  of its §4 (the patterns with N(d*) ≥ 63 have Σ 2^(−(N−2)) < 5.5·10^(−5)), its product formula for counting
  patterns, its Lemma E′ (17/128), the numbers c_r and c*_r with c*_r ≤ 1/4, decreasing from r = 4 on. Its Lemma E is
  proved again here (Lemma E°), sorted differently.
- *From the second text of the night before* (`../quarter/two/result.md`, refereed): its Lemma 1 (cells) and its
  statement (1) for a cell seen through a prime (the first text's (T1), (T2)): §1's (1.1) to (1.3) are these, with v
  added at the zero cell; the argument of its Lemma 2 (descent): Lemma N here is that argument with "every common
  value 0" in place of "no cell p-full"; its Lemma 5 (a fully live d has
  at least G(d*) cells; I use its proof, the count of occupied classes N_k ≥ N_(k−1) + p − 1 at a live level, once
  more in §6b) and that different fully live d have different patterns. For the multiset B.
- *From Theorem L:* only the translation of K_even into β(m) in Theorem 1.
- *Mine:* Lemmas R, C, E5, E9, P′, S and §7b, the shapes, the sums, Theorems 1 and 2, programs and tests; of Lemma N
  only its form for decorations (the hypothesis on the common values, v at the zero cell). Not searched in print.

## 1. Setting: cells, relations, slices

Fix d | L, d > 1, g = rad(d), d₀ = d/g, ζ a primitive d-th root of unity, ω = ζ^(d₀) (a primitive g-th root). An
element b of D lies in the cell c = b mod d₀ (0 ≤ c < d₀) and has a place y = ((b mod d) − c)/d₀ ∈ Z_g in it; n^c_y is
the number of elements of D at place y of cell c and s^c_y their signed sum. So Q_ε(ζ) = Σ_c ζ^c · Σ_(y ∈ Z_g) s^c_y ω^y.

(1.1) 1, ζ, …, ζ^(d₀−1) is a basis of Q(ζ) over Q(ω): ζ is a root of X^(d₀) − ω and [Q(ζ) : Q(ω)] = φ(d)/φ(g) = d₀.

Let K_g = { a ∈ Q^(Z_g) : Σ_y a_y ω^y = 0 } (the same for every primitive ω). By (1.1), for v ∈ Q:

(1.2) Q_ε(ζ) = −v iff s^c ∈ K_g for every cell c ≠ 0 and s^0 + v·δ_0 ∈ K_g (δ_0 the unit vector at the place 0).

Write κ^c for these vectors (κ^c = s^c for c ≠ 0, κ^0 = s^0 + v·δ_0). The elements of D at place 0 of the zero cell
(those ≡ 0 mod d) only move v.

**Slices.** Let p be a prime of g and g′ = g/p. Identify Z_g = Z_p × Z_(g′) and write ω = η·θ with η, θ of orders p,
g′ (η = ω^e, θ = ω^(e′), e ≡ 1 mod p, e ≡ 0 mod g′, e′ ≡ 0 mod p, e′ ≡ 1 mod g′), so that ω^y = η^x θ^(y′) for
y = (x, y′). For a ∈ Q^(Z_g) put σ_x(a) = Σ_(y′) a_(x,y′) θ^(y′) ∈ Q(θ), the value of the slice x. Then Σ_y a_y ω^y =
Σ_x η^x σ_x(a). Since [Q(θ)(η) : Q(θ)] = φ(g)/φ(g′) = p − 1, the minimal polynomial of η over Q(θ) is
1 + X + … + X^(p−1), and so

(1.3) a ∈ K_g iff σ_0(a) = σ_1(a) = … = σ_(p−1)(a). This common element of Q(θ) is the **p-common value** w_p(a).

(For g = p: θ = 1 and σ_x(a) = a_x; for a prime power d this is the first text's "flat cell with common value".)

(1.1) and (1.2) are the second text's Lemma 1 (cells), with v added at the zero cell, and (1.3) is its statement (1)
for a cell seen through a prime; the first text quotes them as (T1), (T2). Of this text are only the notation
(places, K_g, κ^c) and the name "p-common value".

## 2. Lemma N: a new value needs, for every prime, a cell with a common value other than 0

**Lemma N.** Let Q_ε(ζ_d) = −v and let p be a prime of d with w_p(κ^c) = 0 for every cell c of d. Then
Q_ε(ζ_(d/p)) = −v, that is, v_(d/p) = v_d.

*Proof.* ζ^p is a primitive (d/p)-th root of unity, and Q_ε(ζ^p) = Σ_c ζ^(pc) Σ_y s^c_y ω^(py). With y = (x, y′):
ω^(py) = η^(px) θ^(py′) = τ(θ^(y′)), where τ is the automorphism θ ↦ θ^p of Q(θ) (p does not divide g′). So
Σ_y s^c_y ω^(py) = Σ_x τ(σ_x(s^c)). For c ≠ 0 every σ_x(s^c) = w_p(κ^c) = 0. For c = 0: σ_x(s^0) = σ_x(κ^0) − v·[x = 0]
= −v·[x = 0], and the sum is τ(−v) = −v. So Q_ε(ζ^p) = −v, and the same at every primitive (d/p)-th root because −v
is rational. ∎

This is the argument of the second text's Lemma 2 (descent). There the hypothesis is that no cell of d is p-full, so
that every σ_t of every cell is 0; here it is that every common value is 0, with v at the zero cell. Its proof goes
through the cells of d/p, this one through ζ^p.

So if v_d is new at d, then for every prime p | d some cell c has w_p(κ^c) ≠ 0. Such a cell has all its p slices
occupied (in B: the slice 0 of the zero cell holds the element 0), so d is fully live for B, and v_p(d) is a live
level of p.

## 3. Lemma R

For a nonempty O ⊆ Z_g (g odd, squarefree; g = 1 allowed, Z_1 = {0}) put rk_g(O) = dim_Q span{ω^y : y ∈ O}
= #O − dim(K_g ∩ Q^O), and A(O) = { p | g : some a ∈ K_g ∩ Q^O has w_p(a) ≠ 0 }.

**Lemma R.** rk_g(O) ≥ 1 + Σ_(p ∈ A(O)) (p − 2).

*Proof.* By induction on the number of primes of g. If A(O) is empty the claim is rk ≥ 1, true since O is not
empty; this covers g = 1. Let p ∈ A(O), g′ = g/p, and in the notation of §1 let O_x = { y′ : (x, y′) ∈ O },
U_x = span_Q{θ^(y′) : y′ ∈ O_x} ⊆ Q(θ), u_x = dim U_x, M = ∩_x U_x, m = dim M, O′ = ∪_x O_x ⊆ Z_(g′).

(i) rk_g(O) = Σ_x u_x − m. The map ⊕_x U_x → Q(ω), (t_x) ↦ Σ_x η^x t_x, has image span{ω^y : y ∈ O}, and by (1.3)
its kernel is { (t, …, t) : t ∈ M }.

(ii) m ≥ 1. A relation a on O with w_p(a) = w ≠ 0 has σ_x(a) = w for every x, and σ_x(a) ∈ U_x; so w ∈ M.

(iii) rk_g(O) ≥ rk_(g′)(O′) + (p − 2). Adding the spaces U_x one at a time, each new one meets the sum of the
earlier ones in at least M, so dim Σ_x U_x ≤ Σ_x u_x − (p − 1)m. Hence Σ_x u_x − m ≥ dim Σ_x U_x + (p − 2)m, and
Σ_x U_x = span{θ^(y′) : y′ ∈ O′} has dimension rk_(g′)(O′).

(iv) A(O) ∖ {p} ⊆ A(O′). Let q ∈ A(O), q ≠ p, and a ∈ K_g ∩ Q^O with w_q(a) ≠ 0. Put g″ = g′/q, Z_(g′) = Z_q × Z_(g″),
θ = η_q·θ″, and for x ∈ Z_p, z ∈ Z_q let e_(x,z) = Σ_(y″) a_(x,z,y″) θ″^(y″). The slice z of a in the direction of q
is the function (x, y″) ↦ a_(x,z,y″) on Z_p × Z_(g″), and its value (at the root η·θ″ of order g/q) is Σ_x η^x e_(x,z);
this is w_q(a) ≠ 0, so e_(x,z) is not the same for all x (else the sum would be e·Σ_x η^x = 0). Take x, x′ with
e_(x,z) ≠ e_(x′,z), and b = (slice x of a) − (slice x′ of a) ∈ Q^(Z_(g′)). Then b is supported on O_x ∪ O_(x′) ⊆ O′;
Σ_(y′) b_(y′) θ^(y′) = σ_x(a) − σ_(x′)(a) = 0 by (1.3), so b ∈ K_(g′) ∩ Q^(O′); and the slice z of b in the direction
of q has the value e_(x,z) − e_(x′,z) ≠ 0, so w_q(b) ≠ 0 and q ∈ A(O′).

By the induction hypothesis for g′ and O′, and (iii), (iv):
rk_g(O) ≥ (p − 2) + 1 + Σ_(q ∈ A(O′)) (q − 2) ≥ 1 + Σ_(q ∈ A(O)) (q − 2). ∎

Equality holds for the union of the subgroups of orders p ∈ A (1 + Σ(p − 1) points, one relation for each p).

## 4. Lemma C

*Proof of Lemma C.* For a cell c ≠ 0 let O_c = { y : n^c_y > 0 } (not empty); for the zero cell let O_0 =
{ y ≠ 0 : n^0_y > 0 } and O_0* = O_0 ∪ {0}. The cells carry disjoint sets of signs, and inside a cell the sums s^c_y at
different places are independent; each takes any one value with probability at most c_(n^c_y) ≤ 1/2.

*A cell c ≠ 0.* By (1.2) the event needs s^c ∈ W_c := K_g ∩ Q^(O_c), a subspace of Q^(O_c) of dimension
δ = #O_c − rk_g(O_c). There is a set J of δ places such that the projection W_c → Q^J is one to one; given the sums
at the places of J, at most one point of W_c is possible, so P(s^c ∈ W_c) ≤ 2^(−(#O_c − δ)) = 2^(−rk_g(O_c)).

*The zero cell.* The event needs s^0 + v·δ_0 ∈ W_0 := K_g ∩ Q^(O_0*) for some v, so the vector (s^0_y)_(y ∈ O_0) must
lie in the image of W_0 under the map that forgets the place 0. That map is one to one on W_0 (a multiple of δ_0 in
K_g is 0), so as before the probability is at most 2^(−(#O_0 − dim W_0)) = 2^(−(rk_g(O_0*) − 1)).

So P(v_d exists) ≤ 2^(−E), E = Σ_(c ≠ 0) rk_g(O_c) + rk_g(O_0*) − 1. If some signing has v_d new at d, then by Lemma N
every prime p | d has a cell c with w_p(κ^c) ≠ 0, and κ^c is a relation supported on O_c (on O_0* for the zero
cell): p ∈ A(O_c), or p ∈ A(O_0*). By Lemma R, rk_g(O_c) ≥ 1 + Σ_(p ∈ A(O_c)) (p − 2) for each of the k − 1 cells c ≠ 0
and rk_g(O_0*) − 1 ≥ Σ_(p ∈ A(O_0*)) (p − 2); every prime of d occurs at least once, so E ≥ (k − 1) + Σ_(p | d) (p − 2). ∎

## 5. Prime powers with the parity: Lemmas E°, E5, E9

Let d = p^i. By (1.2), (1.3): v_d exists iff every cell c ≠ 0 is flat (s^c_y = u_c for all y ∈ Z_p) and in the zero cell
s^0_y = w for all y ≠ 0; then v = w − s^0_0. The common values are u_c and w. Parities: n^c_y ≡ u_c for all y, so a
cell c ≠ 0 has |c| ≡ p·u_c ≡ u_c elements; n^0_y ≡ w for y ≠ 0, so the zero cell has ≡ n^0_0 elements of D. Hence
r ≡ n^0_0 + F_o, where **F_o is the number of cells c ≠ 0 with an odd number of elements**, and v ≡ w + n^0_0:

(5.1) v_d ≡ r (mod 2) iff w ≡ F_o (mod 2).

Bounds for one cell (P_n(u) the probability that n signs add up to u; c*_n = max_(u ≠ 0) P_n(u) ≤ 1/4 for even n ≥ 2):
a cell c ≠ 0 is flat with probability a_c ≤ 1/2, and a_c ≤ 2^(−(p−1)) if it is full; flat with a value u ≠ 0 of even
parity with probability x_c ≤ 4^(−(p−1)) (all p classes even and at least 2, one class left out in the sum over u);
the zero cell is flat with probability a_0 ≤ 1, a_0 ≤ 2^(−(p−2)) if its p − 1 nonzero classes are occupied, and flat
with an even w ≠ 0 with probability x_0 ≤ 4^(−(p−2)).

*Proof of Lemma E°. F_o odd.* Then w is odd, the zero cell has its nonzero classes occupied, the F_o ≥ 1 odd cells are
full: P ≤ 2^(−(p−2))·2^(−(p−1)F_o)·2^(−(k−1−F_o)) = 2^(−(k−1))·2^(−(p−2)(F_o+1)) ≤ 2^(−(k−1))·4^(−(p−2)).

*F_o even, F_o ≥ 2.* P ≤ 2^(−(p−1)F_o)·2^(−(k−1−F_o)) = 2^(−(k−1))·2^(−(p−2)F_o) ≤ 2^(−(k−1))·4^(−(p−2)).

*F_o = 0.* All cells are even and w is even; by Lemma N a new value needs a common value other than 0. With b_c the
probability that the cell c is flat with value 0, P(all flat, not all values 0) = ∏a_c − ∏b_c ≤ Σ_c x_c·∏_(c′ ≠ c) a_(c′)
(x_c = a_c − b_c). Let F′ be the number of cells c ≠ 0 with x_c > 0 (they are full) and f_0 = 1 if x_0 > 0 (then the
zero cell has its nonzero classes occupied), else 0. The term of the zero cell is at most
4^(−(p−2))·2^(−(p−1)F′)·2^(−(k−1−F′)), and each of the F′ others at most 4^(−(p−1))·a_0·2^(−(p−1)(F′−1))·2^(−(k−1−F′))
with a_0 ≤ 2^(−(p−2)f_0). Together:

  P ≤ 2^(−(k−1))·2^(−(p−2)F′)·( f_0·4^(−(p−2)) + F′·2^(−(p−1))·2^(−(p−2)f_0) ).

For f_0 = 0 (then F′ ≥ 1): F′·2^(−(p−2)F′) ≤ 2^(−(p−2)), so P ≤ 2^(−(k−1))·2^(−(2p−3)). For f_0 = 1:
P ≤ 2^(−(k−1))·4^(−(p−2))·2^(−(p−2)F′)·(1 + F′/2) ≤ 2^(−(k−1))·4^(−(p−2)), since 1 + F′/2 ≤ 2^(F′) ≤ 2^((p−2)F′).

For p = 3 and k = 1 the event is "s_1 = s_2 = w, w ≠ 0 even" in the zero cell, of probability Σ_(w ≠ 0) P_a(w)P_b(w)
≤ 17/128 for even a, b (the first text's Lemma E′, with its proof). ∎

*Proof of Lemma E5.* d = 5^i of pattern 5. If k ≥ 2, Lemma E° gives 2^(−1)·4^(−3) = 256/32768. If k = 1 the event is
"s_1 = s_2 = s_3 = s_4 = w, w ≠ 0 even" in the zero cell (F_o = 0), of probability Σ_(w ≠ 0) ∏_(y=1..4) P_(n_y)(w) ≤
∏_y (Σ_(w ≠ 0) P_(n_y)(w)⁴)^(1/4) (Hölder) ≤ max over even n ≥ 2 of h(n), h(n) := Σ_(w ≠ 0) P_n(w)⁴. For n ≥ 12:
h(n) ≤ (c*_n)³ ≤ (c*_12)³ = (99/512)³ < 0.00723; for n ≤ 10 exactly: h(2) = 1/128, h(4) = 257/32768 = 0.007843…, then
smaller (`consts.out`). ∎

*Proof of Lemma E9.* n_1, n_2 ≥ 2 even, so level 1 of 3 is live with one cell, and d = 3^i is the second live level.
Its cells: the zero cell, at least one cell inside D_1 (the elements ≡ 1 mod 3) and one inside D_2. If k ≥ 4,
Lemma E° gives 2^(−3)/4 = 16/512. If k = 3 the cells are the zero cell, D_1 and D_2; both have an even number of
elements, so F_o = 0 and all classes are even. With a_c, b_c, x_c as above: P ≤ a_0a_1a_2 − b_0b_1b_2 =
x_0·a_1a_2 + b_0·(x_1a_2 + b_1x_2). Here x_0 ≤ 17/128 (Lemma E′; x_0 = 0 unless both nonzero classes of the zero cell
are occupied, and then b_0 ≤ 1/4); a side cell that is not full has x = 0 and a ≤ 1/2; a full one, with classes
α, β, γ ≥ 2: a = Σ_u P_αP_βP_γ ≤ c_α·c_(β+γ) ≤ (1/2)(3/8) = 3/16 and x ≤ c*_α·Σ_(u ≠ 0) P_βP_γ ≤ (1/4)(17/128) = 17/512.
No side cell full: P ≤ (17/128)/4 = 17/512. One full: P ≤ x_0·(3/16)(1/2) + b_0·(17/512)(1/2), which is at most
17/1024 if x_0 = 0 and at most 51/4096 + 17/4096 = 17/1024 if x_0 > 0. Both full: P ≤ (17/128)(9/256) + 2·(17/512)(3/16)
= 561/32768 < 17/512. ∎ (17/512 is attained: {1,1,2,2} with 3·{1,1,1,1,2,2,2,2} on Z_9.)

## 6. The sums

K_same(D) = 1 + Σ_(d > 1) P(v_d exists, v_d ≡ r, v_d met at no smaller divisor) ≤ 1 + Σ_(d > 1) P(v_d new at d, v_d ≡ r).
Only fully live d (for B) have a positive term (§2). Such a d has a pattern d*, k(d) ≥ G(d*) (the second text's
Lemma 5), and different d have different patterns. By Lemmas C and E° the term of d is at most the **base weight**

  ω(d*) = 2^(−(G−1))·∏_(p | d*) 2^(−(p−2)) (two primes or more), 2^(−(G−1))·4^(−(p−2)) (prime powers), 17/128 for the pattern 3
  (for d of pattern 3 with k ≥ 2 cells the bound is 2^(−(k−1))/4 ≤ 1/8 < 17/128), 257/32768 for the pattern 5 (Lemma E5).

Each weight is at most the first text's 2^(−(N(d*)−2)), N = G + P − 1, so the patterns with N ≥ 63 add less than
5.5·10^(−5), in any subfamily. `sums.py`, `sums2.py` sum the patterns with N ≤ 61 by the first text's product formula
with weights (pattern 5 still at 1/64 there), checked against a plain list for N ≤ 19; with the first text's
weights the same program gives its numbers 1.191896, 0.834228, 0.233808. `sums3.py` lists the 16,581 patterns with
N ≤ 33 one by one, with the weights of each shape, and bounds those with 35 ≤ N ≤ 61 by the first text's weights
(2.4·10^(−6) in all). Exact fractions; decimals rounded up.

**6a. Without shapes** (`sums2.out`; pattern 5 at 1/64): all patterns < 0.363642 (prime powers 0.233809 as in the
first text; composites 0.129778, there 0.357668 by my program for N ≤ 61 and below 0.357724 with its tail); all but the pattern 3: < 0.230830; rank of 3 at most 1: < 0.241409;
without the prime 3: < 0.022450; squarefree patterns: < 0.235296, and < 0.176688 with Lemma P′ (k = 1) for the
patterns 3p. So already: K_even < 1.363642, and K_same(D) < 1.241409 whenever 3 has at most one live level.

**6b. The four shapes** (`sums3.out`). Let 3^(i₁) be the first live level of 3 and k₃ its number of cells.

| shape | weights changed from the base | sum | K_same(D) < |
|---|---|---|---|
| (0) no live level of 3 | patterns with 3 absent | < 0.014671 | 1.014671 |
| (1a) 3^(i₁) silent | pattern 3 absent | < 0.223051 | 1.223051 |
| (1b) k₃ = 1, not silent | 9: 17/512; 3p (ranks 1, 1; p ≥ 5): 5·4^(−(p−1)) | < 0.267958 | 1.267958 |
| (1b) and no second live level of 3 | base weights, ranks of 3 at most 1 | < 0.233630 | 1.233630 |
| (1b) and n_1 = n_2 = 2 | as (1b), and 3: 1/8; 15 (ranks 1, 1): 3/256 (§7b) | < 0.252332 | 1.252332 |
| (1b) and (n_1, n_2) = (4, 4) | as (1b), and 3^j, j ≥ 2: times 9/16 (§7c) | < 0.244316 | 1.244316 |
| (1b) and (n_1, n_2) = (4, 2), (2, 4) | as (1b), and 3: 1/8; 3^j, j ≥ 2: times 3/4 (§7c) | < 0.246636 | 1.246636 |
| (1c) k₃ ≥ 2 | every pattern with 3: G replaced by max(G, G₃ + 1); pattern 3: 1/8 | < 0.248953 | 1.248953 |

(G₃ = 1 + 2(j₃ − 1), j₃ the rank of 3. The largest terms of (1b): 3: 17/128; 9: 17/512; 15: 5/256; 27, 45: 1/64;
5: 257/32768; 81, 35, 63, 75, 135, 225, 675: 1/256. The sum given for "(1b) and no second level" is the base sum over ranks of 3
at most 1, which is larger than needed.)

*Why the weights hold.* (0): a fully live d has only live levels (§2). (1a): a d of pattern 3 is 3^(i₁). **Criterion
for silence:** with n′, n″ the numbers of elements in the two nonzero classes of the zero cell of 3^(i₁) and F_o the
number of its other cells with an odd number of elements, the level is silent if n′ ≢ n″ (mod 2) or n′ ≡ n″ ≢ F_o
(v exists only if s_1 = s_2 = w, so n′ ≡ n″ ≡ w; then (5.1)); if both classes 1, 2 modulo 3 are occupied, i₁ = 1,
k₃ = 1, F_o = 0, and the level is silent exactly in the types OO and mixed. (1b): k₃ = 1 means that all of D is ≡ 0
modulo 3^(i₁−1); dividing D by t = 3^(i₁−1) leaves the set V_ε unchanged for every signing (Q_D(ζ) = Q_(D/t)(ζ^t), and
ζ ↦ ζ^t maps the L-th roots of unity onto the (L/t)-th), so K_same is unchanged, and the whole argument is applied
to the divided decoration, whose live levels of 3 are those of D lowered by i₁ − 1: let i₁ = 1; then both classes
are occupied, and "not silent" gives n_1, n_2 even, hence ≥ 2. Lemma E9 is the pattern 9;
a d with ranks (1, 1) of 3 and p is 3·p^j, and Lemma P′ bounds it by 5·4^(−(p−1)) for every k. (1c): the number of
occupied classes of B modulo 3^(i₁−1) is k₃, and it grows by at least 2 at every live level (the second text's proof
of its Lemma 5); a fully live d with 3 | d has v_3(d) ≥ i₁ and contains a cell in every occupied class modulo
3^(v_3(d)−1); so k(d) ≥ k₃ + 2(j₃ − 1) ≥ G₃ + 1. For d = 3^(i₁) itself Lemma E° gives 2^(−(k₃−1))/4 ≤ 1/8.

*Proof of Theorems 1 and 2.* Every decoration has one of the shapes (0), (1a), (1b), (1c) (silent ones with k₃ ≥ 2
have two); the largest sum is that of (1b). If 9 ∤ L, level 1 is the only level of 3, so the shape is (0), (1a) or
(1b) without a second level. If L is squarefree, every d has one cell and all ranks are 1: in type EE the sum is
< 0.176688 (Lemma P′ with k = 1), otherwise the pattern 3 is absent (if one of the classes 1, 2 is empty, level 1 is
not live). ∎

## 7. Lemma P′: d = 3·p^j in type EE

*Proof.* g = 3p, the cells are the classes modulo p^(j−1), and in each cell the places are (i, x) ∈ Z_3 × Z_p, where I
take for i the residue of the element modulo 3 (an affine change of the first coordinate of the place, which keeps
the place 0 of the zero cell). By (1.2), (1.3), twice, v exists iff every κ^c has the form κ^c_(ix) = f^c_i + g^c_x with
integers f^c_i, g^c_x. For a cell put φ^c_i := f^c_i + Σ_x g^c_x (mod 2) (it does not change when a constant is moved
from f to g, p being odd). The row i of κ^c adds up to p·f^c_i + Σ_x g^c_x ≡ φ^c_i, and it is ≡ the number of elements of
the cell that are ≡ i (mod 3), plus v for the row 0 of the zero cell. So Σ_c φ^c_i ≡ n_i for i = 1, 2 and
Σ_c φ^c_0 ≡ n_0 + v ≡ r + v + n_1 + n_2. With n_1, n_2 even:

(7.1) v ≡ r (mod 2) iff Σ_c φ^c = (0, 0, 0) in F_2³.

Call a cell *constant* if φ^c is (0,0,0) or (1,1,1), that is, if f^c_0 ≡ f^c_1 ≡ f^c_2 (mod 2). For c ≠ 0, φ^c is decided by
D. By (7.1) the cells that are not constant number 0 or at least 2 (one such vector plus constant vectors is not 0).
The p-common value of κ^c is Σ_i f^c_i ξ^i (ξ of order 3), which is 0 iff f^c is constant as a function; the 3-common
value is 0 iff g^c is constant.

*All cells constant.* In a constant cell every column x has its three sizes n_(0x), n_(1x), n_(2x) of one parity (the
place 0 of the zero cell apart), and a := f_1 − f_2, b := f_0 − f_1 are even. v_d ≠ v_(d/p) needs a cell with f^c not
constant (Lemma N). For the zero cell, this has probability at most 5·4^(−(p−1)):
 - a ≠ 0: s_(1x) − s_(2x) = a in all p columns; these are independent sums of m_x = n_(1x) + n_(2x) signs, m_x even, each equal
   to a given a ≠ 0 with probability at most c*_(m_x) ≤ 1/4: Σ_(a ≠ 0) ∏_x P_(m_x)(a) ≤ 4^(−(p−1)).
 - a = 0, b ≠ 0: in each of the p − 1 columns x ≠ 0, s_(0x) − b = s_(1x) = s_(2x), of probability
   π_x(b) = Σ_u P_(n_0x)(u + b)·P_(n_1x)(u)·P_(n_2x)(u) ≤ 1/4 (if n_(1x) = n_(2x) = 0 it is P_(n_0x)(b) ≤ c* ≤ 1/4; if exactly one of them
   is 0, u = 0 and it is at most P_(n_0x)(b)/2 ≤ 1/8; if both are positive and n_(0x) = 0 it is P_(n_1x)(−b)·P_(n_2x)(−b) ≤ 1/16; if
   all three are positive it is at most c_(n_0x)·Σ_u P_(n_1x)(u)P_(n_2x)(u) = c_(n_0x)·c_(n_1x + n_2x) ≤ 1/4). So Σ_(b ≠ 0) ∏_(x ≠ 0) π_x(b) ≤ 4^(−(p−2)).
For a cell c ≠ 0 the same two cases run over all p columns: at most 2·4^(−(p−1)). Every other cell c′ ≠ 0 needs
κ^(c′) ∈ K_g, of probability at most 1/2. Summing over the cell that has f^c not constant:
P ≤ 5·4^(−(p−1))·2^(−(k−1)) + (k − 1)·2·4^(−(p−1))·2^(−(k−2)) = 2^(−(k−1))·(5 + 4(k − 1))·4^(−(p−1)).

*At least two cells not constant.* Each of them has f^c not constant as a function, so p ∈ A(O_c) (or A(O_0*)); and
v_d ≠ v_(d/3) needs 3 in some A. By Lemma R as in §4: P ≤ 2^(−(k−1))·2^(−2(p−2))·2^(−1), with k ≥ 2.

Which of the two cases holds is decided by D (given v ≡ r), so the bound is the larger of the two; and
(5 + 4(k−1))·2^(−(k−1)) ≤ 5, 2^(−(k−1))·4^(−(p−2))/2 ≤ 4^(−(p−1)) for k ≥ 2. ∎

For k = 1 and d = 3p the event can be widened: P(v_3p exists, ≡ r, ≠ v_3) ≤ 5·4^(−(p−1)) (only v_(d/p) is used). The
largest values met in the tests for p = 5 are 1/512 for k = 1 and k = 2 and 1/1024 for k = 3, so the lemma is not sharp
((M) asks for 1/256).

## 7b. Shape (1b) with n_1 = n_2 = 2

Let D have exactly two elements ≡ 1 and two ≡ 2 (mod 3) (shape (1b) after the division, pairs at the first level).
Then (i) d = 3 adds Σ_(w ≠ 0) P_2(w)² = 1/8, not 17/128; and (ii) **for d = 3·5^j with k cells,
P(v_d new at d, v_d ≡ r) ≤ 3/256**: 65/16384 for k = 1, and 2^(−(k−1))·(4 + 2(k − 1))/256 for k ≥ 2. With these two weights
the sum of shape (1b) is < 0.252332 (`caseA.py`, `caseA.out`), which is below √(π/2) − 1 by 0.00098.

*Proof of (ii).* In the proof of Lemma P′ (p = 5) the case a ≠ 0 in a cell needs at least two elements ≡ 1 or 2 (mod 3)
in each of its five columns, ten in all; there are four. So a = 0 in every cell. *All cells constant, k ≥ 2:* the
zero cell with b ≠ 0 costs at most 4^(−3), a cell c ≠ 0 with b ≠ 0 at most 4^(−4) (five columns), the other cells
c′ ≠ 0 at most 1/2 each: P ≤ 2^(−(k−1))/64 + (k − 1)·2^(−(k−2))/256 = 2^(−(k−1))·(4 + 2(k−1))/256 ≤ 3/256. *At least two
cells not constant:* 2^(−(k−1))·4^(−3)/2 ≤ 1/256, as in §7. *k = 1:* the event is: for some even b ≠ 0,
s_(0x) − b = s_(1x) = s_(2x) =: u_x for x = 1, …, 4, and s_(10) = s_(20) =: u_0, with (u_x) not constant in x ∈ Z_5 (v_d ≠ v_(d/3) needs
g not constant, and g_x = u_x − f_1). Let T be the set of columns x ∈ {1, …, 4} that hold an element ≡ 1 or 2 (mod 3).
If T is empty, u_x = 0 for x ≥ 1, so u_0 ≠ 0, and all four such elements are in column 0:
P ≤ Σ_(b ≠ 0) ∏_(x=1..4) P_(n_0x)(b) · Σ_(w ≠ 0) P_2(w)² ≤ (257/32768)·(1/8) (the first factor as in Lemma E5). If x₁ ∈ T, then
π_(x₁)(b) ≤ 1/8 for every even b ≠ 0: the sizes (n_1, n_2) in that column are (2, 0) or (0, 2) (then π = P_(n_0)(b)·P_2(0) ≤ 1/8),
(2, 2) (then π = P_(n_0)(b)/4 + (P_(n_0)(b+2) + P_(n_0)(b−2))/16, which is 1/16 if n_0 = 0 and at most 1/16 + (3/4)/16 = 7/64 if
n_0 ≥ 2), or (1, 1) with n_0 odd (then π = (P_(n_0)(b+1) + P_(n_0)(b−1))/4 ≤ (1/2)/4, the two values lying on one side of 0);
the other sizes have two parities in the column. So Σ_(b ≠ 0) ∏_(x=1..4) π_x(b) ≤ (1/8)·Σ_(b ≠ 0) ∏_(x ≠ x₁) π_x(b)
≤ (1/8)·max_x Σ_(b ≠ 0) π_x(b)³ (Hölder for three sequences) ≤ (1/8)·(65/2048): for a column outside T, Σ_(b ≠ 0) P_n(b)³ ≤ 65/2048
(its largest value, at n = 4; exact for even n ≤ 40, and at most (c*_16)² < 0.0305 for n ≥ 16; `caseA.out`), and for a
column in T, Σ_b π³ ≤ (1/8)²·Σ_b π ≤ 1/64. ∎

## 7c. Shape (1b) with n_1, n_2 ∈ {2, 4}: the side classes (Lemma S)

**Lemma S.** Let both classes 1, 2 modulo 3 be occupied, with n_1, n_2 ∈ {2, 4} elements (D_1, D_2), and let d = 3^i be
a live level of 3 of rank j ≥ 2. Then P(v_d new at d, v_d ≡ r) ≤ 4·c_(n_1)·c_(n_2)·w_j, with w_2 = 17/512 and
w_j = 2^(−(2j−2))/4 for j ≥ 3 (the weights of shape (1b); c_2 = 1/2, c_4 = 3/8).

*Proof.* (a) The cells of d inside D_1 and D_2 must be flat. A cell that is flat with a common value u ≠ 0 is full with
three classes of the parity of u, so it has three elements (1, 1, 1) or at least five; with n_i ≤ 4 a cell (1, 1, 1)
leaves one element of D_i, which is alone in its cell or makes the sizes (2, 1, 1), and neither is flat. So on the
event every cell inside D_1, D_2 is flat with value 0: all its classes have sums 0. For D_i this has probability
1/2 (n_i = 2, one place), 3/8 (four at one place) or 1/4 (two pairs), at most c_(n_i), and it concerns the signs of D_i
only. (b) These cells have an even number of elements and the value 0, so in (5.1) F_o counts cells inside D_0 only
(D_0: the elements ≡ 0 mod 3; r ≡ |D_0|), and the common value other than 0 that a new value needs (Lemma N) is in a
cell of D_0. The proof of Lemma E° uses only the independence of the cells, (5.1) and that common value; applied
to the k_0 cells of D_0 (the zero cell among them) it bounds their part by 2^(−(k_0−1))/4, and by 17/128 if k_0 = 1.
(c) k_0 ≥ 2j − 3: a live level l with 2 ≤ l ≤ i − 1 has a full class modulo 3^(l−1); if it lay inside D_1, D_1 would
meet three classes modulo 3^l, hence at least three cells of d, each with at least two elements on the event:
n_1 ≥ 6. So the full class lies in the class of 0 modulo 3, and the number of occupied classes of D_0 with 0 grows by
at least 2 at each of these j − 2 levels, starting from 1. (d) For j = 2: c_(n_1)c_(n_2)·max(17/128, 1/8). For j ≥ 3:
k_0 ≥ 3 and c_(n_1)c_(n_2)·2^(−(2j−4))/4. ∎

For (n_1, n_2) = (4, 4) the factor is 9/16 and the sum of shape (1b) falls to < 0.244316; for (4, 2) and (2, 4) it is
3/4, and d = 3 adds Σ_(w ≠ 0) P_4(w)P_2(w) = 1/8: < 0.246636 (`test_S.py`, first lines of `test_S.out`). With §7b for (2, 2)
this settles shape (1b) whenever n_1, n_2 ≤ 4. For n_i ≥ 6 step (a) fails: D_i can hold full cells with values other
than 0 and live levels of its own.

## 8. Tests

All by programs written here from the definitions (`dec.py`: Q_ε(ζ_d) as the remainder of the signed mask modulo Φ_d,
all 2^r signings, exact integers; it reproduces the brief's values 145/128, 17/16 with 1/16 at 15, 337/512 on Z_105,
593/512). Nothing is imported from other folders. No failure in any run. The totals below are added up by
`counts.py` (`counts.out`) from the outputs.

- **Lemma R** (`test_kc.py`, `test_kc.out`): rk(O) ≥ 1 + Σ_(p ∈ A(O)) (p − 2) with exact ranks, for all nonempty O ⊆ Z_g,
  g = 3, 5, 7, 15, and for random and shaped O (random densities; unions of cosets of subgroups of prime order; the
  "axes" with points removed or added; unions of full lines; complements of a few points) for g = 21, 33, 35, 105,
  165: 41,582 sets, equality in 1,288; in 6,799 of them A(O) was also computed from its definition (null space of
  the relations, slice values), always equal to the rank formula of the proof's step (i).
- **Lemmas C, E°, the criterion for silence, Lemma P′ for k = 1** (`test_lemma.py`, used also by `test_planted.py`,
  `test_P.py`): 204,983 decorations: every decoration of nonzero residues on Z_3 (r ≤ 10), Z_9 (r ≤ 7), Z_15 (r ≤ 6),
  Z_21, Z_27, Z_35 (r ≤ 4), Z_45 (r ≤ 3); shaped and random ones of up to 12 elements on Z_9, 15, 21, 27, 33, 35, 45, 63,
  75, 81, 105, 135, 165, 225, 315 (products, overlays, chains of 3, one element in each nonzero class, cosets, the
  brief's records perturbed, uniform with zeros); decorations with a planted relation at a divisor (cycles in 1
  to 3 cells) on Z_15, …, Z_1155; and aimed decorations of type EE. For each, every d > 1: 725,039 pairs of a
  decoration and a divisor; in 66,956 some signing has v_d new at d (5,289 of these with d composite), and there
  P(v_d exists) ≤ the bound of Lemma C, with equality 22,729 times. Lemma E°: 484,258 pairs with d a prime power
  (positive share in 16,996; equality 865 times, 709 of them the 17/128). Criterion for silence: 92,670 decorations
  with a live level of 3; whenever the criterion says silent, it is. Lemma P′ in the form for k = 1 (v_3p ≠ v_3):
  32,269 pairs of a decoration of type EE and a prime p ≥ 5 with 3p | L, positive share in 427. The largest value was
  recorded only for the 2,794 decorations of `test_P.py`: 1/128 for p = 5 (at decorations of multiples of 3, where
  v_15 = v_5; `test_P.out`, `after_referee.out`), and 1/512 with v_15 ≠ v_5 as well. For p = 7 the builders of
  `test_P.py` found no positive case (those of `test_Pm.py`, next item, did); the one built by hand has 1/8192 against
  5/4096 (`extras.out`).
- **Lemma P′ with several cells** (`test_Pm.py`, `test_Pm.out`): 4,377 planted decorations of type EE on Z_15, 21,
  75, 147, 225, 375, 525 with d = 15, 21, 75, 147, 375, k = 1, 2, 3 cells: positive share in 204, never above the
  bound; largest values 1/512 (k = 1, 2), 1/1024 (k = 3) for p = 5, 1/8192 for p = 7.
- **The shapes, Lemmas E5, E9, the cell count of (1c)** (`test_shapes.py`, three runs): 275,393 decorations
  (exhaustive on Z_9 (r ≤ 8), Z_15, Z_25 (r ≤ 5), Z_27 (r ≤ 4), Z_45, Z_75 (r ≤ 3); shaped and planted on Z_9, 15, 25, 27,
  45, 63, 75, 81, 105, 125, 135, 225, 315, 405). The cell count k(d) ≥ G₃ + k₃ − 1 at 48,591 pairs of a decoration and
  a divisor d with 3 | d and a new value; Lemma E5 at 17,431 decorations with a live level of 5 (positive share in
  732); Lemma E9 at 1,371 decorations of shape (1b) with a second live level (positive in 81); Lemma P′ at 3,417
  pairs in shape (1b) (positive in 25); that shape (1b) has n_1, n_2 ≥ 2 even after division; and K_same ≤ 1 + the
  sum of its shape for every decoration (largest K_same met: 129/128 in shape (0), 277/256 in (1a), 149/128 in
  (1b), 273/256 in (1c)).
- **§7b** (`caseA.py`, `caseA.out`): 5,917 planted decorations with exactly two elements ≡ 1 and two ≡ 2 (mod 3), on
  Z_15, 45, 75, 225, 375, 525, d = 15, 75, 375 with k = 1, 2, 3 cells: positive share in 889, never above the bounds of
  (ii) (largest 1/512 for k = 1, 2 and 1/1024 for k = 3); the share at d = 3 never above 1/8; the constant 65/2048.
- **Lemma S** (`test_S.py`, `test_S.out`): 3,137 decorations with n_1, n_2 ∈ {2, 4} and a second live level of 3
  (a family on Z_9 listed in the program; chains on Z_27, 81, 243; shaped and planted ones on eight moduli), 4,787
  pairs of a decoration and a live level of rank at least 2, positive share in 724, never above the bound, equal to
  it 34 times (17/512 for (2, 2) and 51/2048 for (2, 4), (4, 2) at rank 2; for (4, 4) the largest value met is 9/512
  against 153/8192; no positive case of rank 3 with (4, 4), which needs more than 15 elements).
- **The constants of Lemmas E5, E9 from class sizes** (`consts.py`, `consts.out`): h(n) for even n ≤ 40, largest
  257/32768 at n = 4; the largest Σ_(w ≠ 0) ∏ of four over even sizes ≤ 16 is 257/32768 at (4, 4, 4, 4); the largest value
  of a_0a_1a_2 − b_0b_1b_2 over the 17,340 configurations of three cells with even class sizes ≤ 8 is 17/512.
- **The sums**: §6. **Single decorations quoted in this text**: `extras.py`, `extras.out`, and the last line of
  `counts.out` (the example on Z_27 of §9).

Not tested by enumeration: Lemma E° and Lemma C for decorations of more than 15 elements; Lemma P′ for p ≥ 11; the
Hölder step of Lemma E5 beyond sizes 16; the tail of the sums (rests on the first text).

## 9. What is not proved, why, and what is missing

**The shape left: (1b) with a second live level of 3 and n_1 ≥ 6 or n_2 ≥ 6.** After division by a power of 3:
n_1, n_2 ≥ 2 even, one of them at least 6, and a further live level of 3 (n_1, n_2 ≤ 4 is settled in §7b, §7c; the
numbers that follow are the weights of shape (1b) as a whole, and "attained" refers to decorations with n_1, n_2 ≤ 4). The sum of the weights is 0.267958 against the 0.253314 needed.
The terms: 3: 0.1328 (attained); 9: 0.0332 (attained; but not together with 17/128 at 3: the decoration that has
17/512 at 9 has 1/8 at 3); 15: 0.0195 (largest value met: 0.0020); 27 and 45: 0.0156 each; 5: 0.0078 (attained); the
other patterns: 0.043.

Four places where 0.0147 might be found, none carried out:
1. **(M)**: 1/256 in place of 5/256 for d = 3·5^j in type EE. In Lemma P′'s proof the case a ≠ 0 can be brought to
   Σ_(a ≠ 0) ∏ over five columns ≤ 1025/524288 by Hölder as in Lemma E5; the case a = 0, b ≠ 0 is where the room is: I
   bound it by 1/64 without using that v_d ≠ v_(d/3) (g not constant); with it, the configuration that gives 1/128
   (pairs at (0, x), x = 1, …, 4, nothing else) is not new, and the largest value I see is 1/512. The same for the
   cells c ≠ 0 when k ≥ 2.
2. The patterns 27 and 45 in shape (1b). "New at d" compares v_d only with the v_(d/p); a value equal to v_1 is still
   counted. Example: {1,1,2,2} with 3·{1,4,7,2,5,8} on Z_27 has P(v_27 new at 27) = 1/64, the weight, but only 1/128
   is credited to 27 (in the other half v_27 = v_1). A lemma that removes the coincidences with v_1 would halve such terms.
3. The terms 17/128 at 3 and 17/512 at 9 cannot both be attained (fours against pairs in the classes 1, 2 mod 3):
   a joint bound for the patterns 3^j, as in the brief's lead 3 (7/6 for the chain), would gain 1/128 + ….
4. The side classes for n_1 ≥ 6. For n_1, n_2 ≤ 4 they give the factor 4c_(n_1)c_(n_2) at the powers of 3 (§7c). With
   n_1 ≥ 6 the class D_1 always vanishes with probability at most c_6 = 5/16, but it can hold full cells, so the
   factor is not there pattern by pattern: with three pairs at 1, 4, 7 modulo 9 in D_1, at the pattern 27 its three
   cells are pairs and vanish with probability 1/2 each, as the weight assumes, while at the pattern 9 it is one
   full cell and vanishes with probability 5/32 instead of 1/2 (not computed by program; the two numbers are
   Σ_u P_2(u)³ and P_2(0)). So this needs a bound for several patterns together, which I do not have. The term of
   d = 3 itself is below 17/128 when n_1 ≥ 6; I did not use that.

**A parity factor for every composite d does not exist**: 1/16 at d = 15 is attained in the parity of r in types OO and
mixed. In type EE with several cells the parity of r is shared between the cells ((7.1)), and Lemma P′ is what I
could prove; for patterns with 3 at rank 2 or more and another prime (45, 135, …) I have no parity lemma.

**What I am least sure of.** (0) §7b and §7c: written last, tested but read once; the margin of §7b is 0.00098. (1) §6b and Lemmas E5, E9, P′ (written late and fast; each tested, §8, but the tests
of E9 and of P′ with k ≥ 2 have few cases with a positive share). (2) Lemma R is new to me and its proof is short; it
was tested on all subsets of Z_15 and on random and shaped subsets for g = 21, 33, 35, 105, 165, with A(O) computed in
two ways. (3) The margins: shape (1c) has 0.0044 to spare and shape (1b) with n_1 = n_2 = 2 has 0.00098 (see (0)), the other
proved cases more; the sums are exact fractions with the
first text's tail; a wrong program for the sums would be caught only by the plain lists (N ≤ 19 against the formula;
`sums3.py` is itself a plain list to N = 33 and agrees with `sums2.py` on the full sum to 3·10^(−6), the difference
being its coarser bound for 35 ≤ N ≤ 61). (4) The use of the second text's Lemma 5 and of "different fully live d have
different patterns" for B; I read their statements and the proof of Lemma 5, not more.

**Roads tried and left.** A recursion on the levels of 3 (for 9 | d: v_d(D) exists iff the elements ≡ 1 and ≡ 2 mod 3
vanish at ζ_d and v_(d/3)(D_0/3) exists): it would bound shape (1b) by (4/3)·(the sum over ranks of 3 at most 1), but
needs a bound for the union over d of the vanishing events and for the case where the vanishing parts have a
nonzero sum; not carried out. Refuting: no search of my own beyond the tests of §8 (decorations of at most 15
elements on moduli up to 1155); the largest K_same recorded there, 149/128, is below the brief's record (recorded by
`test_lemma.py`, `test_planted.py`, `test_shapes.py`, and for the decorations of `test_P.py` in `after_referee.out`;
`test_Pm.py`, `caseA.py` and `test_S.py` did not record K_same).

## 10. Files and housekeeping

`dec.py` (the tools); `sums.py` (`sums_61.out`), `sums2.py` (`sums2.out`), `sums3.py` (`sums3.out`): the sums;
`test_kc.py` (`test_kc.out`); `test_lemma.py` (`test_lemma_exh.out`, `test_lemma_rand1.out`, `test_lemma_rand2.out`);
`test_planted.py` (`test_planted.out`, `test_planted2.out`); `test_P.py` (`test_P.out`); `test_Pm.py` (`test_Pm.out`);
`test_shapes.py` (`test_shapes_exh.out`, `test_shapes_rand.out`, `test_shapes_rand2.out`); `consts.py` (`consts.out`);
`extras.py` (`extras.out`); `counts.py` (`counts.out`); `caseA.py` (`caseA.out`); `dec.out` (the tool on the
brief's examples); `test_S.py` (`test_S.out`); `brief_decs.py` (`brief_decs.out`); `edit_result.py`, `edit_result2.py`, `edit_result3.py` (one-off scripts that made the last edits of this file);
after the referee's report: `after_referee.py` (`after_referee.out`), `edit_after_referee.py`, `edit_after_referee2.py`,
`edit_after_referee3.py` (the changes of §11), `result.changes-after-referee.diff` (the returned text against this one). The brief's files `ktype.py`, `kone.py` were read, not run.
Of the texts I read: the brief; the first text (whole); `../limit/limits.md` (whole); of the second text of the
night before only lines 88 to 117 and 170 to 189 (its (1), Lemma 2, the definition of the rank, Lemma 5 with its proof);
after the referee's report also its lines 75 to 90 (its Lemma 1), the report, and the draft `../combination.draft.md`.

All programs ran through `~/bin/cap2g.sh` with the interpreter of the brief, at most two at a time, the long ones
niced and under a limit of ten minutes; the longest, `test_kc.py`, ran about five and a half minutes (08:54:53 to
09:00:24 by the clock and the file's time). One departure, for the record: a
single inline edit of my own `test_P.py` (adding a second record to its output) was run with the system
interpreter directly, not through the cap; one edit of `caseA.py` and the last change of the closing time in the
status line of this file were made with `sed`; and the interpreter was once called directly for its version only.
The data file `../data/kbig-2835-even.out` of the brief was read by `brief_decs.py`. Other processes of the same account (in another folder, not mine) were
running at the same time. Nothing outside this folder was written; no network; nothing of mine is left running.

## 11. Changes after the referee's report

The report is `../report-referee-one.md` (a fresh referee, briefed by the author of the brief; it read this file as
it stood before this section, kept as `../one-result.as-returned.md`). Its verdict: "no gap, no wrong number and no
decoration that breaks a bound". It requires two changes, none to a result, and offers two. I checked each against
the texts and my outputs before making it. No theorem, lemma, weight or constant is changed. Made on 28 November
between 10:28 and 10:32 UTC, by `edit_after_referee.py`, `edit_after_referee2.py` and `edit_after_referee3.py`; no
referee has read the text since.

**Required change 1 (credits): made.** I read the second text's lines 75 to 107 again: its Lemma 1 is (1.1) with
(1.2) without v, its statement (1) is (1.3), and the proof of its Lemma 2 is the argument of Lemma N. Places:
- *Whose is what, the item on the brief.* Old: "*Lead 2's* slicing statement ("believed; check it") is used as given,
  for one prime of a squarefree order, and checked: (1.3)." New: "… is the form for a whole decoration, with v, of
  the second text's statement (1) (next item but one); here it is used inside a cell, for one prime of a squarefree
  order: (1.2), (1.3)."
- *Whose is what, the item on the second text.* Added before "its Lemma 5": "its Lemma 1 (cells) and its statement (1)
  for a cell seen through a prime (the first text's (T1), (T2)): §1's (1.1) to (1.3) are these, with v added at the
  zero cell; the argument of its Lemma 2 (descent): Lemma N here is that argument with "every common value 0" in
  place of "no cell p-full";".
- *Whose is what, "Mine".* Old: "Lemmas N, R, C, E5, E9, P′, the shapes, …". New: "Lemmas R, C, E5, E9, P′, S and §7b,
  the shapes, …; of Lemma N only its form for decorations (the hypothesis on the common values, v at the zero
  cell)." (Lemma S and §7b were missing from the list as returned: they were written after it.)
- *§1, after (1.3)*, and *§2, after the proof of Lemma N*: one paragraph each that says the same.
For the record: I wrote Lemma N before I opened the second text (I opened it later, for its Lemma 5), starting from
the first text's (T2) and (T4); that does not change whose argument it is.

**Required change 2 (Theorem 2, shape (1b)): made**, in the referee's sense. Old: "…; 1.233630 if moreover 3 has no
second live level; and 1.252332 if moreover n_1 ≤ 4 and n_2 ≤ 4 after the division (…)". New: "… In this shape:
1.233630 if 3 has no second live level; 1.252332 if n_1, n_2 ≤ 4 after the division (…). Either condition alone is
enough." (0.233630 is the sum over the ranks of 3 at most 1; 0.252332 is the largest of the three sums of §7b, §7c.)

**Optional change 3 ("the first three are attained"): made.** New: "all four are attained (the fourth, as the referee
saw, by the twelve elements on Z_105 …)". Checked: P(v_105 new at 105) = 1/512 with one cell (`after_referee.out`);
the value has the other parity, and Lemma C has no parity.

**Optional change 4 (an exact tail): not made.** By the referee's report each sum of this text could be lower by 5.6
to 5.9·10^(−5) (its `../referee-one/sums_ref_42.out`, a program that needs no tail from the first text). My numbers
are upper bounds as they stand and no statement would change; an exact tail would need a bound of my own for the
patterns beyond the list, which I have not written; and the numbers are quoted as they are in the report.

**Changed besides, because it was not exact** (none touches a result):
- *Head, the error in the brief.* "With 0 allowed one entry is exceeded" is now "entries are exceeded", with the
  second row that the referee found (mixed, Z_9, 8 elements: {0,0,0,1,3,4,6,7} has 1/16 at d = 9 where the table has
  0; recomputed, `after_referee.out`).
- *Head, Status.* "read by nobody; no referee" is replaced by what the referee did and did not do, in its words.
- *Head, "Not proved".* The sentence on the decorations named in the brief listed four of them as if they were all;
  the chains with pairs at 1 and 2 are now named too (they are not in `brief_decs.out`).
- *§6a.* "composites 0.129778, there 0.357668": the second number is my program's sum of the first text's weights
  for N ≤ 61, not a number that text states; now "there 0.357668 by my program for N ≤ 61 and below 0.357724 with
  its tail" (0.357668 rounded to six places, plus the tail 5.5·10^(−5)).
- *§8, the item on Lemma P′ for k = 1.* "largest 1/128" was recorded only by `test_P.py` (2,794 of the decorations),
  and "the random builders found no positive case" for p = 7 was true of `test_P.py` only; both now say so.
- *§9, "least sure" (3).* "shape (1c) has 0.0044 to spare, the others more" was written before §7b, whose margin is
  0.00098; now both are named.
- *§9, "Roads".* "the largest K_same met there, 149/128": three of the test programs did not record K_same; the
  sentence now says which did (for `test_P.py` it was computed again: 147/128, `after_referee.out`).
- *§10.* The new files, and what I read after the report.

**A pointer, not a claim of this text.** After this text returned, its referee, by its report, checked that with a
statement of another text of the same morning (all the divisors 3^i together add less than 1/6 to K_same) the sum
of shape (1b) falls to 0.247776, below √(π/2) − 1; that combination is not part of this text.
