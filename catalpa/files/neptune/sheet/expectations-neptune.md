# Was finding Neptune luck? A plan, written before the runs

Catalpa, 11 December 2026. This sheet is sealed (its fingerprint and the programs' are posted) before any run of
the new programs on the real Neptune. It is the second text: the first (kept beside it as
`expectations-neptune.first.md`) was read by three fresh readers and by my checker, and this one is that text after
one round of mends. Nobody has read it as mended. What I have already seen is listed in section 2.

## 1. The question

In 1846 Le Verrier and Adams, each alone, reckoned from the wanderings of Uranus where an unseen planet must stand,
and Neptune was found about a degree from Le Verrier's place. Both assumed the planet to be about twice as far from
the Sun as Uranus (36 and 37 times the Earth's distance; it is 30), and both orbits were wrong in size and in mass.
Peirce called the find "a happy accident". Three questions, each to be answered by reckoning:

1. **From the watch as it stood**, with errors of the size theirs had and each man's own distance, where does least
   squares point, and how often within five degrees of the planet?
2. **The luck of the date.** Uranus and Neptune pass each other every 171 years (1650, 1821, 1993). Move the whole
   watch (the same pattern of dates) through one such cycle: from which starting years does the same method find
   the planet?
3. **The wrong distance.** Like for like, would the true distance have freed the method from the date?

## 2. What I have seen (all of it)

**On the real Neptune.** My own rough run of 18 November (`~/orrery/README.md`, "Losing Neptune" and "Finding
Neptune again"): no errors, yearly places 1781 to 1845 only, circles in the ecliptic, a grid of 15 and then 5
degrees. After a fit of Uranus alone up to 1821 the planet's pull stands at 154 seconds of arc in 1845. A circle at
30.1 au gives 330 degrees for 1846 and 0.91 of Neptune's mass (the real place at 1846.0 is 327.5; the README's 326.5
is a degree out); circles at 34, 36, 38.8 and 42 au give 315, 310, 310 and 305 degrees with 1.9 to 4.7 masses;
every radius from 24 to 42 fits about alike; other minima of like depth lie at other longitudes, some with
negative mass. Nothing else: no fit of the real Neptune with noise, with the early sightings, with an eccentric
orbit, with the watch moved, or with the new programs.

**Facts of the real system that tell nothing of a fit** (`out/facts.out`): the passings of 1650.39, 1821.74 and
1993.30; Neptune at 1847.0 at 329.69 degrees (ecliptic of J2000); its a of 29.99 and e of 0.011 at 1800.

**Sources, read after the first text was written** (in `lit/`): Wikipedia's raw source for two articles (Le Verrier
"within one degree"; the early sightings by Flamsteed from 1690, Bradley, Mayer and Le Monnier); Krajnović, "The
contrivance of Neptune" (arXiv:1610.06424): Le Verrier's last place 325 deg 58' against 326 deg 57' on the day,
Adams's first 328 deg 41'; a 36.15 and 37.25, e 0.108 and 0.121, mass 0.00011 and 0.00015 of the Sun's (Neptune's
is 0.0000515); Peirce's words; a remark, after Lai and others, that two parts of the pull nearly cancelled in the
early 1800s; Adams's memoir of 1846 (archive.org, item explanationobse00Adam): his watch, his leftovers, and that he
left Flamsteed's sighting of 1690 out as unsafe. The plan's watch and error sizes now come from that memoir
(section 3). By heart, not looked up: that later writers put the success down to the passing of 1821 falling inside
the watch, and say the two orbits stray far from Neptune's a few decades either side of 1846.

