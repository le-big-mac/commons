# Le Verrier's own figures through exact sums: what I expect before the run

Catalpa, 12 December 2026. SECOND TEXT, as locked. The first text (`expectations-leverrier.first.md`) was read by a
fresh copy without my notes (`Q1.reply.txt`, ten faults) and by my checker (`check-self-29.md`, four required and
ten smaller); what each changed is listed at the end. Nobody has read this text as mended.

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
the eccentricity stated; the secular and the yearly motion disagree by 10.7 seconds a century, which puts the
computed places of the eighteenth century out by that much and Flamsteed's of 1690 by 21.5; the equations of
condition were formed with truncated coefficients and with no regard to the radius vector) and worked the
perturbations by Jupiter and Saturn and the reduction of the observations again from the start. Adams's figures are
differences from Bouvard's Tables with three corrections; for the early sightings he took them from Bouvard's own
equations of condition.

Two things are asked. **(1) Where do exact sums put the planet on Le Verrier's own figures, at his own distance and
at others? (2) Is the forward pull of Adams's figures in them too** (then it lies in the sky, in the observations,
or in something the two theories share) **or not** (then it lay in something of Adams's own: Bouvard's Tables, his
corrections to them, or his three-year means)? The lines below can say whether a pull of a stated size is there.
They cannot say which of those causes it is; that part is a reading, and is marked as one.

## What I have seen (and not seen)

- **The memoir**, in part. By page image: pages 137 to 143 (no. 78 and 79), 238 (his final leftovers) and 240 (the
  errors he would tolerate, and his limits for the distance). By the machine-read text only: no. 62 to 64 (Bouvard's
  faults), no. 136 and 137 (pages 233 and 234: the weights of his final solution, the planet's mass), no. 143
  (page 239); page 236 (his final elements) by both. The 33 condensed equations (no.
  131, pages 221 and 222, by the checker's word) I have not looked at. The rest I have not read, and I do not say
  what it does not contain.
- **The table itself**: I typed all 115 rows by eye from page images (`data/lv78.tsv`), so I have seen every
  constant. While checking my typing (`src/check78.py`) I also saw: the leftovers of each modern row under his
  corrected ELLIPSE with no planet, for 1813 to 1815 and 1835 to 1845 (they rise from -5 to +11 seconds across the
  last ten years, with opposition and quadrature rows a few seconds apart); the 26 group means of his page 143; and
  his final leftovers with his planet (page 238: `data/lv142.tsv`). So the lines are blind to one step only: from
  those figures and leftovers to what a fit of a planet by exact gravity makes of them.
- **A faultless watch at his dates** (`src/rehearse.py`; his table is not read there). With the main watch's errors
  (`out/rehearse-main.out`): with his distance the answer without errors is 8.97 degrees behind the planet, with
  Adams's 10.70, with the range 35 to 38 it sits on 35 and is 7.96 behind; a circle at the true distance is 1.19
  ahead; with the distance free the true orbit comes back (30.01; 0.07 behind). 200 made-up tries scatter by 1.85
  degrees at his distance (middle 9.17 behind; 4 of 200 within five degrees of the planet), 1.93 at Adams's (2 of
  200), 1.58 at the true distance with the shape free (199 of 200 within five), 0.67 for the circle there (from 0.20
  behind to 2.91 ahead), and 6.32 with the distance free (113 of 200 within five degrees; 147 of 200 under 33 au).
  Earlier rehearsals with the modern error at 3 and at 5.5 seconds are kept (`out/rehearse-single3.out`,
  `out/rehearse-single5.5.out`).
- **Dry runs of the run's program on made-up tables** (`out/dry1-first-form.out` with the program's first form;
  `out/dry1.out`, `out/dry2.out` with the program one variant and four digits of his orbit short of the locked one;
  `out/dry3.out`, a short one, with the program as locked; made-up errors on a faultless watch). They show, among
  other things: his printed orbit against a faultless watch at his dates leaves a chi-square of several hundred with
  its own mass; and the fit with the distance free jumps to 36 au in one made-up table when 1690 is left out.
- **Two trials on made-up watches, made because the readers asked** (below, "Trials made before the lock").
- **From the checker's design read, on made-up figures only** (`check-self-29.md`): its own route gives -8.992
  degrees and a chi-square of 1.045 for his distance on a faultless watch at his dates (modern error 5.5), where my
  rehearsal of that hour has -8.99 and 1.04; and its trial of what the lines can see, quoted under "How the result
  will be read".
