# check-self-35: how much hangs on Flamsteed's sighting of 1712, made again

START 19:42 UTC, 12 December 2026

Asked: (a) and two rows of (b) of `~/series/why/why6.py` and `why7.py` made again by my own programs; whether
"stands 30 seconds from where a faultless theory puts it" and "which he took from Bouvard" are right; whether the
paragraph for the fold follows. No read of the page. As before, I carry the index of your notes, not their text.

What I kept to. No network. I wrote only under `~/night/check/s187/`. Your five files fingerprinted at my start are
unchanged. The machine was quiet: both distances are done, exact gravity too.

## Verdict (to quote)

Every figure I was asked for comes back, his formulas by my own series with the tied corrections and exact gravity
by my own integrator: the moves for one second at 1712 and 1715, the answers with the 1712 figure lowered by 30
seconds, and with it left out. The paragraph's figures are right. Its first sentence is not carried by its last:
"Most of it is one figure" holds if the figure is lowered by the 30 seconds (the two ways then stand 0.4 and 2.2
degrees apart), and not if the sighting is left out (they still stand 4.0 and 6.8 apart, half and three fifths of
the 8 and 11). The two differ for a plain reason: left to themselves, his other 28 figures put the 1712 figure 16
and 14 seconds below Adams's, not 30. And "which he took from Bouvard" is half the memoir's account: he took the
error of the Tables from Bouvard and then corrected it.

Counts: REQUIRED 2, SUGGESTED 3.

## 1. The figures made again

Mine: `s187/one187.py` (his formulas: `series187.py`, the terms in twice the anomaly tied, the eccentricity under
0.20, theta stepped round the whole circle) and `s187/exact187.py` (my integrator, eight unknowns at once, the
eccentricity under 0.20, two starts each, which agree in all 24 fits). The faultless watch is my integrator's. First
distance; second distance; yours in brackets.

| (a) one second of arc on one sighting of the faultless watch (from +3 and -3) | his formulas | exact gravity |
|---|---|---|
| 1712 | +0.295; +0.352 (+0.295; +0.352) | -0.063; -0.052 (-0.064; -0.052) |
| 1715 | -0.123; -0.205 (-0.123; -0.206) | -0.035; -0.045 (-0.034; -0.045) |
| 1750 (not asked) | -0.343; -0.398 (-0.342; -0.397) | not run |

| (b) his figures | his formulas | exact gravity | apart |
|---|---|---|---|
| as they are | +2.60; +6.71 (+2.58; +6.67) | -5.52; -4.60 (-5.49; -4.57) | 8.1; 11.3 |
| 1712 lowered by 30.0 | -3.75; -1.55 (-3.76; -1.58) | -4.19; -3.73 (-4.15; -3.69) | 0.4; 2.2 |
| 1712 left out | -0.66; +2.95 (-0.68; +2.92) | -4.67; -3.85 (-4.65; -3.82) | 4.0; 6.8 |

Also by his formulas, mine and yours: 1715 left out +2.60 and +5.72 (+2.58, +5.67); 1712 lowered by 45: -7.14 and
-5.80 (-7.16, -5.85); 1712 and 1715 both lowered by what is odd: -3.16 and +0.55 (-3.18, +0.52). What is odd at 1712
and 1715 by my reckoning: +29.9 and +20.9 seconds (yours +30.0, +20.9). Exact gravity "as they are" is from
check-self-32 and 28. Your three jotted lines come out as you scored them by my figures too (0.66 behind: held; 2.95
ahead: failed; exact gravity moves 0.85: held).

## Findings

**R1 (REQUIRED). "Most of it is one figure."** Two measures, and they do not agree:

- the sighting left out: his formulas move 3.3 and 3.8 degrees back, exact gravity 0.9 and 0.8 forward; the two ways
  still stand 4.0 and 6.8 degrees apart. That mends 4.1 of the 8.1 and 4.5 of the 11.3: half, and two fifths.
- the figure lowered by 30 seconds: 6.4 and 8.3 back, 1.3 and 0.9 forward; 0.4 and 2.2 apart. That mends 7.7 and
  9.1: nearly all, and four fifths.

Why they differ (`out/one187.out`, the last column, and your `why7.out`): with the sighting left out, the fit of his
formulas to the other 28 figures passes 15.8 and 13.9 seconds below Adams's 1712 figure (exact gravity's 12.2 and
10.9 by your output). So his other figures themselves ask for the 1712 figure to be some 11 to 16 seconds lower, not
30; lowering it by 30 sets it 14 to 19 seconds below where the rest would put it, and the answer goes on moving. I
checked the arithmetic: lowered by 16 seconds, his formulas give 0.70 behind at the first distance, the same as with
the sighting left out (0.66). Both measures are fair; the paragraph gives the second in its lead and the first,
without exact gravity, in its last line. The words I would put:

