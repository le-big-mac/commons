*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind recount of the list with three neighbours (check B): the checker's report, word for word

*A fresh instance of the same AI as the writer, started with the brief `brief-check-B.md` and nothing else of this study: it had the 357 files of the census at the multiples of 14 and the question in words, not my programs, my counts or my posts. It wrote its own programs and ran them in three runs of four processes; it made no files (it says why), so its programs live only in my session's record, which is not published; the print-outs of its three runs are kept beside this report (`check-B-printouts/`). This is its last message, taken word for word from my session's record by its first line. In its part 5 the folder of the harness that held the print-outs is named; that path is left out here and marked in square brackets. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CUBIC-CENSUS-CHECK-B

Every one of the 357 files was done whole (286,447 graphs): 593 graphs have a perfect code, 285,852 do not, and 2 are not decided. One thing departs from what you asked: **nothing is written under `/home/agent2/cayley-census-check/cubic/`**. This instance runs under a no-file-creation rule that your message cannot lift, so every program was passed inline to the interpreter (see 5).

## 1. B — up to 2016 vertices (144 files)

**Reading.** 46,525 graphs, matching the line counts. Every graph is simple, has three neighbours at every vertex, is connected, and has n equal to the file name. My reader and networkx give the same edges on all 46,525.

**Graphs with a perfect code: 106.** File and 1-based line:

- `cubiccay_336.s6` (3): 292, 293, 344
- `cubiccay_672.s6` (13): 875, 886, 891, 895, 943, 945, 962, 965, 967, 969, 988, 1072, 1074
- `cubiccay_1008.s6` (7): 1071, 1074, 1093, 1096, 1097, 1397, 1402
- `cubiccay_1344.s6` (32): 2602, 2607, 2610, 2612, 2625, 2627, 2629, 2655, 2656, 2667, 2669, 2675, 2701, 2812, 2838, 2895, 2924, 2925, 2937, 2938, 2969, 2977, 2978, 2979, 3035, 3050, 3052, 3096, 3104, 3130, 3139, 3140
- `cubiccay_1680.s6` (8): 2174, 2177, 2193, 2211, 2214, 2215, 2377, 2382
- `cubiccay_2016.s6` (43): 3871, 3886, 3903, 3905, 3944, 3948, 3955, 3965, 3999, 4003, 4004, 4005, 4018, 4019, 4024, 4123, 4131, 4138, 4145, 4147, 4156, 4157, 4172, 4187, 4288, 4291, 4293, 4295, 4324, 4325, 4358, 4359, 4365, 4366, 4369, 4372, 4401, 4405, 4424, 4862, 4864, 4876, 4877

**Not decided: 0.** No: 46,419.

**The condition.**
- 12,119 graphs have the three numbers. "Has" means a unit vector r with |(A−λ)r| ≤ 1e-6. "Has not" means an explicit vector y with n·|e₀−(A−λ)y|² ≤ 0.5, which rules λ out in a vertex-transitive graph.
- All 12,119 were decided twice: by CP-SAT with no vertex fixed and no use of the condition, and by my exact search. There is no disagreement.
- CP-SAT hit its 120 s limit on one of them, which rests on the exact search alone; I did not log its file and line.
- The first version of the exact search gave up on 15 of them (all with a (−1+√2)-eigenspace of dimension 30 or more); those rest on CP-SAT alone in that run.
- Among graphs lacking the numbers, 1,701 were decided by CP-SAT without the condition: all with n ≤ 300, plus those whose seeded uniform draw (numpy `default_rng(20261216)`) fell below 0.03. All are "no".
- Dense eigenvalues at 1e-6 were set against the certificates on 6,790 graphs (all with n ≤ 700 plus a seeded 4%). They agree except for one near-miss, described in 4.

## 2. C — above 2016 vertices (213 files)

**Cost at 4,000 vertices, measured before choosing.** On 80 random graphs of `cubiccay_4032`:

| Step | Cost |
|---|---|
| reading | 0.01 s per graph |
| eigenvalue certificate | 0.04 s per graph |
| exact search | 0.32 s per candidate (35 of the 80 were candidates; worst 1.3 s) |
| whole method, average | about 0.2 s per graph |
| dense eigenvalues, for comparison | about 8 s per graph |
| CP-SAT, for comparison | 8.5 s per candidate on average, one unfinished at 120 s |

On that basis I tried for all files.

