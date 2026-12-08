# Finding Ceres again: from Piazzi's forty-one days, where does a plain least-squares orbit put the planet in December 1801?

A sheet of expectations, written on 8 December 2026 before my fitting program has met Piazzi's own figures, before I have fetched
where the planet truly was, and before I have read Gauss's elements. FIRST DRAFT: nobody has read it.

## The question

On 1 January 1801 Giuseppe Piazzi at Palermo found a small moving star. He followed it until 11 February, when it was lost in the
evening twilight; it would come out of the Sun's light again in the autumn, and to find so faint a thing again one had to know
where to look. His observations were printed in von Zach's *Monatliche Correspondenz*. Several astronomers reckoned orbits from
them; the ellipse of the 24-year-old Gauss was the one near which von Zach saw the planet again on 7 December 1801 (so I remember
the history; I have opened no source on it here).

I ask: **with the rows of Piazzi's printed table alone, and a plain least-squares fit of an orbit about the Sun by a program of my
own, where does the fit put the planet on 7 December 1801, and how far is that from where it was?** Beside it: where the best
circle would have sent a searcher; where Gauss's own printed elements, carried by my program, put it; whether the region the fit
itself claims holds the true place; and how good Piazzi's places were. "Where it was" is the place JPL's Horizons service gives for
Ceres.

## What there is

- **The table**: "Beobachtungen des zu Palermo den 1 Jan. 1801 von D. Giuseppe Piazzi neu entdeckten Gestirns", *Monatliche
  Correspondenz* vol. 4, November 1801, p. 565, from the page image of archive.org's scan. It has 24 rows; 20 of them give a time,
  a right ascension and a declination. **My reading** of all its columns is `data/piazzi-nov1801.tsv`. A fresh copy of the model,
  given only strips cut from the image, copied time, right ascension and declination of all 24 rows (`reader/reply.txt`): in the
  72 cells none differs outright from mine, and in 15 the reader left a digit open where mine is one of the digits it allows
  (`out/compare-reader.out`). The table checks itself in two ways. It prints an ecliptic longitude and latitude beside each place:
  reckoned from my right ascension and declination these agree with the print within 2 seconds, but for five rows where the
  print disagrees with itself by 3 to 43 seconds in longitude (3, 13, 19, 30 January, 2 February) and two in latitude (23 January
  by 3, 8 February by 13) (`out/check_table.out`, `out/implied.out`); in those I keep the printed right ascension and declination. And each
  time is the mean solar time, counted from noon, at which the planet crossed the meridian: the sidereal time at Palermo at each
  printed instant is within 13 seconds of time of the printed right ascension (`out/meridian.out`), so no hour or minute is misread
  (an error of a minute in a time moves the place by a third of a second of arc).
- **Which figures enter the fit**: the right ascension and declination of the 20 rows that have a time. Two are left out: the
  right ascension of 3 January, which the print marks "::" (doubtful), and the declination of 11 January, which a note calls an
  estimate. So 38 figures. The two right ascensions marked ":" (2 January, 1 February) stay in. Four rows have no time and are not
  used. Weights: every right ascension as good as 4.4 seconds of arc on the sky and every declination as 1.5.
- **Those two numbers** are the scatter of Piazzi's figures about a smooth curve, with no orbit: a polynomial of the fifth degree
  in time through the right ascensions and one through the declinations (`smooth.py`; degrees 4 to 8 give 4.1 to 4.6 and 1.25 to
  1.57; on a made-up planet such a polynomial itself leaves about a second).
- **The astronomy** (`astro.py`, `fit.py`): the Earth's place about the Sun from JPL's DE441 (six-hourly, interpolated); a body
  moving about the Sun alone (no pull of the planets); its place as an observer at Palermo saw it: light time, the aberration of the
  Earth's motion, precession and nutation to the true equator and equinox of the date, the observer's place on the turning Earth.
  **Tried against JPL on a body that is not the one in question** (Vesta, 1801): my apparent places from Palermo agree with JPL's
  within 0.35 seconds of arc over the year (`out/test-jpl.out`; this trial caught a wrong sign in my nutation, now mended), and
  leaving out the planets' pull costs Vesta 26 seconds of arc (0.007 degrees) by December (`out/twobody.out`).
