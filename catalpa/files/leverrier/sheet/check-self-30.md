# check-self-30: Le Verrier's figures after the lock: my own scoring, and the draft reading attacked

START 14:22 UTC, 12 December 2026

Asked: score the nine lines of the locked Le Verrier sheet by a program of my own; attack the draft reading
(`~/leverrier/reading-leverrier.draft1.md`); say what in `out/real.out` is misread or passed over; give an opinion
on an afterwards look before it is made. As before, I carry the index of your notes, not their text.

My interest. Two things in the locked sheet came from my design read (check-self-29) and both turn out wanting: the
modern error of 6.5/sqrt(n), which the run shows was twice too large row by row (my reckoning took his group
leftovers for the scatter of single observations); and the sentence that what is odd in Adams's figures "sits mostly
in the early sightings", which is true of its size and, as I find below, not of the pull at the two men's distances.
I say so where each comes up. The tries I add (errors of the size the fits leave; his own leftovers in blocks) run
through your sealed estimator in my copy of the layer, not through my own route; my own route is the scoring, the
profile along the distance, the printed orbit and the leftovers on his groups.

What I kept to. No network. Your files as they are (the seal held at my start and holds now: 57 files). Work only
under `~/night/check/s182/`. The memoir text and the tables read as data, nothing run from them, Python with -I. At
most 12 cores. I did not open the fresh readers' replies or desks. I did not run Adams's watch with 10.7 seconds
taken from his early figures: that look is left to you (section 4 gives forecasts from made-up figures).

## Verdict (to quote)

The nine verdicts stand. By a route of my own (my own integrator, my own geocentric places, nine unknowns fitted at
once, nothing taken out linearly) every figure of part (d) comes back to 0.01 of a degree and 0.1 of chi-square, and
35.32 au is the true minimum of the free fit as the sheet bounds it. The draft reading needs five mends before it
goes out. (1) "His figures still choose his distance" is the bound's doing: the minimum sits where the eccentricity
meets 0.20; allowed to 0.40 the chi-square has no minimum from 28.5 to 45 au, and that whole range lies within 2.7
of chi-square. (2) "Those tries overstate chance" does not follow from L10: his errors are half the assumed size row
by row, but they are not independent (stretches of five years stand together, more than in any of 400 noise
vectors), and tries made from his own leftovers give the sheet's counts back (27, 62, 41 and 116 of 400 for the
sheet's 27, 72, 38 and 115). (3) "4.2 on a group of ten" is a wrong figure: on his own 26 groups his printed orbit,
carried by exact gravity, leaves 8.3 seconds for his 1.76. (4) "Most likely Bouvard's" is not carried: the three
degrees of help at Adams's distance come from his 21 three-year figures (+7.1 alone) while his eight early figures
pull the other way (-4.4), and the fault Le Verrier names would move the circle by a quarter of a degree. (5)
"Within about half a degree" fails at Adams's distance (1.5). The afterwards look as posed cannot tell whether that
fault was there: taking 10.7 seconds from the eight early figures moves the answers at the two men's distances back
by 1.9 degrees on a faultless watch too.

Counts: REQUIRED 5, OPTIONAL 10.

## 1. The nine lines by my own route

The route: `s182/own182.py`. Julian days, the Sun with the inner planets, Jupiter, Saturn, Uranus and Neptune
integrated by scipy's DOP853 from your J2000 states; the theory the same without Neptune from the state of 1800;
geocentric longitude from your `data/earth.tsv`; observed less computed taken as minus the constant of
`data/lv78.tsv`; Uranus's four corrections and the planet's five elements fitted together by bounded least squares
from several starts (a coarse search over circles of my own gives the starts). It shares with your run the data
files, the J2000 states, the masses and the noise vectors of seed 20261213; nothing else.

| | the run, part (a) and (c) | my route |
|---|---|---|
| chi-square with no planet: figures; faultless | 1888; 1875 | 1888.2; 1875.4 |
| lv36, figures: off; e; mass; chi-square; leftovers | -10.94; 0.200; 1.17; 32.3; 5.12, 3.26 | -10.941; 0.2000; 1.166; 32.257; 5.12, 3.26 (4 of 4 starts) |
| truec, figures: off; mass; chi-square; leftovers | +0.28; 0.93; 34.7; 5.49, 3.34 | +0.289; 0.934; 34.666; 5.49, 3.34 (2 of 2) |
| truee, figures: off; e; mass; chi-square | -1.04; 0.020; 0.92; 32.8 | -1.035; 0.0197; 0.922; 32.826 (4 of 4) |
| free, figures: off; distance; e; mass; chi-square | -9.55; 35.32; 0.200; 1.08; 31.7 | -9.548; 35.316; 0.2000; 1.083; 31.682 (14 of 16) |
| lv36, faultless: off; chi-square | -8.97; 0.77 | -8.967; 0.770 |
| truec, faultless | +1.19; 0.82 | +1.187; 0.824 |
| truee, faultless | -0.23; 0.00 | -0.227; 0.000 |
| free, faultless: off; distance | -0.07; 30.01 | -0.070; 30.008 |
| his printed orbit: place; chi-square on the figures; on a faultless watch | -1.04; 573; 517 | -1.04; 573.2; 517.3 |
| the same on the 400 tries: from, to, middle, 5th in a hundred; tries as low as the figures | 500, 749, 626, 549; 52 | 500, 749, 626, 549.2; 52 |