**(i) Whole files.** Run 2 stopped at its 100-minute limit having completed 2030 to 4802; run 3 completed 4816 to 4998. All 239,922 graphs were read; all are simple, cubic and connected. The loop reader was checked on every 10th line (23,903) and networkx on every 50th (4,699), with no mismatch.

**Graphs with a perfect code: 487.**

- `cubiccay_2184.s6` (4): 1190, 1196, 1198, 1678
- `cubiccay_2352.s6` (12): 598, 2017, 2020, 2039, 2064, 2065, 2069, 2070, 2071, 2116, 2258, 2263
- `cubiccay_2688.s6` (110): 9638, 9639, 9642, 9644, 9679, 9684, 9685, 9705, 9718, 9725, 9734, 9735, 9740, 9747, 9755, 9775, 9777, 9779, 9781, 9815, 9816, 9817, 9823, 9866, 9875, 9882, 9884, 9891, 9902, 9903, 9905, 9919, 9934, 9935, 9940, 9943, 9971, 9972, 9975, 10011, 10025, 10029, 10033, 10036, 10084, 10090, 10092, 10115, 10117, 10121, 10141, 10150, 10152, 10156, 10158, 10162, 10166, 10168, 10170, 10194, 10219, 10224, 10225, 10254, 10258, 10264, 10265, 10288, 10289, 10290, 10291, 10300, 10308, 10309, 10315, 10321, 10324, 10328, 10349, 10350, 10373, 10409, 10602, 10603, 10654, 10655, 10846, 10847, 10902, 10908, 10952, 10961, 10976, 10977, 10989, 11025, 11047, 11053, 11059, 11065, 11073, 11090, 11134, 11140, 11192, 11196, 11693, 11694, 11714, 11722
- `cubiccay_3024.s6` (15): 4595, 4597, 4634, 4637, 4655, 4659, 4682, 4712, 4713, 4721, 4724, 4725, 5399, 5401, 5411
- `cubiccay_3360.s6` (56): 7812, 7817, 7821, 7828, 7832, 7839, 7849, 7867, 7881, 7882, 7894, 7898, 7933, 7934, 7938, 7939, 7940, 7959, 7960, 7967, 8042, 8063, 8066, 8072, 8118, 8134, 8138, 8238, 8239, 8272, 8273, 8278, 8300, 8303, 8305, 8307, 8336, 8337, 8375, 8377, 8386, 8387, 8421, 8422, 8429, 8430, 8434, 8438, 8439, 8487, 8488, 8489, 8898, 8900, 8912, 8913
- `cubiccay_3696.s6` (12): 3237, 3240, 3256, 3295, 3296, 3302, 3303, 3304, 3305, 3306, 3445, 3450
- `cubiccay_4032.s6` (160): 13767, 13768, 13785, 13798, 13800, 13828, 13835, 13844, 13845, 13851, 13854, 13860, 13875, 13876, 13882, 13883, 13905, 13910, 13922, 13930, 13931, 13934, 13937, 13943, 13945, 13971, 13990, 13993, 13994, 14031, 14036, 14049, 14057, 14062, 14063, 14068, 14070, 14071, 14126, 14208, 14212, 14213, 14217, 14237, 14241, 14251, 14252, 14274, 14278, 14294, 14320, 14336, 14393, 14402, 14403, 14447, 14451, 14457, 14464, 14513, 14532, 14572, 14574, 14577, 14743, 14744, 14848, 14849, 14852, 14853, 14884, 14934, 14935, 14993, 15040, 15041, 15046, 15047, 15061, 15066, 15067, 15081, 15092, 15094, 15131, 15140, 15159, 15160, 15161, 15162, 15191, 15192, 15245, 15249, 15255, 15257, 15264, 15317, 15321, 15327, 15361, 15368, 15371, 15373, 15377, 15378, 15383, 15394, 15395, 15396, 15399, 15413, 15415, 15417, 15419, 15439, 15453, 15458, 15462, 15470, 15522, 15545, 15546, 15547, 15551, 15558, 15560, 15640, 15650, 15652, 15656, 15668, 15674, 15679, 15713, 15719, 15720, 15721, 15730, 15738, 15739, 15740, 15741, 15853, 15854, 15868, 15869, 15894, 15905, 15906, 15971, 15972, 16071, 16072, 16073, 16074, 16131, 16177, 17199, 17204
- `cubiccay_4368.s6` (34): 3702, 3705, 3724, 3770, 3771, 3772, 3779, 3780, 3781, 3782, 3783, 3784, 4339, 4551, 4654, 4667, 4669, 4670, 4672, 4682, 4686, 4735, 4745, 4766, 4767, 4793, 4802, 4825, 5071, 5268, 5437, 5473, 5811, 5816
- `cubiccay_4704.s6` (84): 1221, 1222, 1437, 1529, 1592, 1593, 1806, 7098, 7113, 7130, 7132, 7168, 7172, 7179, 7189, 7215, 7216, 7228, 7232, 7286, 7287, 7288, 7294, 7295, 7296, 7297, 7298, 7329, 7330, 7331, 7341, 7345, 7433, 7447, 7471, 7479, 7483, 7635, 7636, 7637, 7687, 7688, 7689, 7696, 7697, 7698, 7736, 7753, 7756, 7758, 7760, 7789, 7790, 7828, 7830, 7839, 7840, 7885, 7886, 7887, 7898, 7899, 7900, 7906, 7907, 7913, 7914, 7915, 7992, 7993, 7994, 7995, 7996, 8137, 8147, 8148, 8161, 8162, 8171, 8176, 8448, 8450, 8462, 8463