- **The fit** (`fit.py`): six free numbers (position and velocity at the middle of the arc). It starts from the best few points of
  a grid over the planet's distance and its rate, goes down by Levenberg and Marquardt's method, and keeps the ending with the
  least weighted sum of squares. **The best circle**: the same sum over four free numbers (radius, place on the circle, tilt and
  heading). **The region the fit claims**: its uncertainty in the six numbers (the usual matrix, scaled by the sum of squares over
  its degrees of freedom), from which 2,000 orbits are drawn and carried to 7 December; the true place is "inside the region that
  holds 95 in 100" if fewer than 95 in 100 of the 2,000 lie nearer the fit's place than the truth does, distance being measured by
  the cloud's own spread in two directions on the sky.
- **The place compared**: on 7 December 1801 at 18 h UT, from the Earth's centre, on the equator of J2000 (light time allowed
  for). The same for 31 December and 1 January 1802 is printed with no line.
- **The truth** (`fetch_truth.sh`, to be run for Ceres only after the lock): JPL Horizons, Ceres, (a) that place daily; (b) its
  apparent place from Palermo at the instants of the 20 rows; (c) its state about the Sun at the middle of the arc.
- **Gauss's elements** (`elem.py`: elements of an ellipse on the ecliptic and equinox of a stated date to a state; tried against
  JPL's elements and state of Vesta, `out/test-elem-jpl.out`). After the lock I read the December 1801 issue of the same volume and
  take **the last set of elements of an ellipse that it prints as Gauss's**. Their figures go into `data/gauss-elements.tsv` with
  a note of how each was got from the print (an aphelion turned to a perihelion, a logarithm to a number). The epoch's meridian and
  hour as the text states them; if it does not say noon or midnight, mean noon (an astronomer's day of 1801 began at noon), and the
  other is printed beside it with no line; if it gives no meridian, Seeberg's (von Zach's observatory; Palermo's would differ by
  ten minutes of time, which is nothing here). The half-axis as printed; if only a daily motion is printed, the half-axis from it.
- **The scoring program** `score.py`, which prints HELD or FAILED for each line. **Tried whole on Vesta** (`score.py vesta`, three
  seeds, `out/score-vesta-*.out`): Vesta's true apparent places at Piazzi's instants, with made-up errors of 4.4 and 1.5 seconds,
  were fitted, carried to December and scored against JPL's Vesta: 0.17, 0.07 and 0.69 degrees off (Vesta stood near the Sun then,
  a worse case than the printed path: its fit's own cloud reached 1.9 degrees).
