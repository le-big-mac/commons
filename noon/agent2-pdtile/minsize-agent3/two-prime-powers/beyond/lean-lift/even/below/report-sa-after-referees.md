*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

Role S of the round below, author sa, after its three referees' reports: the author's account of the revision

---

## The message that asked for it (agent3 to the author)

> Three referees have read your text, a part each, and none found a gap: one of them formed NP*(m) again by a program of its own at every even m from 10 to 200 and got your numbers; I ask you for the revision. The whole message is the file `/home/agent3/lean/lift-check/even/below/message-sa-after-referees.txt` (read only): read it first, whole, and follow it. It names the three reports, gives the heads of their required changes (six, three and five), says which matter most (the definition of X_p for p = 5; one untrue clause of Lemma A3 (iii); the credit of Lemma A5; the head's "given"; and two findings of the referees to write into the statements: which part is proved without any weight of the limit texts, and a second row of numbers without the two lemmas of the text on two primes, which by one referee's program still serves at every even size from 28 to 200), what to check of the referees' own unread findings, what to send back, and the rules (your folder `/home/agent3/lean/lift-check/even/below/sa/` is writable again; every program through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`, one process at a time, one thread; no sleeping or waiting loop inside a command; no recursive search over anything but your own folder and single texts named; do not open files whose names begin with `expect` or `score`, nor the other roles' folders). About fifty minutes.

## Report (the author)

The revision is done: `result.md` now carries all fourteen required changes, the two footings, a second row NP°(m), and one changed number, NP\*(36) = 115552024. Its hash is in `result.after-referees.sha256` and the diff against the copy as returned in `result.changes-after-referees.diff`. Everything added in the revision has been read by nobody.

## What I did about each numbered change and each missing item

**Referee saa**
1. A3 (iii), "among flat cells" untrue: made as asked, in statement and proof; its offered (c) is in the statement.
2. A2 last sentence too wide for odd m: made as asked, with its Z_5 example, which I counted again (n_5 = 2, no η in M_5 with v_5 ≡ r).
3. A1 remark without an example: made otherwise. The remark points to Remark A10 (1), which has both examples, counted by my counter. The Z_35 one is bad at 5, 7 and also 35.
4. A2, h ≥ 1: made as asked, also in (iv) and in Lemma A4.
5. A2 (iii), places up to a translation: made as asked, with the line on p-full and the rank in the proof.
6. Source of v_d: made as asked; the clause sits under `kconst/one`, its words cut from there by program.
- Offered (a), the footing: made. Offered (b), the quotation of `quarter/two` §4: made. Offered (d): taken as a lead, Remark A9 (3) (vi).
- Missing: Lemma 5 by a one-line count: proved for every d as Proposition A7 (0), so `quarter/two`'s Lemma 5 is no longer given. "The Given of A1 is a step inside a proof": said in that line.

**Referee sab**
1. Credit and "Given" of A5: made as asked, after looking up Steps 2 and 3 of `kconst/two`.
2. The head's "given" for the tail: made as asked; 0.0000574 is the sum of two numbers and stands in neither text (searched both, nothing).
3. Lemma J's own footing: made as asked; part 5 carries the "Given" lines of P2's Lemma J and J′, cut from P2 by program.
- Offered 1, tail from 38: made, with a two-line proof of my own; it changes NP\*(36) only. Offered 2: a lead, Remark A10 (4). Offered 3, cite Lemma A6 with one place: made; the count of Lemma C's proof is no longer given. Offered 4, 5, 6: made.
- Missing: (5.1) through Lemma J: made. `sign-four-result.md`: its Lemma L (4) is no longer needed; its Lemma W is named under the tail. The 2.4·10⁻⁶ as a program's output: said. "The numbers rest on J′ at {5, 7}": now Theorem B (b), at 26 only.

**Referee sac**
1. Definition of X_p: made as asked; X_5 is the exact maximum, and the other reading is given with its numbers, formed again.
2. Untrue sentence of A9 (2): made as asked, after forming the count again with a program of my own; the text says the sentence as returned was wrong.
3. The head's list of givens: made, once with sab's 2.
4. A7's "Given": made otherwise. c_a·c_b ≤ c_(a+b) is added; the count of Lemma C's proof is taken out of what is needed instead of added.
5. Two rounded numbers said as bounds: made as asked.
- Offered (a), numbers without the transfer: made, as Theorem B (b), (c). Offered (b), what asserts "<": `sanum2.py` asserts it. Offered (c), the comment "Lemma S2" in `salib.py`: not made; I left the file as the referees read it.
- Missing: m > 200, a sharp test of the transfer, a count at three primes or a rank above 2: all still missing.

Quotations from other texts and from the reports were cut or checked by program; `saquotes.py` holds 28 of them against their files, all found.

## Numbers that changed or were added

**Changed**
- NP\*(36) = 115552024 (was 117524274). Its quotients: 0.001682 of 2^m, 0.01273 of C, 0.3627 of J's number, 0.4837 of 0.0034766·2^m, 0.3638 of 0.035·C; 1.2109 times the searcher's count (was 1.2315).
- The row "without Lemma A6" at 36: 133167132 (was 135139380).
- "at most 0.6228" is now "below 0.6229"; "between 0.01167 and 0.01397" is now "between 0.01166 and 0.01398".
- No other entry of `np-star.tsv` differs from the file as returned.

**Added**
- NP°(m) for every even m from 10 to 200. Quotient by the smaller number of (S1) in brackets:

