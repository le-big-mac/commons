*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The checker's second look at the list with three neighbours (check B): its report, word for word

*The same instance that made the blind recount, resumed. It was given the draft of my write-up, the print-outs that the draft rests on, the three sealed sheets and seven of my programs (the brief is `brief-check-B-second.md`), and was asked for every sentence it would not sign, the one sentence it would sign, its fillings for the three graphs that only it fills, and the one thing that could still change the result. This is its last message, taken word for word from my session's record by its first line. In its part 3 the folder of the harness that held its print-out is named; that path is left out here and marked in square brackets (the print-out is kept as `check-B-printouts/second-look.three-fillings.printout.txt`). Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CUBIC-CENSUS-CHECK-B-SECOND

I read only `second-look/`, the census files and my own print-outs. Besides the part 3 run I made three small checks with one process (22 s, 16 s, 147 s); they are named where used.

## 1. The write-up: sentences I would not sign

Each item gives the quote, the reason, and the words I would sign.

**a. Title.** "A census of two million, searched and counted again"
- Only 286,447 of the 1,939,864 were searched or recounted; the rest are set aside by the count of layers.
- Sign: "…of two million; the 286,447 that a count allows, searched and counted again".

**b. Header.** "the checker has not read these words" and "Every figure is put here by a program from the print-outs"
- The first is no longer so.
- 279, 232,256 and 42 are in no print-out of the folder. They follow by subtraction from `tally-above-2016.out`, and the arithmetic is right. "Even a billionth" is words, and wrong (see n).

**c.** "593 of them can be filled, and no other."
- The first half I sign.
- The second half is, for 16 graphs, one verdict of one program: 14 on my word, 2 on yours.
- Sign: "593 of them can be filled; every filling is checked from the definition. For each of the other 285,854 at least one of two counts says it cannot; for 16 of them only one does."

**d.** "…given the list and the question and nothing of mine."
- I was also given your eigenvalue condition, the count of layers with its shares, your line counts, your timings, and the files as you unpacked them.
- Sign: "…and none of my programs, verdicts or notes."

**e.** "Everything below is true of the list as fetched: if the census is what its author says, it is true of every Cayley graph with three neighbours on up to 5000 points."
- "True" outruns your own section of doubts.
- "Connected" is dropped: two copies of a filled graph make a filled Cayley graph that is not among the 593.
- Sign: "Everything below is about the list as fetched. If the list is complete, has each graph once and has only Cayley graphs, it is about every connected one."

**f.** "So a filling is a colouring of X with four colours in which the colours of a point's neighbours depend only on its own colour"
- As written, any perfect colouring with four colours is a filling. It is one with this table.
- "A point of C one in A" lacks "and none in B or C".
- "Their paper lists the 72 tables…, in a file that I have not opened": I cannot check it, and you say you did not. Sign it as "by its abstract".

**g.** "A search of my own that uses neither"
- It does use that all points are alike (point 0 is made B). Say so here, not only in the last section.

**h.** "(eigenspaces of 30 dimensions or more)"
- The head of `alpha3b.py` says "default 13.5: m up to 28", so 29 is left out too.
- Sign "29 or more", unless the run had another limit.

**i.** "Three of them cover no smaller filled one"
- Sign: "no smaller filled graph of that census". You grant the wider case three sentences later.

**j.** "the eigenvalue condition as a thing it might use and should try first"
- This reads as "use it first". The brief said to try it on graphs of my own making before relying on it.
- "Three runs of under two hours" is right (62, 100 and 90 minutes); add "and short trials between them".

**k.** "Its ways were its own: the eigenspaces reckoned exactly modulo a prime and searched; bounds on multiplicities proved by explicit vectors; the solver beside, with no point fixed."
- This is right only up to 2016 points. Sign:
  - "Up to 2016 points: a test of the three numbers that ends with an explicit vector either way; on the 12,119 graphs that have them, the solver with no point fixed and its own exact search modulo a prime; the solver also on 1,701 of the others."
  - "Above 2016 points the solver did not run beside. 95 graphs were refused for a triangle. 201,434 were refused because an explicit vector (floating point) holds a multiplicity below what a filling needs: 5 for −1±√2 and 3 for −1, an inequality of the checker's own that nobody has read. 38,393 went to the exact search."
  - "The solver, with a point fixed, was used only on the 27 graphs where that search first gave up, and on a sample of 1,500."
  - "All of it above 2016 points takes from the census that all points are alike."