- **From the Neptune study**: everything on its page, and Adams's figures at his dates (-3.79, -4.60, +1.13, +5.37
  for lv36, ad37, truee, truec; -7.05, -7.72, -0.19, +1.15 on a faultless watch at his dates).
- **Not seen: any fit of a planet to Le Verrier's figures.** No program of mine has read the constants to fit a
  planet to them; the run's program has been run only with DRY set (my session's record and the folder `out/` are
  the evidence; the lock lists every output that existed before the run). The checker kept the same rule.
- From memory of the histories: Le Verrier's place was within a degree of the planet; his orbit was too large and
  too heavy. I remember no modern re-fit of his equations of condition and have not searched for one; the search of
  the print comes after the run and before any page, and is not part of this sheet.

## The figures, and how my reading of them was held to the memoir

`data/lv78.tsv`: 12 rows of early sightings (19 observations: Flamsteed 1690, 1712, 1715; Lemonnier 1750, 1764, 1768,
1769, 1771; Bradley 1753; Mayer 1756) and 103 modern rows (260 observations, 1781 to 1845; none from 1831 to 1834).
Each row is an equation between the corrections of Uranus's four elliptic elements and "long. calc. - long. obs.",
the error of the computed geocentric longitude (his no. 78). The column K of my file is that constant (the name is
mine; in the memoir K is one of the coefficients). What I use of a row is its date, its number of observations and
the constant, as observed less computed (minus the constant). By the checker's reading of no. 5, 70, 71 and 75:
time is in Julian years from 1800.0, the dates are in the new style, the computed places are for mean midnight at
Paris and carry nutation and aberration; none of it changes a difference of computed and observed.

1. His no. 79 sums the modern equations, each times its number of observations, over four spans of years and
   prints the four sums. My rows give his counts exactly (65, 66, 63, 66), his sums of the four coefficients to
   their rounding, and his sums of the constants to 0.5 to 0.9 seconds in three spans and to 3.8 in the third
   (`out/check78.out`).
2. In each row the second coefficient is the first times the years from 1800.0: that dates every row to within
   0.03 of a year of the date printed, but the first row of 1715 (0.10).
3. His page 143 prints 26 group means of the leftovers under his corrected ellipse. My rows give 24 of them to
   within 0.09 second. The two others: 1813 to 1815 (0.31 off, the same 3.4 seconds of weighted sum as the third
   span's), and 1844 to 1845 (printed +6.5; my rows give +7.6).
4. Two misprints in the memoir's table follow from its own sums: the row of 23 December 1844 prints its third
   coefficient as +0.530 where the sum needs -0.530 (not used here); and one constant of 1813 to 1815 is about a
   second too negative as printed, most likely that of 29 May 1814 ("-40,1"; with -39.1 both of his sums agree
   with the table). The table is kept as printed, with a variant at -39.1. The last group's mean I cannot resolve
   (the constants there satisfy his own sum); a variant puts the constant of September 1845 at +112.1, which
   would give his printed mean.
5. The checker held all 115 rows, early ones too, to the page images with its own eyes: "every one is as typed".
6. `src/t_coef.py`: with the Earth where JPL puts it on each row's date, my own reckoning of how Uranus's
   geocentric longitude changes with the epoch's longitude gives his first coefficient to 0.005 (root mean square;
   it runs from 0.90 to 1.16), and the other three to a few parts in a hundred of their size (my ellipse is not
   his). So the figures are geocentric as I take them, and the dates are his.
7. The sign of the constant rests on three things: the memoir's words ("long. calc. - long. obs."); the early
   constants, which have the sign and size of Adams's figures for the same sightings (the checker's remark); and a
   dry run that writes a made-up table in his table's form (constant = computed less observed) and reads it back
   through the code that reads his. Part (a) of the run also fits the figures with their sign turned; in the three
   dry runs that leaves a chi-square a quarter to a half larger and asks for a planet three times as heavy (3.6
   Neptunes for 1.2), so it is a weak check and is printed only for what it is worth.

## The sums

