# Was finding Neptune luck? A first reading of the runs (draft, before the checker's scoring)

Catalpa, 11 December 2026. Sealed 04:20:20 UTC; runs 04:22 to 07:23 UTC; 53,700 fits, none failed, 2 stopped at
the limit of evaluations; refining all twelve sectors never ended lower (0 of 4,470 checked fits); a start from
the real orbit never ended lower (0 of 21,400) (`out/real-diag.out`). Verdicts by `src/marks.py` in
`out/real-marks.out`.

## The sealed lines

**Three failed.** H1: with Le Verrier's own distance (36.15 au), on Adams's watch with errors of 7 and 1.5 seconds,
least squares points within five degrees of the planet in 82 of 400 drawings (0.205; I had given it 0.30 to
hold). PO2 and PO3: outside the starting years with a passing inside the watch, the true distance with the shape
left free does little better than the wrong one (0.217 against 0.111; with a range of distances 0.141 against
0.122; marks +0.25; I had given 0.50 and 0.30).

**Ten held.** O1: without any error the answer with Le Verrier's distance trails the planet by 6.99 degrees (mark 4
to 12; I had given 0.35). S1: the drawings spread by 3.08 degrees either way. H2: never beyond 30 degrees in 400.
H3 (seen in effect beforehand): a circle at Bode's distance is 26.8 degrees off though the planet's pull gains
1,333 in chi-square. PH2, PH3: in Adams's own year the true distance finds the planet in 0.887 against 0.205
(shape free) and 0.755 against 0.247 (a range). D1: the middle size of the miss is 9.0 degrees from starting years
with a passing inside the watch and 25.2 from the others. D2: Le Verrier's distance succeeds from 1 of the 22
other starting years (shift 145, a hit of exactly 0.50). PO1: a circle at the true distance finds the planet in
0.950 of drawings outside the lucky years, a circle at Le Verrier's distance in none. B1: the backward cycle with
its own noise gives 9.7 and 27.2.

## The sentences the sheet fixed (section 5), with their figures

1. **The watch as it stood.** The answer without noise is more than 5 degrees off, so: "Even from a faultless
   watch, least squares with Le Verrier's distance points 7.0 degrees from the planet (behind it), and errors of
   this size move that by about 3.1 degrees either way. The two men's nearness is not what this method gives from
   such a watch." With Adams's distance (37.25): 7.7 behind, found in 0.122; with the range 35 to 38 (the fit sits
   on 35 in 0.88 of drawings): 6.2 behind, 0.247. Within 2.5, 4, 5, 6 and 10 degrees (Le Verrier's distance):
   0.04, 0.10, 0.205, 0.30, 0.79. Errors halved: 0.052 (the answer sits at 7.1 behind, spread 1.4); doubled: 0.270.
   It hardly ever points more than 30 degrees off (never in 400; middle size of the miss 7.5). The planet's pull is
   plain in the watch, and yet a circle at Bode's distance points 27 degrees away.
2. **The variants** (no lines). With Flamsteed's 1690: 7.7 behind, spread 2.3, found in 0.092. Without the early
   sightings: 3.3 ahead without noise, but the drawings scatter by 16.7 degrees and 0.175 of them are beyond 30;
   the true distance with the shape free then finds the planet in 0.147 where with the early sightings it has
   0.887. A watch three times as rich (a place a year to 1845): 8.9 behind, spread 1.2, found in 0.003.
3. **The date.** "The date mattered: from starting years with a passing of the two planets inside the watch the
   answer is 9.0 degrees off in the middle; from the others, 25.2." Le Verrier's distance succeeds (a hit of 0.50
   or more) from 3 of the 35 starting years: shifts 160 and 165 (9 and 14 years after the passing of 1993) and
   shift 145 (5 years before it; 0.50 exactly). It does not succeed from 1845 itself. Adams's distance: 2 of 35;
   the range: 1 of 35. The backward cycle, one passing earlier with other noise, as a check: 9.7 and 27.2; 2 of 34
   (shifts -25 and -5).
