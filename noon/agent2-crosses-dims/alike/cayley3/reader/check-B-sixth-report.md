*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's sixth look (check B), blind: a lemma on cosets, the Suzuki group Sz(8), and solvable groups whose order 7 divides once; its report, word for word

*The same instance that made the blind recount of the list with three neighbours and the five looks before, resumed on 17 December 2026. This look was blind, like its first: it was given my lemma with its proof, the question about the Suzuki group, and my statement on solvable groups with its argument, and none of my figures; it was told not to read my folder of that day's work, my notes or the boards (the brief is `brief-check-B-sixth.md`). It was asked to go through the proof and try the lemma on graphs and subgroups of its own, to build Sz(8) its own way and count and decide its Cayley graphs with three neighbours, to check the argument on solvable groups, make its finite check again and try to break the statement, and to say which sentences it would sign. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves. One place is changed in this copy and marked: where the report names the files of its three runs in the harness's folder, the copy names the print-outs as they are kept here.*

CUBIC-CENSUS-CHECK-B-SIXTH

In short: I sign the lemma, with two sentences of its proof reworded. No connected Cayley graph with three neighbours of Sz(8) can be filled (186 + 78 classes, none undecided). The solvable argument is right and my search found no filling, but 26 sets are left undecided by means that do not use the lemma.

I read none of the forbidden places and met none of your results. Nothing was written to disk; all programs were inline Python (gcc not used, nothing installed, no network).

Print-outs, all in [the folder `check-B-printouts/` here, packed; the report named them in the harness's own folder, under the harness's names]:
- [`sixth-look.run-1.printout.txt.xz`] (run 1; lines S, L, V; sha256 begins 6ac8fd6d6d16f468)
- [`sixth-look.run-2.printout.txt.xz`] (run 2; lines T, C, M, R, V; begins d6d0430ac4a67d01)
- [`sixth-look.run-3.printout.txt.xz`] (run 3; lines X, U; begins d404498872d26a58)

## 1. The lemma

**The proof, line by line.** Every line holds.
- A 1_B = 1_O: a point B, A or C has no neighbour B; a point O has exactly one.
- A 1_O = 3·1_B + 2·1_{A or C}: a point O has no neighbour O.
- 1_{A or C} = 1 − 1_B − 1_O: every point has one colour.
- (A² + 2A − I) 1_B = 2·1: A² 1_B = A 1_O = 1_B + 2·1 − 2·1_O, and the 1_O and 1_B terms cancel.
- (A² + 2A − I) 1 = 14·1, so 1_B − 1/7 is taken to 0.
- The step to the cosets holds, but two facts are used silently (see below).
- c − |K|/7 is not zero, so the matrix is singular, so both roots are eigenvalues: holds.

**Trials.** The equation was tested in whole numbers; "both eigenvalues" in floating point to 1e-9.

| Group (elements) | Graphs | Subgroups K, 7 not dividing the order | Outcome |
|---|---|---|---|
| The 336 symmetries of the Coxeter graph | 32 sets taking a point to its three neighbours (8 + 24), filling copied up | 49, orders 1 to 24 | holds in all 2,744 trials (the 24 second-kind sets ran twice) |
| The same, control with 7 dividing the order | the same 32 | 14 subgroups | equation holds, but c − \|K\|/7 was zero in all 784 trials; both numbers were eigenvalues in 144 and not in 640 |
| The 336, sets at random | 257 generating sets, 16 filled (solver) | 48 | no filled set refused; 196 of the 241 unfilled refused, 23 of them with all three numbers in the whole graph |
| 1008, 1344, 2352, 5040 (the 336 with reflections of 3, 4, 7, 15 points) | one each, filled | 36, 33, 16, 54 | holds |
| The 336 times a group of 3 (1008), S not generating, three pieces | 2 | 46, 45 | holds |
| PSL(2,7) × C2 (336) | its one filled class up to conjugation, found by the solver | 26, orders 2 to 48, one of index 7 | holds; the 7 by 7 determinant is 0 |

So the condition on 7 cannot be dropped, and the lemma is stronger than the eigenvalue test on the whole graph. Lines L1 to L4 (run 1), M1 to M3 (run 2), X2 (run 3).