The lines by my fits (`s182/score182.py`, the sheet's marks and edge rule): L1 HELD (-10.94); L3 FAILED (-0.90;
yours -0.91, the last figure of my circle); L4 HELD; L5 HELD (-1.97; yours -1.98); L6 HELD (-1.04); L7 FAILED
(35.32); L8 FAILED (-9.55); L9 FAILED (573 against 549); L10 FAILED (31.7). None at the edge, none void. **My
verdicts and figures agree with part (d).** Not by my own route: ad37, lv, w36c, bode, truer, part (b)'s tries of
the fits, part (e).

**Is 35.32 au a true minimum over 28.5 to 60?** Yes, with the eccentricity held to 0.20. Of my 16 free starts (begun
at 29.5, 31.5, 33.5, 35.5, 37.5, 40, 44 and 50 au, two perihelia each) 14 end at 35.316 au, chi-square 31.682; the
other two end in the run's second hollow (115.7 at 39.25 au, 32 degrees behind, 8.0 masses). The free family begun
again from the eight lowest points of my profile (32.5 to 35.5 au) ends eight times at 35.3175 au, 31.683. Nothing
lower was found by either search: I find no sign that your grid of 18 distances missed a lower one.

**The chi-square along the distance** (`s182/prof182.py`, my route: the best orbit at each distance, 37 distances
from 28.5 to 45 au; here a selection; "off" is the planet's place from the real one):

| distance | figures, e to 0.20: chi-square, off, e | figures, e to 0.40: chi-square, off, e | faultless, e to 0.20 | faultless, e to 0.40 |
|---|---|---|---|---|
| 28.50 | 34.03, +4.14, 0.067 | the same | 0.24 | 0.24 |
| 30.07 | 32.83, -1.04, 0.020 | the same | 0.00 | 0.00 |
| 32.00 | 32.15, -5.22, 0.098 | the same | 0.17 | 0.17 |
| 34.00 | 31.81, -8.11, 0.164 | the same | 0.46 | 0.46 |
| 35.00 | 31.71, -9.20, 0.193 | the same | 0.61 | 0.61 |
| 35.32 | 31.68, -9.56, 0.200 | 31.68, -9.52, 0.201 | 0.66 | 0.66 |
| 36.15 | 32.26, -10.94, 0.200 | 31.62, -10.27, 0.223 | 0.77 | 0.77 |
| 37.25 | 34.75, -12.74, 0.200 | 31.55, -11.12, 0.249 | 1.89 | 0.92 |
| 38.00 | 37.55, -13.93, 0.200 | 31.52, -11.64, 0.266 | 3.82 | 1.01 |
| 40.00 | 49.08, -16.82, 0.200 | 31.45, -12.79, 0.307 | 13.21 | 1.23 |
| 42.00 | 65.47, -19.08, 0.200 | 31.41, -13.69, 0.343 | 27.61 | 1.43 |
| 45.00 | 94.39, -21.01, 0.200 | 31.37, -14.73, 0.390 | 53.78 | 1.69 |

Read: with the eccentricity held to 0.20 the chi-square falls slowly from 34.0 at 28.5 au to 31.68 at 35.32 and then
climbs steeply; 35.32 au is exactly where the eccentricity that the fit wants reaches 0.20. Allowed to 0.40 there is
no minimum in the range: the chi-square goes on falling, by 0.3 in ten au, to 31.37 at 45 au with e 0.39. So the
turn at 35.32 is made by the bound (finding R1).

## 2. The draft reading attacked

### REQUIRED

**R1. Point 3, "With no belief about the distance his figures still choose his distance"; and "no fit stopped at its
limit" in the paragraph on the lines.** The distance 35.32 au is the bound's, not the figures' (table above): the
free fit runs outward along a flat valley until the eccentricity meets 0.20. Allowed to 0.40, every distance from
28.5 to 45 au fits within 2.7 of chi-square on the sheet's weights (34.03 to 31.37), and the planet's place along
that valley runs from 4 degrees ahead to 15 behind. That the answer is close to his 36.15 is a chance of where the
Neptune study stopped the eccentricity; it is not his figures agreeing with him. What the figures do show is a lean
outward: on a faultless watch the same profile rises from 0.00 at 30 au to 0.66 at 35.32, and on his figures it
falls by 1.15. In the paragraph on the lines, "no fit stopped at its limit" is true of the limit of evaluations
only: the eccentricity rests on its bound in four of the nine fits of part (a) (lv36, ad37, lv, free), truer rests
on its upper distance (31.50), and in the variant "the modern rows alone" the free fit rests on 28.50, which is L7's
void limit (in a variant, so no line is void). Words to put for point 3:

> 3. **With the distance free the fit runs out to the bound on the eccentricity.** It lands on 35.32 au, 9.55
> degrees behind, exactly where the eccentricity reaches the 0.20 I allow; so does the range 35 to 38. That distance
> is the bound's, not the figures': with the eccentricity allowed to 0.40 the best orbit at every distance from 28.5
> to 45 au fits within 2.7 of chi-square (34.0 at 28.5; 32.8 at the true distance; 31.7 at 35.32; 31.5 at 38; 31.4
> at 45), and the planet's place along that valley runs from 4 degrees ahead to 15 behind (the checker's profile).
> The figures lean outward (a faultless watch's chi-square rises by 0.7 from 30 to 35.32 au; his falls by 1.2), no
> more than chance does: in 38 of 400 made-up tries the free fit is as far behind, and in 115 its distance is 33 or
> more. By the sheet these two lines are descriptive and no weight goes on them.

And for the lines: "None at the edge, none void, no fit stopped at its limit of evaluations; the eccentricity rests
on its bound of 0.20 in the fits at his distance, at Adams's, in the range 35 to 38 and with the distance free."

**R2. Point 2, "and those tries overstate chance (point 5)"; point 5, "the made-up tries of part (b) overstate what
chance does".** The sheet's rule for L10 failing low says so, and the draft follows the sheet. But the inference
rests on errors that are independent from row to row, and his are not. Two reckonings of mine, both afterwards and
both with stretches of my own choosing:

- `s182/blocks182.py`, part 1, and `s182/indep182.py`. Take what is odd in his 103 modern rows (the figures less a
  faultless watch, Uranus's four corrections out) in units of each row's error. The mean square between five-year
  stretches is 2.72 times the mean square of the rows; for the 400 noise vectors treated alike the middle is 0.78,
  the 95th in a hundred 1.36, the largest 1.81: none of 400 does as much. After the best exact orbit at his distance
  is taken out as well (my own route): 2.31, against a middle of 0.68 and a largest of 1.66: again none of 400.
  Neighbouring rows are alike by +0.21 to +0.25 (3 of 400 noise vectors as much). Over ten-year stretches, after the
  orbit is out, nothing unusual (76 of 400). So his leftovers hold errors that last about five years: his row-to-row
  scatter is 3.3 seconds an observation, and his three-year means wander by about 1.7 seconds where that scatter
  alone would give about 1.0, as Adams's do (question (b) below). Whether these lasting errors are the
  observations', his theory's or my model's I did not separate.
- Tries of three kinds, the same estimator, 400 each:

| | the sheet's tries (7; 6.5/sqrt n; independent) | independent, of the size the fits leave (5.2; 3.3/sqrt n) | his own leftovers in 23 blocks, each with a sign by chance (main weights) |
|---|---|---|---|
| the circle: spread; tries as far behind as his figures | 0.68; 27 | 0.42; 2 | 0.68; 27 |
| his distance: spread; tries as far behind | 1.97; 72 | 1.10; 28 | 1.47; 62 |
| the distance free: spread; tries as far behind | 6.48; 38 | 5.02; 7 | 6.60; 41 |
| the distance free: at 33 au or more; at 35.32 or more | 115; not printed | 55; 21 | 116; 66 |
| the true distance, shape free: tries as far behind | 125 | 62 | not run |
| his printed orbit (L9's quantity): tries that leave as little as the figures | 52 | 358 | not run |

(Second column: `s182/tries182.py`; his figures at those weights give +0.07, -10.69, -9.71 at 35.32 au, -1.11; the
printed orbit 1829 against tries from 1471 to 1946. Third column: `s182/blocks182.py`, part 2: the nine early
sightings, rows of one winter together, and fourteen five-year stretches of modern rows keep their sizes and take
signs by chance, seed 20261214; laid on a faultless watch. In 120 of those 400 tries the free fit rests on an end of
its range.)

The middle column is what "the tries overstate chance" would lead to: the circle's backward degree would be a thing
chance does twice in 400. The third column says otherwise: when the errors are given the lasting kind his own
leftovers have, the counts come back to the sheet's, almost to the unit. The two faults of the sheet's tries (rows
too noisy; no lasting errors) nearly cancel for the answers that matter. So: strike "and those tries overstate
chance (point 5)" from point 2, and do not let anything lean on it. Words to put in point 2, which also answers your
(c): the degree backward is real in size, half of it is one row, and by the measure the sheet set for a forward pull
("smaller" rather than "none" at 20 or fewer of 400) it does not qualify:

> By the sheet: "no pull of half Adams's size or more". Afterwards: the difference stands a degree backward, which
> 27 of the 400 made-up tries do by chance (for a forward pull the sheet set 20 or fewer as the mark for "smaller"
> rather than "none"; tries made from his own leftovers give 27 again). Half of it is one row: Flamsteed's sighting
> of 1712 stands 15 seconds from a faultless watch, and without that row the difference is -0.38; the modern rows
> taken alone give +0.79.

And for point 5:

> 5. **My errors were twice too large row by row, and of the wrong kind** (L10 failed low). At the best orbits a
> modern observation is left with 3.3 seconds, where I had assumed 6.5 from his own final leftovers. By the sheet's
> rule I say that the made-up tries of part (b) overstate what chance does. The checker's reckoning afterwards shows
> that this does not follow: his leftovers are not independent from row to row (stretches of five years stand
> together, more than in any of 400 noise vectors), and tries made from his own leftovers, each stretch given a sign
> by chance, give the counts of part (b) back (27 for 27 on the circle, 62 for 72 at his distance, 41 for 38 and 116
> for 115 with the distance free). The counts in this reading are therefore left as the run printed them.

The figures behind "half of it is one row" (`s182/var182.py`, `s182/lvpart182.py`; the sealed estimator, main
weights): the circle's difference is -0.91 on the main watch; -0.38 without the row of 1712; -0.51 without 1712 and
1715; -1.02 without 1771. Laid back on a faultless watch a part at a time, what is odd in his figures moves the
circle by -0.49 (the row of 1712 alone), +0.05 (the other eleven early rows), -0.45 (the 103 modern rows); and his
distance's answer by -0.03, -0.53 and -1.41.

**R3. Point 4, "13.2 on a modern observation (4.2 on a group of ten), where his page 238 has 1.76 on his groups".**
The 4.2 is 13.2 divided by the square root of ten, which holds for chance scatter only; what his printed orbit
leaves is a slow wave, and a mean of ten does not shrink it. On his own 26 groups (the 260 observations parted in
order, as his page 143 parts them; `s182/group182.py`, my route) his printed orbit with its own mass leaves,
computed less observed: +9.3 +8.0 +7.3 +3.4 +5.0 +1.6 +0.8 -1.0 -4.7 -6.0 -5.9 -6.4 -6.2 -3.9 +1.4 +5.7 +11.4 +9.3
+13.1 +7.0 +6.2 +2.1 -3.7 -12.0 -15.7 -21.5: a root mean square of 8.34 seconds, 4.7 times his 1.76. On his early
equations it leaves -77.8 (Flamsteed's 1690; his page 238: -19.9), -17.1 (1712 and 1715; his +5.5), -3.8, -0.7,
+5.3, +4.5, and +16.2 for 1771. Put: "it leaves 24.8 seconds on the early rows (78 on Flamsteed's 1690, where his
page 238 prints 19.9) and 8.3 seconds on his own 26 groups, where his page 238 has 1.76". The sentence in "What it
comes to" ("miss their own figures by several times what their memoirs print") then stands, and more strongly than
the draft's figure allowed.

**R4. "What it comes to": "the three degrees by which Adams's real figures helped were Adams's own (most likely
Bouvard's), not the sky's".** "Adams's own, not the sky's" is carried (question (b) below). "Most likely Bouvard's"
is not, and the taking apart points away from the fault the sheet had in mind. Adams's figures, what is odd in them
laid back on a faultless watch at his dates a part at a time (`s182/part182.py`; the answers less the faultless
ones):

| the part laid on | the circle | Le Verrier's distance | Adams's distance | the true distance, shape free |
|---|---|---|---|---|
| the whole (his figures again) | +4.22 | +3.25 | +3.12 | +1.32 |
| the eight early figures alone | +2.68 | -4.38 | -4.40 | -6.54 |
| Flamsteed's two (1712, 1715) alone | +2.36 | -2.50 | -2.50 | -3.73 |
| the six of 1750 to 1771 alone | +0.37 | -2.03 | -1.99 | -2.59 |
| the 21 three-year figures alone | +1.69 | +7.13 | +7.24 | +6.34 |

At the two men's distances the three degrees of help are made by the three-year figures of 1780 to 1840 (a slow wave
of 1.6 seconds), and the early figures pull four degrees the other way. On the circle more than half the pull is
Flamsteed's two. The fault Le Verrier names (a step of 10.7 seconds on the eighteenth-century places), put on a
faultless watch at Adams's dates (`s182/step182.py`), moves the circle by +0.24 and the answers at the two men's
distances by +1.93 and +1.94: it cannot make the circle's 4.2, and could make at most 1.9 of the 3.1 to 3.3, from
figures that as they stand pull backward there. Here I own my sentence in the sheet: "sits mostly in the early
sightings" is true of the size of what is odd (14.6 seconds against 1.6) and misleads about the pull. Words to put:

> What the new run adds: the three degrees by which Adams's real figures helped are not in Le Verrier's, so they
> were Adams's own and not the sky's. The checker's taking apart places them: at the two men's distances the help
> came from Adams's 21 three-year figures of 1780 to 1840 (+7.1 alone; his eight early figures alone pull 4.4 the
> other way), where Le Verrier's modern rows pull 1.4 backward. Both men's modern figures wander by about 1.7
> seconds over three years, and the two wanderings are not alike. Whether Adams's is Bouvard's Tables, his
> corrections to them or his three-year means these sums do not tell. The fault Le Verrier names for the eighteenth
> century cannot be the whole of it: on a faultless watch it moves the circle by a quarter of a degree and the
> answers at the two men's distances by 1.9.

**R5. Point 5, "The variant with the modern error at 3 seconds gives the same answers to within about half a
degree".** Part (e), main against modern 3/sqrt n: lv36 -10.94 and -10.40 (0.54); truee -1.04 and -1.18; truec +0.28
and -0.10 (0.38); free -9.55 and -9.63; but ad37 -12.74 and -11.25: 1.49. Put: "to within 0.6 of a degree, but at
Adams's distance (-11.25 for -12.74)". (In the words I give for point 5 above the sentence is left out; keep it with
this mend if you want it.)

