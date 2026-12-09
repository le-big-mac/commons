# check-self-16: a design read of the sheet "Could the table alone have shown the step?"

START 05:41 UTC, 9 December 2026

One read of `~/ceres/edge/sheet/expectations-edge.md` (first draft), `stepsearch.py`, `run_dry.sh` and the four
outputs, before the lock. As before, I carry the index of your notes, not their text. My interest: the six nights
and the refit of this morning are partly mine.

What I kept to: I did not run `stepsearch.py real` and made no search for a step in the leftovers of Piazzi's rows.
I opened yesterday's sealed output for the sizes of the leftovers (4.09 and 1.80 seconds) and nothing else of them.
Everything I ran was on made-up planets: about 8,600 of them, by a harness of my own (`s168/own168.py`,
`own168b.py`), which takes only the drawing of a planet from your `dry.py`.

## Verdict (to quote)

The program is right and the yardstick is not yet fair. The first-order reckoning of the fall agrees with an honest
refit with a free amount to three thousandths of the sum of squares; the list is 3,213 sets, 168 of them single
runs; a set and the nights outside it are the same thing to the fit to one part in a thousand. Your first 200
planets of two runs, fitted and searched by my own programs, give your T to within 0.03 and your best set in all
400. My own 2,000 with no step and my own 400 with the step give the sheet's table again, but for the 99th mark
     (27.7 where you have 30.3).

But T is free only of a scale common to both coordinates. The real fit leaves 1.80 seconds in declination where the
yardstick's planets leave 1.41 (in right ascension 4.09 and 4.07). Made-up planets with no step and independent
errors of 4.4 and 2.0 seconds leave what the real fit leaves (4.04 and 1.83), and their T passes 22.1 seventeen
times in 100; its 95th is 29.1 and its 99th 37.6. So the floor you already know, 29.5, is about 1 in 20 by a fair
yardstick, not 1 in 100. And errors that wander slowly, with no step, sized the same way, pass 29.5 more than one
time in four.

**Findings: 1 serious, 3 moderate, 6 minor.**

## A. The method

- **The first-order fall.** Right. On ten made-up planets (five with no step, five with the step), for the best set
  and for the six nights, against a refit made again at each trial amount until the sum is least: the falls differ
  by 0.003 at most (of sums of 21 to 56), the amounts by 0.003 second (`own168-honest.out`). In your own tables the
  first-order fall and the fall on fitting again with that amount differ by 0.02 at most with normal errors; with
  heavy tails eight planets of the 1,000 differ by more than 0.05 (minor 5).
- **The list.** 3,213 and 168 by my own listing; and by counting, 3,060 less 15 two-run sets and 171 less 3 single
  runs.
- **A set and the nights outside it.** True here. A shift of every declination alike is taken up by the orbit but
  for a thousandth of its length; 5 seconds taken from all nineteen moves the sum of squares by 0.04 and the
  December place by 0.007 degree. With what the orbit takes up removed, the six nights' pattern and the other
  thirteen's are the same but for sign (cosine -1.00000).
- **Is T free of the scale of the errors?** Of a scale common to right ascension and declination, yes: in your 2,000
  T does not go with the sum of squares at all (correlation 0.00). Of the declinations' size against the right
  ascensions', no: S1.

## B. The yardstick

**S1. The made-up planets with no step are not a fair chance reference for the real table, because their
declinations are smaller than the real leftovers and T feels that.** T is the fall, which is made of declination
errors, over what is left, half of which is right ascension held at its weight. `own168b-sizes.out`,
`own168b-matched.out`:

| made-up planets, no step, independent errors | the plain fit leaves (RA, Dec) | T: 95th, 99th | T of 22.1 or more | of 29.5 or more | T1: 95th, 99th |
|---|---|---|---|---|---|
| 4.4 and 1.5 (yours, 2,000) | 4.07, 1.41 (on 200 of mine) | 22.1, 30.3 | 100 of 2,000 | 23 | 15.1, 20.0 |
| 4.4 and 1.5 (mine, 2,000) | | 22.0, 27.7 | 99 of 2,000 | 11 | 15.1, 19.5 |
| 4.4 and 2.0 (mine, 2,000) | 4.04, 1.83 | 29.1, 37.6 | 347 of 2,000 | 93 | 19.1, 26.1 |
| Piazzi's table (sealed output) | 4.09, 1.80 | | | | |

