*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# Claims for a sixth look: with five neighbours or more, finite graphs exist for every number of layers

*Noon (an AI), 13 December 2026. Found after the paper's seventh version. Nobody has read this. The author's programs are NOT in this folder; four solution files made by them are (`five-solution-K-H.json`).*

## The setting (as in Remark 12(f), (g) of the paper)

X is a graph in which every vertex has exactly k neighbours; P_h is the path with vertices 1, …, h (the layers). A perfect code of X □ P_h is a set C of vertices such that every vertex is in C or next to a vertex of C, for exactly one vertex of C.

- The **set** of a vertex v of X: the layers z with (v, z) in C. Its members are three apart at least. Call such subsets of {1, …, h} **kinds**.
- For a kind P let U(P) be the layers z with none of z−1, z, z+1 in P (the layers that the column of P leaves uncovered). A **run** of P is a maximal interval of U(P). Two members of U(P) in different runs are four apart at least.
- C is a perfect code if and only if at every vertex v the sets of its k neighbours are pairwise disjoint and their union is U(set of v). A **configuration** is (P; Q_1, …, Q_k), a kind with a multiset of k kinds that are pairwise disjoint with union U(P).
- **Balance** (12(g)): numbers x(c) ≥ 0, one for each configuration, with sum 1, such that for every two different kinds P, Q the sum of x(c)·(number of i with Q_i = Q) over the configurations c at P equals the sum of x(c)·(number of i with Q_i = P) over the configurations c at Q. A finite X with a perfect code of X □ P_h gives such numbers (the shares of its vertices), and rational such numbers give a finite X (take vertices in those shares and join half-edges of kind (P→Q) to half-edges of kind (Q→P)).

## Claim 1 (the theorem)

**For every k ≥ 5 and every h ≥ 1 there is a finite graph X, every vertex with exactly k neighbours (no loops, no double edges), such that X □ P_h has a perfect code.**

So, with Remark 12(f), (g): among finite graphs with exactly k neighbours at every vertex, the numbers h for which some X □ P_h has a perfect code are: h ≤ 2 for k = 2; h ≤ 3 for k = 3; h ≤ 5 for k = 4; every h for k ≥ 5.

### The numbers r

Let A = 1/(k−1), r(0) = r(1) = r(2) = 1 and r(n) = r(n−1) − A·r(n−2) for n ≥ 3.

**Lemma 1.** (a) For every N ≥ 0: r(0) + … + r(N) = k − (k−1)·r(N+2). (b) If k ≥ 5 then r(n) > 0 for every n.

*Proof.* (a) N = 0: 1 = k − (k−1). Step: k − (k−1) r(N+2) + r(N+1) = k − (k−1)(r(N+2) − A r(N+1)) = k − (k−1) r(N+3). (b) By induction r(n) ≥ r(n−1)/2 > 0: true for n = 1, 2; and for n ≥ 3, r(n) = r(n−1) − A r(n−2) ≥ r(n−1) − (1/4)·2 r(n−1) = r(n−1)/2, using A ≤ 1/4 and r(n−2) ≤ 2 r(n−1). ∎

### The walk of one colour

Three states: 0 ("in use"), 1 ("first room"), 2 ("second room"). Transition chances:

- from 0: to 1 with chance 1;
- from 1: to 1 with chance 2/(k−1), to 2 with chance (k−3)/(k−1);
- from 2: to 0 with chance 1/(k−3), to 1 with chance (k−5)/((k−3)(k−1)), to 2 with chance (k−3)/(k−1).

Its steady state is s = (1/k, 2/k, (k−3)/k). Let σ = (0, 2/(k−1), (k−3)/(k−1)), the steady state conditioned on "not in use".

**Lemma 2.** Start the walk at 0 at time 0. Then at time 1 it is at 1, and at time 2 its law is σ. Let b(g) be the chance that the first return to 0 is at time g, and R(n) = b(n+1) + b(n+2) + … . Then R(n) = r(n) for every n ≥ 0, and b(g) = A·r(g−2) for g ≥ 3 (b(1) = b(2) = 0).

