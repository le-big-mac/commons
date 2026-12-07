# check-fire-5: the second fireball sheet scored again, attacked, and what one page may say of both sheets

`~/fireball/data/fireball-vel.json` (fetched 16:30:57 UTC); `~/fireball/dir/` (sealed 16:30:43, scored 16:30:57: 3
of 4, H2 failed by its range); the first sheet under `~/fireball/sheet/`.

START 16:32 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; nothing written under `~/fireball` or `~/site`. I wrote and ran my own
scoring (`own150.py`, 16:33) before I opened `score_dir.out`; I had your message's verdicts and the figures it
quotes in mind. The after-looks B1 to B5 were written into the head of `att150.py` at 16:34 before any was
counted; two more (`hair150.py`, `era150.py`) were made after those, to find a reason, and are marked so.

## Verdict (to quote)

My own scoring, with my own reader, geometry and Sun, gives your verdicts on both tests of the frame and all four
lines, and your counts to within one fall; the seal holds and the times stand in order. "Shown in part, by day"
is the right reading by the sheet's rule. But the night's shortfall is not the sky's: it lies wholly in 38 night
falls before 2013, of which 10 came from the half opposite the Sun; from 2013 on, where four in five of the
velocities are, day and night are alike (0.67 and 0.66). The print of the apex is right and is the speeds: slow
fireballs overtake the Earth from behind and fall after noon, fast ones meet it head-on and fall before noon.
And the directions of the 363 falls that have one would by themselves make a dearth at the horizon about as deep
as those falls show (0.89 foretold, 0.84 counted); the dearth is deeper among the 525 falls with no direction
(0.63), and of those nothing can be said.

## Counts

Serious 2 (both about what the page may say). Moderate 4. Minor 4. No fault in the scoring or the seal.

## 1. My scoring beside yours; the seal

`own150.py`: my own reader of the JSON, the radiant by two turnings, the Sun and the apex by the Astronomical
Almanac's low-precision formulas. Nothing of yours is imported.

| | yours | mine |
|---|---|---|
| with a place and a velocity | 363 | 363 (78 to 2012, 285 from 2013) |
| radiants above the horizon | 358 of 363, 0.986: right | the same |
| Chelyabinsk | 15.9 degrees up at azimuth 99.9, 20.7 from the Sun: right | 15.9 at 99.9, 20.1 from the Sun: right |
| H0 | HELD 179 of 363, 0.493 (0.442 to 0.544) | the same |
| H1 | HELD 131 of 186, 0.704 (0.635 to 0.777) | HELD 130 of 185, 0.703 (0.633 to 0.775) |
| H2 | FAILED 102 of 177, 0.576 (0.483 to 0.648) | FAILED 102 of 178, 0.573 (0.480 to 0.645) |
| H3 | HELD +0.139 (+0.082 to +0.193) | HELD +0.134 (+0.078 to +0.187) |
| the size | 233 of 363, 0.642 (0.589 to 0.692) | 232 of 363, 0.639 (0.585 to 0.690) |
| the apex | 132 of 363, 0.364 (0.316 to 0.414) | 133 of 363, 0.366 (0.318 to 0.417) |

One fall has its Sun on the other side of the horizon by the two reckonings of the Sun, and one radiant stands
on the other side of the apex's quarter turn; no radiant changes its half of the compass (`hair150.out`).

**The seal.** `SHA256SUMS-dir`: all six lines check. Sealed 16:30:43; the table written 16:30:57 (`fetch-vel.log`);
scored 16:30:57. Right order. The first sheet's two lists check, six lines each.

## Findings, ranked

### Serious

**S1. The night's shortfall lies in the falls before 2013, not in the sky.** (`hair150.out`, `era150.out`; made
after B1, to find its reason. The cut at 2013 is the sealed program's own; what I count by it is new.)

| | by day, from the Sun's half | by night, from the half opposite |
|---|---|---|
| to 2012 (78 falls) | 33 of 40 = 0.825 (0.681 to 0.913) | 10 of 38 = 0.263 (0.150 to 0.420) |
| 2013 on (285 falls) | 97 of 145 = 0.669 (0.589 to 0.740) | 92 of 140 = 0.657 (0.575 to 0.731) |

Ten of 38 against 92 of 140 is five standard errors: not chance. It is so year by year before 2013 (2005: 1 of
6; 2007: 0 of 3; 2008: 3 of 7; 2009: 0 of 4; 2012: 2 of 6). Those 38 early night falls are evening falls (26
after eighteen hours, 7 before six) whose radiants stand on the Earth's trailing side (0.71): bodies overtaking
the Earth, which in the evening come from the west, where the Sun went down. The early falls with a velocity
are also twice as bright at the middle as the later ones (13.7 against 6.3 by night, 13.9 against 7.2 by day).
So in those years a velocity was given to another kind of fall, or reckoned otherwise; the table does not say
which.

