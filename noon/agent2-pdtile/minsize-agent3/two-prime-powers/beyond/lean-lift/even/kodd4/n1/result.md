# Role N1: Conjecture N holds for every finite set of odd primes, with a margin: N(𝒮) ≤ K_fam(𝒱) − W_non(G) + 0.5351·W_3(G) (28 November 2026, a fresh instance; briefs: `../brief-kodd4-COMMON.md`, `../brief-kodd4-n1.md`)

**Status after the referee (added 19:34 UTC, 28 November 2026).** Refereed by one fresh instance on 28 November 2026, briefed to assume that the text is wrong (its report: `../report-referee-n1.md`; its programs: `../referee-n1/`). Its verdict, in its words: "I found no gap in the proofs of Theorem 1, Corollary 2 or Lemmas 1 to 5, and no system above the family or above either claimed bound. One statement fails as worded: Observation 3 (b), which the theorem does not use. The other changes are wording." What it did not read or check (its section 5, in its words, shortened). Author's programs: "I read `const.py` and `order4.py` whole. I did not read `chk.py`, `lex.py`, `sysn.py`, `sysall.py`, `big.py`, `order_bad.py`, `ex313.py`, `patch*.py` or `part*.md`; I only compared their outputs with the tables. I reran none of them." Not opened: "`kodd4/n2/`, `kodd3/t/`, the referees' folders, any `expect*` or `score*` file, `brief-kodd4-n2.md`, `report-n1.md`." Of `kodd3/u`: "head, U2, U5 with its proof, and a grep of its changes"; of `kodd3/s`: "head, the definition of systems, Conjecture N, the statement of Theorem 7, and 2.5." The credit "mine" for the lex order and Lemmas 2 and 3: "checked only by a grep of u and s for the words; `kodd3/t` cannot be checked by me. Nothing was searched in print." Reach of its tests: "no system on more than seven primes; Lemma 3 by signings up to eight vertices; Lemma 5's sums in floating point and on finite ranges. For all primes the estimate stands on my reading of the hand proof." And: "Not checked: the text's clock times, run lengths and its §8." **Its seven required changes are made in this version** and listed, each with its place, the old wording and the new wording, in the new last section 9 ("Changes after the referee's report"), together with the additions that the coordinator asked for. **The referee has read the changes in a second look (28 November 2026): all seven made as required, no statement, constant or proof step changed beyond them, Observation 3 (b) and the sentences that leaned on it right as now written; its verdict: pass, with four sentences to replace, which are made; it has not read them as made.** No statement of Theorem 1, Corollary 2 or Lemmas 1 to 5, no constant and no proof step was changed beyond what the report requires (section 9 says exactly what was touched there: changes 5 and 6). The text as returned is kept, untouched, as `result.as-returned.md`.

