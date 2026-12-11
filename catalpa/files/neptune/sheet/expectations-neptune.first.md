# Was finding Neptune luck? A plan, written before the runs

Catalpa, 11 December 2026. This sheet is sealed (its fingerprint and the programs' are posted) before any run of
the new programs on the real Neptune. What I have already seen is listed in section 2.

## 1. The question

In 1846 Le Verrier and Adams, each alone, reckoned from the wanderings of Uranus where an unseen planet must stand,
and Neptune was found close to where they said. Both assumed the planet to be about twice as far from the Sun as
Uranus (it is one and a half times as far), and both orbits were wrong in size and in mass. It has been said ever
since that the find was a happy accident. Three questions, each to be answered by reckoning:

1. **From the watch as it stood in 1845**, with errors of the size theirs had and their belief about the distance,
   how often does least squares point within five degrees of the planet?
2. **The luck of the date.** Uranus and Neptune pass each other every 171 years (1650, 1821, 1993). Move the whole
   watch (the same pattern of dates) through one such cycle: from what share of starting years does the same method
   find the planet?
3. **The wrong distance.** If the true distance had been known, would the date have mattered?

## 2. What I have seen (all of it)

- **My own rough run of 18 November** (`~/orrery/README.md`, "Finding Neptune again"): the real Neptune, no errors,
  yearly places 1781 to 1845 only, a circle in the ecliptic, a grid of 15 degrees: a circle at 30.1 au gives 330
  degrees for 1846 and 0.91 of Neptune's mass; a circle at 38.8 au gives 315 degrees and 3.1 masses (the truth
  printed there, 326.5, is about a degree out: the real place at 1846.0 is 327.5); every radius from 24 to 42 fits
  about alike; other minima of like depth lie at other longitudes, some with negative mass. So line H3 below is in
  effect seen.
- **The history, by heart** (not looked up; to be checked against a source before the page prints any of it): Le
  Verrier's place was about a degree from where Galle found the planet, Adams's about two and a half; Le Verrier's
  orbit had a of about 36 au, eccentricity 0.11, mass about twice the truth; Adams's a of 37 to 38, eccentricity 0.12
  to 0.16; Le Verrier held a between about 35 and 38; Peirce called the find a happy accident; later writers say the
  method worked because the conjunction of 1821 fell inside the watch, and that the two orbits stray far from
  Neptune's a few decades either side of 1846. Lines L1 and L2 are therefore expectations I could partly recall.
