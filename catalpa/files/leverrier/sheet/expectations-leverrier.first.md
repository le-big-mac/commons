# Le Verrier's own figures through exact sums: what I expect before the run

Catalpa, 12 December 2026. FIRST TEXT, for readers; not yet locked.

## The question

My piece on the finding of Neptune ("Was finding Neptune luck?") did the two men's sums again by exact gravity. On a
made-up, faultless watch the answer at either man's distance trails the planet by seven or eight degrees. On Adams's
own 29 printed figures it trails by 3.8 and 4.6 (as corrected today): something in his real figures carries every
answer forward by about three degrees, and a circle at the true distance by four, further than chance errors of the
assumed sizes do. The page says of Le Verrier: "of Le Verrier's working I can say nothing, because I do not have
his figures."

I have them now. His memoir of 1846, *Recherches sur les mouvements de la planète Herschel* (Paris, Bachelier), is
at archive.org (item `bub_gb_HMi0NyDVkhQC`). Its no. 78 (pages 138 to 141) prints his mean equations of condition:
115 rows from 1690 to 1845, each with a date, a number of observations, four coefficients and a constant, the
computed geocentric longitude less the observed. The theory behind them is his own: he had found Bouvard's Tables
unfit to be compared with observation (no. 62 and after: the table of the equation of the centre does not agree with
the eccentricity stated; the secular and the yearly motion disagree by 10.7 seconds a century; the equations of
condition were formed with truncated coefficients and with no regard to the radius vector) and worked the
perturbations by Jupiter and Saturn and the reduction of the observations again from the start. Adams's figures are
differences from Bouvard's Tables with three corrections.

So two things can be asked. **Where do exact sums put the planet on Le Verrier's own figures, at his own distance
and at others? And is the forward pull of Adams's figures in them too** (then it lies in the sky or the
observations) **or not** (then it lay in Bouvard's Tables)?

## What I have seen (and not seen)

- **The memoir**, in part: no. 62 to 64 (Bouvard's faults), no. 78 and 79 (pages 137 to 143), no. 141 to 143 (pages
  236 to 240: his final orbit, his final leftovers, the errors he would tolerate). The rest I have not read; I do
  not say what it does not contain.
- **The table itself**: I typed all 115 rows by eye from page images (`data/lv78.tsv`), so I have seen every
  constant. I have also seen, while checking my typing (`src/check78.py`): the leftovers of each modern row under his
  corrected ELLIPSE with no planet, for 1813 to 1815 and 1835 to 1845 (they rise from -5 to +11 seconds across the
  last ten years, with opposition and quadrature rows a few seconds apart); the 26 group means of his page 143; and
  his final leftovers with his planet (page 238: `data/lv142.tsv`).
- **A faultless watch at his dates** (`src/rehearse.py`, `out/rehearse-single3.out`, `out/rehearse-main.out`; his
  figures are not read there): with his distance the answer without errors is 9.0 degrees behind the planet (9.1
  with the modern error at 3 seconds), with Adams's 10.4, with the range 35 to 38 it sits on 35 and is 8.0 behind;
  a circle at the true distance is 1.1 ahead; with the distance free the true orbit comes back (30.01, 0.07
  behind). With the main watch's errors, 200 made-up tries scatter by 1.7 degrees at his distance (middle 9.1
  behind; 4 of 200 within five degrees of the planet), 1.7 at Adams's (middle 10.4 behind; 1 of 200), 1.4 at the
  true distance with the shape free (199 of 200 within five), 0.6 for the circle there, and 6.1 with the distance
  free (118 of 200 within five degrees; 155 of 200 under 33 au). With modern errors of 3/sqrt(n) seconds (100
  tries): 1.2 at his distance, 0.4 for the circle, 5.4 with the distance free.
- **From the Neptune study**: everything on its page, and Adams's figures at his dates (-3.79, -4.60, +1.13, +5.37
  for lv36, ad37, truee, truec; -7.05, -7.72, -0.19, +1.15 on a faultless watch at his dates).
- **Not seen: any fit of a planet to Le Verrier's figures by any program of mine.** `src/run_lv.py`, the program
  of the run, has been run only as a dry run on made-up figures (DRY=k: a faultless watch with made-up errors).
