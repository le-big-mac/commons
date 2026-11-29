# Design review of the eclipse sheet, before sealing

Started 06:27:01 UTC, 29 November 2026; finished 07:02:39 UTC (both from `date -u`).

**Read:** `~/eclipse/expectations-eclipse.md` (the draft; sha256 begins `91fc07439f6969b8`, the same when I finished),
`~/eclipse/README.md` (it changed at 06:28 and I read it again), every program in `~/eclipse/src/` (and
`geom_check.py`, which appeared while I worked, with its output), `inhand.out`, `score_madeup.out`,
`madeup_trial.out` (complete at 06:29), the first-version outputs for their lines only, `meta/circumstances.csv` and
`.out`, `meta/probe_2026-08.txt`, `own12.out`, `terms/README.md`, and section 3 of `lit/scout-eclipse.md`.

**The blind.** I opened no row of 12 August 2026. The eight files in hand were read only by a reader of my own
(`s43/rd43.py`) that drops every line holding that date, in either time column, before the line is split. I did
not open `lit/scout-eclipse-values.md`. No network. My own earlier twilight programs read these eight files whole,
that evening among the others, and printed monthly middles only; I never printed a row of that day.

**What I ran of yours:** `ecl.fit_shift` and `ecl.darkest`, imported from `src/ecl.py` (which loads `geom.py` and
`~/night/src/sky.py`), on made-up rows of my own. Nothing else: not `score.py`, `madeup.py`, `inhand.py` or
`fetch.py`. Everything else is mine, in `~/night/check/s43/`: `geo43.py` (geometry), `sens43.py` (what moves it),
`d2_43.py` (D2 before any data), `rd43.py`, `inh43.py`, `inh43b.py` (the eight files, ordinary days), `fit43.py`,
`fit43b.py` (made-up trials of the fit). Nothing of yours edited. Nothing of mine left running.

**Counts:** 0 serious, 9 moderate, 14 minor.

---

## 1. Geometry (your first question)

I reckoned it again from the three JPL files without importing `geom.py`: positions only, through a spline;
precession by the IAU 2006 angles and nutation by the 2000B series; the Earth's turn by the Earth rotation angle,
once with sidereal time and once with no equinox at all; an older four-rotation route as a guard on my memory. My
three routes agree with each other to 0.01 s and 0.01 arcsecond (`s43/geo43.out`, top).

| | mine less yours, 63 units |
|---|---|
| the maximum | −0.50 to +0.49 s (yours are whole seconds) |
| second and third contact, 22 units | −0.93 to −0.06 s and 0.00 to +0.96 s (you count whole seconds inside) |
| length of totality | −0.9 to +0.7 s |
| the Sun's altitude | within 0.01 degree |
| the edge figure at the Madrid units | the same to 0.1 arcsecond |
| light left | within 1.5 per cent; 2 to 3.5 per cent at six places with 0.2 per cent or less; 9 per cent at stars7 (0.011 per cent) |

- **Is the middle of totality right to a second or two?** Yes. Two things outside both our programs could move it
  by about a second: the Moon's uneven edge, and the offset of the Moon's figure from its centre of mass. Neither
  is computed here.
- An anchor that does not come from either program: the axis passes nearest the Earth's centre at 17:47:05.7 TT
  with gamma 0.8977 (`s43/sens43.out`, last line). That is the published figure as I hold it from memory
  (17:47:06, 0.8977). Your own new check against Horizons' topocentric places (`geom_check.out`: separations
  within 0.01 arcsecond) is stronger than mine and I have nothing against it.
- **UT1 = UTC:** safe. A whole 0.9 s moves the middle of totality by 0.05 to 0.07 s.
- **TT = UTC + 69.184 s:** right, and it matters second for second (one second more moves the middle by 0.94 s).
  This machine's leap-second table, good to 28 June 2027, has none after 1 January 2017.
- **The edge to a kilometre?** The reductions, yes. The edge itself, no. At Madrid the edge figure changes by 0.22
  arcsecond a kilometre across the path and by 0.52 for a kilometre of height. The smaller Moon that is usual for
  totality (k = 0.272281) is 0.81 arcsecond, which is 3.7 km of edge; the Sun at 696,000 km is another 1.9 km. So
  the limit is known to 5 or 6 km before the Moon's valleys are counted. By your reckoning stars33 stands 1.1 km
  inside, stars1 and stars51 about 3 km inside, stars85 1.3 km outside, stars810 5.2 km outside. Leaving the three
  out of every line is right; stars85, stars810 and stars7 are in no line either, which is also right.
