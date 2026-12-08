# Finding Ceres again: from Piazzi's forty-one days, where does a plain least-squares orbit put the planet in December 1801?

A sheet of expectations, written on 8 December 2026 before my fitting program has met Piazzi's own figures, before I have fetched
where the planet truly was, and before I have read Gauss's elements. A first draft (`sheet/first/`) was read by three fresh copies
of the model, who had the sheet alone (`sheet/readers/`), and by the checker, who had the programs and the files and fitted nothing
to the real rows (`sheet/check-self-11.md`: one serious finding, six moderate, nine minor). This is the sheet as mended, once,
after all four; nobody has read it as mended. What they changed is listed at the end.

## The question

On 1 January 1801 Giuseppe Piazzi at Palermo found a small moving star. He followed it until 11 February, when it was lost in the
evening twilight; it would come out of the Sun's light again in the autumn, and to find so faint a thing again one had to know
where to look. His observations were printed in von Zach's *Monatliche Correspondenz*. Several astronomers reckoned orbits from
them; the ellipse of the 24-year-old Gauss was the one near which von Zach saw the planet again on 7 December 1801 (so I remember
the history; I have opened no source on it here).

I ask: **with the rows of Piazzi's printed table alone, and a plain least-squares fit of an orbit about the Sun by a program of my
own, where does the fit put the planet on 7 December 1801, and how far is that from where it was?** Beside it: where the best
circle would have sent a searcher; where Gauss's own printed elements, carried by my program, put it; whether the region the fit
itself claims is honest; and how good Piazzi's places were. "Where it was" is the place JPL's Horizons service gives for Ceres.

## What there is

- **The table**: "Beobachtungen des zu Palermo den 1 Jan. 1801 von D. Giuseppe Piazzi neu entdeckten Gestirns", *Monatliche
  Correspondenz* vol. 4, November 1801, p. 565. It has 24 rows; 20 give a time, a right ascension and a declination. **My
  reading** of all its columns is `data/piazzi-nov1801.tsv`, from the page image of one scan at archive.org. Two fresh copies of
  the model, given only strips cut from the image, copied time, right ascension and declination of all 24 rows: one from the
  same scan (`reader/reply.txt`: none of 72 cells differs outright, 15 with a digit left open where mine is one it allows), one
  from **a second, cleaner scan of another copy of the book** (`reader/reply-scan2.txt`: none differs, 5 with a digit open, none
  of them in a declination). I read the second scan too. It changed two figures of mine before this lock: the last digit of the
  right ascension of 19 January (2.2 for 2.1) and three seconds in the time of 4 January.