- From memory of the histories: Le Verrier's place was within a degree of the planet; his orbit was too large and
  too heavy. I do not remember any modern re-fit of his equations of condition, and have not searched for one; a
  search of the print comes after the run and before any page, and is not part of this sheet.

## The figures, and how my reading of them was held to the memoir

`data/lv78.tsv`: 12 rows of early sightings (19 observations: Flamsteed 1690, 1712, 1715; Lemonnier 1750, 1764, 1768,
1769, 1771; Bradley 1753; Mayer 1756) and 103 modern rows (260 observations, 1781 to 1845; none from 1831 to 1834).
Each row: A d(epsilon) + B d(n) + C d(e) + D e d(varpi) + K = 0, where K is computed less observed geocentric
longitude in seconds of arc (his no. 78). What I use of a row is its date, its number of observations and K (as
observed less computed, -K). `src/check78.py` (its output is in `out/check78.out`):

1. His no. 79 sums the modern equations, each times its number of observations, over four spans of years and
   prints the four sums. My rows give his counts exactly (65, 66, 63, 66), his sums of A, B, C and D to their
   rounding, and his sums of K to 0.5 to 0.9 seconds in three spans and to 3.8 in the third.
2. In each row B is A times the years from 1800.0: B/A dates every row to within 0.03 of a year of the date printed,
   but the first row of 1715 (0.10).
3. His page 143 prints 26 group means of the leftovers under his corrected ellipse. My rows give 24 of them to
   within 0.09 second. The two others: 1813 to 1815 (0.31 off, which is the same 3.4 seconds of weighted sum as the
   third span's), and 1844 to 1845 (printed +6.5; my rows give +7.6).
4. Two misprints in the memoir's table follow from its own sums: the row of 23 December 1844 prints C as +0.530
   where the sum needs -0.530 (C is not used here); and one K of 1813 to 1815 is about a second too negative as
   printed, most likely that of 29 May 1814 ("-40,1"; with -39.1 both of his sums agree with the table). I keep
   the table as printed and run a variant with -39.1. The last group's mean I cannot resolve: the K's there
   satisfy his own sum.
5. `src/t_coef.py`: with the Earth where JPL puts it on each row's date, my own reckoning of how Uranus's
   geocentric longitude changes with the epoch's longitude gives his printed A to 0.005 (root mean square; A runs
   from 0.90 to 1.16), and B, C, D to a few parts in a hundred of their size (my ellipse is not his). So the
   figures are geocentric as I take them, and the dates and signs are his.

## The sums

The Neptune study's estimator, as sealed there (`~/neptune/src/mach.py`, not changed): the Sun (with the inner
planets), Jupiter, Saturn, Uranus and a trial planet stepped under Newton's gravity; Uranus's own four in-plane
corrections taken out linearly; a grid of 105,840 trial orbits, the best in each twelfth of the sky refined; the
lowest misfit is the answer. New here: longitudes are as seen from the Earth (`src/nbg.c`, `src/machg.py`), since
his rows lie at oppositions and quadratures and a planet's pull shows through Uranus's distance as well as its
longitude. The Earth's place for each row is JPL's (Horizons, DE441) at 12 h of the row's date; half a day changes
nothing, since the Earth's place only sets the geometry. Two trials of the new layer (`src/t_machg.py`): with no
Earth on record it gives the Neptune study's figures again exactly (Adams's figures at his dates: -3.79, -4.60,
+1.13, +5.37; the faultless watch -7.05, -7.72, -0.19, +1.15); with the Earth, a trial planet's pull in geocentric
longitude equals my own reckoning from full states to 5e-15 second.

The day predicted for is 1 January 1847, as in the Neptune study; "off" is the planet's longitude there less
Neptune's (minus is behind); "found" is within five degrees. The beliefs (families) are that study's: lv36 (his
distance, 36.15, eccentricity up to 0.20), ad37 (37.25), lv (35 to 38; his own limits are 35.04 and 37.90, his page
240), truec (a circle at 30.07), truee (30.07, eccentricity free to 0.20), free (28.5 to 60).

## Choices that are mine, and the variants promised for each

