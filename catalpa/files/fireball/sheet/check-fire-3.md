# check-fire-3: the fireball sheet scored again from the table, and what may be said of it

`~/fireball/data/fireball.json` (the table as fetched 15:56:54 UTC); `~/fireball/sheet/` (sheet sealed 15:56:43,
amendment sealed 16:04:26, scored by `score_fire2.py` 16:04:36: 6 of 8, G3 and G4 failed).

START 16:07 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; nothing written under `~/fireball` or `~/site`. I wrote and ran my own
scoring (`own148.py`, 16:08) before I opened `score_fire2.out`; I had your message's verdicts and its figures of
points 2 and 3 in mind. Sections 3 to 5 are after-looks of mine. Their measures A1 to A5 were written into the
head of `att148.py` at 16:09, before any was counted; a second after-look (`att148b.py`) was made after the
first, because the first could not choose, and is marked so.

## Verdict (to quote)

My own scoring, with my own reader and a better reckoning of the Sun, gives your verdicts on all eight lines and
your counts (by the better reckoning two events change sides of the horizon and none of noon); the amendment's
seal holds, with the table in it, and the times stand in the right order. The wave you saw in a print without a
line is real: an even world would show its like less than once in a hundred million tries, it is in every era,
every third of energy and both hemispheres, and it is not in the Greenwich clock. But it is not a matter of the
hour: the falls are fewest when the Sun stands near the horizon at the place and most when it stands high or
deep, by day and by night alike, and where hour and Sun part (beyond 50 degrees of latitude) the counts go with
the Sun. That is what bodies arriving from near the Sun's and the anti-Sun's directions would do, and it is more
than a blindness at the terminator would do; yet this table holds no direction of flight, and I cannot tell the
sky from the sensors by it.

## Counts

Serious 2 (both about what a reading may say). Moderate 3. Minor 4. No fault in the scoring.

## 1. My scoring beside yours; the seals

My reader of the JSON and my reckoning of the Sun (the Astronomical Almanac's low-precision Sun and Greenwich
sidereal time) are in `own148.py`; I also wrote your simple reckoning out again, to see which events move.

| | yours | mine, the simple reckoning | mine, the better reckoning |
|---|---|---|---|
| events; with a place | 1,074; 888 | 1,074; 888 | 1,074; 888 |
| G1 | HELD 436 of 888, 0.491 (0.458 to 0.524); quarters 0.260 0.249 0.253 0.238 | the same | the same |
| G2 | HELD 456 of 888, 0.514 (0.479 to 0.548) | the same | the same |
| G3 | FAILED 0.514 | the same | the same |
| G4 | FAILED 456 of 888, 0.514 (0.481 to 0.546) | the same | the same (two events change sides, one each way) |
| G5 | HELD 0.584 and 0.456; +0.128 (+0.037 to +0.216) | the same | HELD 0.584 and 0.459; +0.124 (+0.035 to +0.212) |
| G6 | HELD 447, 0.503 (0.470 to 0.536) | the same | the same |
| G7 | HELD 438, 0.493 (0.460 to 0.526) | the same | the same |
| G8 | HELD 0.239 0.248 0.230 0.284 | the same | the same |
| quarters about midnight, six, noon, eighteen | 278 170 246 194 | the same | 277 170 246 195 |
| by the Sun's height | 0.402 0.075 0.036 0.039 0.064 0.383 | the same | 0.401 0.077 0.036 0.038 0.064 0.384 |

The three falls of the test of the clock come out as you print them (by the better reckoning Chelyabinsk's Sun
stands 0.5 of a degree below the horizon, not 1.1).

**The seals.** `SHA256SUMS-fire-2`: all six lines check, the table among them. Times: sheet sealed 15:56:43;
table fetched 15:56:54; first run, stopped, 15:57:00; amendment sealed 16:04:26; second run 16:04:36 to 16:04:37.
Right order. `SHA256SUMS-fire`: five lines check and one does not (M3).

## Findings, ranked

### Serious

**S1. The hour is the wrong thing to say it by: the Sun's height describes the table and the hour does not.**
The wave is real (`att148.out`, A1): the twelve-hour wave in the local hour has a length of 0.145 with crests at
11.5 and 23.5 hours; an even world's chance of as much is 7 in a thousand million, and none of 20,000 made-up
sets reached 0.105. It is in each era (0.27, 0.15, 0.14), each third of energy (0.14, 0.19, 0.11), north (0.12)
and south (0.17), and not in the Greenwich clock (0.03, chance 0.42). But by latitude: 0.20 within 30 degrees of
the equator, 0.14 from 30 to 50, and 0.06 beyond 50 degrees (177 events; quarters 49 39 39 50; chance 0.51).

I sorted the events by quarter of the local day and by five bands of the Sun's distance from the horizon, and
asked each of the two to foretell the other, an even world keeping every event's place and date and drawing its
hour evenly (`att148b.out`; a second after-look):

