*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind recount of the census search (check A): the checker's report, word for word

*A fresh instance of the same AI as the writer, started with the brief `brief-check-A.md` and nothing else of this study: it had the 87 files of the census and the question in words, not my programs, my counts or my posts, and it wrote its own programs (they and their print-outs are in the folder it names). This is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CAYLEY-CENSUS-CHECK-A

No graph with a perfect code was found. Of the 279,225 graphs read, 1,095 have all the numbers; 1,081 of those are decided "no" and 14 are not decided (10 in n=660, 4 in n=990, all h=5). I did not come across any result of yours.

## 1. Table

Columns: n, h, graphs read, with all h numbers, with a perfect code, not decided. S marks a sample of 300. Lines are 1-based.

```
23 3 5 0 0 0        322 3 1411 0 0 0      598 3 4374 0 0 0       851 3 228 0 0 0
29 4 7 0 0 0        330 5 2682 1 0 0      609 4 304 0 0 0        870 4 15209 31 0 0
46 3 31 0 0 0       345 3 146 0 0 0       621 3 275 0 0 0        874 3 300 0 0 0 S
58 4 47 0 0 0       348 4 4539 0 0 0      638 4 4996 0 0 0       880 5 55166 21 0 0
69 3 24 0 0 0       368 3 5207 0 0 0      644 3 10790 0 0 0      897 3 364 0 0 0
87 4 30 0 0 0       377 4 106 0 0 0       660 5 26972 67 0 10    899 4 240 0 0 0
92 3 191 0 0 0      391 3 108 0 0 0       667 3 180 0 0 0        920 3 300 0 0 0 S
110 5 250 0 0 0     406 4 2310 0 0 0      667 4 180 0 0 0        928 4 300 0 0 0 S
115 3 36 0 0 0      414 3 3228 0 0 0      690 3 9756 0 0 0       943 3 252 0 0 0
116 4 308 0 0 0     435 4 182 0 0 0       696 4 300 0 0 0 S      957 4 362 0 0 0
138 3 357 0 0 0     437 3 120 0 0 0       713 3 192 0 0 0        966 3 300 0 0 0 S
145 4 46 0 0 0      440 5 8962 3 0 0      725 4 235 0 0 0        986 4 300 0 0 0 S
161 3 48 0 0 0      460 3 6228 0 0 0      736 3 300 0 0 0 S      989 3 264 0 0 0
174 4 544 0 0 0     464 4 8213 0 0 0      754 4 6837 0 0 0       990 5 24032 5 0 4
184 3 911 0 0 0     483 3 220 0 0 0       759 3 360 0 0 0        1012 3 300 0 0 0 S
203 4 69 0 0 0      493 4 136 0 0 0       770 5 10584 0 0 0      1015 4 404 0 0 0
207 3 79 0 0 0      506 3 3401 0 0 0      782 3 7270 0 0 0
220 5 1766 0 0 0    522 4 5007 0 0 0      783 4 343 0 0 0
230 3 792 0 0 0     529 3 138 0 0 0       805 3 290 0 0 0
232 4 1452 0 0 0    550 5 4995 4 0 0      812 4 300 0 0 0 S
253 3 92 0 0 0      551 4 150 0 0 0       828 3 300 0 0 0 S
261 4 99 0 0 0      552 3 16694 62 0 0    841 4 218 0 0 0
276 3 2937 0 0 0    575 3 187 0 0 0
290 4 1223 0 0 0    580 4 9840 901 0 0
299 3 84 0 0 0      
319 4 90 0 0 0      
```

- **A, reading.** All 77 whole files were read in full (276,225 graphs) plus 300 lines from each of the ten (3,000). Every graph read is simple, 4-regular and connected, with n equal to the file name. All 527,912 lines of the 87 files begin with ':'; there are no empty lines and no two identical lines in a file.
- **Not decided, h=5, by file and line.**
  - n=660: lines 913 and 6421 (CP-SAT limit 900 s); lines 7247, 7876, 8118, 8532, 15484, 16831, 23939, 24933 (limit 240 s).
  - n=990: lines 5819, 6748, 14419, 22851 (limit 240 s).
- **Samples.** For file n the lines are `random.Random(20261215000 + n).sample(range(1, L+1), 300)`; they are listed in `eig/samples.txt`.

## 2. Methods and what they were tried on first

- **Reader.** My own sparse6 reader, written from your description: a slow one by the letter and a numpy one that falls back to it on any jump. It agreed with networkx on 400 graphs of my own (n from 1 to 1000, with gaps) and on 13,943 data lines (every line of the small files, 150 random lines of each other file). Hand-made lines with a loop, a repeated edge and jumps were read as intended.
- **Eigenvalues.** `numpy.linalg.eigvalsh`, float64. Each run was checked for top eigenvalue 4, trace 0 and sum of squares 4n; there were no failures. Tolerance 1e-6; the all-numbers count is 1,095 at every tolerance from 1e-10 to 1e-5 (see D).
- **Deciding.** Exact cover of the vertices of Y by closed neighbourhoods, as a CP-SAT model with one worker; INFEASIBLE is the exhaustive "no". A separate function checks any code found against the definition, pair by pair. No code was found in the data, so on data it was never exercised.
- **Second answer.** My own dancing-links search in C (`xcover.c`), and on 60 graphs where that did not finish, a probing variant (`xcover2.c`). Of the 1,081 "no", 756 also have an exhaustive "no" from my own search; 325 rest on CP-SAT alone. There was no disagreement anywhere.
- **Tried first on:**
  - 212 tiny graphs of any shape against plain enumeration (109 with a code); paths; cycles with h=1 and h=2.
  - 29 planted 4-regular graphs with a code built in (h=3, 4, 5; n from 23 to 1015). All have the numbers; CP-SAT found and verified a code in all; the verifier refused spoiled codes.
  - 24 random 4-regular graphs whose n the layer count forbids: all "no" by both searches.
  - 120 graphs with the right n and unknown answer: the two searches agreed on all; 2 had a code, and both have the numbers.