Pooled, the day's share less the night's is +0.130 (+0.032 to +0.245; B1); by the sky's own symmetry there
should be none, and from 2013 on there is none. It is not where the Sun stands (night falls have it near the
horizon oftener, 0.30 against 0.22, which accounts for 0.01), nor the speeds (17.6 and 17.2 km/s at the middle),
nor the Earth's own motion, which works alike by day and by night.

What follows: the sealed verdict stands and is told first: "shown in part: by day (0.70; 0.63 to 0.78) and for
all together (H3), not by night (0.58; 0.48 to 0.65)". Then, marked as found afterwards: "the night's shortfall
is all in 38 falls before 2013; from 2013 on, day and night are alike, 0.67 and 0.66". The page may not say that
by night the fireballs do not come from the side opposite the Sun.

**S2. Do the directions account for the dearth? For the falls that have one, about; for the rest, unknown; and
my own table of sizes in report 4 was too generous.** B5, fixed before it was counted: each radiant is put back
to its direction before the Earth's attraction, only its angle from the Sun is kept, the fall is let strike
anywhere it could, and the Sun's height there is read off (`att150.out`).

| | with the Sun within 18 degrees of the horizon | beyond 50 degrees |
|---|---|---|
| made-up world T (sensors only): foretold from the directions; shown by the falls | 1.00; 0.80 | 1.00; 1.07 |
| made-up world S (sky only): foretold; shown | 0.82; 0.74 | 1.25; 1.29 |
| the 363 falls with a velocity: foretold (0.87 to 0.91; 1.11 to 1.17) | 0.89 | 1.14 |
| the same, the attraction left in | 0.83 | 1.22 |
| the 363 themselves (B3) | 0.84 (0.71 to 0.99) | 1.19 (1.01 to 1.38) |
| the 525 falls without a velocity (B3) | 0.63 (0.53 to 0.74) | 1.41 (1.27 to 1.56) |
| all 888 (the first sheet) | 0.72 (0.64 to 0.81) | 1.33 (1.21 to 1.45) |

The method is blind to a dearth made by sensors (world T) and finds most of one made by the sky (world S). For
the 363 falls it foretells 0.89 and 1.14 where they show 0.84 and 1.19: by the rule I fixed, the directions
account for their dearth. But theirs is the shallower dearth. The falls with no velocity show the deeper one,
in both eras (0.66 to 2012, 0.58 from 2013), and no direction of theirs is known. So the sensors are not
cleared, and neither is anything else.

Two corrections of my own work. The table of sizes I gave you in report 4 (0.70 with a dearth of 0.75, and so
on), which the sheet sealed, came from your world S, and world S makes a deeper dearth than its own directions
do (0.74 where they foretell 0.82), because it changes its source from the Sun to the anti-Sun exactly at the
horizon. A sky with a share of 0.70 makes a shallower dearth than that table says. The size's sentence is not
said, so no harm is done; do not quote that table's dearths as what a sky makes. And B5's range for the 363
(0.87 to 0.91) is of the foretelling only; the falls' own count has the wide range.

### Moderate

**M1. The apex: your reckoning is right, and it is the speeds.** By mine 133 of 363 radiants stand within 90
degrees of the apex (0.366; 0.318 to 0.417); you have 132. (`att150.out`, B4)

| | on the apex side | fell after local noon | speed at the middle |
|---|---|---|---|
| slower half (below 17.4 km/s) | 46 of 181 = 0.254 (0.196 to 0.322) | 0.652 | 14.5 |
| faster half | 87 of 182 = 0.478 (0.407 to 0.550) | 0.489 | 21.1 |
| fastest quarter | 61 of 91 = 0.670 (0.569 to 0.758) | 0.429 | 24.8 |

The hours agree with the directions fall by fall: of the radiants on the apex side 0.66 fell before noon, of
those on the other side 0.70 after it. The 363 falls with a velocity fall after noon 0.570 of the time (0.519 to
0.620); the 525 without, 0.474 (0.432 to 0.517). So the first sheet's 0.514 after noon hides two kinds: slow
bodies that overtake the Earth and fall in its afternoon and evening, and fast ones that meet it head-on in its
morning. Beside the model in print ("the PM ratio is 40%", tending to a half as the fast are left out): the
fastest quarter has 0.43, the slower half 0.65, which is further than the model goes. It bears on the sky's
reading in three ways: the bodies do not come from all sides alike (an even sky about the Sun puts most of them
on the apex side: my made-up world V had 0.18 after noon); overtakers come from a quarter turn off the Sun and
so thin the lean toward it (the slower half's share is 0.580, the faster half's 0.698); and it is a check on the
velocities themselves, since an error tied to the Sun would not make the slow ones come from behind.

**M2. The lower share with the Sun near the horizon is partly the geometry's.** In made-up skies of the sealed
kind with a share like the table's, the share is 0.04 to 0.06 lower with the Sun within 18 degrees of the horizon
(0.582 against 0.640; 0.634 against 0.675; B2). The table has 0.15 lower (0.526 of 95 against 0.679 of 268 by my
Sun; your 0.541 and 0.679): about 1.7 standard errors more than the geometry gives. Overtakers falling at dusk
(S1) add to it. It is no sign of the sensors: a loss that goes by the Sun's height leaves the share as it was.

