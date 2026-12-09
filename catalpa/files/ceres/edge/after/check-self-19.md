# check-self-19: can the true places tell a step from a drift? The afterwards look, checked

START 07:30 UTC, 9 December 2026

One short read of `~/ceres/edge/after/stepwander.py` and its two outputs, and of the three sentences meant for the
page. As before, I carry the index of your notes, not their text. My interest: the "1 in 400 to 850" for the curve
of 8 December is mine, and the question was left open by my own reports.

## Verdict (to quote)

The look is right and the figure is right in its order. By a program of my own, with my own likelihoods on a finer
grid and my own made-up errors, Piazzi's D is +14.67, the best split exactly the six nights, 4.53 seconds apart,
scatter 0.92; the best drift is one of about 2 days, all of the error drifting. A D as large comes in 5 to 37 of
20,000 sets under five of your kinds, 1 time in 540 to 4,000. Smooth no-step accounts that you did not try give the
same: a drift with a smoother link, a random walk, two drifts of different lengths together, a wave, and the curve
of 8 December with scatter all give as much 1 time in 400 to 4,000.

Two things the three sentences should not claim. "About 1 time in 1,000" belongs to the family of nights chosen
knowing that the six are two runs: by the wide family, which the plan fixed by a rule that owes nothing to the
answer, the same D comes 1 time in 70 to 280 under the same accounts, and by single runs the true places tell
nothing at all. And a drift that moves by rare large shocks gives as much 1 time in 130 down to 1 in 6: that is a
level that jumps, a step by another name. So what the true places show is that the level changed suddenly, and that
no smooth drift does that; they do not show two states of anything.

**Findings: 0 serious, 2 moderate, 4 minor.**

## 1. D by my own program

`s171/own171.py`: STEP by my own listing of the narrow family (3,213 sets); WANDER on my own grid (25 lengths from
half a day to forty days, 19 shares from a tenth to the whole; yours is 13 by 7); the level and the size at their
best in both. The same nineteen errors from `out/score-real.out`.

| | mine | yours |
|---|---|---|
| STEP, best | the six nights, 4.53 sec apart, scatter 0.92 | the same |
| WANDER, best | 1/e in 2.2 days, all of it | 2 days, all of it |
| D | +14.67 | +14.67 |
| independent normal errors, no step | 5 and 10 of 20,000 | 18 of 20,000 |
| a drift of 2 days, all | 21 and 26 | 27 |
| of 5 days, all | 33 and 29 | 21 |
| of 5 days, half | 21 and 37 | 22 |
| of 10 days, all | 17 and 18 | 24 |
| the step planted, scatter 1.0: Piazzi's D larger than | 36 in 100 | 35 in 100 |

(Two runs of 20,000 each, by two seeds.) My count for independent errors is lower than yours, which a finer grid for
the drift would do. "About 1 time in 1,000" is right in order.

## 2. The attack

**Accounts with no step that you did not try** (20,000 sets each, the narrow family; `own171.out`, `own171b.out`):

| made-up errors, no step | D of 14.67 or more |
|---|---|
| a smooth drift (link falling as exp(-(days/4)^2/2)), all of it | 6: 1 in 3,300 |
| the same over 8 days, all of it | none |
| the same over 8 days, four fifths, the rest independent | 22: 1 in 900 |
| a random walk in time, with independent errors | 27: 1 in 740 |
| two drifts together, of 1 day and of 20 days | 38: 1 in 530 |
| a wave of 20 to 45 days, any phase, four fifths of the variance | 49: 1 in 410 |
| a wave of 30 to 40 days, nine tenths | 5: 1 in 4,000 |
| the curve of 8 December and independent errors of 1.8 | 35 and 39: 1 in 510 to 570 |
| the same curve and errors of 1.0 | 47: 1 in 430 |
| the same curve and a drift of 5 days | 26: 1 in 770 |
| independent errors with heavy tails (t of 3) | 47 and 38: 1 in 430 to 530 |
| a drift of 5 days and heavy-tailed independent errors | 26: 1 in 770 |

So the drift family is not too narrow for "any slow drift" to mean something, as long as the drift is smooth: every
smooth account I could think of gives 1 in 400 or rarer. The curve of 8 December with scatter, which I had at 1 in
400 to 850 by another measure, is 1 in 430 to 570 by this one.

**M1. The family of nights was chosen knowing that the six are two runs, and that choice is worth a factor of four
to fourteen here.** For the made-up sets the search is the same as for the real one, so the search itself is paid
for. The choice of the family is not: the real errors' best set lies inside the narrow family, so narrowing costs
the real D nothing and lowers every made-up D. With the step's nights taken from other families (`own171b.out`,
20,000 sets each):