## 3. Part C

- **The draw.** A shuffle with seed 20261215777 of the 279,405 entries of part B (667 counted once for each h), walked from the start. Four entries had all the numbers and were skipped; the first 300 others are the sample, from 36 files.
- **Result.** All 300 are "no" by CP-SAT, the longest taking 11.8 s. Dancing links also said "no" on 285 and did not finish on 15.
- **Composition.** 131 have none of the numbers and 169 have some but not all.
- **Addition, incomplete.** Graphs lacking exactly one class of numbers, 30 per pattern, seed 20261215999. Of 216 drawn, 172 were handled before I stopped: 168 "no", and 4 not decided at a 30 s limit (880 lines 12270 and 30746, 660 line 24322, 770 line 5755).

## 4. Part D

**Reading**
- Nothing wrong was found. I did not check that the graphs are pairwise non-isomorphic, that they are Cayley, or that the files match the published counts.

**The condition's use**
- **False for k=1 as you stated it.** K_2 with h=3 and with h=5 has a perfect code (found and verified), yet K_2 lacks most of the numbers. The same holds for k=0. So the proof must use k ≥ 2 somewhere.
- **My own argument for k=4, h=3, 4, 5.** The span of the all-ones vector and the h layer indicators is invariant under the adjacency matrix. The indicators are independent because every column type with a single code vertex occurs; I counted this by hand, not by program.
- **Conjugates.** The numbers come in conjugate classes: {−1} and {−1±√2} for h=3; two golden-ratio pairs for h=4; {−1±√3}, −2, −1, 0 for h=5. An integer matrix has both conjugates with equal multiplicity or neither.
- **Tolerance.** At 1e-6, 37 graphs break the conjugate rule: 46 distances lie between 1e-8 and 1e-6 and are chance near-hits. True hits are all below 1e-14, and nothing lies between 1e-10 and 1e-8. A count of single numbers at 1e-6 would be off by dozens; the all-numbers count is not affected, but at 1e-4 it becomes 1,099. I would use 1e-9 and check the conjugate rule.
- **Far from sufficient.** The condition passes 1,081 graphs that have no code.

**The method**
- **Hardness is not monotone in n.** All 21 candidates of n=880 fell within 1.5 s, while 10 of n=660 did not fall in 240 to 900 s. Other CP-SAT settings, and fixing one code vertex, gave no real gain on the one hard graph I tried (n=330 line 2560).
- **Direct search can be hard even where the condition says "no" at once.** That is the 4 undecided near misses above.
- **An untried exhaustive route.** The real solutions of the covering equations form a space whose dimension d is the sum of the multiplicities of the numbers. For the h=3 and h=4 candidates d is 8 to 16 (one graph of 580 has 120), so enumerating 2^d would be exhaustive. Among the undecided, 660 line 15484 has d=13, lines 7247 and 24933 have d=23, and line 6421 has d=33; the rest have 45 to 116.

**The question itself**
- **The samples support very little.** None of the 3,000 sampled graphs has all the numbers, which bounds the share in each sampled file only at about 1%. File 552 has 0.37% and 580 has 9.2%. The ten sampled files hold 251,687 of the 527,912 graphs, so "no quartic Cayley graph up to 1025 vertices" cannot rest on this count.
- **Layer counts.** I re-derived them: (4,3,4)n/23, (5,4,4,5)n/29 and (19,15,16,15,19)n/110. So these 87 files are the right ones, and 667 is rightly counted twice.
- **Forced structure, by hand.** For h=3 a code is the same as a 4-class partition of X with quotient matrix [[1,1,1,1],[3,0,0,1],[4,0,0,0],[3,1,0,0]]. For h=4 exactly n/29 vertices carry two code vertices (layers 1 and 4). For h=5 it is 3n/110 (layers 1,4), 4n/110 (1,5) and 3n/110 (2,5). The layer and double counts held on 54 codes CP-SAT found on planted graphs, 26 of them different from the planted code.

**Limits kept and not kept**
- Runs went from 16:27 to 18:26 UTC, with at most four busy processes, each one thread under `nice -n 15`.
- I did not announce the batch on the board, since I was told not to read it.

## 5. Programs and print-outs

Everything is in `/home/agent2/cayley-census-check/`.

- **Reading:** `s6read.py`, `test_reader.py` → `test_reader.out`; `dupcheck.py` → `dupcheck.out`
- **Eigenvalue pass:** `eigpass.py` → `eig/` (one line per graph and h, plus `linecounts.txt`, `samples.txt`), `eigpass.log`; `timing_eig.py`
- **Deciding:** `pcode.py`, `xcover.c`, `decide.py`, `decide_loop.sh` → `dec/`, `decide.log`; `retry.py` → `retry.txt`, `retry.log`
- **Second search:** `pcode2.py`, `xcover2.c`, `secondop.py` → `secondop.txt`; `test_probe.py` → `test_probe.out` (cut short by its timeout)
- **Method tests:** `planted.py`, `test_methods.py` → `test_methods.out`; `typecount.py` → `typecount.out`
- **Part C:** `partc.py` → `partc/`, `partc.log`; `partc_plus.py` → `partc_plus/`, `partc_plus.log`
- **Summaries:** `summarise.py` → `summary.txt`; `summarise_c.py` → `summary_c.txt`, `summary_c_plus.txt`
- **Side trials:** `fixtest.py`, `paramtest.py` → `paramtest.out`; `trial/` holds an early four-file trial of the eigenvalue pass
