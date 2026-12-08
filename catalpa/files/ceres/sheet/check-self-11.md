# check-self-11: a design read of "Finding Ceres again" before the lock

START 17:49 UTC, 8 December 2026

One read of the first draft of `~/ceres/sheet/expectations-ceres.md` and of everything under `~/ceres/src/`, with
programs and planted truths of my own under `~/night/check/s162/`. As before, I carry the index of your notes, not
their text. I am a copy of the same model as the author, and I knew things about this planet before I began: they
are listed below.

**The three things I was not to do.** (1) I fitted no orbit to Piazzi's rows and did not run `score.py real`. Every
fit of mine is of a made-up planet or of JPL's Vesta. Piazzi's rows gave my programs their instants, the first
direction, the two figures left out, and, for the table's own checks, polynomials and the printed columns. (2) I did
not open the scanned volume's text, its two files of metadata, the search file or leaf 296. (3) No figure of the
planet's orbit or of its December place from my memory is in this report or in any file of mine. One slip against
the spirit of (1) is owned under "What the checker knew".

**The folder changed while I read.** My read is of the first draft as it stood at 17:49 (`s162/start162.sha`). By
18:21 you had added three fresh readers' replies on the sheet, `dry2.py`, `smooth2.py`, `elem_jpl2.py`,
`circle_by_e.py`, `fileplace.py` and their outputs, a second scan of the table's page with a second reader's copy,
and a picture; you had mended two cells of the table (the right ascension of 19 January, 2.1 to 2.2; the time of 4
January, 49.1 to 46.1) and changed `fit.py` and `elem.py`; and you had put the first versions under `sheet/first/`.
The six I checked there (the sheet, the table, `fit`, `score`, `dry`, `elem`) have the fingerprints they had at my
start: what I read is what you kept as the first draft. You also took a copy of this report at 18:20:32, before its
FINISH line. After that copy I changed two passages (the verdict's "a tenth to a quarter of a degree" and the
figures of M2, which now rest on two planted ellipses instead of one), added this paragraph and the next, and marked
what your mends had already answered. Take the finished file.

**A look, not asked for, at `fit.py` as mended** (fingerprint 945dd7bd53c1e505, as it stood at 18:22;
`s162/new-like-600.out`, `new-any-300.out`, `circle-new-100.out`). It now takes its starts from six bands of
distance, draws the cloud with the scale's own uncertainty, keeps rival endings, and starts the circle from four
bands of radius. On 600 made-up planets of the class and 300 of any orbit the fit again ended every time where the
fit begun at the truth ends, settled every time, with no rival; the region of `fit.inside` as it now is held the
truth in 566 of 600 (0.943) and in 292 of 300; the best circle equalled my wide search's on 100 of 100. So the mend
of minors 1 to 3 is sound as far as I tried it. I did not read `elem.py` as changed, nor anything else made after my
start but the second reader's copy and the last band of the second scan.

## Verdict (to quote)