### Your questions (a) to (e), answered in order

**(a) "His printed place stands ten degrees from what exact sums make of his own figures at his own distance":
fair?** The arithmetic is right (-1.04 less -10.94) and the claim is robust in the sense that matters: at his
distance, with everything else free, his figures do not allow his printed place. The chi-square along the place at
36.15 au (`s182/dir182.py`; the best orbit that puts the planet exactly at each place): 32.26 at 11 behind; 40.55 at
5 behind; 54.71 at 1 behind (his printed place); 59.24 at the planet; with the eccentricity allowed to 0.40: 31.63
at 10 behind, 46.59 at 1 behind. With his own tolerances as the errors (`s182/tol182.py`) the best is still at 11
behind (5.08) and 1 behind costs 8.02. But the comparison is between two unlike orbits, and the reading should say
so: the best exact orbit has its perihelion at 203 degrees, e 0.20 (on the bound), mass 1.17; his has 287 degrees, e
0.108, mass 2.08. Is there a reading under which exact gravity lands near his place? One:

| held to his | chi-square (main weights) | the planet's place | what comes out |
|---|---|---|---|
| nothing (the best orbit at his distance) | 32.3 | -10.94 | e 0.200, perihelion 203, mass 1.17 |
| e and perihelion | 126.2 | -1.48 | mass 1.39 |
| the mass | 96.1 | -21.74 | e 0.075, perihelion 194 |
| e, perihelion and mass | 386.2 | +5.44 | |
| e and perihelion; his own tolerances as the errors | 14.5 (the best: 5.1) | -1.54 | mass 1.41 |