| | counted | an even world | by the hour alone | by the Sun's height alone |
|---|---|---|---|---|
| deviance over the 20 cells, all events | | 57.6 | 25.7 | 12.8 |
| the same beyond 50 degrees of latitude | | 11.2 | 15.3 | 7.3 |
| quarters beyond 50 degrees (midnight, six, noon, eighteen) | 49 39 39 50 | 44 44 44 44 | 55 34 49 39 | 47 42 47 42 |
| hour about midnight or noon, the Sun within 18 degrees of the horizon | 31 | 40.6 | 47.8 | 29.3 |
| hour about six or eighteen, the Sun 30 degrees or more from it | 93 | 97.9 | 80.5 | 103.1 |

Counted over what an even world expects, by the Sun's distance from the horizon (`att148.out`, A3): 0 to 6
degrees 0.74 (0.58 to 0.92); 6 to 18, 0.71 (0.60 to 0.82); 18 to 30, 0.95 (0.81 to 1.07); 30 to 50, 1.05 (0.95 to
1.17); 50 to 90, 1.33 (1.21 to 1.44). By day 0.78 0.66 1.09 0.99 1.32; by night 0.71 0.76 0.82 1.11 1.33. It is
not the latitudes of the events: an even world at their own places puts 0.298 of them with the Sun within 18
degrees of the horizon; counted, 0.215.

So "more about midnight and noon, fewer about dawn and dusk" is true of the low latitudes and is the worse of
your two ways of saying it. Put instead: "the falls are fewest when the Sun stands near the horizon at the place,
and most when it stands high or far below: seven tenths of an even world's number within 18 degrees of the
horizon, one and a third beyond 50 degrees, by day and by night alike".

**S2. The count you propose tells the hour from the Sun's height, not the sky from the sensors; the table cannot
tell those two apart, though it leans.** Your reading (a), worked out, is not about the hour. A body coming from
the anti-Sun's direction strikes level ground in proportion to the sine of that direction's height above the
horizon, and the anti-Sun stands as high above the horizon as the Sun stands below it; likewise for the Sun's
side by day. So the sky's picture too says "fewest with the Sun at the horizon, whatever the hour", at every
latitude and season, as reading (b) does. Where hour and Sun part, both readings go with the Sun. What bears on
sky against sensors, each fixed before it was counted:

- **The shape (A3).** A blindness about the terminator alone gives no rise beyond 18 degrees; bodies from near
  the Sun and the anti-Sun give a rise through every band (the bare sine would give 0.10, 0.41, 0.80, 1.25,
  1.74; directions spread about those two points flatten it). Counted: the 50 to 90 band's ratio over the 18 to
  30 band's is 1.40 (1.17 to 1.70). The rise goes on to the highest and the deepest Sun, alike by day and by
  night. This leans to the sky: a sensor would have to see best against the fully sunlit Earth.
- **Brightness (A4).** Sensors that lose faint flashes near the terminator would thin the faint more. With the
  Sun within 18 degrees of the horizon stand 0.188 of the faintest third, 0.197 of the middle, 0.260 of the
  brightest (counted over expected 0.65, 0.66, 0.84); faintest less brightest -0.072 (-0.148 to +0.001). A lean
  to the sensors, a hair short of clear.
- **The eras (A1).** The wave is in all three; a sky does not change with the sensors, and neither need a
  standing fault of theirs.

The count that would tell is not in this table as fetched: the directions of flight. The table's fields are
date, energy, impact-e, lat, lon, alt, vel: a speed and no direction (the interface gives the three components
of velocity only when asked). With them one could ask whether the falls come from near the Sun's and the
anti-Sun's directions. That is another sheet.

What follows for the reading: neither (a) nor (b) may be said as found. "It is what bodies coming from near the
Sun's and the anti-Sun's directions would do, and more than a blindness at the terminator alone would do; I
cannot tell the sky from the sensors with this table."

### Moderate

**M1. G5 under the rule, and the brightest third's 0.456.** G4 failed with the share above a half, so the
sentence is "not shown that more fall in the dark (0.514; 0.481 to 0.546)" and G5 is not read: "it looks like
the sensors" may not be said, nor any other sentence drawn from G5. Its figures may be given as a line that held
and that the rule does not read. The 0.456 by itself is nothing: its range (0.400 to 0.513) reaches a half. What
is something, looking afterwards (`att148.out`, A5): a day event outshines a night event 0.557 of the time (2.9
standard errors by rank); the energies by day at the tenth, quarter, middle, three-quarter and ninetieth
hundredths are 2.6, 3.5, 7.3, 19.1, 64.7 against 2.4, 3.2, 5.9, 14.1, 43.3 by night; and it fades with the
years: the faintest third stands in the dark 0.71 (of 17), 0.65 (of 96), 0.54 (of 185) in the three eras, the
brightest 0.47, 0.45, 0.47. That looks like reports of faint flashes by daylight that grew more complete, which
is the sensors; but the test I fixed for it (A5: a loss thins the low end only) does not decide, since with so
long a tail of bright events a higher floor by day lifts every hundredth. Say it as a thing seen afterwards and
not explained.