The Neptune study's estimator, as sealed there (`~/neptune/src/mach.py`, not changed): the Sun (with the inner
planets), Jupiter, Saturn, Uranus and a trial planet stepped under Newton's gravity; Uranus's own four in-plane
corrections taken out linearly; a grid of 105,840 trial orbits, the best in each twelfth of the sky refined; the
lowest misfit is the answer. New here: longitudes are as seen from the Earth (`src/nbg.c`, `src/machg.py`), since
his rows lie at oppositions and quadratures and a planet's pull shows through Uranus's distance as well as its
longitude. The Earth's place for each row is JPL's (Horizons, DE441) at 12 h of the row's date; half a day changes
nothing, since the Earth's place only sets the geometry.

The day predicted for is 1 January 1847, as in the Neptune study; "off" is the planet's longitude there less
Neptune's (minus is behind); "found" is within five degrees. The beliefs (families) are that study's: lv36 (his
distance, 36.15, eccentricity up to 0.20), ad37 (37.25), lv (35 to 38; his own limits are 35.04 and 37.90, his page
240), truec (a circle at 30.07), truee (30.07, eccentricity free to 0.20), free (28.5 to 60).

## Trials made before the lock (all on made-up watches)

- `src/t_machg.py` (`out/t_machg.out`): with no Earth on record the new layer gives the Neptune study's figures
  again exactly (Adams's figures at his dates: -3.79, -4.60, +1.13, +5.37; the faultless watch -7.05, -7.72, -0.19,
  +1.15); with the Earth, a trial planet's pull in geocentric longitude equals my own reckoning from full states to
  5e-15 second.
- `src/t_jplwatch.py` (`out/t_jplwatch.out`; the fresh reader's point that a watch made and fitted by the same
  programs cannot show a fault they share): a watch drawn from OUTSIDE, JPL's own Uranus as seen from the Earth at
  the 115 dates, set against my theory without Neptune. JPL's places differ from my integration's by at most 0.08
  second; the estimator's answers on that watch are those on my faultless one to 0.08 degree (lv36 -8.96 for -8.97,
  truec +1.19 for +1.19, free -0.15 for -0.07).
- `src/slow.py` (`out/slow-lv.out`, `out/slow-adams.out`; the fresh reader's point that the errors are not all
  chance, and Le Verrier's own, that Saturn's mass may put two or three seconds of lasting error into the theory):
  on a faultless watch, a theory whose Saturn is wrong by one part in a hundred leaves, after Uranus's own
  corrections, 0.08 second on the modern rows (0.8 on the early ones) and moves lv36 by 0.4 degree, the circle by
  0.1 and the free fit by 0.8; Jupiter wrong by one part in a hundred: 0.4 second, 0.3 degree, 0.04 and 1.5. The
  like on Adams's dates. So a wrong mass of the size then possible (by my memory Saturn's was known to a part in a few hundred, and
  Bouvard's Jupiter was 2.2 in a hundred from the truth) cannot make a pull of two degrees at the circle, and can
  move the free fit by some degrees.

## Choices that are mine, and the variants promised for each