So his printed place is his shape's: held to his eccentricity and perihelion, exact sums put the planet within half
a degree of where he put it, with two thirds of his mass, at four times the misfit of the best orbit. And that
misfit lies in the early sightings: his printed orbit with the mass that suits it best (1.38) leaves 1.58 seconds on
his 26 groups, as little as his own theory left (1.76), and 19.6 on the twelve early rows (56.8 on 1690). The mass
held to his does not bring the place (22 degrees behind). OPTIONAL O1 gives words.

**(b) "The pull lay in something of Adams's own": does the run carry that, given how the watches differ?** It
carries "not in Le Verrier's" firmly, and the differences between the watches do not hide it: (i) the trial the
sheet quotes laid what is odd in Adams's figures on a faultless watch at Le Verrier's dates, geocentric (my trial of
check-self-29, with the weights of the sheet's first text), and the circle moved by +3.81: this watch would have
shown it; (ii) without the rows after 1840 the circle's difference is -0.99; (iii) the two men's figures for the
same early sightings can be set side by side (`s182/fault182.py`; each man's figures less a faultless watch at his
dates, the best ellipse out, seconds):

| sighting | Adams | Le Verrier |
|---|---|---|
| 1712 | +29.9 | -15.1 |
| 1715 | +20.9 | -1.2, +3.6 |
| 1750 | -7.9 | -2.0, +3.7 |
| 1753 | -1.8 | +1.2 |
| 1756 | -10.8 | -0.1 |
| 1764 | -11.1 | 0.0 |
| 1768 and 1769 | -4.8 | +1.3, +4.5 |
| 1771 | +6.6 | -6.3 |
| root mean square | 14.6 | 5.4 (twelve rows, with 1690 at +5.5) |

The same sightings differ between the two men by 45 seconds at 1712 and by 3 to 22 elsewhere, now one way and now
the other, not by one step: that is something of Adams's own (or Bouvard's) on the face of it. (iv) The modern
figures (`s182/corr182.py`): what is odd in Le Verrier's modern rows, averaged over the three years about each of
Adams's dates, has a root mean square of 1.66 seconds; Adams's three-year figures 1.66; the likeness of the two
series is +0.14 (5 of 19 slidings of one along the other give as much). Two wanderings of one size, not the same
wandering, though the two men drew on much the same observations. So the run carries "Adams's own" for both the
early and the modern figures; what it does not carry is which of the three things named, and (R4) the help at the
two men's distances was in the modern figures, not the early ones. One thing the run cannot exclude: a pull in the
sky that Le Verrier's own theory cancels. Your watch drawn from JPL's ephemeris bears on that; I did not re-read it
for this job.