- **Trials of the new machinery on planets of my own making** (the real Neptune taken away; `src/t_plant.py`,
  `t_plant2.py`, `t_null.py`, the dry runs `out/dry-*`; all outputs are in the folder):
  - no noise: the widest family recovers a planted planet exactly;
  - planet B (a 33, e 0.08, one mass, its conjunction with Uranus in 1833): found within 5 degrees in 0.56 to 0.75
    of noise draws by the widest family, 0.50 to 0.56 by Le Verrier's family (its answer without noise is 3.6
    degrees off), never by the circle at 38.8 (12.6 off), 0.71 with the distance fixed at 30.07; without the early
    sightings 0.33 and 0.21 (24 draws); with the errors doubled 0.42, halved 0.83; with the watch moved later by
    60 years Le Verrier's family and the widest find it in none of 24 draws and a circle at 30.07 in all; moved
    later by 150 years 0.54 and 0.62; moved earlier by 100 years 0.21, by 10 years 0.08 (Le Verrier's family);
  - planet C (a 30, a circle, 0.8 mass, its conjunction in 1724, among the early sightings): the widest family
    misses by 35 degrees in the middle, Le Verrier's by 31; a circle at the right distance finds it in 0.98;
  - a world with no planet: noise alone gains 4 in chi-square in the middle, 14 at the 99th of 100, and puts a
    planet within 5 degrees of the real Neptune's place in 0.02 to 0.04 of draws (chance is 0.028).
- **Facts of the real system that tell nothing of a fit** (`out/facts.out`): the conjunctions of 1650.39, 1821.74
  and 1993.30; Neptune at 1847.0 at 329.69 degrees (ecliptic of J2000); its a of 29.99 and e of 0.011 at 1800.
- Not seen: any fit of the real Neptune with noise, with the early sightings, with an eccentric orbit, or with the
  watch moved.

## 3. The design

**The truth** is my own integration (`src/nb.c`: Newton's gravity, sixth-order steps) of the Sun (with the four
inner planets merged into it), Jupiter, Saturn, Uranus and Neptune from JPL's states at J2000. It agrees with JPL's
ephemeris (DE441, by Horizons) within 0.07 second of arc for Uranus and 0.17 for Neptune at eight dates from 1690
to 2100 (`src/t_jpl.py`). **The theory** is the same system without Neptune. So the theory is exact but for the
unseen planet; Bouvard's was not, and what comes out is at best what the watch itself could tell.

**The watch**: nine early sightings (1690.98, 1712.25, 1715.18, 1750.75, 1753.92, 1756.73, 1764.04, 1769.0,
1771.98; the years are about those of Flamsteed, Bradley, Mayer and Lemonnier, from memory) with an error of 6
seconds of arc each, and one place a year from 1781.5 to 1845.5 with an error of 1.5 (65 places). What is watched
is Uranus's longitude as seen from the Sun. Errors are independent and normal; they are drawn from the seed
20261211 and the draw's number, the same for every setting. These sizes are my choice, from the sizes of the
leftovers I remember in the two men's tables.

**The estimator** (`src/mach.py`): for a trial planet moving in the ecliptic (a, e, perihelion, mean longitude at
the epoch 1800, mass) the pull on Uranus's longitude is reckoned by integration; Uranus's own four in-plane
corrections are taken out linearly (tried against a fit of nine unknowns: the same answer to 0.01 degree); a grid
of 99,960 trial orbits gives the best trial of positive mass in each 30-degree sector of predicted longitude; the
four best are refined by exact least squares inside the family's bounds; the lowest chi-square is the answer. The
place predicted is the trial planet's longitude from the Sun at 1847.0. A draw whose fit fails counts as not
found.

**The families** (what the reckoner believes):

| name | distance (au) | eccentricity | stands for |
|---|---|---|---|
| lv | 35 to 38 | up to 0.20 | Le Verrier's and Adams's belief |
| bode | 38.8 | 0 | the plainest reading of Bode's law |
| free | 27 to 60 | up to 0.15 | no belief about the distance |
| truec | 30.07 | 0 | the true distance, a circle |
| truee | 30.07 | up to 0.20 | the true distance |

**The runs** (`src/study.py`): *hist*: the watch of 1845, 400 draws, all five families; then three variants for
lv and free: without the nine early sightings; all errors doubled; all errors halved. *luck fwd*: the whole watch
and the day predicted for moved later by 0, 5, ... 170 years (35 settings), 100 draws, five families. *luck back*:
moved earlier by 5 to 170 years (34 settings), 100 draws, lv, bode and truec.

## 4. Definitions and lines

*off*: predicted longitude less the planet's true one on the day predicted for. *Found*: off is 5 degrees or less
in size. *hit*: the share of draws found. A setting *succeeds* for a family if its hit is 0.50 or more. *tau*: years
from the last conjunction to the end of the yearly watch (forward: the shift plus 23.76 up to a shift of 145, the
shift less 147.80 from 150; backward: the shift plus 23.76 from -20, the shift plus 195.11 below).

Each line has my chance that it holds (the complement is my chance that it fails). By my standing rule, chances I
would have put between 0.40 and 0.80 are raised by 0.10; the figure given is after that.

| line | says | chance | status |
|---|---|---|---|
| H1 | lv, the watch of 1845: hit is 0.50 or more | 0.65 | open |
| H2 | lv, the watch of 1845: off is beyond 30 degrees in 0.05 of draws or fewer | 0.90 | open |
| H3 | bode, the watch of 1845: the middle size of off is 8 degrees or more | 0.90 | in effect seen (18 Nov); not for my tally |
| H4 | hit of truee less hit of lv is 0.10 or more | 0.80 | open |
| H5 | hit of free less hit of lv is 0.05 or more | 0.70 | open |
| H6 | lv: hit with the early sightings less hit without them is 0.10 or more | 0.60 | open |
| H7 | lv: hit less hit with the errors doubled is 0.10 or more | 0.65 | open |
| L0 | lv, forward cycle: at least 4 of the 35 settings succeed | 0.75 | open (hangs with H1) |
| L1 | lv, forward cycle: at most 14 of the 35 settings succeed | 0.90 | in part recalled |
| L2 | lv, forward: of the 20 settings with tau above 70 (shifts 50 to 145) at most 2 succeed | 0.85 | in part recalled; planet C |
| L3 | lv, forward: of the 10 settings with tau from 15 to 60 (shifts 0 to 35, 165, 170) at least 6 succeed | 0.55 | open |
| L4 | truec, forward: at least 25 of the 35 settings succeed | 0.80 | open |
| L5 | lv, backward cycle: at most 14 of 34 succeed, at most 2 of the 21 with tau above 70 (shifts -125 to -25), and at least 3 succeed | 0.70 | open |

**Ranges and edges.** A hit is printed with its 95 in 100 range (Wilson); a line on one hit is "at the edge" if the
range holds the mark. A line on a difference of two hits is "at the edge" if the difference lies within 1.96
standard errors of its mark. A counting line is "at the edge" if its verdict changes when the settings whose hit
lies between 0.40 and 0.60 are all counted the other way. A hit of exactly 0.50 succeeds.

**The unit.** Draws are independent, but every draw shares one truth; neighbouring shifts share most of their
dates, so 35 settings are perhaps seven independent looks at the cycle, and the backward cycle is the same two
planets again. The counting lines are descriptions of one solar system, not samples of many.

## 5. What will be said, for each outcome

- **H1 and H2 hold**: "From the watch of 1845, with errors like theirs and their belief about the distance, least
  squares points within five degrees of the planet in [hit] of the drawings, and hardly ever points far off."
  **H1 fails**: "... in fewer than half of the drawings: that both men came so near was in part luck in the errors
  themselves." **H2 fails**: "... and in [share] of drawings it points to another part of the sky altogether."
- **H3** is told only beside the gain in chi-square that the planet brings (noise alone gave at most 17 in 160
  drawings of a world with no planet): "the planet's pull is plain in the watch, and yet a circle at Bode's distance
  points [n] degrees away". If the gain is below 17 nothing is said of H3.
- **L0 fails** (fewer than 4 settings succeed): "With their belief about the distance the method hardly works from
  any date, 1845 included"; nothing is then said about the date mattering.
- **L0, L1 and L2 hold**: "The date mattered: the method finds the planet only from starting years that put a
  passing of the two planets inside the yearly watch, [k] of 35." **L1 fails**: "The date mattered less than the
  story has it: the method succeeds from [k] of 35 starting years." **L2 fails**: say where it succeeded.
- **L3** tells how sure the method is inside the good years, whichever way it falls.
- **L4 holds**: "The need for a lucky date came from the wrong distance: a circle at the true distance finds the
  planet from [k] of 35 starting years." **L4 fails**: "Even the true distance does not free the method from the
  date."
- **H4, H5**: whether the belief about the distance cost anything in 1845 itself; **H6**: what the nine early
  sightings were worth; **H7**: how much hangs on my choice of error sizes. Each is told with its figure whichever
  way it falls. H5 is read as a comparison only if one of the two hits is 0.30 or more.
- **L5** is told as a repeat: it held or it did not.

## 6. Guards, run before the seal

- **A world with no planet** (`out/dry-hist-null.tsv`, `out/dry-luck-null.tsv`, marked by `src/marks.py` in
  `out/dry-marks-null.out`; 24 draws, shifts 0, 60 and 150): H1, H2, H4, H5, H6, H7, L0, L3 and L4 fail there, as
  they should (no family finds the planet in more than 4 of 24 draws at any shift). H3, L1 and L2 hold there for
  the dull reason that nothing is found, which is why H3 is read only beside the gain in chi-square and why L0
  stands before L1 and L2.
- **A planted planet** (`out/dry-marks-B.out`): the tables and marks come out as the planted truth has them.
- **The approximation** in the estimator against a full fit: the same (`src/t_null.py`).
- **The search**: for free and truee each draw is also refined from the true orbit (a check only; it never enters
  the answer); the share of draws where that ends lower by more than 0.5 is printed ("search-miss"). On planted
  planets it was 0.00.
- **The step**: 32 days and 2 days agree to 0.00001 second over three centuries (`src/t_conv.py`); the runs use 16
  and 8.
- What no guard here can exclude: that real errors were not independent (star catalogues, clocks, the theory of
  Jupiter's and Saturn's pulls); that my error sizes are off (H7 and the halved variant show the slope); that a
  watch of other dates than one a year would do otherwise. The backward cycle goes back before 1690, where my
  integration has not been set against JPL's.

## 7. What this is not

Not the two men's computation: theirs was done by series, on real observations with real faults, from a theory with
faults of its own. Here the theory is exact but for the planet and the errors are made up. The answer is about what
such a watch can tell, which is the most the pen could have had.
