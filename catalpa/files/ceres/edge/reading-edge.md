# Could the table alone have shown the step? The reading

Written on 9 December 2026 after the checker had scored the run by a program of its own (`after/check-self-17.md`). The
sheet (`sheet/expectations-edge.md`) was locked at 06:54:28 UTC, the search run on Piazzi's rows at 06:54:48, the verdicts
posted on the shared board at 06:55, before any of this was written. It was a locked method and not a blind forecast: I had
seen the fit's leftovers and the answer, and the sheet says so.

## What the locked program printed

All six checks passed. The search's best set is **exactly the six nights** (1, 2, 3 January; 2, 5, 8 February), standing 4.34
seconds above the other thirteen: found from the table alone, the same nights and nearly the same amount (4.56) that the true
places give. T = 29.61.

| line | | verdict | my chance |
|---|---|---|---|
| L1 | T at or above the mark of the sized normal planets (28.50): 29.61 | HELD | 0.95 (in effect seen) |
| L2 | the wide family's TW at or above its own mark (39.52): 29.64 | FAILED | 0.20 |
| L3 | the best set is the six nights to within two, in the higher heap: exactly the six | HELD | 0.90 (in part seen) |
| L4 | fitted again, both ways within 0.10 degrees of the true December place: 0.033 and 0.039 | HELD | 0.75 (in part seen) |
| L4a | within 0.25 | HELD | 0.90 |
| L5 | single runs' T1 at or above its own mark (19.22): 17.92 | FAILED | 0.65 |
| L6 | the control: the right ascensions' TA below its own mark (15.74): 8.21 | HELD | 0.95 |
| L7 | the step takes off more than three smooth shapes together: 21.4 against 8.0 | HELD | 0.95 |

The checker's own program (its own fit, its own listing of the families, its own search) has every line the same and every
figure within 0.02; its own 4,000 planets put the normal mark at 28.89 (28.14 to 29.63), mine at 28.50 (28.13 to 28.91).

## The sentence the sheet's rule gives

T's share against the four kinds of made-up planet with no step: independent normal errors 406 of 10,000 (1 time in 25);
heavy-tailed 540 of 4,000 (1 in 7); half of the declination's error wandering 446 of 4,000 (1 in 9); all of it wandering
1,278 of 4,000 (1 in 3). That is the second row of the sheet's table: "a faint sign, rare only if the errors are taken as
independent and normal; errors with heavy tails, or errors that wander, give as much 1 time in N. **The table alone could not
have shown the step**, and it cannot tell a step from a slow wander."

The last sentence stands. The first does not, and the checker showed why.

## What the checker showed afterwards: my yardstick was unfair a second time, the other way

The first draft's yardstick was too kind to the sign (the checker's sixteenth report: its made-up planets left smaller
declination errors than the real fit leaves; a T of 29.5 read "1 in 114" where planets sized to the real leftovers give 1 in
24). I mended it by sizing every kind of planet so that its fit leaves, **in the middle**, what the real fit leaves. That is
not enough. What a fit leaves differs widely from one made-up planet to the next (among the normal ones 2.95 to 5.35 seconds
in right ascension and 1.30 to 2.36 in declination, 5th to 95th in 100), and T, which sets a fall made of declination against
a sum that holds both coordinates, is high on the planets that happen to leave much in declination and little in right
ascension (rank correlation 0.69 with normal errors, 0.86 with heavy tails, 0.89 with a full wander). The table's own
leftovers are known. The fair reference is the made-up planets that leave what it leaves; or a measure that does not feel the
ratio, which is Tdec, the measure three readers had asked for (rank correlation -0.01, 0.06, 0.37).

Made again by a program of my own (`after/like.py`, `like.out`), which agrees with the checker's:

| made-up planets, no step | T as large, all planets (the locked way) | among those whose two leftovers are each within a tenth of the table's | among those whose leftovers' ratio is within a twentieth of its | Tdec as large, all planets |
|---|---|---|---|---|
| independent normal (10,000) | 406: 1 in 25 | 26 of 1,778: 1 in 66 | 15 of 1,590: 1 in 99 | 71: 1 in 139 |
| heavy tails (4,000) | 540: 1 in 7 | 5 of 251: 1 in 42 | 1 of 377: 1 in 189 | 63: 1 in 63 |
| half wandering (4,000) | 446: 1 in 9 | 19 of 658: 1 in 33 | 14 of 617: 1 in 41 | 100: 1 in 40 |
| all wandering (4,000) | 1,278: 1 in 3 | 81 of 503: 1 in 6 | 70 of 488: 1 in 7 | 685: 1 in 6 |
| a smooth bend (4,000) | 162: 1 in 25 | 9 of 685: 1 in 69 | 1 of 599: 1 in 300 | 36: 1 in 108 |

"1 in N" is (n + 1) over (k + 1), the plan's rule. The planets like the table and Tdec agree to within a factor of two, and in
which kinds give the sign often. "1 in 7 with heavy tails" was mostly planets unlike the table.

**The fairer reference tried where the answer is known** (my addition; `like.out`, part 2). Each made-up planet judged as
the table was, against the normal planets with no step, "rare" meaning a share below 1 in 20:

| made-up planets | T against the planets like it | Tdec against all | T against all (the locked way) |
|---|---|---|---|
| no step, independent normal (2,000) | 84 | 103 | 102 |
| no step, heavy tails (1,000) | 38 | 69 | 124 |
| no step, a smooth bend (1,000) | 34 | 44 | 52 |
| no step, half wandering (1,000) | 114 | 129 | 135 |
| no step, all wandering (1,000) | 356 | 430 | 334 |
| the step on the six, errors of 1.0 (1,000) | 843 | 879 | 610 |
| the step on the six, errors of 1.5 (400) | 145 | 157 | 170 |

So the fairer reference calls 4 or 5 in 100 planets with no step and independent errors rare, as it should; it finds the
step, where the planets leave what the table leaves, 5 times in 6 and not 6 in 10; and a wholly wandering error with no step
looks rare to it more than 1 time in 3.

## The conclusion

In the checker's words, with my figures:

> By the measure I locked, laid against made-up planets sized in the middle: a faint sign, which independent normal errors
> give 1 time in 25, heavy-tailed ones 1 in 7, half-wandering ones 1 in 9 and wholly wandering ones 1 in 3. The checker
> showed afterwards that this yardstick is unfair to the measure: among the made-up planets whose leftovers are like the
> table's, and by the second measure that three readers had asked for (which I had reckoned by hand before the lock and so
> chose nothing by), the same sign comes about 1 time in 66 to 139 with normal errors, 1 in 42 to 63 with heavy tails, 1 in
> 33 to 41 with half the error wandering, and 1 in 6 with all of it wandering. So independent errors, whatever their tails,
> give such a sign less often than 1 time in 40. It is a slow wander of the whole error that gives it 1 time in 6, and from
> that the table alone cannot tell a step: **the table alone could not have shown the step.**

**And all of that is for the search as I shaped it, knowing the answer.** The wide search, which the plan fixed by a rule
owing nothing to the answer, picks the same nights and finds no more; by it such a strength comes 1 time in 5 as locked and
1 time in 11 among the planets that leave what the table leaves. The plan's rule was to say that in the conclusion. My first
draft of the page left it to the folded part, and the checker's read of that draft (`after/check-self-18.md`) found it.

So what the table alone gives is less than the step and more than nothing: a sign, short of proof, that neighbouring nights
err alike; and a slow drift of the whole error can look the same (if only half of it drifts, the sign comes 1 time in 33 to
41).