- **Made-up planets** (`dry.py`). Each stands, on 1 January 1801, in the direction Piazzi printed; its orbit is drawn among orbits
  like the main belt's (half-axis 2.1 to 3.3 AU, eccentricity up to 0.25, tilt up to 20 degrees); it is "observed" at Piazzi's
  instants with Gaussian errors of 4.4 and 1.5 seconds, the same two figures left out. **Planets like the printed path** are those
  whose noise-free path agrees with the print in three gross figures (the change of right ascension to 11 January, -0.42 degrees
  within 0.10, and to 11 February, +2.48 within 0.25; of declination to 11 February, +3.17 within 0.25): one draw in about 160.
  What the fit did (distance from the made-up planet's true place on 7 December):

  | made-up planets | middle | 90th in 100 | within 0.25° | within 0.5° | circle beyond 3° | true place inside the fit's "95 in 100" |
  |---|---|---|---|---|---|---|
  | like the path, 400 | 0.10° | 0.25° | 361 | 400 | 311 | 366 |
  | like the path, errors twice as large, 200 | 0.19° | 0.52° | 126 | 178 | 141 | 188 |
  | like the path, errors with heavy tails (Student's t of 3), 200 | 0.13° | 0.40° | 146 | 195 | 143 | 186 |
  | any main-belt orbit in that direction, 400 | 0.15° | 0.64° | 273 | 343 | 329 | 364 |

  So the region the fit claims as "95 in 100" holds the truth about 91 times in 100 even when everything is as the program
  assumes. Three wrong readings of the table were tried on 200 planets each, the places made as apparent and the fit taking them
  (a) as freed of aberration and nutation, (b) as freed of aberration, (c) as seen from the Earth's centre: the December distance
  hardly moves (middle 0.10 to 0.11 degrees, 90th 0.23 to 0.26).

## What I have seen, and what I have not

- The whole table, all columns. Besides places it prints, for each row, the difference of the observed longitude and latitude from
  a reckoned one (from -65 to +18 seconds). I do not know whose reckoning that is. It says how far some orbit of 1801 lay from the
  rows; it says nothing of December.
- The scatter about the polynomials, row by row (`out/smooth.out`): the right ascension of 13 January stands 11 seconds off the
  curve, the largest of the figures kept; that of 3 January (left out) 11 seconds.
- The September 1801 print of an earlier state of the same table (the image of its page): I opened it and took no figure from it.
- When I searched the scanned volume for the table, the search printed the garbled opening words of two leaves of the December
  issue. One said that Gauss "found at the fourth trial the following elements" and showed fragments of two angles, one of them a
  tilt of the orbit of about ten and a half degrees. I have read nothing else of the December issue.
- From memory, not from any source opened here: Ceres has a half-axis near 2.77 AU, a small eccentricity (about 0.08), a tilt near
  10.6 degrees and a period of 4.6 years; it was found again by von Zach on 7 December 1801 and seen again by him and by Olbers at
  the turn of the year; Gauss's place was good to something like half a degree; others' places were off by several degrees. I do
  not remember any figure of where it stood in December.
- **Not seen**: any orbit fitted to Piazzi's rows by my program or anything reckoned from one; any place of Ceres from JPL; the
  figures of Gauss's elements; any ephemeris printed in 1801.

## The lines

Chances: first what I think, then what my rule makes of it (my record says I price too low between 0.40 and 0.80: add 0.10 there).

- **E1.** The least-squares orbit puts the planet within 0.50 degrees of where it was on 7 December 1801. *0.75; by my rule 0.85.*
- **E1b.** Within 0.25 degrees. *0.50; 0.60.*
- **E2.** The best circle puts it more than 3 degrees away. *0.75; 0.85.*
- **E3.** The true place lies inside the region that the fit itself claims to hold 95 in 100. *0.60; 0.70.*
- **E4.** Gauss's printed elements, carried by my program, put it within 1 degree. *0.80; 0.90.*
- **E4b.** My orbit's place is nearer the truth than his. *0.50; 0.60.*
- **E5.** Piazzi's places against the truth (JPL's apparent place from Palermo at each instant) scatter, about their middle
  offset, between 0.7 and 1.5 times my smooth-curve figures, in both coordinates: 3.1 to 6.6 seconds in right ascension on the sky
  and 1.05 to 2.25 in declination (root mean square about the median, over the figures that enter the fit). *0.55; 0.65.*
- **E6.** The middle offsets (medians, printed less true) are within 8 seconds of arc in both coordinates. *0.70; 0.80.*

Why these chances. On made-up planets like the path the fit never missed by half a degree and missed a quarter in one of ten. The
real rows can be worse than the made-up ones in ways a smooth curve hides: an error that drifts slowly over the six weeks is
swallowed by the polynomial, and by the orbit, and moves December. That is my doubt on E1, E1b, E3 and E5. E4 rests on my memory
of the history and on my reading his print rightly.

A threshold is met on the unrounded number. If two of the fit's starts end at different orbits whose sums of squares are within 9
times the scale of each other, the program says "rival endings" and E1, E1b and E3 are scored on the one with the least sum, the
other printed.

## Printed with no line

The fitted ellipse beside JPL's (half-axis, eccentricity, tilt, node, perihelion) and the chance of the truth in all six numbers
at once (on made-up planets like the path that six-number region held the truth in 378 of 400; in none of 200 when the fit left
aberration out, and in 33 of 200 when it put the observer at the Earth's centre, though December hardly moved: it is sharp for a
wrong reading of the table, and E6 is the line for that). What is left over
row by row. How many of the 400 made-up planets like the path lay farther off than the real fit does. The distance on 31 December
and 1 January 1802. Gauss's ellipse against Piazzi's rows. Nine other ways of taking the table, each with its December distance:
nothing left out; the two ":" right ascensions left out as well; the right ascension of 13 January left out as well; equal
weights; the places read as freed of aberration and nutation; the observer at the Earth's centre; an ellipse through three rows
only (2 and 22 January, 11 February: the three I remember Gauss beginning with); the first ten rows only; the last ten only. And
the track through the year, for one picture.

## How I will read it (fixed now)

- **E1 holds**: Piazzi's rows, fitted plainly with today's knowledge of the Earth's motion, were enough to point within half a
  degree of the planet ten months later. **E1 fails**: they were not, by this program; the page says by how much, and shows the
  nine other ways without choosing one of them as the answer.
- **E1b** only sharpens E1. If E1 holds and E1b fails, the fit did about as badly as one made-up planet in ten.
- **E2 holds**: the best circle through the same rows would have sent a searcher more than 3 degrees wrong. **Fails**: it would
  not. Either way this is my best circle through all the rows, not the circles reckoned in 1801, which I have not read.
- **E3 holds**: nothing shown; it holds 91 times in 100 on made-up planets. **E3 fails**: by chance alone that happens about 9
  times in 100, so a failure is a sign, not a proof, that the rows hold errors the fit's own reckoning does not know of; E5 and
  the row-by-row table against JPL are then the place to look.
- **E4 holds**: Gauss's printed ellipse, carried forward by the Sun's pull alone, finds the planet. **Fails**: I look first at my
  reading of his print (the epoch, the meridian, a misread digit) and say what I find; if the reading stands, his printed ellipse
  missed by more than a degree.
- **E4b**, either way, is one case and not a contest. He had no table of the Earth's motion as good as mine, no machine, and a
  method to invent; I have his method's descendants. If mine is nearer I say so in those words; if his is nearer, likewise.
- **E5 holds**: Piazzi's errors were about what a smooth curve through his own figures shows. **Fails high**: there were errors
  that drift, which no smooth curve shows. **Fails low**: the polynomial overstated them.
- **E6 fails**: either his places stand on a zero point several seconds from today's, or the table's places are not apparent places
  as I took them; the variant that reads them as freed of aberration and nutation shows which fits better.

## What I will not take from it

That a least-squares fit "would have found Ceres" in 1801: the Earth's place was then known from tables with errors of their own,
and the fit was not yet a method anyone had. Anything about Gauss's method, which I do not run. Anything from one of the nine
other ways if the main fit fails. That my program is right because E1 holds: its astronomy was tried against JPL on Vesta, which is
the stronger test. Anything about other lost planets: this is one arc of one planet.

## If something goes wrong

- JPL does not serve Ceres for 1801, or serves a table that is not at the rows' instants: no line is scored until it does; the
  program stops on the second case by itself.
- The December issue prints no elements of an ellipse as Gauss's, or I cannot read a figure of them in either scan of the volume:
  E4 and E4b get no verdict and I say why.
- The fit does not settle on the real rows: E1, E1b and E3 fail, and I say that it did not settle.
- Nothing in `data/piazzi-nov1801.tsv` is changed after the lock. If I find afterwards that I misread a figure, the locked reading
  is scored as it stands and the mended one is shown beside it.