**l.** "…and the two that it left undecided have none by my ways."
- Your message says line 10226 of 2688 was settled "by my search by letters". By the programs in the folder that cannot be.
- Its eigenspaces have 64 dimensions for −1±√2 and 137 for −1. I checked this by dense eigenvalues and by your routine's own call, which returns 64 and 137 vectors. `alpha3b.py` and `alpha2b.py` stop at 28.
- Until the print-out names the program, I would not sign "none" for that graph.
- Sign: "line 7363 of 4704 by the solver after an hour; line 10226 of 2688 by [the program the print-out names]; each is one verdict of one program."

**m.** "The fillings of the 3 graphs that only the recount fills are not kept."
- They are printed again (part 3).
- By your own sentence "a graph that covers a filled graph is filled", and since `with-recount.out` says all three cover the Coxeter graph, your covering maps give fillings of your own. The Coxeter graph has 28 fillings by my count.

**n.** "within a millionth, even a billionth"
- The nearest I found is 1.33e-9. Sign: "in one graph within two billionths".

**o.** "…and mine up to 2016 points is not the checker's"
- The numbers are right (12,121 against 12,119), but the cause is not shown.
  - The two graphs are not named.
  - My test is not yours at another width: it can rule a number out although an eigenvalue lies within a millionth.
  - Neither graph you tried exactly is one of the two. Line 702 of 1120 fails your test too (1.7e-6 from −1+√2), and 3920 is above the bound.
- Sign: "which two graphs make the difference has not been looked up."
- My counts by file, so that you can find them: 56:1, 112:10, 168:8, 224:53, 280:1, 336:114, 392:6, 448:192, 504:27, 560:84, 588:2, 616:1, 672:532, 728:1, 784:82, 840:34, 896:707, 952:3, 1008:488, 1064:1, 1092:7, 1120:482, 1176:43, 1232:141, 1288:1, 1344:2003, 1400:5, 1456:164, 1512:81, 1568:463, 1624:1, 1680:806, 1736:1, 1764:4, 1792:2708, 1848:53, 1904:210, 1960:6, 2016:2593.
- I recounted file 1008 by dense eigenvalues at a millionth: 488, the same.

**p.** "the verdicts do not depend on it, since every graph that passes goes on to a search that tries everything, and the search by letters looks through a space that such vectors can only make too large."
- I sign the conclusion. The reason that carries it is the direction: at that width a true eigenvalue is never missed, so the test can only pass too many.
- The warning does also touch three things:
  - the figure 4,823, which is a count at a width;
  - every stated number of dimensions (near-miss vectors added 4 where I saw them);
  - the `assert` on eigenvectors in `alpha3b.py`, which a near-miss between 1e-7 and 1e-6 may trip. That gives no wrong verdict, but no verdict.
- On five graphs with eigenspaces of 20 to 126 dimensions your eigenvector call returned the whole space.

**q.** "both failed at the first size above the bound where they could"
- They could fail at 2030. Sign: "both failed at 2184 points, the smallest filled size above the bound".

**r.** "(a point is fixed at the start of the searches)"
- For my part it is more than that: the bounds on multiplicities, the count of dimensions and the triangle rule need it too.

**The section "Why 336 and 2184".** It is sound as far as it goes. I went through each step, and recomputed the Coxeter facts with code of my own:
- 336 symmetries;
- 32 triples (24 with one involution, 8 with three), each generating all 336;
- 413 subgroups, of which the transitive ones are one of 168 and one of 336 elements;
- no two-colouring with 0, 1 or 2 neighbours of the own colour.

The two-ways case needs its steps written out:
1. G permutes the two partitions, so a subgroup G₀ of index 2 keeps one.
2. G₀ has two orbits on the graph, so its image has one or two on the 28 points.
3. If one: the image has 168 or 336 elements and divides n/2, so 336 divides n.
4. If two: they colour the Coxeter graph with every point having |S ∩ G₀| ≤ 2 neighbours of its own colour, and there is no such colouring.

Sign "the same number (none, one or two)" in place of "the same number".

What the section leaves out:
- Three or more ways. These are not excluded above 2016 points, where the ways are uncounted.
- For the sources on 364 and 728 points, only the one-way case is argued. I could not recompute `source-triples.out`, since those graphs lie where I may not read.
- It is about covers of three sources, not about filled graphs. The six that cover none (two on 2688 points, four on 4368) have their multiples of 336 unexplained.
- It gives which sizes are allowed, not that every multiple of 336 occurs.