- **The Moon's radius.** Your k gives totalities 2.7 to 8.6 s longer than the smaller one, and 4.1 to 13.9 s
  longer than the smaller Moon with the larger Sun. See minor 1 for the two units whose class hangs on it.

---

## 2. Moderate findings

**M1. B3 is B1 moved by half a sending period. It is not a test of the searcher's reading.**

- In a made-up trial of my own (`s43/fit43.out`), your fit with rows read as instants lands exactly half a period
  later than with rows read as means: +30.0 s for 60-second rows and +15.0 s for 30-second rows. That holds
  whether I made the rows as means or as single last samples.
- So if the rows are means, B1 gives about the delay and B3 about the delay plus half a period, and both hold. If
  they were last samples, B1 gives about −29 s and B3 about +1 s, and both fail. The case the sheet plans for,
  "If B3 fails while B1 holds", can arise only for 30-second units with B1 between −10 and −3 s. The shift alone
  cannot tell a mean that ends at the stamp from a single sample stamped half a period late.
- What the line is meant to test is also already in hand: see M8.
- **Do instead.** A line on the two columns themselves. Where a unit averages its magnitudes apart from its
  frequencies, the rows next to the darkest must have a magnitude column above the magnitude from the frequency.
  In my trial the largest such difference among the darkest row and the two either side of it is +0.27 for
  60-second means, +0.11 for 30-second means, and 0.00 for last samples. A line could read: "at half or more of
  the places inside, the darkest row or one of the two either side of it has its magnitude column 0.05 or more
  above the magnitude from its frequency." It is silent for a unit that reckons its magnitude from the mean
  frequency (the newer firmware in the searcher's notes), and the sheet should say so. Printing the rms of the
  two fits side by side would be a second, weaker test.

**M2. The made-up trial puts the delay in twice, so "a few seconds late" is the trial's own doing.**

- `src/madeup.py` line 36 takes the light at `t - delay`, and line 47 stamps the row `delay` seconds after the
  period ends. The row therefore lags the computed light by twice the delay, and "found less put in" is the delay
  again: 0 to 5 s, middle 2.5, plus half a second from how the seconds are counted. Your trial has +2.7 to +4.2
  at the middle in its first eight rows (no cloud and mild cloud).
- With the delay put in once, your fit comes out +0.2 to +0.7 s late at the middle, with or without mild cloud
  (`s43/fit43.out`, column "as means less delay").
- The sheet's sentence "the shift with the drift fitted comes out a few seconds late of the delay put in ... that
  is the method's floor" and B1's reason "the made-up trial says the fit then lands a few seconds late" both rest
  on this. **Do instead:** mend the generator, run the trial again, and say what it then gives (I expect under a
  second).

**M3. By the sheet's own figure for the day sky, the 60-second units have too few rows for the fit.**

- The sheet reckons the day sky "at about magnitude 5". `src/madeup.py` makes it 5.9 with the Sun 7 degrees up.
  The two differ by a magnitude, and the trial was run with the fainter.
- With the day sky at 6.0 a 60-second unit has about 14 valid rows within eight minutes of the maximum. At 5.0 it
  has 7 (6 where totality is short), and at 4.5 it has 5. The fit asks for 8. In my trials at 5.0 it gave a shift
  for 0 to 4 afternoons of 20, and at 4.5 for none (`s43/fit43.out`, `s43/fit43b.out`).
- So B1, B2 and B3 would be void, or would rest on the 30-second units alone. Of the eight units in hand, five
  send every 60 s.
- With the least set at 5 rows, 2 on either side, 119 of 120 made-up afternoons give a shift, and it is as good:
  within 2 s of the delay in every one (`s43/fit43b.out`).
- **Do instead:** set the least at 5 rows and 2 on either side; make the sheet and the made-up law agree on the
  day sky, or say which you believe; and give each line's odds in three parts (held, failed, void), as the haze
  sheet did.

**M4. A2 is one region counted ten times.**

- Of A2's 17 places, 10 stand in one box of a degree (38 to 39 north, 7.3 to 6.2 west), with 2.5 to 3.2 per cent
  of the light left, the Sun 8.0 to 8.75 degrees up, and one day's weather between them. If that region's sky
  came into range the line holds (10 of 17); if not it fails. Joined within 100 km, the 17 places are 5.
- The same cluster is 6 of D1's 24 places and 10 of D2's 36.
- "Units at one listed position are one place" also misses units a few kilometres apart. Joined within 10 km the
  inside places are 14, not 15 (stars84 with stars1134), A2's are 12, D1's 20, D2's 28.
- **Do instead:** join units within 10 km into one place, and for A2 count groups within 100 km (or say in the
  line that ten of the seventeen are one region and give the count with and without it).

**M5. D2 can hardly fail for the reason it names.**

- Before any data, from the geometry alone (`s43/d2_43.py`): if every place followed the light left one for one,
  the slope across the 36 places is 1.07 with no floor, 0.87 with a floor at 13.5, 0.71 at 12.5 and 0.61 at 12.0.
  The whole of that lies inside the mark of 0.6 to 1.2.
- A sky that went as the light left to the power 0.7 would give 0.73, and hold.
- So the line tests where the floor lies, which C1 already does, and not whether the sky follows the Sun.
- The Sun's height is not the trouble you feared: across the places it is tied to the light left only weakly
  (correlation −0.30), and it moves the slope by +0.04 to +0.09.
- **Do instead:** take the slope inside each place, over that unit's own valid rows as the light changes, with the
  drift fitted, and give the middle over places with a mark such as 0.85 to 1.15. That takes out each unit's
  scale and most of the Sun's height. If the slope across places is kept, use only places with 0.3 per cent or
  more (28 places; 0.82 to 1.03 for floors from 12.5 up), a narrower mark, and the middle of the pairwise slopes
  in place of least squares, since one odd row can tilt a straight-line fit (minor 5).

**M6. Two of the 63 are four-channel units, and the reader takes fixed columns.**

- By the probe's own model column, stars701 (inside, one of the four at 41.0 north) and stars703 (outside,
  sharing a position with stars246) are four-channel models. As I remember that file layout, it has three
  columns for each channel before the sequence number; I could not check it here. `ecl.read` would then take a
  second channel's frequency for the sequence number, and most likely drop the unit as "not alive" without
  saying why.