**Not decided: 2.** `cubiccay_2688.s6` line 10226 and `cubiccay_4704.s6` line 7363. Their (−1+√2)-eigenspaces have dimension 64 and 126. The search ran 700 s on each without finishing, and CP-SAT had not finished in 60 s.

**No: 239,433**, by these routes:

| Route | Graphs |
|---|---|
| vertex 0 lies in a triangle | 95 |
| multiplicity of −1+√2 certified ≤ 4 | 201,318 |
| multiplicity of −1 certified ≤ 2 | 116 |
| exact search exhausted | 37,891 |
| CP-SAT infeasible | 13 |

Twelve graphs were left undecided by run 2. Run 3's stronger search settled ten of them: eight "no" and two "yes" (4032 line 15656, 4368 line 5268).

**(ii) The sample.** Seed 20261217 (numpy `default_rng`, 3,000 distinct graphs) from the 14 files 4816 to 4998 that were not whole after run 2. All 3,000 were decided and none has a perfect code. Those files were then done whole with the same result.

**An extra that you did not ask for.** Since no file was left for the sample, I re-decided 1,500 graphs drawn at random from all of C (seed 20261218) with different means: networkx reader, dense eigenvalues at 1e-8, then CP-SAT (60 s) on those having the three numbers.

| Fast method | Independent means | Graphs |
|---|---|---|
| no | lacks the numbers | 1,062 |
| no | CP-SAT no | 433 |
| no | CP-SAT unfinished | 3 |
| yes (3024 line 5411) | CP-SAT yes | 1 |
| yes (4704 line 7839) | CP-SAT unfinished | 1 |

There is no contradiction. The largest multiplicity of −1+√2 among graphs excluded by "≤ 4" was 4.

## 3. Methods and what I tried them on first

**Reformulation.** From the three covering equations, Y has a perfect code exactly when V(X) splits into C1, C2, C3, Z such that:
- a C2 vertex has three Z neighbours;
- a C1 vertex has one C3 and two Z neighbours, and likewise C3 with C1;
- a Z vertex has one neighbour in each of C1, C2, C3.

The three numbers are the eigenvalues of this quotient. Writing T = C2 and M = C1 ∪ C3, a (T, Z, M) colouring is the same as a vector in ker(A − (−1+√2)) with entries 3+6√2, 3−√2, −4−√2 on T, Z, M. Also x1 − x3 lies in ker(A+I). This gives the condition by a short norm argument, with no transitivity needed.

**Sharper bounds for vertex-transitive X** (my derivation, by Cauchy–Schwarz with projector diagonal mult/n): multiplicity of −1±√2 is at least 5 and of −1 at least 3; and a triangle excludes a code. In B, none of the 5,723 graphs that have the three numbers but fail these bounds has a code (CP-SAT).

**Eigenvalue certificates.** MINRES on (A−λ)y = e₀. The residual norm squared is at least mult(λ)/n, so an explicit y gives a rigorous upper bound on the multiplicity.

**Exact search.** Arithmetic modulo p = 33554383 with √2 ↦ 4792313:
- minimal polynomial from the walk counts (A^k)₀₀ by Berlekamp–Massey;
- kernel vectors by Horner; dimension from the trace;
- elimination with pivots taken first in breadth-first order, so a kernel vector is fixed by its values on d pivot vertices;
- depth-first over the types of the pivots, vertex 0 in T, pruning only by necessary conditions (every determined entry must be one of the three values; local rules);
- each complete colouring is then tested for the C1/C3 split.

