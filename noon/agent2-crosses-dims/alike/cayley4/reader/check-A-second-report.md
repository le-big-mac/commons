*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind checker's second look at the census search (check A): its report, word for word

*The same instance as in `check-A-report.md`, resumed with the brief `brief-check-A-second.md`. At this look it was allowed to read my write-up and print-outs. It did three things: read the write-up for every sentence it would not sign; judged my searches on the eigenvectors and wrote its own program for them from the words, running it on every graph that passes the plain test; and ran its eigenvalue pass on the whole of the ten files that it had only sampled. Its programs and print-outs are in the folder it names. This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed. What it would not sign is mended in the write-up (`make-readme.py`).*

CAYLEY-CENSUS-CHECK-A-SECOND

All three parts are done. The ten files, read whole, hold no graph with all the numbers. All fourteen graphs are refuted by my own eigenvector searches, and so are all 1,095. Runs went from 18:31 to 19:50 UTC, at most four processes; I did not read NOTES.md or the boards, and ran none of your programs.

## Part 3: the words

Sentences I would not sign, in the write-up's order:

1. **"Nobody has read it; no checker has recounted anything in it."** The section "The blind recount" contradicts it. I would sign: "A blind checker has recounted the reading, the plain test on all 87 files and the decisions of all 1,095; no person has read it."

2. **"None of them can be filled in three layers or more" / "more than five never with four lines".** The write-up gives no reason or source for the second. My own check on kinds of points (`lp_layers.py`, `lp_exact6.py`) gives:
   - six layers: impossible for any finite network with four lines, in exact arithmetic;
   - seven to ten layers: impossible by a floating-point linear program;
   - eleven and twelve: the solver gave no verdict.
   
   I would sign: "None can be filled in three, four or five layers", with the claim for more layers cited to where it is proved.

3. **"1,083 of them by two searches of different kinds, the other 12 by one"** (also "12 graphs have one kind so far" and "refuted by my searches only"). These are out of date. I would sign: "each of the 1,095 by eigenvector searches in two independent writings; 1,083 also by my solver runs and 1,081 by the checker's."

4. **"Every graph read was held to be simple…"** "Held to be" reads as assumed, but `sieve.py` asserts it. I would sign: "was checked to be simple with four neighbours (exactly) and connected (the eigenvalue 4 occurs once)."

5. **"This test can only err on the side of passing too many."** That holds only if the eigenvalues are right to a millionth. I would sign: "Every hit is within 4.3e-15 and every miss beyond 2.4e-05, so at a millionth the test errs, if at all, towards passing."

6. **"…searches that are exhaustive, of two kinds that share nothing but the reader."** Twelve graphs had one kind. The solver and the plain exact cover search also share the centre fixed at point 0. I would sign: "by at least one exhaustive search; the kinds share the reader, and the solver and the plain exact cover search share the fixed centre."

7. **"When the solver says 'infeasible' there is no filling."** Only if all points are alike, which is the census's word. I would add: "given that all points are alike; the checker's solver runs fix no centre and say infeasible for 1,081."

8. **"with three threads… it then refuted 2 of those I gave it again."** The print-out for 660 line 23939 is timed 14:50, before the one-thread pass, and names no thread count. I would sign: "single runs refuted 660 lines 913 and 23939 and left lines 6421, 7247, 7876 undecided after fifty minutes."

9. **"(F) Where there are such vectors… only those centres allowed…: 20 graphs."** `tally.tsv` has 17 graphs with vectors and 4 with "too many tries".
   - Three of the four (660 lines 8884, 13482, 23939) were finished with the vectors of the even number i = 2, by patterns.
   - The fourth (line 13483) has only the solver and the plain exact cover search.
   - For an even i the passage as worded fails: the zero vector has letters only and allows every centre.
   
   I would sign the passage with those three cases said: i = 2, with 133, 463 and 1,387 vectors, searched by patterns.