**Sentences I would not sign as written, and the words I would sign.**
- "summing the equation over K gives …". I would sign: "For k in K the map g → kg commutes with A, so 1_{kB} − 1/7 is also taken to 0. The sum over K is the vector with value c(Kg) − |K|/7 at g, constant on each coset Kg. On such vectors A acts as M_K, because Kgs depends only on Kg. Hence (M_K² + 2M_K − I)(c − |K|/7) = 0."
- "M_K is symmetric with whole entries, so one of the two roots … and then both are." Symmetry is true but does no work. I would sign: "M_K² + 2M_K − I is the product of M_K − (−1+√2) and M_K − (−1−√2); it is singular, so one of the two numbers is a root of the characteristic polynomial of M_K. That polynomial has whole coefficients and x² + 2x − 1 has no rational root, so both are."
- Not wrong, but worth adding to the statement: S need not generate G, K need not be normal, the cosets must be Kg with the steps on the right, and nothing is claimed for −1.

## 2. Sz(8)

**The group.** 4 by 4 matrices over the field of 8 elements (x³ = x + 1), acting on the 65 points of the ovoid.
- 29,120 elements; orders 1:1, 2:455, 4:3640, 5:5824, 7:12480, 13:6720.
- An element of each of the orders 2, 5, 7, 13 with seven conjugates generates everything, so the group is simple (line T1).
- The field map x → x² on coordinates carries the group to itself, has order 3 and is not in the group.
- The involutions are all conjugate; 192 symmetries fix one.

**The list.** Every set is moved to one containing a fixed involution and reduced by those 192 symmetries.
- First kind: 15,596,035 sets in 195 classes; 186 classes generate (548 under conjugation alone; 15,346,240 sets).
- Second kind: 6,521,060 sets in 87 classes; 78 generate (234 under conjugation alone; 6,202,560 sets).
- Checks on the list: class sizes add up to C(455,3) and 455 × 14,332. Every generating class has 87,360, 43,680 or 29,120 sets. The non-generating counts agree with hand counts (for example 2080 × 35 sets inside the dihedral groups of 14).

**Verdict: 0 can be filled, 264 cannot, 0 undecided.** Each class is refused three times over, each time exactly.
- **Whole graph.** I take the polynomial mu of the graph modulo 33554383 and check directly that mu(A)e₀ ≡ 0. A number that is not a root of mu is not an eigenvalue. In 259 classes −1±√2 are not eigenvalues. In the other 5 they are (multiplicity 28), but −1 is not, and a filled graph has −1 as an eigenvalue because 1_A − 1_C is an eigenvector. A second prime, 33554239, agrees in all 264.
- **Lemma, K a Sylow 2-subgroup (64; 455 cosets).** det(M_K² + 2M_K − I) is not 0 modulo 2147483647 in all 264 classes, hence not 0.
- **Lemma, K the normaliser of an element of order 13 (52; 560 cosets).** The same, all 264.
- K of order 20 (1456 cosets) was tried on 14 classes only; it refused all 14.
- Controls: 3 is an eigenvalue in all 264 and −3 in none. In floating point one coset matrix has an eigenvalue within 0.00001 of −1+√2, so floating point alone would not do.

Reasons in the tables: n = neither −1±√2 nor −1 is an eigenvalue of the graph; r = −1±√2 are not, −1 is; m = −1±√2 are, −1 is not.

**First kind** (orders of ab, ac, bc, sorted):

| Orders | Classes | Under conjugation alone | Sets | Verdict |
|---|---|---|---|---|
| 2,5,7 | 1 | 3 | 87,360 | cannot (1 r) |
| 2,5,13 | 1 | 3 | 87,360 | cannot (1 r) |
| 2,7,7 | 1 | 3 | 87,360 | cannot (1 r) |
| 2,7,13 | 3 | 9 | 262,080 | cannot (3 r) |
| 2,13,13 | 1 | 3 | 87,360 | cannot (1 r) |
| 5,5,5 | 1 | 1 | 29,120 | cannot (1 m) |
| 5,5,7 | 5 | 15 | 393,120 | cannot (1 m, 2 r, 2 n) |
| 5,5,13 | 5 | 15 | 393,120 | cannot (1 r, 4 n) |
| 5,7,7 | 14 | 42 | 1,179,360 | cannot (4 r, 10 n) |
| 5,7,13 | 27 | 81 | 2,358,720 | cannot (4 r, 23 n) |
| 5,13,13 | 14 | 42 | 1,179,360 | cannot (2 r, 12 n) |
| 7,7,7 | 15 | 41 | 1,106,560 | cannot (2 r, 13 n) |
| 7,7,13 | 42 | 126 | 3,538,080 | cannot (1 m, 5 r, 36 n) |
| 7,13,13 | 42 | 126 | 3,538,080 | cannot (4 r, 38 n) |
| 13,13,13 | 14 | 38 | 1,019,200 | cannot (1 m, 1 r, 12 n) |
| Total | 186 | 548 | 15,346,240 | |