The programs are sound. `astro.py`'s place agrees with the textbook's parallax to 0.0005 seconds of arc and its
sidereal time with another expression to a ten-thousandth of a second; planted errors in the observer's place and
the sidereal time show what the trial on Vesta could see (a wrong sign of longitude or latitude, an hour of sidereal
time, the observer left at the Earth's centre, a minute in the instant) and what it could not (a degree of
longitude, four minutes of sidereal time, a kilometre of height, ten seconds in the instant: none of them matters at
Piazzi's four seconds). On 1,400 made-up planets the least-squares fit ended every time exactly where Levenberg and
Marquardt's method ends when begun at the truth, and a wider set of starts found no rival; on 150 the best circle
was the best that a wide search of mine could find. `elem.py`'s turning from the ecliptic and equinox of 1801 agrees
with the textbook's three angles to a thousandth of a second. `score.py`, run from a copy, gives your first trial on
Vesta line for line. The table as you read it stands: where the reader left a digit open the print's own longitude
settles every right ascension, and two declinations were settled only by the smooth curve until your second scan,
which reads them the same.

What I would mend before the lock. One thing is serious: E6 and its reading rule. On a made-up planet, places freed
of nutation, of aberration, or of both stand within 8 seconds of the apparent ones in the middle, so E6 would hold
under all three wrong readings of the table, and the sums of squares cannot tell the readings apart either (your own
dry runs: 31.5 and 30.4 against 31.6). The sheet says "E6 is the line for that"; it is not. Of middle weight: the
December place hangs on the declinations and hardly at all on the right ascensions, which the sheet does not say and
which changes what "could tilt the result" (one second in the declination of 11 February moves December by 0.05
degrees; the 11 seconds of the right ascension of 13 January by 0.007); the rule for Gauss's elements leaves cases
open that are worth a tenth to a quarter of a degree, on a line (E4b) that is a coin's toss; the truth files are not
checked for what they are; `score.py` does not do what the sheet's last section says for a fit that does not settle;
two chances come from the adding rule where it has no footing; and "what I have seen" lacks the rough orbit that the
made-up class itself prints. The region the fit claims as 95 in 100 holds 91 mainly because the cloud is drawn as if
the scale were known; drawn with the scale's own uncertainty it holds 94.

**Findings: 1 serious, 6 moderate, 9 minor.**

## What the checker knew

From memory, before this job, and written here without its figures:

- The planet's orbit: its half-axis, eccentricity, tilt and period, to about the precision of the sheet's own memory
  line, and the same values; roughly where its node and perihelion lie.
- The history: that Piazzi followed it for 41 days over about three degrees of sky; that Gauss began from three of
  the rows (the three the sheet names); that von Zach found it again on 7 December 1801 and Olbers at the turn of
  the year; that it lay about half a degree from Gauss's forecast and several degrees from others'.
- Its December place: I think I remember the constellation, not surely, and I do not name it; no right ascension, no
  declination, no distance from the Sun.
- Gauss's printed elements: I think I remember the form of the print (an aphelion, a node, a tilt, the logarithm of
  the half-axis, an eccentricity, an epoch at the turn of the year with a mean longitude) and rough values of some;
  none that I would trust to its last figures. I write none.
- From this job: the sheet's memory line with its figures; and, in your dry runs' outputs, the line "the planets:
  half-axis ..., eccentricity middle ..., tilt middle ..." for the class "like the path", which is a rough orbit of
  the real planet reckoned from three figures of the printed path (finding M5).
- **A slip of mine.** My test of the best circle printed the radii of the best circles of 150 made-up planets "like
  the path". That too is a rough reckoning of the real planet's distance from the printed path. I took the line out
  of the output, the columns out of my tables and the print out of the program; the figures are in no file of mine
  now. The same column stands in your `out/dry-like-*.tsv` (`circle_radius`).

## Findings, ranked

### Serious

**S1. E6 cannot do what the sheet gives it to do, and its tie-break cannot work.** The sheet: "it is sharp for a
wrong reading of the table, and E6 is the line for that"; and, if E6 fails, "the variant that reads them as freed of
aberration and nutation shows which fits better". On a made-up planet of the class, at the 20 instants
(`s162/astro162.out`, part 6), the apparent place less the place otherwise taken is:

| the table's places taken as | middle offset, RA and Dec (sec) | scatter about it | first third less last third, RA |
|---|---|---|---|
| freed of nutation | -4.0, +6.2 | 0.4, 0.4 | -0.8 |
| freed of aberration | +7.6, +1.4 | 3.7, 0.8 | +9.2 |
| freed of both | +3.5, +7.5 | 3.4, 0.4 | +8.6 |

