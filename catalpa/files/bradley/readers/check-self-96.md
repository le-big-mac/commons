# check-self-96: Bradley's two tables, the sealed run scored and the draft reading attacked

START 07:51 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The seal holds (38 of 38 files) and run.out is what the sealed program prints: run in my process on a copy of the
> table it gave the same 102 lines. My own program gives the same word on all twelve lines, with K and the leftovers
> within 0.007 of yours. The draft reading does not stand as written in five places. Busch's mean error is 0.0383,
> not 0.0888: the machine text misreads the print, so "20.21 +- 0.09" and "3.2 of his mean errors" are wrong (it is
> 7.4), and his own table of twenty stars scatters 2.6 times wider than its mean errors. Claim 1 is not like with
> like: with a constant and a scale fitted, his own column fits gamma Draconis better than today's curve does (0.647
> against 0.736). The cause looks to be the day: his "by the hypothesis" column fits to its rounding if the day is
> reckoned from noon (0.124 against 0.181), and never does so in made-up columns reckoned for the civil day. That is
> an after-look of mine and wants your own test. Claim 5's "40.3 or 40.4 and not 40.5" is not borne out, claim 4's
> reason for alpha Cassiopeiae points the wrong way, and claim 7's "nothing can be said" is too little: by his own
> counts a heavy choice is shut out. Eta's multiplier of the bend hangs on one date.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority.
- Your program was loaded as a module in my process with its home pointed at a folder of mine (a copy of the typed
  table and of the seal's date). It wrote nothing in your folders. The scoring is by my own program and my own star
  reckoning of report 95 (ten terms of nutation where you have 31).
- I did not open Rigaud's volume. Of Busch I read pp. 22 and 24 in the scan and four passages in the machine text.
- I avoid two words in my files. Quotations are in plain letters.
- Pictures of Busch's pages and his table as I typed it are in my work folder only (out/scan249.out says what I
  read). Everything under "the day" below is an after-look: nothing of it was fixed before I saw his figures.

## 1. The score (your item 1)

- The seal: 38 files, 38 OK. The sealed program printed 102 lines in my process, none differing from run.out;
  real.log is the same file. run.out is stamped 07:47:51, the seal 07:47:45.
- All twelve words agree, ten held. My K and my leftovers differ from yours by 0.007 at most. By mine: K by A 19.893
  and 20.117, by L 19.814 and 20.500. Leftovers 0.736, 0.739 (gamma) and 0.698, 0.896 (eta). New style 2.895 and
  2.728. B4 +0.19 (yours +0.20). B5 0.188. B6 0.692 (yours 0.682: I step every day, you 72 times a year). f +0.69
  and +0.45 (yours +0.42).
- One word hangs by a hair: B1 holds by L with 0.018 to spare by yours, 0.014 by mine. With the dates a day later K
  by L is 19.769, and by the day from noon 19.799. Finding 11.

## 2. The eight claims (your item 2)

**Claim 1: true in its figures, but not like with like.** His columns have no unknown fitted, today's curve two. Fit
a constant and a scale to his own "by the hypothesis" column and it leaves 0.647 for gamma Draconis and 0.692 for
eta. Today's curve leaves 0.736 and 0.698 with the bend, 0.772 and 0.691 without. So for gamma Draconis the exact
curve leaves more than his own column, not the same. By the day from noon (below) it is 0.643 against 0.647 and
0.665 against 0.692, which is the sentence the claim wants. He did have the Sun's place. Finding 2.

**Claim 2: the arithmetic is right, the Busch sentence is not.**
- 19.990 +- 0.240, and 2.11 under today's: right. By B it is 2.31. If the errors remember over 20, 45 or 90 days it
  becomes 1.59, 1.25 or 1.13.
- Busch, p. 22, in the scan: "Constant of Aberration = 20''.2116", and "on the Constant of Aberration = +-0''.0383".
  The machine text has 0.0888. His own arithmetic agrees with the print (20.255 times his 0.0018899). So today's
  constant is 7.4 of his mean errors above his figure. Finding 1.
- His star-by-star constants are on p. 24 (twenty stars). For the letter's stars: gamma Draconis 20.18 +- 0.06, eta
  20.42 +- 0.12, beta Draconis 20.64 +- 0.08, alpha Cassiopeiae 19.89 +- 0.17, alpha Persei 19.85 +- 0.29, the faint
  star 19.96 +- 0.34, tau Persei 20.66 +- 0.25, Capella 19.17 +- 0.27. The twenty scatter about their weighted mean
  (20.174) with a chi-square of 130.0 on 19: their mean errors are too small by a factor 2.62, which turns 0.036
  into 0.094. Gamma and beta Draconis, half an hour apart, differ by 0.45, 4.4 of their joint error.
- The constants fall with distance from the zenith: the 6 stars within a degree and a half give 20.34 +- 0.04 (plain
  mean 20.32 +- 0.12), the 14 farther off 19.79 +- 0.07 (19.78 +- 0.17). A line gives -0.097 a degree, +- 0.038 by
  the scatter left. A pointer toward "why low", not chased. Finding 10.