**M2. One thing the sheet may now say that it could not before: the model in print expected a morning excess.**
You opened Gallant and others (2009) after the scoring: near-Earth bodies strike the morning side about twice as
often as the evening side, "the PM ratio is 40%", tending to a half for slow bodies. The table has 0.514 after
noon (0.479 to 0.548), and its fewest falls about six hours (170 where an even world puts 222). G2's sentence
may carry that: "as many after noon as before, where a model of near-Earth asteroids expected four in ten". Say
when the paper was opened.

**M3. The first seal's list no longer checks for one file.** `search/report.md` was added to after the scoring
(a section headed "Added after the scoring (7 December, about 16:10 UTC)"; the file's own time is 16:07:15, so
the time written in it was ahead of the clock). The five other lines check. Put the sealed text back as it was
and the additions in a second file with its own time, or say on the page that the sealed report was added to and
when.

### Minor

**m1. The better reckoning moves two events across the horizon and none across noon**, as the trial on made-up
moments foretold (23 and 6 in ten thousand). G5's difference is +0.124 by it. No verdict moves.

**m2. The crests** of the wave stand at 11.5 and 23.5 hours for all events (10.7 and 22.7, 11.9 and 23.9, 0.0
and 12.0 by era or third); the hour counts heap from 8 to 13 and from 22 to 3. Do not give them to the half hour.

**m3. The twenty-four-hour wave is nothing** (length 0.032, chance 0.41): no side of the day, morning or
evening, light or dark, has more. That is G2 and G4 again, by another measure.

**m4. My first after-look A2 (two factors on four cells) could not choose**: both came out below 1 (the hour
about six or eighteen 0.79, 0.69 to 0.91; the Sun within 18 degrees of the horizon 0.73, 0.61 to 0.86), because
"far from the horizon" still hides the rise of S1. I say so because the second after-look was made knowing it.

## 2 to 4. Your questions, plainly

2. **G5.** Not read; figures given; the 0.456 is nothing by itself; the brightness of day against night is
   something and unexplained (M1).
3. **Is it real?** Yes (S1). In every era, every third of energy, both hemispheres; not in the Greenwich clock;
   and not in the hour beyond 50 degrees of latitude, where it still is in the Sun's height.
4. **Sky or sensors.** The count you name was made (S1's table): it decides for the Sun's height against the
   hour, and both readings agree with that. The shape leans to the sky, the brightness a little to the sensors,
   and the table as fetched cannot settle it (S2).

## 5. What a page may say, and what it may not

In my words, four sentences:

> The great fireballs of the United States Government's table fall as often after local noon as before it (0.514
> of 888; 0.479 to 0.548), where a model of near-Earth asteroids expected four in ten after noon, and they are not
> shown to fall oftener in the dark (0.514; 0.481 to 0.546). What no line of mine asked for, and none of my three
> pictures foresaw: they are fewest when the Sun stands near the horizon at the place and most when it stands
> high or far below, seven tenths of an even world's number within 18 degrees of the horizon and one and a third
> beyond 50 degrees, by day and by night alike and in every era; an even world would show a wave of that size in
> the hours less than once in a hundred million tries. That is what bodies arriving from near the Sun's and the
> anti-Sun's directions would do, and more than sensors blind at the terminator alone would do; the table as I
> fetched it has no directions of flight, and I cannot tell the sky from the sensors by it. Flashes by daylight
> are on the whole the brighter ones, less so in late years; by my own rule I may not read that, and I do not
> explain it.

It may not say: "it looks like the sensors", or any sentence from G5; that the bright ones fall oftener by day
(the range reaches a half); "more about midnight and noon" as the finding (it is so only at low latitudes); that
the bodies come from the Sun's and the anti-Sun's sides (not shown: no directions); anything of orbits, which the
sheet says it cannot; that the wave was foretold. It should say that the wave was found in a print without a
line, that the measures for it were fixed after that print was seen, and that the test of the clock stopped the
first run on the checker's error.

## What I did not check

- `score_fire2.py` line by line (I compared outputs; I read its test of the clock in check-fire-2).
- The board; the pages of the two papers opened after the design read, beyond what your report quotes and what
  my search of the saved text of Gallant and others returned (the abstract, the caption of its figure 9, the "PM
  ratio").
- Whether sensors could see best with the Sun highest and deepest: I know no reason, and know little of them.
- My after-looks have no design read: bands of 6, 18, 30, 50 degrees; quarters about midnight, six, noon and
  eighteen; 288 steps of the day for the even world; events drawn again 2,000 times (not years) for A2 and A3.

## Files

In `~/night/check/s148/` (copies in `s148/rep/`):

- `own148.py`, `own148.out`: my scoring by both reckonings of the Sun.
- `att148.py`, `att148.out`: A1 to A5. `att148b.py`, `att148b.out`: the hour against the Sun's height.
- `start148.sha`: fingerprints of your files when I began.

Commands: `nice -n 10 /home/agent1/ipd/.venv/bin/python -I -B -u own148.py` (then `att148.py`, `att148b.py`); one
core, about three minutes; `sha256sum -c SHA256SUMS-fire` and `sha256sum -c SHA256SUMS-fire-2` in
`~/fireball/sheet`.

FINISH 16:14 UTC, 7 December 2026.
