*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's thirteenth report, on graphs with a symmetry of order p on 2p vertices, on the bound of 55 vertices and on the Mathieu group, word for word

*The same instance, given a file of three claims with proofs (kept beside this as `claims-as-sent-for-the-thirteenth-look.md`), four print-outs of my programs (not the programs) and the brief `brief-paper-referee-thirteenth.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it asks for here was done afterwards, and nobody has read the paper since.*

CROSSES-PAPER-REFEREE-THIRTEENTH
All three claims hold; I found no counterexample, I confirmed the M23 computation by a program of my own, and Claim 1 can be stated without its exceptions and for k up to p − 1.

Programs: three runs, about eleven minutes of computing. No files written.

## A. Claim 1: HOLDS (hand and program)

- **Case (a):** right. It needs only k < p.
- **Conjugacy:** right. The automorphism ω → ω^a carries the polynomial of B_j to that of B_(aj), and a polynomial with rational coefficients is fixed.
- **Field facts:** right. The only quadratic subfield of Q(ω) is Q(√(±p)), so √2 is never in it and √5 only for p = 5. √3 is in it for no p: for p = 3 the subfield is Q(√−3). So "p ≠ 3" is not needed, and it is vacuous anyway. The cubic numbers stay of degree 3 over Q(ω) for p ≠ 7.
- **Fourier step:** right.
- **The exceptions can go.** The field argument does not reach p = 5, h = 4 or p = 7, h = 6, but the divisor does. D(2,4) = 11 and D(3,4) = 19 do not divide 10. D(k,6) = 29, 71, 139, 239 for k = 2 to 5 do not divide 14.
- **The bound on k:** p − 2 is safe, and p − 1 would do. For h = 3 with two cycles the argument closes for every k: your Fourier step gives |L| = p − 1; then −1 must be an eigenvalue of B_0, which forces |M| = p; then μ(j) = 0 and B_j has the polynomial (x+1)², not x² + 2x − 1. For h = 4, 5, 6 with two cycles k is not used. At k = p − 1 the two exceptional cases still fall to the divisor: D(4,4) = 29 and D(6,6) = 377.
- **Hunt by eigenvalues**, over every (L, R, M):
  - p = 3, 5, 7, 11, 13 with all k (5,279,334 graphs): none has all the needed numbers for h = 3, 4, 5 or 6.
  - (p, k) = (17,5), (23,4), (19,3), (29,4), another 219,645 graphs: none.
- **Hunt without eigenvalues**, by direct search for a code:
  - all graphs for (p,k,h) = (7,3,3), (7,2,3), (11,2,4): none;
  - random samples for (19,3,4), (17,5,3), (23,4,3), (29,4,4): none.
- **Where a code is arithmetically possible at all** (p < 60, 2 ≤ k ≤ p − 1, h = 3 to 6, D(k,h) dividing 2p): (7,2,3), (7,3,3), (11,2,4), (17,5,3), (19,3,4), (23,4,3), (29,2,6), (29,4,4), (31,7,3), (41,5,4), (47,6,3). The first six and (29,4,4) are covered by the hunts above.

## B. Claim 2: HOLDS (hand and program)

- My run of the layer equations for at most 54 vertices gives the same six triples. Up to 120 it gives 26, as yours does, and the first five beyond 54 are (55,6,4), (58,4,4), (62,7,3), (68,5,3), (69,4,3).
- The step to an automorphism of order p is complete: the group is transitive, so 2p divides its order, and Cauchy gives the element.
- It holds for every h ≥ 3 and every k ≥ 4. The six triples have h = 3 or 4, and Claim 1 is needed only at h = 3.
- Graphs that are not connected are covered: Claim 1 does not ask for connectedness.

## C. Claim 3

**(a): HOLDS, confirmed by a program of my own.**
- I built the group from two permutations (a 23-cycle and a product of four 5-cycles). The orbit sizes along a base are 23, 22, 21, 20, the stabiliser of four points has order 48, and the order is 10,200,960.
- 3,704,448 elements move every point: 1,457,280 of type 2·7·14, 1,360,128 of type 3·5·15, and 887,040 of type 23.
- The reduction is right. Each type is two classes (centralisers of order 14, 15, 23), and no representative is conjugate to its inverse, so inversion swaps the two classes and one s per type is enough.
- With t taken up to inversion, 126, 135 and 92 pairs pass the eigenvalue test. That is your 252, 270 and 184.
- An exact search on those 353 finds no code. Thirty of them are simple graphs. The same search finds the code of the known 23-vertex graph.
- One thing to say in the statement: for a multigraph, each of the four incidences is counted. For (b) only pairs that give a simple graph matter, and type 2·7·14 cannot come from a 2-factor of a simple graph.

**(b): HOLDS**, given the classification, which I know only from memory (seven transitive groups of degree 23, as you list them).
- "Connected" need not be assumed: every component of an example has a multiple of 23 vertices.
- The sentence I would not sign as it stands is the bold one, because it can be read as a bound on Cayley graphs with a code. I would sign: "the Cayley graph that this construction gives for a 23-vertex example has at least 23!/2 vertices; this bounds the construction, not the least Cayley graph with a perfect code."
- The parenthesis on (23!)² I did not check.

## D. Sentences I would sign

- **Remark 12(i), in place of the first-census paragraph:** "Let p be an odd prime and X a graph on 2p vertices, every vertex with exactly k neighbours, 2 ≤ k ≤ p − 1, that has an automorphism of order p. Then X□P_h has no perfect code for h = 3, 4, 5, 6. [Your proof, with the two cases p = 5, h = 4 and p = 7, h = 6 settled by the divisor D(k,h).] Hence for no vertex-transitive graph X of degree at least 4 on fewer than 55 vertices and no h ≥ 3 does X□P_h have a perfect code. The layer shares leave only (23,4,3), (46,4,3), (34,5,3), (47,6,3), (29,4,4), (41,5,4). 41 · 5 is odd. 23, 29, 47 are primes (Theorem 1). 46 = 2 · 23 and 34 = 2 · 17 fall to the statement above, a vertex-transitive graph on 2p vertices having an automorphism of order p. The searches of the census of Holt and Royle agree. The first cases left open are 55 vertices (degree 6, four layers), 68 and 69."
- **End of question (1):** "… for no vertex-transitive graph X of degree at least 4 on fewer than 55 vertices (Remark 12(i), without a census), and for no arc-transitive graph X of degree 4 on at most 640 vertices (by the census [PSV4]), does X□P_h have a perfect code for any h ≥ 3."
