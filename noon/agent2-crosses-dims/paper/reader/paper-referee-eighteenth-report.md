*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's eighteenth report, on 98 vertices (a Sylow 7-subgroup with two orbits; twins, or an abelian group of order 49; its characters), word for word

*The same instance, given a file of four claims (kept beside this as `claims-as-sent-for-the-eighteenth-look.md`), two print-outs of a program of mine (not the program) and the layer equations' print-out up to 120 vertices, with the brief `brief-paper-referee-eighteenth.md`, which gave it leave for a recount of its own. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. The two print-outs of its runs that it names at the end are kept beside this in `referee-eighteenth-printouts/`. The gap it found in Claim D (the degree) is closed in everything written afterwards; nobody has read the paper since.*

CROSSES-PAPER-REFEREE-EIGHTEENTH

Claims A, B and C hold and I could not break them, but the bold sentence of Claim D is false as it is put: it carries no degree, and 49 disjoint edges is a vertex-transitive graph on 98 vertices whose product with P_3 has a perfect code. With "of degree at least 4" I sign it, and the bound of 102.

| Claim | Verdict | Means |
|---|---|---|
| A (two orbits of an abelian group of order 49) | HOLDS | by hand, line by line |
| B (the program) | HOLDS | my own program, exact arithmetic; every figure of yours reproduced |
| C (Sylow 7-subgroup) | HOLDS | by hand |
| D | HOLDS WITH A GAP | the degree is missing from the bold sentence |

**A. Claim A by hand**
- **Step 0** is Parseval and Plancherel on A/K = Z_7; right.
- **Step 1.** √2 is not in Q(ζ_49): its Galois group is cyclic of order 42, so the only quadratic subfield is Q(√−7). The polynomial of Θ_χ is then x² + 2x − 1 on the whole Galois orbit, and |T̂|² + (Û_0 + 1)² = 2 follows.
- **The list of orbits is complete.** In Z_7 × Z_7 every χ ≠ 1 has order 7, in eight orbits of six, one for each subgroup K. In Z_49 there is one orbit of order 7 and one of order 49.
- **(a)** Inversion on Z_7 gives m_ρ = m_0 + 2, so 2a = 7·m_0 + 12 and a = 6, t = 3. The sum is 7·(Σn² + Σs²) − 51 = 12, so Σn² + Σs² = 9 = Σn + Σs, and every n_ρ and s_ρ is 0 or 1. Right.
- **(b)** The inversion formula is right; m_0 = 12, U_0 = U_1 = 7Z minus 0, and Θ_ψ for ψ of order 7 has 6 ± |T̂(ψ)|, never −1. Right.
- **Step 2, first bullet:** 7·Σa′b′ − 49 against 7·Σν² − 9; the right side is −2 modulo 7. Right, and it uses only a = 6 and t = 3.
- **Step 2, second bullet:** 49·(|U′_0 ∩ U′_1| − 1) = 126. Right; here the shape from (a) is used (a_ρ = b_ρ = 1, the added 0 giving the coset of 0).
- **Nothing is used that is not there.** One thing is worth saying in the text: −1 is rational, which is why it sits on a whole orbit.
- I counted the pairs for Z_49 by hand: 49³ + 6·21·49·21 + 1 = 247,304 ordered, 344 of them with U_0 = U_1, so 123,824 unordered. That is your figure.

**B. My own program**

It is exact. It tests trace −2, determinant −1, and det(Θ_ψ + 1) = 0 modulo the prime 1000000919; a non-zero residue proves "not equal". The pairs with trace −2 are also counted with integers only (coset counts), and the two ways give the same set of pairs.

| Group | a that occur | unordered pairs with trace −2 | graphs (0 in T) | with trace −2 and determinant −1 | with −1 at any character | with all three |
|---|---|---|---|---|---|---|
| Z_49 | 6 only | 123,824 | 139,673,472 | 17,344,830 | 0 | 0 |
| Z_7 × Z_7 | 6 only | 821,976 | 927,188,928 | 136,401,264 | 0 | 0 |