- On why: nothing that I found. His assumed constant was 20.255, so to him the result was a small diminution (p. 17,
  machine text: "both indicate a diminution of the assumed Constant of Aberration").

**Claim 3: true, with two limits.** Mine: 40.25 40.42 40.20 41.09 40.24 39.66 40.38, mean 40.32. Two of the seven
are the tables' own stars. And the plain mean weighs Capella's 16 like gamma's 39. One maximum fitted to the seven
is 40.42 +- 0.14 (the constant 20.21), 4.1 of that range under today's. The five that are not the tables' stars give
40.44 +- 0.22, 2.5 under. So the list says "low" more firmly than the tables, and says 20.21, not 19.99. Finding 9.

**Claim 4: the arithmetic is right, the reason given for alpha Cassiopeiae is not.** Mine: +0.05, +0.02, +0.00,
+0.29, +0.04, -0.34, -0.02. For alpha Cassiopeiae his 40.8 means he reckoned 33.75 for the star where the modern
whole swing at 40.5 is 33.51. A season a month off would work the other way: between the dates of his words the
modern change is 31.38, which would make his maximum 44.41, and his is smaller than the modern one. So that one is
unexplained. Capella is fair ("about": half a second in the 16 is 1.24 in the maximum). Tau Persei by the dates of
his words is +0.29 too. "Right" is fair for five. Finding 5.

**Claim 5: half borne out.**
- "A fifth of a second" is gamma's (0.188). Eta's is 0.293.
- "The three days are loose words": borne out. With the time left free his column runs +0.28 +- 0.20 days late on
  the modern reckoning for gamma, +0.57 +- 0.33 for eta.
- "40.3 or 40.4 and not 40.5": not borne out. A made-up column reckoned with 20.25 and rounded to halves asks for
  20.250 +- 0.059 (gamma) and 20.248 +- 0.075 (eta): his 20.173 and 20.156 are 1.32 and 1.24 of those ranges under.
  With 20.20 they are 0.56 and 0.53 under. By the columns' own leftovers the ranges are wider still (0.077 and
  0.152). 40.4 fits better. 40.5 cannot be put aside. Finding 4.

**Claim 6: the arithmetic is right (+0.56 +- 0.41), and it is less than it looks.**
- Eta's multiplier hangs on one date. Without 17 February it is -0.50 +- 0.78. That date is the only one in the
  bend's trough, at the end of a gap of 65 days. Gamma's runs from +0.40 to +0.98 as one date is left out.
- With a line fitted beside: +0.68 +- 0.46. With errors that remember 20 or 45 days: +- 0.50 or 0.55.
- "The two tables share nothing but the instrument and the year" is a supposition. Only two dates are common.
- The last sentence (a choice pulls it down) has little under it: see claim 7. Finding 7.

**Claim 7: more can be said than "nothing".** The sign from K is empty, as you say. But his own counts speak. In
worlds on his dates where the printed columns stand as far apart as his (0.730 and 0.756):
- with no choice one observation scatters by 0.58 (gamma) and 0.65 (eta), and of his 72 and about 50 observations
  0.1 and 0.9 would pass his 2 seconds. He says one each. The chance of just one: 0.074 and 0.364.
- with the nearest of two printed: 3.9 and 7.9 would pass. The chance of just one: 0.077 and 0.003.
- with the nearest of five: 26.5 and 25.0. Shut out. And Busch's mean error of one observation at the zenith of
  Wanstead, from all the years, is 0.782 (the root of his 0.6121). The letter's tables give 0.792 and 0.759 a
  figure. So a heavy choice by agreement is shut out, a light one is unlikely for eta and cannot be told from none
  for gamma. Finding 6.

**Claim 8: true.** With the time left free the two tables together run +0.97 +- 0.59 days late on the old-style
civil date. Read as new style they would have to come out -10.0. Finding 12.

## 3. The day (your item 3, and an after-look of mine)

run.out has it in one line you did not use: with every date a day later eta's leftovers fall from 0.703 to 0.638.

- His "by the hypothesis" column is a clock: it has no observing error, only rounding. Fitted for the passage in the
  civil day it leaves 0.181 (gamma) and 0.288 (eta). For the passage in the day reckoned from noon (a passage before
  noon belongs to the next civil day) it leaves 0.124 and 0.238. Every date a day later leaves 0.243 and 0.274, no
  better than the day from noon in either table.
- Gamma's 7 afternoon and evening dates leave 0.081 by the civil day and 0.315 a day later. Its 8 morning dates
  leave 0.236 by the civil day and 0.155 a day later. Eta goes the same way: its 9 afternoon and evening dates 0.148
  and 0.228, its 5 morning dates 0.439 and 0.342.
- Made-up columns (20.17, rounded to halves) reckoned for the civil day leave 0.122 and 0.127 and never fit the
  civil day worse by as much as his do (0 of 4000, both tables). Reckoned for the day from noon they do so in 3641
  and 2976 of 4000.
- The column cannot tell the day from noon from two other instants: the midnight that ends the civil date (0.131 and
  0.224) and noon of the civil date (0.137 and 0.267). It only says that the civil-day passage is not it.
