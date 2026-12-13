*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's fifth report, on the finding that finite graphs must balance, word for word

*The same instance that refereed the paper four times, given a file of five claims (kept beside this as `claims-as-sent-for-the-fifth-look.md`), three certificates and three graphs, and the brief `brief-paper-referee-fifth.md`; it was not given my programs. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-FIFTH
Verdict: all five claims hold; the three certificates pass on my own enumeration in exact arithmetic, the three graphs are right, and my linear programs agree with your table. For k = 5 I have no reason beyond the computation, and above h = 8 that computation is floating-point only.

Read: `claims.md`, the three certificate files and the three graph files in `/home/agent2/crosses-dims-check/P5/`. Programs: four runs, about eleven minutes of computing. One run (nine minutes) I threw away because of a mistake of my own: I had left the empty neighbour sets out of the balance. I redid it; nothing below rests on the discarded run.

## 1. Claim 1: HOLDS (hand)

- The argument is right. Over ordered pairs of adjacent vertices the sum is 0 by antisymmetry and at least |V(X)| by the inequality.
- Nothing is hidden, but three things should be said:
  - A configuration has exactly k neighbour sets, empty ones included, and the empty set may repeat.
  - A term with Q_i = P occurs only for P = ∅.
  - The graph need not be connected.
- The test is exact, not only sufficient. By linear-programming duality, a certificate exists exactly when the balance has no solution. If the balance has a solution, it has a rational one, and a finite graph can be built from it (take enough copies to avoid loops and double edges). You do not say this second half; it is what makes Claim 4 a statement about graphs.

## 2. Claim 2: HOLDS (program, exact fractions)

I enumerated the configurations twice from the setting alone: once by a recursive splitting of the uncovered layers, once by brute force over all multisets of four sets. The two agree.

| Case | Sets | Configurations | Least sum under your certificate |
|---|---|---|---|
| (a) h = 6 | 13 | 26 | 31/25 |
| (b) h = 7 | 19 | 56 | 31/25 |
| (c) lowest 7 layers | 28 | 173 | 31/25 |

- The counts are yours. Every sum is above 1 on every configuration. Each file lists valid sets only, with no pair given twice.
- **Soundness of (c): HOLDS** (hand).
  - For z ≤ 7 the only possible dominators of (v,z) are (v,z−1), (v,z), (v,z+1) and the neighbours' vertices in layer z, all recorded in the sets cut to 1..8.
  - The two conditions on layer 8 are obeyed by every perfect code of a higher pile.
  - So every such code gives only configurations of this kind, and the certificate excludes every h ≥ 8 and the one-way infinite path.
- **My own certificates** (program): I solved the dual program, rounded to thousandths, and checked exactly. They exist for the whole piles h = 6 to 10 and for the lowest 7 and 8 layers. The lowest 6 layers are solvable (exact rational solution), so 7 is the least number that works.

## 3. Claim 3: HOLDS (program)

For each of the three files:
- Every vertex has four different neighbours, none itself, and the lists are symmetric.
- The stated set dominates every vertex of (graph)□P_h exactly once: 69, 116 and 550 vertices.
- The graphs have 23, 29 and 110 vertices and are connected.

## 4. Claim 4: HOLDS for k = 2, 3, 4; agrees for k = 5, 6 as far as I went

Method: the balance as a linear program (scipy, HiGHS). "Exact" below means the solution was turned into fractions and every balance equation checked exactly.

| k | Solvable | Not solvable |
|---|---|---|
| 2 | h = 1, 2 (exact) | h = 3 to 7 (own exact certificates) |
| 3 | h = 1, 2, 3 (exact) | h = 4 to 8 (own exact certificates) |
| 4 | h = 1 to 5 (exact) | h = 6 to 10 (own exact certificates) |
| 5 | h = 1 to 8 (exact), 9 to 14 (floating point, residual below 1e-13) | none found |
| 6 | h = 1 to 8 (exact), 9 to 11 (floating point) | none found |
| 7 | h = 1 to 8 (exact), 9, 10 (floating point) | none found |

- **k = 2 and 3** fail exactly where the trees fail.
- **k = 4:** the table follows from Claims 2 and 3 together with K_5 for h = 1 and C_6□C_6 for h = 2.
- **k = 5, lowest L layers:** solvable for L = 1 to 12 (exact to 6), so no obstruction of the kind in (c) shows there.
- **A reason for k ≥ 5:** I see none, and no general construction of finite graphs. The singletons-and-empty rule does not balance, since end and middle singletons would need different shares, so more sets are always needed. I would call "solvable for every h when k ≥ 5" a question, as you do.
- Not done: k = 5 at h = 15 (the program did not finish in seven minutes), and exact checks above h = 8.

## 5. Claim 5: HOLDS (hand)

- For finite F, the pairs inside F cancel, so |F| is at most the sum over the edges leaving F, which is at most max|φ| times their number.
- So every finite F has at least |F| / max|φ| edges leaving it, and X is not amenable. With your certificates max|φ| is 275/4 for h = 6, 8453/50 for h = 7 and 141713/100 for the lowest 7 layers.
- The sentence on Cayley graphs is right. If the four generators do not generate the group, the components are Cayley graphs of a subgroup, which is amenable too. It covers h = ∞ as well.

## 6. The sentence

I would not sign it as it stands. "Filled" is not defined, "four lines" must be "exactly four", and "five at most" hides that five is reached. I would sign:

"A finite network with exactly four lines at each point can carry a perfect code in at most five layers, and some carry five; the endless tree with four lines at each point carries one in any number of layers."