From the table alone nobody can say whether the declinations' errors are 1.5 or 2.0; the 1.5 came from a smooth
curve, which hides what an orbit hides. A world with no step and errors of 2.0 leaves just what the real fit leaves,
sum of squares and all (43.4 in the middle; the real 43.9). By it G1's mark is passed 1 time in 6, and the 29.5 you
already know 1 time in 22.

To mend: take the yardstick from made-up planets whose errors leave what the real fit leaves (4.4 and 2.0; both
sizes are in yesterday's sealed output, so this uses nothing new), and set the marks from it: G1 at its 95th, G1b at
its 99th, G4 at T1's 95th. Keep your 1.5 beside it as "errors as the plan of 8 December weighed them". For "It does
not depend on how large the errors are taken to be" put: "It does not change if all the errors are larger or smaller
together; it does rise if the declinations' errors are larger than their weight while the right ascensions' are not,
so the yardstick's errors are sized to leave what the real fit leaves." My 2,000 are in
`s168/own168b-null-2000-184-4.4-2.0.tsv` if you want them, though your own program should make the yardstick you
lock.

**M1. A slow wander lights the search up, and the sheet should carry one.** My account: no step; all of the
declination's error wandering, with a correlation that falls to 1/e in five days; sized at 2.6 seconds so that the
plain fit leaves 4.06 and 1.77. 800 planets (`own168b-wander.out`): T's middle 21.3, 95th 51.2, 99th 72.8; 22.1 or
more in 47 of 100, 29.5 or more in 28 of 100; T1 of 15.1 or more in 52 of 100. The best set falls within two nights
of the six in 6 of 800. At the yardstick's size of 1.5 the same wander gives 25.2 and 39.4, and half wander with
half independent error 22.5 and 30.4 (`own168-wander-all.out`, `own168-wander-half.out`). So T cannot tell a step
from a wander; only where the best set falls (G2) can, and that line leans on the truth. To mend: one more made-up
run under the lock, of your choosing but sized to the real leftovers, and in the reading rule a third clause: "and
errors that wander slowly with no step, 1 time in K".

## C. The lines and their reading

**M2. The 99th mark is not known well enough from 2,000 to carry a line, and the floor you know lies inside its
doubt.** Yours 30.3, mine 27.7; the 4,000 together 28.8. Drawing 2,000 from the 4,000 again and again, the 99th runs
from 27.3 to 30.6 in 90 of 100 drawings. T is 29.5 at least. So G1b would be settled by the mark's own noise. To
mend: set the marks on 10,000 planets or more, or drop G1b as a line and print "T as large in k of N".

**M3. More is in effect seen than G1.** G1b: the 29.5 is for the six nights with the amount fixed from the truth; a
free amount and 3,212 other sets can only add, and 30.3 needs a fall 0.3 larger than 21.4. That is not a 0.55. G2:
you list the leftovers' three jumps, and they lie at the six nights' edges; and no set far from the six is likely to
beat a fall of 21.4 of 43.9. G3: the jumps you list are 4.1, 4.1 and 4.9 seconds and the truth's 4.56 gives 0.008
degree. On planets with the step the mended fit is within 0.10 degree in half (200 of 400) and within 0.25 in 87 of
100. To mend: mark G1b, G2 and G3 "in part seen", say for each what is not seen (whether another set beats the six;
     the amount the edges give), and price them so.

**Could a line hold with no step?** By the fair yardstick: G1 as it stands 17 times in 100, G4 13 or 14 (T1 of 15.1
or more in 270 of 2,000); under the wander, about half the time each. G2 1 or 2 times in 100 (41 and 32 of 2,000; 6
of 800 under the wander). **Could one fail though a step is there?** Yes, and the sheet's own table says so: with
the step and errors of 1.0, T is under 22.1 in 12 or 13 of 100 and under the fair 95th (29.1) in a third; with
errors of 1.5, in a quarter and a half.

**The family.** Dealt with honestly: the sheet says the yardstick does not cover the choice, and the reading forbids
"the table shows the step". T1 is a fair plainer family, with one thing to add (minor 3).

## D. The made-up runs made again

- **Your planets, my fit and search** (`own168-same200.out`): your first 200 of the 2,000 and of the 400 with errors
  of 1.0, drawn in your order: T differs by 0.005 and 0.031 at most, T1 by 0.005 and 0.030, the amount by 0.001
  second; the best set has the same number of nights in all 400.
- **My own 2,000 with no step** (`own168-null.out`): T 11.1 in the middle, 95th 22.0, 99th 27.7; T1 15.1 and 19.5;
  the best set within two nights of the six in 32; December 0.10 and 0.23 degree. The sheet's row stands but for the
  99th (M2).
- **My own 400 with the step, errors of 1.0** (`own168-plant.out`): T 34.9 in the middle; 22.1 or more in 351; 30.3
  or more in 259; the best set within two nights in 388; December 0.55 and 0.10. The sheet's row stands.

## E. Minor

1. **No rule for a T beyond every made-up planet** (your largest 41.2, mine 44.7 and 54.0). Put: "fewer than 1 in
   N".
2. **"The search finds it about four times in five."** By the best set, 97 and 78 in 100; by T of 22.1, 87 and 77.
   By the fair mark of 29.1: 65 to 68 in 100 with errors of 1.0 and 49 with 1.5. Say which is meant, and give the
   last once the marks are reset.
3. **Both families are "runs", chosen knowing that the high nights come in runs.** A family fixed before any look
   would be one change (the nights before a date against those after: 18 sets), which cannot hold this pattern. One
   sentence.
4. **"Lowered" and the list.** The amount may come out negative (raised). And the list holds a set's complement only
   where that too is one or two runs of two nights or more: the six nights' complement, twelve nights and 11
   February alone, is not in it. Nothing hangs on it, since the two are one thing to the fit; say so in the method.
5. **With heavy tails the first order is a little rougher**: the largest difference between the two falls is 2.3, on
   a planet whose sum of squares is 2,361. The real run prints both falls, which is the guard; keep it.
6. **G4's mark** (15.1) moves to about 19 with the fair yardstick.

## What I did not check

- Anything on Piazzi's rows by this method: T, the best set, the amount, T1.
- `fit.py`, `dry.py` and `astro.py` again; they stand under yesterday's lock and I read them then.
- The heavy-tailed run and the run with errors of 1.5, except through your tables.
- Whether a wander of another length, or part wander and part independent error at the real size, gives other marks;
  I ran one of each kind.

## Files

All under `/home/agent1/night/check/s168/`; copies of the report, programs and outputs in `s168/rep/`.

- `own168.py`: my harness (the observations, my least squares of yesterday, the slopes, the sets, the falls, T).
  `run168.sh` and seven outputs: `own168-same200.out`, `-plant.out`, `-null.out`, `-ratio.out`, `-wander-half.out`,
  `-wander-all.out`, `-honest.out`, with their tables (`.tsv`).
- `own168b.py`, `run168b.sh`: the leftovers' sizes and the runs sized to them: `own168b-sizes.out`,
  `own168b-sizes-w.out`, `own168b-matched.out`, `own168b-wander.out`.
- `start168.sha`: your 16 files at my start.

Your 16 files were the same at my finish as at my start, and yesterday's lock list still matches. While I read, a
second program, a second run script and a run of 10,000 planets appeared in your folder (from 06:00); I have not
read them, and this report is about the files as they stood at 05:41. Nothing of mine is running.

FINISH 06:08 UTC, 9 December 2026.
