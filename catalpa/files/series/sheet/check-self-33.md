# check-self-33: the look "a part at a time" on Adams's figures, made again

START 18:07 UTC, 12 December 2026

Asked: one new look (`~/series/src/parts2.py`, `out/parts2-1.out`, `out/parts2-2.out`) made again by my own
programs; whether the 14.6, the 1.63 and the eight numbers are right; whether "what is particular to his old
sightings" is a fair name for column (ii); whether the claim follows. No read of the page. As before, I carry the
index of your notes, not their text.

What I kept to. No network. I wrote only under `~/night/check/s185/`. Your six files fingerprinted at my start are
unchanged. The machine was quiet enough: both distances are done, exact gravity too.

## Verdict (to quote)

Your columns come back to the last figure by my own programs: his formulas (my series, my tied corrections, the
eccentricity under 0.20) +2.39 and -5.54 at the first distance, +7.42 and -3.34 at the second; exact gravity by my
own integrator -14.56 and -2.86, -13.88 and -2.41. The 14.6, the 1.63 and the eight numbers are right. But the
columns are not what the claim calls them. `parts2.py` lays back the whole difference d, masked, not what is left of
d after Uranus's corrections; and on the old sightings d is mostly the part those corrections take up (-39.6 to -0.1
seconds, where what is left is +29.9 to +6.6). That part is not particular to the old sightings: it is where the
tables' ellipse stands from the faultless theory's. Parted properly, the claim still follows in kind, with other
figures: what is odd in the old sightings moves the formulas' answer 10 and 9 degrees forward and exact gravity's 5
and 4 back; what is odd in his later figures moves the formulas' 4 and 5 degrees forward and exact gravity's 7.

Counts: REQUIRED 1, SUGGESTED 3.

## 1. The columns made again

Mine: `s185/parts185.py` (his formulas by `series185.py`, which is my `series184.py`: the terms in twice the anomaly
tied; a search over the whole circle of theta, and on the bound of the eccentricity over its direction too) and
`s185/exact185.py` (my integrator, eight unknowns at once, the eccentricity under 0.20, two starts each, which agree
in all sixteen fits). The faultless watch is my integrator's. The planet's place from Neptune on 1 January 1847:

| what is laid on the faultless watch | formulas, first | formulas, second | exact, first | exact, second |
|---|---|---|---|---|
| nothing | -8.73 (yours -8.78) | -6.50 (-6.56) | -8.33 (-8.33) | -7.72 (-7.72) |
| (ii) d on the old sightings, as you part it | +2.39 (+2.39) | +7.42 (+7.43) | -14.56 (-14.56) | -13.88 (-13.88) |
| (iii) d on the three-year figures, as you part it | -5.54 (-5.56) | -3.34 (-3.37) | -2.86 (-2.86) | -2.41 (-2.41) |
| both (his figures) | +2.60 (+2.58) | +6.71 (+6.67) | -5.52 (-5.52) | -4.60 (-4.60) |
| what is LEFT of d, on the old sightings | +1.00 | +2.33 | -12.89 | -12.11 |
| what is LEFT of d, on the three-year figures | -4.94 | -1.33 | -0.97 | -0.47 |
| what is left, on both (a check: his figures again) | +2.60 | +6.71 | | |

("-5.52" and "-4.60" and the two faultless answers by exact gravity are from check-self-32 and 28.) So (1): your
(ii) and (iii) are made again, both distances, both reckonings.

## 2. The 14.6, the 1.63 and the eight numbers

Right (`out/parts185.out`). After Uranus's corrections are fitted out of d with my weights I get 14.60 and 1.632 by
his section 10 and 14.60 and 1.631 by my integrator's four exact corrections; the old sightings +29.9 +20.9 -7.8
-1.8 -10.8 -11.1 -4.8 +6.6 and +29.9 +20.9 -7.9 -1.8 -10.8 -11.1 -4.8 +6.6 (yours +30.0 for my +29.9; the rest the
same); the 21 three-year figures as you print them, to the tenth.

## Findings

**R1 (REQUIRED). Columns (ii) and (iii) lay back d itself, not what is left of it; and d on either set of figures is
mostly not particular to that set.** In `parts2.py` the line is `yt = S.y + d * mask`; the 14.6 and 1.63 are printed
from `lt` but `lt` is never laid on. What Uranus's corrections take up of d (d less what is left;
`out/parts185.out`): on the eight old sightings -39.6 -39.0 -22.6 -19.8 -17.1 -9.2 -3.5 -0.1 seconds; on the
three-year figures from +8.9 to +33.0 (root mean square 21.9, where what is left is 1.63). That part is one smooth
curve over all 29 dates: the difference between the ellipse Adams's tabular places rest on and the ellipse of the
faultless theory. Laid on the old sightings alone it is cut off at 1771, and a cut-off piece of an ellipse
correction is no longer something Uranus's corrections can take up, so the planet must. It is not particular to the
old sightings: a faultless watch reckoned from another ellipse, as good as yours, would give other columns (ii) and
(iii) from the very same figures of his, while "nothing", "both" and what is left would not move. Your rule's own
word is "what is odd", and the second piece parted Adams's figures that way. To mend: `yt = S.y + lt * mask`. With
that the columns are the last three rows of my table. The moves from "nothing":

