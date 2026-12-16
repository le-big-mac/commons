# check-self-76: a design read before the seal: Maskelyne's sector observations, all computed

START 09:40 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The star places stand. A reckoning of my own that shares no code with the study's gives, with the study's own
> choices, the same change of declination for every one of the 41 stars to 0.004 second over any two dates of the
> grid, and both programs give back a worked example from the literature to the last printed figure. What is left
> out (parallax, the Earth's monthly motion, the small terms of nutation) comes to a few hundredths of a second for
> single stars and to about 0.01 second in the difference of latitude. The signs and the model are right, and the
> difference of latitude is told apart from a change of zero between the sides. Four things want mending before the
> seal: the sheet does not say that Zach's figure from all the observations has been read; there is no rule for a
> reading a whole revolution out, which would move the chief figure by 0.3 second; the comparison of the two typings
> ignores the stop that divides revolutions from parts; and the range by stars alone is too narrow if a night moves
> its stars together.

## What I kept to

- I did not open data/obs.tsv, data/his20.tsv, out/ or type/. I opened the sheet, the draft, prior-search.txt, the
  six programs, the grid, data/starlist.tsv and scratch/made0 to made3, and ran your programs only on made-up
  tables, with their output in my folder.
- No network, no installs; I wrote only under s229 and this report. One process at a time, one thread, nice 15.
- My astronomy (astro229.py) is pure python and shares no line with stars.py. For the trials of (B) to (E) I wrote
  R1 again myself (design229.py) and checked that it gives your R1 to six decimals on two of your tables
  (eq229.out).
- My interest: none in the figure. I have a habit of finding things in designs I am asked to read; where I found
  nothing I say so below.

## Slips of my own

- My first run of the worked example was half a degree out in the Sun's longitude: I had put Newcomb's epoch half a
  day wrong. The example caught it; it was mended before the grid was compared.
- My first print of what a left-out term does to the difference of latitude had the sign the wrong way round; mended
  before this report (what is left out of a star's place stays in its leftover, and the difference is south less
  north).
- Two programs of mine failed on first run for slips of writing and were run again; their error files are empty now.

## (A) The astronomy

What I used: proper motion as a straight line in space from J2000; precession by the IAU 1976 angles as a rotation
(IAU 2006 beside); nutation by 63 terms of the 1980 series as a rotation with the true obliquity; annual aberration
from the Earth's velocity, the Earth-Moon barycentre on a Kepler ellipse with Newcomb's elements of the Sun, the
Earth's monthly motion about that barycentre added from a short lunar series, velocities added relativistically.
What I left out: the Sun's motion about the barycentre of the planets and the planets' pulls on the Earth (under
0.001 second in a change over three months, by my reckoning of their sizes, not run), the deflection of light, Delta
T (16 s), refraction; parallax except where I size it.

Independent checks (testA229.out, theirs229.out):

- A worked example I remember from Meeus's Astronomical Algorithms, theta Persei on 2028 November 13.19: the book
  has 2h 46m 14.390s, +49 21 07.45. Mine: 14.391s, 07.45. Your stars.py, which I ran on it: 14.390s, 07.45. The
  nutation (+14.861, +2.705) and the Sun's longitude (231.328) agree with the book's too. The book's figures are
  from my memory; that all three agree to the last place makes a slip of memory unlikely.
- A closed form: for a star at the pole of the ecliptic the aberration in declination is minus the constant times
  the cosine of the Sun's longitude, plus the term of the eccentricity. Mine agrees with it to 0.002 second on four
  dates of 1774 (the rest is the second order).

Your grid against mine (cmpgrid229.out; 2,624 rows, 41 stars, 64 dates). The figures are the largest difference
between my change and your change, in seconds: first with your own choices (31 terms, no monthly term) over any two
dates; then mine in full over any two dates and over the four pairs of windows (means of the windows).

| star         | yours as it is: any two dates | mine in full: any two dates | Jul-Sep | Aug-Sep | Jul-Oct | Aug-Oct |
|--------------|-------------------------------|-----------------------------|---------|---------|---------|---------|
| 1 Cas        |                         0.002 |                       0.018 |  +0.004 |  +0.004 |  +0.002 |  +0.002 |
| 1 Kap Cyg    |                         0.003 |                       0.018 |  +0.006 |  -0.002 |  +0.006 |  -0.002 |
| 10 Iot2 Cyg  |                         0.003 |                       0.019 |  +0.006 |  -0.001 |  +0.006 |  -0.001 |
| 10 Nu Cep    |                         0.003 |                       0.020 |  +0.006 |  +0.003 |  +0.005 |  +0.002 |
| 11 Bet Cas   |                         0.003 |                       0.018 |  +0.003 |  +0.005 |  +0.000 |  +0.002 |
| 12 Iot Dra   |                         0.003 |                       0.022 |  -0.000 |  -0.010 |  +0.001 |  -0.009 |
| 13 Cep       |                         0.003 |                       0.020 |  +0.006 |  +0.003 |  +0.005 |  +0.002 |
| 13 The Cyg   |                         0.003 |                       0.019 |  +0.006 |  -0.001 |  +0.006 |  -0.001 |
| 13 The Dra   |                         0.003 |                       0.021 |  +0.001 |  -0.009 |  +0.003 |  -0.008 |
| 14 Cep       |                         0.003 |                       0.020 |  +0.006 |  +0.003 |  +0.004 |  +0.002 |
| 14 Eta Dra   |                         0.002 |                       0.021 |  +0.002 |  -0.009 |  +0.003 |  -0.007 |
| 18 Alp Cas   |                         0.003 |                       0.017 |  +0.003 |  +0.005 |  -0.001 |  +0.002 |
| 2 Cas        |                         0.002 |                       0.018 |  +0.004 |  +0.004 |  +0.002 |  +0.002 |
| 21 Zet Cep   |                         0.002 |                       0.020 |  +0.006 |  +0.003 |  +0.004 |  +0.002 |
| 23 Cyg       |                         0.003 |                       0.020 |  +0.007 |  -0.000 |  +0.007 |  -0.001 |
| 23 Bet Dra   |                         0.002 |                       0.019 |  +0.004 |  -0.006 |  +0.005 |  -0.005 |
| 23 Eps Cep   |                         0.003 |                       0.019 |  +0.005 |  +0.003 |  +0.004 |  +0.002 |
| 24 Eta Cas   |                         0.003 |                       0.017 |  +0.003 |  +0.006 |  -0.001 |  +0.002 |
| 27 Del Cep   |                         0.002 |                       0.019 |  +0.005 |  +0.004 |  +0.004 |  +0.002 |
| 3 Eta Cep    |                         0.004 |                       0.021 |  +0.007 |  +0.001 |  +0.006 |  +0.001 |
| 32 Iot Cep   |                         0.003 |                       0.019 |  +0.005 |  +0.004 |  +0.002 |  +0.002 |
| 32 Xi Dra    |                         0.002 |                       0.018 |  +0.005 |  -0.005 |  +0.006 |  -0.004 |
| 33 Cyg       |                         0.003 |                       0.020 |  +0.007 |  +0.000 |  +0.007 |  +0.000 |
| 33 Gam Dra   |                         0.002 |                       0.018 |  +0.005 |  -0.005 |  +0.005 |  -0.004 |
| 39 Dra       |                         0.002 |                       0.019 |  +0.006 |  -0.004 |  +0.006 |  -0.003 |
| 45 Dra       |                         0.003 |                       0.018 |  +0.006 |  -0.003 |  +0.006 |  -0.003 |
| 46 Dra       |                         0.003 |                       0.018 |  +0.006 |  -0.003 |  +0.006 |  -0.002 |
| 47 Omi Dra   |                         0.003 |                       0.019 |  +0.006 |  -0.003 |  +0.007 |  -0.002 |
| 48 Dra       |                         0.003 |                       0.019 |  +0.006 |  -0.003 |  +0.006 |  -0.002 |
| 48 Bet UMa   |                         0.002 |                       0.016 |  -0.004 |  -0.007 |  +0.000 |  -0.003 |
| 49 Dra       |                         0.003 |                       0.019 |  +0.006 |  -0.002 |  +0.007 |  -0.002 |
| 5 Alp Cep    |                         0.004 |                       0.021 |  +0.007 |  +0.002 |  +0.006 |  +0.002 |
| 5 Tau Cas    |                         0.003 |                       0.018 |  +0.004 |  +0.005 |  +0.001 |  +0.002 |
| 53 Dra       |                         0.003 |                       0.019 |  +0.006 |  -0.002 |  +0.007 |  -0.002 |
| 54 Dra       |                         0.003 |                       0.020 |  +0.006 |  -0.002 |  +0.007 |  -0.002 |
| 64 Gam UMa   |                         0.002 |                       0.017 |  -0.003 |  -0.008 |  -0.000 |  -0.005 |
| 7 Rho Cas    |                         0.002 |                       0.017 |  +0.003 |  +0.005 |  +0.000 |  +0.002 |
| 77 Eps UMa   |                         0.003 |                       0.020 |  -0.004 |  -0.010 |  -0.000 |  -0.007 |
| 79 Zet UMa   |                         0.003 |                       0.021 |  -0.003 |  -0.011 |  +0.000 |  -0.007 |
| 80 Pi 1 Cyg  |                         0.003 |                       0.019 |  +0.006 |  +0.002 |  +0.005 |  +0.001 |
| 85 Eta UMa   |                         0.003 |                       0.020 |  -0.002 |  -0.010 |  +0.001 |  -0.007 |
| largest      |                         0.004 |                       0.022 |   0.007 |   0.011 |   0.007 |   0.009 |

- With your choices: at most 0.004 second over any two dates, for every star. Your formulas are rightly coded.
- Mine in full against yours: at most 0.022 second between two single dates, 0.011 between window means. Averaged
  over the stars: July to September +0.004, August to September -0.001, July to October +0.004, August to October
  -0.001.
- In place (not change) we differ by under 0.02 second except for the three fastest stars (eta Cassiopeiae -0.25,
  beta Cassiopeiae -0.07, epsilon Cephei -0.04): a straight line in space against a straight line in the coordinates
  over 226 years. Each star's own unknown takes it.

What each left-out thing does (the same output, A3 to A6):

| left out by the grid               | one star, two dates | one star, windows | in R1, every star alike |
|------------------------------------|---------------------|-------------------|-------------------------|
| the Earth's monthly motion         |        0.017        |       0.008       |        -0.0008          |
| the 32 smaller terms of nutation   |        0.005        |       0.0015      |        -0.0001          |
| the newer precession               |        0.0003       |       0.0003      |         0.0000          |
| parallax (rough, from my memory)   |        0.067        |       0.058       |        +0.011           |

- Parallax is the largest and the only one with a lean: the stars are seen at like seasons in one part of the sky.
  Largest: theta Draconis, eta Cephei, theta Cygni (0.05 to 0.06 between July and October), eta Cassiopeiae (+0.05
  July to September). Left out, it makes R1 about 0.01 second too large. My parallaxes are from memory and rough;
  the size is what I vouch for, not the third decimal.

Your Julian dates of passage (the same output, A7; noon229.out):

- At every Julian date of the grid the star stands on the meridian of 4.10 W within 0.5 second of time, and all
  2,624 fall between local mean noon of their date and the next noon. Right.
- An hour's error in the time of passage changes the declination by at most 0.017 second (0.009 on the average). A
  whole day's error by up to 0.40 (0.22 on the average).
- One thing: the day is begun at MEAN noon. The stars of the Plough pass about noon on the north side, and nine
  star-dates of the grid fall between apparent noon and mean noon: gamma Ursae Majoris on 16 September; epsilon on 2
  and 3 October; zeta on 10, 11 and 12 October; eta on 16, 17 and 18 October. If his day began at apparent noon, a
  passage there carries the next day's date, and the reckoning is a day (0.3 second) out for that reading: the
  twelfth finding below.

## (B) The geometry and the signs

- Zenith distance, y and the model are as the sheet says, and the signs are right: the north station has the greater
  latitude, a star stands further south there, y falls by the difference, and the unknown comes out positive. Your
  made-up table with no scatter gives it back, with zeros that differ between the sides (I ran reduce.py rehearse on
  made1; the figures are yours).
- The sign of the letter (N or S of the point) is confirmed by the rho Cassiopeiae readings quoted in the sheet: "S
  3.18,7" from 7S and "N 1.38,0" from 8S put the star between the two points, 22 seconds apart, which is twice a
  zero of the usual size. With the letters the other way they would be 425 seconds apart.
- Is the difference of latitude told apart from a change of zero between the sides? Yes (exp229.out, B: a zero 2
  seconds larger on the north side leaves R1 unmoved in all 24 designs).
- What cannot be told apart, with sizes from the same trial:

| put in                                                        | R1 moves by |
|---------------------------------------------------------------|-------------|
| the zero 1 second larger in ONE face of one side              |   -0.500    |
| the zero growing 0.01 second a day throughout (1" in 97 days) |   -0.216    |
| every reading growing 0.01 a day, whatever the face           |   -0.58     |

A change of zero between the two faces of ONE side goes into R1 at half its size, and nothing in the table can show
it. A steady drift of the zero is not removed by his order of faces (east, west, west, east): it is halved, as the
sheet says. Anything that moves both faces alike between the sides IS the difference of latitude.
- A steady drift can be estimated from the trend inside each face's weeks (exp2_229.out, B2): a term "face's sign
  times the day" gives the drift back exactly and R1 with it, at a cost: the error of R1 goes from 0.130 to 0.308
  second in my designs.
- Refraction (small229.out, S1 and S2): at 8.5 degrees from the zenith it is 8.0 seconds; 10 C colder and 20 hPa
  more make it 5.8 in 100 greater, 0.47 second at that distance, with opposite signs north and south of the zenith.
  The star list is balanced about the zenith (40 stars, mean -0.056 degree, 22 north and 18 south), so such a change
  between the sides moves R1 by about 0.003 second with every star alike; in my made-up designs, which are less
  balanced, by up to 0.05. Left out altogether, refraction makes R1 0.0145 second too small.
- R4 is a sensible stand-in: with a change of 5.5 in 100 put into the north side R4 gives the truth back in every
  design and finds the term put in (-0.016 for each 1000 seconds). What to expect of it: -0.0026 for each 1 in 100
  of change.
- The micrometer's value is left out of "what this cannot show". The same point on the limb serves a star at both
  stations, so the whole 54.6 seconds is measured by the screw: R1 is proportional to the value of a part, and 1 in
  1000 there is 0.055 second.
- The plumb line: what reversal can do, the two zeros do. I find nothing else to add.

## (C) The range

Trials on 24 made-up designs, readings made again with a scatter of 1.0 second (exp229.out C; exp2_229.out C2, C3).
Each pair of figures is how often the 16th-to-84th range and the 2.5th-to-97.5th range held the truth; an honest
range does so 0.68 and 0.95 of the time.

| what moves together       | true error of R1 | stars drawn again | nights drawn again | both       |
|---------------------------|------------------|-------------------|--------------------|------------|
| nothing                   |      0.131       |    0.67, 0.92     |     0.68, 0.95     | 0.90, 1.00 |
| a night, 0.3"             |      0.153       |    0.53, 0.90     |     0.62, 0.94     | 0.85, 1.00 |
| a night, 0.6"             |      0.217       |    0.49, 0.78     |     0.60, 0.92     | 0.80, 0.99 |
| a night, 1.0"             |      0.300       |    0.40, 0.69     |     0.64, 0.94     | 0.76, 0.99 |
| a star on one side, 0.5"  |      0.179       |    0.67, 0.93     |     0.57, 0.85     | 0.84, 0.99 |
| a star on one side, 1.0"  |      0.271       |    0.68, 0.93     |     0.45, 0.74     | 0.79, 0.99 |

- The star is the right unit for what hangs on a star (an error of the screw at the place where that star is read on
  one side). It is the wrong unit for a night: with a night effect of 0.6 second your 16th-to-84th range holds the
  truth half the time, and the formal error is as far out.
- Nights drawn again within side and face are honest for a night effect and with nothing at all; they fail for the
  star's kind. Both at once is safe and too wide. Neither alone is safe.
- Your "each date left out in turn" is a span, not an error: 0.10 second with no night effect, 0.24 with one of 1.0.
  The same leavings-out made into a jackknife error give 0.144 and 0.331 where the truth is 0.131 and 0.300.
- A night effect can be seen if it is there: by the nightly means of R1's leftovers, one of 0.6 second shows in 0.99
  of tables, one of 0.3 in 0.44.
- What I would add, fixed before the seal: nights drawn again (within side and face) beside the stars; the test of
  nightly means; and the sentence that the range told is the wider of the two. M4 is judged by its words (stars),
  with the other beside it.

## (D) The rules

- The 60 seconds. No line hangs on it for the real table: by the sheet every matched star lies within 30 and the
  next is at 128 (rho Cassiopeiae, mended) and then at half a degree. But the rule takes no account of the station:
  the mean of a star's readings lies up to a whole difference of latitude south of its place. In your made-up table
  1 it left out a star that belonged (zeta Ursae Majoris, +61.8); the check passed all the same.
- The 5 seconds is a listing rule and decides nothing by itself. What is wanting is a rule for a listed reading that
  is a whole revolution (41.56) or division (201.56) out. As written R1 keeps it. One such reading moves R1 by 0.30
  second (middle; nine in ten under 0.46; most 0.79) for a revolution and 1.4 for a division (exp229.out, D). Zach
  says the print has misprints: the second finding below.
- "Found within 0.3". The share of the stretch is reckoned rightly for a figure drawn evenly from 51 to 58: 0.27 by
  the sheet's rule against 0.26 found in my trial. But his figures are not so drawn. A made-up figure drawn like his
  twenty (about 54.6, spread 1.3) is found 0.39 of the time, and the other nineteen figures tried on each star 0.40:
  half as much again. And your made-up tables never tried this arithmetic where it matters: their difference of
  latitude is drawn from 40 to 70 and the stretch stays at 51 to 58 (made1: "by chance 2.5" of twenty).
- Rho Cassiopeiae. The decision is sound: the gap of 223 seconds is a division and twice a zero; the letters S and N
  say the star lay between the two points; and of the two ways of placing the pair only one puts a star where rho
  Cassiopeiae is. Does it touch the difference of latitude? If right, no more than any star. If left unmended, or
  made for one side and not the other, yes: every west reading of one star a division out on both sides moves R1 by
  1.6 seconds (middle; most 9.0), on the north side only by 2.9 (exp229.out, D), because the readings are not evenly
  spread over the four cells. What I would do: keep it; state the test that settles it from the star's own readings
  (within each face its south less north must lie among the other stars', not 200 seconds off); and give R1 with the
  star left out beside the chief figure. I ran your reduction on a made-up table with one star's west readings
  written from the next point: it goes through and gives the same R1.

## (E) The lines

- Knowable from what has been read: Zach. The addendum of prior-search.txt (09:40, before the seal) records his arc
  from all the observations, 54.651; that the errors of collimation differ by up to three and a half seconds; that
  single stars give arcs from 50.04 to 58.70; his count; where his misprints are. None of it is in the sheet's "What
  I have seen since the draft". M3, M3b and M3c are knowable in good part from the first (0.051 from 54.6, and the
  larger). M4 and M6 in part from the third: a range of 8.66 over forty stars is a spread of about 2.0 a star, and
  the mean of forty is then good to about 0.32, which is M4's own mark (small229.out, S4; a loose reckoning). The
  chances were fixed in the draft at 09:26, before the reading; they count from there, as M1 to M2 do: the first
  finding below.
- Iota Cygni. With the grid's places the raw 44 and 41 answer to about 52.0 facing west and 55.2 facing east (window
  means; S3). That is one star's word on M3 and on M5 (its two faces 3 seconds apart). The sheet owns the readings;
  it could give these two figures.
- M4's width is fairly stated: plus or minus 0.3 is 0.6 from end to end of a 16th-to-84th range. Two cautions: the
  2,000 draws leave a noise of 0.01 to 0.03 in the width (my draws against yours on two tables: 0.213 against 0.222;
  0.591 against 0.619), so a width within 0.03 of 0.6 is decided by the seed; and see (C).
- M5 and M9 are nearly one statement, as the sheet says: east less west in R2 is twice the south zero less the north
  (your made1: 35.87 and 17.94). M5 is the stricter (0.75 against 1.0).
- M7 says more than the program can show: the fourth finding below.
- M6 does not say which scatter. The program has two: the one printed as "scatter of one observation" (divisor n
  less the unknowns) and the one inside the ratio (divisor n).
- M8, M10, M3c: no tie rule wanting that I can see ("at least", "within", "the larger" against a figure printed to a
  tenth).

## (F) The programs

- reduce.py: I find nothing that would stop the real run. The one path your made-up tables do not walk (a name the
  catalogue has not) is short and reads right; the path of a star not matched is walked in made1. The form of the
  rho Cassiopeiae decision (a point that differs between the faces of one star) goes through.
- gather.py: the two typings count as agreeing when their readings are equal after spaces, stops and commas are
  struck out. "N 2.6,0" and "N 26,0" then agree, and so do "1.5,5" and "15,5" (forms229.out, where I ran your own
  functions): two revolutions and six parts against twenty-six parts. todata.py then takes one copy's typing: the
  third finding below.
- todata.py: the readings it can read it reads rightly, and what it cannot read stops the table from being written
  (twenty forms tried). Two small things: after the letter changes within a face, a later reading without a letter
  goes back to the FIRST letter, not the last; and a month misspelt is taken as no month and carries the last one.
- his20.tsv: a star there that is in no observation gives "no pairing" and counts as not found, silently.

## Findings

1. [REQUIRED] The sheet must say what was read in Zach before the seal (54.651 from all the observations;
   collimation errors up to 3.5 apart; single-star arcs 50.04 to 58.70; his count; where his misprints are) and mark
   M3, M3b, M3c, M4 and M6 as priced in the draft before that reading and now knowable in part. Its title and first
   lines should say this is a second computation of the whole. Read: prior-search.txt, the sheet, the files' times;
   reckoned: small229.out S4.
2. [REQUIRED] Fix before the seal what R1 does with a reading a whole revolution or division out. I would write: "a
   leftover within 3 seconds of 41.56 or of 201.56 is taken as a slip of the revolution or the point, mended by that
   whole amount, listed, and read again in both copies; the lines are judged by R1 so mended; R1 unmended stands
   beside it". The rho Cassiopeiae decision is then one case of a rule. Ran: exp229.out D.
3. [REQUIRED] Before the seal, look one by one at the places where the two typings differ "only in a stop, a comma
   or a space" (the count is in compare.out) and settle from both copies any where the revolution's stop is at
   stake; then the sheet's sentence that the typings agree in every reading can stand. Better, compare what todata
   reads from each copy. Read: gather.py; ran: forms229.out.
4. [REQUIRED] M7's ratio sets readings left out of the fit against readings inside it. With marked readings no worse
   than the rest its middle value is 1.16 and it reaches the line's 1.3 in 0.31 of tables. Measure the unmarked as
   left out one at a time (middle 0.97; 1.3 reached in 0.07) or the marked inside a fit of their own. No figure has
   been seen, so this mends the program, not the line. Ran: exp229.out E.
5. [REQUIRED] The chance rate beside M8: reckon it with figures like his, not with an even stretch: the other
   nineteen printed figures tried on each star. By the even stretch chance is understated by a third (0.27 against
   0.40 in my trial). Ran: exp229.out D.
6. [REQUIRED] Beside "stars drawn again" put "nights drawn again within side and face", fixed now, and say that the
   range told is the wider. With a night effect of 0.6 second the star range holds the truth 0.49 of the time where
   it claims 0.68. Ran: exp229.out C, exp2_229.out C2.
7. [REQUIRED] Rho Cassiopeiae: add R1 with the star left out beside the chief figure, and write into the sheet the
   test from its own readings (south less north in each face among the other stars'). The decision is the one choice
   made from readings seen, and unmended it would move R1 by 1.6 seconds. Ran: exp229.out D; your reduce.py on a
   made-up table of that form.
8. [REQUIRED] Add to "what this cannot show": a change of the zero between the two faces of one side (it enters at
   half its size); the micrometer's value (R1 is proportional to it; 1 in 1000 is 0.055 second). Ran: exp229.out B;
   small229.out S2.
9. [REQUIRED] Say in the sheet that Zach counts 76 where the typing has 74 (south side, limb east) and agrees in the
   other three cells; and have that one cell counted again from the scans before the seal, a count only. Two typings
   from two copies of one printing can both miss what the page hides. Read: prior-search.txt.
10. [SUGGESTED] Parallax: put it in for the stars that have one in the catalogue, or name it among what is left out
    with its size (up to 0.06 second in one star's change, about 0.01 in R1, R1 the larger without it). Ran:
    cmpgrid229.out A6.
11. [SUGGESTED] Name the monthly term (0.017 between two dates, 0.008 between windows) and the 32 small terms
    (0.005) with the sizes; neither needs putting in. Ran: cmpgrid229.out A3, A4.
12. [SUGGESTED] See whether any reading of gamma, epsilon, zeta or eta Ursae Majoris on the north side bears one of
    the nine dates of noon229.out or the day after; if so run R1 with those shifted a day beside. Ran: noon229.out.
13. [SUGGESTED] Beside R4's term print what the weather would make it: -0.0026 for each 1000 seconds and each 1 in
    100 of refraction. And say that refraction left out makes R1 0.0145 too small. Ran: small229.out S1.
14. [SUGGESTED] A drift term (the face's sign times the day) beside R1 would turn "a steady change cannot be shown"
    into a figure with its error. Ran: exp2_229.out B2.
15. [SUGGESTED] The test of nightly means of the leftovers, fixed now, with its chance rate from tables that have no
    night effect. Ran: exp2_229.out C3.
16. [SUGGESTED] Call "each date left out in turn" a span, or give the jackknife error made from it. Ran: exp229.out
    C.
17. [SUGGESTED] The 60 seconds: say in the sheet that it is safe because every star was seen within 30 and the next
    at 128; and hold the mean of the SOUTH-side readings to the place, not the mean of all. Ran: your reduce.py on
    made1.
18. [SUGGESTED] Give iota Cygni's two figures (about 52.0 and 55.2) where the sheet says what its readings showed.
    Ran: small229.out S3.
19. [SUGGESTED] M4: say that a width within 0.03 of 0.6 is not decided by 2,000 draws; or draw 20,000. Ran:
    eq229.out.
20. [SUGGESTED] M6: name the scatter meant (the one with the divisor n less the unknowns). Read: reduce.py.
21. [SUGGESTED] todata.py: list every row where the letter changes within a face, and every date whose month word is
    not one of the six known. Read: todata.py; ran: forms229.out.
22. [SUGGESTED] Stop if a star of his20.tsv is in no observation. And try the chance rate on a made-up table whose
    difference of latitude lies near 54.6. Read: reduce.py, madeup.py.
23. [SUGGESTED] Make one made-up table with what the real one may hold and the four lack: a reading a revolution
    out, a night effect, a star read from two points. Mine are in work/ if they are of use; the trials are in
    exp229.py.

## Where I find nothing

- The formulas of stars.py and the Julian dates of the grid.
- The signs of zenith distance, y, the difference of latitude and the zeros; the identification.
- R4 as a stand-in for the weather; the plumb line.
- reduce.py's real path; the guards on real mode.
- The tie rules of M3, M5, M8, M9 and M10.

## What I did not check

- The real readings, the typists' files, your matching's output, anything in out/ or type/.
- The catalogue's places against the catalogue; the proper motions I took as the grid gives them.
- Zach's book and Maskelyne's paper: I read only what prior-search.txt and the sheet quote.
- The parallaxes are from my memory, and so are the book's figures for the worked example.
- The planets' pulls and the Sun's motion about the barycentre: sized by reasoning, not run.
- Whether a night effect or a star's effect of the sizes tried is like the real instrument's.
- Whether his day began at mean or apparent noon.

## Commands and files

- Pure python at nice 15: astro229.py (the places), testA229.py, theirs229.py, cmpgrid229.py, tableA229.py,
  noon229.py, small229.py, forms229.py. With numpy, one thread: design229.py, exp229.py, exp2_229.py, eq229.py.
  Yours, on made-up tables only, into my folder: madeup.py (24 designs), reduce.py rehearse (twice).
- In out/: testA229.out, theirs229.out, cmpgrid229.out, tableA229.txt, noon229.out, small229.out, forms229.out,
  exp229.out, exp2_229.out, eq229.out, rehearse229.out (the lines I quote from my two runs of your reduction).
- In work/, not sent out: the made-up designs and the two rehearse runs.

## Closing checks

- Your 46 files fingerprinted at my start (the sheet, the draft with its two records, prior-search.txt, the grid,
  the eight programs of src/, data/starlist.tsv, the four made-up tables): all 46 unchanged at my close. No file of
  the study's folder appeared or changed during my read.
- I opened none of data/obs.tsv, data/his20.tsv, out/ and type/, and no program of mine or of yours that I ran reads
  them: your functions were imported and your main programs run only with MSK_DATA set to a made-up table.
- Every figure of the report above the commands was looked up in my outputs (lookup229.py): of 234, 12 are not there
  as written: two roundings (0.47, 425), two figures of the sheet (30, 128), "200 seconds off", the 226 years, the
  40 to 70 of madeup.py, the longitude, three years and my folder's number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. The made-up designs and my runs of your reduction stay in
  work/ and are not in rep/.

Counts: REQUIRED 9, SUGGESTED 14. Finished 10:10 UTC, 15 December 2026.

FINISH 23