Not generating: (2,2,2) 3 classes, 2,275 sets; (5,5,5) 1, 14,560; (7,7,7) 2, 72,800; (13,13,13) 3, 160,160. That is 9 classes (17 under conjugation alone), 249,795 sets.

**Second kind** (order of x, order of ax):

| Orders | Classes | Under conjugation alone | Sets | Verdict |
|---|---|---|---|---|
| 4,5 | 2 | 6 | 174,720 | cannot (2 r) |
| 4,7 | 4 | 12 | 349,440 | cannot (4 r) |
| 4,13 | 2 | 6 | 174,720 | cannot (2 r) |
| 5,4 | 2 | 6 | 174,720 | cannot (2 n) |
| 5,5 | 2 | 6 | 174,720 | cannot (2 r) |
| 5,7 | 7 | 21 | 567,840 | cannot (3 r, 4 n) |
| 5,13 | 5 | 15 | 393,120 | cannot (5 n) |
| 7,4 | 4 | 12 | 349,440 | cannot (4 n) |
| 7,5 | 7 | 21 | 567,840 | cannot (7 n) |
| 7,7 | 14 | 42 | 1,135,680 | cannot (1 m, 1 r, 12 n) |
| 7,13 | 9 | 27 | 655,200 | cannot (9 n) |
| 13,4 | 2 | 6 | 174,720 | cannot (2 n) |
| 13,5 | 5 | 15 | 393,120 | cannot (5 n) |
| 13,7 | 9 | 27 | 655,200 | cannot (9 n) |
| 13,13 | 4 | 12 | 262,080 | cannot (1 r, 3 n) |
| Total | 78 | 234 | 6,202,560 | |

Not generating: (4,4) 5 classes, 129,220 sets; (5,2) 1, 14,560; (7,2) 1, 43,680; (7,7) 1, 87,360; (13,2) 1, 43,680. That is 9 classes (21 under conjugation alone), 318,500 sets.

Lines S1 to S7 (run 1); T1 to T6 and the 264 lines C, one per class (run 2).

## 3. Solvable groups

**The argument.** I find nothing missing.
- Hall's theorem is used rightly: the primes other than 7 give K of order |G|/7, and 7 does not divide it because 49 does not divide |G|.
- Galois' theorem is used rightly: G moves the 7 cosets as a quotient of G, hence solvable, taking any coset to any other, and 7 is prime.
- M_K is the sum of the three permutation matrices.
- A set that does not generate G is covered: the lemma does not need generation, and the check runs over all triples of images whatever they generate.
- A step that moves no coset is the identity, which is among the choices and puts 1s on the diagonal.

**The finite check, my way.** 8³ = 512 ordered choices for the first kind (120 without order) and 8 × 42 = 336 for the second: 848 in all, no zero determinant.
- Done twice in whole numbers: sympy (run 1, L5) and fraction-free elimination (run 2, M4).
- |det| takes the values 98, 4802, 6272, 6958, 307328, 14⁷ (first kind) and 98, 392, 686, 2744, 3038, 6272, 19208, 307328, 14⁷ (second kind).

**Solvable cannot be weakened to "has a subgroup of index 7 whose order 7 does not divide".**
- Over all permutations of 7 things (2,108,184 + 1,169,280 choices) the determinant is 0 for 73,920 first-kind and 105,840 second-kind choices (X1).
- In one piece, the zero cases generate groups of order 168, 2520 or 5040, never 7, 14, 21 or 42. The rest are in pieces of sizes 4+1+1+1, 4+2+1, 4+3 or 6+1.
- A filled example exists: PSL(2,7) × C2 with S = {tz, y, y⁻¹}, where t is an involution, y has order 7, ty has order 3 and z is the central involution. It has 336 points, multiplicities 20, 20, 29, and its subgroup of index 7 has order 48 (X2).