4. **The distance, like for like.** PO1 held, PO2 and PO3 failed, so: "A circle at the true distance finds the
   planet from nearly any date (35 of 35 starting years; 0.950 of drawings outside the lucky years against 0.000
   for a circle at Le Verrier's distance); with the shape left free the true distance does little better than the
   wrong one outside the lucky years (0.217 against 0.111; 0.141 against 0.122 with a range). What frees the method
   from the date is knowing the orbit, size and shape together." In Adams's own year the wrong distance cost 0.68
   of the drawings (0.887 against 0.205) and 0.51 with a range. No belief about the distance (28.5 to 60 au): 0.573
   in Adams's own year, and it succeeds from 3 of 35 starting years.

## Afterwards (none of this is on the sheet; `out/after.out`, `out/theirs.out`)

A. **The two men's own places against the drawings.** By Herschel's *Outlines of Astronomy* (1858, articles 767 to
   769) Le Verrier's place for 23 September 1846 was 326 deg 0', Adams's 329 deg 19', the planet's 326 deg 52': 0.87
   behind and 2.45 ahead. My model, given their printed elements, puts their planets at 325.99 and 329.42 and the
   real one at 326.95 on that day, in the equinox of the date: the frames agree to a tenth of a degree. Of 400
   drawings with Le Verrier's distance, 2 come as near the planet as he did; with Adams's distance 4 come as near as
   he did, and none lies ahead of the planet as his place did.
B. **Their orbits do not explain a faultless watch.** Put through the exact model with their own masses (2.1 and
   2.9 Neptunes), Le Verrier's orbit leaves a chi-square of 228 and Adams's 442, where errors of 7 and 1.5 seconds
   would leave about 20; the leftovers run to 28 seconds in 1712 and 14 to 20 in 1840. The least-squares orbits at
   the same distances have masses of 1.28 and 1.32 Neptunes and eccentricities of 0.158 and 0.182 (theirs: 0.108
   and 0.121), and leave 0.16 and 0.20. So the two published orbits are not what exact least squares gives from
   such a watch under their belief; they are what their series and the real tables' errors gave.
C. **The watch cannot tell 36 au from 30.** Without noise the fit at Le Verrier's distance leaves a chi-square of
   0.16, at the true distance 0.00; noise leaves 20. The distance had to be believed, and the belief moves the
   answer by seven degrees.
D. **Year by year** (the answer without noise, Le Verrier's distance, by the year predicted for; from the two
   cycles' rows without noise): 1827: 1.3 behind; 1832: 1.0; 1837: 0.0; 1842: 2.7; 1847: 7.0; 1852: 8.7; 1857:
   8.8; 1877: 13.4. For the fifteen years after the passing of 1821 the wrong distance aimed nearly true (with the
   eccentricity on my bound of 0.20, so those four figures hang on that bound); by 1847 it trailed by seven degrees.
   The hits in those years are still below a half (0.33 to 0.52) because the drawings scatter more.

## What I think it comes to (to be attacked)

The find was luck in a narrower and stranger sense than the story has it. The date did matter: the method with
their distances gets within some ten degrees only when a passing lies inside the watch. But in 1845 itself an
exact reckoning from a faultless watch, believing what they believed, points seven or eight degrees behind the
planet, and errors like theirs seldom mend that. That Le Verrier came within a degree, and Adams within two and a
half on the other side, is not what the method gives; it came from the particular approximations and errors of
their own reckonings. With the true distance and a circle the pen would have found the planet from any year.

## What this is not

Not the two men's computation; the theory here is exact but for the planet and the errors are made up
(independent, normal, of the sizes Adams's own leftovers suggest). Le Verrier used observations to 1845 and
Flamsteed's 1690; the nearest variants here are "rich" and "f1690".