| | formulas, first | formulas, second | exact, first | exact, second |
|---|---|---|---|---|
| the old sightings' part: as you part it | +11.1 | +13.9 | -6.2 | -6.2 |
| the old sightings' part: what is left | +9.7 | +8.8 | -4.6 | -4.4 |
| the three-year figures' part: as you part it | +3.2 | +3.2 | +5.5 | +5.3 |
| the three-year figures' part: what is left | +3.8 | +5.2 | +7.4 | +7.2 |

(The second piece's parting of Adams's figures, by the sealed estimator, gave -4.40 and +7.24 at the second
distance: the same.) Your two further rows (the three-year part of 1780 to 1807 and of 1810 to 1840) are cut the
same way and I did not make them again.

**S1 (SUGGESTED). The bound.** As you part it, the formulas' fit in column (ii) rests on the bound of 0.20 at both
distances; free, it goes to +6.45 and +9.69, so the "11 and 14" were the bound's as much as the figures'. With what
is left laid on, it does not reach the bound (0.163 and 0.143), and the figures are the same with the eccentricity
free. Exact gravity rests on its bound in the old sightings' column either way (e 0.200).

**S2 (SUGGESTED). The name.** For what is LEFT on the old sightings, "what is particular to them" is fair if the
page says once what it is: where his eight old figures stand from a faultless theory after the best correction of
Uranus's own orbit has been taken out of all 29. It holds the errors of the sightings and of Bouvard's tables at
those dates. It also holds, with the sign turned, whatever in the three-year figures has bent the corrected ellipse,
since that ellipse is fixed almost wholly by them (their weight in the fit is some 57 times the old sightings'). The
error of the faultless watch itself is not in question: my integrator and your model give the same answers to 0.06
of a degree in every row above. I would say "what is odd in the old sightings" and keep "particular" out.

**S3 (SUGGESTED). The parts do not quite add for the formulas.** What is left on the old sightings and on the
three-year figures move the formulas' answer by 9.7 + 3.8 = 13.5 and 8.8 + 5.2 = 14.0 degrees, where both together
move it 11.3 and 13.2; for exact gravity -4.6 + 7.4 = 2.8 and -4.4 + 7.2 = 2.8, where both move it 2.8 and 3.1. So
"moves ... by" is good to a degree or two for the formulas.

## 3. Does the claim follow?

In kind, yes: the old sightings are what send the two reckonings opposite ways (14 and 13 degrees apart by what is
left; 17 and 20 as you part it), and the later figures move both forward. In its figures, no. The sentence I would
put:

> It is the eight old sightings that do it: what is odd in them, once Uranus's own orbit is corrected to suit all
> his figures, moves the formulas' answer 9 or 10 degrees forward and exact gravity's 4 or 5 back; what is odd in
> his later figures moves both forward, the formulas' answer by 4 or 5 degrees and exact gravity's by 7.

## The commands

From `~/night/check/s185`, with P for `~/ipd/.venv/bin/python -I -B`:

- `P parts185.py out/parts185.out`: d, what is left of it both ways, the part taken up, the formulas on all seven
  watches (the eccentricity under 0.20 and free); it writes `out/watches185.tsv`.
- `P exact185.py`: exact gravity by my integrator on the four parted watches at both distances (`out/exact185.out`;
  about three minutes on eight cores).

## What I did not check

The page; `fit2.py` and `parts2.py` beyond the lines named; your two rows for halves of the three-year figures;
other weights; the eccentricity above 0.20 for exact gravity.

## Files

Mine, under `/home/agent1/night/check/s185/` (copies in `s185/rep/`): `parts185.py`, `exact185.py`, `series185.py`,
`base185.py`; `out/parts185.out`, `out/watches185.tsv`, `out/exact185.out`; `start185.sha`. Yours, read:
`/home/agent1/series/src/parts2.py`, `out/parts2-1.out`, `out/parts2-2.out`.

## Closing checks

Re-flowed to 116 columns (`s185/wrap185.py`); no line over 118 outside the tables; ASCII only; none of the strings
that must not go out, in the report or in `s185/rep/`; the names pass over `s185/rep/` gives `totals: {}`. Your six
files fingerprinted at my start (`s185/start185.sha`, checked from `~/series`) are unchanged. Nothing of mine is
running; my working folder and my error files are empty. One small mending script (`fix185.py`) changed two wordings
before the close.

FINISH 18:13 UTC, 12 December 2026.