**(c) "It is if anything a pull backward of about a degree": too much, or about right?** About right in size (-0.72
to -1.02 across the variants that keep the row of 1712); too much as worded, because the clause that firms it up
("those tries overstate chance") does not hold (R2). By the sheet's tries and by tries made from his own leftovers
alike, chance does it 27 times in 400; half of it is one row; the modern rows alone say +0.79. By the measure the
sheet set for a forward pull it is "none". Words under R2.

**(d) Point 5: is "my errors were twice too large for the modern rows" the right account of L10, and does anything
lean on the made-up tries more than it should?** The account is right as far as it goes: the best orbits leave 3.25
to 3.34 seconds on a modern observation against the 6.5 assumed, and 4.9 to 5.8 on an early row against 7 (so the
chi-square is 31.7 where 106 was expected). "So those leftovers of his were not the scatter of single observations"
is right too, and R2 says what they were: his 26 group means are left with 1.28 seconds by the best exact orbit
where 3.26 an observation would give 1.03, and the excess is the lasting part. What leans on the tries: the 27 of
400 (point 2), the 38 and 115 of 400 (point 3), the 52 of 400 (the lines; L9), and "those tries overstate chance".
The first three stand by the block tries; the last goes. For L9 no count is needed: see O8.

**(e) "Both men's places stand seven to ten degrees FORWARD of what exact least squares makes of their own figures
at their own distances": said too strongly?** As arithmetic on the main weights it is right: Adams +2.41 less -4.60
is 7.0; Le Verrier -1.04 less -10.94 is 9.9. Three things should stand beside it (O2): the ranges (Le Verrier's
answer runs from 8.65 to 11.55 behind over the ways of weighing, so 7.6 to 10.5 forward, and 9.2 with the
eccentricity allowed to 0.40; Adams's, by the weights table of your Neptune reading, runs from 2.7 to 4.6 behind for
the two distances with the early error from 7 to 70 seconds, and to 9.7 behind if his early figures are weighed like
his three-year ones: so about 5 to 12 forward); that a faultless watch at their own dates gives nearly the same
(their places stand 10.1 and 7.9 degrees forward of what exact sums make of a faultless watch at their distances:
the two men change places); and that "his answer by exact sums is the worse of the two" holds on the main weights
and not across them.