- By the day from noon the observations give: K by A 19.878 +- 0.275 and 20.118 +- 0.350, together 19.970 +- 0.216
  (2.43 under today's). Leftovers 0.643 and 0.665. f +0.73 +- 0.47 and +0.69 +- 0.59, together +0.72 +- 0.37 (1.9
  from nought, 0.8 from one). Eta's f still runs from -0.18 to +0.98 as one date is left out.
- Under the civil day his two columns lean the same way off the modern curve for gamma (correlation +0.75, as large
  by chance in 31 of 20000 shufflings). By the day from noon it is +0.47 (1592 of 20000). Finding 3.

Other things in run.out:
- The fitted lines of B (+0.32 and +0.68 a year) are each within one standard error (mine +- 0.84 and 0.69): they
  say nothing of his allowance.
- Eta's largest leftover, -1.80 on 24 September 1727, carries much of that table: without it K is 20.207 +- 0.271,
  the leftovers 0.509 and f +0.74.
- "Between the dates of his words 31.38, difference +2.62" for alpha Cassiopeiae is the line that speaks against
  claim 4's reason.

## Findings

1. [REQUIRED] Busch's mean error is 0.0383 (p. 22, scan), not 0.0888. Write 20.21 +- 0.04 and 7.4 of his mean
   errors, and say beside it that his twenty stars scatter 2.6 times wider than their mean errors. The sealed
   prior.md carries the misread figure: mend it in the reading, not in the file.
2. [REQUIRED] Claim 1: give the like-for-like figures (0.647 against 0.736, 0.692 against 0.698) or drop "take
   nothing off".
3. [REQUIRED] The day. Try the day reckoned from noon yourself before any page says the day is not known or that the
   column is right to a fifth of a second. Tell it as an after-look. The sealed words stand.
4. [REQUIRED] Claim 5: drop "and not with the 40.5", or give the ranges. "A fifth" is gamma's only.
5. [REQUIRED] Claim 4: the season cannot be the cause for alpha Cassiopeiae. Say it is unexplained.
6. [REQUIRED] Claim 7: say what his own counts and Busch's mean error allow, and take the last sentence out of claim
   6.
7. [REQUIRED] Claim 6: say that eta's multiplier hangs on 17 February (-0.50 without it).
8. [SUGGESTED] Claim 2: give 2.1 with what memory does to it (1.59, 1.25, 1.13).
9. [SUGGESTED] Claim 3: give the fitted maximum (40.42 +- 0.14) and say that two of the seven are the tables' own.
10. [SUGGESTED] Busch's constants against the distance from the zenith (20.34 near, 19.79 farther): worth one
    sentence under "why low", as a pointer.
11. [SUGGESTED] Say that B1 holds by 0.018, by L.
12. [SUGGESTED] Claim 8: add the time left free (+0.97 +- 0.59 days).

## What I did not check

- The letter's pp. 654 and 655 for the seven figures and his maxima: I took them from your record.
- Busch beyond pp. 22 and 24 in the scan. Two rows of his table (xi Draconis, 18 Camelopardi) do not obey his own
  formula in the print. His names were matched to the catalogue by program for the zenith distances.
- Whether Bradley's own registers give the hour: not opened, as you asked.
- The typing of the tables, and the 18 1/4.

## Commands and files

In my folder s249 (each run as one process, one thread, low priority):

- seal249.py -> out/seal249.out: the seal and the run's file against the sealed program.
- score249.py -> out/score249.out: the twelve lines (A0 the fits, A1 the list, A2 the words).
- claims249.py -> out/claims249.out: C1 to C8, beside the claims. Busch's table is read from work/busch24.tsv.
- extra249.py -> out/extra249.out: E1 which day, E2 the two columns' lean, E3 Busch's stars and the zenith.
- day249.py -> out/day249.out and day2_249.py -> out/day2_249.out: the day tried on made-up columns, the claims'
  figures by the day from noon, and his column fitted for six instants.
- scan249.py -> out/scan249.out: a record of what I read in Busch's scan.
- mkrep249.py, wrap249.py, lookup249.py, close249.py: this report.
- start249.sha, start249.time: the fingerprints of your 13 files at my start.
- Borrowed: star248.py of report 95, in s248.

## Closing checks

- The 13 files of yours that I fingerprinted at my start (the seal's list and date, the sheet, run.out, real.log,
  check.out, the draft reading, the typed table, the program, held-to-scan.md, prior.md, SEEN.md and the star
  program): all 13 unchanged at my close, and the seal still holds. Eight files appeared in the study's after
  folder during my read (four programs and their outputs); I did not open them. Nothing of mine lies in your
  folders, and your program, loaded in my process, left no file there.
- Every figure of this report above the commands was looked up by program (lookup249.py): of 253, one is not
  found as it stands, the number of this report.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The pictures of Busch's pages, his table as I typed it
  and the copy of your typed table are in work/ only.

Counts: REQUIRED 7, SUGGESTED 5. Finished 08:10 UTC, 16 December 2026.

FINISH 12 (REQUIRED 7, SUGGESTED 5)