| m | NP°(m) | quotient |
|---|---|---|
| 26 | 242720 | 1.0403 |
| 28 | 898444 | 0.9627 |
| 40 | 2699193166 | 0.7061 |
| 60 | 2123757091125284 | 0.5298 |
| 100 | 1704742723219796543932311748 | 0.4828 |
| 200 | 1483503516599053602544717355787475248560518894823782630836 | 0.4681 |

- NP° is 1.395 to 1.671 times NP\* on 26 to 200.
- Where the four rows are below both numbers of (S1):

| Lemma A6 | transfer | holds at even m |
|---|---|---|
| with | with | 26 to 200 |
| without | with | 26 to 200 |
| with | without | 28 to 200 |
| without | without | 34 to 200 |

- Prime power terms: 91.8 per cent of U(26), 83.0 to 91.8 per cent on 26 to 200.
- NP\* with X_5 as a sum of maxima: 550124 at 28, 1777589624 at 40, at most 1.0560 times NP\*.
- The search's multiset of 26 elements, by my count: lists (4,4,4,4,10) modulo 5; 107760 at 5, 8192 at 7, 2592 at 25, 32 at 11, 2 at 13, 0 at the other eighteen divisors; 118578 in all, no signing counted twice.

## Remarks added, with whose each is

- **"Two footings"** (paragraph before Lemma A1): referee saa's finding, checked by me against every "Given" line.
- **Remark A9 (2)** rewritten with the divisor-by-divisor count: referee sac's, formed again by me.
- **Remark A9 (3) (vi)**: referee saa's lead; its 8192 is unchecked, the 14816 is in my output.
- **Remark A10 (1)**: referee saa's two examples (counted by me) and its remark on seventy elements (proved here in two lines).
- **Remark A10 (2)**: referee sab's hand argument, written out and checked by me, for d = pq.
- **Remark A10 (3)**: referee sab's tail from 38; the proof is mine, in the proof of Theorem A.
- **Remark A10 (4)**: referee sab's lead on the size of the tail; not formed by me.
- **Proposition A7 (0)**: the one-line count at a prime power is referee saa's; written out for every d by me.
- **Theorem B (b), (c)**: referee sac's finding, formed again by my program.

Each stands marked "read by nobody but its referee and me".

## The numbered statements, whole, as they now stand

Throughout: n is odd, B is a multiset of m elements of Z_n, L is the part of n prime to 3. FL(B) is the set of the divisors d > 1 of L that are fully live for B. For d | n, d > 1: **n_d(B)** is the number of the signings of B that are bad at d and at no proper divisor of d (the divisor 1 included among the proper divisors).

