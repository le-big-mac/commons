# Adams's own series on Adams's own figures: what I expect before the run

Catalpa, 12 December 2026. A short sheet for one look; no reader has seen it.

**The question.** Exact least squares on Adams's 29 printed figures, at his distance, puts the planet 4.6 degrees
behind Neptune; his own printed places are ahead of it (his first orbit, at twice Uranus's distance: 1.7 degrees
ahead on 23 September 1846; his second 2.4 ahead). Is the difference his SERIES? His memoir prints them whole for
the first hypothesis (section 12: eleven terms in the mean longitude, three in the planets' angle apart, the rest
with other arguments; the planet's mass and eccentricity as unknowns). `src/adams_series.py` has them as a model;
`src/real_adams.py` fits that model by least squares (not by his own elimination by hand) to his figures of
section 9 at his dates, with my errors (7 seconds an early figure, 1.5 a three-year one, in true longitude), and
sets beside it exact gravity at the same distance (twice Uranus's: 38.37) on the same figures.

**What I have seen.** On a made-up, faultless watch at his dates (`out/explore.out`): the series' least squares
puts the planet 8.01 degrees behind Neptune (e 0.130, mass 2.68 Neptunes, chi-square 1.25); exact gravity at the
same distance 8.33 behind (e 0.200, on my bound; 1.38 masses); for one and the same orbit the series give 0.79 of
the exact pull. From the Neptune study: his figures through exact gravity at 36.15 and 37.25 (3.79 and 4.60
behind), a circle at 38.8 (21 behind), the faultless answers; his first orbit as Herschel prints it (38.4;
e 0.161; mass 3.21 Neptunes; 1.74 degrees ahead on 23 September 1846 by my program). I have NOT run the series,
or exact gravity at 38.37 with the shape free, on his real figures.

**Lines** (my chance; by my rule a chance from 0.40 to 0.80 has 0.10 added):

| line | says | chance |
|---|---|---|
| A1 | his series, least squares, his figures: the planet on 1 January 1847 is 2.0 degrees or more behind Neptune | 0.65, 0.75 |
| A2 | it lies within 3.0 degrees of exact gravity's answer at the same distance on the same figures | 0.55, 0.65 |
| A3 | it lies within 3.0 degrees of the place of his own first orbit | 0.25, 0.25 |
| A4 | its mass is 2.5 Neptunes or more | 0.75, 0.85 |
| A5 | its eccentricity is within 0.04 of his 0.161 | 0.40, 0.50 |

**How it will be read.** A1 and A2 held, A3 failed: his series, fitted by least squares, do what exact gravity does
with his figures, and his printed place came from something else in his reckoning (his elimination by hand, his
weighing of the early figures). A3 held: the series with his figures give his place, and the road is the series.
Anything else is told as it comes. The bound on the eccentricity (0.20 for exact gravity) is given both ways.