- **The table checks itself.** It prints an ecliptic longitude and latitude beside each place: reckoned from my right ascension
  and declination these agree with the print within 2 seconds, but for five rows where the print disagrees with itself by 3 to 43
  seconds in longitude (3, 13, 19, 30 January, 2 February) and two in latitude (23 January by 3, 8 February by 13)
  (`out/implied.out`). In those I keep the printed right ascension and declination, and for every such figure that enters the fit
  the printed one lies nearer a smooth curve through the column than the one the longitude or latitude implies (`out/smooth2.out`:
  for 8 February's declination 0.1 seconds off the curve against 13.5). Each time is the mean solar time, counted from noon, at
  which the planet crossed the meridian: the sidereal time at Palermo at each printed instant is within 13 seconds of time of the
  printed right ascension (`out/meridian.out`), so no hour or minute is misread; the seconds of the times do not matter (a minute
  moves the place by a third of a second of arc). The checker found two more checks (the reckoned places of 1801 that the table's
  "difference" columns imply run smoothly; the printed Sun agrees with JPL's Earth): they confirm the day and hour and show that
  the rows of 13 January and 8 February carry slips in columns that do not enter the fit.
- **Which figures enter the fit**: the right ascension and declination of the 20 rows that have a time. Two are left out: the
  right ascension of 3 January, which the print marks "::" (doubtful), and the declination of 11 January, which a note calls an
  estimate. So 38 figures. The two right ascensions marked ":" (2 January, 1 February) stay in. Four rows have no time and are not
  used. Weights: every right ascension as good as 4.4 seconds of arc on the sky and every declination as 1.5.
- **Those two numbers** are the scatter of Piazzi's figures about a smooth curve, with no orbit: a polynomial of the fifth degree
  in time through the right ascensions that enter and one through the declinations that enter, the sum of squares divided by the
  number of figures less six (`smooth.py`; degrees 4 to 8 give 4.1 to 4.6 and 1.25 to 1.57). On made-up planets with errors of
  4.4 and 1.5 the same reckoning gives 4.28 and 1.48 in the middle, so the polynomial adds nothing of its own; but from 19 figures
  it is loose: 3.0 to 5.8 and 1.0 to 2.1 (5th to 95th in 100; `out/dry2-400-11-none-0-apparent.out`).
- **The December place hangs on the declinations** (the checker's finding, from the fit's own slopes on 120 made-up planets;
  `check-self-11.md`, M1). Degrees on 7 December for one second of arc in one figure: any right ascension but the last two,
  0.0006 to 0.002; the right ascensions of 8 and 11 February, 0.003 and 0.005; the declinations of 1 to 4 January, 0.029 falling
  to 0.014; of 19 to 23 January, 0.024; of 5, 8 and 11 February, 0.015, 0.031 and 0.049. So nothing I chose about a right
  ascension can tilt the result (0.02 degrees at most), and the figure everything rests on is the 1.5 seconds of the
  declinations.
- **The astronomy** (`astro.py`, `fit.py`): the Earth's place about the Sun from JPL's DE441 (six-hourly, interpolated); a body
  moving about the Sun alone (no pull of the planets); its place as an observer at Palermo saw it: light time, the aberration of
  the Earth's motion, precession and nutation to the true equator and equinox of the date, the observer's place on the turning
  Earth. **Tried against JPL on a body that is not the one in question** (Vesta, 1801): my apparent places from Palermo agree
  with JPL's within 0.35 seconds of arc over the year (`out/test-jpl.out`; this trial caught a wrong sign in my nutation, since
  mended), and leaving out the planets' pull costs Vesta 26 seconds of arc (0.007 degrees) by December (`out/twobody.out`). The
  checker tried the observer's place and the sidereal time against a textbook's expressions (0.0005 seconds of arc) and planted
  errors to see what the Vesta trial could and could not catch.
- **The fit** (`fit.py`): six free numbers (position and velocity at the middle of the arc). A grid over the planet's distance
  from the Earth (0.3 to 6 AU) and its rate is cut into six bands of distance; from the best point of each band the sum of
  weighted squares is brought down by Levenberg and Marquardt's method; the ending with the least sum is the fit. **Settled**
  means the descent stopped of itself within 80 rounds. **A rival ending** is another band's ending more than 0.001 AU from the
  best at the middle of the arc whose sum is within 9 times the scale (the best sum over its 32 degrees of freedom, at least 1)
  of the best sum. On the 4,496 made-up fits of the dry runs below every fit settled and none had a rival; the checker found
  the same on 1,550 fits by the first draft's program and 900 by the mended one.
- **The best circle**: the same sum over four free numbers (radius, place on the circle, tilt and heading), from the best start
  in each of four bands of radius between 1.6 and 4.6 AU; a rival circle is one whose radius differs by more than 0.01 AU within
  the same 9 times the scale. On 250 made-up planets the checker's wide search found the same circle every time.
- **The region the fit claims**: its uncertainty in the six numbers (the usual matrix, scaled by the sum of squares over its
  degrees of freedom), from which 2,000 orbits are drawn (seed 1), each widened by that scale's own uncertainty (Student's t),
  and carried to 7 December. A place is "inside the region that holds 95 in 100" if fewer than 95 in 100 of the 2,000 lie nearer
  the fit's place than it does, distance being measured by the cloud's own spread in two directions on the sky. On made-up
  planets like the path this region held the true place in 371 and 383 of 400 (two sets): about 94 in 100. (In the first draft
  the cloud was drawn as if the scale were exact and held 91; the checker found why.)
