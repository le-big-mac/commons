# check-fire-4: design read of the second fireball sheet (the directions of flight), before its seal

`~/fireball/dir/expectations-dir.md`, `score_dir.py`, `dry20.out`.

START 16:19 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; no velocity fetched (none is on disk); nothing written under
`~/fireball` or `~/site`. Everything I ran used made-up falls or worked cases. The three files had the same
fingerprints when I began and when I ended (sheet e7ac6ad474d59dd6, program 670082ab557d23b4). The first sheet's
two seals check again, six lines each.

## Verdict (to quote)

The program does what the sheet says, and its geometry is right: the radiant, the local east, north and up, the
Sun's azimuth and its sign, and H3's "pull" all agree with cases I worked another way. The lines do tell the two
readings apart on one side: nothing that goes by the Sun's height at the place, nor zenith attraction, nor the
cosine law, nor the Earth's own motion can make them hold (in 120 made-up sets of such worlds, "all three" never
held and one line held alone once). On the other side they do not: a sky that makes only part of the dearth
fails them or holds them in part, so "none holds" must not hand the dearth to the sensors. One serious thing
and five moderate ones to mend before the seal; the test of the frame on Chelyabinsk is sound and rests on
nothing remembered.

## Counts

Serious 1. Moderate 5. Minor 6.

## Findings, ranked

### Serious

**S1. "None holds ... the dearth at the horizon is then left with the sensors" is surer than the lines.**
The lines are strong against nothing and weak against a moderate sky. I freed two numbers in your own maker of
world S (the share of bodies sent from near the Sun or the anti-Sun, and their scatter) and added wrong
velocities; 20 sets of 330 each through your `score()` (`power149.out`):

| made-up sky | all three held | two | one | none |
|---|---|---|---|---|
| your world S (seven in ten asked) | 20 | 0 | 0 | 0 |
| half asked | 18 | 2 | 0 | 0 |
| a third asked | 2 | 10 | 6 | 2 |
| a fifth asked | 0 | 2 | 5 | 13 |
| half asked, scattered twice as widely | 2 | 11 | 4 | 3 |
| half asked; half the velocities wrong in direction by some 35 degrees | 13 | 6 | 1 | 0 |
| a third, twice as widely, half the velocities wrong | 3 | 3 | 3 | 11 |

And the Earth's own motion works against the lines: where bodies come from all sides alike about the Sun, the
share from the Sun's half by day is 0.41 and from the opposite half by night 0.39 (`worlds149.out`, world V), so
a real sky with some of that in it starts below a half.

Put instead, for the last reading rule:

> **None holds**: "not shown that the falls come from the Sun's side by day and from the side opposite by
> night". That does not hand the dearth to the sensors: by the dry runs these lines fail, or hold only in part,
> when about a fifth of the falls come from near the Sun or the anti-Sun (all three held in 2 sets of 20), and
> the Earth's own motion works against them. I give the shares with their ranges and say what lean they still
> allow.

### Moderate

**M1. The sheet can say how much of the dearth is the sky's, and should seal how.** Your world S, measured
(`depth149.out`): of the falls it keeps, 0.50 come from near the Sun or the anti-Sun (not seven in ten: the
horizon and the cosine law turn many of those away); it makes 0.75 of an even world's number with the Sun within
18 degrees of the horizon and 1.30 beyond 50 degrees, which is the table's 0.72 and 1.33; and its share from the
Sun's half by day or the opposite half by night is 0.695. Weaker skies:

| share asked, scatter | kept from near the Sun | dearth within 18 degrees | beyond 50 degrees | share from the Sun's half (day) or the opposite (night) |
|---|---|---|---|---|
| 0.35, 0.45 | 0.19 | 0.89 | 1.14 | 0.573 |
| 0.5, 0.45 | 0.31 | 0.83 | 1.22 | 0.623 |
| 0.7, 0.45 (world S) | 0.50 | 0.75 | 1.30 | 0.695 |
| 0.85, 0.7 | 0.70 | 0.72 | 1.33 | 0.720 |
| 0.85, 0.45 | 0.72 | 0.63 | 1.45 | 0.790 |

Put instead, added to the reading, and a print of that pooled share with its range added to the program:

> **The size.** The share of falls from the Sun's half of the compass by day or the opposite half by night, all
> together, is set beside the made-up skies: about 0.70 goes with a dearth as deep as the table's; 0.62 with one
> of 0.83; 0.57 with one of 0.89. If all three lines hold and that share's range reaches 0.70: "enough to make
> the whole dearth". If they hold and its high end is below 0.70: "the sky makes a part of it". Wrong
> velocities pull the share toward a half, so the sky's part may be more than the share says.