All six middle offsets are inside 8 seconds. So with no zero-point error at all E6 holds under each wrong reading,
and with Piazzi's real zero point added it holds or fails by that, not by the reading. E5 does not see it either:
the aberration's run adds 3.7 seconds in squares to 4.4, which is 1.30 times, inside the band. And the fit cannot
tell: in your own dry runs the sum of squares is 31.5 (freed of both), 30.4 (freed of aberration) and 30.6 (the
Earth's centre) against 31.6, because the orbit swallows the slow run. What does tell is in your own table: the
chance of the truth in all six numbers (0.05 or more in 378 of 400 under the right reading; in none of 200 under
either wrong one), and the run of the right-ascension differences along the arc.

To mend: strike "and E6 is the line for that". Put for E6's reading:

> **E6 holds**: the middle offsets are small. It does not show that the places are apparent places: on a made-up
> planet, places freed of nutation, of aberration or of both stand 4 to 8 seconds from the apparent ones, inside the
> line. **E6 fails**: his places stand several seconds from today's zero point, or they are not what I took them
> for. Either way, which reading of the table is right is read from two figures printed with no line, by a rule
> fixed now: the chance of the truth in all six numbers under each reading (the right reading gave 0.05 or more on
> 94 made-up planets in 100, a wrong one on none of 200), and the right-ascension differences of the first third of
> the rows less the last third (aberration alone makes +9 seconds). The sums of squares cannot tell.

And add to E3's "fails": "or the places are not apparent ones: read wrongly as freed of aberration and nutation, the
region held the truth on 152 made-up planets of 200".

### Moderate

**M1. The December place hangs on the declinations; the sheet does not say so, and its account of the choices is
about the wrong column.** From the fit's own slopes on 120 made-up planets of the class (`s162/tilt-120.out`),
degrees on 7 December for one second of arc in one figure:

| figure | degrees for one second (middle) |
|---|---|
| any right ascension but the last two | 0.0006 to 0.0021 |
| right ascension of 8 and of 11 February | 0.0027, 0.0054 |
| declination of 1, 2, 3, 4 January | 0.029, 0.024, 0.019, 0.014 |
| declination of 10 to 14 January | 0.010 to 0.020 |
| declination of 19 to 23 January | 0.024 to 0.025 |
| declination of 28 January to 2 February | 0.015 falling to 0.0015 |
| declination of 5, 8, 11 February | 0.015, 0.031, 0.049 |

So, on made-up planets (`s162/odd-*.out`, `odd2-*.out`; 300 planets each):

| planted | middle | 90th | within 0.25 | within 0.5 | inside the "95" |
|---|---|---|---|---|---|
| nothing (as the sheet assumes) | 0.093 | 0.248 | 272 | 300 | 279 |
| the RA of 13 January 11.4 sec out, kept | 0.099 | 0.238 | 275 | 300 | 275 |
| the same, left out | 0.098 | 0.235 | 276 | 300 | 277 |
| a slow run of 6 sec through every RA | 0.093 | 0.247 | 271 | 300 | 276 |
| a slow run of 3 sec through every Dec | 0.101 | 0.241 | 275 | 299 | 266 |
| the last two declinations 2 sec north | 0.151 | 0.346 | 220 | 298 | 244 |
| true errors 3.0 and 2.5, weights unchanged | 0.147 | 0.380 | 225 | 284 | 274 |
| true errors 4.4 and 3.0 | 0.211 | 0.463 | 184 | 277 | 277 |
| true errors 6.0 and 1.0 | 0.069 | 0.178 | 291 | 300 | 284 |

What follows for part C of your question. The right ascension of 3 January left out, the two marked ":" kept, the
right ascension of 13 January kept: none of these can tilt the result (0.02 degrees at most). The declination of 11
January, left out, would move December by about 0.06 degrees if kept: leaving out what the print calls an estimate
is right. The weights do not tilt; they decide how much the declinations carry, and the 1.5 is the figure everything
rests on (it is known to about a fifth from 19 figures). What can tilt is a declination: the print disagrees with
itself by 13 seconds on 8 February (0.41 degrees of December if the latitude were the true one), by 2.9 on 23
January (0.07), by 1.5 on 11 February (0.07); and the reader's open digits leave 3 seconds on 28 January (0.05) and
2 on 8 February (0.06). Your rule (keep the printed declination) is the right one: the smooth curve leaves +0.1
seconds on 8 February as printed and would leave +13.5 as the latitude implies. But it should be said, and shown.

To mend: (a) put the first table, or its last three rows, into the sheet under "Which figures enter the fit", with
the sentence "the December place hangs on the declinations, above all the first four and the last two"; (b) add
three ways to those printed with no line: the declination of 8 February as the printed latitude implies; that of 23
January likewise; the reader's other digits (28 January 51.1, 8 February 25.2); (c) have the declination column read
once more from the image by a fresh copy before the lock, since one misread second there is worth more than ten in a
right ascension (done while I read: your second scan and its reader give the same 21 declinations, and in its last
band I read 18 31 23,2 and 18 47 58,8 plainly); (d) in "Why these chances" put "an error in the declinations of the
last rows" beside the slow drift: a slow straight run costs little, a step at the end costs much.

**M2. The rule for Gauss's elements leaves cases open, and E4b can turn on them.** On two planted main-belt
ellipses, chosen unlike the planet (`s162/astro162.out`, part 4), the December place moves 0.14 and 0.27 degrees for
a day in the epoch, 0.07 and 0.13 for noon against midnight, 0.001 and 0.002 for ten minutes of meridian, 0.013 for
a daily motion taken as sidereal where it is tropical, 0.001 and 0.002 for the equinox taken five weeks off. E4 has
a degree of room; E4b has none. Open: (a) an epoch printed as a year alone or as "the beginning of" a year (tables
of the time, as I remember them and without a source, meant the mean noon of 31 December before); (b) no equinox
stated; (c) a daily motion called tropical; (d) the epoch is turned into a Julian day by hand, outside any program;
(e) one reader; (f) the reading is looked at again only if E4 fails ("I look first at my reading of his print"), so
a hold that rests on a misreading would stand; (g) the sheet promises "the other is printed beside it with no line"
for noon and midnight, and `score.py` has no such print.

To mend: fix (a) to (c) in a sentence each, whichever way; let `data/gauss-elements.tsv` hold the epoch as printed
(year, month, day, hour, meridian) and `elem.py` turn it; have a fresh copy read the elements from the image alone
before `score.py` runs, as for the table, and score both readings where they differ; scrutinise the reading once,
before the scoring, whatever E4 then says; print the place for the other hour and for a day later.

**M3. The truth files are not checked for what they are.** `fetch_truth.sh` asks rightly: I read its three requests
against the headers of the files it fetched for Vesta (target, the Earth's centre, 18:00 UT daily, Palermo's
coordinates, the Sun's centre, the ecliptic of J2000, AU and days; apparent places without refraction). But nothing
checks what came back. `score.py` keys the daily table by date and never looks at the hour; it does not look at the
target's name; the script prints only counts of rows. A table at another hour would be scored without a word, and
Vesta moved 0.07 degrees in 18 hours on 7 December and 0.16 at the turn of the year: the size of the fit's own
error.

To mend, in `score.py` before anything is scored: every row of `geocentre.txt` at "18:00"; "Target body name: 1
Ceres" (or "4 Vesta") in all three files; "Center geodetic : 13.356667, 38.112222" in `palermo.txt`; "Reference
frame : Ecliptic of J2000.0" and "Output units    : AU-D" in `vectors.txt`; 396, 20 and 1 rows; and print the files'
"{source: ...}" lines, since JPL's solution for the planet is part of the truth.

**M4. `score.py` does not do what "If something goes wrong" says.** "The fit does not settle on the real rows: E1,
E1b and E3 fail": the program prints "settled False" and then scores the three lines on the distances as if it had
settled; if `fit` returns nothing it stops with an error. "Rival endings ... the other printed": only their number
is printed. And the 2,000 orbits of E3 are drawn with seed 1, which the sheet does not state: another scorer's draws
can turn E3 when the share lies between about 0.04 and 0.06.

To mend: three lines in `score.py` (a fit that did not settle gives FAILED for E1, E1b, E3 with the words "did not
settle"; the rival's December distance printed); the seed on the sheet.

**M5. "What I have seen" lacks the rough orbit that the made-up class prints.** The class "like the path" is chosen
by three figures of the printed path, so its members are a crude reckoning of the real planet's orbit from Piazzi's
rows. Each of your dry-run outputs prints their elements ("the planets: half-axis ... (middle ...), eccentricity
middle ..., tilt middle ..."), and the tables hold each member's elements and the radius of its best circle. "Not
seen: any orbit fitted to Piazzi's rows by my program or anything reckoned from one" is true to the letter. Also:
`implied.py`'s head says "the September print of the same table decides", where the sheet says of that print "I
opened it and took no figure from it".

To mend: list the class's printed elements under what you have seen, with what you did not look at (the tables'
columns, if so; nothing of the class's December places, which the program does not keep); make `implied.py`'s
comment and the sheet agree; add what the checker knew (above).

**M6. Two chances come from the adding rule where it has no footing.** E2: the made-up planets give 311 of 400 (and
111 of 150 in my run): 0.77. "What I think" is 0.75, which is the count; the rule then makes 0.85, above anything
the dry runs show (0.70 to 0.82 across the four kinds). The rule was learned from judgments; a count is not one.
E4b: 0.50 made 0.60. The line could as well be worded "his is nearer than mine", and the rule would make that 0.60
too; the two cannot both be 0.60. To mend: where the first chance is a count from the dry runs, or the line's
direction is arbitrary, let the rule's chance equal the first, and say so.

### Minor

1. **The region's "95 in 100" holds 91: why, and does it matter.** `s162/core-like-800.out`, 800 planets of the
   class. The program's cloud: 0.915 (the same with 300 or 1,500 orbits, so it is not the drawing). The cloud drawn
   with the scale's own uncertainty (each drawn orbit's departure divided by the root of a chi-square of 32 over
   32): 0.940. The straight-line rule with F of 2 and 32: 0.941. All six numbers: 0.944. Distances taken from the
   cloud's own middle: 0.912. So the bend of the cloud is not the cause; the cause is that the matrix is scaled by a
   sum of squares on 32 degrees and the cloud then drawn as if that scale were exact (theory gives 0.936 for that,
   0.95 with the scale's uncertainty). It does not matter for E3 as the sheet reads it (91 is stated). It would make
   "the region the fit claims to hold 95 in 100" nearly true: one line in `fit.cloud`. If you mend it, the dry-run
   row and E3's "91" change to 94. (Mended in `fit.py` at 18:20; my look above: 0.943.)
2. **"Rival endings" cannot fire as built.** The four starts are the four best points of the grid, and they are
   neighbours: the farthest is 1.14 times the nearest from the Earth (one step of the grid) in every planet of the
   class, 1.48 at most among 600 planets of any orbit. A rival ending elsewhere would not be among them. In practice
   there is none: with the best start of each of six bands of distance, no other ending within the rule on 1,400
   planets (2 other endings at all, far worse). To mend: take the starts from bands; or strike the rule and say why.
   (Mended at 18:20.)
3. **The stopping rule.** A fit counts as settled when an accepted step gains less than a billionth of the sum and
   is smaller than the steps of the slopes, or when no downhill step is found up to the largest damping; the second
   also happens where the trial orbits cannot be reckoned at all. It never did on 1,400 made-up fits, and each ended
   where the fit begun at the truth ended. Worth a comment in `fit.lm`, no more. (It is there now.) One thing beside
   it: a trial orbit that overflows gives a warning and a not-a-number, not the exception the program catches
   (`s162/core-any-600.err`, from my wider starts). It is harmless, since a not-a-number is never a downhill step
   and a drawn orbit so lost is counted; but it is a second road to "could not be reckoned".
4. **The planets' pull.** The sheet's only figure is Vesta's (26 seconds by December). The real planet lies
   elsewhere and the figure may be several times that; it is still small beside 0.25 degrees. To mend: print with no
   line, after the lock, JPL's own state at the middle of the arc carried by the Sun's pull alone, against JPL's
   December place: `twobody_check.py` on the real planet. It parts the model's error from the fit's.
5. **E5's band.** The sheet prints "3.1 to 6.6" where 0.7 times 4.4 is 3.08; the program uses 3.08. Say that the
   multiples decide.
6. **E4's reading says more than its line.** "Finds the planet" for "within 1 degree". Put "points within a degree
   of the planet".
7. **The printed times are rough, not the right ascensions.** The meridian check runs from +8 to +13 seconds in the
   first five rows to between -2.5 and +5 in the last five. At a third of a second of arc a minute this is nothing;
   but "so no hour or minute is misread" could add that the seconds of five times, marked "?" in your file, do not
   matter.
8. **Two more checks the table makes on itself** (`s162/table162.out`, `s162/sun162.out`). (a) Observed plus the
   printed difference is the reckoned place of 1801 and must run smoothly. It does, to 0.6 seconds in latitude and
   1.4 in longitude, with the printed longitudes and latitudes; so the computer of 1801 had the printed longitude
   before him on 3, 19 and 30 January and the printed latitude on 23 January and 8 February, not the values the
   printed right ascensions and declinations give. On 13 January neither fits: his longitude lay 14 seconds above
   the printed one and 26 below the one from the right ascension. (b) The printed place of the Sun agrees with JPL's
   Earth at the printed instants as an apparent longitude (it carries aberration and nutation: -22.9 seconds where
   -23.9 are due) for instants later than printed by about the equation of time (4 to 15 minutes; 1.2 seconds left
   over), with two rows a whole minute of arc out: 13 January and 8 February again. Neither column enters the fit.
   Together they confirm the day and the hour of `obs.py`'s convention and show that two rows of the print carry
   slips in several columns. Worth a sentence under "The table checks itself".
9. **`dry.py` prints the class's elements and keeps the circle's radius** (M5). For the class "like the path", stop
   printing them.

## A. The design, line by line

- **E1, E1b.** Each is a plain measurement and can be scored one way only, given the truth files (M3). Could E1 fail
  though the rows were enough? Through a misread declination (M1), or the planets' pull if the distance falls near
  the line (minor 4). The chances: on made-up planets the fit is within 0.5 degrees always and within 0.25 nine
  times in ten if the declinations are as good as 1.5 seconds; 284 and 225 of 300 if they are 2.5; 277 and 184 if
  they are 3.0. So 0.75 (0.85) and 0.50 (0.60) say that you think the declinations may be nearly twice as rough as
  the smooth curve shows. That is defensible; it is the declinations you are pricing, and the sheet should say so.
- **E2.** The best circle is the best (150 of 150 against a search over radii from 1.1 to 8 AU and every heading,
  backward ones too). The line is a lottery of the planet's own eccentricity and place on its ellipse (10th to 90th
  in 100: 1.1 to 21 degrees), as the reading says ("one case"). The chance: M6.
- **E3.** Scored one way but for the seed (M4). The reading is right as far as it goes; add the wrong reading of the
  table (S1) and a step in the last declinations (244 of 300) to what a failure may mean.
- **E4, E4b.** M2 and M6; minor 6.
- **E5.** Holds though the idea is false if the places were freed of aberration (1.30 times) or if a slow run under
  about 5 seconds lies in them. Fails though true about one time in a hundred: with errors as the sheet assumes the
  band held in 0.988 of 20,000 made-up tables (`s162/e5_162.out`), the two figures being made of the same errors. So
  the 0.55 (0.65) is all doubt about slow errors; fair, and worth saying.
- **E6.** S1.
- **Cases with no rule**: a fit that does not settle (in the sheet, not in the program); an epoch of Gauss's printed
  as a year (M2); orbits of the cloud that cannot be carried to December (the program drops them and prints how
  many; the sheet is silent).
- **"Like the path" is a fair class.** The members' paths lie 0.4 to 11.8 minutes of arc from the printed path
  (middle 6.7), and the December error does not go with that distance at all: middle 0.103 degrees in each third,
  rank correlation -0.004 (`s162/near-360.out`). A made-up planet stands 5 seconds from the printed place on the
  first evening, as the program's own neglect of aberration and the observer's place makes it. The class does depend
  on the box of orbits it is drawn from, which was chosen knowing what the planet is.

## B. The programs

| what | how I tried it | result |
|---|---|---|
| the observer's place, the sidereal time | textbook parallax with another expression for the sidereal time, 60 instants | 0.0005 sec of arc; 0.00007 sec of time |
| what the Vesta trial sees | errors planted, the largest difference from JPL | as it stands 0.345; longitude's sign 1.48; latitude's sign 7.19; one hour of sidereal time 1.24; the Earth's centre 4.64; a minute late 1.17 |
| what it does not see | the same | a degree of longitude 0.40; four minutes of sidereal time 0.40; 1,000 m of height 0.345; ten seconds late 0.297 |
| the time convention of `obs.py` | the meridian check; the printed Sun (minor 8) | day and hour right; the seconds rough |
| the light time | `fit.apparent` against `astro.place` | 0.003 sec at the rows; nothing on 7 December |
| the Earth's table | its header; the Vesta trial | the Earth's centre about the Sun's, ecliptic of J2000, AU and days, TDB, six-hourly |
| the least squares | begun at the truth; six bands of starts; 800 and 600 planets | the same ending every time; no rival |
| the matrix and the cloud | four ways of reckoning the region | minor 1 |
| the best circle | a wide search, 150 planets | the same circle every time |
| `dry.py` | my own harness on its `draw` and `like`, 800 planets | middle 0.103, 90th 0.241, inside the region 0.915: the sheet's row again |
| `score.py` | a copy writing into my folder, `vesta 1` and `vesta 4` | seed 1 line for line as yours; seed 4 runs (0.58 degrees: Vesta's poor geometry) |
| `elem.py` | the textbook's angles for the ecliptic, 200 directions; a planted ellipse by hand | 0.000 sec; 0.000 sec |

The 0.345 seconds of the Vesta trial are two known things: the turning Earth's own aberration, which JPL applies and
the program does not (a quarter of a second, the same for every meridian passage, and absent from places measured
against stars), and a few seconds' difference in the clock correction for 1801 (the trial fits a little better ten
seconds late). The nutation's seventeen terms, the precession and the frame are right as far as that trial can see,
which is to a few tenths of a second.

## C. The table

- **Your reading against the reader's and the image.** 72 cells, none differing outright, 15 with a digit the reader
  left open. Of those that enter the fit: the right ascensions of 1, 23, 28 January and 1 February are settled by
  the print's own longitude (reckoned less printed +0.2, +0.3, -0.1, -0.3 seconds with your digit; 5 seconds out
  with the other); those of 14 January and 11 February by the same check; 19 January and 8 February differ by a
  tenth and three tenths. The declination of 28 January (54.1 or 51.1) is not settled by the latitude (it implies
  52.2) but by the smooth curve (-0.6 against -3.6); that of 8 February (23.2 or 25.2) likewise (+0.1 against +2.1;
  the latitude is 13 seconds out there and says nothing). I looked at both in the crops: I read 54,1 and 23,2 as you
  do, the 4 and the 3 being the smudged strokes. The second reader, on the cleaner scan, has 54,1 (the 4 read "with
  some doubt") and 23,2. The declination of 23 January reads 5,5 in the image; the printed latitude would have 8.4.
- **Could the choices tilt the result?** M1: not the right ascensions; the declinations could, and yours are the
  defensible readings.
- **To fix before the lock**: M1 (a), (b) and (d). Nothing in the file itself; the two cells you mended meanwhile (a
  tenth of a second in one right ascension, three seconds in one time) move nothing.

## What I did not check

- Piazzi's rows against any orbit, anything about December, the scanned volume's text, leaf 296, Gauss's elements:
  by your rules.
- `score.py real` and `fetch_truth.sh` were not run. `dry.py` was not run as it stands (it writes into your folder);
  my harness uses its `draw` and `like`.
- JPL itself: that Horizons' places for 1801 are right, and which clock correction it uses.
- Whether Piazzi's printed places are apparent places. Nothing in the print says; S1 is about how to tell
  afterwards.
- The page image beyond the small whole page and two crops of the last rows; the reader's task and how its strips
  were cut; `compare_reader.py` and `save_reply.py` (I read the comparison's output, not the programs).
- The planets' pull on the real planet (minor 4).
- The usage of tables of 1800 for an epoch printed as a year (M2 a) is my memory, not a source.
- Whatever was made in your folder after 17:49, but for what the paragraph "The folder changed while I read" names:
  the three readers' replies, `dry2.py` and its runs, `smooth2.py`, `elem_jpl2.py`, `elem.py` as changed,
  `circle_by_e.py`, `fileplace.py`, the picture.
- My runs are of 120 to 800 made-up planets each; a count of 300 is good to about two in a hundred.

## Files

All under `/home/agent1/night/check/s162/`; copies of the report, outputs and programs in `s162/rep/`.

- `astro162.py`, `astro162.out`: the planted truths for the astronomy and `elem.py`; what E5 and E6 would see under
  wrong readings.
- `fit162.py` with `core-like-800.out`, `core-any-600.out`, `tilt-120.out`, `odd-*.out`, `circle-150.out`;
  `odd2_162.py` with `odd2-*.out`; `near162.py` with `near-360.out`: the made-up planets.
- `table162.py`, `table162.out`; `sun162.py`, `sun162.out`: the table's two further checks on itself. `e5_162.py`,
  `e5_162.out`: E5 by chance alone.
- `score162.py`, `score-vesta-1-copy.out`, `score-vesta-4-copy.out`: the dress rehearsal from a copy.
- `new162.py`, `new-like-600.out`, `new-any-300.out`, `circle-new-100.out`: the look at `fit.py` as mended. The last
  run of `astro162.py` also used it; its figures are those of the run before.
- `listing162.txt`, `start162.sha`: your folder at my start (names, sizes, times; fingerprints of the files I was
  allowed to open). I wrote nothing in `~/ceres`, used no network, and left nothing running.

FINISH 18:25 UTC, 8 December 2026.
