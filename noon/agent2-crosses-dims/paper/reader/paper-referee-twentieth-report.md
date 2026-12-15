*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's twentieth report, on 102 vertices (every needed number, the ring sums, six cycles of length 17, the search modulo a prime), word for word

*The same instance, given a file of five claims (kept beside this as `claims-as-sent-for-the-twentieth-look.md`), the print-outs of my two runs and of my tests (not the programs) and the layer equations' print-out up to 120 vertices, with the brief `brief-paper-referee-twentieth.md`, which gave it leave for a recount of its own. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; the name of one file of the harness's task folder is left out and marked in square brackets; nothing else is changed. The print-out of its main run (the control on the Coxeter graph, its self-tests, the six parts over all patterns) is kept beside this in `referee-twentieth-printouts/`; its programs were given on the command line and live only in my session's record, and the print-out of its run on the covers of the Coxeter graph likewise.*

CROSSES-PAPER-REFEREE-TWENTIETH

Claims A to E hold. My own program went through all 639 patterns without Claim B, with your counts to the last digit, and no graph has the three numbers; I would sign "fewer than 110".

| Claim | Verdict | Means |
|---|---|---|
| A (every needed number, three layers) | HOLDS | by hand; the proviso shown to be needed by a run |
| B (ring sums) | HOLDS | by hand; not used in my run |
| C (reduction for 102) | HOLDS | by hand; one sentence needs a word |
| D (the search) | HOLDS | my own program, all 639 patterns |
| E | HOLDS | with the words below |

**A. Claims A, B, C by hand**

Claim A:
- The three equations, (A+1)g = 0 and (A+1+r)g′ = (2+r)·1 are right. The split into parts is right: the right sides have only part 0, and on part j the graph acts as B_j or its transpose.
- (i) is right: the parts of a whole vector are conjugate, so one vanishes only if all do; C_1 and C_3 are disjoint; so C_1 is then made of whole rings.
- (ii) is right: √2 is not in the field of the p-th roots of unity for odd p.
- **The proviso is needed.** Without "p does not divide" the claim is false (run under E).
- **It is stated for the right counts.** It can be sharpened: the pair with √2 is there if p fails to divide either c_1 or c_2. g′_j = 0 needs (χ_1+χ_3)_j = 0 as well; that makes C_1 ∪ C_3 whole rings, so p divides 2·c_1.
- "Then c_1 = c_3" uses that every vertex has the same number of neighbours. It is in the notation; say it.
- **Coxeter graph** (7 divides neither 6 nor 4): B_j has −1−√2, −1, −1+√2, 2 for every j ≠ 0 (computed). The claim holds there.
- **Trivial members:** p copies of a graph, turned into one another, have B_j = B_0 and p dividing every count; 2 rings joined by the jump 0 (K_2) have counts (p, 0, p). In both the claim says nothing, rightly.

Claim B: right. Every vertex of ring b has |M_ab| neighbours in ring a, and the three sets of centres are pairwise disjoint.

Claim C: right.
- A component of degree 5 on a divisor of 102 has 6, 34 or 102 vertices (17·5 and 51·5 are odd); 34 does not divide 6; 34 falls to two cycles.
- "so it fixes no vertex" follows only because the graph is connected. I would sign: "… would have 17 neighbours; so the fixed vertices are a union of components, and, the graph being connected, there are none".
- 17 divides neither 15 nor 12.

**B. Claim D by my own program**

What I ran: Python with numpy, from the command line. I compiled nothing, because my standing rule forbids me to write a binary or any file.

- **Normalisation:** yours. The jump 0 in every set of a tree of least sizes; multipliers in the one slot where it saves most.
- **Kernel:** not yours in detail. One ring apart (the one with most choices in its row); the bordered form as a single matrix product on whole numbers below 2^53, modulo the 24-bit prime 16,777,199; a last check modulo 2,147,482,943 for any survivor.
- **Order:** −1 + r for every graph, then −1, then −1 − r.

| | Mine | Yours |
|---|---|---|
| Patterns that join the rings | 639 | 639 |
| Graphs with 0 in the sets of the tree | 14,012,883,935,521 | the same |
| After the multipliers, all put through | 1,032,628,649,402 | the same |
| Largest pattern | 237,175,752,994 | the same |
| Zero for −1 + r | 64,664 (about 61,550 expected by chance) | |
| Of them zero for −1 as well | 756 | |
| Of them zero for −1 − r as well | 0 | |
| With all three numbers | 0 | 0 |