- **Do instead:** say in the sheet that the two are left out (neither costs a place), or read them by the
  header's own list of fields and name the channel. Have the program stop on any file whose header does not say
  one channel and eight fields.

**M7. A unit whose own zero point differs from the file's could have no valid row at all.**

- The rule sets the magnitude column (what the unit sent) against the frequency through the zero point in the
  file. In the eight in hand the two agree at night to 0.000 to 0.007 (`s43/inh43.out`). If at one of the other
  55 they differed by more than 0.10 one way, every row would fail, and its place would fail A1, which can
  spare one place of fifteen.
- **Do instead:** take each unit's middle difference over its night rows of the ordinary days, subtract it before
  the 0.10 test, and print it.
- For the rest, the rule is sound. A clean row in a fast-changing sky has its magnitude column at or above the
  other, so it passes. One sample out of range in sixty puts it 0.14 to 0.16 below, so it fails, in both styles
  of unit. I found no way for a spoiled row to pass with more than a hundredth of a magnitude of harm.

**M8. The sheet's account of what has been seen leaves out three things.**

- The ordinary evenings in hand already show that rows are means. All eight units have rows partly out of range
  at dusk whose magnitude column is a fraction (0.01 to 0.89) of the next clean reading (`s43/inh43.out`); a
  single sample could not give that. The README's "wild values of 0.1 to 5.0" are the same thing. That bears on
  B3 and on its odds, and the sheet does not say so.
- The probe wrote down each file's size and model. Sizes say which units hold little: stars833 is a header and
  nothing else (2.9 thousand bytes), stars1048 has 125 thousand against a usual 1,600 (it is an inside unit at a
  97-second place), stars489 and stars553 under 450. "Requests for existence only" is true of what was asked,
  not of what came back.