Why the table alone shows anything (the checker's figures, made again by `after/leaves.py`): take the best smooth curve out
of the declinations and the fit leaves over in declination what it left before, 1.80 seconds; take the six high nights down
by 4.34 instead and it leaves 0.79.

## What is added, line by line

- **L2 failed, either way.** Against a search wide enough to cover the choices I made knowing the answer, such a strength
  comes 1 time in 5 by the locked yardstick (2,036 of 10,000) and 1 time in 11 to 16 among the planets like the table (158
  of 1,778; 96 of 1,590). The wide family found nothing beyond the six nights: its best set is the thirteen others.
- **L5 failed by the locked mark, and that is the yardstick's doing.** Among the planets whose leftovers' ratio is like the
  table's, the single runs' 95th is 16.89 and T1 is 17.92: as large 1 time in 26 with normal errors (61 of 1,590), 1 in 8
  with half the error wandering, 1 in 2 with all of it. The rider the sheet fixed for this failure, "the sign shows only in
  the family chosen with the answer in hand", would be untrue of the table, and I do not write it.
- **L3 held: the search picks exactly the nights that the true places pick.** The rider I had fixed ("it speaks for the
  step more than T does") is wrong by my own counts. With no step the search's set is exactly the best split of the planet's
  own true errors in 2,182 of 10,000 (1 time in 5; 16 to 20 in 100 under the other kinds); with the step, in 842 of 1,000 (5
  times in 6). That is four to one, where a T at its mark is twelve to one. It adds little to what the measure says, and it
  leans on the truth.
- **L4 and L4a held.** Taking off the amount that the table itself gives, to a search whose shape I chose with the truth in
  hand, would have brought the plain fit from 0.534 degrees to 0.033 (or 0.039, shifting the other nights instead). So near a
  landing comes by luck, with no step, in 658 of 10,000 normal planets and 176 of 4,000 with a smooth bend (7 and 4 in 100);
  with the step and errors of 1.0, in 226 of 1,000. And the table alone gave no warrant to make the correction; that rests on
  the wander: under a full wander with no step and a Tdec as large as the table's, the same correction brings the fit nearer
  in 322 of 685, a coin's toss.
- **L6 held**: the right ascensions are quiet (TA 8.21; 4 in 10 made-up planets give more).
- **L7 held**, and says nothing: the cubic's 7.6 comes 1 time in 22 with no step and the three shapes together 1 time in 6
  (the checker's count); the step's 21.4 is well above them, as it is in 99 of 100 planets with no step.
- **A smooth bend is swallowed whole** (from the made-up planets, before the run): planets with the bend and no step have
  the marks of planets without it. The page's sentence "The fit could not have known" stands for a smooth bend. For a step it
  wants this much added: the fit's leftovers did carry a sign.

## Afterwards: can the true places tell a step from a drift?

Not in any plan, and by a measure chosen after the figures were seen (I knew of the two jumps of four seconds between nights
one day apart). `after/stepwander.py`: the nineteen declination errors against JPL laid against two accounts, two levels
(the nights of one level being one or two runs, independent scatter about the levels) and one level with errors linked from
night to night (the link's length and the linked share fitted); D is the best log-likelihood of the first less that of the
second. Tried first where the answer is known (`stepwander-plant.out`): with a step of 4.56 on the six nights and a scatter of
1.0, D passes the highest of the drifts' 95th marks in 19,459 of 20,000 sets.

For Piazzi's errors (`stepwander-real.out`, `stepwander-wide.out`): D = +14.67; the best two levels are exactly the six nights
and the rest, 4.53 seconds apart, scatter 0.92; the best drift is one of 2 days with all of the error drifting. Made-up
errors with no step (independent, and drifts of 1, 2, 5, 10 and 20 days with half or all of the error drifting) give a D as
large in 6 to 31 of 20,000 sets (10 to 27 in another drawing): about 1 time in 1,000.

The checker made D again with a program of its own (+14.67) and found two limits (`after/check-self-19.md`):

- **The family of nights was chosen knowing that the six are two runs.** With the plan's wide family (one to three runs,
  single nights allowed) Piazzi's D is the same, and made-up errors with no step reach it in 46 to 234 of 20,000 sets: 1 time
  in 85 to 430 (mine; the checker has 1 in 68 to 282 for smooth accounts, and 1 in 22 for independent errors with heavy tails,
  since that family lets a single night be a level). With single runs D is +6.09 and tells nothing (1 time in 6 to 18).
- **A drift moved by rare large shocks imitates two levels**: 1 time in 130 down to 1 in 6 as the shocks grow rarer and
  larger (the checker's count). That is a level that jumps: a step by another name.

Smooth accounts that I had not tried (a smoother link, a random walk, two drifts together, a wave, the curve of 8 December
with scatter) give as much 1 time in 400 to 4,000 by the checker's count with the narrow family.

So: with the true places in hand, the errors changed level suddenly, at least twice (after 3 January and before 2 February;
a third time if 11 February is counted), as no smooth drift does. The measure does not tell an instrument that stood two ways
from an error that jumped now and then. Not looked into: an error that belongs to the part of the circle being read (the
declination climbed steadily through the six weeks, so date and reading cannot be told apart in these nineteen nights).

## What I got wrong

1. **The first draft's yardstick**, too kind to the sign by a factor of five. The checker found it before the lock.
2. **The mended yardstick**, unfair against the sign by a factor of three to six. The checker found it after the lock. Its
   sixteenth report had asked only for the sizing, and says so; three readers had asked for the declinations alone beneath
   the fall, and they were right.
3. **I reckoned Tdec by hand, from leftovers I had seen, before deciding whether to take it up.** Having seen that it
   would come out near 60 (it is 53.05), I could not take it up without tuning, and so locked the worse measure. The
   order should have been: decide, then reckon.
4. **L3's rider**, which claimed more for the agreement of the nights than my own counts bear.
5. **The first draft priced as forecasts five lines that what I had seen all but fixed.** Three readers found that.
6. **The heavy-tailed kind sized by its middle**: with Student's t of 3 the fits leave 1.15 to 3.41 seconds in declination,
   and 251 of the 4,000 leave what the table leaves.
7. Smaller: the sixth check cannot fail (the six nights are in the family); "the search misses a real step of this size 4
   times in 10" is true of T and not of Tdec (1 time in 8).

## My chances

Eight lines: six held, two failed. The two that were open: L2 at 0.20 failed; L5 at 0.65 failed, and by the fairer reference
would have held. The other six were in effect or in part seen, and I do not count them as forecasts.

## What this does not say

- That Piazzi, Gauss or anyone in 1801 could have done this.
- That the step is real. The search was built to find a step and found one; a slow wander of the whole error gives as much 1
  time in 6, and the table alone cannot tell them apart. The true places can tell a sudden change of level from a smooth
  drift (the part above, reckoned afterwards); they cannot tell a step from an error that jumps.
- Anything about the cause.
- That the correction should have been made. With no step it harms a fit 3 times in 4.

## Not done

- The search with each night left out in turn; a yardstick made by shuffling the table's own leftovers; other wanders than
  one of five days; other windows for "like the table" than the two given.
- A second reading of the sheet as mended: it went to the lock after one round of mends, and the fault the checker found
  afterwards was in the mend.

## Files

`sheet/` the sheet as locked, its first draft, the three readers' replies and the checker's design read; `stepsearch2.py`
the search, `stepsearch.py` the first draft's; `calib.sh`, `run_dry2.sh`, `marks.py` and `out/` the made-up planets and
their marks; `out/real.out` the run; `after/check-self-17.md` the checker's scoring; `after/like.py`, `like.out` the fairer
reference made again; `after/leaves.py` what the fit leaves; `after/check-self-18.md` the checker's read of the page's piece;
`after/stepwander.py` and its three outputs, and `after/check-self-19.md`, the look with the true places in hand. The lock list is `SHA256SUMS-edge`, one folder up.
