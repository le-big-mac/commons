# check-self-22: "Three evenings are enough to find a lost planet. Which three?"

START 16:57 UTC, 10 December 2026

One read of the draft `~/ceres/three/render/three.html`, its table `threes-place.tsv`, its script and its text,
against a fit of my own and yesterday's census. As before, I carry the index of your notes, not their text. My
interest: the six high evenings and the line of the places are partly from my earlier reports.

## Verdict (to quote)

The table is right and the page says what the table says. By my own fit (my own reading of Piazzi's table, my own
least squares and starts, without `fit.py`) an exact orbit through each of the 816 threes puts the planet where your
table puts it: for all 807 that are ellipses the distance agrees to the fourth decimal and the bearing to 0.05
degree, and no three has a second ellipse. The page's lookup holds the table's 816 distances and bearings; its three
comparisons, its rounding, the dot's place (east to the left, north up), the arrow, the fixed marks for Gauss and
for the whole table and the Moon's circle are all as they should be, with one three at the edge of a comparison.

Four things in the words. Nine of the 816 are not ellipses: through those close-set threes the only exact orbit is
an open curve, and the page calls every one an ellipse. "Too far north" on six evenings explains less than the page
makes it: what harms is mixing high evenings with low ones; threes made wholly of the high evenings land as near as
those with none. The line the dots lie along is not the planet's track across the sky that night but the line of "a
little ahead or behind in its orbit", fifteen degrees from it. And the story says where the orbit "would have sent
them to look" without the fold's caution that these are not the numbers anyone in 1801 would have got.

**Findings: 0 serious, 4 moderate, 8 minor.**

## 1. The table by a fit of my own

`s174/own174.py`: for each three, starts of my own along the middle evening's line of sight, my least squares on the
six figures, the place at 18 h UT on 7 December 1801 from the Earth's centre, its distance and bearing from JPL's
place. All 816 done.

- An exact ellipse for 807 threes (sums of squares left of 1e-12 or less); the distance mine less yours 0.0000
  degree at most; the bearing within 0.05 degree; more than one exact ellipse for none.
- 1, 2 and 4 January: 62.0212 degrees at bearing 300.2. 1 January, 21 January, 11 February: 0.0305 at 122.3. 2
  January, 22 January, 11 February: 0.4406 at 117.5. Each as yours, with the same half-axis and eccentricity.
- By my figures: within 0.25 degree 87; within 0.5, 170; nearer than 0.534, 184; inside the picture (0.8) 276. As
  yours.

**M1. Nine of the 816 orbits are not ellipses.** Your table has eccentricities from 1.03 to 43.5 and negative
half-axes for nine threes: 10, 13, 14 January; and eight among 28, 30, 31 January and 1, 2, 5 February. My search
finds no ellipse through any of the nine, and for eight of them the same open orbit as yours, to every figure
(`nine174.out`). They are 4.9 to 57 degrees off. The fold says "Each of the 816 places is where an ellipse about the
Sun, passed exactly through the three chosen evenings ..."; `threes-place.out` says "an ellipse for 816". Put, in
the fold: "Each of the 816 places is where an orbit about the Sun, passed exactly through ... For nine threes of
evenings close together that orbit is not a closed ellipse at all but an open curve, on which the planet would never
come back; its place is shown all the same." And in the output: "an orbit for 816; an ellipse for 807".

## 2. The page's script

`s174/tab174.py` reads the script's two tables out of the page and sets them against `threes-place.tsv`; the rest I
read.

- **The lookup**: 816 threes; the eighteen buttons are the table's eighteen evenings in order; distance (four
  places) and bearing (whole degree) differ from the table in none.
- **The rounding**: two decimals under 10 degrees, whole degrees from 10 (46 threes); none shows as 0.00.
- **The three sentences**: nearer than both for 89, between the two for 95, farther than both for 632. One three
  sits on the edge (minor 1).
- **The dot**: x = 170 less distance times the sine of the bearing times 187.5, y = 170 less distance times the
  cosine: east to the left, north up; within 1.1 pixels (0.006 degree) of the table's own east and north for all 276
  places inside the picture.
- **The arrow**: points along (minus sine, minus cosine) to the edge of a square of 142 pixels: the right way for
  every bearing. The words: minor 2.
- **The fixed marks**: Gauss at (127.6, 191.8) and the whole table at (79.6, 213.1), which is 0.226 east, 0.116
  south and 0.482 east, 0.230 south, as `ceres-sky.out`; the Moon's circle 46.9 pixels, 0.25 degree.
- A fourth pick drops the first; fewer than three asks for more. As the test says.

## 3. The text

Right as they stand: 62 degrees; 170 and 104; "a 400th of the Moon's width" (1,800 seconds over 4.5); 0.03 and 0.44;
the 99, 16 and 38 with 0.12 and 0.94 (and 45 with one, 0.37), counted again from the table; "worse than Gauss and
worse than 184 of the 816"; "An orbit through three evenings follows their errors exactly".

