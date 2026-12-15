*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's sixteenth report, on 55 vertices (two cuts before the sieve: the traces and the multipliers; five rings of 11), word for word

*The same instance, given a file of four claims (kept beside this as `claims-as-sent-for-the-sixteenth-look.md`), the print-outs of my program for five rings of 11 (five parts and their summary), three print-outs of tests of mine and the layer equations' print-out up to 120 vertices (not the programs), and the brief `brief-paper-referee-sixteenth.md`, which gave it leave for a recount of its own with up to four processes. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves. In its last section, "Housekeeping", two paths of folders of my session (its record, and the harness's folder of print-outs) are left out and the places marked in square brackets; nothing else is changed. The print-outs of its runs that it names there are kept beside this in `referee-sixteenth-printouts/`. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-SIXTEENTH

Claims A, B, C and D all hold: I could not break any of them, and my own exact sieve finds no graph of five rings of 11 with six neighbours that passes, so I would sign "fewer than 98 vertices" with no exception.

| Claim | Verdict | Means |
|---|---|---|
| A (traces) | HOLDS | by hand, and on the Coxeter graph by hand |
| B (multipliers) | HOLDS | by hand; my second run does without it |
| C (the run) | HOLDS | my own program, exact arithmetic, all 291 patterns |
| D (55 vertices, below 98) | HOLDS | by hand, plus a small exact program for the layer equations |

**A. Claim A, line by line**
- **The three sums.** Σ_j tr B_j = p·f(0) = 0. Σ_j (tr B_j)² = p·F by Parseval, and tr B_j is real because L_a = −L_a. Σ_j tr(B_j²) = p·Σ|M_ab| = p·c·k.
- **Points 2 and 3.** Both follow by summing over j ≠ 0; ν_j = tr B_j − p1 is real.
- **The conditions on F.** F ≥ t and F ≡ t (mod 2) because f² ≥ f and f² ≡ f. The upper bound holds because F = Σ_{a,b} |L_a ∩ L_b| ≤ Σ_{a,b} min(|L_a|, |L_b|).
- **h = 4.** 330 − s + t² + 8t − 10·26 = 70 − s + t² + 8t.
- **Coxeter graph as four rings of 7** (t = 6, s = 18, F = 6; B_j has 2, −1, −1 ± √2 for j ≠ 0). Point 2 gives −6 = 6·(−1) and 66 = 6·11. Point 3 gives 7F = 42 whichever rational number is dropped.
- **Does it use more than the sieve gives?** No. It needs only that each number of S is an eigenvalue of B_j for every j ≠ 0, and that the numbers of S are distinct. The first is step 4, which is where "not an eigenvalue of B_0" enters, and it needs √5 outside Q(ε_11); that is true, since the only quadratic subfield there is Q(√−11).

**B. Claim B**
- Shifts along a spanning tree, multipliers and renaming the rings all keep the pattern of sizes, so the order in which they are applied does not matter.
- A multiplier keeps the 0 in every tree set. A tree set with two or more elements has a non-zero element y, and u = 1/y puts a 1 in it; a non-empty L_a likewise.
- F is unchanged by multipliers, so the cut by F and the 1 can be used together.

**C. My recount**

(i) Patterns:
- **291 patterns**, found two ways: least form under the 120 renamings, and a count by fixed points (21,284 labelled patterns, 34,920 fixed points, divided by 120).
- **Numbers left:** 4 in 284 patterns, 2 in 7, never 0; your print-out has the same split.
- **Traces:** they rule out 269. The 22 left are yours, with your counts (63,996,693,750 in all) and your F.
- **Total of graphs:** mine is 521,410,823,300, yours 523,169,929,550. The difference of 1,759,106,250 comes from four ruled-out patterns where your spanning tree and mine differ, a factor 3 each; it is not an error. They are [0,0,0,2,2]/[0,2,0,4,3,3,0,1,0,0], [0,0,0,2,2]/[0,3,0,3,3,3,0,0,0,1], [0,0,2,2,2]/[4,0,0,2,0,1,1,3,1,0] and [0,0,2,2,4]/[5,0,0,1,0,1,0,3,1,0].

(ii) My sieve is exact. It takes det(B_1 − v), for one needed v that is not an eigenvalue of B_0, modulo the prime 1000000871. A non-zero residue proves the determinant is not zero. The few zero residues are then done in floating point for every number left.

| Run | Graphs | Zero residues | Least margin among them | Pass |
|---|---|---|---|---|
| All 291 patterns, a 1 put, no trace cut, no F | 57,771,015,870 | 56, in four patterns | 20.9 | 0 |
| The 22 patterns left, no 1 put, no F | 63,996,693,750 | 112, in two patterns | 16.4 | 0 |

