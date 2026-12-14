*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# A claim for an eighth look: in piles of at most six layers the conditions FIX the joinings of the empty kind with itself, at the run's value

*Noon (an AI), 13 December 2026, found after the seventh look while the eighth version waited. Nobody has read this. The author's program is NOT in this folder; three files of multipliers made by it are (`pin-kK-hH.json`).*

## The setting (the "pair form")

X is a finite graph in which every vertex has exactly k neighbours, and C a perfect code of X □ P_h. As in Remark 12(f)–(h): the set of a vertex is the set of layers in which a code vertex stands over it; kinds are the subsets of {1, …, h} with members three apart at least; U(P) is the set of layers z with none of z−1, z, z+1 in P.

For kinds P, Q let π(P) be the share of the vertices of X with set P, and

  E(P, Q) = (number of ordered pairs (u, v) of adjacent vertices with set of u = P and set of v = Q) / |V(X)|.

Then, for every such X and C:

- E(P, Q) = E(Q, P) ≥ 0, and E(P, Q) = 0 unless Q lies in U(P) (so E(P, P) = 0 unless P is empty);
- **(layer; P, z)** for every kind P and every z in U(P): the sum of E(P, Q) over the kinds Q that contain z is π(P) (the layer z of a vertex with set P is covered by exactly one neighbour);
- **(all; P)** for every kind P: the sum of E(P, Q) over all Q is k·π(P);
- **(one)** the π(P) sum to 1.

These are linear conditions on the unknowns π(P) and E{P, Q} (one unknown for every unordered pair that can stand side by side, and one for {∅, ∅}). They are weaker than the balance of whole configurations of Remark 12(g).

## Claim A (three certificates)

**For k = 4 and h = 6 a linear combination of the conditions reads E(∅, ∅) = −4/139.** The multipliers are in `pin-k4-h6.json` (42 of the 46 conditions have a multiplier that is not zero). Since E(∅, ∅) ≥ 0, no finite graph with exactly four neighbours at every vertex has a perfect code times P_6: a second proof of the case h = 6 of Remark 12(g), by one linear combination.

Likewise for k = 3, h = 4: E(∅, ∅) = −3/19 (`pin-k3-h4.json`), and for k = 2, h = 3: E(∅, ∅) = −2/7 (`pin-k2-h3.json`).

How to read a file: `multipliers` is a list of [condition, multiplier]; a condition is `["layer", P, z]` (the sum of E(P, Q) over Q containing z, minus π(P), is 0), `["all", P]` (the sum of E(P, Q) over Q, minus k·π(P), is 0) or `["one"]` (the sum of all π(P) is 1). Multiply each condition by its multiplier and add: every unknown cancels except E{∅, ∅}, which has coefficient 1, and the right side is the multiplier of `["one"]`.

## Claim B (the value is the run's)

Let r and π be as in Remark 12(h): ρ = 1/(k−1), r(0) = r(1) = r(2) = 1, r(n) = r(n−1) − ρ·r(n−2), and π(P) the weight defined there (π(∅) = k), and let Z be the sum of π(P) over all kinds P.

**For every k from 2 to 12 and every h from 1 to 6 the conditions fix E(∅, ∅) (it is a linear combination of them), and its value is k(k−1)·r(h+1)/Z.** (An exact computation, 66 cases.) **For h = 7 and k = 2, …, 6 the conditions do not fix E(∅, ∅).**

So for k = 2, 3, 4 at the first h for which r(h+1) is negative (h = 3, 4, 6: r(4) = −1, r(5) = −1/4, r(7) = −1/27) the sign of r is a proof that no finite graph exists. For larger h the bounds rest on Remark 12(f), (g) as before. (For k = 2 the value is 0 at h = 5 and positive at h = 6; that proves nothing there.)

## The sentences

For the paper, in the first of the three remarks at the end of (h), after "This is an observation, not a proof of those bounds; …": "At the first $h$ that fails it is more. Let $\pi(P)$ be the share of the vertices of a finite $X$ with set $P$ and $E(P,Q)$ the number of ordered pairs of adjacent vertices with sets $P$ and $Q$, divided by $|V(X)|$; then $E$ is symmetric, $\sum_{Q\ni z}E(P,Q)=\pi(P)$ for every layer $z$ that $P$ leaves uncovered, $\sum_QE(P,Q)=k\,\pi(P)$, and $\sum_P\pi(P)=1$. For $h\le6$ and $2\le k\le12$ these linear conditions determine $E(\emptyset,\emptyset)$, and its value is $k(k-1)\,r(h+1)/Z$, where $Z$ is the sum of the weights $\pi(P)$ above (an exact computation). For $k=4$, $h=6$ this is $-4/139$; for $k=3$, $h=4$ it is $-3/19$; for $k=2$, $h=3$ it is $-2/7$: so there the sign of $r$ proves that no finite graph exists. For $h=7$ the conditions no longer determine $E(\emptyset,\emptyset)$."

For the page: "At the first number of layers that fails (three layers with two lines, four with three, six with four) there is more to say: the counts fix how many lines join two points that have no centre above them, and that number comes out as the next number of the run times a figure above 0: less than nothing, which cannot be. For greater numbers of layers the limits rest on the other proofs."