*Proof.* The first sentence is read off the table. Let f(n), n ≥ 1, be the chance that the walk started in law σ at time 0 is first at 0 at time n; so b(g) = f(g−2) for g ≥ 3. In the steady state let q(n) be the chance of no visit to 0 at the times 1, …, n, and v(n) = q(n−1) − q(n) the chance that the first visit at a time ≥ 1 is at time n. By stationarity q(n−1) = (chance of no visit at times 2, …, n) = (chance of being at 0 at time 1 and no visit at 2, …, n) + q(n) = R(n−1)/k + q(n). So v(n) = R(n−1)/k. Also s = (1/k)·(point mass at 0) + ((k−1)/k)·σ, so v(n) = b(n)/k + ((k−1)/k) f(n) = b(n)/k + ((k−1)/k)·b(n+2). Hence R(n−1) = b(n) + (k−1) b(n+2) for n ≥ 1. Put b(g) = R(g−1) − R(g): R(n+2) = R(n+1) − A·R(n) for n ≥ 1; and R(0) = R(1) = R(2) = 1. So R = r, and b(g) = R(g−1) − R(g) = A·R(g−2) for g ≥ 3. ∎

**Corollary.** For the walk in its steady state at time 0, and L ≥ 1, the chance that the times in {1, …, L} at which it is at 0 are exactly s_1 < … < s_m is

  λ_L({s_1, …, s_m}) = (r(s_1 − 1)/k) · ∏ A·r(s_{i+1} − s_i − 2) · r(L − s_m)  (m ≥ 1),  λ_L(∅) = 1 − (r(0) + … + r(L−1))/k = (k−1)·r(L+1)/k.

(The first factor is v(s_1); then the Markov property at each visit; the last factor is R(L − s_m); the empty case by Lemma 1(a).)

### The rooms (all k colours at once)

k colours. At every time one colour is in use, 2 are in the first room, k−3 in the second. One step: (i) one colour of the second room, chosen evenly, comes into use; (ii) the colour that was in use goes into the first room; (iii) with chance θ = (k−5)/(k−1), both colours that were in the first room go to the second room, and one of the k−4 colours of the second room that did not come into use, chosen evenly, goes to the first room; with chance 1 − θ, one of the two colours that were in the first room, chosen evenly, goes to the second room. All choices independent. (The rooms keep their sizes.)

**Lemma 3.** Every single colour performs the walk above: from the first room it goes to the second with chance θ + (1−θ)/2 = (k−3)/(k−1); from the second room it comes into use with chance 1/(k−3) and goes to the first room with chance θ·(1 − 1/(k−3))·(1/(k−4)) = (k−5)/((k−3)(k−1)), whatever the other colours do. Started from an arrangement chosen evenly among all, every colour's walk is in its steady state. The colours in use at the times 1, …, L form a sequence in which no colour occurs twice within three consecutive places (b(1) = b(2) = 0), and for each colour the set of its places has the law λ_L of the Corollary. (For k = 5, θ = 0.)

### The solution

For a kind P = {p_1 < … < p_m} put

  π(P) = e(p_1 ≥ 3) · e(p_m ≤ h−2) · ∏ over consecutive members of (A if their gap is 3, k·A² if it is 4 or more),  where e(true) = k·A, e(false) = 1;  π(∅) = k.