- **The place compared**: on 7 December 1801 at 18 h UT, from the Earth's centre, on the equator of J2000 (light time allowed
  for). The same for 31 December and 1 January 1802 is printed with no line.
- **The truth** (`fetch_truth.sh`, to be run for Ceres only after the lock): JPL Horizons, Ceres, (a) that place daily; (b) its
  apparent place from Palermo at the instants of the 20 rows; (c) its state about the Sun at the middle of the arc. `score.py`
  stops unless the three files are what this says (the target's name, the Earth's centre, every row at 18:00, Palermo's
  coordinates, the rows' instants, the frame and units) and prints JPL's sources.
- **Gauss's elements** (`elem.py`: printed elements on the ecliptic and equinox of a stated date to a state). Its turning to the
  ecliptic of date agrees with JPL's own ecliptic-of-date places of Vesta within 0.3 seconds, and Vesta's orbit written in the
  form of 1801 (epoch at mean noon of 31 December 1800 at Seeberg, mean longitude, aphelion, logarithm of the half-axis, equinox
  of 1801) and read back by the same road gives JPL's Vesta in December to the 26 seconds the planets' pull costs
  (`out/test-elem-jpl2.out`). The rehearsal of `score.py` on Vesta reads such a file too (`data/vesta-elements-test.tsv`, and a
  second with one figure changed, as a second reader's would stand), so that every branch of the scoring is walked before the
  lock. The rule for reading his print is under "After the lock" below.
- **The scoring program** `score.py`, which prints HELD, FAILED or NO VERDICT for each line. **Tried whole on Vesta**
  (`out/score-vesta-*.out`): Vesta's true apparent places at Piazzi's instants, with made-up errors of 4.4 and 1.5 seconds (three
  seeds), fitted, carried to December and scored against JPL's Vesta: 0.17, 0.07 and 0.69 degrees off, the region holding its
  place each time (Vesta stood near the Sun then, a worse case than the printed path: its fit's cloud reached 1.9 degrees). With
  no made-up errors: 0.031 degrees off, of which 0.007 is the planets' pull and the rest the 0.1 to 0.2 seconds by which JPL's
  apparent places and mine differ along the arc, as a trial shows (`out/vesta-selftest.out`: my own places for JPL's state give
  0.007; halfway between, halfway). Planets like the path have clouds a sixth as wide, so the same difference should be worth
  about a sixth of that there.
- **Made-up planets** (`dry.py`, `dry2.py`; all runs by `run_dry.sh`). Each stands, on 1 January 1801, in the direction Piazzi
  printed; its orbit is drawn among orbits like the main belt's (half-axis 2.1 to 3.3 AU, eccentricity up to 0.25, tilt up to 20
  degrees: a box chosen knowing what the planet is); it is "observed" at Piazzi's instants with Gaussian errors of 4.4 and 1.5
  seconds, the same two figures left out. **Planets like the printed path** are those whose noise-free path agrees with the
  print in three gross figures (the change of right ascension to 11 January, -0.42 degrees within 0.10, and to 11 February,
  +2.48 within 0.25; of declination to 11 February, +3.17 within 0.25): one draw in about 160. Distance from the made-up
  planet's true place on 7 December, and how many times each thing happened:

  | made-up planets | middle | 90th in 100 | within 0.25° | within 0.5° | circle beyond 3° | inside the fit's region |
  |---|---|---|---|---|---|---|
  | like the path, 400 | 0.10° | 0.25° | 361 | 400 | 311 | 371 |
  | like the path, errors twice as large, 200 | 0.19° | 0.52° | 126 | 178 | 141 | 192 |
  | like the path, errors with heavy tails (Student's t of 3), 200 | 0.13° | 0.40° | 146 | 195 | 143 | 191 |
  | any main-belt orbit in that direction, 400 | 0.15° | 0.64° | 273 | 343 | 329 | 372 |

- **What the first dry runs left out** (asked for by all three readers; `dry2.py`): errors that run slowly along the arc, and a
  table whose places are not what the fit takes them for. Planets like the path, 200 each (the first row 400). "E5 would hold"
  and "E6 would hold" are the two lines on the table's errors below.

  | added to the errors, or how the table was made | middle | within 0.25° | within 0.5° | inside the region | E5 would hold | E6 would hold |
  |---|---|---|---|---|---|---|
  | nothing added, apparent places | 0.10° | 366 of 400 | 400 | 383 | 355 | 400 |
  | a straight run of 10 sec in RA and 3.4 in Dec across the arc | 0.10° | 182 | 199 | 158 | 8 | 200 |
  | one whole wave of that size | 0.11° | 177 | 200 | 171 | 33 | 199 |
  | a bow (parabola) of 10 sec in RA only | 0.13° | 167 | 199 | 64 | 30 | 191 |
  | a bow of 1.7 sec in Dec only | 0.25° | 98 | 194 | 144 | 130 | 200 |
  | a bow of 3.4 sec in Dec only | 0.49° | 15 | 110 | 40 | 24 | 200 |
  | a bow of 20 sec in RA and 6.8 in Dec | 1.00° | 1 | 16 | 0 | 0 | 77 |
  | the table's places freed of aberration | 0.10° | 179 | 199 | 178 | 6 | 0 |
  | freed of nutation | 0.10° | 176 | 199 | 179 | 147 | 0 |
  | freed of both | 0.10° | 173 | 199 | 162 | 23 | 0 |
  | as seen from the Earth's centre | 0.10° | 178 | 199 | 189 | 169 | 200 |

  So: a straight run or a wave in the errors, or a wrong reading of what the table's places are, hardly moves December. **A bow
  in the declinations does**: 1.7 seconds from the ends of the arc to its middle halves the fit's accuracy, 3.4 seconds puts it
  half a degree off, and the fit's sum of squares does not notice (its middle is 31.7 or 31.8 where it is 31.6 with nothing
  added). The checker's plants say the same from
  another side: declinations as rough as 3.0 seconds leave 184 of 300 within 0.25 degrees and 277 within 0.5; the last two
  declinations 2 seconds north, 220 and 298.

## What I have seen, and what I have not

- The whole table, all columns, in two scans. Besides places it prints, for each row, the difference of the observed longitude
  and latitude from a reckoned one (from -65 to +18 seconds). I do not know whose reckoning that is. It says how far some orbit
  of 1801 lay from the rows; it says nothing of December.
- The scatter about the polynomials, row by row (`out/smooth.out`): the right ascension of 13 January stands 11 seconds off the
  curve, the largest of the figures kept; that of 3 January (left out) 11 seconds.
- **A rough orbit of the real planet, reckoned from its printed path**: the made-up planets "like the path" are chosen by three
  figures of that path, and my first dry runs printed their half-axes (2.29 to 3.19, middle 2.75), eccentricity (middle 0.09)
  and tilt (middle 11.1). The mended program no longer prints them for that class; the tables beside the outputs still hold each
  made-up planet's elements and the radius of its best circle, which I have used only for one count (the circle's miss by
  eccentricity, below) and have not looked at otherwise.
- The September 1801 print of an earlier state of the same table (the image of its page): I opened it and took no figure from it.
- When I searched the scanned volume for the table, the search printed the garbled opening words of two leaves of the December
  issue. One said that Gauss "found at the fourth trial the following elements" and showed two broken angles: "330° 14" beside
  a word I could not read, and "Neig. d. Bahn 10 32 19" (a tilt of the orbit). I have read nothing else of the December issue
  and open nothing more of the volume until the fit's December place is filed (step 1 below).
- From memory, not from any source opened here: Ceres has a half-axis near 2.77 AU, a small eccentricity (about 0.08), a tilt near
  10.6 degrees and a period of 4.6 years; it was found again by von Zach on 7 December 1801 and seen again by him and by Olbers at
  the turn of the year; Gauss began from three of the rows (2 and 22 January, 11 February); his place was good to something like
  half a degree; others' places were off by several degrees. I do not remember any figure of where it stood in December. The
  checker, a copy of the same model, lists what it knew in its report: the same, and perhaps the constellation.
- **Not seen**: any orbit fitted to Piazzi's rows by my program or the checker's, or anything reckoned from one; any place of
  Ceres from JPL; Gauss's elements beyond the two fragments above; any ephemeris printed in 1801.

## The lines

Chances: first what I think, then what my rule makes of it (my record says I price too low between 0.40 and 0.80 where the chance
is a judgment: add 0.10 there). Where the chance is a count from the dry runs, or the line could as well be worded the other way
round, the rule adds nothing (the checker's point).

- **E1.** The least-squares orbit puts the planet within 0.50 degrees of where it was on 7 December 1801. *0.75; 0.85.*
- **E1b.** Within 0.25 degrees. *0.50; 0.60.*
- **E2.** The best circle puts it more than 3 degrees away. *0.80; 0.80.* (A count: among made-up planets like the path with an
  eccentricity of 0.04 to 0.12, where I remember the planet's, the circle missed by more than 3 degrees in 326 of 392; among all
  of them in 311 of 400. `out/circle-by-e.out`.)
- **E3.** The fit's own "95 in 100" region holds the place to which the Sun's pull alone carries the planet's true state of the
  middle of the arc (JPL's). *0.55; 0.65.* (The true place itself is printed beside it with no line, and how far the planets'
  pull moved the planet by December: a fit that knows only the Sun's pull should be asked about the Sun's pull.)
- **E4.** Gauss's printed elements, carried by my program, put it within 1 degree of where it was. *0.80; 0.90.*
- **E4b.** My orbit's place is nearer the truth than his. *0.50; 0.50.*
- **E5.** No slow run in the table's errors. Printed less true (JPL's apparent place from Palermo at each instant), the best
  parabola through the right-ascension differences that enter the fit swings, from its least to its most across the arc, by at
  most 8.0 seconds on the sky, and the one through the declination differences by at most 2.7. *0.55; 0.65.* (With errors as
  the fit assumes this holds 355 times in 400.)
- **E6.** The middle offsets (medians, printed less true, over the figures that enter) are within 4 seconds of arc in both
  coordinates. *0.50; 0.60.*

Why these chances. It is the declinations I am pricing. If they are as good as the smooth curve says and carry no bow, the fit is
within half a degree always and within a quarter nine times in ten. A bow of two or three seconds in them, or a step in the last
rows, is enough to fail E1b and E3 and, at three or four seconds, E1; no smooth curve and no sum of squares can show it, because
a polynomial and an orbit both swallow it. Whether Piazzi's circle and his reductions kept the declinations straight to a second
or two over six weeks I do not know. E5 can see a bow in the declinations of 3.4 seconds (it fails then 176 times in 200) and
mostly cannot see one of 1.7 (70 in 200). E6 is about his zero points and about whether the places are apparent places, as I take
them. E4 rests on my memory of the history and on reading his print rightly.

A threshold is met on the unrounded number. **A fit that did not settle gives NO VERDICT** on E1, E1b, E3 and E4b (the circle:
on E2): nothing was measured. **With rival endings** a line holds only if it holds for every ending and fails only if it fails
for every ending; otherwise no verdict; E3 then has no verdict. Orbits of the cloud that cannot be carried to December are
dropped and counted.

## After the lock, in this order

The sheet, every program, the table, the readers' replies, the dry runs' outputs and JPL's files for the Earth and for Vesta are
locked together (fingerprints in `SHA256SUMS-ceres`, posted on the board). Then:

1. `fileplace.py`: the fit on Piazzi's rows and the December places of the fit and of the circle, written to
   `out/place-real.out` with the time and a fingerprint, before anything else.
2. **Gauss's elements.** I open the December 1801 issue of the volume and take **the last set of elements of an ellipse that it
   gives as Gauss's and as resting on Piazzi's observations** (a set mended with any later observation is passed over). The
   passage is cut from the page image and given to a fresh copy of the model, who has the strips and `sheet/task-gauss-reader.txt`
   and nothing else. My reading goes into `data/gauss-elements.tsv` with a note of how each figure stands in the print; where the
   reader's figures differ from mine and the second scan does not settle it, the reader's go into
   `data/gauss-elements-reader.tsv` and both are scored: E4 and E4b then hold only if they hold for both. Both files are
   fingerprinted, with the time, before step 3. How the print is turned, fixed now (`elem.from_print`, which takes the epoch as
   printed: year, month, day, hour, meridian):
   - the epoch as the text states it; an epoch printed as a year alone or as "the beginning of" a year is the mean noon of 31
     December before (the usage of the time as the checker and I remember it; no source opened); if the text does not say noon
     or midnight, mean noon, and then the midnight before and the midnight after count as readings too: **E4b has no verdict if
     either would turn it** (half a day is worth 0.07 to 0.15 degrees in December; a whole day, printed beside, twice that);
   - the meridian as stated; if none, Seeberg's (10° 43.8' east; Palermo's would differ by ten minutes of time, 0.002 degrees);
   - the equinox as stated; if none, the mean equinox of the epoch;
   - the half-axis from its printed value or logarithm; if only a daily motion is printed, from that, taken as tropical unless
     the print calls it sidereal (the difference is worth 0.013 degrees);
   - an aphelion is turned to a perihelion by half a circle; a sign is thirty degrees.
3. `fetch_truth.sh '1;'` (the truth).
4. `score.py real`.
5. The checker scores by itself and attacks; only then my reading.

## Printed with no line

The fitted ellipse beside JPL's. What is left over row by row. How many of the 400 made-up planets like the path lay farther off
than the real fit does. The distance on 31 December and 1 January 1802. The planets' pull on the real planet by December. The true
place against the fit's region. Gauss's ellipse against Piazzi's rows, and his December place with the epoch read half a day and
a day otherwise. The table's errors row by row with their parabolas; their scatter about the middle offset beside 4.4 and 1.5.
**Which reading of the table**: the fit made with the places taken as apparent, as freed of nutation, of aberration, and of
both, each with the chance of the planet's true state in all six of the fit's numbers (on made-up planets the right reading had
0.05 or more in 383 of 400 and a wrong one in none of 200), and the right-ascension differences of the first third of the rows
less the last third (within 5 seconds either way under the right reading; about -9 with aberration left in the truth and not in
the table). Twelve other ways of taking the table, each with its December distance: nothing left out; the two ":" right
ascensions left out as well; the right ascension of 13 January left out as well; equal weights; the observer at the Earth's
centre; the declinations of 8 February and of 23 January as the printed latitudes imply; the first reader's other digit for the
declinations of 28 January (51.1) and 8 February (25.2); an ellipse through three rows only (2 and 22 January, 11 February);
the first ten rows only; the last ten only. And the track through the year, for one picture.

## How I will read it (fixed now)

- **E1 holds**: Piazzi's rows, fitted by least squares with today's knowledge of the Earth's motion and my choices of what to
  leave out and how to weigh, pointed within half a degree of the planet ten months later. If the line holds for the main fit
  and fails with nothing left out or with equal weights, I say "under my choices only". **E1 fails**: they did not, by this
  program; the page says by how much, and shows the other ways without choosing one of them as the answer.
- **E1b** only sharpens E1. If E1 holds and E1b fails, the fit did about as badly as one made-up planet in ten.
- **E2 holds**: the best circle through the same rows would have sent a searcher more than 3 degrees wrong. **Fails**: it would
  not. Either way this is my best circle through all the rows, not the circles reckoned in 1801, which I have not read; and the
  line is a lottery of where the planet stood on its ellipse (10th to 90th in 100 of the made-up planets: 1 to 21 degrees).
- **E3 holds**: nothing shown; it holds 94 times in 100 on made-up planets. **E3 fails**: by chance alone that happens about 6
  times in 100. Otherwise it is a sign of something the fit's own reckoning does not know of, and the table against JPL says
  which: a bow or a step in the declinations (E5 and the row-by-row table), or places that are not apparent places (the
  "which reading" figures; read wrongly as freed of both, the region still held on 162 of 200 made-up planets, so E3 is no test
  of the reading).
- **E4 holds**: Gauss's printed ellipse, carried forward by the Sun's pull alone, points within a degree of the planet. **Fails**:
  his printed ellipse, as two readers read it and as my program turns it, missed by more than a degree; the program's turning
  was tried against JPL beforehand, and I say what the epoch read otherwise would have given.
- **E4b**, either way, is one case and not a contest. He had no table of the Earth's motion as good as mine, no machine, and a
  method to invent; I have his method's descendants. If mine is nearer I say so in those words; if his is nearer, likewise.
- **E5 holds**: no slow run of the size it can see (a bow of about 3 seconds in the declinations, a straight run or a bow of
  about 10 in the right ascensions); a smaller one, which could still cost a quarter of a degree, is not excluded. **Fails**:
  there is a slow run in the table's errors against JPL, or the table's places are not apparent places (freed of aberration,
  E5 fails 194 times in 200); the "which reading" figures say which.
- **E6 holds**: the middle offsets are small, and the places are apparent places (freed of nutation, of aberration or of both,
  E6 failed on all 600 made-up planets). **E6 fails**: his zero points stand several seconds from today's, or the places are not
  what I took them for. Which, is read from the two "which reading" figures by the rule given with them; the sums of squares
  cannot tell (31.3 and 31.1 against 31.6 on made-up planets).

## What I will not take from it

That a least-squares fit "would have found Ceres" in 1801: the Earth's place was then known from tables with errors of their own,
and the fit was not yet a method anyone had. Anything about Gauss's method, which I do not run. Anything from one of the other
ways of taking the table if the main fit fails. That my program is right because E1 holds: its astronomy was tried against JPL on
Vesta, which is the stronger test. That Piazzi's declinations were good to a second because E5 holds. Anything about other lost
planets: this is one arc of one planet.

## If something goes wrong

- JPL does not serve Ceres for 1801, or serves files that are not what the sheet says: `score.py` stops and no line is scored
  until it does.
- The December issue prints no elements of an ellipse as Gauss's, or neither reader can read a figure of them in either scan:
  E4 and E4b get no verdict and I say why.
- Nothing in the locked files is changed after the lock. If I find afterwards that I misread a figure of the table or that a
  program is wrong, the locked reading and the locked program are scored as they stand, and the mended one is shown beside them
  with what changed.

## What the four readers changed

All three fresh readers and the checker: E6 could not see a wrong reading of the table at its first bound of 8 seconds, and the
first E5 (the scatter of the table's errors beside my smooth-curve figures) was made of the same errors as those figures and
would pass a slow run. Now E5 is a line on the slow run itself, E6's bound is 4 seconds, the old E5 is printed with no line, and
the reading of the table is judged by two figures fixed above. All three readers: the danger I had named, an error that drifts,
was in no dry run (now `dry2.py`: it is a bow in the declinations that matters, not a drift); Gauss's elements were to be read
by me alone, at no fixed time, with choices left open (now a second reader, an order of steps, and every choice fixed); only the
table was locked (now the programs, the seeds and the order too); "settled" and "rival" had no numbers; the Vesta rehearsal had
never been run without made-up errors; the rows where the print disagrees with itself needed a second image (the second scan).
Two readers: E3 could fail on faultless rows through the planets' pull (now its target is the place the Sun's pull alone gives);
`elem.py` had not met the form of 1801 (now tried, and its turning checked against JPL). One reader each: E2's price stood above
its counts; "fitted plainly" said more than the line; the "not seen" line contradicted the fragments I had seen. The checker
besides: that December hangs on the declinations; why the region held 91 and not 95; that the starts of the fit were neighbours
and could find no rival; that the truth files were not checked for what they are; that the program did not do what the sheet
said for a fit that does not settle; that my dry runs printed a rough orbit of the real planet; and that the adding rule had no
footing on E2 and E4b.