- The sheet says the eight were read "with every row of 12 August skipped as the file was read". By the README
  the first two runs read those rows into memory and dropped them before computing. Say it as the README does.
- Does anything seen give an answer away? Not for A, C or D. For B3, partly, as above.

**M9. The sheet has no list of what the page may not say, and "What I will say" has gaps.** Wording is in
section 4.

---

## 3. Minor findings

1. **Two units' classes hang on the Moon's radius.** stars749 has 91.4 s; with the smaller Moon 88.3, with the
   larger Sun as well 86.7. stars660 has 38.1; then 29.5 and 24.2, under the sheet's own 30 seconds. **Do
   instead:** set the long group at 85 s or more: every unit of it has that by all three reckonings, and no unit
   lies between 71 and 86. Say what is done with stars660, and write the two radii into the sheet. No figure in
   any line hangs on k otherwise.
2. **The air overhead is shadowed later than the ground.** A point 10 km above an inside place has its middle of
   totality 3.2 to 3.6 s after the place's own (0.32 to 0.36 s a kilometre; `s43/sens43.out`). A meter looking
   straight up reads light scattered some kilometres up, so a few seconds of lateness are the sky's and not the
   network's. It fits inside B1's mark. Say it in B1's reasons.
3. **C2 has a third thing in it, and it does not go one way.** At stars88 and stars660 a point 5 km overhead is
   never in the shadow; above the Vitoria pair and stars536 the shadow is gone by 15 km. Over Valencia it grows
   with height (67 s on the ground, 83 s at 10 km). Five of the six short places are therefore brighter for a
   reason that is neither the averaging nor the ground's place in the shadow, and the sixth is the other way.
   Chance alone gives the line 50 per cent on six places. **May stay as a line** if the sheet says all that; the
   fitted floor of the two groups, printed beside it, would take the averaging out.
4. **The ten lines are about five tests.** B1 and B3 are one number; B2 is its spread; B4 follows from A1 unless
   the stamps are a quarter of a minute out; C1, C2 and D1 all lean on the middle of the long group. Say so, as
   the storm-tide sheet did for its first two lines.
5. **Valid rows in broad daylight happen on ordinary days.** stars7 read 8.6 to 10.9 for 76 rows on 8 August with
   the Sun 22 to 9 degrees up, and to 11.5 on 20 August; stars225 has 21 rows at the limit with the Sun 31 degrees
   up; stars76 has two runs (`s43/inh43b.out`). Each is a smooth run, so it is storm cloud or something on the
   meter. A2 has its control. The darkest row of C1, D1 and D2 has none. **Do instead:** flag any unit with valid
   Sun-up rows at that clock time on an ordinary day (the program already prints them) and say beforehand whether
   a flagged unit counts.
6. **D1 loses its brightest places.** A darkest row near the unit's limit gets no depth, because the evening
   curve has no brighter valid row to bracket it. Print how many places drop out this way.
7. **The sending period is taken over the month.** It is steady at six units; the day's middle is 30, 41 or 43.5
   at stars33 and 30 or 37 at stars52. Print the period of 10 to 14 August beside the month's and say which rules.
8. **The alive rule.** stars33's sequence number falls 1,728 times in the month, so it is never "alive"; four of
   the other seven restart one to four times a month. A unit that restarted that morning is dropped though it
   recorded the afternoon. That costs units, not truth; say it. A unit thinned to one row in six cannot answer
   A1; leave such a unit out by rule now.
9. **A1's odds.** On ordinary nights a stretch of 100 s has no row stamped in it for 0.3 to 3.1 per cent of
   starting instants, unit by unit (`s43/inh43.out`), and gaps of five minutes or more seldom fall at the same
   time at two units (10 of 103). Chance loss will not sink the line; the unknown habits of 55 unseen units
   could. 85 per cent is fair, perhaps a little high.
10. **A2 counts rows, so a 30-second unit needs 90 s in range and a 60-second unit 180.** Count seconds in range.
11. **The search's end.** A best shift at −150 or +150 s is counted as a shift. Treat it as no fit.
12. **Positions.** In the eight in hand the header's position is the list's. Say now what is done if a header
    differs (I would leave the unit out). A kilometre of height is 2.3 km of edge, so the heights matter only at
    the edge units.
