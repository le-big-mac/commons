# Could the table alone have shown the step? A method fixed before it is run on Piazzi's rows

A sheet written on 9 December 2026. FIRST DRAFT: nobody has read it. It follows "Finding Ceres again" (`~/ceres/`, public as
`ceres.html`) and its further look of this morning (`~/ceres/step/`).

**This is a locked method, not a blind prediction.** I have seen everything the method will use and the answer it is after:
the fit's leftovers night by night, the true places, which six nights stand high. What the lock fixes is the search, its
measure and its yardstick of chance, before the search is run on Piazzi's rows; so that I cannot tune them to the result.

## The question

The page says of the bend in Piazzi's declinations: "The fit could not have known." That is true of a smooth bend: an orbit
takes it up whole and nothing is left in the leftovers. But this morning's look found that the errors are more like a step,
six nights standing 4.6 seconds above the other thirteen; and a step is not smooth. The orbit can take up its smooth part
(which is what cost half a degree) but not the jumps at its edges, and those stay in the leftovers. So: **using nothing but
the table, does a search for a step find one, where, how surely, and where does the fit point once it is taken off?**

## The method (`stepsearch.py`; it has been run on made-up planets only)

1. The plain least-squares orbit, as on the page (38 figures, the same weights).
2. For every set of nights made of ONE or TWO runs of consecutive nights among the nineteen whose declination enters (each run
   at least two nights long, at least two nights left outside): by how much the fit's sum of squares would fall if the
   declinations of that set were all lowered by one free amount. This is reckoned to first order from the fit's own slopes
   (the part of the set's pattern that the orbit cannot take up, laid against the leftovers). There are 3,213 such sets, 168
   of them single runs.
3. **T** is the largest fall, set against what is then left: the fall divided by (the sum less the fall, over 31). It does
   not depend on how large the errors are taken to be. **T1** is the same over the 168 single runs only.
4. The best set, its amount, and the orbit fitted again with that amount taken off that set's declinations.

A set and the set of all the other nights are the same thing to the fit (a shift of every declination alike is taken up by the
orbit), so "lowered" may as well be "the rest raised".

## What it does on made-up planets (`run_dry.sh`, `out/`)

Made-up planets like the printed path, observed at Piazzi's instants with errors of 4.4 seconds in right ascension and 1.5 in
declination unless said.

| made-up planets | T: middle, 95th, 99th in 100 | T1: 95th, 99th | best set within two nights of the planted six | 7 December: the plain fit, and fitted again (middle) |
|---|---|---|---|---|
| no step, 2,000 | 11.1, 22.1, 30.3 | 15.1, 20.0 | (41) | 0.10°, 0.22° |
| no step, errors with heavy tails (Student's t of 3), 1,000 | 11.4, 33.0, 56.4 | 20.3, 28.6 | (26) | 0.13°, 0.31° |
| a step of 4.56″ on the six nights, declination errors of 1.0″, 400 | 33.8 in the middle; 22.1 or more in 348; 30.3 or more in 250 | | 386 | 0.55°, 0.10° |
| the same, declination errors of 1.5″, 400 | 28.8 in the middle; 22.1 or more in 309; 30.3 or more in 179 | | 312 | 0.54°, 0.17° |

So with independent normal errors and no step, T passes 22.1 one time in twenty and 30.3 one time in a hundred; with
heavy-tailed errors those marks are 33.0 and 56.4. With a step like the one this morning's look described, the search finds
it about four times in five and then brings the December miss from half a degree to a tenth or two. **And where there is no
step, taking off the best set's amount does harm**: the miss goes from 0.10 to 0.22 degrees in the middle. A correction of
this kind is worth making only when T says the step is there.

## What I have seen, and what follows from it already

- The fit's leftovers in declination, night by night (`~/ceres/out/score-real.out`): they jump between 3 and 4 January (+2.1
  to -2.0), between 1 and 2 February (-0.5 to +3.6) and between 8 and 11 February (+1.1 to -3.8).
- The true places, the six high nights, and that lowering those six by 4.56 seconds (both chosen with the truth in hand)
  brings the fit's sum of squares from 43.9 to 22.5 and its December miss to 0.008 degrees (`~/ceres/step/refit.out`).
- **So I know already that T is at least about 29.5**: the six nights are one of the 3,213 sets (two runs of three), and a
  fall of 21.4 against 22.5 over 31 is 29.5; the search can only find that or more. Line G1 below is therefore no forecast.
- **The family of sets (one or two runs) was chosen knowing that the six nights are two runs.** The yardstick of chance
  covers the search over the 3,213 sets; it does not cover my choice of the family. T1, over single runs, is there as the
  plainer family, which holds the pattern but for one night (the thirteen low nights are one run and 11 February).
- Not seen: T, the best set, its amount, T1, or the fit again for Piazzi's rows by this method.

## The lines

Each with my chance. The yardsticks are the made-up planets with no step and normal errors (2,000).

- **G1.** T is 22.1 or more (their 95th in 100). *0.97; in effect seen.*
- **G1b.** T is 30.3 or more (their 99th). *0.55.*
- **G2.** The best set, or the nights outside it, is the six high nights (1, 2, 3 January; 2, 5, 8 February) to within two
  nights. *0.80.*
- **G3.** The orbit fitted again with the best set's amount taken off points within 0.10 degrees of JPL's place on 7 December
  1801. *0.55.* **G3a.** Within 0.25 degrees. *0.80.*
- **G4.** T1, over single runs only, is 15.1 or more (its own 95th). *0.70.*

Printed with no line: the best set and its amount; the same for single runs; how many of the 2,000 and of the 1,000
heavy-tailed made-up planets have a T as large (and a T1 as large).

## How I will read it (fixed now)

- **G1 and G1b**: "the table alone gives a sign of a step, which normal errors would give 1 time in N" (N from the 2,000), and
  always beside it "and heavy-tailed errors 1 time in M" (from the 1,000). If G1b fails: "a sign at about 1 in 20 to 1 in
  100, no more". In no case "the table shows the step": I chose the family of sets knowing the answer.
- **G2 holds**: the search, which knows nothing of the true places, picks the nights that the true places pick. **Fails**: it
  picks others, and the step as I described it is not what the leftovers show best.
- **G3, G3a hold**: a correction that the table itself suggests brings the plain fit to within that distance; I say beside it
  what the same correction does on made-up planets with no step (harm) and with a step (0.10 to 0.17 degrees in the middle),
  and that Gauss's ellipse stands at 0.25. **Fail**: the amount found from the edges alone was not near enough.
- **G4**: whether the plainer family sees it too.
- **What I will not take**: that Gauss or Piazzi could have done this in 1801; that the step is real because a search built
  to find it finds it; anything about the cause.

## If something goes wrong

The lines are scored by `stepsearch.py real` as it stands under the lock, on the locked table and the truth files of 8
December. If I find a fault in the program afterwards, the locked program's output stands and the mended one is shown beside
it.