and in "Dry run", for world S: "half of the falls it keeps come from within some 35 degrees of the Sun or the
anti-Sun (seven in ten are sent)".

**M2. H0 is not the control it is said to be.** Its half of the compass, "a quarter turn" on from the Sun's
azimuth, points toward the apex of the Earth's way for places north of the equator and away from it for places
south (mean cosine +0.55 and -0.55; all together +0.003; `geom149.out`, part 5). So it is blind to the one
thing that does put more radiants on one flank of the Sun, the Earth's own motion: it held in 30 sets of 30
where bodies come from all sides alike about the Sun (0.754 north, 0.256 south, 0.507 together) and in 30 of 30
where every body comes from the apex (`worlds149.out`, V and A). And "neither reading puts more on one flank"
is not so of the sky in print: Gallant and others have twice as many on the morning side.

Put instead: keep H0 as a test that nothing is askew between east and west, and say so; and print, with no line,
the share of radiants within 90 degrees of the apex of the Earth's way (the Sun's direction crossed with the
ecliptic's pole, turned into the Earth's frame as in `worlds149.py`), with what it means: about a half goes with
the first sheet's 0.514 after noon; the model in print expects well over a half.

**M3. "NOT seen: any velocity of any fall in the table; how many falls have one" is not so.** The first sheet's
table has a column of speeds, and you have seen the whole of it. By my count for report 3 (`s148/own148.out`,
first lines), 363 of the 888 falls with a place have a speed. Put instead: "Seen: the speed of each fall that
has one (the first table's column), and that 363 of the 888 falls with a place have one (the checker's count).
NOT seen: any direction."

**M4. Two cases have no reading, and the partial readings should carry what chance does.** No rule for H3
holding alone, nor for a line NOT FED. One line holding alone is what an even sky gives now and then: in your
world I, H1 held once and H3 once in 20 sets (whether in the same set the tallies do not say); in my worlds, one
line once in 120 sets.

Put instead:

> - **H3 holds alone**: "a lean toward the Sun by day and from it by night on the whole, in neither half of the
>   day by itself"; said with all three figures, and not called the sky's reading.
> - **A line NOT FED**: told as not asked, with the counts.
> - Of any one line holding alone I say that an even sky does as much about once in twenty sets.

**M5. What else could make the lines, and what the sheet should say of it.** Tried and cleared (`worlds149.out`,
30 sets of 330 each through your `score()`):

| world with nothing of the sky's reading in it | share from the Sun's half by day | opposite half by night | pull | H1, H2, H3 held | all three |
|---|---|---|---|---|---|
| W: all sides alike about the Earth; attraction; the cosine law | 0.494 | 0.508 | +0.001 | 0, 1, 0 | 0 |
| V: all sides alike about the Sun; the Earth moves and attracts | 0.407 | 0.392 | -0.081 | 0, 0, 0 | 0 |
| VT: world V, sensors losing three in ten with the Sun near the horizon | 0.370 | 0.396 | -0.083 | 0, 0, 0 | 0 |
| A: bodies at rest in space (all from the apex) | 0.099 | 0.092 | -0.225 | 0, 0, 0 | 0 |