13. **The sky-temperature column** is in every row and tells cloud. If it is to be used to explain a failure,
    say how beforehand; otherwise it is something found after.
14. **Fingerprints.** `ecl.py` imports `~/night/src/sky.py` from outside the project. Seal its fingerprint with
    the programs, and those of `meta/circumstances.csv`, `meta/elevation.csv`, the probe file and the three JPL
    files.

---

## 4. Your other questions, shortly

**The measures (2).** The valid-row rule: M7. The period: minor 7. Alive: minor 8. The depth: sound; by my own
reduction of the ordinary evenings the units read 12 at 4.1 to 5.2 degrees, 13 at 4.9 to 6.0 and 14 at 5.7 to 6.7
(`s43/inh43b.out`), the same as `inhand.out`. The fit: sound and nearly unbiased (M2); the least number of rows is
M3; the search's end is minor 11.

**Each line (3).**

| line | can it fail? | mark set where something seen lies? | could an artefact decide it? |
|---|---|---|---|
| A1 | yes, by lost rows or an odd unit; not by the sky | no | M6, M7, a thinned unit |
| A2 | yes; it tests the day sky | no | one region decides it (M4); control is right |
| B1 | yes | its reason leans on M2 | few rows (M3) |
| B2 | yes | no | few rows (M3) |
| B3 | only together with B1 | yes: half a period, by construction | not a line of its own (M1) |
| B4 | only if stamps are 15 s or more out | yes, by construction | nearly A1 again |
| C1 | yes | no; the band is roughly magnitude 12 to 15 in the units' own scales | daylight runs (minor 5) |
| C2 | yes, at 50 per cent by chance | no | three causes (minor 3) |
| D1 | yes | no | drops its brightest (minor 6) |
| D2 | hardly | yes: the whole range of floors lies inside it | M5 |

**Places and units (4).** M4, M6. Places are the right unit if nearby units are joined.

**What has been seen (5).** M8.

**The odds (6).** A1 fair. A2 fair by the sheet's own day sky, low by the made-up law's. B1, B2: fair once the void
share is given apart (M3). B3 cannot be surer than B1 and should go (M1). B4 is nearer A1's 85 than 75. C1 fair. C2
fair if 50 is understood as the floor. D1 fair. D2 is too low for so wide a mark, or the mark too wide (M5).

**What the page may say and may not (7).** I would add to the sheet:

- A1 holding says the network recorded totality; a place that fails it for want of rows says nothing of the sky.
- C1 gives the darkness "in these meters' own terms, against their own ordinary evenings". No brightness of
  totality in magnitudes as a measurement: the zero points are good to a tenth, a row is a mean, and the band is
  the meter's own.
- No darkness of totality from a row that takes in seconds outside it. Where totality was short the figure is of
  that minute, not of totality.
- No timing finer than the middle half of the shifts. If the B lines are void, no timing claim at all beyond "the
  darkest row fell within a minute".
- B1 holding does not show the geometry right to seconds: the stamps are the server's, the delay is unknown, and
  a few seconds are the sky's (minor 2).
- D2 holding says the sky followed the light left across places, with the floor in it; not that it does so one for
  one at any one place.
- Nothing about the weather of the day until the values file is opened after scoring; nothing about cloud from
  the readings unless minor 13 is settled first.
- "No published analysis found" only as "as far as a search found".
- No person's name, place name finer than the town, or hardware address from a file's header: the headers hold
  all three.
- What is said when a line is void; and that anything found after scoring is marked as such (already there).

---

## What I did not check

- Anything on the network; the firmware and server code behind the searcher's notes; the values file.
- Any row of 12 August, so nothing about what the lines will give.
- The layout of a four-channel file (M6 is from memory).
- The day sky's brightness with the Sun 4 to 12 degrees up. I hold from memory that it is nearer magnitude 6 than
  5; M3 gives both cases and leans on neither.
- The Moon's uneven edge, the offset of its figure, and refraction.
- `~/night/src/sky.py`'s altitude of the Sun (I used a formula of my own for the ordinary days), the heights
  from the elevation service, and the network's list of positions beyond the eight headers.
- `score.py` and `madeup.py` by running them; I read them. I did not look for faults in the plotting programs.