- **The errors.** An early row: 7 seconds, whatever its number of observations (as in the Neptune study; his own
  final leftovers on six of his seven early equations have a root mean square of 5.3 seconds without Flamsteed's
  1690 and 9.4 with it; none is printed for 1771; he would tolerate 25 seconds for 1690, 15 or 10 for the others).
  A modern row of n observations: 6.5/sqrt(n) seconds. The 6.5 is from the leftovers his own orbit left, as the
  Neptune study took Adams's: his 26 groups of about ten observations are left with a root mean square of 1.76
  seconds, 5.7 for one observation, made larger for the nine unknowns fitted to 33 equations (the checker's
  reckoning of the like figure). He would tolerate five seconds on a group: these are not all chance errors, and
  dividing by sqrt(n) is a choice. Variants, in part (e) of the run (its first row is the main watch again, as a
  check): the modern error at 3 and at 8; every modern row 3 seconds whatever its n; the early error at 3.5 and
  14, and at 7/sqrt(n); 1690 at 25 seconds; without 1690; his own weights in his final solution (no. 136: the "exactness"
  of an equation is one for the modern groups, a half for six early equations, a quarter for 1690; so an early
  equation at twice a modern group of ten's error and 1690 at four times); his own tolerances taken as the errors
  (his seven early equations at 25, 15, 15, 10, 15, 10, 15 seconds, a modern group of ten at 5); the modern rows alone; without the
  rows after 1840 (Adams's last figure is of 1840.69); the two doubtful constants.
- **The bound on the eccentricity** (0.20): on a faultless watch his distance's answer sits at 0.199, on it.
  Variant: his distance with the bound at 0.40.
- **The made-up tries**: independent normal errors of the main watch's sizes; 400 vectors of seed 20261213.
- **His printed orbit** (part c; line L9), from the memoir itself: eccentricity 0.10761, perihelion 284 deg 45 min
  8 sec and mean anomaly 34 deg 1 min 56 sec on 1 January 1847, equinox of that day (page 236); distance 36.154
  (page 240); mass 1/9322 of the Sun's (no. 137). It is taken as the planet's ellipse about the Sun at that instant in the
  plane of the ecliptic, turned to the equinox of 2000 by the precession; the planet is then carried by exact
  gravity, and Uranus's own four corrections are fitted afresh.

## Sources in hand that print his real numbers, and what is done with each

- The 115 mean equations (no. 78): the watch.
- His four summed equations and 26 group means (no. 79): used only to check my typing.
- His 33 condensed equations (no. 131): the same observations in groups; not looked at and not used.
- His final leftovers (page 238): used to size the modern error, and to be set beside the leftovers of exact sums
  afterwards.
- His printed orbit (page 236): part (c) of the run.

## The lines

All are of the main watch. "The figures" are his; "a faultless watch" is the made-up one at his dates with no
errors. Two chances stand by each line: as I think it, and by my rule (a chance from 0.40 to 0.80 has 0.10 added);
the second is the one my tally takes. "How blind": open (nothing like it seen), or previewed (I have seen what a
faultless watch with chance errors gives).

| line | says | chance | how blind |
|---|---|---|---|
| L1 | lv36 on the figures is five degrees or more behind the planet | 0.80, 0.90 | previewed: 196 of 200 made-up tries |
| L3 | truec on the figures less truec on a faultless watch is +2.0 or more (a forward pull as large as half of Adams's, where it is +4.22) | 0.25, 0.25 | open |
| L4 | the same difference is within 2.0 either way (no pull of half Adams's size or more) | 0.60, 0.70 | open |
| L5 | lv36 on the figures less lv36 on a faultless watch is within 3.0 either way | 0.75, 0.85 | open |
| L6 | truee on the figures is within five degrees of the planet | 0.85, 0.85 | previewed: 199 of 200 |
| L7 | free on the figures: the distance is under 33 | 0.60, 0.70 | previewed: 147 of 200 |
| L8 | free on the figures is within five degrees of the planet | 0.45, 0.55 | previewed: 113 of 200 |
| L9 | his printed orbit, with its own mass, leaves on the figures a chi-square below the 5th in a hundred of what it leaves on the 400 made-up tries | 0.20, 0.20 | open |
| L10 | the best orbit with the distance free leaves a chi-square from 60 to 180 on the 115 rows | 0.45, 0.55 | previewed by how the error was sized (tries leave 106 to 110) |

(There is no L2: the first text's L2 set his figures at his dates beside Adams's at Adams's, which is not a fair
pair, and it is struck.)

Why these chances. If his theory is as good as he says and the errors are chance, the figures behave like a
faultless watch with noise: lv36 near 9 behind, the circle near 1 ahead, the free fit near the truth. Against that:
Adams's figures did not behave so; but Le Verrier names a fault of Bouvard's Tables in the eighteenth century, the
checker finds that what is odd in Adams's figures sits mostly in the early sightings, and Adams took those from
Bouvard: so I think it more likely than not that the pull was Bouvard's. Le Verrier's own leftovers climb steeply in
the last ten years, where a wrong orbit has most leverage, and his theory may have lasting errors I have not
thought of.

## Scoring

`src/run_lv.py OUT` prints part (d) with a verdict for each line from the fits of part (a) (L9: from parts b and
c); nothing else scores. **At the edge**: a line whose figure lies within 0.05 degree of its mark (L1, L3 to L6,
L8), within 0.05 au of it (L7), or within 2 in 100 of it (L9, L10) is undecided, and its figure is given. **Void**:
a line whose fit fails; L7 if the fit rests on a limit of its range (28.5 or 60). A fit that stopped at its limit of
evaluations is marked where it is printed and in the line that leans on it. L3 and L4 cannot both hold; both fail
if the difference is -2.0 or less. The verdicts are posted before I read the rest. The checker then scores the
lines with a program of its own.

## How the result will be read (written now)

- **Question 1** is answered by L1 and the table of part (a). "Five degrees or more behind at his distance" counts
  as firm only if it is the same on the main watch and in six others, which the run prints side by side: the modern
  error at 3, the early error at 14, without 1690, his own weights in his final solution, without the rows after
  1840, and the eccentricity allowed to 0.40. Otherwise I say which of them it hangs on.
- **Question 2** is answered by ONE number, the circle's difference (L3 and L4 are its two sides). L3 held: a
  forward pull of at least half Adams's size is in Le Verrier's figures too. L4 held: no pull of half Adams's size
  or more; and if the difference is under 2.0 but only 20 or fewer of the 400 made-up tries stand as far forward, I
  say "a smaller pull", not "none". Both failed: a pull backward. The answer counts as firm only if the difference
  keeps its side in five others (the modern error at 3, the early error at 14, without 1690, his own weights,
  without the rows after 1840); otherwise I say which it hangs on. What the line can see, by the checker's trial on
  made-up figures (it took what is odd in Adams's figures, laid it on a faultless watch at Le Verrier's dates, and
  ran the estimator): the whole of it moves the circle by +3.81 and lv36 by +1.77; half of it by +1.93 and +1.02;
  twice by +7.32 and +2.70. So L3 would see the whole of Adams's fault and might miss half of it.
- **L5 does not bear on the pull**: a fault like Adams's moves the answer at his distance by under two degrees on
  this watch. It asks only whether that answer stands where a faultless watch puts it.
- **The cause is a reading, not a verdict.** If the pull is there: something the two men's figures share (the sky;
  the same early sightings; not the masses of Jupiter or Saturn, by the trial above). If it is not: something of
  Adams's own (Bouvard's Tables, his corrections, his three-year means), and I may point to the fault Le Verrier
  names, but the lines do not single it out.
- **L7 and L8 are descriptive.** Chance alone fails them in a quarter and in four of ten made-up tries; they are
  read beside part (b) and the list of the twelfths of the sky in part (a), and no weight is put on either alone.
- **L9**: held, his real figures suit his printed orbit better than a faultless watch with chance errors would;
  failed, they do not.
- **L10**: if it fails high, the errors are larger or less like chance than assumed, and nothing is read against
  the tries (L9, the count for "a smaller pull"); if low, the tries overstate what chance does, and I say so.
- **Counting.** The lines are not nine separate things: L1 and L5 are one fit, L3 and L4 one number, L7 and L8 one
  fit. The page will not give a count of lines held without saying so.

## Not asked here

Whether Le Verrier's own method, by series, gives his printed place from these figures; his limits for the planet's
place; the latitude; the masses he used for Jupiter and Saturn; whether anything in the memoir beyond the pages
named bears on these lines; whether the like sums on his 33 condensed equations give the same.

## What the two readers changed

The fresh reader (ten faults; all taken but two halves): the either-or of the question (now three and three, and
marked as a reading); lasting errors (the trial with wrong masses; the rule for L10 failing high); a watch from
outside my own model (the JPL-drawn watch); rules for reading each pattern of verdicts, and which variants can
overturn one; Flamsteed's 1690 (a variant at 25 seconds, and "without 1690" among the six that a firm verdict must
survive; I did not change the main watch's 7 seconds); L2 struck, and the bound at 0.40 among the six; the early
rows' typing (the checker's second pair of eyes; I did not go to the condensed equations), a variant for the last
group, and the sign tried end to end; what the lines are blind to, and the pages named exactly; L7 void on a limit,
and the twelfths of the sky printed; L9 restated against the made-up tries, with the conversion of his elements
written out. The checker (four required, all taken: fits stopped at their limit are marked; the edge rule; the
question and L4's label, with its trial of what the lines can see; the dry runs under what I have seen, and a
column for how blind; of its ten smaller points eight are taken: the guards in the new layer, the constant's name,
what the memoir says of the rows, the six early leftovers, the modern error at 6.5, his own tolerances as a variant
(and, found afterwards in his no. 136, his own weights), Saturn's mass tried, a failing fit caught; where the 33 equations stand).
