# The tail: every size above 200 by induction on the size (role L2 of the round "below", author b; a fresh instance, 3 December 2026)

**Proved here, on paper with three parts by programs of my own in exact integers and fractions: for every size r > 200, every multiset of r elements on every odd modulus has at most (1/4)·Z(r) bad signings outside "sum 0" if r is even, and at most (3/4)·M(r) bad signings, at most (11/20)·M(r) of them with a sum other than ±3, if r is odd; so β(m) ≤ (5/4)·c_m < 0.99736/√m < 1/√m for every even m > 200. GIVEN: R's Statements 1 to 4 with Remark O7 (the rules); T200's theorem in its form (I°), without the transferred lemma (the numbers of every size up to 200, file `numbers-200-circ.tsv`); N's Theorem N (a) (|N′(B)| ≤ 0.016281·Z(m) for every even m ≥ 202); L1's Lemma Uo (U(r) ≤ (0.190110 + 0.85/r)·M(r) for every odd r ≥ 201) and its facts on binomial coefficients (Statements 1 to 4); each with all that it is itself given. T200, N and L1 are texts as returned, not yet revised after their referees. NOT proved: any of the statements taken; that any bound is near the truth; the planner's thin form (with 0.03281 in the place of 0.016281 this proof does not close, part 7); nothing for sizes up to 200 (T200's). Read by nobody.**

## 0. In short

1. **The planner's Statement L holds in its wide form, with its constants Ū = 1/4, W̄ = 3/4, V̄ = 11/20,** with N's number 0.016281 (the plan asked for 0.02) and with T200's table without the transferred lemma. The proof is the plan's in three parts: (P1) every first split of every size from 201 to 602 by program, in integers (5932381 first splits; none above its bound); (P2) for m > 600 the heavy rows (the classes but the largest have at most 200 elements together), family by family: each of the 10199 families of each parity has a bound F(m) that is a sum of products of constants, numbers R(m, s) and ū(m − s), does not rise in steps of two, and is at most the constant at 601 (odd m) or 602 (even m), by program in exact fractions; (P3) for m > 600 the rows that are not heavy by hand, with the final arithmetic by program.
2. **Where the plan was wrong, and what I did** (part 8 has all of it).
   - *I9, the constant.* The plan bounds III in a row of one even and two odd classes that is not heavy by 0.69·c_x c_y c_z/c_m, with "(W̄² + 2W̄V̄ − V̄²)/2 + Ū·W̄² = 0.6849". That takes b ≤ (3/4)·M and os ≤ (11/20)·M for both odd classes, which holds above 200 only: in a row that is not heavy the smaller classes may have up to 200 elements, and the table has b(r)/M(r) = 0.8 at r = 5 and 7 and os(r)/M(r) = 0.584457 at r = 25 (above 3/4 at 5, 7, 9, 25, …, 31; above 11/20 at 25, …, 39). The constant that holds for all sizes is 0.776771. The inequality still holds, with a split that the plan left open ("needs a careful split in z"): z ≤ m/20 or not, and for z ≤ m/20 whether z or the even class is the smallest. Its least room is 0.010973 (the case (f′)2a).
   - *O3, what the bound 11/20 for os needs.* Not said in the plan: os ≤ (11/20)·M(m) holds only with Remark O7 in the rows (m − 2, 2) (without it that row is 0.567149 at 601) and with the clause of (O6) for the rows (a, c, 1) with odd a, c (without it the row (597,3,1) of 601 is 0.573902; with it its number of (O6) is 0.197651: `claims.out`). Both are in R's Statement 2. Of Remark O7 T200 says that without it "no X(m) and no b(r) changes in either statement" (every os(r) does) and that it "is needed nowhere" up to 200; here it carries the constant V̄.
   - *The statement.* "O(r) ≤ Ū·Z(r)" is not a statement about a multiset: in R, O(r), b(r), os(r) are "any number such that". The theorem below is stated for multisets, and the induction is run for the largest counts that occur (part 3.0); the numbers above 200 that the rows take are the integer parts of the bounds.
   - *I6 in the wide form* is right as the plan has it (A alone from 602 on), and so are I1 to I5, I7, I8, I10, O1, O2 in substance; I7, O2, O3 had no formula in the plan and have one here (kinds Eg, Ob, Oc, Od1, Od2, Oe).
3. **Least room** (part 6): even sizes: 0.010510, the heavy family of one large even class and two classes of eleven elements, at 602 (bound 0.239490; its limit is 0.235889, rounded up); next 0.010973, the hand estimate (f′)2a for rows of one even and two odd classes that are not heavy (the largest such row that I formed is 0.149699, at 10000); for 201 to 602 the largest row is 0.212567 of Z(m), at 206. Odd sizes: b: 0.044941 (the row (199,1,1) of 201: 0.705059); os: 0.038687 (the row (202,5) of 207: 0.511313).
4. **How far the numbers can move** (part 7): with all else held, the proof closes with ν up to 0.026791, with 6.95 in the place of the 0.85 of Lemma Uo, and with Ū down to 0.2392; (P1) was run again at each of these end values and holds. With N's number with the transferred lemma (0.011654) and T200's other file everything holds with more room. With 0.03281 it does not close.
5. **Tests** (part 5): my rule functions give T200's file at every one of the 183 sizes from 18 to 200 from the numbers of the smaller sizes (both files; 233836 first splits); every family function at 601 and 602 is at or above the integer row of the same first split (20398 rows; equal to within 0.000001 in seven of the eleven kinds); no family function rises in a step of two on 601 to 660; every row of every size from 603 to 800 and of 1000, 1001, 1400, 1401, 2000, 2001, and rows on a grid at 3800, 3801, 10000, 10001 by the integer program; every row of the three cases of (f′) at five sizes up to 3800, and those with z ≤ m/20 at 10000, each below the estimate of its case; the family functions at fourteen sizes up to 100001; my numbers with the planner's constants equal the planner's outputs where they are comparable.

*Times* (by command): the oldest file of this folder that still has its first stamp is `t_test.py`, stamped 00:41 UTC on 2026-12-03; this text was put together at 01:34 UTC on 2026-12-03.

## 1. Setting and words

As in R (`r/result.final.md`, part 1) and T200 (`t200/result.as-returned.md`, part 1): n odd, B a multiset of m elements of Z_n, signings, *bad at d*, *bad*; F_0(B) = "the signs add up to 0"; N(B) = the signings bad at some e | n prime to 3, N′(B) = N(B) \ F_0(B); the *first split* (the sizes of the classes modulo 3^j at the least j with more than one class; at most three classes); Z(r) = C(r, r/2) for even r and 0 for odd r; M(r) = C(r, ⌊r/2⌋); c_r = M(r)/2^r; R(m, t) = c_(m−t)/c_m for 0 ≤ t ≤ m − 1; β(m) the largest share of bad signings.

*The largest counts.* For a size r let **b\*(r)** be the largest number of bad signings of a multiset of r elements (over all odd n and all B; the numbers are at most 2^r), **O\*(r)** the largest number of bad signings outside F_0 (for odd r, O\*(r) = b\*(r)), **os\*(r)** (r odd) the largest number of bad signings with a sum other than ±3, **NP\*(r)** (r even) the largest |N′(B)|, **NU\*(r)** the largest |N(B)|. Each is a "number such that every multiset of r elements has at most …" in R's sense; os\*(r) ≤ O\*(r); b\*(r) ≤ Z(r) + O\*(r) and NU\*(r) ≤ Z(r) + NP\*(r) for even r.

*The table.* For r ≤ 200: **b_r, O_r, os_r, NP_r, NU_r** are the numbers of T200's theorem (I°): below 18 the numbers b(1), …, b(17), NP(2), …, NP(16), NU(1), …, NU(17), os(3), …, os(13) of T24's "Given" as T200 takes them, and os(15) = 3538, os(17) = 13072; from 18 to 200 the columns of `numbers-200-circ.tsv` (even: NP, X = b; odd: NU, b, os); O_r = b_r − Z(r) and NU_r = Z(r) + NP_r for even r, O_r = b_r for odd r. I write β_s = b_s/2^s, ζ_s = Z(s)/2^s, μ_s = NU_s/2^s, π_s = NP_s/2^s, pp(y, z) = PP(y, z)/2^(y+z) with R's PP formed from the table.

*The constants.* **ν̄ = 0.016281; Ū = 1/4; W̄ = 3/4; V̄ = 11/20; ū(r) = 0.190110 + 0.85/r** (odd r ≥ 201). For a size m > 600: R_s := R(m, s) and ū_s := ū(m − s) (used only when m − s is odd).

*A row* is a first split, written with its sizes sorted downwards, p ≥ q ≥ r for three classes; its *number* is what R's clause (Rows) (even m) or Statement 2 (odd m) gives for it. A row of a size m > 600 is **heavy** if its classes but the largest have together at most 200 elements (so the largest has more than 400). Units: Z(m) for even m, M(m) for odd m.

## 2. The theorem