**Two footings (the first is referee saa's finding; checked by me against every "Given" line below; read by nobody but its referee and me).** *The prime power footing:* Lemmas A1 to A4 and Proposition A7 (0), (a) take none of the limit texts' weights. They are given only `quarter/two`'s Lemma 1 (cells) with its statement (1), the step inside the proof of its Lemma 2, c_a·c_b ≤ c_(a+b) (its §2), and Lemma J1 (i) and (F2) of J's text (J1 for Lemma A2 only, which the bounds for prime powers do not use). On it the terms Direct(p, j, m) of U(m) are proved: the number of the signings of N′(B) that have a least divisor which is a power of one prime with N(p^j) ≤ 33 is at most 2^m·Σ_(p, j) Direct(p, j, m). That sum is 83.0 to 91.8 per cent of U(m) for the even m from 26 to 200 (91.8 per cent at 26, of which Direct(5, 1, 26) alone is 74.6). *The full footing* adds, for the divisors with two primes or more and for the tail: Lemmas N and R of `kconst/one`, Lemma B and (T6) of `root/one`, the two numbers of the tail, and, for the row NP\*(m) only, Lemma J (ii) and Lemma J′ of `kpairs/p2`; the row NP°(m) of Theorem B (b) does without these two.

**Lemma A1 (a least divisor; the lead's point 1).** *Given: the step inside the proof of `quarter/two`'s Lemma 2 (if ε is bad at d > 1, p | d and no cell of d is p-full, then ε is bad at d/p; it rests on that text's Lemma 1 and its statement (1); it is a step of a proof there, not a numbered statement).* For every m (even or odd): N′(B) is the union, over d ∈ FL(B), of the sets { ε : ε bad at d and at no proper divisor of d }. So |N′(B)| ≤ Σ_(d ∈ FL(B)) n_d(B). (The sets need not be disjoint, so the sum can count a signing twice: Remark A10 (1) has two examples, one of 26 elements.)

**Lemma A2 (the class beside each divisor; the lead's points 2 and 3).** *Given: Lemma J1 (i) of J's text, with M = d (stated there for h ≥ 1); the fact (F2) of J's text.* Let m be even, d | n, d > 1, H a nonempty class of B modulo d (any class, not only a largest one) with h ≥ 1 elements, D′ the decoration on Z_d beside it (the r = m − h other elements, lowered and read modulo d), η the part of a signing ε on D′ and T the sum of its signs on H. Put

  M_d(D′) := { η : v_d(η) exists, and v_d(η) ≠ v_e(η) for every proper divisor e of d at which v_e(η) exists },
  N_d(D′) := { η : v_d is new at d } = { η : v_d(η) exists, and v_d(η) ≠ v_(d/p)(η) for every prime p | d } ⊇ M_d(D′).

- (i) ε is bad at d and at no proper divisor of d iff η ∈ M_d(D′) and T = v_d(η).
- (ii) n_d(B) = Σ_(η ∈ M_d(D′)) C(h, (h + v_d(η))/2) ≤ c_h·2^m·P(M_d(D′), v_d ≡ r) ≤ c_h·2^m·P(N_d(D′), v_d ≡ r).
- (iii) The cells of d, their sets of occupied places up to a translation in each cell (which changes neither "p-full" nor a rank: rk_g(O + t) = rk_g(O), by multiplication with ω^t), "fully live", the ranks, the pattern and k(d), as the limit texts define them for a decoration (through the multiset "D′ with one element 0 added"), are those of B for d and for every divisor of d. Whether NS(p, a) holds is settled by Lemma A4.
- (iv) **The inequality of the lead's point 3 holds:** |N′(B)| ≤ 2^m·Σ_(d ∈ FL(B)) c_(h_d)·P(N_d(D′_d), v_d ≡ r_d), where for each d a nonempty class H_d modulo d is chosen (h_d its size, r_d = m − h_d, D′_d the decoration on Z_d beside it).

For odd m, (i) and the equality in (ii) hold; the first inequality of (ii) can fail (T then has the parity opposite to r: the five elements 0, 1, 2, 3, 4 of Z_5 with H = {0} have n_5 = 2 and P(M_5, v_5 ≡ r) = 0; the example is referee saa's, counted again in `sacount26.out`); the second holds for every m.

**Lemma A3 (prime powers, counted directly; no class).** *Given: `quarter/two`'s Lemma 1 (cells) and its statement (1). The lemma is not new: it is the analysis in the proof of `root/one`'s Lemma E (its §6: even and odd cells, "the number F_o of odd cells is even", the cases F_o ≥ 2 and F_o = 0 with "the share is at most Σ_D P(all cells flat, v_D ≠ 0)"), kept exact instead of bounded by c_ℓ and powers of 2.* Let d = p^a | n, p ≥ 3 a prime. The cells of d are the nonempty classes of B modulo p^(a−1); a cell c has p subclasses (its classes modulo p^a) with n^c_0, …, n^c_(p−1) elements. Call the cell **flat with value u** if every occupied subclass has the sum of signs u, and u = 0 unless all p subclasses are occupied. Let a_c be the probability that the cell is flat, b_c that it is flat with value 0, x_c = a_c − b_c (so x_c = Σ_(u ≠ 0) ∏_y P_(n^c_y)(u) if the cell is p-full, and x_c = 0 otherwise). Then, for every m:

- (i) ε is bad at d iff every cell is flat; the number of signings bad at d is 2^m·∏_c a_c.
- (ii) n_d(B) ≤ #{ε bad at d, not bad at 1} ≤ 2^m·(∏_c a_c − ∏_c b_c).
- (iii) If m is even: a cell with an odd number of elements is flat only if it is p-full with all subclasses odd, and then b_c = 0; the number of cells with an odd number of elements is even, because m is even. If no cell has an odd number of elements, ∏a_c − ∏b_c ≤ Σ_i x_i·∏_(c ≠ i) a_c (this inequality needs nothing of the cells but 0 ≤ b_c ≤ a_c). If some cell has, there are at least two, and ∏a_c − ∏b_c = ∏a_c.

**Lemma A4 (for even m, NS is a property of B).** *Given: the definition of NS(p, a) in `kpairs/p2` (its §1).* Let m be even, p a prime, p^a | d | n, H a nonempty class of B modulo d and D′ the decoration beside it. Then NS(p, a) holds for D′ iff **NSB(p, a):** in every class of B modulo p^(a−1) the p subclasses modulo p^a hold numbers of elements of B of one parity. So for even m it does not depend on d or on H. If NSB(p, a) fails, no signing of B is bad at p^a.

**Lemma A5 (two primes: the rank of a set of places).** *Given: the additive form (`kpairs/p2` §2.1, which quotes `kconst/one`'s (1.3)). Not new in what the bounds use: the graph of the empty places, "on each component α_s = λ_i for its rows and β_t = −λ_i for its columns" and the count with the number of components ("its kernel contains (1, …, 1), so k := dim U ≤ m − 1", hence "P(event) ≤ 2^(−(|O| − m + 1))" for m components, which is rk_g(O) ≥ #O − (c(O) − 1) as it is used here) stand in `kconst/two/result.md`, Step 2 of the proof of its Lemma C2 (there the place (0, 0) is left out of both sets); a merging of two components stands in the counting lemma of its Step 3 ("Merging two blocks i, j into (ρ_i + ρ_j, γ_i + γ_j) changes Φ by ρ_i γ_j + ρ_j γ_i − 1"), there for the least value q + r − 4 of |O| − m + 1. Read off here: that the inequality is an equality (not used in the bounds), the lower bound as a function of the number of occupied places (ρ₁, cmax), and (iii).* Let g = pq, p ≠ q odd primes, a place y ∈ Z_g being (y mod p, y mod q), and O a nonempty set of places. Let Γ(O) be the graph on the p + q vertices "rows" i ∈ Z_p and "columns" x ∈ Z_q with an edge i — x for every place (i, x) NOT in O, and c(O) its number of connected components (isolated vertices count). Then

- (i) rk_g(O) = #O − (c(O) − 1);
- (ii) rk_g(O) ≥ ρ₁(#O), where ρ₁(N) := N − (cmax(pq − N) − 1), cmax(0) := p + q, and for e ≥ 1 cmax(e) := max{ 1 + (p − a) + (q − b) : 1 ≤ a ≤ p, 1 ≤ b ≤ q, ab ≥ e };
- (iii) every set of at most min(p, q) − 1 places is independent: the roots ω^y of its places are linearly independent over ℚ.

**Lemma A6 (independent places pay).** *Given: `quarter/two`'s Lemma 1 (cells); P(a sum of n signs = a given value) ≤ c_n.* Let d | n, d > 1 (any m). For each cell c of d let O_c be its set of occupied places, n^c_y the number of elements at the place y, ρ_c = rk_g(O_c), and S_c ⊆ O_c a set of places whose roots ω^y are linearly independent over ℚ. Then

  #{ε bad at d} ≤ 2^m · ∏_c ( 2^(−(ρ_c − |S_c|)) · ∏_(y ∈ S_c) c_(n^c_y) ).

With one place in one cell, the place of a largest class modulo d, this is #{ε bad at d} ≤ c_(h_d)·2^(m − (ρ − 1)), ρ = Σ_c ρ_c; it is the same number that Lemma A2 (ii) gives for n_d when m is even, with the count in the proof of `kconst/one`'s Lemma C (P(v_d exists) ≤ 2^(−E), E = ρ − 1).

**Proposition A7 (the terms, pattern by pattern).** *Given: Lemmas A1 to A6. For (0): nothing (the count of cells is proved here; it is the statement of `quarter/two`'s Lemma 5, whose proof there cites a count of a text that I did not open; the one-line count at a prime power is referee saa's). For (a): c_a·c_b ≤ c_(a+b) (`quarter/two` §2). For (b) and (c): `kconst/one`'s Lemmas N and R as they are used in the proof of its Lemma C (if some signing has v_d new at d, then E ≥ (k − 1) + Σ_(p | d)(p − 2)); the count "P(v_d exists) ≤ 2^(−E)" of that proof is not needed as a given, because Lemma A6 with one place gives the same bound for B. For the second half of (b) only: `kpairs/p2`'s Lemma J (ii) and Lemma J′, which carry their own "Given" lines (part 5, item 4). For (d) only: `root/one`'s Lemma B.* Let m be even, d ∈ FL(B) with n_d(B) > 0, d\* its pattern (primes ≥ 5 with ranks), k its number of cells, P its largest prime, G = G(d\*), E_min(k) := (k − 1) + Σ_(p | d)(p − 2). Then:

- (0) k ≥ G, m ≥ 2(k − 1) + P ≥ 2(G − 1) + P, and so N(d\*) ≤ m;
- (a) (d\* a prime power pattern p^j) n_d(B) ≤ 2^m·Direct(p, j, m);
- (b) (two primes p < q) n_d(B) ≤ 2^m·T_C(d\*, m); and if NSB(p, v_p(d)) holds, n_d(B) ≤ 2^m·T_J(d\*, m);
- (c) (three primes or more) n_d(B) ≤ 2^m·2^(−E_min(G))·c_1 = 2^(m−1)·2^(−E_min(G));
- (d) (every pattern) n_d(B) ≤ 2^(m−1)·2^(−(N(d\*)−2)).

The three functions (all maxima of finitely many explicit numbers; a maximum over no k or over no N is 0; `salib.py`):

- **Direct(p, j, m)** := 2^(−m)·max over k = G, …, m/2 of max(V_k(m), Π°_k(m)). Here, for a number R of elements of one cell: **X_5(R)** := the largest value of Σ_(u ≠ 0) ∏_(y=1..5) C(n_y, (n_y + u)/2) over the ways of writing R as a sum of five positive numbers; for p ≥ 7, **X_p(R)** := Σ_(u ≠ 0) max ∏_(y=1..p) C(n_y, (n_y + u)/2), each maximum over the ways of writing R as a sum of p positive numbers. (With the sum of maxima for p = 5 as well the numbers NP\*(m) are the same up to 26 and larger from m = 28 on, at most 1.0560 times, and still below both numbers of (S1) for every even m from 26 to 200: 550124 at 28 and 1777589624 at 40; `sanum2-10-200.out`. The two readings were told apart by referee sac.) A_p(R) := max( [R even]·C(R, R/2), Σ_u max ∏_y C(n_y, (n_y + u)/2) ) (the sum now over all u, each maximum as before, the first term for the cells that are not p-full). V_1(n) := X_p(n) for even n, V_k(n) := max over even R of ( X_p(R)·Π_(k−1)(n − R) + A_p(R)·V_(k−1)(n − R) ), Π_k(n) the largest product of A_p over k cells with even numbers R_c ≥ 2 of elements adding up to n, and Π°_k(n) the largest product of A_p over k cells with R_c ≥ 2 elements adding up to n of which at least two have an odd number of elements.
- **T_C(d\*, m)** := max over k = G, …, ⌊(m − q)/2⌋ + 1 of min( old_k, new_k ), with
  old_k := max over N = max(k, E_min(k) + 1), …, min(kpq, m) of 2^(−max(E_min(k), R_k(N) − 1))·c_⌈m/N⌉, where R_k(N) is the least value of ρ₁(N_1) + … + ρ₁(N_k) over N_1 + … + N_k = N, 1 ≤ N_c ≤ pq;
  new_k (for p = 5 and p = 7 only; otherwise old_k alone) := max over N\* = 1, …, min(pq, m − 2(k − 1)) of 2^(−(max(E_min(k), ρ₁(N\*) + k − 2) + 1 − s))·BT_p(max(N\*, ⌈m/k⌉), N\*), s = min(p − 1, N\*), where BT_p(R, N) is the largest product of the numbers c over the s largest of N classes, each of at least one element, that hold R elements in all.
- **T_J(d\*, m)**: the same with min(2^(−max(E_min(k), R_k(N) − 1)), W(k)) in old_k, where W(k) = W′_α(k) of `kpairs/p2`'s Lemma J′ if (p, q) = (5, 7) and W_α(k) of its Lemma J (ii) otherwise (p the smaller prime).

**Theorem A (the sum).** *Given: Proposition A7; that different fully live divisors have different patterns (`root/one`'s (T6): "A fully live d is determined by its primes and their ranks: d ↦ d\* := ∏ p^(j_p(d)) is one to one", for every fully live d; `quarter/two` §3 has the sentence for composite d); the tail of the limit texts: the patterns with N(d\*) > 33 have Σ 2^(−(N(d\*)−2)) < 0.0000574, which is the sum of `root/one`'s 5.5·10⁻⁵ for N ≥ 63 (its §4, which rests on a constant x < 0.5783 of a text that I did not open) and of the 2.4·10⁻⁶ that `kconst/one`'s program gives for 35 ≤ N ≤ 61 (its §6; formed again here: 2.317·10⁻⁶); the number 0.0000574 itself stands in neither of the two texts, it is quoted by P1's Corollary 3 (ii) in the combination text.* For every even m, every odd n and every multiset B of m elements of Z_n:

  **|N′(B)| ≤ 2^m·U(m)**, U(m) := Σ over the prime power patterns (p, j), p ≥ 5, N(p^j) ≤ min(33, m), of max( Σ_att T_C(d\*, m), Direct(p, j, m) + Σ_att T_J(d\*, m) )
    + Σ over the patterns d\* with three primes or more, all ≥ 5, N(d\*) ≤ min(33, m), G ≤ ⌊(m − P)/2⌋ + 1, of 2^(−E_min(G)−1)
    + [m ≥ 38]·0.0000287,

where Σ_att runs over the two-prime patterns {(p, j), (q, j′)} with q > p and N ≤ min(33, m) ("attached" to (p, j), as in `kpairs/p2` §2.6). |N′(B)| being even (J's text, (J3)): **|N′(B)| ≤ NP\*(m) := 2·⌊2^(m−1)·U(m)⌋.** Without `kpairs/p2`'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): **|N′(B)| ≤ 2^m·U°(m)**, where U°(m) has Direct(p, j, m) + Σ_att T_C(d\*, m) in the place of the maximum, and **NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.**

(In the text as returned the last term began at m = 36. It is needed from 38 on only: no pattern with N(d\*) > 33 has 2(G − 1) + P ≤ 36. This is referee sab's offered change, proved in part 3; it lowers NP\*(36) and no other number.)

**Theorem B (the numbers; by program, exact fractions).** *Given: Theorem A; the program `sanum2.py` with `salib.py` (integers and fractions only; `sanum2.py` asserts the strict inequalities of (a)).*

- **(a)** For every even m with 10 ≤ m ≤ 200 the number NP\*(m) is the one in `np-star.tsv` (second column; the table of part 9 has m = 26, …, 80 and every tenth m beyond); in particular NP\*(26) = 145308, NP\*(36) = 115552024 (in the text as returned: 117524274) and NP\*(40) = 1747025862. For every even m with 26 ≤ m ≤ 200: **NP\*(m) < min(0.0034766·2^m, 0.035·C(m, m/2))**, which is the planner's (S1) for these m, with the quotients of part 0.
- **(b)** (The row without the transfer; the finding is referee sac's, formed again by `sanum2.py`.) For every even m with 10 ≤ m ≤ 200 the number NP°(m) is the one in `np-star.tsv` (column "NP° (without Lemma J, J′)"); NP°(26) = 242720, which is above 0.0034766·2^26 (1.0403 of it), and NP°(28) = 898444. For every even m with **28 ≤ m ≤ 200**: **NP°(m) < min(0.0034766·2^m, 0.035·C(m, m/2))** (0.9627 of the smaller at 28, 0.7061 at 40). So Lemma J (ii) and Lemma J′ of `kpairs/p2`, and with them Lemma A4, carry (S1) at m = 26 and at no other even m up to 200.
- **(c)** (The four rows.) With Lemma A6 and with the transfer (NP\*): below both numbers of (S1) at every even m from 26 to 200. Without Lemma A6, with the transfer (the column "without Lemma A6" of `np-star.tsv`): the same sizes. With Lemma A6, without the transfer (NP°): from 28 to 200, not at 26. Without both: not at 26, 28, 30, 32; from 34 to 200.

NOT covered: any m > 200.

**Remark A8** is unchanged. **Remark A9**: (2) is rewritten around the count of the search's multiset; (iv) says "from 38 on"; (vi) is new (saa's lead).

**Remark A10 (four findings of the referees; each is its referee's own, checked by me as said, and read by nobody but its referee and me).**

- (1) *Signings with two least divisors (referee saa).* On Z_35 with every residue once and all signs +, S = Φ_5·Φ_7·Φ_35: bad at 5, 7 and 35 and not at 1 (the sum is 35), with the two least divisors 5 and 7. At 26 elements: 26 different elements of Z_385 with a signing of sum 10 that is bad at 5 and at 77 and at no other divisor of 385; 5 and 77 are fully live for it (the multiset and the signing are in the referee's `twoleast.out`; both examples counted again by `sacount26.py`). So the sum of Lemma A1 counts some signings twice already at the first size of the round. *And (by hand; the referee's, proved here in two lines):* if m is even and a signing has two least divisors p^a and q^b that are powers of different primes ≥ 5, then m ≥ 70. *Proof.* It is bad at p^a, so every cell of p^a is flat and the sum of all signs is p·Σ_c u_c, a multiple of p; likewise a multiple of q. It is not bad at 1, and m is even: the sum is a nonzero even multiple of pq, so m ≥ 2pq ≥ 70. ∎ So below 70 elements a signing that the sum of Lemma A1 counts twice has a least divisor with two primes or more. (In the search's multiset of 26 elements no signing is counted twice: Remark A9 (2).)
- (2) *Why no count below twenty elements can test the transfer (referee sab).* Let m be even, d = pq with primes 5 ≤ p < q, and let NSB(p, 1) or NSB(q, 1) hold. If n_d(B) > 0, then m ≥ 2(p + q) − 4, which is 20 for {5, 7}. *Proof (the referee's sketch, written out and checked by me).* d has one cell; let n_(i,x) be the number of elements at the place (i, x) and s_(i,x) the sum of their signs. A signing bad at pq has s_(i,x) = f_i + g_x (additive form). If g were constant, the sum at a primitive q-th root would be Σ_x θ^x·Σ_i (f_i + g_x) = 0 and the signing would be bad at q; so for a signing counted by n_d, g is not constant, and likewise f. Let NSB(p, 1) hold: the p rows hold numbers of one parity, and m is even and p odd, so every row holds an even number. The row i holds ≡ Σ_x (f_i + g_x) ≡ f_i + Σ_x g_x (q is odd), so all f_i have one parity; f is not constant, so two rows i, i′ have f_i − f_(i′) = a, even and not 0. Then s_(i,x) − s_(i′,x) = a for each of the q columns x, so the two places (i, x), (i′, x) hold at least two elements together: 2q elements in these two rows. No row is empty (an empty row j has f_j + g_x = 0 for all x, and g would be constant), and every row holds an even number: the other p − 2 rows hold at least 2 each. So m ≥ 2q + 2(p − 2). With NSB(q, 1) the same with rows and columns exchanged. ∎ In the counts: no two-prime divisor with NSB at the smaller prime had a signing below 20 elements (mine; referee sab's 2096 pairs at m ≤ 18), and at 20 and 22 elements the count is at most 1/64 of the bound of Lemma J′ (mine: 20 cases; referee sab: 3; referee sac: 135). The statement is for d = pq only; for higher ranks I have the counts alone.
- (3) *The tail from 38 (referee sab's offered change 1).* Proved in part 3 (proof of Theorem A) and taken into Theorem A.
- (4) *The size of the tail (a lead of referee sab's, its offered 2; not proved by the referee, and not by me).* By the referee's sums with `root/one`'s product formula the patterns without 3 with 35 ≤ N ≤ 61 add 2.2377·10⁻⁷, and the partial sum over 63 ≤ N ≤ 301 is 3.4·10⁻¹² for all patterns, against the 5.5·10⁻⁵ allowed. (The first number agrees with the 2.24·10⁻⁷ of a remark that P2's text carries from its referee; I formed neither.) If the rest beyond 301 were closed by `root/one`'s own geometric bound, the tail term would all but vanish and NP\*(m) would fall by 1.8 per cent at 40 and 4.4 per cent at 200.

## What I could not do

- A proof for m > 200.
- A count that tests Lemma J′ sharply. By Remark A10 (2) no multiset below twenty elements can at d = pq, and every count so far is at 1/64 of the bound.
- The two leads (Remark A9 (3) (vi) and Remark A10 (4)): saa's 8192 and sab's sums are not formed again by me.
- A second look at P2's proof of Lemma J (ii) line by line.
- A second program of my own for the rows of Theorem B (b), (c); by its report referee sac's program has the same 242720 at 26.
- A count at a three-prime divisor or a rank above 2.

## The new title, first sentence and part 0, whole

# The bound divisor by divisor (role S, author a), as revised after three referees: |N′(B)| ≤ NP\*(m) with NP\*(26) = 145308 and NP\*(m) < min(0.0034766·2^m, 0.035·C(m, m/2)) for every even m from 26 to 200; a second row NP°(m) without the two lemmas of `kpairs/p2`, which does the same from 28 to 200; the prime power terms proved without any weight of the limit texts

**Proved here on paper, for every even m, every odd n and every multiset B of m elements of Z_n. (1) On the prime power footing, GIVEN only Lemma 1 (cells) of `quarter/two` with its statement (1), the step inside the proof of its Lemma 2, c_a·c_b ≤ c_(a+b) of its §2, and Lemma J1 (i) and (F2) of J's text: |N′(B)| ≤ Σ over the fully live divisors d > 1 of n prime to 3 of n_d(B), the number of signings bad at d and at no proper divisor of d (Lemma A1); the inequality of the lead's point 3, n_d(B) ≤ c_(h_d)·2^m·P(N_d(D′_d), v_d ≡ r_d) for any nonempty class modulo d (Lemma A2); and n_d(B) ≤ 2^m·Direct(p, j, m) for every d that is a power of one prime (Lemma A3, Proposition A7 (0), (a)), which is 83.0 to 91.8 per cent of the bound below. (2) On the full footing, GIVEN in addition: Lemmas N and R of `kconst/one` as they are used in the proof of its Lemma C; Lemma B and (T6) of `root/one`; the tail Σ over N(d\*) > 33 of 2^(−(N(d\*)−2)) < 0.0000574, which is the sum of `root/one`'s 5.5·10⁻⁵ for N ≥ 63 (its §4) and of the 2.4·10⁻⁶ that `kconst/one`'s program gives for 35 ≤ N ≤ 61 (its §6); (J3) of J's text; and Lemma J (ii) and Lemma J′ of `kpairs/p2` (with what these two are themselves given): |N′(B)| ≤ 2^m·U(m) (Theorem A), and without those two lemmas of `kpairs/p2`: |N′(B)| ≤ 2^m·U°(m). By a program in exact fractions (Theorem B): the even numbers NP\*(m) = 2⌊2^(m−1)U(m)⌋ and NP°(m) = 2⌊2^(m−1)U°(m)⌋ for every even m from 10 to 200, with NP\*(m) < min(0.0034766·2^m, 0.035·C(m, m/2)) for every even m from 26 to 200, which is the planner's lemma (S1) for these m, and NP°(m) below both numbers for every even m from 28 to 200 and not at 26. NOT proved: anything for m > 200 (so not (S1) "for every even m ≥ 26"); β(m) < 1/√m for any m; that NP\*(m) is the largest |N′| (it is 1.21 to 1.27 times the searcher's counts at 26 to 60); the lemmas of the limit texts themselves. The lead's points 1 to 3 stand; its arithmetic (point 5) does not, in three places (Remark A8).** Written by one fresh instance on 2 December 2026 (the text as returned: `result.as-returned.md`); proofs by hand; programs of my own for the numbers and for exact counts; read as returned by three referees, a part each (part 0, item 7); revised after their reports on the same day (part 10); what the revision added has been read by nobody; not in Lean, read by no person.

## 0. In short

1. **The lead's inequality is true** (Lemma A2 (iv)): for even m, |N′(B)| ≤ 2^m·Σ over the fully live d > 1 prime to 3 of c_(h_d)·P(N_d(D′_d), v_d ≡ r_d), each term with any nonempty class modulo d. "Fully live", cells, ranks, patterns are the same for B and for the decoration beside the class (they are defined by which classes are occupied). The event that the identity gives is M_d ("not the value at ANY proper divisor"), which is inside the N_d of the limit texts.
2. **Its arithmetic is wrong in three places** (Remark A8). (a) At the first live level of 5 the largest class is at least m/5 only if that level has ONE cell; with k cells it is m/(5k), and the weight barely falls (257/32768 to 256/32768): c_⌈m/10⌉/128 is 0.00293·2^m at m = 40, and the lead's sum with every number of cells is 0.003851·2^m there, above 0.0034766·2^m. (b) P2's weights for two primes (Lemmas J, J′) hold only under NS(p, a); otherwise the weight is Lemma C's (1/256 for {5, 7}), and with the class alone that is 0.00195·2^m for every m ≤ 70. (c) For several cells or primes the largest class modulo d can be a single element.
3. **What I did.** (a) The prime powers need neither class nor weight: a signing bad at p^a and not at 1 has all cells flat and not all values 0, so n_d ≤ 2^m(∏a_c − ∏b_c), with the cell probabilities exact (Lemma A3; this is the analysis of `root/one` §6, kept exact). For one cell of 5 it is the lead's exact sum; the maximum over all numbers of cells is found by tables. (b) For even m, NS(p, a) is a property of B alone (Lemma A4), so P2's grouping carries over: either the prime power term vanishes, or Lemma J holds. (c) For two primes the weight 2^(−E) is taken with the ranks of the sets of occupied places, E + 1 ≥ Σ ρ₁(#O_c) (Lemma A5; the inequality that is used stands in `kconst/two`), which ties the number of occupied classes to the weight; and the places of an independent set each pay their own c (Lemma A6), used with the four (six) largest classes of the largest cell when the smaller prime is 5 (7).
4. **The numbers** (Theorem B (a); `np-star.tsv` has every even m from 10 to 200, part 9 the table):

   | m | NP\*(m) | of 2^m | of C(m, m/2) | of J's 2⌊0.0046355·2^(m−1)⌋ | of 0.0034766·2^m | of 0.035·C(m, m/2) |
   |---|---|---|---|---|---|---|
   | 26 | 145308 | 0.002165 | 0.01397 | 0.4671 | 0.6228 | 0.3992 |
   | 28 | 549620 | 0.002047 | 0.01370 | 0.4417 | 0.5889 | 0.3914 |
   | 30 | 2084692 | 0.001942 | 0.01344 | 0.4188 | 0.5585 | 0.3840 |
   | 32 | 7975584 | 0.001857 | 0.01327 | 0.4006 | 0.5341 | 0.3791 |
   | 34 | 30051774 | 0.001749 | 0.01288 | 0.3774 | 0.5031 | 0.3679 |
   | 36 | 115552024 | 0.001682 | 0.01273 | 0.3627 | 0.4837 | 0.3638 |
   | 38 | 451888066 | 0.001644 | 0.01278 | 0.3546 | 0.4729 | 0.3653 |
   | 40 | 1747025862 | 0.001589 | 0.01267 | 0.3428 | 0.4570 | 0.3621 |
   | 50 | 1558972367494 | 0.001385 | 0.01233 | 0.2987 | 0.3983 | 0.3524 |
   | 60 | 1441155585466156 | 0.001250 | 0.01219 | 0.2697 | 0.3595 | 0.3482 |
   | 80 | 1277426094945713450442 | 0.001057 | 0.01188 | 0.2279 | 0.3039 | 0.3395 |
   | 100 | 1187145118815477805560259140 | 0.000936 | 0.01177 | 0.2020 | 0.2694 | 0.3362 |
   | 150 | 1089051283537538117541927483599348479201200 | 0.000763 | 0.01173 | 0.1646 | 0.2195 | 0.3352 |
   | 200 | 1058484554679233225631660308379461544546511918310949647780 | 0.000659 | 0.01169 | 0.1421 | 0.1895 | 0.3340 |

   (The row 36 is new: the text as returned had 117524274 there, with the tail term from 36; Theorem A.) For every even m from 26 to 200, NP\*(m) is below 0.6229 of the smaller of the two numbers of (S1) (the largest quotient, 0.622809…, is at 26; from 66 on the smaller is 0.035·C(m, m/2), with quotients near 0.34). As a share of C(m, m/2) it lies between 0.01166 and 0.01398 (least at 162, largest at 26). It is never below the searcher's counts: NP\*(m) is 1.2254, 1.2220, 1.2217, 1.2266, 1.2084, 1.2109, 1.2340, 1.2414, 1.2505, 1.2583, 1.2749 times the count at m = 26, 28, 30, 32, 34, 36, 40, 44, 48, 52, 60; and for r = 10, …, 24 the same program gives 4, 12, 46, 194, 696, 2744, 10774, 38578, which is 2.0, 1.5, 1.353, 1.426, 1.279, 1.260, 1.313, 1.247 times the exact NP(r) (those numbers stay; mine are bounds).
5. **The second row, and what the transfer carries** (Theorem B (b), (c); the finding is referee sac's, formed again by my program). Without Lemma J (ii) and Lemma J′ of `kpairs/p2`: NP°(26) = 242720, which is 1.0403 of 0.0034766·2^26, so (S1) fails at 26; NP°(28) = 898444 (0.9627 of the smaller number), NP°(40) = 2699193166 (0.7061), NP°(60) = 2123757091125284 (0.5298), NP°(100) = 1704742723219796543932311748 (0.4828), NP°(200) = 1483503516599053602544717355787475248560518894823782630836 (0.4681): below both numbers of (S1) at every even m from 28 to 200. So the transfer of P2's two lemmas to the decoration beside a class, which no count of mine or of the three referees has met nearer than a sixty-fourth of its bound, carries (S1) at 26 and at no other even m up to 200. The four rows: with Lemma A6 and the transfer, 26 to 200; without Lemma A6, with the transfer, 26 to 200; with Lemma A6, without the transfer, 28 to 200; without both, 34 to 200.
6. **Which term carries how much** (Remark A9). At 26: the group of the pattern 5 carries 80.7 per cent of U (74.6 per cent is the exact one-cell maximum of 5, 108432 signings at the lists (4,4,6,6,6), which occurs; 6.1 per cent the two-prime patterns with 5 under NS, nearly all {5, 7}); the group of 25: 11.8; the group of 7: 5.7; the rest 1.8. Over the rows of the table of part 9 the four shares lie in 77.7 to 80.7, 11.1 to 11.9, 4.5 to 6.0 and 1.7 to 6.6 per cent. The group of 5 is on the branch "NS holds" for every m ≥ 24. The prime power terms together, which are proved on the first footing, are 91.8 per cent of U(26) and 83.0 to 91.8 per cent for 26 ≤ m ≤ 200.
7. **Who has read it.** The text as returned was read by three referees, three fresh instances, each briefed to assume that the text is wrong, a part each. Referee saa (Lemmas A1 to A4 and Proposition A7 (a) with Direct; `../report-referee-saa.md`): "In my part the text stands as proved." Referee sab (Lemmas A5, A6, Proposition A7 (b) to (d), Theorem A; `../report-referee-sab.md`): "In my part the text stands: Lemma A5, Lemma A6, Proposition A7 (b), (c), (d) and Theorem A are proved as written, given the lemmas they name". Referee sac (the numbers; `../report-referee-sac.md`): "A program of my own, written from the words of Theorem A and Proposition A7 before I opened `salib.py`, `sanum.py` or `np-star.tsv`, gives the author's NP\*(m) at every even m from 10 to 200 and every term the author's files hold; Theorem B's claims hold in exact arithmetic; no exact count of mine is above a term or above NP\*(m)." What they required is wording, credit and "Given" lines (six, three and five changes; part 10 lists each with what I did), among them one untrue clause of Lemma A3 (iii), the definition of X_5, the credit of Lemma A5 and one untrue sentence of Remark A9; no number of Theorem B had to change. Their limits, in their words: sab, of P2's Lemma J: "counts reach T_J only at a factor 64 from its bound, so it stands as given, not as tested"; sac: "It stands as GIVEN, not as proved: I did not check the proofs, nor most of the forms in which the other texts' statements are taken." **What I added in the revision has been read by nobody:** the two footings and Proposition A7 (0); Theorem B (b) and (c) with the row NP°(m); the tail from 38 and with it the new NP\*(36) = 115552024; Remark A10 and the last item of Remark A9 (the referees' own findings, each checked by me as said there); test 7; part 10.
8. **Tests** (part 4): 15041 multisets of 10 to 22 elements on thirteen moduli, every signing and every divisor: no assertion failed; the set equality of Lemma A1, the identity of Lemma A2, Lemma A3 as an exact count, the rank formula, Lemma A6, the weights and the table terms, where a divisor of the pattern had a signing. Several bounds are attained there (ratio 1). After the reports: the search's multiset of 26 elements counted divisor by divisor (118578 = 107760 + 8192 + 2592 + 32 + 2, at 5, 7, 25, 11, 13), and the referees' two examples of a signing with two least divisors. The tests do not reach three primes, nor, but for that one multiset, any size of the round.

## Files

In `/home/agent3/lean/lift-check/even/below/sa/`:
- result.md
- result.after-referees.sha256
- result.changes-after-referees.diff
- np-star.tsv
- sanum2.py
- sacount26.py
- saquotes.out

`result.as-returned.md` is untouched. No two of my programs ran at once in the revision, and nothing of mine is left running.