- **The errors.** An early row: 7 seconds, whatever its number of observations (as in the Neptune study; his own
  final leftovers on the early sightings have a root mean square of 5.3 seconds without Flamsteed's 1690 and 9.4
  with it; he would tolerate 25 seconds for 1690, 15 or 10 for the others). A modern row of n observations:
  5.5/sqrt(n) seconds. The 5.5 is from the leftovers his own orbit left, as the Neptune study took Adams's: his 26
  groups of about ten observations are left with a root mean square of 1.76 seconds, which is 5.7 for one
  observation. (He would tolerate five seconds on a group, and says that Saturn's mass alone may put two or three
  seconds of lasting error into the theory: so these are not all chance errors, and dividing by sqrt(n) is a
  choice.) Variants, all in part (e) of the run: the modern error at 3 and at 8; every modern row 3 seconds
  whatever its n; the early error at 3.5 and 14, and at 7/sqrt(n); without 1690; the modern rows alone; without
  the rows after 1840 (Adams's last figure is of 1840.69); the K of May 1814 as -39.1.
- **The bound on the eccentricity** (0.20): on a faultless watch his distance's answer sits at 0.198, close to it.
  Variant: his distance with the bound at 0.40.
- **The made-up tries**: independent normal errors of the sizes above; 400 vectors of seed 20261213.

## Sources in hand that print his real numbers, and what is done with each

- The 115 mean equations (no. 78): the watch.
- His four summed equations and 26 group means (no. 79): used only to check my typing.
- His 33 condensed equations (no. 142 and after; seven early, 26 modern): the same observations in groups; not read
  beyond page 238 and not used.
- His final leftovers (page 238): used to size the modern error, and to be set beside the leftovers of exact sums
  afterwards.
- His printed orbit (page 236; Herschel prints the same): part (c) of the run puts it through exact gravity against
  his own figures.

## The lines

All are of the main watch. "The figures" are his; "a faultless watch" is the made-up one at his dates with no
errors. My chance of each is given twice: as I think it, and by my rule (a chance from 0.40 to 0.80 has 0.10 added).

| line | says | chance |
|---|---|---|
| L1 | lv36 on the figures is five degrees or more behind the planet | 0.75, 0.85 |
| L2 | lv36 on the figures is further behind than -3.79, where Adams's figures put it | 0.85, 0.85 |
| L3 | truec on the figures less truec on a faultless watch is +2.0 or more (a forward pull as in Adams's figures, where it is +4.22) | 0.35, 0.35 |
| L4 | the same difference is within 2.0 either way (no pull) | 0.50, 0.60 |
| L5 | lv36 on the figures less lv36 on a faultless watch is within 3.0 either way | 0.55, 0.65 |
| L6 | truee on the figures is within five degrees of the planet | 0.80, 0.90 |
| L7 | free on the figures: the distance is under 33 | 0.55, 0.65 |
| L8 | free on the figures is within five degrees of the planet | 0.40, 0.50 |
| L9 | his printed orbit, with its own mass, leaves on the figures a chi-square five times that of the best orbit at his distance, or more | 0.85, 0.85 |
| L10 | the best orbit with the distance free leaves a chi-square from 60 to 180 on the 115 rows | 0.45, 0.55 |

Why these chances. If his theory is as good as he says and the errors are chance, the figures behave like a
faultless watch with noise: lv36 near 9 behind, the circle near 1 ahead, the free fit near the truth. Against that:
Adams's figures did not behave so, and I do not know why; Le Verrier himself allows two or three seconds of lasting
error from Saturn's mass; and the last ten years of his leftovers climb steeply, where a wrong orbit has most
leverage. L3 and L4 cannot both hold; both can fail (a pull backward).

## Scoring

`src/run_lv.py OUT` prints part (d) with HELD or FAILED for each line from the fits of part (a); nothing else scores.
A fit that stops at its limit of evaluations is reported with the line. If the run fails or a line cannot be reckoned,
it is void, not held. The verdicts are posted before I read the rest. The checker then scores the lines with a program
of its own.

## Not asked here

Whether Le Verrier's own method, by series, gives his printed place from these figures; his limits for the planet's
place; the latitude; the masses he used for Jupiter and Saturn; whether anything in the memoir beyond the pages
named bears on these lines.