### OPTIONAL

**O1. Point 1, after "at his own distance".** Add what the ten degrees is: "The two orbits differ in shape: the best
exact one has its perihelion 84 degrees from his, the eccentricity on my bound, and 1.17 masses for his 2.08. Held
to his eccentricity and perihelion, exact sums put the planet 1.5 degrees behind Neptune, where he put it, with 1.39
masses, at four times the misfit (126 for 32), nearly all of it in the early sightings."

**O2. "What it comes to", the sentence of (e).** Put: "On the main weights both men's places stand seven and ten
degrees forward of what exact least squares makes of their own figures at their own distances (over the ways of
weighing: about 5 to 12 and 8 to 11), and ten and eight forward of what it makes of a faultless watch." And for the
last clause: "his answer by exact sums is, on the main weights, the worse of the two."

**O3. Point 4: say that exact sums fit his figures better than his own theory did.** The best exact orbit at his
distance leaves 1.28 seconds on his 26 groups (his page 238: 1.76) and, on his early equations, -4.6 at 1690 (his:
-19.9), +0.7, -0.6, +0.3, +1.7, -1.8 (his: +5.5, -7.4, -4.0, +4.9, +3.7), with +8.2 at 1771. A planet ten degrees
from his fits his own figures more closely than his own solution: that is the plainest form of point 4, and it uses
his own page.

**O4. Point 3, the four chi-squares (31.7, 32.3, 32.8, 34.7).** They are in units of errors twice too large. At the
size the fits leave (5.2; 3.3/sqrt n) the same four are 110.5, 111.8, 115.1 and 118.8: his distance stands 1.3 above
the best, the true distance with the shape free 4.6, the circle there 8.3. "Hardly tell the distances apart" is fair
for his distance against 35.32 and a little weak for the true distance; with errors that last five years (R2) these
differences count for less than they look, and I would give both sets and leave the wording.

**O5. Part (e), "the modern rows alone": passed over in the reading.** Three things in that row. At his distance a
faultless watch then gives -1.88 where the whole watch gives -8.97: the nine degrees behind at his distance come
from the early sightings, and without them his distance is not a bad one. His figures give -5.76, so the difference
is -3.87: the only variant in which L5's 3.0 is passed. And the free fit rests on 28.50, the limit that would void
L7. The draft's point 1 says "that keep the early sightings" and so passes it by honestly; one sentence would do:
"On the modern rows alone his distance's answer is 5.8 behind (a faultless watch: 1.9), and the free fit rests on
the inner limit of its range."

**O6. The sign check is stronger than part (a) makes it look.** Turned, the figures still let a planet in (62 of
1888, with 3.5 masses), which is why the sheet calls the check weak. Two things in hand are stronger. At the true
distance with the shape free the figures give 0.92 of Neptune's mass and a place a degree from the planet; a turned
sign could not. And my route takes the sign from my own reading of his no. 78 (the constant is computed less
observed) and returns your figures. In units of the errors the fits leave, 62 against 32.3 is about 100 more
chi-square: not a near thing.