**Theorem L (wide form).** *Given:*
- *(G1) R's Statement 4 (the Rules (R0) to (R6), (R4′), (R6″) for an even number of elements, with the clauses (Cover), (Rows), (os), (Halves)), Statement 1 (rule D, (D3)), Statement 2 ((O1) to (O6)) with Remark O7 (which rests on its Remark F4), and Statement 3 (|N(B)| ≤ U(r) for every odd r), each with what its "Given" names.*
- *(G2) T200's Theorem T200 (I°), (a) and (b), with all that it is given, so that for every r ≤ 200 the numbers b_r, os_r, NP_r, NU_r of part 1 are bounds for every multiset of r elements: b_r for 18 ≤ r ≤ 200 and os_r for 15 ≤ r ≤ 199 by its (a), (b); NP_r for 26 ≤ r ≤ 200 by its "Given" (3°) (sa's Theorem B (b)); NU_r for the odd r from 25 to 199 by R's Statement 3; all numbers below these by its "Given" (4) (the numbers of T24's "Given"). File `numbers-200-circ.tsv`, sha256 `6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3`, the hash that T200's text prints.*
- *(G3) N's Theorem N (a): for every even m ≥ 202, every odd n and every multiset B of m elements of Z_n, |N′(B)| ≤ ν°(202)·C(m, m/2) with ν°(202) < 0.016281.*
- *(G4) L1's Statement 6 (ii): U(r)/M(r) ≤ 0.190110 + 0.85/r for every odd r ≥ 201; and L1's Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4.*

*No numbered hypothesis.* Let n be odd and B a multiset of r > 200 elements of Z_n. Then:

- **(a) if r is even, B has at most (1/4)·Z(r) bad signings outside F_0(B)** (so at most (5/4)·Z(r) bad signings);
- **(b) if r is odd, B has at most (3/4)·M(r) bad signings, and at most (11/20)·M(r) bad signings with a sum other than ±3.**
- **(c) So β(m) ≤ (5/4)·c_m < (5/4)·√(2/π)/√m < 0.99736/√m < 1/√m for every even m > 200.** (And β(r) ≤ (3/4)·c_r for odd r > 200, which is not asked.)

With T200's (I°) (a) for the even sizes from 26 to 200: given (G1) to (G4), β(m) < 1/√m for every even m ≥ 26.

*With T200's other form (I\*)* (file `numbers-200-star.tsv`, given in addition the transferred lemma inside sa's Theorem B (a)) the same statement holds, by the same proof and the same programs (part 7); nothing in (a), (b), (c) changes.

## 3. The proof

### 3.0 The induction, and that the rules are monotone

In the words of part 1 the claim is: for r > 200, O\*(r) ≤ Ū·Z(r) (r even), b\*(r) ≤ W̄·M(r) and os\*(r) ≤ V̄·M(r) (r odd). Induction on the size m > 200; suppose the claim for every r with 200 < r < m.

*Numbers for every size below m, and for m.* For s ≤ 200 the table's numbers, bounds by (G2). For 200 < s < m: O_s := ⌊Ū·Z(s)⌋, b_s := Z(s) + O_s, NP_s := ⌊ν̄·Z(s)⌋, NU_s := Z(s) + NP_s (s even); b_s := O_s := ⌊W̄·M(s)⌋, os_s := ⌊V̄·M(s)⌋, NU_s := ⌊ū(s)·M(s)⌋ (s odd). These are bounds: O, b, os by the induction hypothesis (counts are whole numbers, so the integer part of a bound is a bound; all signings of sum 0 are bad, so b\* ≤ Z + O\*); NP by (G3) (s ≥ 202); NU of an odd s by R's Statement 3 and (G4) (s ≥ 201). For the size m itself: NP_m := ⌊ν̄·Z(m)⌋ or NU_m := ⌊ū(m)·M(m)⌋, bounds by the same. At every odd size os_s ≤ O_s: for s ≤ 200 asserted by program for the table (T200 asserts it too), above 200 because V̄ ≤ W̄. So the clause (os) of R's Statement 4 is met.

*The step.* Let B have m elements. If m is even, B falls under one sentence of R's clause (Cover), and by (Rows) the number of its bad signings outside F_0 is at most NP_m + (the row's number), formed with the numbers above: the row takes b, O, os of the classes (at most m − 1 elements), NP and NU of unions of two classes or of a class and one element (at most m − 1 elements), and NP_m; nothing of a size above m, and of the size m only NP_m; the sizes taken go down to 1 (a class of one element has b = 0; (R5) takes NU of a class and one element, down to NU of two elements). If m is odd, the same with R's Statement 2: at most NU_m + (the row's number) bad signings, and at most NU_m + (the number of (O6), with Remark O7) with a sum other than ±3. So the claim for m follows if, for every first split of m,

  **(even m) NP_m + row ≤ Ū·Z(m); (odd m) NU_m + row ≤ W̄·M(m) and NU_m + (the number of (O6)) ≤ V̄·M(m).  (\*)**

*Monotony.* Every number that a row takes enters its formula increasingly: the products and sums of (R2), (R5), (R6), (R6″), (O2), (O3), (O4), the t, u, δ of (R4), (R4′), (D3) (products, minima), and the integer parts (⌊x/2⌋ and the integer part of the whole expression of PP rise with what they take); PP(a, c) = ⌊O_a·O_c − (O_a − os_a)(O_c − os_c)/2⌋ rises with each of its four numbers as long as os ≤ O holds for the numbers put in (R, proof of (R3)); the number of (O6) for (a, c, 1) with odd a, c, 2⌊NU(a+1)/2⌋⌊NU(c+1)/2⌋ − 2·C(a, (a+1)/2)·C(c, (c+1)/2), rises with the two NU. So a row formed with larger numbers, or with the rounding left out (real numbers in the place of their integer parts, x/2 for ⌊x/2⌋), or with a term left out of a minimum, is not smaller. (P1) forms the rows exactly as R states them; (P2) and (P3) bound them from above in this way.

*The three parts.* (P1): (\*) for every first split of every m from 201 to 602, by program. (P2): (\*) for every heavy row of every m > 600. (P3): (\*) for every row of every m > 600 that is not heavy. (601 and 602 are covered twice.)