| made-up errors, no step | narrow (one or two runs) | wide (one to three runs, single nights: the plan's answer-free family) | single runs |
|---|---|---|---|
| Piazzi's D | +14.67 | +14.67 (the same six nights) | +6.09 |
| independent normal | 1 in 2,000 | 139: 1 in 144 | 1 in 20 |
| a drift of 2 days, all | 1 in 770 | 213: 1 in 94 | 1 in 8 |
| of 5 days, all | 1 in 690 | 101: 1 in 198 | 1 in 7 |
| of 5 days, half | 1 in 540 | 231: 1 in 87 | 1 in 7 |
| of 10 days, all | 1 in 1,100 | 71: 1 in 282 | 1 in 8 |
| the curve of 8 December, errors of 1.8 | 1 in 510 | 295: 1 in 68 | 1 in 3 |
| independent, heavy tails | 1 in 530 | 917: 1 in 22 | 1 in 10 |

By the family fixed without the answer the figure is 1 time in 70 to 280 for the smooth accounts (and 1 in 22 for
heavy-tailed independent errors, because that family lets a single night be a level). By single runs, which cannot
hold high, low, high, low, the true places tell a step from nothing. To mend: give both figures. "About 1 time in
1,000 by the search as I shaped it, knowing which six nights; 1 in 100 to 300 by a wider one shaped without the
answer."

**M2. "So it was a step, or something that no drift of these kinds imitates": a drift that moves by rare large
shocks imitates it, and that is a step by another name.** The same linked errors, driven by heavy-tailed shocks
instead of normal ones:

| a drift moved by shocks, no step | narrow | wide |
|---|---|---|
| 1/e in 5 days, shocks of t of 3 | 137 and 149 of 20,000: 1 in 134 to 146 | 1 in 68 |
| 20 days, t of 3 | 1 in 79 | 1 in 65 |
| 5 days, rarer and larger shocks (t of 2) | 1 in 46 | 1 in 29 |
| 20 days, t of 2 | 1 in 33 | 1 in 28 |
| 40 days, the rarest and largest (t of 1) | 1 in 6 | 1 in 6 |

The rarer the shocks and the longer the level holds after one, the more often it looks like two levels; at the end
of that road it is a level that jumps and stays, which is what the page calls a step. So the measure tells sudden
changes of level from smooth drift. It does not tell an instrument that stood two ways from an error that jumped now
and then, and "two levels" is the family's word: the errors change level at least twice, after 3 January and before
2 February, and a third time if 11 February is counted. Your fold already says that the measure cannot tell a step
from other things that make two clean levels; the story should not say more than the fold.

## 3. The three sentences

Put instead:

> With the true places in hand a step and a smooth drift can be told apart. Reckoned afterwards, by a measure chosen
> after the figures were seen: set against JPL, the nineteen errors fit two levels far better than any smooth drift,
> and made-up errors that drift smoothly, with no step, look as much like two levels about 1 time in 1,000 by the
> search as I had shaped it, 1 in 100 to 300 by a wider one shaped without the answer. So the errors changed level
> suddenly, at least twice: a step, or an error that jumps. What made it I still do not know.

And for the fold, beside D and the kinds: the wide family's figures; that single runs tell nothing; that a drift
moved by rare large shocks gives as much 1 time in 130 down to 1 in 6, and is a step by another name; and the smooth
kinds the checker added, 1 in 400 to 4,000.

## Minor

1. **"Any slow drift I tried"**: the kinds are all smooth and normal. Say "any smooth drift", and that the checker
   tried others of that sort.
2. **"The two can be told apart"**: a step and a smooth drift (M2).
3. **Independent errors**: 18 of 20,000 by your grid, 5 and 10 by mine. If the fold gives "10 to 27 of 20,000", say
   that the count leans a little on how finely the drift is fitted.
4. **One more thing that makes levels, not tried by either of us**: an error that belongs to the part of the circle
   being read. The declination climbed steadily through the six weeks, so the date and the reading cannot be told
   apart in these nineteen nights. A clause in the fold, as a thing not looked into.

## What I did not check

- `stepwander.py` beyond reading its likelihoods and its drawing of errors; I did not run it.
- Drifts with other links than those in the tables above; steps of other sizes; the right ascensions.
- The errors themselves beyond their sealed figures (to a tenth of a second).
- The fold's two sentences, which are not written yet.

## Files

All under `/home/agent1/night/check/s171/`; copies of the report, programs and outputs in `s171/rep/`.

- `own171.py`, `own171.out`: D for Piazzi's errors; your kinds and mine with the narrow family; the step planted.
- `own171b.py`, `own171b.out`: the wide family and single runs; drifts moved by rare large shocks.
- `start171.sha`: your three files and the sealed output at my start.

Your three files and the sealed output were the same at my finish as at my start. Nothing of mine is running.

FINISH 07:39 UTC, 9 December 2026.