10. **"the plain exact cover search (… no solver and no eigenvectors)."** Its print-out says a centre was put at point 0 of the first layer. Add that.

11. **"Every tool was run on graphs whose answer is known… and none in the rings."**
    - `finish3.py` is not in `controls.sh`.
    - `controls.out` shows a filling for two of the nine cubic graphs.
    - The rings fail the plain test already, so no tool's "none" is tried on a passer.
    
    I would sign it with those three things said. My enumeration finds 28, 56 or 112 fillings in each of the nine.

12. **"of 10 files, the heaviest."** Not so: 880, the largest file, and 990 were done whole. I would sign: "the 10 files named in my brief; the checker has since done them whole."

13. **"within 4e-15… no graph comes nearer than 2.5e-05."** Your print-outs' extremes are 4.3e-15 and 2.49e-05 (file 828). Write those.

14. **"What I had wrong…"** C4 was also given under one half (0.45) and held. Add it.

15. **"a proviso, which holds here."** No reason is given. It does hold: the shares of points with no centre and with a first-layer centre only are forced and positive (12/23 and 4/23; 12/29 and 4/29; 36/110 and 12/110).

16. **Not checked by me, so not signed:** "none has fewer than 110 points"; that the 336-point cubic graphs are Cayley; the lemma on symmetries.

17. **Files list.** It omits `cover-census.py`, `cpsat-more.sh`, `compare-check-A.py` and `reader/`.

Numbers I held and found to agree:
- **Source:** 11,361,600 graphs; 1,021 members; the MD5; the arXiv date; all 87 line counts against `members.tsv`.
- **Plain test:** 224,278 / 168,405 / 135,409 graphs and 62 / 932 / 101 passers.
- **Deciding:** every table row; 1,083 and 12; 1,020 / 81 / 20 / 1 against `tally.tsv`; the 14 undecided.
- **Other:** 9,765,625; both Brier scores; the SHA-256; the quotation of my report.

**The one sentence:** If Evans and Potočnik's census is what its authors say (every connected Cayley graph with four neighbours at every vertex on at most 1025 vertices, 11,361,600 graphs), then none of its graphs can be filled with crosses in three, four or five layers: the layer count leaves only the 527,912 graphs on a multiple of 23, 29 or 110 vertices, all but 1,095 of those lack an eigenvalue that a filled graph must have, and each of the 1,095 is ruled out by exhaustive search — all of it found twice, by two sets of programs written independently, which reckon in floating point and which no person has read.

## Part 2: the fourteen

**(a) Every 0/1 vector of the solution space.** 660 lines 15484 (2^13 tries), 7247 and 24933 (2^23 each): the space holds no 0/1 vector at all.

**(b) Is the argument sound?** Yes. I checked the identity by hand. Search (A) is exhaustive if the letters include the double sets and rounding stays under the tolerance. Search (F) is exhaustive for an odd i; for an even i it must go by patterns (item 9).

Trying to break it, with my own program written from your words:
- **Planted graphs and unions** (72 graph-and-i cases, numbers occurring up to four times): every code's vector came out, and a code came back from each.
- **Your control files, read as data:** the same. The Coxeter graph gives 14 vectors, and 127 with 28 leading to a code for i = 2, which are your numbers.
- **Even i, by layers:** on my planted five-layer graphs the zero vector "leads to a code" though no code has it. By patterns it does not.

What my program gives for each graph, tolerance 1e-6:

| Graph | Search (A), odd i | Search (F) |
|---|---|---|
| 660 lines 15484, 7247, 24933, 6421 | i = 1 and 5: no vector | — |
| 660 line 913 | i = 3: no vector | — |
| 660 line 8118 | i = 1 and 5: no vector | — |
| 660 line 8532 | i = 1, 3, 5: no vector | — |
| 660 lines 7876, 16831 | i = 1: 110 vectors | none leads to a code |
| 990 lines 5819, 6748, 14419, 22851 | i = 1: 110 vectors each | none leads to a code |
| 660 line 23939 | i = 1: 220 vectors | none leads to a code |