*Facts used* (L1's, by number): (1a) c_(2k−1) = c_(2k); (1c) c_(r+1) ≤ c_r, c_r ≤ 1/2; (1d) R(m, t) ≥ 1 and **R(m+2, t) ≤ R(m, t)** for 0 ≤ t ≤ m − 1; (2b) c_m < √(2/(πm)) for even m, and c_m·√m < √(2/π); (2c) R(m, t)² ≤ ⌈m/2⌉/⌈(m−t)/2⌉ ≤ (m+1)/(m−t), which is m/(m−t) for m, t even, m/(m−t+1) for m even and t odd, (m+1)/(m+1−t) for m odd and t even; (3b) |E| ≤ Z(x)·(Z(y+z) − Z(y)Z(z)) for three even classes; (3c) |E| ≤ M(x)·Z(y+z) for three odd classes and the sum of (O6) over |s| ≥ 3 is at most M(x)·(Z(y+z) − 2M(y)M(z)), any class standing as x; (4) c_a·c_b/c_(a+b) < √(2(a+b+1)/(π·a·b)). And one more, **(M) M(a)·M(b) ≤ M(a+b), that is c_a·c_b ≤ c_(a+b)**: the signings of a + b elements whose first a signs have the most frequent sum and whose last b signs have theirs are M(a)·M(b) signings with one sum, and at most M(a+b) signings of a + b elements have one given sum. (N's "Given" names this inequality as `root/one`'s; I did not open that text.)

### 3.1 (P1): the sizes 201 to 602

`p1run.py` forms, for every m from 201 to 602, every first split of m (one class; two classes a ≥ c ≥ 1; three classes x ≥ y ≥ z ≥ 1) and its number by R's rules as integers, with the numbers of 3.0, and tests (\*) in integers: 4·(NP_m + row) ≤ Z(m), and for odd m 4·(NU_m + row) ≤ 3·M(m) and 20·(NU_m + os number) ≤ 11·M(m) (as a comparison with the integer parts of the right sides, which is the same). The rules as formed (`l2lib.py`, functions `even_row`, `odd_row`, one branch for each first split, decided by the number of classes, by "a class of one element" and by the parities):
- even m: (m), (m − 1, 1): 0. Two even classes: b_a·b_c − Z(a)·Z(c). Two odd classes of at least three: PP(a, c). Three even classes: |E| (the exact sum over the even s ≠ 0) + (the bound for S′: the least of (R4), (R4′) and rule D) + b_x·b_y·b_z − Z(x)·Z(y)·Z(z). (a, c, 1): 2⌊NU(a+1)/2⌋⌊NU(c+1)/2⌋. One even class X and two odd classes Y, Z of at least three: min((R6), (R6″)) + Z(X)·PP(Y, Z) + O_X·O_Y·O_Z.
- odd m: (m), (m − 1, 1): 0. Two classes of at least two: b_a·b_c, and for os b_c·os_a if the even class c has two or four elements (Remark O7). Three odd classes of at least three: |E| + S′ + b_x·b_y·b_z, and for os the sum over |s| ≥ 3 in the place of |E|. One odd class X of at least three and two even classes: min((R6), (R6″)) + b_x·b_y·b_z. (a, c, 1) with odd a, c: min((R5), |E| + S′), and for os min(S′, (R5) − 2·C(a, (a+1)/2)·C(c, (c+1)/2)); with even a, c: min((R5), min((R6), (R6″)) with X the single element).

**Result** (`p1-circ-201-602.out`): 5932381 first splits of the sizes 201 to 602; rows that fail: 0. The largest share of each kind, with its size and row (2e, 2o, 3e: two even, two odd, three even classes; ac1: (a, c, 1) of an even size; e2o: one even and two odd classes; R1: (m), (m − 1, 1); O1 to O5 as R's (O1) to (O5); "/os": the number of (O6)):

| kind | largest share | at the size | row |
|---|---|---|---|
| 2e | 0.141897 | 204 | (202,2) |
| 2o | 0.186690 | 206 | (201,5) |
| 3e | 0.212567 | 206 | (202,2,2) |
| O1 | 0.194339 | 201 | (201,) |
| O1/os | 0.194339 | 201 | (201,) |
| O2 | 0.571145 | 203 | (201,2) |
| O2/os | 0.511313 | 207 | (202,5) |
| O3 | 0.564420 | 207 | (201,3,3) |
| O3/os | 0.309280 | 201 | (175,13,13) |
| O4 | 0.481222 | 205 | (201,2,2) |
| O4/os | 0.481222 | 205 | (201,2,2) |
| O5 | 0.705059 | 201 | (199,1,1) |
| O5/os | 0.206668 | 201 | (194,6,1) |
| R1 | 0.016281 | 602 | (602,) |
| ac1 | 0.113451 | 202 | (200,1,1) |
| e2o | 0.195248 | 602 | (576,13,13) |

(The rows of one even and two odd classes rise with m on this range, 0.195248 at 602: the term NP(y+z)·2^x of (R6″); beyond 602 they are bounded by (R6) alone, kind Ef below.)

### 3.2 (P2): the heavy rows of the sizes above 600

Let m > 600 and let the row be heavy: its small classes have together t ≤ 200 elements, its largest class has m − t > 400 elements, and every union of the largest class with a small class or with one element has more than 400. So every number of the row is either a table number (of a small class, of the union of the two small classes, of a small class and one element) or a number of 3.0 for a size m − s with s ∈ {0, t, the size of a small class}. In units of M(m), for 0 ≤ s ≤ 200:

  M(m − s) = (R_s/2^s)·M(m). So, in units of M(m), the numbers of 3.0 for a size m − s > 200 are: for an even m − s: Z = R_s/2^s, O ≤ Ū·R_s/2^s, b ≤ (1+Ū)·R_s/2^s, NP ≤ ν̄·R_s/2^s, NU ≤ (1+ν̄)·R_s/2^s; for an odd m − s: M = R_s/2^s, b = O ≤ W̄·R_s/2^s, os ≤ V̄·R_s/2^s, NU ≤ ū_s·R_s/2^s. And 2^(m−s) = (2^(−s)/c_m)·M(m), which rises with m.

**Each family function below is a sum of products of non-negative constants, of numbers R_s and of numbers ū_s, and of minima of such; by (1d) R(m+2, s) ≤ R(m, s), and ū(m + 2 − s) < ū(m − s); so F(m + 2) ≤ F(m) for every m > 600 of the parity of the kind, and F(m) ≤ F(602) for even m ≥ 602, F(m) ≤ F(601) for odd m ≥ 601.** (The fall is in steps of two; a kind lives at one parity of m, so one start for each kind suffices: 602 for the six even kinds, 601 for the five odd kinds.) Terms that rise with m are left out of the minima in which they stand: t_X (the product of two numbers of large pairs), NP(y+z)·2^x in δ and in (R6″) for a large x, ⌊NU(x+z)/2⌋ for a large x + z in (R6). The constants are non-negative because b_s ≥ Z(s) and Z(y+z) ≥ Z(y)Z(z), Z(y+z) ≥ 2M(y)M(z) (odd y, z: the terms s = ±1 of (3a)).

*The bound S̄(y, z) for S′* (three classes of one parity: the large X and Y, Z of sizes y ≥ z, t = y + z; from (D3), (R4), (R4′) with NP of x + y, x + z at most ν̄·Z and NP_t of the table):
  a_X = ν̄·min(c_z·R_z, c_y·R_y) [NP(x+y)·M(z), NP(x+z)·M(y)]; τ_Y = ν̄·R_z·NP_t/2^(z+1), τ_Z = ν̄·R_y·NP_t/2^(y+1) [t_Y, t_Z]; a_Y = min(τ_Y, ν̄·c_z·R_z, π_t·R_t), a_Z = min(τ_Z, ν̄·c_y·R_y, π_t·R_t) [u_Y, u_Z; π_t·R_t is NP(y+z)·M(x)]; d = ν̄·min(R_z, R_y) [δ];
  **S̄ = min(a_X + a_Y + a_Z + min(τ_Y, τ_Z, d), τ_Y + a_X + a_Z, τ_Z + a_X + a_Y).**

*The cap A(y, z) for II* (the large class X of one parity, Y, Z of the other, y ≥ z; from (R6): NU(x+y)·min(M(z) + ⌊NP(y+z)/2⌋, 2^z) and the same with Y, Z exchanged): k_s = min(1, (M(s) + NP_t/2)/2^s), **A = min(ū_z·k_z·R_z, ū_y·k_y·R_y)**.

*The bound J(x, z) for II when the large class Y has the parity of the small class Z* (x the small class of the other parity, t = x + z; NU_t of the table, NU(x+y) ≤ ū_z·M(m−z), NP(y+z) ≤ ν̄·Z(m−x)): from (R6) in the order (Y, Z): NU(x+y)·min(⌊NU_t/2⌋, 2^z); in the order (Z, Y): NU_t·(M(y) + NP(y+z)/2); from (R6″): min(NU(x+y)·M(z), NU_t·M(y)) + NP(y+z)·2^x:
  **J = min( ū_z·min(1, NU_t/2^(z+1))·R_z,  μ_t·R_t + (NU_t/2^(x+1))·ν̄·R_x,  min(ū_z·c_z·R_z, μ_t·R_t) + ν̄·R_x ).**

**Even m ≥ 602, unit Z(m), bound Ū** (the planner's inequality in brackets):

| kind | the row | F(m) | where it comes from |
|---|---|---|---|
| Ea [I1] | (m), (m − 1, 1) | ν̄ | (R1) |
| Eb [I2] | (m − c, c), c even, 2 ≤ c ≤ 200 | ν̄ + ((1+Ū)·β_c − ζ_c)·R_c | (R2): b(a)·b_c − Z(a)·Z(c) |
| Ec [I3] | (m − c, c), c odd, 3 ≤ c ≤ 199 | ν̄ + ((W̄+V̄)·β_c + (W̄−V̄)·os_c/2^c)/2·R_c | (R3): PP(a, c) ≤ M(a)·(W̄·b_c − (W̄−V̄)(b_c − os_c)/2) |
| Ed [I4] | three even, y ≥ z ≥ 2, y + z = t ≤ 200 | ν̄ + (ζ_t − 2ζ_yζ_z + (1+Ū)·β_yβ_z)·R_t + S̄(y, z) | (3b) for |E|; (R2); S̄ |
| Ee [I5] | (m − 1 − c, c, 1), 1 ≤ c ≤ 199 | ν̄ + ū_c·μ_(c+1)·R_c (c odd);  ν̄ + (1+ν̄)·μ_(c+1)·R_c (c even) | (R5) ≤ NU(m−c)·NU_(c+1)/2 |
| Ef [I6] | large even class, y ≥ z ≥ 3 odd, y + z = t ≤ 200 | ν̄ + A(y, z) + (pp(y, z) + Ū·β_yβ_z)·R_t | (R6) for II; III ≤ Z(x)·PP(y, z) + O(x)·b_y·b_z |
| Eg [I7] | large odd class, x even ≥ 2, z odd ≥ 3, x + z = t ≤ 199 | ν̄ + J(x, z) + (ζ_x·((W̄+V̄)·β_z + (W̄−V̄)·os_z/2^z)/2 + (β_x − ζ_x)·W̄·β_z)·R_t | J; III ≤ Z(x)·PP(y, z) + O_x·O(y)·b_z with y large |

**Odd m ≥ 601, unit M(m), bounds W̄ for the row and V̄ for the number of (O6)** (ū_0 = ū(m)):

| kind | the row | F(m) for the row | F(m) for os, where it differs |
|---|---|---|---|
| Oa [O2] | (m), (m − 1, 1) | ū_0 | |
| Ob [O2, O3] | (m − c, c), 2 ≤ c ≤ 200 | ū_0 + W̄·β_c·R_c (c even);  ū_0 + (1+Ū)·β_c·R_c (c odd) | c = 2, 4: ū_0 + V̄·β_c·R_c (Remark O7) |
| Oc | three odd, y ≥ z ≥ 3, y + z = t ≤ 200 | ū_0 + ζ_t·R_t + S̄(y, z) + W̄·β_yβ_z·R_t | ζ_t − 2c_yc_z in the place of ζ_t ((3c)) |
| Od1 | large odd class, y ≥ z ≥ 2 even, t ≤ 200 | ū_0 + A(y, z) + W̄·β_yβ_z·R_t | |
| Od2 | large even class, x odd ≥ 3, z even ≥ 2, x + z = t ≤ 199 | ū_0 + J(x, z) + (1+Ū)·β_xβ_z·R_t | |
| Oe [O1] | (m − 1 − c, c, 1), 1 ≤ c ≤ 199 | ū_0 + (1+ν̄)·μ_(c+1)·R_c (c odd);  ū_0 + ū_c·μ_(c+1)·R_c (c even) | c odd: ū_0 + (π_(c+1) + ν̄·μ_(c+1))·R_c |

*Derivations, line by line.* In each, "large" numbers are replaced as in the display above and the unit is divided out.
- Eb: (Z(a) + O(a))·b_c − Z(a)·Z(c) ≤ Z(a)·((1+Ū)·b_c − Z(c)), a = m − c, and Z(a)/Z(m) = R_c/2^c.
- Ec: a = m − c is odd and large: O(a) ≤ W̄·M(a), os(a) ≤ V̄·M(a); PP(a, c) ≤ M(a)·(W̄·b_c − (W̄ − V̄)(b_c − os_c)/2) = M(a)·((W̄+V̄)·b_c + (W̄−V̄)·os_c)/2 (monotony; os_c ≤ b_c).
- Ed: |E| ≤ Z(x)·(Z(t) − Z(y)Z(z)) by (3b) with the large class as x; (R2) ≤ Z(x)·((1+Ū)·b_y·b_z − Z(y)Z(z)); S′ ≤ S̄: (D3), (R4), (R4′) without the terms that hold t_X, and δ without NP(y+z)·2^x.
- Ee: (R5) ≤ NU(a+1)·NU(c+1)/2 with a + 1 = m − c large; for odd c it is odd (NU ≤ ū_c·M(m−c)), for even c even (NU ≤ (1+ν̄)·Z(m−c)); NU_(c+1)/2^(c+1) = μ_(c+1). For c = 1: ν̄ + ū(m−1)/2.
- Ef: II ≤ (R6) ≤ min over the two orders of NU(x+y)·min(M(z) + NP(y+z)/2, 2^z), with x + y = m − z odd and large; III \ F_0 ≤ Z(x)·PP(y, z) + O(x)·O_y·O_z ≤ Z(x)·(PP(y, z) + Ū·b_y·b_z). ((R6″) is not used here: its term NP(y+z)·2^x is π_t/c_m in units of Z(m) and rises like √m.)
- Eg: the large class is odd; II ≤ J; PP(y, z) ≤ M(y)·((W̄+V̄)·b_z + (W̄−V̄)·os_z)/2 as in Ec; O_x·O(y)·O_z ≤ (b_x − Z(x))·W̄·M(y)·b_z; M(y)/Z(m) = R_t/2^t.
- Ob: (O2): b(a)·b_c with a = m − c odd (≤ W̄·M(a)) or even (≤ (1+Ū)·Z(a)); for c = 2, 4 Remark O7: b_c·os(a) ≤ b_c·V̄·M(a).
- Oc: (O3) with |E| ≤ M(x)·Z(t) and the sum over |s| ≥ 3 at most M(x)·(Z(t) − 2M(y)M(z)) ((3c) with the large class as x); S′ ≤ S̄ as in Ed (the pairs x + y, x + z are even and large, M(z)/2^z = c_z); III ≤ W̄·M(x)·b_y·b_z.
- Od1: (O4) with X the large odd class: II ≤ (R6) ≤ A(y, z); III ≤ W̄·M(x)·b_y·b_z.
- Od2: (O4) with a small odd X of at least three and the large even class as Y: II ≤ J(x, z); III ≤ b_x·(1+Ū)·Z(y)·b_z.
- Oe: (O5): (R5) ≤ NU(m − c)·NU_(c+1)/2; for odd c, m − c is even; for os and odd c the number of (O6) is at most (NU(a+1)·NU_(c+1) − Z(a+1)·Z(c+1))/2 (because 2·C(a, (a+1)/2) = Z(a+1)), which is (Z(a+1)·NP_(c+1) + NP(a+1)·NU_(c+1))/2 ≤ Z(m−c)·(NP_(c+1) + ν̄·NU_(c+1))/2. For c = 1 the row is ū(m) + (1+ν̄)·(m+1)/(2m), the planner's O1.

**The cover of the heavy rows.** A heavy first split of m > 600 other than (m), (m − 1, 1) is: two classes with c ≤ 200 (Eb, Ec for even m by the parity of c; Ob for odd m); or three classes with q + r ≤ 200, and then: r = 1 (Ee, Oe, with c = q ≤ 199); all three of the parity of m (Ed, Oc); or one class of the parity other than the two others, each of at least two, and then the largest class p > 400 is either that class (Ef, Od1) or not (Eg, Od2). `cover_check.py` asserts at 601, 602, 1001, 1002, 2401, 2402 that the families stand for pairwise different first splits, that these are exactly the heavy first splits other than (m), (m − 1, 1), and that the rule which the integer program finds for each is the one of its kind.

**Result at the two starts** (`p2-circ-601-602.out`; exact fractions; "largest" is the largest F over the families of the kind, rounded up):

```
m = 601	Ob	families: 199	largest: 0.567149	at (2,)	row (599,2)	largest (family function - integer row)/unit: 0.000001 at (90,)
m = 601	Ob/os	families: 199	largest: 0.505593	at (5,)	row (596,5)
m = 601	Oc	families: 2450	largest: 0.558828	at (3, 3)	row (595,3,3)	largest (family function - integer row)/unit: 0.003864 at (101, 99)
m = 601	Oc/os	families: 2450	largest: 0.305212	at (13, 13)	row (575,13,13)
m = 601	Od1	families: 2500	largest: 0.475574	at (2, 2)	row (597,2,2)	largest (family function - integer row)/unit: 0.164910 at (100, 100)
m = 601	Od1/os	families: 2500	largest: 0.475574	at (2, 2)	row (597,2,2)
m = 601	Od2	families: 4851	largest: 0.413787	at (5, 2)	row (594,5,2)	largest (family function - integer row)/unit: 0.000001 at (195, 4)
m = 601	Od2/os	families: 4851	largest: 0.413787	at (5, 2)	row (594,5,2)
m = 601	Oe	families: 199	largest: 0.700511	at (1,)	row (599,1,1)	largest (family function - integer row)/unit: 0.000001 at (199,)
m = 601	Oe/os	families: 199	largest: 0.203556	at (6,)	row (594,6,1)
# m = 601: families 10199; above the bound (Wbar = 3/4, os: Vbar = 11/20): 0; held against the integer rows: 10199; seconds 1.1
m = 602	Eb	families: 100	largest: 0.141489	at (2,)	row (600,2)	largest (family function - integer row)/unit: 0.000001 at (90,)
m = 602	Ec	families: 99	largest: 0.185594	at (5,)	row (597,5)	largest (family function - integer row)/unit: 0.000001 at (103,)
m = 602	Ed	families: 2500	largest: 0.212561	at (2, 2)	row (598,2,2)	largest (family function - integer row)/unit: 0.003936 at (100, 100)
m = 602	Ee	families: 199	largest: 0.112044	at (1,)	row (600,1,1)	largest (family function - integer row)/unit: 0.000001 at (199,)
m = 602	Ef	families: 2450	largest: 0.239490	at (11, 11)	row (580,11,11)	largest (family function - integer row)/unit: 0.164650 at (101, 99)
m = 602	Eg	families: 4851	largest: 0.144422	at (4, 3)	row (595,4,3)	largest (family function - integer row)/unit: 0.000001 at (196, 3)
# m = 602: families 10199; above the bound (Ubar = 1/4): 0; held against the integer rows: 10199; seconds 1.0
# RESULT: no family function above its bound at the sizes 601 602
```

So for every m > 600 every heavy row meets (\*): even m: at most 0.239490 ≤ 1/4; odd m: at most 0.700511 ≤ 3/4 and 0.505593 ≤ 11/20.

### 3.3 (P3): the rows of the sizes above 600 that are not heavy

Let m > 600 (so m ≥ 602 if even, m ≥ 601 if odd), and let the row not be heavy: two classes with c ≥ 201; or three classes p ≥ q ≥ r with q + r ≥ 201 (for r = 1: q ≥ 200). Then p ≥ m/3 > 200, and every two classes have together at least 201 elements, so every union of two classes is a size above 200: NP of it is at most ν̄·Z, NU of it at most ū(201)·M if it is odd.

*Constants for all sizes* (`p3-circ.out`): θ\* := the largest b_s/Z(s) over the even s ≤ 200 and 5/4: the table's largest is 1.249170, at 40, so **θ\* = 5/4**; **w\* = 0.8** (the largest b_s/M(s) over the odd s, at 5 and 7; above 200: 3/4); **v\* = 0.584457** rounded up (the largest os_s/M(s), at 25; above 200: 11/20). So for every size: b_s ≤ θ\*·Z(s), O_s ≤ (θ\* − 1)·Z(s) (s even); b_s = O_s ≤ w\*·M(s), os_s ≤ v\*·M(s) (s odd), v\* ≤ w\*.

*Two estimates.* **(K)** For a ≥ c ≥ c_0 with a + c = n ≥ n_0 ≥ 2c_0: c_a·c_c/c_n < √(2(n+1)/(π·a·c)) ≤ √(2(n_0+1)/(π·c_0·(n_0 − c_0))) =: K(n_0, c_0). ((4); a·c ≥ c_0·(n − c_0) because c ↦ c(n − c) rises on [0, n/2]; (n+1)/(n − c_0) falls with n.) **(G)** For p ≥ q ≥ r with p + q + r = m ≥ m_0 and q + r ≥ s_0 (3s_0 ≤ 2m_0): c_p·c_q·c_r/c_m ≤ c_p·c_(q+r)/c_m < √(2(m+1)/(π·p·(q+r))) ≤ √(2/(π·G(m_0, s_0))), G(m_0, s_0) := min(s_0·(m_0 − s_0), 2m_0²/9)/(m_0 + 1). ((M), then (4); q + r lies between s_0 and 2m/3, and s ↦ s(m − s) is concave, so p·(q+r) ≥ min(s_0·(m − s_0), 2m²/9); both divided by m + 1 rise with m.)

**Even m ≥ 602.**
- **(b′) [I10] two even classes a ≥ c ≥ 202.** Both are above 200: row ≤ ((1+Ū)² − 1)·Z(a)Z(c), in units ((1+Ū)² − 1)·c_a c_c/c_m < (9/16)·K(602, 202).
- **(c′) [I10] two odd classes a ≥ c ≥ 201.** PP(a, c) ≤ M(a)M(c)·(W̄² + 2W̄V̄ − V̄²)/2, in units < ((W̄² + 2W̄V̄ − V̄²)/2)·K(602, 201).
- **(d′) [I8] three even classes, q + r ≥ 202.** |E| ≤ Z(p)·(Z(q+r) − Z(q)Z(r)) ((3b) with x = p) and (R2) ≤ (θ\*³ − 1)·Z(p)Z(q)Z(r) with θ\*³ = 125/64 < 2: together at most Z(p)·Z(q+r), in units c_p·c_(q+r)/c_m < √(2/(π·G(602, 202))). S′ ≤ u_P + u_Q + u_R + δ ((D3)): u_P ≤ NP(p+q)·M(r), u_Q ≤ NP(p+q)·M(r), u_R ≤ NP(p+r)·M(q), each at most ν̄·Z(m) by (M) (the pairs p + q, p + r are above 200); δ ≤ NP(p+q)·2^r ≤ ν̄·Z(m−r)·2^r = ν̄·R(m, r)·Z(m), and R(m, r)² ≤ m/(m − r) ≤ 3/2 (r ≤ m/3). So S′ ≤ ν̄·(3 + √(3/2)) in units.
- **(e′) [I5] (a, c, 1), a ≥ c ≥ 200.** (R5) ≤ NU(a+1)·NU(c+1)/2; a + 1 and c + 1 are at least 201, one even and one odd, with the sum m + 1: at most (1+ν̄)·ū(201)·M(a+1)M(c+1)/2, in units (1+ν̄)·ū(201)·c_(a+1)c_(c+1)/c_m ≤ (1+ν̄)·ū(201)·c_(a+1)c_(c+1)/c_(m+1) < (1+ν̄)·ū(201)·K(603, 201) ((1c)).
- **(f′) [I9] one even class x ≥ 2 and two odd classes y ≥ z ≥ 3.** III \ F_0 ≤ Z(x)·PP(y, z) + O_x·O_y·O_z ≤ K3·Z(x)M(y)M(z), **K3 := (w\*² + 2w\*v\* − v\*²)/2 + (θ\* − 1)·w\*² = 0.776771** (PP by monotony with O ≤ w\*·M, os ≤ v\*·M); in units K3·Π, Π := c_x c_y c_z/c_m.
  - *(f′)1: z > m/20.* II ≤ (R6″) ≤ NU(x+y)·M(z) + NP(y+z)·2^x. First term: x + y = m − z is odd and at least 201: at most ū(201)·c_(m−z)c_z/c_m < ū(201)·√(2(m+1)/(π·z·(m−z))), and z·(m − z) > 19m²/400 (m/20 < z < m/2), so it is below ū(201)·√(800·603/(19π·602²)) (falling in m). Second term: y + z is even and at least 201, so at least 202: ν̄·Z(y+z)·2^x = ν̄·R(m, x)·Z(m), and R(m, x)² ≤ m/(m − x) = m/(y + z) < 10 (y + z ≥ 2z > m/10). III: Π < √(2/(π·G(602, 201))) by (G).
  - *(f′)2a: z ≤ m/20 and z ≤ x* (z is a smallest class). II ≤ (R6) ≤ NU(x+y)·2^z ≤ ū(m−z)·R(m, z)·Z(m); R(m, z)² ≤ m/(m − z + 1) < 20/19; m − z ≥ 19m/20 > 571, so ū(m − z) ≤ ū(571). III: the two other classes have at least z and, with z, at least 201, so each has at least 101; with n = x + y = m − z ≥ 572: Π = c_z·(c_x c_y/c_n)·R(m, z) < (3/8)·√(2(n+1)/(π·x·y))·√(20/19) ≤ (3/8)·√(2·573/(π·101·471))·√(20/19) (c_z ≤ c_3 = 3/8; x·y ≥ 101·(n − 101); (n+1)/(n − 101) falls with n).
  - *(f′)2b: z ≤ m/20 and x < z* (the even class is the smallest). Then x + z ≥ 201 and z > x give z ≥ 101, so m ≥ 2020. II ≤ (R6″) ≤ NU(x+z)·M(y) + NP(y+z)·2^x. First term: x + z is odd and at least 201: at most ū(201)·c_(x+z)·c_y/c_m < ū(201)·√(2(m+1)/(π·(x+z)·y)) ((4)), and (x+z)·y ≥ 201·(m − 201) (201 ≤ x + z < m/10), so it is below ū(201)·√(2·2021/(π·201·1819)) (falling in m). Second term: ν̄·R(m, x)·Z(m) as in (f′)1, with R(m, x)² ≤ m/(m − x) < 20/19 (x < z ≤ m/20). III: Π = c_x·c_z·R(m, x+z) with c_x ≤ 1/2, c_z ≤ c_101 = c_102 < √(2/(102π)) ((1a), (2b)), and R(m, x+z)² ≤ (m+1)/(m − x − z) < (10/9)·(2021/2020) (x + z < 2z ≤ m/10). (A first form of this case took II ≤ ū(m−z)·R(m, z) from (R6), as in 2a; it holds too, with 0.244136 in the place of 0.076865: the line of information in `p3-circ.out`.)

**Odd m ≥ 601** (every bound is below V̄ = 11/20, so the row and the number of (O6), which is not larger, are both covered):
- **(O2′) two classes a > c ≥ 201.** Both above 200, one even, one odd: b(a)·b(c) ≤ (1+Ū)·W̄·M(a)M(c), in units < (15/16)·K(601, 201); with ū(m) ≤ ū(601).
- **(O3′) three odd classes of at least three, q + r ≥ 202.** |E| ≤ M(p)·Z(q+r) ((3c)), in units < √(2/(π·G(601, 202))); III ≤ W̄·w\*²·M(p)M(q)M(r) (p > 200), in units W̄·w\*²·Π with Π below the same root; S′ ≤ ν̄·(3 + R(m, r)) as in (d′), with R(m, r)² ≤ (m+1)/(m − r) ≤ (3/2)·(602/601).
- **(O4′) one odd class x ≥ 3 and two even classes y ≥ z ≥ 2.** III ≤ w\*·θ\*²·M(x)Z(y)Z(z), in units < w\*·θ\*²·√(2/(π·G(601, 201))). II: *if z ≤ m/4:* (R6) ≤ NU(x+y)·2^z ≤ ū(m−z)·R(m, z)·M(m), R(m, z)² ≤ (m+1)/(m + 1 − z) < (4/3)·(602/601), ū(m − z) ≤ ū(451); *if z > m/4:* (R6″) ≤ NU(x+y)·M(z) + NP(y+z)·2^x ≤ ū(201)·c_(m−z)c_z/c_m + ν̄·R(m, x), with c_(m−z)c_z/c_m < √(32·602/(3π·601²)) (z·(m − z) > 3m²/16) and R(m, x)² ≤ (m+1)/(y + z) < 2·602/601 (y + z ≥ 2z > m/2, so y + z is even and above 200).
- **(O5′) (a, c, 1), a ≥ c ≥ 200.** (R5) ≤ NU(a+1)·NU(c+1)/2 with a + 1, c + 1 ≥ 201 of one parity: at most (1+ν̄)²·M(a+1)M(c+1)/2 (for odd sizes ū(201)² < (1+ν̄)²), in units (1+ν̄)²·c_(a+1)c_(c+1)/c_(m+1) < (1+ν̄)²·K(602, 201) (c_(m+1) = c_m for odd m, (1a)).

**The cover of the rows that are not heavy:** two classes: (b′), (c′) by the parity of c for even m, (O2′) for odd m; three classes with r = 1: (e′), (O5′); all three of the parity of m: (d′), (O3′); otherwise (f′) with its three cases, or (O4′) with its two. (`cover_check.py` counts the first splits of each case at six sizes and asserts that the cases with the heavy rows and (m), (m − 1, 1) are all first splits; the case (f′)2b occurs from 2020 on.)

**The final arithmetic** (`p3consts.py`, `p3-circ.out`; exact fractions, every square root rounded up, π taken as 3.14159):

```
# P3 constants; table circ; nu = 16281/1000000, Ubar = 1/4, ubar(r) = 19011/100000 + 17/20/r
largest b(r)/Z(r), even r <= 200: 1.249170 at r = 40
largest b(r)/M(r), odd r <= 199: 0.800000 at r = 7
largest os(r)/M(r), odd r <= 199: 0.584457 at r = 25
theta* = 1.250000, w* = 0.800000, v* = 0.584457 (over all sizes: the table up to 200, the hypothesis beyond)
even r <= 200 with O(r) > Ubar*Z(r): []
odd r <= 199 with b(r) > Wbar*M(r): [5, 7, 9, 25, 27, 29, 31]
odd r <= 199 with os(r) > Vbar*M(r): [25, 27, 29, 31, 33, 35, 37, 39]
K3 = (w*^2 + 2 w* v* - v*^2)/2 + (theta* - 1) w*^2 = 0.776771
--- even m >= 602, rows that are not heavy; unit Z(m); bound Ubar
(b')     0.055053 <= Ubar = 0.250000 : holds   (room 0.194948)
(c')     0.053721 <= Ubar = 0.250000 : holds   (room 0.196280)
(d')     0.154106 <= Ubar = 0.250000 : holds   (room 0.095895)
(e')     0.029906 <= Ubar = 0.250000 : holds   (room 0.220095)
(f')1    0.150417 <= Ubar = 0.250000 : holds   (room 0.099584)
(f')2a   0.239028 <= Ubar = 0.250000 : holds   (room 0.010973)
(f')2b   0.076865 <= Ubar = 0.250000 : holds   (room 0.173136)
         ((f')2b in its first form, with II <= ubar(1919)*sqrt(20/19) from (R6): 0.244136; not used)
--- odd m >= 601, rows that are not heavy; unit M(m); bound Vbar (so Wbar as well)
(O2')    0.256251 <= Vbar = 0.550000 : holds   (room 0.293750)
(O3')    0.362591 <= Vbar = 0.550000 : holds   (room 0.187410)
         (O4'): II <= 0.221881 (z <= m/4) or 0.037664 (z > m/4)
(O4')    0.499779 <= Vbar = 0.550000 : holds   (room 0.050222)
(O5')    0.262803 <= Vbar = 0.550000 : holds   (room 0.287198)
--- the rows (m), (m-1,1): nu <= Ubar: True; ubar(201) = 0.194339 <= Vbar: True
(1 + Ubar)*sqrt(2/pi) < 0.99736
RESULT: every estimate of (P3) holds
```

So every row of every size above 600 that is not heavy meets (\*). With (P1) and (P2): the induction step holds at every m > 200. ∎ (a), (b).

### 3.4 The consequence (c)

For even m > 200 a multiset of m elements has at most Z(m) + (1/4)·Z(m) bad signings, so β(m) ≤ (5/4)·Z(m)/2^m = (5/4)·c_m, and c_m·√m < √(2/π) ((2b)); (5/4)·√(2/π) < 0.99736 (`p3-circ.out`, last line but one; `claims.out`). ∎

## 4. What is by program, with the outputs named

All programs are in this folder, written by me, run one at a time through `cap2g.sh`; integers and fractions only (no floating point in any comparison; decimals are printed rounded up). `l2lib.py`: reading of T200's file (and of the lines of T200's `inputs200.out` with the numbers below 18; the lists NP, NU, os are asserted against the lists printed in T200's theorem, the odd b(5), …, b(17) against R's exact values); the numbers of 3.0; R's rules as integer formulas; the family functions.
- **(P1)** `p1run.py 201 602 circ` → `p1-circ-201-602.out`: every first split of every size from 201 to 602 (5932381), (\*) in integers; one line a size with the largest row of each kind.
- **(P2)** `p2run.py circ exact 601 602` → `p2-circ-601-602.out`: the 10199 family functions of each parity in exact fractions at the two starts; each also held against the integer row of (P1) for the same first split (it must not be below it: an assertion).
- **(P2), the cover** `cover_check.py` → `cover_check.out`:

```
m = 601: first splits 30401; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 20200: (O2') 100, (O3') 5000, (O4') z <= m/4 9725, (O4') z > m/4 5274, (O5') 101
m = 602: first splits 30502; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 20301: (b') 50, (c') 51, (d') 5050, (e') 101, (f')1 13530, (f')2a 1519
m = 1001: first splits 84001; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 73800: (O2') 300, (O3') 18300, (O4') z <= m/4 39399, (O4') z > m/4 15500, (O5') 301
m = 1002: first splits 84169; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 73968: (b') 150, (c') 151, (d') 18417, (e') 301, (f')1 47425, (f')2a 7524
m = 2401: first splits 481601; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 471400: (O2') 1000, (O3') 117350, (O4') z <= m/4 262349, (O4') z > m/4 89700, (O5') 1001
m = 2402: first splits 482002; heavy other than (m), (m-1,1): 10199 = families 10199, one family each, the kinds agree; not heavy: 471801: (b') 500, (c') 501, (d') 117700, (e') 1001, (f')1 291360, (f')2a 60639, (f')2b 100
RESULT: cover of the heavy rows holds at the sizes 601 602 1001 1002 2401 2402
```

- **(P3)** `p3consts.py circ` → `p3-circ.out`: the three constants of the table and the final arithmetic of each estimate.
- *Why finitely many checks suffice:* (P1) is finite. In (P2) each family function does not rise in steps of two (3.2), each kind lives at one parity, and the families are finitely many because the small classes have at most 200 elements together. In (P3) each estimate is either uniform or falls with m and is taken at its first size.

## 5. The tests

1. **T200's table from the smaller sizes** (`t_test.py`; `t_test-circ.out`, `t_test-star.out`): with the rule functions of `l2lib.py`, every size from 18 to 200 formed again from the table's numbers of the smaller sizes and its own NP or NU: X(m) (even) and b(r), os(r) (odd) equal to the file at 183 of 183 sizes, with the same largest rows, in both files; 233836 first splits, T200's count. In particular X°(198) = 27304458455637130248647220693675046025612837427827195625364 and X°(200) = 108671730150846408404540814687934821924589636163552174458740. *Exercised:* every rule of Statements 2 and 4 with table numbers, also Remark O7 and the clause of (O6) for (a, c, 1). *Not exercised:* a class above 200.
2. **The family functions against the integer rows** (inside `p2run.py`): at 601 and 602, for each of the 20398 heavy first splits, F is not below (own number + integer row)/unit. The largest difference is at most 0.000001 for Eb, Ec, Ee, Eg, Ob, Od2, Oe (there F is the row but for the rounding); 0.003936 for Ed and 0.003864 for Oc (the estimate (3b), (3c) for |E|); 0.164650 for Ef and 0.164910 for Od1 (there the integer row has (R6″), which F leaves out).
3. **The fall of the family functions** (`p2mono.py`, `p2mono-601-660.out`): F(m + 2) ≤ F(m) in each of 887313 comparisons on the sizes 601 to 660; no rise.
4. **Every row beyond 602 by the integer program** (`p1run.py 603 800 circ` → `test-rows-603-800.out`: 8243169 first splits, none fails; `far_rows.py … all` at 603 to 606, 651, 652, 701, 702, 1000, 1001, 1400, 1401, 2000, 2001: `far-all-603-702.out`, `far-all-1000.out`, `far-all-1400-2001.out`): no row above its bound. The largest rows that are not heavy against the estimates of (P3), at 603 and 604: two even classes 0.054933 (estimate 0.055053), two odd 0.053466 (0.053721), (a, c, 1) 0.029819 (0.029906), three even 0.101583 (0.154106), one even and two odd 0.068378 (0.239028, the estimate of its case (f′)2a); odd: (O2′) 0.255939 (0.256251), (O5′) 0.262489 (0.262803), (O3′) 0.285518 (0.362591), (O4′) 0.251553 (0.499779). So the estimates (b′), (c′), (e′), (O2′), (O5′) are sharp to 0.0004 at their first sizes, and no estimate was below a row.
5. **Far out, on a grid** (`far_rows.py … grid:60 3800 3801`, `grid:100 10000 10001`: `far-grid-3800.out`, `far-grid-10000.out`; 6542, 6539, 13263, 13265 first splits, all two-class rows and three-class rows with the smaller sizes on a grid, the sizes near "heavy" and near equal classes included): the largest row of one even and two odd classes that is not heavy is 0.106142 at 3800 and 0.149699 at 10000 (both at (m − 202, 191, 11)); the largest heavy row 0.236450 and 0.236101, at (m − 22, 11, 11); odd sizes: (O4′) 0.287288 and 0.329558, all others lower. *Not exercised:* the rows between the grid points; any size above 10001 by the integer program; for the cases of (f′) see test 8.
6. **The family functions far out** (`p2run.py circ up …` → `p2-test-far.out`; R(m, s) rounded up at 96 binary places): at 1000, 1001, 2000, 2001, 3800, 3801, 5000, 5001, 10000, 10001, 20000, 20001, 100000, 100001 no family above its bound; the largest even one is the family (11,11) of Ef at every size: 0.238039, 0.236958, 0.236450, 0.236315, 0.236101, 0.235995, 0.235910 (at 1000, …, 100000), falling as proved.
7. **Against the planner's outputs, after my own runs.** With ν = 0.02 and ν = 0.025 my Ef at 602 gives 0.243209 and 0.248209 for the family (11,11) (`p2-cmp-nu02-A.out`, `p2-cmp-nu025-A.out`); the plan and its `capall.out` have 0.24321 and 0.24821. With ν = 0.02 and the term of (R6″) beside A (`p2-cmp-nu02-AB.out`) the largest Ef is 0.240169 at 3800 and 0.239820 at 10000, both at (11,11); the planner's `heavy-hyp-L-wide.out` has 0.24015 and 0.23981 (the differences, 0.00002 and 0.00001, are of the size of ū(r) − U(r)/M(r), which is 0.0000154 at 3801 by the two numbers of L1's part 0; which of the two that output takes I did not look up). At 602 that output has the largest heavy row 0.21772 at (598,2,2); my integer row there is 0.212143 with ν̄ = 0.016281 and 0.217724 with ν = 0.02 (`claims.out`; 0.217725 rounded up). The planner's `step-a-L-wide.out` ends "RESULT step holds at every m of 201..600"; its largest row of one even and two odd classes at 600 is smaller than mine (0.16947 against 0.195068); with T200's star file mine is 0.163757 at 602 (`p1-star-201-602.out`), so the table moves that row by more than the difference; the plan's run has another table, ν = 0.02 and u = 1/5 (by the plan's text), and I did not take the difference apart further.
8. **The three cases of (f′), every row** (`fprime_test.py`; `fprime-test.out`, `fprime-test-10000.out`; added after the first assembly of this text): at 602, 1002, 2022, 2402 and 3800 every first split of one even and two odd classes that is not heavy, by the integer program, with its case; at 10000 every such first split with z ≤ m/20 (the cases 2a and 2b). The largest share of a case: (f′)1: 0.065589, 0.072638, 0.086436, 0.084951, 0.080926 (estimate 0.150417); (f′)2a: 0.068351, 0.074401, 0.087553, 0.092009, 0.106142, and 0.149699 at 10000 (estimate 0.239028); (f′)2b (from 2020 on): 0.048590 (the one row of 2022), 0.048401, 0.051776, and 0.053941 at 10000 (estimate 0.076865). The numbers of rows of each case at 602, 1002, 2402 are those of `cover_check.out`. This test led to the finer form of (f′)2b: its rows were far below the first estimate 0.244136, because the integer rows take (R6″), which the first form left out; the form of 3.3 takes it, and the test was run again with it. *Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart).

## 6. Least room, kind by kind

Even sizes, bound 0.25 (largest value; where):

| kind of row | 201 to 602 (integer rows) | above 600, heavy (family function at 602) | above 600, not heavy (estimate) |
|---|---|---|---|
| (m), (m − 1, 1) [I1] | 0.016281 | 0.016281 | - |
| two even classes [I2, I10] | 0.141897, (202,2) of 204 | 0.141489, c = 2 | 0.055053 |
| two odd classes [I3, I10] | 0.186690, (201,5) of 206 | 0.185594, c = 5 | 0.053721 |
| three even classes [I4, I8] | 0.212567, (202,2,2) of 206 | 0.212561, (2,2) | 0.154106 |
| (a, c, 1) [I5] | 0.113451, (200,1,1) of 202 | 0.112044, c = 1 | 0.029906 |
| one even, two odd [I6, I7, I9] | 0.195248, (576,13,13) of 602 | **0.239490**, Ef (11,11); Eg: 0.144422, (4,3) | 0.239028 ((f′)2a); 0.150417 ((f′)1); 0.076865 ((f′)2b) |

Odd sizes, bounds 0.75 for the row and 0.55 for os:

| kind of row | 201 to 602: row; os | above 600, heavy (at 601): row; os | above 600, not heavy (estimate, row and os) |
|---|---|---|---|
| (m), (m − 1, 1) | 0.194339; 0.194339 | 0.191525 | - |
| two classes (O2) | 0.571145, (201,2) of 203; 0.511313, (202,5) of 207 | 0.567149, c = 2; 0.505593, c = 5 | 0.256251 |
| three odd classes (O3) | 0.564420, (201,3,3) of 207; 0.309280 | 0.558828, (3,3); 0.305212, (13,13) | 0.362591 |
| one odd, two even (O4) | 0.481222, (201,2,2) of 205; the same | 0.475574 (Od1, (2,2)); 0.413787 (Od2, (5,2)) | 0.499779 |
| (a, c, 1) (O5) | **0.705059**, (199,1,1) of 201; 0.206668 | 0.700511, c = 1; 0.203556, c = 6 | 0.262803 |

So the least room is 0.010510 of Z(m) for the even sizes (the family (11,11) at 602), next 0.010973 (the estimate (f′)2a by hand; the rows that it covers were at most 0.149699 where I formed them, and tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22, by the planner's remark on I9, which I did not prove); 0.044941 of M(m) for b and 0.038687 of M(m) for os. In the limit the family (11,11) tends to ν̄ + 0.190110 + pp(11,11) + β_11²/4 (R_s → 1, ū → 0.190110), 0.235889 rounded up (`claims.out`); at 100000 the family function is 0.235910.

## 7. What it does not give, and how far the numbers can move

- **Bisection** (`room.py`, `room-circ.out`: (P2) at 601, 602 and (P3) with one constant moved and all else held; (P1) is not inside the bisection):

```
# room.py; table circ; start: nu = 16281/1000000, 0.85 -> 17/20, Ubar = 1/4
P2: the largest nu (in millionths) with which it holds: 0.026791 (fails at 0.026792)
P2: the largest constant in the place of 0.85 (in hundredths): 7.0 (fails at 7.01)
P2: the least Ubar (in ten-thousandths; Wbar, Vbar as they are): 0.2392 (fails at 0.2391)
P2 and P3: the largest nu (in millionths) with which it holds: 0.026791 (fails at 0.026792)
P2 and P3: the largest constant in the place of 0.85 (in hundredths): 6.95 (fails at 6.96)
P2 and P3: the least Ubar (in ten-thousandths; Wbar, Vbar as they are): 0.2392 (fails at 0.2391)
# RESULT: room.py done
```

  At the three end values of "P2 and P3", (P1) was run again for 201 to 602 and no row fails: ν = 0.026791 (`d-p1-circ-nu026791.out`), 6.95 for 0.85 (`d-p1-circ-uB695.out`), Ū = 0.2392 (`d-p1-circ-U2392.out`). So: **ν would have to grow from 0.016281 to above 0.026791 for this proof to fail** (the heavy families at 602 fail first); **the 0.85 of Lemma Uo to above 6.95** (the estimate (f′)2a fails first, the heavy families at 7.01); and the constant 0.190110 itself enters with the weight R(m, z) ≥ 1, so it has a little less than the room of the tightest row, 0.010510; **Ū may be taken down to 0.2392** with W̄, V̄ as they are (then β(m) < 0.98874/√m: `claims.out`); below that the heavy families fail at 602 with A alone.
- **With N's number with the transferred lemma, ν = 0.011654, and T200's file (I\*)** (`d-p1-star-nu011654.out`, `d-p2-star-nu011654.out`, `d-p3-star-nu011654.out`): (P1), (P2), (P3) all hold; the largest heavy family is 0.234863 (Ef (11,11) at 602), the estimates (f′)2a, (f′)2b give 0.234401 and 0.067491. The statement would be the same, with the least room 0.015137 in the place of 0.010510.
- **With T200's file (I\*) and ν̄ = 0.016281** (`t_test-star.out`, `p1-star-201-602.out`, `p2-star-601-602.out`, `p3-star.out`): all three parts hold; the largest heavy family and every estimate of (P3) are the same numbers (θ\*, w\*, v\* are the same: the table's largest b/Z is then 1.236019, at 30); in (P1) the rows of one even and two odd classes are smaller (0.163757 at 602 for 0.195248).
- **With the other lemma text's 0.03281 (the planner's thin form): this proof does not close.** With Ū = 1/4 thirteen families of Ef are above 1/4 at 602 (the largest 0.256019, (11,11)), and the limit of that family, ν + 0.190110 + pp(11,11) + β_11²·Ū, is above 1/4 (0.235889 − 0.016281 + 0.03281 by `claims.out`). With Ū = 0.2531 six families of Ef are above Ū at 602 with A alone (0.256108 at (11,11); at 3800 and 10000 A alone is below: 0.253066, 0.252718), and the estimate (f′)2a fails (0.255624) (`d-p2-circ-nu03281-U25.out`, `d-p2-circ-nu03281-U2531.out`, `d-p2-circ-nu03281-U2531-far.out`, `d-p3-circ-nu03281-U2531.out`). It would need the plan's grid with the rising term for Ef between 602 and about 3800, and a finer (f′)2a. I did not try.
- **Not given:** any bound for β(m) below what the least Ū of the bisection gives; whether the rows as the Rules count them can reach these constants; anything for a size up to 200; the statements (G1) to (G4) themselves.

## 8. Where the plan was wrong or silent, and what I did

1. **I9's constant 0.6849 ("0.69")** holds only if both odd classes are above 200; for all sizes it is K3 = 0.776771 (part 0, item 2). With K3 and the split z ≤ m/20 / z > m/20, and for z ≤ m/20 the cases "z smallest" and "the even class smallest", the inequality is proved ((f′)). The plan's second bound for II, ū·c_z·R(m, z) + ν̄·c_(y+z)/c_m, is used for z > m/20, its first, ū·R(m, z), for z ≤ m/20 when z is a smallest class; when the even class is the smallest, the other half of (R6″), NU(x+z)·M(y) + NP(y+z)·2^x, which the plan does not name.
2. **O3 (os ≤ V̄)** needs Remark O7 and the clause of (O6) for (a, c, 1) with odd a, c (part 0, item 2); with them the largest number of (O6) is the row (m − 5, 5), as the plan says.
3. **The statement** is about multisets, with the largest counts and integer parts (3.0).
4. **I8:** the plan's "(1+U′)³ ≤ 2 for the largest excess U′ of any size: 0.240 in choice (a)": in the table taken here the largest excess is 0.249170 (at 40), still with (5/4)³ < 2. My bound for S′ there is cruder than the plan's and suffices.
5. **I5, I7, O1, O2, O3** had a sketch or a limit in the plan; here each kind has its function (Ee, Eg, Ob, Oc, Od1, Od2, Oe) with the os form, and the non-heavy parts (e′), (O2′) to (O5′).
6. **(B1) and the "falls with m"**: L1 has the corrected formula and the caution that the fall is in steps of two; each kind lives at one parity, so one start a kind (3.2).
7. Nothing else of the plan's Statement L or of its inequalities I1 to I4, I6 (wide), I10 failed; its numbers that I formed again agree (part 5, test 7).

## 9. What is taken from which text, in which form it stands there, and what I read of it

- **R** (`r/result.final.md`, final): Statement 4 with (Cover), (Rows), (os), (Halves); Statement 1 (D3); Statement 2 with (O6); Remark O7; Statement 3. Read: the whole text once (parts 0 to 3 closely, the tests and parts 5 to 9 quickly). Its standing in its own first sentence: Statements 1 to 3 read by two referees, Statement 4 at short second looks, the last replacements by nobody.
- **T200** (`t200/result.as-returned.md`, as returned, "read by nobody" by its first sentence; at its referees by the brief): Theorem T200 (I°) (a), (b), (c) and the file `numbers-200-circ.tsv`; for the comparison (I\*) and `numbers-200-star.tsv`. Read: the whole text once. Read by program: the two files of numbers, and the four lines of `inputs200.out` that hold the numbers of T24's "Given" (b(1), …, b(17) come from there: T200's text does not print the even ones; they are T24's as T200's program read them). I opened no program of T200.
- **N** (`n1/result.as-returned.md`, as returned; its referee of the proofs, by the brief: "The text stands in my part"): Theorem N (a) with the number for m₀ = 202 only, "ν°(202) < 0.016281", for every even m ≥ 202. Read: its first sentence, part 0 items 1 to 6, the statement of Theorem N with its "Given"; not its lemmas, proofs or tests.
- **L1** (`l1/result.as-returned.md`, as returned; its referee of the proofs, by the brief: "Statements 1 to 7 are proved as stated"): Statement 6 (ii) "U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r" for odd r ≥ 201; Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4 as quoted in 3.0. Read: its first sentence, part 0, parts 1 and 2 (all statements); not its proofs or tests. The three sentences of its referee that the brief gives are kept: R(m, t) only for t ≤ m − 1 (here t ≤ 200 < m − 400, and in (P3) t < m); the fall only within one parity; that U bounds |N| is R's Statement 3 ((G1)).
- **The plan** (`plan-tail/plan-tail.md`): read whole. Of its outputs, after my own runs: the last lines of `capall.out`, `heavy-hyp-L-wide.out`, `step-a-L-wide.out`. Of its programs: one line of `step.py` found by a search for "floor" and "//". Nothing else of that folder.
- Not opened: T24, sa, sb, J's text, `root/one`, the referees' folders and reports, the other author's folder, T200's programs.

## 10. Whose is what, with what I searched

- **The planner's:** Statement L with its constants Ū = 1/4, W̄ = 3/4, V̄ = 11/20; the induction on the size from the table up to 200; the three parts with the threshold 600 and "heavy" as y + z ≤ 200; the families with falling terms checked at 601 and 602; the inequalities I1 to I10, O1 to O3 as the brief quotes them, among them the form "A alone" for I6 in the wide case, the two bounds for II in I9 and "needs a careful split in z", E + III ≤ Z(x)·Z(y+z) in I8; the design of (P1) (its `step.py`: the sizes above 200 take constants).
- **L1's:** the facts on binomial coefficients and Lemma Uo. **N's:** the number 0.016281. **R's and T200's:** the rules and the table.
- **Made here** (mine as far as what I read shows; read by nobody): the statement for multisets with the largest counts and the integer parts; the eleven family functions written out with S̄, A, J and their derivations, among them Eg and Od2 (the large class of the parity of a small one) and all odd kinds with their os forms; that V̄ = 11/20 needs Remark O7 and the clause of (O6); the constant K3 = 0.776771 in the place of 0.69 and the proof of (f′) with its three cases; (O4′) with its split at m/4 and the other estimates of (P3) in the forms (K), (G); the one-line proof of (M); the cover check, the test of the family functions against the integer rows, the bisection of part 7; the programs. *Searched:* the plan's text, line breaks taken out, for "m/20", "m/4", "m/10", "0.776", "2020", "integer part", "floor", "M(a)·M(b)", "c_a·c_b ≤", "without E", "O7", "(O6)": found only "(O6) with Remark O7" (twice, in the description of its table program) and no other; L1's text for "c_a·c_b ≤ c_(a+b)": not found by these words. I searched no other text and no report of the round, so "mine" means: not in the texts named in part 9 as far as I read them.

## 11. What I am least sure of, in the order in which a referee should attack

1. **(f′)2a** (room 0.010973) **and (f′)2b** (room 0.173136; its form with (R6″) was written after the first assembly of this text): the case split (is every row that is not heavy with z ≤ m/20 in 2a or 2b; "each of the two other classes has at least 101" in 2a; "z ≥ 101, m ≥ 2020" in 2b), the constant K3 (the three largest ratios of the table: `p3-circ.out`), the use of (2c) in its sharper form for m even and z odd.
2. **Ef and the cap A** (room 0.010510): that (R6) may be taken without ⌊NU(x+z)/2⌋ and that k_s is right (M(s) + NP_t/2 over 2^s); the family (11,11): ν̄ + ū(591)·R(602, 11) + (pp(11,11) + β_11²/4)·R(602, 22).
3. **The fall F(m + 2) ≤ F(m)**: every factor is R_s, ū_s or a non-negative constant; no difference of two terms that move with m stands in any F (the differences ζ_t − 2ζ_yζ_z + (1+Ū)β_yβ_z, β_x − ζ_x, ζ_t − 2c_yc_z are constants). Tested on 601 to 660 only.
4. **3.0:** that the integer parts are bounds, that every rule is monotone with the rounding (PP needs os ≤ O at the numbers put in), and that no row takes a number of a size above m − 1 except NP_m, NU_m.
5. **The kinds Eg and Od2 (J)**: three bounds from two orders of (R6) and from (R6″); the test against the integer rows agrees to 10⁻⁶ at 601, 602, which checks the formula at two sizes, not its derivation.
6. **(K), (G)**: the monotony in n and m of the right sides; each G is decided by 2m²/9 (three equal classes), and the other term of the minimum is within half a per cent of it (`claims.out`).
7. **What is given:** T200, N, L1 are as returned; the proof takes N's 0.016281 and L1's 0.85 with room (part 7), and T200's table as it is: a change of a table number changes (P1) and the starts of (P2), which would have to be run again.
8. **The program of (P1)** is one reading of R's rules; it gives T200's file at 183 sizes, where T200 had two functions of its own and R's author's functions agree; a rule misread in the same way by all would pass.

## 12. What failed, and slips

- *In the mathematics:* nothing at these constants. My first plan for (f′) with one split at z ≤ m/4 gave 0.29 (above 1/4) on paper before any program; the split at m/20 with the two sub-cases closes it. A first estimate of (O4′) without the split at m/4 came to 0.5525 by hand, above 11/20. The first form of (f′)2b (II by (R6), as in 2a) held with a room of 0.005865 only; test 8 showed its rows far below it, and the form with (R6″) took its place (room 0.173136). After that `room.py`, the estimates with other constants, the runs of (P1) at the end values and test 8 were made again (`runall3.sh`); the outputs of (P1) at the first end values (ν = 0.022145, Ū = 0.2442) were removed.
- *Slips of process:* (1) the argument parsing and one header line of `p1run.py` and `p3consts.py` were changed after their first runs (to pass Ū); all runs of the proof were repeated with the final programs by `runall1.sh`, with the same numbers as before (`p3consts.py` was changed once more, for the finer (f′)2b, by `edit5.py`, and every run of it was made again); the test run on 603 to 800 was made before the change of `p1run.py` and was not repeated. (2) `l2lib.py` was changed once after its first use, by `edit1.py` (a form of the sum for |E| that keeps no rows of binomial coefficients, used only by `far_rows.py`); the runs of the proof are later than that change. (3) A first short run of `p1run.py` (201 to 230) was removed after the full run. (4) One command that only printed last lines of outputs failed (a wrong option of `tail`); nothing was lost. (5) The run at 10001 on the grid took about five minutes; no run reached fifteen.
- *Not done:* the thin form; a second, independent program for the family functions (the integer rows are the check); the rows between the grid points beyond 2001; any count of signings (this text is arithmetic on given rules and given numbers).

## 13. Files (this folder)

Programs: `l2lib.py`, `t_test.py`, `p1run.py`, `p2run.py`, `p3consts.py`, `cover_check.py`, `p2mono.py`, `far_rows.py`, `fprime_test.py`, `room.py`, `claims.py`, `edit1.py` to `edit9.py`, `runall1.sh`, `runall2.sh`, `runall3.sh`, `asm.py` (puts this text together from `result.src.md` and the outputs), `checktext.py`. Outputs of the proof: `p1-circ-201-602.out`, `p2-circ-601-602.out`, `p3-circ.out`, `cover_check.out`; side numbers of the text: `claims.out`. Tests: `t_test-circ.out`, `t_test-star.out`, `p2mono-601-660.out`, `test-rows-603-800.out`, `far-all-603-702.out`, `far-all-1000.out`, `far-all-1400-2001.out`, `far-grid-3800.out`, `far-grid-10000.out`, `fprime-test.out`, `fprime-test-10000.out`, `p2-test-far.out`, `p2-cmp-nu02-A.out`, `p2-cmp-nu025-A.out`, `p2-cmp-nu02-AB.out`. Part 7: `room-circ.out`, `d-*.out`, `p1-star-201-602.out`, `p2-star-601-602.out`, `p3-star.out`. Every `.err` file is empty.