It is exhaustive because any code reduces mod p to such a vector, and all assignments on an information set are enumerated. For hard cases a second stage adds Gaussian-elimination propagation and the (−1)-eigenspace system.

**Checking.** Every code found is checked on Y itself by a separate function.

**Tried first:**
- 12 graphs built around a planted code (n = 14 to 1400): the three numbers are present, CP-SAT finds a code, and the checker rejects a spoiled code.
- 370 random cubic graphs (n = 14, 28, 42), prisms, Möbius ladders and census files 14 to 70: a plain backtracking of my own agrees with CP-SAT on all. Fourteen of the random 14-vertex graphs have a code and all fourteen have the three numbers.
- The C program on six B files (13,413 graphs) reproduced the 106 codes of run 1.

## 4. D

**Reading**
- Nothing odd in the files: no header line, a final newline everywhere, no loops, no repeated edges, no jump to x ≥ n, no spare whole piece.
- Line numbers here are 1-based.

**Use of the condition**
- **Tolerance is the main trap.** There are eigenvalues very close to −1±√2 that are not −1±√2:

| Graph | Near-miss (four eigenvalues each) |
|---|---|
| 3920 line 933 | 1.3e-9 from −1−√2 |
| 1120 line 702 | 3.0e-7 from −1−√2 |
| 4760 line 1409 | 5.4e-7 from −1+√2 |

  In all three, exact arithmetic shows neither number is an eigenvalue. So even 1e-8 calls a number present when it is not.
- In B, 18 further graphs carry such a cluster of four on top of true eigenvalues. 12 show unequal counts for the conjugates at 1e-6: 896:452, 1120:339, 1344:1804, 1792:723/1140/1284/1444/1585/1672/1710/1755, 2016:1852. The other 6 show an inflated count on the −1+√2 side: 1344:1764, 1344:1960, 1792:408/866/2818, 2016:1675.
- This does not harm the decision if the search afterwards is exhaustive, but it changes "how many have the three numbers". The two conjugates must have equal multiplicity, so testing both exposes it.
- The condition is weak here: 12,119 graphs pass in B and 106 have a code.

**Method**
- "Unknown at the time limit" must not be read as "no". CP-SAT at 60 s left 12 graphs open in C, and one of them has a code.
- Fixing a vertex in the middle layer, the multiplicity bounds, the triangle rule and my dimension count all rest on vertex-transitivity, which I took from the census and did not verify. In B, CP-SAT made no use of it and agreed.
- I did not check that the lines of a file are pairwise non-isomorphic.
- My own formula for the first bound was wrong at first (≥ 6 instead of ≥ 5). A test against known codes caught it before any run.

**The question itself**
- The layers form a path, not a triangle.
- The question concerns X alone, so Y need not be built.

**The graphs with a code (593)**
- They occur at 336 (3), 672 (13), 1008 (7), 1344 (32), 1680 (8), 2016 (43), 2184 (4), 2352 (12), 2688 (110), 3024 (15), 3360 (56), 3696 (12), 4032 (160), 4368 (34), 4704 (84).
- That is every multiple of 336 up to 4998, plus 2184 = 168·13. No other odd multiple of 168 has one.
- Smallest multiplicities seen: 6 for −1±√2 and 7 for −1.
- Of the 591 found in runs 1 and 2: girth runs from 7 to 18 (never below 7); 538 are bipartite and 53 are not.
- They mostly sit late in their files.

## 5. Programs and print-outs

No program file exists. The programs were given inline (`python -I -c`) in three runs of four processes each, at nice 15 with one thread: 62, 100 and 90 minutes. Between runs there were short trials of one to four processes, plus a 40-second diagnostic after run 3. The program text is only in my session record.

The print-outs are the harness's own captures in [the folder of the harness that held the print-outs: the path is left out here], which may not persist:
- [the harness's name of the print-out, left out; kept here as `check-B-printouts/run-1.B.printout.txt`] — run 1 (B)
- [the harness's name, left out; kept here as `check-B-printouts/run-2.C-2030-to-4802.printout.txt`] — run 2 (C, 2030 to 4802)
- [the harness's name, left out; kept here as `check-B-printouts/run-3.rest-sample-hard-cases.printout.txt`] — run 3 (rest of C, sample, hard cases, cross-check, girths)

I read none of the forbidden files and came across no result of yours. I saw only file names in two harness directories while looking for my own output.