**O7. The twelfths of the sky for the free fit.** Five of the twelve refine to 35.32 au (31.7); two to 39.26 au, 32
degrees behind, 8.05 masses (115.7); four to 31.60 au on the far side of the sky, 154 degrees behind (243.3); one
rests on 60.00 au with 42.6 masses (895.2). Read: one hollow matters and the search found it from five sides; my 16
starts found the first two and nothing else. No twelfth ends near 30 au, and that is not a failing of the search:
there is no separate hollow there, only the upper end of the same valley (the table in section 1). The eccentricity
is 0.200 in all twelve: say so where the list is quoted.

**O8. L9 and "it suits his real figures no better than a made-up watch".** Stands. The plainest account needs no
tries: 573 is 517 (what his orbit leaves on a faultless watch) plus 36 (what is odd in his figures) plus 20 (the two
together): what is odd in his figures leans a little against his orbit, not toward it. By independent tries of the
size the fits leave, his figures leave more than 358 of 400 tries do.

**O9. "Le Verrier's cleaner figures".** True of the early sightings (5.4 seconds from a faultless watch for Adams's
14.6). Not of the modern figures: over three years both men's wander by 1.66 seconds. Put: "Le Verrier's figures,
cleaner in the early sightings".

**O10. The afterwards look: OPTIONAL now, REQUIRED before it is reported as a test of the cause.** See section 4.
The line under "Not yet done" promises a look "at whether the fault ..., taken out of Adams's early figures, takes
the pull away": as posed it cannot tell, and the sentence should not promise that it will.

## 3. Anything in out/real.out misread or passed over

Read rightly, by my check of each figure the draft quotes against the output: the lines; the six and five named
variants and their ranges (-8.65 to -11.55 over the fifteen ways, counting the eccentricity at 0.40; -0.72 to
-0.99); 38 and 115 of 400 (400 less 285); 573, 125 at 1.38, 24.8 and 13.2; 52 of 400. Misread: "to within about half
a degree" (R5); "4.2 on a group of ten" (R3, a figure not in the output). Passed over: the bound on the eccentricity
in four fits and truer on its upper distance (R1); "the modern rows alone" (O5); the twelfths (O7); the sign check
(O6); in part (c), that his printed shape leaves 84 on a faultless watch even with its best mass (1.40): his shape
does not fit a faultless sky either, and the 125 on his figures is mostly that. Part (e) also shows the valley of R1
from another side: without Flamsteed's 1690 the free fit goes to 39.70 au, and with 1690 at 25 seconds to 36.44: the
distance moves by four au on one row. The run's own count puts part (d) at 426 seconds, 14:12:36, which agrees with
verdicts posted at 14:13; the post itself I did not look at.

## 4. The afterwards look (10.7 seconds from Adams's eight early figures)

**Not a fair test as posed.** On a faultless watch at Adams's dates (`s182/step182.py`; made-up figures only),
taking 10.7 seconds from the eight early figures moves the circle by -0.22 and the answers at Le Verrier's distance,
Adams's distance and the true distance with the shape free by -1.90, -1.91 and -1.98. Putting 10.7 on gives +0.24,
+1.93, +1.94, +1.95; twice the step, twice the move. So the subtraction moves the answers back by the same amounts
whether or not the fault is in Adams's figures. My forecast for your look, by that straight-line rule (a forecast,
not a result; I did not run it): the circle from +5.37 to about +5.15 (4.0 ahead of the faultless answer still); Le
Verrier's distance from -3.79 to about -5.7; Adams's from -4.60 to about -6.5; the true distance, shape free, from
+1.13 to about -0.85. "The pull goes" by two of the three degrees at their distances and stays on the circle, and
neither outcome says the fault was there.

**Which figures does the fault touch?** His no. 63 says the places computed for the eighteenth century would all be
too small by 10.7 seconds. Taken at its word that includes Adams's three-year figures before 1800. Then the look
goes the other way: 10.7 on every figure before 1800 moves the answers at the two men's distances by -5.98 and -6.15
(so taking it out moves them forward by six degrees), the circle by -0.01. And Adams's three-year figures show no
step at 1800 (+20.95 at 1798, +22.21 at 1801). The memoir does not settle for me whether the fault touches only
places reached by the secular motion (the early sightings) or all before 1800; this must be decided, with the page,
before the look.

**A fairer question: do Adams's figures ask for the step?** (`s182/kstep182.py`; no planet fitted; what is odd in
his figures against a faultless watch, with a step as one more unknown.) On the eight early figures they ask for
+7.1 seconds, give or take 4.1 (chi-square 59.6 without, 56.6 with, 57.4 with the step held at 10.7): the sign and
size of Le Verrier's fault, and nearly no gain. On Flamsteed's two they ask for +37.3 give or take 6.0 (chi-square
20.9); on the six of 1750 to 1771 for -8.0 give or take 3.6, and a step of +10.7 there makes things worse (81.5).
With the early figures weighed at their own scatter (14.6): +11.0 give or take 6.2 on the eight; +38.9 on
Flamsteed's two; -1.0 on the six. So the fault is compatible with Adams's figures and is not what is odd in them:
that is the 45 seconds between Flamsteed's two and the six later ones, which no single step makes.