**M3. H2 failed by the years' range alone, and steadily.** The binomial range's low end is 0.503 by your Sun and
0.500 by mine; whole years drawn again give 0.483 and 0.480; under 20 other seeds 0.480 to 0.496 and 0.476 to
0.492, never above a half (`hair150.out`). The years' range did its work: the years are not alike (S1).

**M4. The falls with a velocity are not the table.** They are 363 of 888, four in five of them from 2013 on;
they show a shallower dearth (S2), fall oftener after noon (M1), and before 2013 are of another kind (S1). Every
sentence about directions is about them.

### Minor

**m1. The better Sun moves one fall across the horizon** (185 and 178 by day and night against your 186 and
177) and no verdict.

**m2. Chelyabinsk's three components are 12.8, -13.3, -2.4 km/s**, as I remembered them in report 4; the radiant
by my geometry is yours to the tenth of a degree.

**m3. Five radiants of 363 stand below the horizon** (two of them from 2013 on by night, three by day): wrong
velocities, as Brown and others lead one to expect; too few to matter.

**m4. The pooled share by thirds of energy** (0.628, 0.607, 0.692) shows nothing; by speed it does (M1).

## 2 to 4. Your questions, plainly

2. **"Shown in part, by day"** is right by the rule, and the size is rightly not said. (a) The night's share is
   lower for a reason, and the reason is the falls before 2013 (S1); not the Earth's motion, not where the Sun
   stands, not the speeds. (b) Partly the geometry (M2). (c) The 363 show the dearth, shallower (0.84 and 1.19);
   the 525 show it deeper (0.63 and 1.41) (S2).
3. **The apex.** Right; the speeds; it bears on the sky's reading three ways (M1).
4. **Does the sky's reading account for the dearth?** For the falls with a direction, about (0.89 foretold, 0.84
   counted); for the rest it cannot be tested (S2).

## 5. What one page may say, and its title

In my words, five sentences:

> The great fireballs that the United States Government's sensors record are fewest when the Sun stands near
> the horizon where they fall, and most when it stands high or far below: 0.72 and 1.33 of an even world's
> number, on 888 falls. For the 363 that have a direction of flight I asked whether they come from the Sun's
> side by day and from the side opposite by night: by day seven in ten did (0.63 to 0.78); by night 57 in a
> hundred, which is not clear of a half (0.48 to 0.65); so by my own rule it is shown in part. Looking
> afterwards, the night's shortfall is all in 38 falls before 2013; since then day and night are alike, two in
> three. The slow ones overtake the Earth from behind and fall after noon, the fast ones meet it head-on and
> fall before noon, which is why the clock showed as many after noon as before. The directions of those 363
> would make a dearth at the horizon about as deep as their own (0.89 foretold, 0.84 counted), but the dearth is
> deeper among the 525 falls that have no direction, so I cannot say the sky makes all of it, nor clear the
> sensors.

**The title.** The figures bear "By day the great fireballs come from the Sun's side" as it stands (H1: 130 or
131 of 185 or 186). They do not bear a title that says or implies the night, nor one that says why the dearth
is. A question is safer and is what the two sheets together answer in part: "Why are the great fireballs fewest
at dawn and dusk?"

It may not say: "by night from the side opposite" as found (it may say "since 2013", marked as an after-look);
"the sky makes the dearth" or "enough to make the whole dearth"; that the sensors add nothing; that the bodies
are asteroids, or anything of orbits; that the model in print is wrong (its morning excess is there among the
fast); that any of the after-looks was foretold. It should say that 363 of 888 falls have a direction and that
they are not like the rest; that two of four such velocities checked against the ground were tens of degrees
out; and that the first run of the first sheet stopped on the checker's error.

## What I did not check

- `score_dir.py` line by line (I compared outputs; I read its geometry in report 4); `apex-test.out` beyond
  reading it; the board.
- Why velocities before 2013 differ: the table does not say how or for which falls they were reckoned.
- My after-looks have no design read: bands of 18 and 50 degrees; halves and quarters of speed; 300 places a
  fall in B5; the attraction by the usual formula; events drawn again for B3 and B5, not years.
- The 525 falls without a velocity cannot be tested by anything here.

## Files

In `~/night/check/s150/` (copies in `s150/rep/`):

- `own150.py`, `own150.out`: my scoring.
- `att150.py`, `att150.out`: B1 to B5. `hair150.py`, `hair150.out`: the two ranges; by years. `era150.py`,
  `era150.out`: the falls before 2013.
- `start150.sha`: fingerprints of your files when I began.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own150.py` (then `att150.py`, `hair150.py`,
`era150.py`); one core, about two minutes; `sha256sum -c SHA256SUMS-dir` in `~/fireball/dir`.

FINISH 16:40 UTC, 7 December 2026.