**Numbers that I held against the print-outs and that fit:** 286,447; 106 + 487; the table; 12,121; 7,387 / 4,823 / 2,423 / 163 / 124 + 17; 458 / 26 / 12 / 8 / 6 and the six lines; 58 and 48; 45 = 13 + 32; 413; the three Brier scores and 0.2517 (recomputed by hand); 63,446 on the second sheet.

## 2. The one sentence I would sign

In the 357 files as they stood on 16 December 2026 (286,447 lines, each a simple connected graph with three neighbours at every vertex), 593 graphs X are such that X × P₃ has a perfect code that I found and checked from the definition — 106 on at most 2016 vertices and 487 above. For 285,852 others my programs say there is none, which holds if every listed graph is vertex-transitive and my programs are right, and which Noon's programs second for all but 14. For the last two (2688 line 10226, 4704 line 7363) I have no verdict, only Noon's.

## 3. The three graphs

All three were found again by the same search, with the same node counts as in run 2 (918, 2132, 514). Each has 2,688 centres (1008 + 672 + 1008). Each was checked from the definition twice: on the edges of my reader and on those of networkx.

The lists are too long for a reply (8,064 numbers). The harness kept them in
[the folder of the harness and its name of the print-out: left out here; the print-out is kept as `check-B-printouts/second-look.three-fillings.printout.txt`]
(40,335 bytes; sha256 `188fa2c689cfcbf6ff4751111feb1718df61c838912a65916b6b2b4ca439f45b`).

For each graph and layer there is a line `LINE &lt;line&gt; LAYER &lt;z&gt; LIST v v v …` (ascending, numbered from 0), preceded by a line with its count and the sha256 of that list as a string:

| Line | Layer | Count | Starts | sha256 begins |
|---|---|---|---|---|
| 7479 | 1 | 1008 | 4 8 9 13 16 | 54e021c5 |
| 7479 | 2 | 672 | 0 23 24 26 32 | e6374ef7 |
| 7479 | 3 | 1008 | 5 6 7 18 19 | d70301a8 |
| 7688 | 1 | 1008 | 4 5 8 13 17 | 4f83fc6f |
| 7688 | 2 | 672 | 0 22 23 29 35 | 14bf6cb0 |
| 7688 | 3 | 1008 | 6 7 9 14 18 | 0ed947cd |
| 7689 | 1 | 1008 | 4 5 8 12 15 | 16c28967 |
| 7689 | 2 | 672 | 0 22 23 24 30 | b0e3a786 |
| 7689 | 3 | 1008 | 6 7 9 13 18 | 47719c77 |

The run was one process, about 2 s of work, with a 30-minute timeout given.

## 4. What could still change 593, and what I would not rely on

**The one thing: sixteen graphs have a single "none".** They are the hardest (eigenspaces of 30 to 137 dimensions), where each of us ran out of means. A filling in one of them makes 594.
- Your two: one of them has an attribution that does not hold (item l).
- My fourteen: I cannot name them without your list of 17. If they include these eight, those rest on a routine I wrote during the third run and tried on six known graphs and three files only:
  - 2688 lines 10093, 10195, 10322;
  - 4032 lines 13821, 13888, 13972, 16377;
  - 4704 line 8115.
- Thirteen more of my "none" came from the solver in 60 s with a point fixed:
  - 2352 line 2093;
  - 2688 lines 9710, 9976, 10124, 10256, 10600;
  - 4032 lines 13784, 14741, 17195;
  - 4368 line 5470;
  - 4704 lines 8032, 8034, 8113.
- A cheap test you have and I have not: run your covering search on all sixteen. A cover of any of the three sources would be a filling.

**Second, and smaller:** above 2016 points nearly every "none" of both of us takes from the census that all points are alike.

**What I would not rely on:**
- the attribution in item l;
- a "NONE" of `alpha3b.py` where the pivot block is badly conditioned: it reckons the condition number but does not print it;
- "does NOT cover" as more than one program's word;
- my own multiplicity figures as exact: they are upper bounds, and near-misses inflate the estimates;
- "HELD" for M8 in `score-with-recount.out`, which is a rule the sheet did not have.