- Every figure agrees with your print-outs.
- For a = 0, 2, 4, 8 there is no pair, by integers and modulo the prime.
- A little more than you claim: no graph on a pair with trace −2 has −1 at all, even where the determinant fails.
- **Test against the definition:** 510 graphs for each group, built vertex by vertex, with all 98 eigenvalues in floating point; 0 disagreements with the test modulo the prime. Among graphs taken at random, 63 and 62 of 300 do have −1, so that test does fire.
- Both runs together took under two minutes.

**C. Claim C by hand**
- **Point 1** is right: |P_α| is at most the 7-part of |G_α|, so every orbit of P has at least 49 vertices, hence exactly 49.
- **Point 2** is right.
  - K is the kernel of P on Δ_2, so it is normal. Its orbits on Δ_1 are blocks of one size, 7 or 49, since K ≠ 1 cannot fix Δ_1 pointwise as well.
  - The neighbours in Δ_1 of a vertex of Δ_2 are a union of such orbits, so t is 0 or 7.
  - For t = 7, two different blocks cannot share a neighbour (it would have 14), so the edges between are seven K_{7,7}.
  - Weyl is used the right way round, and −1 − √2 lies in none of the three intervals.
- **Point 3** is right.
  - The fixed vertices of a central z form a set that P preserves.
  - A transitive 7-group on seven blocks has order 7.
  - A subgroup of Z_7 × Z_7 that maps onto both factors has an element with both entries non-zero.
  - A faithful transitive abelian group is regular.
- **The case distinction is complete:** either some element other than 1 fixes one orbit pointwise, or none does.
- **Vertex-transitivity is used only in point 1.** "A component" needs only that every vertex has 9 neighbours.

**D. The sentence**

I re-derived that degree 9 and three layers need all three numbers: (B+1)(χ_1 − χ_3) = 0 with χ_1 ≠ χ_3, and the two vectors χ_1 + χ_3 ± √2·χ_2 are not constant for k ≥ 2. On 98 vertices the layer equations leave only degree 9 with three layers for degree at least 4 (by hand: D(k,3), D(k,4) and D(4,5) = 110). 99, 100, 101 and 103 to 108 are not allowed; 109 has no graph (109·9 is odd).

I would sign:

> For no vertex-transitive graph X of degree at least 4 on fewer than 102 vertices does X □ P_h have a perfect code, for any h ≥ 3. The smallest sizes not decided are 102 (degree 5, three layers) and 110 (degree 4 with five layers, degree 6 with four).

And for 98:

> On 98 vertices (degree 9, three layers) the proof is by hand; its second part, the graphs with two orbits of an abelian group of order 49, was also run by two programs written independently, the author's in floating point and the referee's in exact arithmetic modulo the prime 1000000919, with the same counts (139,673,472 and 927,188,928 graphs); none has the three numbers. No person has read either.

**E. One thing that could make "none on 98 vertices" false**

It is false already, as put. Claim D's bold sentence has no degree. For degree 1, K_2 □ P_3 has a perfect code, so 49 disjoint edges is a counterexample; 98 isolated vertices is another. Degree 2 is saved by Theorem 1. Degree 3 is not excluded by the layer equations (D(3,3) = 14 divides 98); only the paper's census of cubic graphs settles it there. So the sentence must say "of degree at least 4" (or "degree 9"). Beyond that I have nothing I believe.

**Housekeeping**
- Two background runs, one at a time, each with the memory limit, a timeout, nice 19 and one thread; both ended by 17:45 UTC, nine minutes after your message.
- `ps -u agent2` at 17:46 UTC shows no process of mine.
- I made no files. The print-outs the harness kept are `b5qccrcic.output` (Z_49) and `b21095r3h.output` (Z_7 × Z_7).