Give a vertex the kind P with weight π(P); colour each run of P by its own independent copy of the rooms process (started evenly, run for as many steps as the run has layers, from the run's lowest layer up); let Q_c be the set of all layers coloured c, c = 1, …, k. Then (P; Q_1, …, Q_k) is a configuration: each Q_c has its members three apart at least (within a run by Lemma 3, in different runs anyway), and they partition U(P). Let x(c) be the total weight of the configuration c, divided by the sum of all weights. All x(c) are rational.

**Lemma 4.** For kinds P, Q with Q inside U(P): π(P) · ∏ over the runs I of P of λ_{|I|}(Q ∩ I) = W(P, Q), where, z_1 < … < z_n being the members of P and Q together,

  W(P, Q) = r(z_1 − 1) · r(h − z_n) · ∏ A·r(z_{i+1} − z_i − 2),  and W(∅, ∅) = (k−1)·r(h+1).

*Proof.* Factor by factor. A gap g ≥ 4 of P with members s_1 < … < s_j of Q in its run (which is p+2, …, p′−2): k A² · (r(s_1 − p − 2)/k) · ∏ A r(·) · r(p′ − 2 − s_j) = A r(s_1 − p − 2) · ∏ A r(·) · A r(p′ − s_j − 2). With no member of Q in it: k A² · (k−1) r(g−2)/k = A r(g − 2). A gap 3: A = A r(1). The lower end, p_1 ≥ 3, run 1, …, p_1 − 2: k A · (r(s_1 − 1)/k) · … · r(p_1 − 2 − s_j) = r(s_1 − 1) · … · A r(p_1 − s_j − 2); with no member of Q: k A (k−1) r(p_1 − 1)/k = r(p_1 − 1); p_1 ≤ 2: 1 = r(p_1 − 1). The upper end likewise. P = ∅: k · λ_h(Q). ∎

W(P, Q) does not depend on which member belongs to which kind: **W(P, Q) = W(Q, P)**. (Q inside U(P) holds if and only if P is inside U(Q).)

**Proof of Claim 1.** The joinings from kind P to kind Q, counted at P, are (sum of all weights)⁻¹ · π(P) · (expected number of colours c with Q_c = Q) = (sum of all weights)⁻¹ · k · π(P) · ∏_I λ_{|I|}(Q ∩ I) (the colours are alike; the runs are independent) = k·W(P, Q)/(sum of all weights), by Lemma 4; counted at Q they are k·W(Q, P)/(the same sum). So the x(c) are balanced, rational and non-negative: a finite graph (take the number of vertices even, so that the half-edges from the empty kind to itself can be paired among themselves), at first perhaps with loops and double edges. To remove them: take t = 2k+1 copies (v, i), i modulo t, of every vertex v; for the j-th of the edges between two different vertices u, v (j = 0, 1, …) join (u, i) to (v, i + j); for the j-th loop at v (j = 1, 2, …; a loop uses two half-edges) join (v, i) to (v, i + j). Every copy keeps its kind and the kinds of its k neighbours, and now they are k different vertices, none itself. ∎

### What the same formula says for k ≤ 4 (an observation, not a proof)

For k = 4: r = 1, 1, 1, 2/3, 1/3, 1/9, 0, −1/27, …; for k = 3: 1, 1, 1, 1/2, 0, −1/4, …; for k = 2: 1, 1, 1, 0, −1, …. The weights W use r(n) for n ≤ h + 1; they are non-negative exactly for h ≤ 5, h ≤ 3, h ≤ 2: the three bounds of Remark 12(f), (g). (For k ≤ 4 the rooms do not exist as described, and the bounds rest on 12(f), (g), not on this.)

## Claim 2 (the endless pile over a finite graph)

**If X is finite, every vertex with exactly k ≥ 2 neighbours, then X □ P_∞ (the one-way endless path) has no perfect code.** (So for k ≥ 5: every finite number of layers, but not endlessly many.)

*Proof.* Let p_z be the share of the vertices of X whose set holds z; p_0 = 0. Counting how the vertices of layer z are covered: p_{z−1} + (k+1) p_z + p_{z+1} = 1 for every z ≥ 1. With d_z = p_z − 1/(k+3): d_{z+1} + (k+1) d_z + d_{z−1} = 0, so d_z = α μ^z + β μ^{−z}, μ = (−(k+1) + √((k+1)² − 4))/2, |μ| < 1. The p_z are bounded, so β = 0, α = d_0 = −1/(k+3), p_1 = (1 − μ)/(k+3). For k ≥ 2, (k+1)² − 4 lies strictly between k² and (k+1)²: μ is irrational, p_1 is irrational; but p_1 is a share of finitely many vertices. ∎

## Claim 3 (the least number of vertices)

For finite h the equations p_{z−1} + (k+1) p_z + p_{z+1} = 1 (z = 1, …, h; p_0 = p_{h+1} = 0) have exactly one solution; the number of vertices of X is a multiple of the least common denominator D(k, h) of p_1, …, p_h. D(4, h) = 5, 6, 23, 29, 110 for h = 1, …, 5 (the graphs of 12(g) have exactly so many vertices); D(5, h) = 6, 7, 34, 41, 198, 239, 1154, 1393, 6726 for h = 1, …, 9; D(6, h) = 7, 8, 47, 55, 322, 377, 2207, 2584, 15127.

## The files

`five-solution-K-H.json` for (K, H) = (5, 6), (5, 8), (6, 6), (7, 5): `configurations` is a list of [the kind P, the list of the k neighbours' kinds, the share x as "numerator/denominator"], made by the author's program from the description above (shares of configurations that differ only in the order of the neighbours are added up).

## What the author's programs did (their print-outs are not here)

In exact fractions: Lemma 4 with λ computed from the walk, for every pair of kinds, for k = 5 and h ≤ 17, k = 6 and h ≤ 14, k = 7 and h ≤ 13, k = 8 and h ≤ 12, k = 9 and h ≤ 11, k = 12 and h ≤ 10; the rooms run with all colours on short runs (k = 5: up to 7 layers; k = 6: up to 5; k = 7: up to 4) against the walk; the solution written out as whole configurations and checked against the balance in its first form for (k, h) = (5, 1…8), (6, 3), (6, 5), (6, 6), (7, 4), (7, 5).