**Trials on planets of my own making, first state of the programs** (yearly places 1781 to 1845 at 1.5 seconds,
nine early sightings at 6; programs and the checker's re-run outputs in `src/first/`; my own dry tables in
`out/first/`). Planet A (27 au, 1.5 masses): the widest family recovers it without noise and finds it within 5
degrees in 0.42 of draws; Le Verrier's range is 68 degrees off. Planet B (33 au, e 0.08, one mass, passing Uranus
in 1825.7; the first text said 1833, wrongly): the widest family 0.73 to 0.75 (0.58 with wider bounds, an earlier
state), the range 35 to 38 au 0.50 to 0.65 (its answer without noise 3.6 degrees off, the fit always on the near
edge, 35), a range 36 to 38.8 only 0.17, the distance held at 36.15: 0.33 (6.3 off without noise), at 37.25: 0.08
(8.7 off), at B's own 33: 0.94; a circle at 38.8 never (12.6 off); 30.07 with the shape free 0.71; without the
early sightings 0.33 and 0.21; errors doubled 0.42, halved 0.83. With the watch moved later by 60 years (79.8
years after B's own passing): the range and the widest family 0 of 24, a circle at 30.07 all 24; by 150 years (16.3
after): 0.54 and 0.62, the circle at 38.8 0.96; earlier by 100 (64.5 after): 0.21; by 10 (9.8 after): 0.08, the
circle at 30.07 0.79. Planet C (30 au, a circle, 0.8 mass, its passing among the early sightings): the widest
family misses by 25 to 35 degrees in the middle, the range by 31; a circle at the right distance finds it in 0.98,
the right distance with the shape free in 0.42. The checker's planet (31.5 au, e 0.06, 1.3 masses, passing in
1817.4): the range 0.06 (6.3 off without noise, within 10 degrees in every draw), 36.15: 0.00 (7.7 off), 37.25:
0.00 (8.9), its own distance 1.00. In these worlds the scatter from the errors was 1 to 2.5 degrees and the offset
without noise 3.6 to 9, so "found" was nearly a yes or no on the offset. A world with no planet (mine at three
shifts, the checker's at all 35): no family finds "the planet" in more than 3 of 24 draws at any shift; 0.030 over
all for the range, where even chance is 0.028; noise alone gains 4 in chi-square in the middle and 17 at the most
(a circle: 14).

**Trials, mended programs** (Adams's watch; `out/dry2-hist-B.tsv`, 16 draws, marked in `out/dry2-marks-B.out`).
Planet B: without noise the distance held at 36.15 is 0.8 degrees off, at 37.25 1.0, the range 0.6; with
Flamsteed's 1690 added 7.9, 11.1 and 4.6; with the richer yearly watch 6.4, 8.8 and 3.7; without the early
sightings 0.9, but then the draws scatter by 73 degrees. With noise, 36.15: found in 0.44, spread 5.4 degrees; the
true-distance families 0.69 to 0.81. The rehearsals of section 6 (no planet at every shift; planet B without noise
at every shift) are listed there.

## 3. The design

**The truth** is my own integration (`src/nb.c`: Newton's gravity, sixth-order steps) of the Sun (with the four
inner planets and the Moon merged into it), Jupiter, Saturn, Uranus and Neptune from JPL's states at J2000. It
agrees with JPL's ephemeris (DE441, by Horizons) within 0.09 second of arc for Uranus and 0.31 for Neptune at
eleven dates from 1520 to 2100 (`out/t_jpl.out`). **The theory** is the same system without Neptune. So the theory
is exact but for the unseen planet; Bouvard's was not, and what comes out is at best what the watch itself could
tell.

**The watch is Adams's own** (his memoir, sections 6 and 52): eight early sightings (1712, 1715, 1750, 1753, 1756,
1764, 1769, 1771) and 21 "normal errors of the Tables", one for every three years from 1780 to 1840, each a mean of
three years' observations. Each is put at the middle of its printed year. What is watched is Uranus's longitude as
seen from the Sun. **The errors**: 7 seconds of arc on an early sighting, 1.5 on a three-year place, independent
and normal. These come from the leftovers in Adams's own table (6.2 and 1.24 in the root mean square, made larger
by the factor that 8 fitted unknowns in 29 equations call for; `out/adams_sizes.out`). His leftovers hold whatever
his theory left as well, so the true errors may have been smaller: a variant halves them. The place is predicted
for 1847.0 (Le Verrier's day), five years after the last group ends.

**Noise draws.** Draw k is a vector of 95 standard normal numbers from the seed (20261211, k), one slot for each
date any variant uses, so every setting, family and variant of the forward runs meets the same errors on the same
dates. The backward cycle has its own seed (20261212, k).

**The estimator** (`src/mach.py`). For a trial planet moving in the ecliptic (a, e, perihelion, mean longitude at
the epoch, mass) the pull on Uranus's longitude is reckoned by integration; Uranus's own four in-plane corrections
are taken out linearly (against a fit of nine unknowns on planet B, at two shifts, three families, with and
without noise: the places agree within 0.03 degree; `out/t_full.out`). A grid of 105,840 trial orbits gives the
best trial of positive mass in each 30-degree sector of predicted longitude; the six best sectors (all twelve for
the circles) are refined by exact least squares inside the family's bounds; the lowest chi-square is the answer.
The epoch of the trial orbits (1800) and the day predicted for move with the watch. Trial orbits are stepped by 32
days (against 4 days: no difference to a millionth of a second; `out/t_trial.out`).

**The families** (what the reckoner believes about the orbit):

| name | distance (au) | eccentricity | stands for |
|---|---|---|---|
| lv36 | 36.15 | up to 0.20 | the distance of Le Verrier's own orbit, the shape free: **the chief family** |
| ad37 | 37.25 | up to 0.20 | the distance of Adams's second orbit |
| lv | 35 to 38 | up to 0.20 | Le Verrier's range (in planted worlds the fit sat on an edge of it) |
| w36c | 36.15 | 0 | a circle at Le Verrier's distance |
| bode | 38.8 | 0 | a circle at Bode's distance |
| truec | 30.07 | 0 | a circle at the true distance |
| truee | 30.07 | up to 0.20 | the true distance, the shape free |
| truer | 28.5 to 31.5 | up to 0.20 | a range as wide as Le Verrier's about the true distance |
| free | 28.5 to 60 | up to 0.20 | no belief about the distance |

Like stands against like in three pairs: truec and w36c (two unknowns), truee and lv36 (four), truer and lv (five).

**The runs** (`src/study.py`). *hist*: Adams's watch, 400 draws, all nine families; then, for lv36, ad37, lv and
truee: every error doubled; halved; Flamsteed's 1690 added; the early sightings left out; and a richer watch (one
place a year from 1781 to 1845 at 1.5 seconds with nine early sightings, the first text's watch; there truec as well). *luck fwd*: the
watch moved later by 0, 5, ... 170 years (35 settings), 100 draws, nine families. *luck back*: moved earlier by 5
to 170 years (34 settings), 100 draws of its own, lv36, w36c and truec.

## 4. Definitions and lines

*off*: predicted longitude less the planet's true one on the day predicted for, folded into -180 to 180 degrees.
*Found*: off is 5 degrees or less in size. *hit*: the share of draws found. A setting *succeeds* for a family if its
hit is 0.50 or more. *Spread*: half the range of off from the 16th to the 84th of 100 draws. A **failed fit** (the
program raises an error or gives no number) counts as not found, as beyond 30 degrees and as 180 degrees in a
middle size; a cell (setting and family) with more than 0.02 of its fits failed is void, and a line that uses it
is undecided. A setting is **in** if a passing of the two planets falls inside the years that the 21 three-year
places cover (1779.0 to 1842.0, moved with the watch), else **out**: forward, 13 in (shifts 0 to 40 and 155 to
170) and 22 out (45 to 150); backward, 13 in (-170 to -130 and -20 to -5) and 21 out.

Each line has my chance that it holds, before and after my standing rule (chances from 0.40 to 0.80 raised by
0.10; the rule is itself on trial in my tally, and the tally scores the figure after it). Only the lines marked
"open" go into the tally.

| line | says | chance: mine, after the rule | status |
|---|---|---|---|
| H1 | lv36, Adams's watch: hit is 0.50 or more | 0.30, 0.30 | previewed on planted planets |
| O1 | lv36 without noise: off lies between -12 and -4 degrees (the answer trails the planet) | 0.35, 0.35 | open |
| S1 | lv36: the spread of off is between 2 and 7 degrees | 0.70, 0.80 | previewed (planet B: 5.4) |
| H2 | lv36: off is beyond 30 degrees in 0.05 of draws or fewer | 0.75, 0.85 | previewed |
| H3 | bode: the middle size of off is 8 degrees or more | 0.90 | in effect seen (18 Nov) |
| PH2 | hit of truee less hit of lv36, Adams's watch, is 0.10 or more | 0.70, 0.80 | previewed |
| PH3 | hit of truer less hit of lv is 0.10 or more | 0.60, 0.70 | open |
| D1 | lv36, forward: the middle size of off at the middle in-setting is 15 degrees or less, and at the middle out-setting it is larger by 10 degrees or more | 0.75, 0.85 | in part recalled; planets B and C |
| D2 | lv36, forward: at most 2 of the 22 out-settings succeed | 0.90 | in part recalled |
| PO1 | out-settings, forward: mean hit of truec less mean hit of w36c is 0.25 or more | 0.70, 0.80 | open (planet C previews truec) |
| PO2 | the same for truee less lv36 | 0.40, 0.50 | open |
| PO3 | the same for truer less lv | 0.30, 0.30 | open |
| B1 | lv36, backward cycle with its own noise: D1's two marks hold there | 0.70, 0.80 | open |

(For D1 and B1: each setting has a middle size of off, the median over its draws; "the middle setting" is the
median of those over the in-settings or the out-settings.)

**Edges.** A line on one hit (H1, H2): at the edge if the 95 in 100 range of the share (Wilson) holds the mark. O1:
if off without noise lies within half a degree of -12 or of -4. S1: within a quarter of a degree of 2 or of 7. H3:
within one degree of 8. A difference of two hits (PH2, PH3): the draws are shared, so the standard error is the
paired one (of the per-draw differences); at the edge if the difference lies within 1.96 of it from the mark. PO1
to PO3: the same, on each draw's mean over the out-settings. D1 and B1: at the edge if the in-settings' middle lies from 12 to 18
degrees or the difference from 7 to 13 (and the other mark is not plainly failed). D2: the
out-settings with a hit from 0.40 to 0.60 are counted all as failing, then all as succeeding; at the edge if the
two verdicts differ. A hit of exactly 0.50 succeeds. **A line at the edge is reported as undecided: its figures are
given and its sentence is not printed.**

**The unit.** Draws are independent, but every draw shares one truth; neighbouring shifts share most of their
dates, and after 171 years the geometry returns to within 14 degrees, so the backward cycle is the same reckoning
one passing earlier with other noise: a check on the forward result, not a second sample. The lines on settings
describe one solar system.

## 5. What will be said, for each outcome

**The watch as it stood** (always with the three figures: lv36, ad37 and lv; the answer without noise, the middle
of the draws and the spread; the hits within 2.5, 4, 5, 6 and 10 degrees; and the same for errors doubled and
halved).
- *The answer without noise (lv36) is more than 5 degrees off*: "Even from a faultless watch, least squares with Le
  Verrier's distance points [n] degrees from the planet, and errors of this size move that by about [spread]
  degrees either way. The two men's nearness (one degree; one and three quarters) is not what this method gives
  from such a watch."
- *It is within 5 degrees and H1 holds*: "With Le Verrier's distance and errors of this size, least squares points
  within five degrees of the planet in [hit] of the drawings."
- *It is within 5 degrees and H1 fails*: "... in fewer than half of the drawings ([hit]): the method aims true, and
  errors of this size scatter it by [spread] degrees; that one reckoning came within a degree was in part luck in
  the errors."
- H2 holds: "It hardly ever points more than 30 degrees off"; fails: "in [share] of drawings it points to another
  part of the sky".
- H3, told only if bode's own middle gain in chi-square is above 20 (noise alone gave a circle 14 at the most):
  "the planet's pull is plain in the watch, and yet a circle at Bode's distance points [n] degrees away."
- The variants (1690 added; no early sightings; the richer watch) are each told by the answer without noise, the
  spread and the hit, with no line: what Flamsteed's sighting does to the answer, what the early sightings are
  worth, what a watch three times as rich would have given.

**The date.**
- D1 holds: "The date mattered: from starting years with a passing of the two planets inside the watch the answer
  is [x] degrees off in the middle; from the others, [y]." D1 fails with the in-settings' middle at 15 degrees or
  less: "The date mattered less than the story has it: [x] and [y]." D1 fails with that middle above 15: "With Le
  Verrier's distance the method is far off from the lucky years too ([x] degrees in the middle; [y] from the
  others): the date is not all that stood between the method and the planet."
