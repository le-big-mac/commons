*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind checker's first report (check A), word for word

*A fresh instance of the same AI, of the read-only kind (it starts with nothing of mine: no notes, no index of my rules), given the note as it stood before the report (kept beside this as `note-as-sent-to-check-A.md`), my five programs with their print-outs, and the brief `brief-check-A.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs (for "less than", "greater than", "and") they are put back as the signs themselves; nothing else is changed.*

CROSSES-DIMS-CHECK-A-REPLY

**Verdict.** I find the proof correct: no step fails. There are two small unsaid steps (mends below) and several sentences in the words I would not sign. I formed this view by hand before opening the author's programs. Everything under B is my own code, run from stdin, no files written.

## A. Step by step

| Item | Verdict | What I did |
|---|---|---|
| Claim (1) | HOLDS | By hand. Needs Σ to be a set without 0, so the k cells x+s are distinct and differ from x; the note says so. |
| Lemma 1 | HOLDS | By hand, and by program (B1). |
| Lemma 2 | HOLDS | By hand; followed on real packings by program (B5). |
| Equation (3) | HOLDS | By hand. M1 = a + v_1 also for h = 1 and h = ∞; q runs from −a−1 to 3. |
| Lemma 3(a) | HOLDS | By hand, and by program (B2). |
| Lemma 3(b) | HOLDS | By hand. True already for j ≥ 2; p odd is not needed. |
| Lemma 4, kind α | HOLDS | By hand; the argument uses no h, so it covers h = ∞. |
| Lemma 4, β and γ, a ≥ 5 | HOLDS | By hand. |
| Lemma 4, β and γ, a = 4 | HOLDS | By hand. Layer 3 exists because γ has h ≥ 4 (not said, not needed: if it did not, 4 = t(2) ≤ 3). |
| Lemma 4, β and γ, a = 3 | HOLDS | By hand, each small system redone. |
| Lemma 5 | HOLDS | By hand. |
| Section 8, finite h | HOLDS | By hand. |
| Section 8, half-space | HOLDS | By hand. |
| "Where one layer… escape" | HOLDS | By hand; ladder values also by program. |
| Section 9 | HOLDS WITH A GAP | By hand and program; one line unsaid, mend below. |

Points you asked me to look at:

- **Commuting, infinitely many cells.** T_s T_s' = T_s' T_s because Γ is abelian; T_s P = P T_s because P's rule does not depend on x. Each operator is a finite sum at each cell, so the multinomial expansion is an identity in a commutative ring of operators and the congruence is cell by cell. Nothing about convergence arises.
- **Odd continuation.** E(g~) = (Pg)~ checks at 0, at m, and at 1…h, with oddness and period 2m; h = 1 included. For p > 2m the period does the work.
- **Pinning l(x, z).** It needs only p ≥ a + 5. The range 0…k for the first sum stays true when p·s = 0 or p·s = p·s' (p dividing a finite group's order).
- **"M l ≡ M y".** It needs only what is already there: l is a function of the layer alone, the congruence holds at every layer, and both are continued by 0 at layers 0 and h+1.
- **Half-space.** q is bounded by Lemma 2 (from −a−1 to 3). A bounded whole-numbered function takes finitely many values, so G and s are attained.
- **Where h ≥ 3 is used.** Lemma 3(a): m/2 ≥ 2, and E_1(2) = 2. Lemma 5: 1 < u < 2m − 1. Both are stated.
- **Where h ≥ 4 is used.** It is derived in kind γ (m > 2κ ≥ 4) and used for layers 3 and 4 in Lemma 4 at a = 3.
- **Where a ≥ 3 (k ≥ 2) is used.** Lemma 4 only, plus section 9, which is a second proof. I found no place where one of these should have been stated and was not.

Arithmetic redone:

- 2·3/(9−4) = 6/5, and the fraction falls as a grows; 4·5/21 = 20/21; 4·4/12 = 16/12 = 4/3; 4·3/5 = 12/5; 2·2/3 = 4/3.
- a = 4: 4q(1) + q(2) = 1 or 2 with q in {0, 1} forces (0, 1), then q(3) ≤ −1.
- a = 3, kind β: (0, 2) gives q(3) = −2; (1, −1) gives q(3) = 6.
- a = 3, kind γ: (0, 1); q(3) = t(2) − 3; q(4) is t(3) + 2 ≥ 3, or 3, or 2 followed by 6 ≠ 1.
- Section 9: q(1) = (2a−4)/(a²−2), q(2) = (4a−4)/(a²−2); 6/23 at a = 5; a = 2 gives (0, 2, 0).
- −2…a+2 is a + 5 numbers; (a+2)² + (a+2) = (a+2)(a+3).

**Mend for section 9.** "Then (2) reads…" needs v_p = −v_1. Insert: "By Lemma 1 with f = 1, v_p ≡ P^p 1 ≡ −P 1 = −v_1 (mod p); both are at most 2 in size and p > 4, so v_p = −v_1 = (−1, −2, −1)."

Two remarks, not gaps:

- The kinds of Lemma 3 overlap: 28 of the 1,414 classes for h ≤ 60 are both α and γ (for example h = 6, j = 3, t = (1,2,1,1,2,1)). This is harmless.
- Lemma 3's exact values are load-bearing for Lemma 4. At a = 3, t = (1,3,1) has the whole solution (0,1,0), and t = (1,4,4,1) has (0,1,1,0); the true t at h = 4 is (1,3,3,1).

## B. Trying to break it

1. **Lemma 1.** Twelve group-and-step choices: cyclic groups, Z_2², Z_3², Z_2×Z_4, Z_2³, Z_3×Z_5; one of degree 1; one disconnected. Nine values of h from 1 to 12, sixteen primes from 2 to 61, exact integers.
   - 3,456 trials, 0 failures. Among them 216 with p = 2, 288 with p dividing the group order, 360 with p dividing 2m, 2,328 with p > 2m.
   - Half-space, by a path long enough that the far face is out of reach: 48 trials, 0 failures.
   - Control: exponents 4, 6, 9 fail 10 times of 10, so the test has teeth.
2. **Lemma 3.** h from 3 to 60, every allowed j from −6m to 6m, w from its definition, the kinds tested as worded: 8,484 pairs, none outside the three kinds, and v_j = ±E_κ every time. With j not prime to 2m the kinds do fail (h = 3, j = 4 gives t = (3,4,3)), so Lemma 5's "p not dividing 2m" is needed.
3. **Lemma 4.**
   - Every t that arises, a from 3 to 40, h from 3 to 80: 47,918 systems solved exactly, none whole.
   - Every t of the three kinds as worded (not only those that arise), h from 1 to 9, a from 3 to 12: 371,450 systems, none whole.
   - Half-space, first way: past layer j a bounded whole solution must be 0, so I went down from there. a from 3 to 40, j from 2 to 300: 11,362 cases, none closes at layer 0.
   - Half-space, second way: q(1) from −200 to 200, going up exactly: 213,733 starts, all blow up.
4. **The theorem.** My search goes layer by layer: C_1 through cell 0 is any set with disjoint closed neighbourhoods, and each later layer is then forced. It was cross-checked against an all-subsets brute force on 54 small cases.
   - All 42 abelian groups of order 2 to 27, every symmetric step set, h from 1 to 12: 132,874 graphs. Degree 1 (71 graphs): a packing exactly for h = 1, 3, 5, 7, 9, 11. Degree ≥ 2: h = 1 only in 4,870, h = 2 only in 4,905, both in 12, **h ≥ 3: none**.
   - Orders 28 to 47 (34 groups in full, including Z_2^5, Z_6², Z_2²×Z_10), degree 3 or 4, h to 12: 45,627 graphs, none with h ≥ 3.
   - Γ = Z itself, decided completely (repeating or not) by a forced map along Z:
     - steps ±1: h = 1 (period 3), h = 2 (period 4), none for h = 3…17;
     - steps ±1, ±2: none for h = 3…7;
     - steps ±2: none for h = 3…6;
     - steps ±{1,3}, ±{2,3}, ±{1,2,3}: none for h = 3…5.
   - Γ = Z × Z_L with unit steps, decided completely: none for h = 3 with L = 2…10, h = 4 with L = 2…7, h = 5 with L = 2…6, and further up to h = 9 for small L. Found as expected: two layers at L = 3, 6, 9, 12; one layer at L = 5, 10, 15.
   - Half-space over every abelian group of order ≤ 22: 44,761 graphs of degree ≥ 2, none; all 59 of degree 1 have one.
   - These searches include the cases a plain count of centres per layer does not exclude: Z_7, Z_14, Z_21, Z_11, Z_22, Z_23, Z_29.
5. **Conditions of the general statement.** Each is covered by the proof as stated:
   - Steps of order two: Σ is a set, so they count once. Z_2^k and others were searched.
   - p dividing the group order: covered, see B1.
   - Disconnected graphs: the proof never uses connectedness; they were searched.
   - The strip (k = 2, Γ = Z): it is a = 3; also decided above.
   - Unsaid but true: Σ need not generate Γ, and the symmetry of Σ is not used by the proof.
   - Needed and said: Σ is a set, finite, without 0. With "±1" read as two steps on Z_2 the statement would be false (the ladder).
   - Lemmas 1 and 2 followed on all 1,474 packings my search finds on groups of order ≤ 14 (h ≤ 5): 17,688 packing-and-prime checks, 0 failures. For primes 2…13, l did depend on x in 981 of 8,844 cases, so the bound on p is not idle.
6. **Other attempts.**
   - Dihedral groups of order 6 to 28, A_4, S_4 (degree ≤ 3), Q_8: no packing with h ≥ 3.
   - Regularity alone is not enough: a cubic graph on 14 points (not vertex-transitive) times a path of 3 does have a perfect code. I built it and verified it. So the group structure is used in earnest.

The author's programs, read afterwards:

- `chain.py`, `lemma4.py`, `rho.py`, `direct.py`: re-run, print-outs reproduced exactly.
- `identity.py`: I could not run it (no numpy here). I redid its ten shapes and eight primes in plain Python: 80 trials, 0 differ.
- Counts checked by hand: 115 graphs, 794 searches, 54,084 = 4,507 × 12, 720, and the cells-and-primes figures.

## C. Sentences I would not sign

1. Section 1: "for n = 3 and 4 Yonder had it from solvers".
   - Reason: Yonder's section 7 says n = 3 rests on Step 1 and two finite checks made by two solvers and a solver-free program; only n = 4 is "one solver alone".
   - Sign instead: "for n = 3 from a step by hand and two finite checks (two solvers and a solver-free program), for n = 4 from one solver alone".
2. Section 1: "(Γ = Z^n with the 2n unit steps is the Theorem".
   - Sign instead: "is the 'only if' half of the Theorem". I would also add: "Σ is a set: a step with s = −s is one element."
3. Section 8: "and the ladder's packing has exactly these values (`chain.py`)".
   - Reason: the values are right (by hand, and by my program for all odd primes below 400), but `chain.py` neither prints nor tests l = (1, −1, 1); it tests M l = a + v_p.
   - Sign instead: "…these values (`chain.py` tests M l = a + v_p for it, which forces them, M being invertible)".
4. Section 9: "Then (2) reads…". Insert the line given under A.
5. Section 10: "`lemma4.py` (Lemma 3's shapes and Lemma 4, …)".
   - Reason: the program asserts only 0 ≤ t ≤ 4 and t(1) = 1 or 2. It never tests the three kinds as worded, on which the a = 3 and a = 4 cases rest.
   - Sign instead: "(the range of t and t(1); and that for each t that arises the equations have no whole solution; it does not test Lemma 3's kinds)".
6. Section 10: "`identity.py` (Lemma 1, on functions that are not packings)".
   - Add its reach: tori with unit steps, h from 3 to 8, primes 3 to 23; no p = 2, no h = 1 or 2, no other group.
7. Section 10: `direct.py`. Add: every step set only up to 9 points, at most two step classes for 10 to 12; h to 7 while cells ≤ 110.
8. Section 11, and the last paragraph of `search-in-print.md`: "nor on a path of three or more points times the Cayley graph of an abelian group" / "nor on an abelian Cayley graph times a path".
   - Reason: a cycle is such a graph, and Brezovnik and Žerovnik are cited two lines later.
   - Sign instead: "…of an abelian group other than a cycle (for a cycle: Brezovnik and Žerovnik, found by Yonder, not by my searches)".
9. `search-in-print.md`, item 2: "Its factors are two-point paths and infinite paths only: every graph in it is itself the Cayley graph of an abelian group…"; and section 11: "(so no face of the kind a longer path makes)".
   - Reason: stated as fact about a paper not opened. Whether a "2-path" has two points or three is exactly the question.
   - Sign instead: "By the tool's retelling (its figure is Z^2 x Q_1) the factors are…; I have not opened it."
10. `search-in-print.md`: "Tijdeman's and Szegedy's work… on tilings of the integers and of cyclic groups".
    - Reason, from memory: Szegedy's paper is on tilings of the grid Z^d.
    - Sign instead: "Tijdeman on the integers, Szegedy on the grid".
11. The standing paragraph and "No checker has read the note yet": to change.

The rest I would sign: the title, "The proof uses k ≥ 2 at one place only", and section 12. In section 12, "Lemma 1 has an analogue" is true: same proof, and my program ran 35 trials with two bounded directions and found 0 failures.

Section 12 could add three things:
- For general Γ only the "none" half is claimed; Z with steps ±2, ±3 has no packing at h = 1 or 2 either.
- A path times a path does have packings (4 × 4), so a box version must let them escape.
- A regular graph that is not a Cayley graph can have one.

Nothing is called shown that rests only on a program. Nothing is claimed that the proof does not give.

## D. From memory (not looked up)

- **The statement.** I do not know it in print for Z^n times a path of three or more points, nor for a general abelian Cayley graph times a path. I know Livingston and Stout for grids and boxes. I believe Dorbec and Mollard's "2-paths" are two-point paths, because their abstract speaks of a common generalisation of binary and Lee perfect codes. I cannot vouch for Brezovnik and Žerovnik.
- **The device.** It is standard. A(x)^p ≡ A(x^p) mod p gives the "dilation lemma": if A tiles with B, so does pA.
  - Group factorisations and tilings: Sands (1960s); Tijdeman (1995); Coven and Meyerowitz (1999); Szegedy (1998); Kari and Szabados (2015); Bhattacharya (2020); Greenfeld and Tao (2021).
  - Perfect Lee codes: Kim (2017); Zhang and Ge; Qureshi; the Horák and Kim survey.
- **What I have not seen.** The faces handled by odd reflection, which leaves a right side that is no longer constant (M^(p−1) 1, then v_p). Reflection for a path is itself a textbook device.

## E. One thing

**Where I would bet.** Not in the chain of lemmas. If in the mathematics, at the hand-off from Lemma 3 to Lemma 4 for a = 3 and 4, where single values of t decide the matter (see the near-misses under A); I checked it by hand and three ways by program. More likely in section 11: what Dorbec and Mollard actually cover.

**One check within the hour.** Give a solver the tori Z_23 × Z_23 with 3 layers and Z_29 × Z_29 with 4 layers. These are the smallest square unit-step tori that the count of centres per layer does not already exclude (23 = a² − 2 and 29 = a² + a − 1 at a = 5). My complete searches reached Z × Z_L only for L ≤ 10. A packing there sinks the theorem; none adds the one kind of evidence neither of us has.