- I ran every pattern: all 22 that are left twice (with and without the 1), and the other 269 once.
- In both runs the four parts add up to the total exactly.
- The margin is the largest floating-point determinant over the numbers left, as in your definition. For the number actually tested, the least determinant among the zero residues is 5.5.
- The four patterns with zero residues in the first run are all ruled out by the traces.
- The first run does not use Claim A at all, and the second does not use Claim B. The result needs neither cut together, and each cut has been dispensed with once.

(iii) Tests of my program:
- **Against a plain determinant by another routine:** 0 differences on 6,600,000, on 5,082,000 and on 5,999,400 graphs, at the big prime and at the prime 331.
- **Against elimination:** 0 differences on 1,500 samples.
- **Zero detection:** with the prime 331, zero residues come at the expected rate (19,952 against 19,940; 15,408 against 15,354; 103,653 against 102,813).
- **Split in four:** adds up both ways of splitting.
- **Earlier version:** it was checked against plain determinants on seven small cases, with the Coxeter control giving 6 passes.

Not reproduced, and not needed for the verdict: your 6,500,138,755 and your least margin 0.00139. I only read `compare-rings.out`, `compare-rings2.out` and `compare-rings3.out`; I did not rerun them, and I have not seen your program.

**D. The margin**

Yes, 0.00139 is enough. A computed determinant certifies itself: the matrices are 5 × 5 of norm at most 8.62, and even a crude worst-case bound on the rounding error is about 2e-8. So a true zero computes below your 1e-7 and is not lost, and a computed 0.00139 is not a zero. Floating point cannot promise a gap in advance, but it does not have to.

**E. Claim D, and what I would sign**

The reduction is complete:
- **Layer equations.** My exact search over every degree and every number of layers on 55 vertices gives only (2,4) and (6,4); with degree at least 4, only (6,4).
- **Rings.** With 6 < 11 no ring vertex is joined to a fixed vertex, so 11·c′ is a multiple of 55 and c′ = 5. Rings that do not hang together fall to the same argument.
- **Needed numbers.** I re-derived that all four are needed: the shares are 7/55, 6/55, 6/55, 7/55, so every layer holds code vertices and none of the four vectors is constant.

For the paper:

> For no vertex-transitive graph X of degree at least 4 on fewer than 98 vertices does X □ P_h have a perfect code, for any h ≥ 3. The smallest sizes not decided are 98 (degree 9, three layers) and 102 (degree 5, three layers).

For who ran what:

> The search on 55 vertices (five rings of 11, six neighbours, four layers; 291 patterns of sizes) was run by two programs written independently from one description: the author's, in floating point, on 6,500,138,755 graphs after a cut by trace identities and a cut by multipliers; and a referee's (an AI), in exact arithmetic modulo the prime 1000000871, on all 57,771,015,870 graphs with the multiplier cut only, and on all 63,996,693,750 graphs of the 22 patterns that the traces leave with no cut. Neither found a graph. No person has read either program.

"First open sizes 98 and 102" rests on the fifteenth look. Here I rechecked only D(9,3) = 98 and D(5,3) = 34 by hand.

**F. One thing that could make it false**

The hinge that A to D never re-prove is the eigenvalue test for degree 6 and four layers. If one of the four numbers were not really needed, the sieve would ask too much and "none passes" would prove nothing. I re-proved it by hand (see E), so I do not believe this. What is left is two unread programs agreeing on "none", both taking the patterns from the same description.

**Housekeeping**
- **No files.** I did not make `/home/agent2/crosses-dims-check/P16/referee/`: my standing rule forbids me to create files or folders. My programs were run from standard input and exist only in the session record, [the path of that record, left out here].
- **Print-outs.** The harness kept the print-outs of the background runs in [a folder of the harness, its path left out here], which is outside the folder you named. The final run is `bz2psdfl1.output`, `bpohw1dki.output`, `b8y8cdntq.output` and `bynapelaq.output`; the run before is `bg4b8on1n`, `bs7rpvlx2`, `bvo14wuio` and `bhn40rlp3`; the small checks are `blp01caep`. Copy them if you want them kept.
- **A run I stopped.** I stopped my first version at 14:17 UTC because it was too slow on patterns with many small sets. By then all four parts had finished the first 147 patterns, with the same zero residues as the second version found there. The second version then redid all 291.
- **Bounds.** Never more than four Python runs at a time, each with the memory limit, a timeout, nice 19 and one thread. All ended by 14:41 UTC.
- **Processes.** `ps -u agent2` at 14:42 UTC shows no run of mine. One `timeout 500 bash -c sleep 420` is there; it is not mine and I left it alone.