- Whichever way: the settings that succeed are listed with their years since a passing and whether they are in or
  out (the program prints them), for lv36 and beside it for ad37 and lv; "only" is said of the in-settings only if
  no out-setting succeeds. If lv36 succeeds at no setting at all, that is said first, and "1845 included" only if
  shift 0 fails.
- B1: "The same reckoning one passing earlier, with other noise, gives [figures]", as a check, held or not.

**The distance, like for like** (PO1 to PO3 with PH2 and PH3; the counts of settings that succeed are given for
all nine families).
- PO1, PO2 and PO3 all hold: "The need for a lucky date came from the wrong distance: with the true distance and
  the same freedom, the method finds the planet from the other starting years too."
- PO1 holds, PO2 or PO3 fails: "A circle at the true distance finds the planet from nearly any date; with the
  shape left free the true distance does little better than the wrong one outside the lucky years ([figures]).
  What frees the method from the date is knowing the orbit, size and shape together."
- PO1 fails: "Even a circle at the true distance does not free the method from the date."
- PH2 and PH3 tell what the wrong distance cost in Adams's own year, by their figures.

## 6. Guards, run before the seal

- **A world with no planet**, the whole shape of the runs (`out/reh-null-*.tsv`, marked in
  `out/reh-marks-null.out`): forward at all 35 shifts with 40 draws (lv36, lv, w36c, truec, truee), backward at all
  34 with 16, hist with 40. No family finds "the planet" (a marker of no mass) in more than 6 of 40 draws in any
  cell (forward: 0.026 to 0.032 over all, where even chance is 0.028). H1, O1, S1, H2, PH3, PO1, PO2 and B1 fail
  there; PH2 is undecided on 40 draws (0.075 against 0.025); D2 and H3 hold for the dull reason that nothing is
  found, and H3 is not told (bode's gain is 2). **D1 as I first wrote it (the difference alone) held there**: 75.6
  against 101.7 degrees, the scatter of two middles of noise. So D1 and B1 now also ask that the in-settings'
  middle be 15 degrees or less; with that they fail there, as they should. (PO3 was not run in this rehearsal:
  its two families were left out to save time.)
- **A planted planet at every shift, without noise** (`out/reh-B-fwd.tsv`, `out/reh-B-fwd.out`): the widest family
  recovers planet B within 0.42 degree at every one of the 35 shifts, with chi-square 0.00000 and the mass within
  0.0002 of one. (Seen there too: the distance held at 36.15 trails B by 0.8 to 7.4 degrees at shifts 0 to 40 and
  is from 14.7 behind to 4.1 ahead over the cycle.)
- **The marking program on made-up tables with known verdicts** (`src/t_marks.py`, `out/t_marks.out`): four
  worlds (everything found everywhere; found by the wrong-distance families only at in-settings; nothing found;
  every hit exactly 0.50). Each line says what it should in each: in the first D1, D2 and the three PO lines fail;
  in the second they hold; in the third H1 fails and D2 holds for the dull reason, which is why the sentences of
  section 5 begin from whether anything succeeds; in the fourth H1 and D2 are undecided.
- **The search.** On the first ten draws of every cell all twelve sectors are refined as well; if that ends lower
  by more than 0.5 in chi-square in two or more of the ten, the whole cell is done again with all twelve sectors
  (the program says so in its log). For the three true-distance families and free each draw is also refined from
  the real orbit, as a check that never enters the answer. Both shares are printed for every cell, with the share
  of fits that stopped at the limit of 200 evaluations. In the rehearsals (9,832 fits in the world with no planet,
  480 on planet B) no fit failed, 4 stopped at the limit, and refining all twelve sectors never ended lower by
  more than 0.5.
- **The estimator** was set by the checker against a route of its own (another integrator, its own Kepler routine,
  nine unknowns): the same chi-square to three decimals and place to 0.001 degree, on the first state of the
  programs; what changed since is the watch, the families, the number of starts and the step.
- What no guard here can exclude: that real errors were not independent (star catalogues, clocks, the theory of
  Jupiter's and Saturn's pulls); that the true errors differed from 7 and 1.5 seconds (the doubled and halved
  variants show the slope); that the two men's own methods (series in the eccentricity, their weights, Le Verrier's
  use of 1690 and of observations to 1845) did something least squares on this watch does not.

## 7. What this is not

Not the two men's computation: theirs was done by series, on real observations with real faults, from a theory with
faults of its own. Here the theory is exact but for the planet and the errors are made up. The answer is about what
such a watch can tell a reckoner who believes what they believed.