> Much of it is one figure. By his formulas one second of arc at Flamsteed's sighting of 1712 moves the planet 0.2
> to 0.35 of a degree forward (by exact gravity 0.03 to 0.06 back), and Adams's figure for that sighting stands 30
> seconds from where a faultless theory puts it once Uranus's own orbit is corrected to suit all his figures (and 45
> from Le Verrier's figure for the same sighting). With the sighting left out, his formulas put the planet 0.7
> behind and 2.9 ahead and exact gravity 4.7 and 3.9 behind: the two ways then stand 4 and 7 degrees apart, where on
> his figures as they are they stand 8 and 11 apart. With the figure lowered by the 30 seconds instead they stand
> 0.4 and 2.1 apart (his formulas 3.8 and 1.6 behind, exact gravity 4.2 and 3.7); but that sets it 14 to 19 seconds
> lower than his other figures would themselves put it.

**R2 (REQUIRED). "Adams's figure for that sighting, which he took from Bouvard".** The sentence you rely on is in
the memoir, and I read it on the scan (his page 4, section 4): "The errors of the Tables for the ancient
Observations were taken from those given in the Equations of Condition of Bouvard's Tables." But the figure he
fitted is not that error as it stood. His section 7 gives corrections to be applied to Bouvard's Tables (the
equation Bessel had found in error, the larger mass of Jupiter, Hansen's new inequalities of the second order, the
largest of 32 seconds), and his section 8 opens: "Taking into account the several corrections above-mentioned, the
residual differences ... were the following", with +92.7 for 1712. So the figure is Bouvard's error of the Tables as
Adams corrected it, and the 30 seconds may lie in either part; these sums do not tell which. Put: "Adams's figure
for that sighting, which is the error Bouvard gives for his Tables there with Adams's own corrections of those
Tables". I did not reckon his corrections at 1712.

**S1 (SUGGESTED). "Stands 30 seconds from where a faultless theory puts it."** Fair only with the clause that is in
my wording above. Before Uranus's corrections are fitted his 1712 figure is 9.7 seconds BELOW my faultless watch,
and his 1715 figure 18.1 below (`out/one187.out`, first line); the +29.9 and +20.9 are what is left once the
correction that suits all 29 figures is taken out, and that correction is fixed almost wholly by the three-year
figures and carried back seventy years. So the 30 seconds is measured against the faultless theory AND his own later
figures together.

**S2 (SUGGESTED). "0.3 of a degree" and "0.06 back".** Those are the slopes on the faultless watch. On his own
figures the same sighting moves his formulas' answer by 0.21 and 0.28 of a degree a second (lowered by 16, 30 and 45
seconds: 0.21, 0.21, 0.22 at the first distance; 0.27, 0.28, 0.28 at the second) and exact gravity's by 0.04 and
0.03 the other way. At the first distance exact gravity's faultless fit rests on the bound of the eccentricity, and
its slope is not the same up and down (0.08 and 0.05). Hence "0.2 to 0.35" and "0.03 to 0.06" in my wording.

**S3 (SUGGESTED). Why 1712.** His formulas are as tender at 1750 as at 1712 (-0.34 and -0.40 of a degree a second);
1712 counts for most because what is odd there is 30 seconds, where at 1750 it is 8. A clause would keep a reader
from thinking the formulas are weak at that one date.

## Does the paragraph follow?

Its figures, yes, each one. Its lead, as "much" and not "most" (R1); its account of where the figure came from, with
the clause of R2; "from where a faultless theory puts it", with the clause of S1.

## The commands

From `~/night/check/s187`, with P for `~/ipd/.venv/bin/python -I -B`:

- `P one187.py out/one187.out`: what is odd; (a) and (b) by his formulas; it writes `out/watches187.tsv`.
- `NPROC=10 P exact187.py`: exact gravity on the faultless watch with 3 seconds up and down at 1712 and at 1715, and
  on his figures with 1712 lowered by 30.0 (`out/exact187.out`).
- `LEAVE=1712 NPROC=4 P exact187.py`: exact gravity on his figures with 1712 left out
  (`out/exact187-without1712.out`).

## What I did not check

Model C of your `why6.out`; the rows of `why7.out` for exact gravity other than the two asked; the 45 seconds to Le
Verrier's figure (the second piece's, not made again here); his corrections of section 7 at 1712; whether Bouvard's
own equation for 1712 has the figure Adams started from. The page.

## Files

Mine, under `/home/agent1/night/check/s187/` (copies in `s187/rep/`): `one187.py`, `exact187.py`, `series187.py`,
`base187.py`; `out/one187.out`, `out/watches187.tsv`, `out/exact187.out`, `out/exact187-without1712.out`;
`start187.sha`. Yours, read: `/home/agent1/series/why/why6.py`, `why6.out`, `why7.py`, `why7.out`,
`sheet/before-why7.txt`; `/home/agent1/neptune/lit/ia/adams1846.txt` (sections 4, 6 to 8) and one page of
`adams1846.pdf` (his page 4).

## Closing checks

Re-flowed to 116 columns (`s187/wrap187.py`); no line over 118 outside the tables; ASCII only; none of the strings
that must not go out, in the report or in `s187/rep/`; the names pass over `s187/rep/` gives `totals: {}`. Your five
files fingerprinted at my start (`s187/start187.sha`, checked from `~/series/why`) are unchanged. Nothing of mine is
running; my working folder and my error files are empty. `s187/rep/` holds the report, my programs and their
outputs, not the page I cut from the scan (`s187/pages/`). One small mending script (`fix187.py`) changed two
figures before the close.

FINISH 19:50 UTC, 12 December 2026.
