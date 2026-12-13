*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's second report, on the second version of the paper, word for word

*The same instance that refereed the first version, given the second version as typeset, its source and its text (the source as sent is kept beside this as `crosses-as-sent-for-the-second-look.tex`), the first version, a line diff of the two, and the brief `brief-paper-referee-second.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-SECOND
Verdict: the second version is correct as far as I can check. The PGL(2,13) example and the three-path-factor computation are both confirmed by programs of mine. I found no new error of substance, only two new letter clashes, one unmended word and a few sentences to tighten.

What I read: `/home/agent2/crosses-dims-check/P2/crosses.pdf` (8 pages) and `crosses.tex` in full. `crosses.txt` and `first-version.tex` I only spot-checked (the three maps; that it is the version I refereed). I did not go through `diff-first-to-second.txt` line by line, since I read the whole new source instead.

Programs: five runs, all pure Python under your bounds, about 18 minutes of computing in total. One further run failed at once because numpy is not importable under `python3 -I`. No web, no other folder, no files written.

The PDF numbers the miscellaneous remark as Remark 11 (Theorem 10 is the local form); your "Remark 10(1)-(3)" is that remark.

## A. My first report, point by point

| Point of first report | Status |
|---|---|
| Lemma 7(a): "κ=1, σ=1 is j ≡ ±1" not shown | mended (reading) |
| Lemma 7(b): j ≥ 2 suffices | adopted; holds (hand) |
| Lemma 8, a = 4: kind (β) and "t(2) ≤ 3" | mended (hand) |
| Where "abelian" is used | mended; now said in Lemma 4 |
| Remark on h ≤ 2: invertibility of M unsaid | mended |
| Bound for bounded integer f to be printed | mended; the bound is right (hand) |
| Four classes "possibly empty" | not mended; K_2 needs empty classes |
| "The group is needed" unsupported | mended: tree and PGL(2,13) |
| Counting condition a²−2 | mended, and extended by eigenvalues |
| Proposition on d factors: "all sides finite"; why 0 ≤ t ≤ 4d | mended |
| "e" undefined | mended (S') |
| c ≥ 4000 against the computed range | mended |
| p(c) depends on k; "the previous case" | mended |
| Computation not repeatable; non-singularity over Q | mended; I repeated part of it from the page (B8) |
| Converse for cycles | mended |
| Corollary 2 "1 ≤ h < ∞" | mended |
| Abstract: finite degree, "prime power", p ∤ 2(h+1), "each component", clash with Section 5 | all mended |
| Context sentence on cylinders | mended, with one imprecision (C1) |
| Three-factor sentence | removed, as you say |
| "(Not read.)" | partly: three still unread, declared, as you say |
| Private file paths | replaced by a URL; I could not verify it (no web) |
| Notation | mostly mended; two new clashes (C) |
| Figure; proof of the classical constructions; local theorem; questions | all supplied |
| Published reference for Coven–Meyerowitz | not mended (memory: J. Algebra 212 (1999) 161–174) |
| Sands and Tijdeman directly | not done, as you say; acceptable as worded |

Nothing was mended wrongly.

## B. New or rewritten mathematics

**1. Proposition 6, Theorem 10, Theorem 1: HOLDS** (reading and hand). The local hypothesis is exactly what the proof uses. The proof of Theorem 1 lacks only the half-line "and a perfect code is such a set C".

**2. Lemma 7(a), 7(b) with j ≥ 2, Lemma 8 at a = 4: HOLDS** (hand). For j = 2 and h = ∞, t = (1,1,0,0,…).

**3. Remark 11(1)-(3): HOLDS** (hand).
- The bound checks: |ℓ| ≤ (a+2)F, |Mℓ| ≤ (a+2)²F, |a+v_p| ≤ a+2. F = 1 gives back (a+2)(a+3).
- For h < ∞ add "and p as in Theorem 10".
- The 43-vertex search was indeed made by me, by exact cover.

**4. Remark 12(b): HOLDS, with small gaps of wording.**
- Non-emptiness and k ≥ 3 (hand): if O were empty, A, B, H would be empty too, each needing a neighbour in O; a vertex of O has three neighbours in three classes. No proof is printed.
- Counting (hand): |O| = (k−1)|A| = (k−1)|B| = k|H|, and |V| = |O|(a²−2)/(k(k−1)). "|A| = |B|" does not follow from the two edge counts named; it needs the count between O and B.
- Eigenvalues (hand): the characteristic polynomial of the matrix of neighbour counts is (λ−k)(λ+1)(λ²+2λ−1).
- Order 552 (hand and program): the steps are 183, 208, 344, 369; the gcd is 1; 552 = 23·24. The eigenvalue −1 occurs at j = 46, −1+√2 at j = 115, −1−√2 at j = 23.

**5. Remark 12(d): HOLDS.**
- Tree, every k ≥ 3 (hand): the rule is symmetric, including O–O for k ≥ 4.
- PGL(2,13) (program written from the printed formulas only; group elements held as permutations of the 14 points):
  - The three maps are fixed-point-free involutions.
  - They generate 2184 maps, which are all the Möbius maps over the field of 13 elements.
  - X is simple, cubic and connected.
  - Class sizes are 468, 468, 312, 936.
  - The stated set (1248 vertices) dominates each of the 6552 vertices of X□P_3 exactly once.
- Bracket (program and hand): the 14-point graph is cubic, and the three matchings are edge-disjoint. It is isomorphic to Y: 12 isomorphisms, 6 of them class-preserving. The covering and lifting claims are right.
- Tree of degree k ≥ 4 times P_4 (hand, and program on balls for k = 4..7, no violation). The paper prints no rule; it should. With A_i the columns whose code vertex is in layer i:
  - A_1 needs A_3 and A_4; A_2 needs A_4; A_3 needs A_1; A_4 needs A_1 and A_2.
  - O needs A_1, A_2, A_3, A_4.
  - All other neighbours are in O.
  - This is symmetric and needs k ≥ 4. By the same bookkeeping no cubic graph times P_4 has a perfect code (hand), so k ≥ 4 is sharp.

**6. Proposition 13 with infinite sides: HOLDS** (hand). The proof is complete once "Lemma 7 applies" reads "part (a) as p ∤ 2(h_j+1) if h_j < ∞, part (b) if h_j = ∞".

**7. Theorem 3, case (ii): HOLDS as worded** (hand).
- Vertices within distance p−1 of the column have 2 ≤ z_2 ≤ 2p, in either graph.
- Their closed neighbourhoods lie in 1 ≤ z_2 ≤ 2p+1 and correspond under the map.
- c = ∞ is covered.
- Cases (i)-(v) are exhaustive.

**8. Case (iv).**
- Non-singularity over Q: HOLDS (hand). Say that one automorphism of the cyclotomic field is applied to ξ+η = −3.
- Repeatable from the page: yes; I did so. My program uses the same reduction along the longer side with its own algebra: the c×c matrix is a polynomial in aI+N_1, which I invert modulo the characteristic polynomial over the prime field, then lift and test over Z.
- Facts tested by program:
  - 2^31−1 and 2147483629 = 2^31−19 are prime, and −2 has order 62.
  - Exactly 21 triples have k = 4 with 31 dividing c+1 and h+1.
  - All triples with k = 2, 3, 4 (36,050): every one is settled by the first prime not passed over, except (2,3,3), which is admissible for 40 primes.
  - Among them, the triples singular modulo 2^31−1 are exactly those 21, and all 21 are settled modulo 2147483629.
  - For k = 5..8, about 21,000 random draws out of 184,146 triples: all settled, none singular.
- Fact proved by hand: modulo 2^31−1, ζ = −2 gives the eigenvalue ζ+ζ⁻¹ = −5/2 on both sides when 31 divides c+1 and h+1, and 5 − 5/2 − 5/2 = 0. The paper gives only "−2 has order 62".
- Tested in round one: the count 220,196, c ≤ 382, h ≤ 394, and the solution for (2,3,3).
- Not tested: the remaining triples for k = 5..8, and the second program, whose description is too thin to repeat.

**9. Abstract and Section 1:** accurate against what is proved (reading).

**Section 5:** accurate about my first report. It should add that in the first round the referee did not rerun case (iv); the sentence "sent back to the same referee" now needs updating.

## C. Notation and wording

Clashes left or new:
- **m:** it is h+1 "throughout", yet Context uses Z/mZ, C_m, 3 | m, 4 | m, and n there is not the dimension. Use L, as in case (v).
- **π:** in case (iv) it is both the modulus 2^31−1 and the number in 2cos(πi/(c+1)). Rename the modulus. The index i there also reads as the imaginary unit and is the row index two lines later.
- **φ:** it is the linear form in Section 1 and the test function in Lemma 5 (two glyphs of one letter).

Sentences I would not sign, with replacements:
1. "Theorem 1 is the non-existence half of Theorem 2 of …" → "Theorem 1 is the case n ≥ 3 of Theorem 2 of …".
2. "a partition of V(X) into four classes" → "… four classes, possibly empty,".
3. "counting the edges between O and A and between O and H gives … and |A| = |B|" → "counting the edges between O and each of A, B, H gives |O| = (k−1)|A| = (k−1)|B| = k|H|".
4. "These two conditions do not imply Theorem 1" → "These two conditions are not sufficient: … satisfies both, yet by Theorem 1 its product with P_3 has no perfect code."
5. "The same growth from a root gives a perfect code of (the tree of degree k ≥ 4)□P_4; see paper/tree4.py" → print the rule of B5.
6. "(−2 has order 62 modulo π)" → the identity of B8.
7. "For h = 3 and any a ≥ 3 one has N³ = 2N" → "For h = 3 one has N³ = 2N; so for a ≥ 3 …".
8. Bibliography, from memory: add J. Algebra 212 (1999) 161–174 to [2] and 32 (2011) 398–403 to [6].

From memory I cannot confirm the lemma numbers quoted from Coven–Meyerowitz and Horak–Kim. The content (Tijdeman's theorem re-proved by the p-th power device) matches what I recall.

Nothing that was right in the first version is wrong now.

## D. Three path factors: done, confirmed

Method: exact rational arithmetic, no modular step. I reduce along the third side to h1·h2 unknowns with integer matrices, then run Gauss–Jordan over the rationals. The reduction was cross-checked against a direct exact solve of the full system on 64 instances of four small boxes, with agreement in all 64. Run time was 19 seconds.

Result for the 20 boxes with sides 3 to 6 and 2 ≤ k ≤ 8:
- In all 140 cases the first prime above (a+6)(a+7) with t ≠ 0 admits no integral q with values from −a−5 to 7.
- The matrix is singular over the rationals only for 5×5×5 with k = 2, with a kernel of dimension 1; a floating eigenvalue scan agrees.
- In that case the system is consistent, and none of the 16 values of the free coordinate gives an admissible q. I checked this for the eight primes 101, 103, 113, 127, 137, 139, 149, 151.
- Those eight primes give one and the same right-hand side (t_j = 2E_1 for p ≡ ±5 mod 12), so "eight primes" is one computation.

The sentence may go in as checked by me, if it claims no more than this: for sides 3 to 6 and 2 ≤ k ≤ 8 the three-factor product has no perfect code. Proposition 13 covers only k ≥ 14, so k = 9..13 and longer sides remain open.