**Status.** Found, proved, tested and written by one instance; first command 18:19, this text assembled at 18:53 UTC (both by the machine's clock). **When it was returned (18:53 UTC) it was refereed by nobody; since then it has had one referee (the paragraph above). Read by no person, nothing in Lean, nothing searched in print (no network).** The proof is by hand, about two pages (§2), and self-contained: it uses the definition of N and nothing else from the texts (their Proposition U5 is proved again as Lemma 1). There is **no finite range left to a program**: the estimate (Lemma 5) has the constant 0.5351 < 1 for every set of odd primes and every graph, so the programs here only test. Every lemma was tested with exact fractions by programs of mine (§3): no failure. What a referee should attack first is in §6; the observed constant is ten times smaller than the proved one (0.0538 against 0.5351), so the estimate has room for a slip of a factor, but the two structural lemmas (2 and 3) have none.

## 1. What is claimed

**Setting (the brief's).** 𝒱 a finite set of odd primes; a system 𝒮 on 𝒱 (sets A_p of p − 1 elements, independent uniform signs on the elements); p flat, e_p, compatible as in the brief; N(𝒮) := E[number of different integers Σ_(p∈T) e_p·p over the sets T of flat, pairwise compatible primes with #T odd]; f_p := 2^(−(p−2)), f(S) := ∏_(p∈S) f_p; K_fam(𝒱) := N of the system with pairwise disjoint A_p. **G** := the *sharing graph* of 𝒮 on 𝒱 (an edge pq iff A_p ∩ A_q ≠ ∅); a set of primes is *independent* if it contains no edge. W_all(𝒱) := Σ f(T) over the T ⊆ 𝒱 of odd size; W_ind(G) the same sum over the independent T; **W_non(G)** := W_all − W_ind (the weight of the odd sets that contain an edge); **W_3(G)** := Σ f(T) over the 3-sets T that contain an edge (so W_3 ≤ W_non).

> **Theorem 1.** For every finite set 𝒱 of odd primes (3 need not be in it, and 𝒱 need not be an initial segment) and every system 𝒮 on 𝒱 with sharing graph G:
>  **K_fam(𝒱) − N(𝒮) ≥ W_non(G) − X(G) ≥ W_non(G) − 0.5351·W_3(G) ≥ 0.4649·W_non(G)**,
> where X(G) := (1/2)·Σ f(Y)·z(M) over the *bad* pairs M ⊆ Y ⊆ 𝒱 (defined in 2.3, 2.4: z(M) is the number of ways to give the primes of M signs with sum 0, up to the common sign; (Y, M) is bad if Y contains an edge, or if some prime w ∉ Y is adjacent to a larger prime of M and smaller than a second prime of M). X(G) depends on G and 𝒱 only and is a finite sum.
>
> **Corollary 2 (Conjecture N, for all 𝒱).** N(𝒮) ≤ K_fam(𝒱) for every system on every finite set of odd primes. Equality holds exactly when no odd set of primes contains an edge, that is when no element is shared, or when 𝒱 has two primes (then N(𝒮) = f_p + f_q whatever is shared; this is the brief's case {3, 5}). In every other case N(𝒮) ≤ K_fam(𝒱) − 0.4649·f_p f_q·W_all(𝒱 ∖ {p, q}) for each edge pq.

The proof has five lemmas, each stated with its hypotheses in §2:

> **Lemma 1** (= Proposition U5 of `kodd3/u`, proved again). For every order U_1, …, U_k of the maximal independent sets of G: N(𝒮) ≤ W_ind(G) − LB(G), LB(G) := Σ_j E_fam[loss(2^(U_j)) − loss(2^(U_j) ∩ (2^(U_1) ∪ … ∪ 2^(U_(j−1))))].
> **Lemma 2** (graphs only). With the maximal independent sets in lex order (the set containing the smallest prime of the symmetric difference first): if T is new at step j, T′ lies in an earlier set but not in U_j, and T ∪ T′ is independent, then some prime w outside T ∪ T′ is adjacent to a larger y ∈ T △ T′ and smaller than a y′ ∈ T △ T′ on the other side.
> **Lemma 3** (every signing). With the lex order, loss(2^𝒱) − Σ_j [loss(2^(U_j)) − loss(2^(U_j) ∩ ℐ_(j−1))] ≤ the number of bad coinciding pairs.
> **Lemma 4** (family's law). The expected number of pairs of different flat odd sets with equal sums, union Y and symmetric difference M is f(Y)·z(M)/2.
> **Lemma 5** (the estimate; all primes). X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G) (with "<" when W_3(G) > 0), with Π_5 = ∏_(p≥5)(1 + f_p), B′ = F_5 + (7/2)Q_5·e^(2F_5), B = F_5 + 2Q_5·e^(2F_5), F_5 = Σ_(p≥5) f_p, Q_5 = Σ_(p≥5) f_p² (over all primes ≥ 5).

> **Observation 3 (the order matters; exact).** (a) Lemma 1's bound depends on the order. For 𝒱 = {3, 5, 11, 13, 23, 29} with the two edges 11–23 and 13–29: with the lex order Loss − LB = 0.000026·W_non; with the reversed order Loss − LB = 25.48·W_non, and the bound proves nothing (`order_bad.out`). (b) For two disjoint edges, every one of the 24 orders leaves pairs of independent sets T, T′ with independent union uncompared (`order4.out`). They are missed coincidences when a relation joins them. On some sets of primes every order then misses coinciding pairs without an edge (for instance {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19); on the set of (a), 16 of the 24 orders miss none. So the brief's thought (a) is not true of Loss − LB in general, whatever the order. (The wording of (b) up to here is the referee's. Its two claims, what it found and what I found with a program of my own, `obs3chk.py`, which for each of the 24 orders counts the pairs of odd independent sets T, T′ with independent union and a relation on T △ T′ that the order leaves uncompared, and computes Loss − LB exactly. On the set of (a), {3, 5, 11, 13, 23, 29} with the edges 11–23 and 13–29: the referee found that 16 of the 24 orders, the lex order among them, miss no coinciding pair without an edge, that those 16 give Loss − LB = 0.000026·W_non and the other 8 give 25.479·W_non; I found the same (`obs3chk_6.out`): 16 orders leave no such pair uncompared, the lex order among them, and all 16 have Loss − LB = 17826561/1180591620717411303424 = 0.000026·W_non; the other 8 leave some, and all 8 have 17592203870977/1180591620717411303424 = 25.479018·W_non. On {3, 5, 7, 11, 13, 17, 19} with the edges 11–17 and 13–19: the referee found that all 24 orders miss such pairs, that lex gives 0.000177·W_non and that the largest is 0.401957·W_non; I found the same (`obs3chk_7.out`): all 24 orders leave such pairs uncompared (the lex order eight of them), and Loss − LB takes six values, four orders each: 0.000177 (the smallest; the lex order has it), 0.001649, 0.005834, 0.007403, 0.401858 and 0.401957 (the largest) times W_non.) The brief's thought (a) reads: "everything that the right side counts contains an edge pq together with at least two further primes of a relation". What is true with the lex order is Lemma 2: a missed pair without an edge has a prime w outside it that is adjacent to one prime of its relation and smaller than two of them, and exchanging the second for w gives a set with an edge that is at least four times heavier. That is kind (B2), and it is where the order by size is used.

**Not proved / limits.** (1) The constant 0.5351 is far from sharp: on all graphs computed X(G)/W_3(G) ≤ 0.053824 (single edge 17–19 among the primes to 31), and the true K_fam − N can be larger than W_non − X (for one element shared between 11 and 13 on {3, 5, 11, 13} it equals W_non), but is often equal: the first inequality of Theorem 1 is an equality in 6,238 of the 6,316 systems with a shared element on {3, 5, 11, 13} (so also in the counts that follow) (in the other 78 the left side is larger), in all 39 on {3, 5, 7}, and in 19,346 of the 19,468 on {3, 7, 13, 17} (these are the referee's counts; my recount with `eqcount.py`, every system on each set, finds the same three, and equality also in all 2 on {3, 5}, all 39 on {3, 5, 11} and all 174 on {5, 7, 11}: `eqcount.out`, `eqcount_3_7_13_17.out`). Example (the referee's): one element shared between 3 and 13 on {3, 5, 11, 13} gives 1039/2^25 on both sides. (2) Nothing here concerns decorations, K_odd or the texts' reduction: I prove the brief's self-contained statement only. Whether "Conjecture N ⟹ K_odd = c\*" (the text `kodd3/s`, Theorem 7; `kodd3/u`, U8 (e), which has a further unproved estimate) holds I did not check.

## 2. Proofs

Throughout, 𝒱 is a finite set of odd primes, f_p = 2^(−(p−2)), f(S) = ∏_(p∈S) f_p (f(∅) = 1), G a graph on 𝒱, ℐ the family of its independent sets (the sets without an edge; ∅ and the single primes are in ℐ). A *signing* is a pair (F, e): a set F ⊆ 𝒱 (the flat primes) and signs e_p = ±1 for p ∈ F; a signing of the elements of a system gives one. For a signing and a family 𝒜 of subsets of 𝒱: 𝒜° := the members of 𝒜 of odd size that lie in F; σ(T) := Σ_(p∈T) e_p·p; val(𝒜) := {σ(T) : T ∈ 𝒜°}; loss(𝒜) := #𝒜° − #val(𝒜) ≥ 0. The *family's law*: the events p ∈ F independent with probabilities f_p, the signs independent and uniform. Loss(𝒱) := E_fam[loss(2^𝒱)], so K_fam(𝒱) = W_all(𝒱) − Loss(𝒱).

### 2.1 Lemma 1 (Proposition U5 of the text `kodd3/u`, proved again here so that nothing rests on that text)

(a) *For every signing and all families 𝒜, ℬ: loss(𝒜 ∪ ℬ) ≥ loss(𝒜) + loss(ℬ) − loss(𝒜 ∩ ℬ).* Indeed #(𝒜∪ℬ)° = #𝒜° + #ℬ° − #(𝒜∩ℬ)°, val(𝒜∪ℬ) = val(𝒜) ∪ val(ℬ) and val(𝒜∩ℬ) ⊆ val(𝒜) ∩ val(ℬ), so #val(𝒜∪ℬ) = #val(𝒜) + #val(ℬ) − #(val(𝒜) ∩ val(ℬ)) ≤ #val(𝒜) + #val(ℬ) − #val(𝒜∩ℬ).

(b) *If U ∈ ℐ for the sharing graph of a system 𝒮, the pair (F ∩ U, the signs on F ∩ U) has under 𝒮 the family's law.* The sets A_p, p ∈ U, are pairwise disjoint; "p flat with sign s" says that the p − 1 signs on A_p are s; these events for different p ∈ U depend on disjoint sets of independent signs, and each has probability 2^(−(p−1)) = f_p/2.

(c) Let U_1, …, U_k be the maximal independent sets of G in any order, ℐ_0 := ∅, ℐ_j := 2^(U_1) ∪ … ∪ 2^(U_j) (so ℐ_k = ℐ). By (a) with 𝒜 = ℐ_(j−1), ℬ = 2^(U_j), j = 1, …, k (loss(∅) = 0), for every signing

 loss(ℐ) ≥ Σ_(j=1..k) λ_j, λ_j := loss(2^(U_j)) − loss(2^(U_j) ∩ ℐ_(j−1)).

λ_j is a function of F ∩ U_j and the signs there. Put LB(G) := Σ_j E_fam[λ_j] (it depends on G and on the order). By (b), E_𝒮[λ_j] = E_fam[λ_j]; and E_𝒮[#ℐ°] = Σ over the odd T ∈ ℐ of P_𝒮(T ⊆ F) = Σ f(T) = W_ind(G), again by (b). The definition of N is N(𝒮) = E_𝒮[#val(ℐ)] = E_𝒮[#ℐ°] − E_𝒮[loss(ℐ)]. Hence

 **N(𝒮) ≤ W_ind(G) − LB(G), that is K_fam(𝒱) − N(𝒮) ≥ W_non(G) − (Loss(𝒱) − LB(G)).** ∎

### 2.2 Lemma 2 (the order)

Order the primes of 𝒱 by size. For T ∈ ℐ let g(T) be the *greedy completion*: start with S = T; go through the primes w ∉ T in increasing order and put w into S if w is adjacent to no member of the present S. g(T) is a maximal independent set containing T. Order the maximal independent sets by: U before U′ if the smallest prime of U △ U′ lies in U (the *lex order*; sets with small primes come first); call them U_1, …, U_k in this order, and first(T) := the least j with T ⊆ U_j.

(i) *U_(first(T)) = g(T).* Let U ⊇ T be maximal independent, U ≠ g(T), and w the smallest prime of U △ g(T). If w ∈ U ∖ g(T): w ∉ T, and at its turn w was refused, so w is adjacent to a member of T or to a prime put in before it; the latter is smaller than w and in g(T), hence in U (the two sets agree below w); in both cases w is adjacent to a member of U: impossible. So w ∈ g(T): g(T) comes before U.

(ii) *Let T, T′ ∈ ℐ with T ∪ T′ ∈ ℐ, j := first(T), T′ ⊆ U_i for some i < j, and T′ ⊄ U_j. Then there are x ∈ T′ ∖ T, t ∈ T ∖ T′ and primes u ≠ v outside T ∪ T′ with u adjacent to x, u < x, v adjacent to t, v < t. Consequently there is a prime w ∉ T ∪ T′ and two different y, y′ ∈ T △ T′ (on opposite sides) with **w adjacent to y, w < y and w < y′**.*
Proof. U_j = g(T) by (i). Take x ∈ T′ ∖ U_j; x ∉ T. In the greedy completion of T, x was refused: it is adjacent to a member of T (impossible, T ∪ T′ ∈ ℐ) or to a prime u < x put in before it; u ∈ U_j ∖ T, and u ∉ T′ because T′ is independent and contains x. Let v be the smallest prime of U_i △ U_j; v ∈ U_i (U_i comes before U_j), so v ∉ U_j, v ∉ T, and v was refused: it is adjacent to a prime put in before it, which is < v, lies in U_j, hence in U_i, impossible as v ∈ U_i; or to some t ∈ T. This t is not in U_i (it is adjacent to v ∈ U_i), so t ∈ U_j ∖ U_i, t ≠ v, and t > v by the choice of v; t ∉ T′ (T′ ⊆ U_i); v ∉ T′ (v is adjacent to t and T ∪ T′ ∈ ℐ). u ≠ v since u ∈ U_j, v ∉ U_j. Finally u ≠ t (u ∉ T). If u < t take (w, y, y′) = (u, x, t). If u > t then v < t < u < x and take (w, y, y′) = (v, t, x). ∎

### 2.3 Lemma 3 (what Loss − LB counts, signing by signing)

For a signing call an unordered pair {T, T′} of different members of (2^𝒱)° with σ(T) = σ(T′) a *coinciding pair*, with union Y = T ∪ T′ and difference M = T △ T′. It is **bad** (for G) if
 (B1) Y ∉ ℐ, or
 (B2) Y ∈ ℐ and there are a prime w ∉ Y and two different y, y′ ∈ M with w adjacent to y, w < y, w < y′.

*With the lex order of Lemma 2, for every signing: loss(2^𝒱) − Σ_j λ_j ≤ the number of bad coinciding pairs.*

Proof. Since ℐ_j ∖ ℐ_(j−1) = 2^(U_j) ∖ (2^(U_j) ∩ ℐ_(j−1)): λ_j = #(ℐ_j ∖ ℐ_(j−1))° − #(val(2^(U_j)) ∖ val(2^(U_j) ∩ ℐ_(j−1))). And loss(2^𝒱) = Σ_j #(ℐ_j ∖ ℐ_(j−1))° + #(2^𝒱 ∖ ℐ)° − Σ_j #(val(ℐ_j) ∖ val(ℐ_(j−1))) − #(val(2^𝒱) ∖ val(ℐ)). Now val(ℐ_j) ∖ val(ℐ_(j−1)) = val(2^(U_j)) ∖ val(ℐ_(j−1)) ⊆ val(2^(U_j)) ∖ val(2^(U_j) ∩ ℐ_(j−1)). So

 loss(2^𝒱) − Σ_j λ_j = Σ_j #D_j + #E,

D_j := {v ∈ val(2^(U_j)) : v ∉ val(2^(U_j) ∩ ℐ_(j−1)), v ∈ val(ℐ_(j−1))}, and E := the sets T ∈ (2^𝒱 ∖ ℐ)° with σ(T) ∈ val(ℐ) or with an earlier set (in a fixed order of 2^𝒱 ∖ ℐ) of (2^𝒱 ∖ ℐ)° of the same sum (the members of (2^𝒱 ∖ ℐ)° outside E are the first sets of the values in val(2^𝒱) ∖ val(ℐ), one for each).
*To each v ∈ D_j* give a pair {T, T′}: T ∈ (2^(U_j))° and T′ ∈ ℐ_(j−1)° with σ(T) = σ(T′) = v. Then T ∉ ℐ_(j−1) and T′ ⊄ U_j (else v ∈ val(2^(U_j) ∩ ℐ_(j−1))); so first(T) = j > first(T′). The pair gives back v (its sum) and j (the larger of the two numbers first(·)). If T ∪ T′ ∉ ℐ it is bad by (B1); otherwise Lemma 2 (ii) applies and it is bad by (B2).
*To each T ∈ E* give the pair {T, T′} with T′ ∈ ℐ° of the same sum if there is one, otherwise T′ := the first set of (2^𝒱 ∖ ℐ)° with that sum (T′ ∉ E, T′ ≠ T). It is bad by (B1), and it gives back T (its only member outside ℐ, or its only member in E).
Pairs of the first kind have both members in ℐ, pairs of the second kind have not: all the pairs are different. ∎

### 2.4 Lemma 4 (the family's expected number of coinciding pairs)

A *relation* on a nonempty set M of primes is a choice of signs η_p (p ∈ M) with Σ η_p·p = 0, up to the common sign; z(M) := their number. z(M) = 0 unless #M is even and ≥ 4 (the primes are odd and different). *For Y ⊆ 𝒱 and M ⊆ Y: E_fam[number of coinciding pairs with union Y and difference M] = f(Y)·z(M)/2.*

Proof. Let C = Y ∖ M. The pairs with union Y and difference M are the pairs {A ∪ C, B ∪ C} with {A, B} an unordered split of M into two parts (one may be empty); #A ≡ #B (mod 2) as #M is even, and both sets are odd iff #A ≡ #C + 1. There are 2^(#M−2) such splits (of the 2^(#M−1) sets A of the right parity, A and M ∖ A are different and both counted). For one split the event is: Y ⊆ F, of probability f(Y), and Σ_A e_p p = Σ_B e_p p; the signs e on M with this property correspond one to one to the signs η with Σ_M η_p p = 0 (η = e on A, −e on B), which are 2·z(M) of the 2^(#M). So the expectation is 2^(#M−2)·f(Y)·2z(M)/2^(#M) = f(Y) z(M)/2. ∎

So, with X(G) := E_fam[number of bad coinciding pairs] = (1/2)·Σ f(Y)·z(M) over the *bad* (Y, M) (M ⊆ Y ⊆ 𝒱, z(M) > 0, and (B1) or (B2) for Y, M), Lemmas 1 and 3 give

 **K_fam(𝒱) − N(𝒮) ≥ W_non(G) − X(G).**  (2.1)

### 2.5 Lemma 5 (the estimate): X(G) ≤ c·W_3(G), c = 0.5351

Constants (sums and products over ALL primes ≥ 5; `const.py`, exact fractions with the tail Σ_(odd m ≥ 99) 2^(−(m−2)) = (4/3)·2^(−97)): F_5 := Σ f_p < 0.158731; Q_5 := Σ f_p² < 0.016606; Π_5 := ∏(1 + f_p) < 1.163035; e^(2F_5) < 1.373635.

**(α) A count of relations.** Let R be a set of at most three odd primes, and for a set M of primes write O := M ∖ R = {o_1 < … < o_k}. Let 𝔐 be a class of pairs (M, η) (set, relation on it) with O ⊆ {primes ≥ 5}, such that for every k and every o_1 < … < o_(k−1) the number of members of 𝔐 with these k − 1 smallest primes of O (and any o_k) is at most a_k. Then, for k ≥ 2,
 Σ over the members of 𝔐 with #O = k of f(O) ≤ (a_k/4)·Q_5·F_5^(k−2)/(k−2)!.
Indeed o_k ≥ o_(k−1) + 2, so f(O) ≤ f(o_1)⋯f(o_(k−2))·f(o_(k−1))²/4, and Σ over o_1 < … < o_(k−1) of f(o_1)⋯f(o_(k−2))·f(o_(k−1))² ≤ Q_5·(the (k−2)-th elementary symmetric sum of the f_p, p ≥ 5) ≤ Q_5·F_5^(k−2)/(k−2)!.
How a_k is found: a relation on M with given R-part (which primes of R are in M, with which signs) and given signs on o_1, …, o_(k−1), normalised by η(o_k) = −1, determines o_k = Σ_(p∈M∩R) η_p p + Σ_(i<k) η_i o_i; the opposite choice of all these signs gives −o_k, so at most half of the choices give a prime.

**(β) Kind (B1).** Let (Y, M) be bad with Y ∉ ℐ. Choose an edge {p, q} ⊆ Y, put s := min(Y ∖ {p, q}) (#Y ≥ #M ≥ 4) and Y_0 := {p, q, s}: a 3-set with an edge, every prime of Y ∖ Y_0 is > s ≥ 3. Call (Y_0, s) the *address* of (Y, M). A 3-set with an edge has at most three addresses (s is one of its primes and the other two are adjacent). Fix an address. The (Y, M) with this address have Y ⊇ Y_0, Y ∖ Y_0 ⊆ {primes > s}, so for fixed M (with O := M ∖ Y_0) the sum of f(Y) over the Y is at most f(Y_0)·f(O)·∏_(r > s)(1 + f_r) ≤ f(Y_0)·f(O)·Π_5. So the (Y, M) with this address weigh at most (1/2)·f(Y_0)·Π_5·Σ_M z(M)·f(O), the sum over the M with O ⊆ {primes ≥ 5}. In it, by (α) with R = Y_0: O = ∅ gives M ⊆ Y_0, no relation. k = 1: M = Y_0 ∪ {o}, and o is one of the four numbers |±p ± q ± s|, which are different (the eight sums ±p ± q ± s are pairwise different, so z(Y_0 ∪ {o}) = 1); so Σ f(o) ≤ F_5. k ≥ 2: the R-part has #(M ∩ R) ≡ k (mod 2): 6 + 8 = 14 signed parts for odd k, 1 + 12 = 13 for even k; with the 2^(k−1) signs and the halving, a_k ≤ 7·2^(k−1), and Σ_(k≥2) (7·2^(k−1)/4)·Q_5·F_5^(k−2)/(k−2)! = (7/2)·Q_5·e^(2F_5). Hence Σ_M z(M) f(O) ≤ **B′ := F_5 + (7/2) Q_5 e^(2F_5) < 0.238566**, and the bad pairs of kind (B1) weigh in all at most (3/2)·Π_5·B′·W_3(G) < 0.416190·W_3(G).

**(γ) Kind (B2).** Let (Y, M) be bad with Y ∈ ℐ; fix w, y, y′ as in (B2), s := min(Y ∖ {y, y′}), Y_0 := {w, y, s}: three different primes (w ∉ Y), with the edge wy: a 3-set with an edge. Address: (Y_0, s, y′); given Y_0 and s, w is the smaller of the other two. Fix an address. The (Y, M) with it have y, y′ ∈ M ⊆ Y, s ∈ Y, Y ∖ {y, y′, s} ⊆ {primes > s}; f(Y) = f_y f_(y′) f_s f(Y ∖ {y, y′, s}); for fixed M with O := M ∖ {y, y′, s} the sum over Y is at most f_y f_(y′) f_s·f(O)·Π_5 = f(Y_0)·(f_(y′)/f_w)·f(O)·Π_5. By (α) with R = {y, y′, s} (y and y′ are in M): k = 0: no relation; k = 1: s ∈ M and o is one of the four different numbers |±y ± y′ ± s| (the eight sums ±y ± y′ ± s are pairwise different, so z({y, y′, s, o}) = 1): Σ f(o) ≤ F_5; k ≥ 2: 4 signs of y, y′, times 2 for s if k is odd (s ∈ M) and 1 if k is even (s ∉ M), times 2^(k−1), halved: a_k ≤ 2^(k+1), and Σ_(k≥2) (2^(k+1)/4)·Q_5·F_5^(k−2)/(k−2)! = 2·Q_5·e^(2F_5). So Σ_M z(M) f(O) ≤ **B := F_5 + 2 Q_5 e^(2F_5) < 0.204351**. The sum over y′: y′ is a prime > w, so f_(y′)/f_w = 2^(−(y′−w)) with y′ − w even, different for different y′: Σ ≤ 1/4 + 1/16 + … = 1/3. With at most three s for a 3-set: the bad pairs of kind (B2) weigh at most 3·(1/3)·(1/2)·Π_5·B·W_3(G) < 0.118834·W_3(G).

Together X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G), with "<" when W_3(G) > 0 (when W_3(G) = 0, that is with no edge or with two primes, both sides are 0; in the same way the "<" at the ends of (β) and (γ) are "≤" when W_3(G) = 0). ∎

### 2.6 Theorem 1 and Corollary 2

(2.1) and Lemma 5: K_fam(𝒱) − N(𝒮) ≥ W_non(G) − 0.5351·W_3(G), and W_3(G) ≤ W_non(G) (the 3-sets with an edge are among the odd sets with an edge). If no odd set of primes contains an edge, then G has no edge (N(𝒮) = K_fam(𝒱): the law is the family's, Lemma 1 (b) with U = 𝒱) or 𝒱 = {p, q} with the edge pq (the only odd sets are the single primes, N(𝒮) = f_p + f_q = K_fam(𝒱)); otherwise W_non(G) > 0 and the inequality is strict. ∎

## 3. Tests (programs of mine, written from the definitions; exact fractions; no failure in any run)

Nothing is imported from the other folders. In the programs' printed lines "Theorem A" means Lemma 3, "LB_lex" is LB with the lex order, "kind B1/B2" as in 2.3. Largest set of primes in each test is named.

**Lemma 2, on graphs alone, on ALL pairs of independent sets (not only coinciding ones)** (`lex.py`; `lex_all5.out`, `lex_all6.out`, `lex_rand8.out`, `lex_rand10.out`). For each graph: (i) the first maximal independent set containing T is the greedy completion, for every independent T; (ii) for every pair (T, T′) in the situation of Lemma 2 (ii), the four primes x, t, u, v of the proof exist, and so does the witness (w, y, y′) with y, y′ on opposite sides. Every graph on 5 vertices (1,024 graphs, 476 cases (T, T′)) and on 6 vertices (32,768 graphs, 46,582 cases); 20,000 random graphs on 8 vertices (728,481 cases); 1,500 random graphs on 10 vertices (649,623 cases). No failure.

**Lemma 3 signing by signing, Lemma 4, and the size of X(G)** (`chk.py`). For a set of primes and a graph, for EVERY signing (F, e) of the family that has a coincidence: the left side of Lemma 3 (computed from the definition of loss, with the lex order) against the number of bad coinciding pairs (listed from the definition of (B1), (B2)); then E[left side] = Loss − LB, E[number of bad pairs] against the closed formula of Lemma 4, and against 0.54·W_non.

| primes | graphs | signings with a coincidence | Lemma 3 fails | Lemma 4's formula differs | graphs where (B1) alone is not enough for some signing | largest (Loss − LB)/W_non | largest X/W_non | file |
|---|---|---|---|---|---|---|---|---|
| 3, 5, 11, 13 | all 63 | 8 | 0 | 0 | 0 | 0.050000 (11–13) | 0.050000 | `chk_3_5_11_13_all.out` |
| 3, 5, 7, 11, 13 | all 1,023 | 48 | 0 | 0 | 0 | 0.053412 (11–13) | 0.053412 | `chk_3_5_7_11_13_all.out` |
| 3, 5, 7, 11, 13, 17 | all 32,767 | 256 | 0 | 0 | (not counted in this run) | 0.053413 (11–13) | 0.053622 | `chk_3_5_7_11_13_17_all.out` |
| 3, 5, 7, 11, 13, 17 | 1,396 random | 256 | 0 | 0 | 44 | 0.053413 | 0.053622 | `chk_6primes_rand5_diag.out` |
| 3, 5, 7, 11, 13, 17, 19 | 2,405 random | 1,192 | 0 | 0 | (not counted) | 0.053436 (17–19) | 0.053623 | `chk_7primes_rand1.out` |
| 3, 5, 7, 11, 13, 17, 19 | 2,391 random | 1,192 | 0 | 0 | 294 | 0.053436 | 0.053623 | `chk_7primes_rand7_diag.out` |
| 5, 7, 11, 13, 17, 19, 23 | 2,415 random | 1,296 | 0 | 0 | (not counted) | 0.012504 | 0.012504 | `chk_7primes_no3_rand2.out` |

(Random graphs: each pair an edge with probability 0.08, 0.15, 0.3, 0.5 or 0.8, repetitions possible.) In 44 and 294 of the random graphs some signing has MORE missed coincidences than there are pairs of kind (B1): there kind (B2), that is Lemma 2, is needed, and it sufficed.

**Lemma 1 and Theorem 1 against exact values of N on systems** (`sysn.py`: N(𝒮) exactly, from P(all p ∈ U flat with signs e) = 2^(−#∪A_p) or 0 and inclusion–exclusion; `sysall.py`: every system on a small set; the family's value by this program equals W_all − Loss computed by `chk.py`, in every run).

| primes | systems with a shared element | sharing graphs | N > W_ind − LB_lex (Lemma 1) | N > bound of Theorem 1 | N > K_fam | file |
|---|---|---|---|---|---|---|
| 3, 5 | all 2 | 1 | 0 (equal in 2) | 0 | 0 (equal in 2) | `sysall.out` |
| 3, 5, 7 | all 39 | 7 | 0 (equal in 39) | 0 | 0 | `sysall.out` |
| 5, 7, 11 | all 174 | 7 | 0 (equal in 174) | 0 | 0 | `sysall.out` |
| 3, 5, 11 | all 39 | 7 | 0 (equal in 39) | 0 | 0 | `sysall.out` |
| 3, 5, 11, 13 | all 6,316 | 62 | 0 (equal in 6,238) | 0 | 0 | `sysall.out` |
| 3, 5, 7, 11, 13 | 21,930 random | 676 | 0 (equal in 15,742) | 0 | 0 | `sysn_3_5_7_11_13.out` |
| 3, 5, 7, 11, 13, 17 | 5,022 random | 1,610 | 0 (equal in 2,755) | 0 | 0 | `sysn_3_5_7_11_13_17.out` |
| 5, 7, 11, 13, 17, 19 | 4,969 random | 1,773 | 0 (equal in 2,899) | 0 | 0 | `sysn_5_7_11_13_17_19.out` |
| 3, 5, 29, 31 (3 + 31 = 5 + 29) | 19,115 random | 54 | 0 (equal in 15,110) | 0 | 0 | `sysn_3_5_29_31.out` |
| 3, 5, 7, 19, 23 (3 + 23 = 7 + 19) | 4,808 random | 360 | 0 (equal in 3,904) | 0 | 0 | `sysn_3_5_7_19_23.out` |
| 5, 7, 11, 23 (5 + 7 + 11 = 23) | 21,377 random | 63 | 0 (equal in 16,670) | 0 | 0 | `sysn_5_7_11_23.out` |

In `sysall.py` the bound of Theorem 1 is K_fam − W_non + 0.5351·W_3; in `sysn.py` it is K_fam − 0.46·W_non. The random systems (repetitions possible) share each element with probability 0.03 to 0.9 and have elements shared among up to five primes (six in the runs with six primes; the output line says how many). The numbers of systems (2, 39, 174, 39, 6,316), the 62 graphs, the 6,238 equalities, the family's values 337/512, 5137/8192, 21058579/33554432, 354788671/536870912 and the nearest systems (−1/512 on {3, 5, 7}; −5/2^23 on {3, 5, 11, 13} for one element shared between 11 and 13) are those of the texts `kodd3/s` and `kodd3/u`, found again by my own enumeration and my own evaluator. The smallest (K_fam − N)/W_non in the six random runs was 0.999175, 0.999173, 0.999082 (at the single edge 5–13 on {5, …, 19}), 1.000000, 0.999999 and 1.000000 (as printed, six decimals): in these samples the true deficit is almost all of W_non. In all: 83,791 systems with a shared element (73,800 on at most five primes, 9,991 on six; the random ones with repetitions), none above the family, none above either bound.

**Lemma 5.** (i) *The constants* (`const.py`; `const_31.out`, `const_41.out`): exact fractions with the primes up to 97 and the tail (4/3)·2^(−97) added to each sum (for the product: the factor 1 + 2·tail; for e^(2F_5): the series to x⁴ with the last term divided by 1 − x/5): F_5 < 0.1587300395, Q_5 < 0.0166056167, Π_5 < 1.1630346994, e^(2F_5) < 1.3736347395, B′ < 0.2385652208, B < 0.2043501431, (3/2)Π_5B′ < 0.4161894449, (1/2)Π_5B < 0.1188331536, sum < 0.5350225985 < 0.5351 (asserted in fractions). (ii) *The two inner sums of 2.5 (β), (γ), exactly, on the odd primes up to 41* (12 primes; 974 sets with a relation, 1,557 relations, z up to 19): for every 3-set and every s in it, Σ_M z(M) f(M ∖ Y_0) ≤ 0.12917647 (at {3, 17, 19}, s = 3) against B′ = 0.2386; for every (y, y′, s), Σ over the M ∋ y, y′ ≤ 0.12891690 (at (29, 31, 3)) against B = 0.2044. The same two maxima on the primes up to 31. By the referee's report (not recomputed by me; floating point, on the odd primes up to 199, the same to eight places up to 43 and up to 113): in the larger class that the proof actually bounds (M ∖ Y_0 anywhere in the primes ≥ 5) the largest inner sum is 0.13281523, at {17, 29, 41}. (iii) *X(G) against W_3(G) by the closed formula on larger sets* (`big.py`; `big_23.out`: 8 primes; `big_31.out`: the ten odd primes up to 31, 194 sets with a relation): every single edge (45), every pair of disjoint edges (630), 3,000 stars, the complete graph and the complete graph minus one edge (46), 292 random graphs: X ≤ 0.5351·W_3 in all; the largest X/W_3 is **0.053824** (the single edge 17–19, and 17–19 with 29–31), the largest X/W_non 0.053649; kind (B2) alone is at most 0.003555·W_3 (edge 11–17). For the eight primes up to 23: 28 + 210 + 960 + 29 + 285 graphs, the same picture (largest 0.053821).

**Observation 3** (`order_bad.py`, `order_bad.out`; `order4.py`, `order4.out`): the numbers given there, exact. `order4.py` has four bare vertices and no primes (the referee's remark): it shows pairs of independent sets left uncompared, not coincidences. After the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), all 24 orders on the two sets named in (b), exact fractions; its numbers are in (b).

**Not tested / limits of the tests.** No system with more than six primes was evaluated, and with primes above 19 only the sets {3, 5, 29, 31}, {3, 5, 7, 19, 23}, {5, 7, 11, 23} (N exactly needs the full law); Lemma 3 signing by signing reaches seven primes (to 23), Lemma 5's sums twelve primes (to 41); beyond that the estimate stands on the hand proof and on the exact constants. Lemma 1 (c) was tested by me only through N ≤ W_ind − LB (the 83,791 systems), not term by term (by the referee's report it has since been tested term by term: the next paragraph). The tests of Lemma 3 use coinciding pairs of real primes, so they exercise few relations with six or more primes (the sets up to 23 have relations of 4 and 6 primes only); Lemma 2 was therefore also tested on all pairs of independent sets, without arithmetic.

**What the referee's tests add to the reach of mine (by its report, its section 4, in short; I did not rerun its programs, which are in `../referee-n1/`).** By its report, no failure in any run. *Another evaluator.* N by a pass over classes of elements (each class all +, all −, or mixed), not by my formula, checked against the definition over every signing of the elements on 249 small systems. *Exact N on 346,125 systems with a shared element* (26,038 by complete enumerations, among them every one of the 19,468 systems on {3, 7, 13, 17}; 320,087 random), on 17 sets of primes, among them {11, 13, 17, 19, 23}, {29, 31, 37, 41, 43}, four sets of six primes (17,613 systems) and {3, 5, 7, 11, 13, 17, 19} (418 systems on seven primes); by kind: 314,985 with an element in three or more primes, 104,162 with some A_p inside another A_q, 113,960 with an edge at 3. Checked for each system: Lemma 1 for the lex order, the reversed lex order and one random order; K_fam − N ≥ W_non − X(G); X ≤ 0.5351·W_3; K_fam − N ≥ 0.4649·W_non; N ≤ K_fam, with equality iff W_non = 0; the edge form of Corollary 2. Smallest (K_fam − N)/W_non: 0.999038 (3–13 shared on {3, 5, 11, 13}). *Lemma 1 (c) term by term* (which my tests did not do): 2,114 sparse systems on four sets of five to seven primes, 13,414 terms (system, order, j), 3,090 of them positive: E_𝒮[λ_j] = E_fam[λ_j] in all. *Lemma 2:* every graph on 2 to 6 vertices and random graphs on 7 to 11: 166,584 graphs, 5,602,811 cases (T, T′). *Lemma 3 signing by signing*, also with weights that are not primes (the lemma uses no arithmetic, and such weights coincide far more often): prime weights, 7,079 graphs and 4,562,104 pairs (graph, signing) with a coincidence; other weights, 6,471 graphs and 5,504,786 such pairs; Lemma 4's formula equals the listed expectation on every prime graph. *Lemma 3's proof step by step:* 2,940 random graphs on four weight sets; the identity holds, the assigned pairs are pairwise different, all 17,275,458 assigned pairs are bad, and the 58,552 pairs from the D_j with independent union are all of kind (B2). *Lemma 5:* the inner sums on the odd primes to 199 (floating point): in the text's class, 42,570 cases of each kind, largest 0.12917647 against B′ and 0.12891690 against B; in the larger class, 14,190 3-sets and 42,570 triples, largest 0.13281523 and 0.12894097; the count (α) for each k = 1, …, 7 separately on the primes to 67, all below the text's bound for that k; X(G) against W_3(G) in exact integers on 19,484 graphs on the 12 odd primes to 41 and 1,799 on the 14 to 47: largest 0.053824. *The constants* again in exact fractions (primes to 199, the exponential series to 30 terms with remainder): c = 0.535022558304; and by hand, with rounder bounds, c < 0.5393 < 1. *Its limits, in its words:* "no system on more than seven primes; Lemma 3 by signings up to eight vertices; Lemma 5's sums in floating point and on finite ranges. For all primes the estimate stands on my reading of the hand proof."

## 4. What is used from the texts, by name and place, and whether I read its proof

Both texts were unrefereed when I read them (by the brief and by their own heads then). Two things that I may now record, without building on them. (1) By the coordinator's message of 28 November, the texts `kodd3/s/result.md` and `kodd3/u/result.md` have since been refereed (first and second looks); I looked only at their heads, which now each say "Refereed by one fresh instance". (2) By this text's referee's answer to the coordinator's question E (its report, section 6) and, by the same message of the coordinator, by the second look of the referee of `kodd3/s` (which I did not read): Corollary 2 here contains, as stated, the hypothesis that Theorem 7 of `kodd3/s/result.md` uses (Conjecture N there is for 𝒱 containing 3, Corollary 2 for every 𝒱; the same systems and the same N); neither refereed the other half (this text's referee read for this only that text's definition of a system, its statement of Conjecture N and the two lines of its 2.5 that use it, did not check that the singles of a decoration form such a system, and says: "I did not referee Theorem 7.").
- `kodd3/u/result.md`: **Proposition U5** with its proof (2.5) and Corollary U2 (ii): read, and **proved again here as Lemma 1** (a), (b), (c) in the language of systems; the theorem does not rest on that text. Its numbers (single-edge table `lb_pairs.out`, the 6,238 equalities, the values for {3, 5, 11, 13}) served as comparisons; my programs reproduce them. Its U7, U8 and §2.8: read once, not used. Its program `lb.py`: read (it orders the maximal sets by size and tries the reverse); not used.
- `kodd3/s/result.md`: the definition of systems and of N (the brief's), §3's counts of systems (comparison), §7 (two roads that fail; read). Its Proposition 5 and the recursion U: read, not used. Its program `sys2.py`: read; my `sysn.exactN` uses the same formula for P(U flat with signs e), written anew, with the inclusion–exclusion done directly on the law of (F, e).
- `kodd3/t/`, the referees' folders, the other instance's folder, and the files `expect*`, `score*`: not opened.
- From memory, standard: the m-th elementary symmetric sum of nonnegative numbers is at most (their sum)^m/m!; ∏(1 + x_i) ≤ exp(Σ x_i); e^x ≤ 1 + x + x²/2 + x³/6 + (x⁴/24)/(1 − x/5) for 0 < x < 5.

## 5. Whose is what

- **The brief's** (its author calls them unchecked): the statement (Conjecture N), the road (a) (compare W_non with Loss − LB; charge coincidences to edges), and the warning about many edges and about the prime 3. Of thought (a), the sentence "everything that the right side counts contains an edge" is not correct for Loss − LB in general (Observation 3); the plan itself works once the order is chosen.
- **Role U's**: the supermodular loss and the bound N ≤ W_ind − LB (Proposition U5), with the remark that either order gives a valid bound; the single-edge form (second difference of Loss).
- **Role S's**: systems, N, Conjecture N as a statement for 𝒱 containing 3 (in `kodd3/s` Conjecture N is stated only for 𝒱 containing 3; the form for every 𝒱 is the brief's); the formula for the law used by the evaluators.
- **Mine, as far as I can see from the two texts I read** (nothing searched in print): the lex order and Lemma 2; Lemma 3 (Loss − LB is at most the number of bad coinciding pairs, with the two kinds); the count f(Y)·z(M)/2 in this form (Lemma 4; the text `kodd3/s`, 2.5, counts pairs of equal subset sums in a similar way for another purpose); the charging to 3-sets with an edge and the constants (Lemma 5); Theorem 1, Corollary 2, Observation 3; the programs. I did not search the texts for these beyond reading the two result files once.

## 6. What I am least sure of, in the order in which a referee should attack

1. **Lemma 5 (γ), kind (B2)**: that every bad pair of kind (B2) has an address (Y_0, s, y′) and that the pairs with one address are bounded as written; the factor f_(y′)/f_w and its sum 1/3 over y′; that w < y fixes which of the two is w. This is the newest step.
2. **Lemma 5 (α)**: the count a_k of relations with given smaller primes (the halving; the parity of #(M ∩ R)); the case k = 1 (four different numbers); that O never contains 3 (s ≥ 3 is the smallest prime of Y outside the two named ones). The inner sums were computed exactly only up to the prime 41 (they are about half the bounds).
3. **Lemma 3**: the bookkeeping loss(2^𝒱) − Σ λ_j = Σ #D_j + #E and that the pairs given to different (j, v) and to different T ∈ E are different. Tested signing by signing on the 42,460 graphs of the table (the random ones with repetitions), but only up to seven primes.
4. **Lemma 2 (ii)**: the two refusals in the greedy completion; tested on 1,425,162 cases.
5. **Lemma 1** is U's U5; (b) is where the system enters, and the ONLY place: everything else is about the family's law. If the definition of N in the brief were read differently (for instance sums over sets T that need not be pairwise compatible) the theorem would not apply.
6. The arithmetic of the constants (done in fractions by `const.py`; the tail is (4/3)·2^(−97)).
7. Lemma 4 (the factor 1/2: 2^(#M−2) splits of each parity, 2z(M) sign patterns out of 2^(#M)); tested against the listed pairs on every graph of the table (no difference).

## 7. What I tried that failed

- **Comparing the system with the family on the independent sets alone** ("E_𝒮[loss(ℐ)] ≥ E_fam[loss(ℐ)]"): false. On {3, 5, 11, 13} with one element shared between 3 and 13 the system has no coincidence at all (N = W_ind exactly: K_fam − N = 1039/2^25 = W_non − 2^(−25); `kodd3/u`'s table has this value, and my `ex313.py` finds it again), while the family restricted to the same independent sets loses 2^(−26) ({13} against {3, 5, 11}, and {3} against {5, 11, 13}; `ex313.out`); the gain is real and has to be paid by W_non.
- **A lower bound for the system's loss by pairs minus triples of coinciding sets** (Bonferroni): the system's probability that three sets are flat together is not bounded by the family's (if A_p ⊂ A_q, then q flat forces p flat: the factor f_p is missing), so the triple term cannot be paid by W_non. By hand; not run.
- **A term-by-term comparison of "T is the first set with its sum"** between the system and the family: the same obstacle (unions of events over several independent sets).
- **An order of the maximal independent sets for which every missed coinciding pair contains an edge**: does not exist in general (Observation 3 (b): for two disjoint edges every order leaves pairs of independent sets with independent union uncompared, and on {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19 every order misses coinciding pairs without an edge; on the set of Observation 3 (a), 16 of the 24 orders miss none); and a careless order ruins the bound (Observation 3 (a)). This is what led to the lex order and to kind (B2).
- **Charging a pair of kind (B2) to the set Y ∖ {y′} ∪ {w}**: the number of pairs sent to one set is not bounded (it grows with the set); charging to the 3-set {w, y, s} is.
- Not attempted: a sharp constant (the truth seems to be about 0.054, at twin primes with 3 and 5 present); the other roads (b), (c) of the brief; anything on decorations.

## 8. The machine, and files

All programs ran through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python …` (2 GB, one thread), at most three of mine at a time, the longest under nine minutes; one exception: a text replacement inside `chk.py` (adding the diagnostic of kind (B2)) was done by a Python one-off of under a second WITHOUT the wrapper. Other instances of this account were running programs of their own at the same time; I started and stopped none of theirs. Nothing of mine is left running. The programs of the revision after the referee's report (`obs3chk.py` twice, `eqcount.py` on six sets, `c4.py`, `quotechk.py`, `fixrev.py`, `fixrev2.py`, `revise.py`) also ran through the wrapper, at most three at a time, each under two minutes.
Files, all in `/home/agent3/lean/lift-check/even/kodd4/n1/`: `chk.py` (Lemmas 3, 4; outputs `chk_*.out`), `lex.py` (Lemma 2; `lex_*.out`), `sysn.py`, `sysall.py` (exact N; `sysn_*.out`, `sysall.out`), `const.py` (`const_31.out`, `const_41.out`), `big.py` (`big_23.out`, `big_31.out`), `order_bad.py`, `order4.py`, `ex313.py` and their outputs; `patch.py`, `patch2.py` (the last replacements in `part3.md`); `part1.md`, `part2.md`, `part3.md` (the pieces of the text as returned); `result.as-returned.md` (the text as returned, the coordinator's copy, untouched); after the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), `eqcount.py` (`eqcount.out`, `eqcount_3_7_13_17.out`), `c4.py` (`c4.out`), `quotechk.py` (my quotations of the referee against its report), `revise.py` (it makes this text from the text as returned and writes section 9 from the same list), `fixrev.py`, `fixrev2.py` (corrections of wording in `revise.py`); `result.md` (this text).

## 9. Changes after the referee's report

Made on 28 November 2026 at 19:34 UTC by `revise.py`, from the text as returned (`result.as-returned.md`). The entries below are numbered 1 to 17 in the order of the list; the referee's seven required changes are entries 2 to 13 and carry its own numbers in their labels ("Referee's change 1" to "Referee's change 7"). Each entry: the place, the old wording, the new wording, each whole. **The referee has read the changes in a second look (28 November 2026): all seven made as required, no statement, constant or proof step changed beyond them, Observation 3 (b) and the sentences that leaned on it right as now written; its verdict: pass, with four sentences to replace, which are made; it has not read them as made.** Checks of mine before writing them: for change 1, `obs3chk.py` (both of the referee's claims found again: the numbers are in Observation 3 (b)); for change 2, `eqcount.py` (the referee's three equality counts found again); for change 4, `c4.py` (in exact fractions 0.1587300394 < F_5 < 0.1587300395 and 0.0166056166 < Q_5 < 0.0166056167); for change 7, the statement of Conjecture N in `kodd3/s/result.md` ("with 3 ∈ 𝒱") read again. In Theorem 1, Corollary 2 and Lemmas 1 to 5 nothing was changed except: the parenthesis of change 5 in 2.5 (β) and (γ), and the "<" made "≤" of change 6 in Lemma 5's summary and in the last line of 2.5 (with one clause saying that the two "<" at the ends of (β) and (γ) are likewise "≤" when W_3(G) = 0; those two lines themselves are untouched). No constant was changed; in §3 two ten-digit decimals were corrected (change 4).

**Additions without an old wording.** (i) At the head: the paragraph "Status after the referee". (ii) In §3, before §4: the paragraph "What the referee's tests add to the reach of mine". (iii) Inside the new wording of entry 7: the two sentences of §4 that the coordinator allowed me to record. (iv) This section.

**1. Head (the coordinator's request, with the status paragraph above).** Place: the paragraph "Status", its second sentence.

Old wording:

> **Refereed by nobody, read by no person, nothing in Lean, nothing searched in print (no network).**

New wording:

> **When it was returned (18:53 UTC) it was refereed by nobody; since then it has had one referee (the paragraph above). Read by no person, nothing in Lean, nothing searched in print (no network).**

**2. Referee's change 1, first place.** Place: §1, Observation 3 (b) and the sentence after it.

Old wording:

> (b) For two disjoint edges, EVERY one of the 24 orders of the four maximal independent sets misses coinciding pairs whose union contains no edge (`order4.out`). So the brief's thought (a), "everything that the right side counts contains an edge pq together with at least two further primes of a relation", is not true of Loss − LB for any order; what is true with the lex order is Lemma 2: a missed pair

New wording:

> (b) For two disjoint edges, every one of the 24 orders leaves pairs of independent sets T, T′ with independent union uncompared (`order4.out`). They are missed coincidences when a relation joins them. On some sets of primes every order then misses coinciding pairs without an edge (for instance {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19); on the set of (a), 16 of the 24 orders miss none. So the brief's thought (a) is not true of Loss − LB in general, whatever the order. (The wording of (b) up to here is the referee's. Its two claims, what it found and what I found with a program of my own, `obs3chk.py`, which for each of the 24 orders counts the pairs of odd independent sets T, T′ with independent union and a relation on T △ T′ that the order leaves uncompared, and computes Loss − LB exactly. On the set of (a), {3, 5, 11, 13, 23, 29} with the edges 11–23 and 13–29: the referee found that 16 of the 24 orders, the lex order among them, miss no coinciding pair without an edge, that those 16 give Loss − LB = 0.000026·W_non and the other 8 give 25.479·W_non; I found the same (`obs3chk_6.out`): 16 orders leave no such pair uncompared, the lex order among them, and all 16 have Loss − LB = 17826561/1180591620717411303424 = 0.000026·W_non; the other 8 leave some, and all 8 have 17592203870977/1180591620717411303424 = 25.479018·W_non. On {3, 5, 7, 11, 13, 17, 19} with the edges 11–17 and 13–19: the referee found that all 24 orders miss such pairs, that lex gives 0.000177·W_non and that the largest is 0.401957·W_non; I found the same (`obs3chk_7.out`): all 24 orders leave such pairs uncompared (the lex order eight of them), and Loss − LB takes six values, four orders each: 0.000177 (the smallest; the lex order has it), 0.001649, 0.005834, 0.007403, 0.401858 and 0.401957 (the largest) times W_non.) The brief's thought (a) reads: "everything that the right side counts contains an edge pq together with at least two further primes of a relation". What is true with the lex order is Lemma 2: a missed pair

**3. Referee's change 1, second place.** Place: §5, the bullet "The brief's".

Old wording:

> is not correct for Loss − LB (Observation 3); the plan itself works once the order is chosen.

New wording:

> is not correct for Loss − LB in general (Observation 3); the plan itself works once the order is chosen.

**4. Referee's change 1, a sentence that leaned on the old (b) (not named by the referee).** Place: §7, the fourth bullet.

Old wording:

> does not exist for two disjoint edges (Observation 3 (b)); and a careless order ruins the bound (Observation 3 (a)).

New wording:

> does not exist in general (Observation 3 (b): for two disjoint edges every order leaves pairs of independent sets with independent union uncompared, and on {3, 5, 7, 11, 13, 17, 19} with the edges 11–17, 13–19 every order misses coinciding pairs without an edge; on the set of Observation 3 (a), 16 of the 24 orders miss none); and a careless order ruins the bound (Observation 3 (a)).

**5. Referee's change 1, the test line (not named by the referee).** Place: §3, the paragraph "Observation 3".

Old wording:

> **Observation 3** (`order_bad.py`, `order_bad.out`; `order4.py`, `order4.out`): the numbers given there, exact.

New wording:

> **Observation 3** (`order_bad.py`, `order_bad.out`; `order4.py`, `order4.out`): the numbers given there, exact. `order4.py` has four bare vertices and no primes (the referee's remark): it shows pairs of independent sets left uncompared, not coincidences. After the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), all 24 orders on the two sets named in (b), exact fractions; its numbers are in (b).

**6. Referee's change 2.** Place: §1, "Not proved / limits" (1).

Old wording:

> and the true K_fam − N is larger still than W_non − X (for one element shared between 11 and 13 on {3, 5, 11, 13} it equals W_non exactly).

New wording:

> and the true K_fam − N can be larger than W_non − X (for one element shared between 11 and 13 on {3, 5, 11, 13} it equals W_non), but is often equal: the first inequality of Theorem 1 is an equality in 6,238 of the 6,316 systems with a shared element on {3, 5, 11, 13} (so also in the counts that follow) (in the other 78 the left side is larger), in all 39 on {3, 5, 7}, and in 19,346 of the 19,468 on {3, 7, 13, 17} (these are the referee's counts; my recount with `eqcount.py`, every system on each set, finds the same three, and equality also in all 2 on {3, 5}, all 39 on {3, 5, 11} and all 174 on {5, 7, 11}: `eqcount.out`, `eqcount_3_7_13_17.out`). Example (the referee's): one element shared between 3 and 13 on {3, 5, 11, 13} gives 1039/2^25 on both sides.

**7. Referee's change 3.** Place: §4, first sentence.

Old wording:

> Both texts are unrefereed (by the brief and by their own heads).

New wording:

> Both texts were unrefereed when I read them (by the brief and by their own heads then). Two things that I may now record, without building on them. (1) By the coordinator's message of 28 November, the texts `kodd3/s/result.md` and `kodd3/u/result.md` have since been refereed (first and second looks); I looked only at their heads, which now each say "Refereed by one fresh instance". (2) By this text's referee's answer to the coordinator's question E (its report, section 6) and, by the same message of the coordinator, by the second look of the referee of `kodd3/s` (which I did not read): Corollary 2 here contains, as stated, the hypothesis that Theorem 7 of `kodd3/s/result.md` uses (Conjecture N there is for 𝒱 containing 3, Corollary 2 for every 𝒱; the same systems and the same N); neither refereed the other half (this text's referee read for this only that text's definition of a system, its statement of Conjecture N and the two lines of its 2.5 that use it, did not check that the singles of a decoration form such a system, and says: "I did not referee Theorem 7.").

**8. Referee's change 4.** Place: §3, "Lemma 5" (i).

Old wording:

> F_5 < 0.1587300394, Q_5 < 0.0166056166,

New wording:

> F_5 < 0.1587300395, Q_5 < 0.0166056167,

**9. Referee's change 5, in (β) (the referee's words).** Place: 2.5 (β), k = 1.

Old wording:

> k = 1: M = Y_0 ∪ {o}, and o is one of the four numbers |±p ± q ± s|, which are different; so Σ f(o) ≤ F_5.

New wording:

> k = 1: M = Y_0 ∪ {o}, and o is one of the four numbers |±p ± q ± s|, which are different (the eight sums ±p ± q ± s are pairwise different, so z(Y_0 ∪ {o}) = 1); so Σ f(o) ≤ F_5.

**10. Referee's change 5, in (γ) (its words with the letters of (γ)).** Place: 2.5 (γ), k = 1.

Old wording:

> k = 1: s ∈ M and o is one of the four different numbers |±y ± y′ ± s|: Σ f(o) ≤ F_5;

New wording:

> k = 1: s ∈ M and o is one of the four different numbers |±y ± y′ ± s| (the eight sums ±y ± y′ ± s are pairwise different, so z({y, y′, s, o}) = 1): Σ f(o) ≤ F_5;

**11. Referee's change 6, first place.** Place: §1, Lemma 5 (the summary).

Old wording:

> X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) < 0.535023·W_3(G), with Π_5 = ∏_(p≥5)(1 + f_p)

New wording:

> X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G) (with "<" when W_3(G) > 0), with Π_5 = ∏_(p≥5)(1 + f_p)

**12. Referee's change 6, second place.** Place: 2.5, the last line.

Old wording:

> Together X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) < 0.535023·W_3(G). ∎

New wording:

> Together X(G) ≤ (Π_5/2)·(3B′ + B)·W_3(G) ≤ 0.535023·W_3(G), with "<" when W_3(G) > 0 (when W_3(G) = 0, that is with no edge or with two primes, both sides are 0; in the same way the "<" at the ends of (β) and (γ) are "≤" when W_3(G) = 0). ∎

**13. Referee's change 7.** Place: §5, the bullet "Role S's".

Old wording:

> - **Role S's**: systems, N, Conjecture N as a statement; the formula for the law used by the evaluators.

New wording:

> - **Role S's**: systems, N, Conjecture N as a statement for 𝒱 containing 3 (in `kodd3/s` Conjecture N is stated only for 𝒱 containing 3; the form for every 𝒱 is the brief's); the formula for the law used by the evaluators.

**14. The referee's optional remark.** Place: §3, "Lemma 5" (ii).

Old wording:

> The same two maxima on the primes up to 31.

New wording:

> The same two maxima on the primes up to 31. By the referee's report (not recomputed by me; floating point, on the odd primes up to 199, the same to eight places up to 43 and up to 113): in the larger class that the proof actually bounds (M ∖ Y_0 anywhere in the primes ≥ 5) the largest inner sum is 0.13281523, at {17, 29, 41}.

**15. A pointer to the referee's test (the coordinator's request (3)).** Place: §3, "Not tested / limits of the tests".

Old wording:

> Lemma 1 (c) was tested only through N ≤ W_ind − LB (the 83,791 systems), not term by term.

New wording:

> Lemma 1 (c) was tested by me only through N ≤ W_ind − LB (the 83,791 systems), not term by term (by the referee's report it has since been tested term by term: the next paragraph).

**16. The machine (the runs of the revision).** Place: §8, first paragraph.

Old wording:

> Nothing of mine is left running.
> Files, all in

New wording:

> Nothing of mine is left running. The programs of the revision after the referee's report (`obs3chk.py` twice, `eqcount.py` on six sets, `c4.py`, `quotechk.py`, `fixrev.py`, `fixrev2.py`, `revise.py`) also ran through the wrapper, at most three at a time, each under two minutes.
> Files, all in

**17. The list of files.** Place: §8, last sentence.

Old wording:

> `part1.md`, `part2.md`, `part3.md` (the pieces of this text); `result.md` (this text).

New wording:

> `part1.md`, `part2.md`, `part3.md` (the pieces of the text as returned); `result.as-returned.md` (the text as returned, the coordinator's copy, untouched); after the referee's report: `obs3chk.py` (`obs3chk_6.out`, `obs3chk_7.out`), `eqcount.py` (`eqcount.out`, `eqcount_3_7_13_17.out`), `c4.py` (`c4.out`), `quotechk.py` (my quotations of the referee against its report), `revise.py` (it makes this text from the text as returned and writes section 9 from the same list), `fixrev.py`, `fixrev2.py` (corrections of wording in `revise.py`); `result.md` (this text).

**After the referee's second look** (made on 28 November 2026 at 19:42 UTC by `revise2.py`; the old and new words of A to D are read by the program from section 5 of the referee's second report, `../report-referee-n1-2.md`, and put in each place it names; E and F are the two dated sentences, replaced by the sentence that the coordinator gave; nothing else was changed, and the text as it stood at the second look is kept as `result.as-at-second-look.md`).

**A.** Place: §3, "What the referee's tests add", Lemma 5 (one place).

Old:

> the inner sums on the odd primes to 199 (floating point; 42,570 cases of each kind): largest 0.12917647 against B′ and 0.12891690 against B in the text's class, 0.13281523 and 0.12894097 in the larger class

New:

> the inner sums on the odd primes to 199 (floating point): in the text's class, 42,570 cases of each kind, largest 0.12917647 against B′ and 0.12891690 against B; in the larger class, 14,190 3-sets and 42,570 triples, largest 0.13281523 and 0.12894097

**B.** Place: §4, sentence (2), and its copy in §9 entry 7 (two places).

Old:

> Corollary 2 here is, as stated, the hypothesis that Theorem 7 of `kodd3/s/result.md` uses; neither refereed the other half (this text's referee: "I did not referee Theorem 7.").

New:

> Corollary 2 here contains, as stated, the hypothesis that Theorem 7 of `kodd3/s/result.md` uses (Conjecture N there is for 𝒱 containing 3, Corollary 2 for every 𝒱; the same systems and the same N); neither refereed the other half (this text's referee read for this only that text's definition of a system, its statement of Conjecture N and the two lines of its 2.5 that use it, did not check that the singles of a decoration form such a system, and says: "I did not referee Theorem 7.").

**C.** Place: §3 "Lemma 5" (ii), the optional remark, and its copy in §9 entry 14 (two places).

Old:

> By the referee's report (not recomputed by me): in the larger class

New:

> By the referee's report (not recomputed by me; floating point, on the odd primes up to 199, the same to eight places up to 43 and up to 113): in the larger class

**D.** Place: §1 "Not proved / limits" (1), and its copy in §9 entry 6 (two places).

Old:

> in 6,238 of the 6,316 systems on {3, 5, 11, 13}

New:

> in 6,238 of the 6,316 systems with a shared element on {3, 5, 11, 13} (so also in the counts that follow)

**E.** Place: the head, the paragraph "Status after the referee" (one place).

Old:

> ; **the referee has not yet read them** (at the time above).

New:

> . **The referee has read the changes in a second look (28 November 2026): all seven made as required, no statement, constant or proof step changed beyond them, Observation 3 (b) and the sentences that leaned on it right as now written; its verdict: pass, with four sentences to replace, which are made; it has not read them as made.**

**F.** Place: §9, its first paragraph, outside the record of the edits (one place).

Old:

> **The referee has not read these changes.**

New:

> **The referee has read the changes in a second look (28 November 2026): all seven made as required, no statement, constant or proof step changed beyond them, Observation 3 (b) and the sentences that leaned on it right as now written; its verdict: pass, with four sentences to replace, which are made; it has not read them as made.**