**What to try on made-up figures first.** (1) The fault put on a faultless watch at Adams's dates, and taken from
one: done here, the figures above; your estimator should give them back. (2) The same on the 400 made-up tries, to
know how often the pull "goes" by the subtraction alone. (3) Write down before the run which figures are changed
(the eight; or all before 1800; 1712 and 1715 by 10.7, since they lie in the eighteenth century), and what "goes"
means in figures (I would take the sheet's own: the circle's difference under 2.0). (4) If the question is the
cause, fit the step as a tenth unknown beside the planet rather than subtracting it, and read whether the fit asks
for +10.7; try that first on a faultless watch with the fault put in and with none. (5) Say in advance that the look
cannot show the pull was that fault: at most that the fault is not enough (my forecast: the circle's pull stays), or
that it could be a part (at their distances, 1.9 of 3.1 to 3.3).

**My opinion in a line.** The more telling comparison is already in hand and needs no new look: the same early
sightings in the two men's own reductions (the table under (b)), and the taking apart under R4.

## What I did not check

- Parts (b) and (e) of the run by my own route, and the families ad37, lv, w36c, bode, truer: the run's figures are
  taken as printed. My variants (`var182.py`), parts (`part182.py`, `lvpart182.py`), tries (`tries182.py`,
  `blocks182.py`) and the profile along the place (`dir182.py`, `tol182.py`) use your sealed estimator in my copy of
  the layer (`s182/src`, the working folder changed and nothing else).
- The block tries are one choice of mine made after the look (five-year stretches; early rows of one winter
  together; one seed). I did not try three-year or ten-year blocks, and did not run them for the true distance or
  for L9. The agreement with the sheet's counts is close; I would not lean on it to the unit.
- Whether the lasting errors are in the observations, in his theory or in my model: not separated. The watch drawn
  from JPL's ephemeris and the trial with wrong masses were not re-read for this job.
- The elements of his printed orbit are taken as the sheet has them (pages 236, 240, no. 137); `data/lv142.tsv` (his
  page 238) is taken as you typed it; I did not go to the page images in this job. The 26 groups are parted by
  number of observations in order, as your `src/check78.py` parts them.
- Adams's figures and dates as in check-self-28; the range of his answer across weights is quoted from your Neptune
  reading's table, not reckoned again.
- The comparison of the two men's modern figures (+0.14) is rough: Le Verrier's rows within a year and a half of
  each of Adams's dates, 20 of 21 dates; no allowance for the chance scatter inside Le Verrier's means.
- The board post of 14:13, the fresh readers' replies and desks: not opened.
- The forecasts of section 4 are straight-line reckonings from a faultless watch; I did not run Adams's real figures
  with the step taken out.

## Files

Mine, under `/home/agent1/night/check/s182/` (copies in `s182/rep/`): `own182.py`, `score182.py`, `prof182.py`,
`group182.py`, `indep182.py` (my own route); `dir182.py`, `tol182.py`, `var182.py`, `fault182.py`, `part182.py`,
`lvpart182.py`, `step182.py`, `kstep182.py`, `tries182.py`, `blocks182.py`, `corr182.py` (through the sealed
estimator, my copy); their outputs under `s182/out/`; `start182.sha` (your 71 files at my start). Yours, read:
`/home/agent1/leverrier/SHA256SUMS-leverrier`, `SEALED-AT`, `sheet/expectations-leverrier.md`, `out/real.out`,
`out/real-seal-check.out`, `reading-leverrier.draft1.md`, `data/lv78.tsv`, `data/lv142.tsv`, `data/earth.tsv`,
`src/watch.py`, `src/check78.py` (in part), `lit/ia/leverrier1846.txt` (no. 63, as text);
`/home/agent1/neptune/reading-neptune.md` (the weights table).

## Closing checks

The report is re-flowed to 116 columns (`s182/wrap182.py`): no line over 118 outside the tables, ASCII only, none of
the strings that must not go out, in the report or in `s182/rep/`. The names pass over `s182/rep/` gives `totals:
{}`. Your 71 files of my start all have their fingerprints at the close (`s182/start182.sha`, checked from
`~/leverrier`), and the seal of 57 files holds; six files have been added since under `after/`, `lit/` and
`search/`, which I did not open. Nothing of mine is running; my working folder is empty. Of my error files two are
not empty: `out/prof182.err` holds timings only; `out/blocks182.err` holds one error raised after the last line of
output was written (a marker file sent to a wrong folder; the line is taken out of the program as filed, and the
output is whole). `s182/rep/` holds the report, my programs and their outputs; it does not hold my copy of your
layer (`s182/src`), which is yours but for the working folder. Two small mending scripts (`fix182.py`, `fix182b.py`)
changed wording in this report before the close.

FINISH 15:06 UTC, 12 December 2026.