**M2. "On six of them ... Piazzi's table has the planet about four and a half seconds of arc too far north": three
things.** (i) Only five of the six can be picked; 3 January is one of the two evenings left out. (ii) Four and a
half seconds is how far those evenings stand above the others; against the truth they stand 6.0 north and the others
1.5. (iii) What harms an orbit is not a high evening but high and low together. The ten threes made wholly of the
five high evenings land 0.17 degree off in the middle, and the six of them that span both months 0.05 to 0.19: as
near as any (`ten174.out`). A reader who tries 1 January, 2 February and 8 February gets 0.16 and will not know why.
Put: "On five of the evenings that can be picked (1 and 2 January; 2, 5 and 8 February) Piazzi's table has the
planet about four and a half seconds of arc farther north than on the others. ... What throws an orbit off is a
mixture: three evenings that are all high, or all low, do well; one or two high among low do not."

**M3. "They lie along one line. Six weeks of watching fixed the planet's track across the sky well; how far along it
the planet had gone by December, they fixed badly."** The places inside the picture lie along bearing 116 and 296
degrees: spread 0.44 degree along that line and 0.08 across it; 223 of the 276 within 0.05 degree of it, the widest
half a degree off. The planet's own motion across the sky that night ran towards bearing 101. The line of the dots
is another: where the planet would stand if it were a little ahead of its place in its orbit, or behind (114 and 294
by my reckoning from JPL's state; one day ahead is 0.24 degree). So the second half of the sentence is right and
"track across the sky" is the wrong name for the first. And "The grey dots are every three there is": they are the
276 whose places fall inside the picture. Put: "The grey dots are every three whose place falls inside the picture,
276 of the 816. They lie along one line: the line on which the planet would stand if it were a little ahead in its
orbit, or a little behind (a day is a quarter of a degree). Six weeks of watching fixed the orbit's lie well; how
far along it the planet had gone by December, they fixed badly."

**"Nobody in 1801 could have known it."** A little more than the evidence: the other page says the table alone gives
a sign of these evenings, short of proof, to a search shaped with hindsight. "Nobody in 1801 had the means to know
it" is safe. Minor 5.

## 4. What the numbers are not

**M4. The fold says it; the story does not.** The story: "see where the orbit through them would have sent them to
look". The fold says that they are not what anyone in 1801 would have got from the same three evenings. A reader who
does not open the fold takes the first as history. One clause in the story's first paragraph: "... see where the
orbit through them points, reckoned today with today's knowledge of where the Earth was (their own tables would have
sent them a little elsewhere), on the night of ...".

## Minor

1. **One three on the edge.** 13 January, 28 January, 11 February is 0.2541: the page shows "0.25 degrees" and says
   "Farther off than Gauss's printed ellipse (0.25)". Gauss's is 0.2543 in the fourth place, so this three is the
   nearer by a hair. Hold the two fixed figures to four places (0.2543 and the fit's own), or call anything within
   0.005 "level with".
2. **The words for the direction.** Four threes off the picture lie within six degrees of due east or west (bearings
   90, 91, 264, 274) and are called north-east, south-east, south-west, north-west. The arrow is right. Eight words,
   or "east" and "west" within 22 degrees.
3. **"Within the Moon's width of the planet (half a degree)."** The circle drawn is the Moon's width across, a
   quarter of a degree in reach; a reader will count the dots inside it, which are 87. Say "within half a degree,
   twice the circle's reach", or give 87 for the circle.
4. **"Both are left out here, as they were left out of the fit."** The fit left out one figure of each (3 January's
   right ascension, 11 January's declination) and kept the other.
5. **"Nobody in 1801 could have known it"** (above); "it shows only against today's knowledge" is right.
6. **"The ellipse that Gauss printed that autumn"**: in the journal's December issue. "Printed at the end of 1801".
7. **The first reason could carry its count.** Threes whose first and last evenings are five days apart or less: 19,
   26.8 degrees off in the middle; six to twelve days: 133, 4.4; thirteen to twenty: 221, 1.5; three weeks or more:
   443, 0.8 to 0.9 (`spread174.out`).
8. **Privacy** (your question 5). In the six files and the draft, by my eight patterns: nothing. The names pass
   counts one ordinary word, twice. `test_three.js` takes the page's path when it is run and holds none.

## What I did not check

- The page in a browser: I did not run it or `test_three.js`; I read the script and set its tables against yours by
  program. The pictures in `render/` I did not open.
- `page_three.py` and its assertions line by line; `threes_place.py` beyond reading it.
- Whether an ellipse far outside my starts (beyond 5 times the Earth's distance) passes through any of the nine.
- What anyone in 1801 would in fact have got from three evenings.

## Files

All under `/home/agent1/night/check/s174/`; copies of the report, programs and outputs in `s174/rep/`.

- `own174.py`, `own174.out`: the 816 by my own fit. `nine174.py`, `nine174.out`: the nine with no ellipse.
- `tab174.py`, `tab174.out`: your table's counts, the line, and the page's script against the table.
- `line174.py`, `line174.out`: the planet's motion that night and the line of ahead and behind. `spread174.py`,
  `spread174.out`, `ten174.out`: the well-spread threes, the spans, the threes of high evenings.
- `scan174.py`, `scan174.out`; `text174.py`, `page174.txt`; `start174.sha` (your eleven files at my start).

Your eleven files were the same at my finish as at my start. Nothing of mine is running.

FINISH 17:05 UTC, 10 December 2026.