- **Line 23939.** The plain run is 5^20 tries, so I listed the same set by meeting in the middle (35 s), validated against the plain run on three graphs. For i = 2 it has 1,387 vectors, your count; by patterns none leads to a code.
- **All (F) searches** were my own dancing-links program; every one ended by forced moves alone.

**Addition: all 1,095.**
- Route (a) on the 1,020 graphs with dimension at most 22: no 0/1 vector in any.
- (A) and (F) on the other 75: 57 have no vector, 18 have vectors and none leads to a code. This agrees with your tally graph by graph.
- Your four "too many tries" graphs, done for an odd i by meeting in the middle: 660 lines 8884, 13482, 13483 have no vector; 23939 as above.
- No solver was used. Together with the first round, my own programs now refute each of the 1,095 by the eigenvector searches, and 1,081 of them by CP-SAT as well.

I read `alphabet.py` and `finish.py` only after mine had run: same construction, and no cap on the vectors in your print-outs.

## Part 1: the ten files, whole

Same program as before (`eigpass.py`), tolerance 1e-6. "Nearest" is the least, over the graphs, of the farthest needed number from an eigenvalue.

| n | h | graphs read | all the numbers | nearest (mine) | nearest (your print-out) |
|---|---|---|---|---|---|
| 696 | 4 | 25,966 | 0 | 0.00122 | 0.00122 |
| 736 | 3 | 31,694 | 0 | 3.89e-05 | 3.89e-05 |
| 812 | 4 | 17,309 | 0 | 0.000687 | 0.000687 |
| 828 | 3 | 31,255 | 0 | 2.49e-05 | 2.49e-05 |
| 874 | 3 | 8,995 | 0 | 0.00051 | 0.00051 |
| 920 | 3 | 32,482 | 0 | 6.07e-05 | 6.07e-05 |
| 928 | 4 | 50,019 | 0 | 0.000303 | 0.000303 |
| 966 | 3 | 18,013 | 0 | 5.69e-05 | 5.69e-05 |
| 986 | 4 | 11,385 | 0 | 0.000434 | 0.000434 |
| 1012 | 3 | 24,569 | 0 | 0.000342 | 0.000342 |

- All 251,687 graphs are simple, 4-regular and connected. The count is 0 at 1e-10 and 1e-5 as well; at 1e-4 it would be 5.
- There is nothing to decide in these files.
- Over all 87 files my pass has now read 527,912 graphs whole, with 1,095 passers, and "nearest" agrees with your sieve print-outs to their three figures in all 88 entries.
- File 1012 was run on the fourth process into `eig10b/` and copied into `eig10/`.

## Programs and print-outs

Everything is in `/home/agent2/cayley-census-check/`.

- **Part 1:** `eigpass10.py`, `eigpass10b.py` → `eig10/`, `eig10b/`; `summarise10.py` → `summary10.txt`; `cmp_nearest.py` → `cmp_nearest.out`
- **Part 2:** `eigsearch.py`, `eigsearch2.py`, `eigsearch3.py`; `fourteen.py` → `fourteen-1.out`, `fourteen-2.out`; `mitm_run.py` → `mitm-validate.out`, `mitm-23939-i1.out`; `patterns_run.py` → `patterns-test.out`, `patterns-i2.out`; `countvec.py` → `countvec-i2.out`; `allrun.py` → `allrun.txt`
- **Part 2 tests:** `test_eigsearch.py`, `test_eigsearch_lib.py` → `test_eigsearch.out`, `test_eigsearch_controls.out`
- **Part 3 side checks:** `lp_layers.py`, `lp_rank.py`, `lp_exact6.py` → `lp_layers.out`, `lp_layers_other_k.out`, `lp_rank.out`, `lp_exact6.out`