The lines stand on azimuths and on the part of the nearness that the two heights do not give, so nothing that
goes only by the Sun's height or the radiant's height at the place can make them. What could: an error in the
makers' velocities that points toward or away from the Sun, or a choice of which falls get a velocity that goes
with the body's direction against the Sun's. I know no reason for either. The one outside check on the
velocities is on your shelf and should be quoted on the sheet: Brown and others (2016) compared four falls with
measurements from the ground; "two (Kosice and Chelyabinsk) also have radiants within ~2 degrees of the
independent ground-estimates", one differs by "almost 30 degree" and one by "more than 45 degrees" (the last
being the least sure on the ground). Errors of that size in half the falls still leave the lines standing
(S1's table: 13 sets of 20).

### Minor

**m1. "A quarter turn east of the Sun's azimuth"** is the Sun's azimuth plus 90 degrees, which is west of a Sun
that stands in the south. Put "a quarter turn on from the Sun's azimuth, reckoned north through east".

**m2. NOT FED.** The sheet asks 60 falls for H1 and H2 and 120 for H0 and H3; the program makes all four NOT FED
below 120 together. With 363 speeds in the first table it will not matter; make them agree.

**m3. Chelyabinsk as the test of the frame.** Nothing in the windows rests on memory that I can find: the height
is from the quoted "18-degree angle"; the azimuth from the quoted "to the left of the rising Sun" and "from the
southeast", the Sun's own azimuth (111.9 degrees) being reckoned, not remembered; "within 40 degrees" from the
quoted "close to the Sun". The shelf's sentence (M5) says the table's radiant for this fall agrees with the
ground to about 2 degrees: cite it beside the windows. My own trial does rest on memory and I mark it so: from
the table's three components as I remember them (12.8, -13.3, -2.4 km/s) your function gives a radiant 15.9
degrees up at azimuth 99.9, 20.7 degrees from the Sun; inside all three windows. The same velocity not turned
about gives -15.9; with y reversed -26.5; with x and y changed over -2.4 (`geom149.out`, part 3). One fall with
the test that 0.85 of the radiants stand above the horizon is enough for the sign and the frame; with half the
velocities wrong by 35 degrees the least share above the horizon in 20 sets was 0.92. Do not add a second fall
from anybody's memory. "No amendment" is the right rule here.

**m4. The Sun's azimuth** by `sun_local` is within 1.45 degrees of the better formula on 20,000 made-up moments
(95 in a hundred within 0.86), with the right sign: north for Sydney at midsummer noon, east and west for Quito
at an equinox's sunrise and sunset.

**m5. The chances.** None looks wrong to me by 0.2. H1, H2 and H3 at 0.75 are right only if the sky makes about
the whole dearth (then the share is near 0.70 and all three hold in 20 sets of 20); if it makes half of it they
mostly hold in part. I would have said nearer 0.6 each. H0 can hardly fail (M2).

**m6. The dry run** has no world with the Earth's own motion in it; mine (V, W, A, VT in `worlds149.py`) may be
copied.

## The six questions, in order

1. **Does the program do what the sheet says?** Yes: the two tests of the frame before any line; H0 to H3 as
   written; seeds 20261218 and 20261219; but m2. The geometry (`geom149.out`): the radiant against my own
   reckoning by two turnings (six worked cases; 20,000 made-up ones agree to a million-millionth of a degree);
   the Sun's azimuth (m4); the azimuth difference and its fold by night; the pull is the cosine of the angle
   between radiant and Sun, or anti-Sun, less the product of the sines of the two heights, to the last figure.
2. **Chelyabinsk.** The windows are right by what I know of that fall, and the source is enough with the shelf's
   sentence beside it (m3). One fall is enough with the other test. "No amendment" is right.
3. **Do the lines tell the readings apart?** Against nothing, yes (M5): sensors that go by the Sun's height
   cannot make any of them hold, nor can zenith attraction, the cosine law or the apex. Against a moderate sky,
   no (S1).
4. **What else.** M5.
5. **The reading rules.** Two cases uncovered (M4); one reading surer than its lines (S1). How often a "yes" is
   printed on nothing: in your worlds I and T, "all three" 0 of 40; H1 held once and H3 once, in world I; in my
   four worlds, "all three" 0 of 120, "shown in part" 0, one line alone 1 (H2, in world W).
6. **The chances.** None wrong by 0.2 (m5).

## What I did not check

- Any velocity of the table: none is on disk. Whether Chelyabinsk has one there I know only by memory.
- The interface's description of the frame: I took the sheet's words for it (they agree with what I remember).
- The Wikipedia article and the paper it cites: no network; I read the sheet's quotations.
- My made-up skies are of my making: speeds, the attraction formula, 30 or 20 sets, 100 draws of the years.
- `dry20.out` beyond its tallies and first set.

## Files

In `~/night/check/s149/` (copies in `s149/rep/`):

- `geom149.py`, `geom149.out`: the geometry worked another way; Chelyabinsk; H0's flank.
- `worlds149.py`, `worlds149.out`: worlds V, W, A, VT through your `score()`.
- `power149.py`, `power149.out`: weaker skies and wrong velocities. `depth149.py`, `depth149.out`: how deep a
  dearth each made-up sky makes.
- `start149.sha`: the three files' fingerprints.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B geom149.py` (and `depth149.py`); `nice -n 10
/home/agent1/ipd/.venv/bin/python -I -B -u worlds149.py` (and `power149.py`). One core, about two minutes.

FINISH 16:27 UTC, 7 December 2026.