**The search.** No filling found.
- 82,572 sets generated a group of order 14m.
- 73,128 lack one of the three numbers.
- 9,418 have them and are not filled: 9,411 by the solver, 7 by the multiplicity bound of my first look (5, 5, 3).
- 26 are left undecided by these means: 4 on 4,032 points (solver 150 s), 1 on 5,040 (45 s), 5 on 10,752 (45 s), 14 on 21,504 and 2 on 43,008 (30 s). Their 7 by 7 determinants are 3038, 686, 6272, −98 or 6958, so the lemma refuses all 26, but that is your own argument.
- 1,640 drawn sets were not reached for want of time; 52,114 sets generated groups whose order is no multiple of 14.

**Groups tried** (137 ambient groups; the group tested is the one the set generates, 14 to 44,310 elements; all sets when few, otherwise 520 or 1,400 at random):
- D14, 7:6, AGL(1,8), AΓL(1,8).
- Each of D14, 7:6, 7:3, C7, AGL(1,8), AΓL(1,8) times each of C2, V4, C4, C8, S3, D8, D10, 5:4, D12, A4, S4, D16, D20, D24, GL(2,3), SL(2,3).
- D14 and 7:6 times each of S4×D16, S4×S3, GL(2,3)×D8, S4×D10, D16×D12, S4×V4, GL(2,3)×S3, D16×S3, S4×D8; AΓL(1,8) times S4×V4 and D16×S3.
- The maps y → ay + b modulo 29, 43, 71, 113, 127, 211: all second-kind sets up to conjugation whose multiplier has order divisible by 7.
- C2≀C7, C2≀D14, C2≀(7:3), C2≀(7:6), C3≀D14, AΓL(1,64), C2≀C7×S3, C2≀D14×S3, C2≀D14×V4, C2≀(7:6)×S3, C2≀D14×S4.
- Planned and not tried: the other seven triple products with AΓL(1,8).

**From the census.** For 274 of the 357 orders (151,585 graphs), 49 does not divide n and n is no multiple of 168, 420 or 1092, so every group of that order is solvable. My first-look count has no filled graph in any of those files; all its filled graphs sit at multiples of 168. This rests on that count and on the orders of the simple groups below 5000, taken from memory.

## 4. Sentences I would sign

1. "If Cay(G, S) can be filled, S any three non-identity elements closed under inverses, generating or not, and K is a subgroup whose order 7 does not divide, then −1+√2 and −1−√2 are eigenvalues of the matrix that counts, for cosets Kg and Kh, the s with Kgs = Kh, loops and repeated joins included."
   - What could still be wrong: nothing I can find in the proof. The weak point is narrow trials: all but 17 of the fillings tried were copied up from the Coxeter graph.

2. "No connected Cayley graph with three neighbours of Sz(8) can be filled. Its generating connection sets form 186 classes of the first kind and 78 of the second under conjugation and the field map (548 and 234 under conjugation alone), and each class is refused exactly, three times over."
   - What could still be wrong: all three tests read the same listing of the group and the same class representatives. An error there would pass through all of them; the size checks above are the guard.

3. "If G is solvable and 7 divides |G| and 49 does not, no Cayley graph of G with three neighbours can be filled; solvable is needed only for the way G moves the 7 cosets, and cannot be dropped."
   - What could still be wrong: the proof stands on the lemma and on Hall's and Galois' theorems, which I took as stated in the books and did not check by machine. My search does not confirm it independently for the 26 undecided sets.

## What I did not do

- I did not decide the 26 sets above without the lemma.
- I did not find the groups of the filled census graphs. A filled census graph at a multiple of 168 that is also a Cayley graph of a solvable group would escape the census check.
- I did not try solvable groups beyond the families listed, nor any above 44,310 elements.
- I did not print the orders of the subgroups generated by the non-generating sets of Sz(8).
- I did not measure memory.

A slip in a print-out: line M5 of run 2 ends with an empty list because its sample held no case in one piece; line X1 of run 3 has the full breakdown.

Running: three runs of 10.2, 13.1 and 2.7 minutes by the clock (25.9 in all), four processes each under `nice -n 15`, about 80 process-minutes together, each run with a timeout given to the harness.