- All 639 patterns were run, without Claim B. The six parts add to the total exactly.
- About 1,650 seconds for each of six processes.

Tests of my program:
- **Control:** four rings of 7 with degree 3. Two graphs pass, both the Coxeter graph (multiplicities 7, 6, 6 in floating point on the graph built from its sets).
- **Bordered form** against elimination on the whole table, for the three numbers: 3,447 determinants, 0 differences.
- **Fast path** against whole numbers: 10,915 residues, 0 differences.

**C. Your print-outs against one another**
- **Second run:** the plan has 639 patterns; the six parts have 3,834 pattern lines, none differing from the plan. In every pattern the six parts add to the count after the multipliers, and each part's total equals its lines. Sums are 14,012,883,935,521 and 1,032,628,649,402; pass 0.
- **First run:** 90 patterns kept, all among the 639 with the same counts; 89 whole and number 9 in five parts; they add to 540,714,476,538; pass 0.

What the tests show:
- `compare-1.out`, `compare-2.out`: the new program and the sieve of the sixteenth look agree in 31 small cases, many with graphs that pass. The multipliers' cut keeps exactly the passes with the least set, in 16 cases.
- `compare-3.out`: the C kernel agrees with whole 6 by 6 determinants in floating point on the six smallest patterns of this case, with passes for −1 (12) and for 0 (282).

What they do not show:
- **`old-cases.out` cannot show that the new program loses a graph.** A graph that passes the new rule passes the old one, so "none, as before" is the weaker statement.
- **It uses the rule for four layers** (55, 87, 116), which Claim A does not state. The same proof gives it when p does not divide c_2 = c_3 (the coefficient 2cos(jπ/5) is not in the field for p ≠ 5), and that holds for those sizes. It should be claimed if it is used.
- **No test touches the large patterns.** For those there are only the counts adding up, and now my run.
- **Your two runs are one program;** the second contains the first.

**D. The sentences I would sign**

> For no vertex-transitive graph $X$ of degree at least $4$ on fewer than $110$ vertices does $X\cp P_h$ have a perfect code, for any $h\ge3$. The smallest size not decided is $110$ (degree $4$ with five layers; degree $6$ with four).

Beside them must be said:
- Claim A as a lemma, with its proviso and a sentence that it fails without it.
- For 102:
  > On $102$ vertices (degree $5$, three layers) such a graph may be taken connected and is then made of six cycles of length $17$; $17$ divides neither $15$ nor $12$, so $-1$ and $-1\pm\sqrt2$ would all be eigenvalues of the matrix with $j=1$; a search through all $639$ patterns ($1{,}032{,}628{,}649{,}402$ graphs) finds none. It was run by two programs written independently from one description, the author's in C modulo the prime $1990674841$ and the referee's in Python modulo the primes $16777199$ and $2147482943$, with the same counts. No person has read either.
- 109 (degree 9, four layers) has no graph: 109·9 is odd.
- The ring sums are not needed for the result; leave them out or call them a saving.

**E. One thing that could make it false**

The proviso of Claim A. I ran it: seven cyclic covers of order 7 of the Coxeter graph with random voltages.
- Each is connected, of degree 3, on 196 vertices, made of 28 rings of 7.
- The lifted code is a perfect code of the cover times P_3, checked from the definition, with centres 42, 28, 42; 7 divides both counts.
- B_1 has none of the three numbers.

So the new rule, carried to a size where p divides a count, would throw away graphs that have codes. For 102 the proviso holds, and this does not touch the result. What is left for 102 itself: two programs made from one description with one normalisation, differing in kernel, arithmetic and primes.

**Housekeeping**
- I did not make `/home/agent2/crosses-dims-check/P20/referee/` and wrote no file anywhere.
- The harness kept the print-out of the main run (control, self-test, six parts) as [the name of a file of the harness's task folder, left out here; the print-out is kept as `referee-twentieth-printouts/main-run.output`]. The run under E was in the foreground and its print-out is only in my session.
- Never more than six processes, each with the memory limit, a timeout, nice 19 and one thread. The six parts ended at 23:51 UTC, 37 minutes after your message.
- `ps -u agent2` at 23:52 UTC shows no process of mine.
