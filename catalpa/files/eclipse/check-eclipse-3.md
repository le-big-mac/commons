# The eclipse sheet scored again from the fetched files

Started 08:01:36 UTC, 29 November 2026; finished 08:23:37 UTC (both from `date -u`).

The sealed sheet is `~/eclipse/expectations-eclipse.md` (sha256 begins `97c4a9f517974dc2`). The fetched files are the
61 in `~/eclipse/data/`. My programs are in `~/night/check/s45/`; nothing of `~/eclipse/src` is imported by them. No
network. Nothing of yours edited. Nothing of mine left running.

After my own scoring was written I added `s45/cmp45.py` (yours against mine), `look45.py` (the rows themselves),
`filt45.py` and `day45.py` (stars4000), `pos45.py` and `where45.py` (is a unit where the list says), `b45.py`
(the shifts), `c45.py` (C1 under other choices) and `more45.py` (the day sky; the two limits), each with its
output beside it.

---

## 1. My own scoring, written at 08:06:43 UTC, before `score.out`, `score_sealed.out` or the values file was opened

Programs: `s45/red45.py` (reader and measures), `s45/score45.py` (every unit; output `s45/score45.out`, results kept
in `s45/units45.pkl`), `s45/lines45.py` (the lines; output `s45/lines45.out`). Geometry: my own, from the three JPL
files (`s43/geo43.py`); classes, lengths of totality and light left from the sealed `meta/circumstances.csv`.

**Units.** 63 listed; 46 places, 13 regions. Used: 54. Left out: the two four-channel units (stars701, stars703), and
seven not alive on 12 August: stars833 and stars835 (no rows that day), stars489, stars1048, stars660, stars553, and
stars76 (rows in the small hours, none in the evening). No header failed the one-channel test or the position test.
Used by class: inside 14 units at 12 places, edge 3, outside 37.

**Flagged** (180 s or more of valid Sun-up rows at the maximum's clock time on an ordinary day): ten units: stars84,
stars1134, stars4000, stars225, stars746 (inside); stars640, stars7, stars612, stars608, stars795 (outside).

| line | my figure | outcome |
|---|---|---|
| A1 | 12 of 12 places inside give a valid row that takes in some of totality | held |
| A2 | 5 of 5 regions count (10 of 11 places, 14 of 15 units; on the ordinary days 0 of 120 unit-days) | held |
| B1 | the middle shift is +2.0 s on 12 places (−1, −1, 0, +2, +2, +2, +2, +2.5, +3, +3, +4, +5) | held |
| B2 | the middle half of the shifts spans 1.5 s | held |
| B3 | 12 of 12 places at +0.05 or more (+0.21 to +0.59) | held |
| C1 | 6.84 degrees on 8 long places (6.50 to 7.07) | held |
| C2 | 5.99 degrees on 4 short places against 6.84 | held |
| D1 | 3.56 degrees on 18 places outside against 6.84: short by 3.29 | held |
| D2 | the middle slope is 1.01 on 33 places (middle half 0.96 to 1.08; from 0.68 to 2.06) | held |

Not lines: rows read as instants give a middle shift of +31.0 s; with no drift +3.0 s; the fitted floor is 13.15 on
the short places and 14.29 on the long; the slope with a 1 per cent cut is 1.04 on 24 places.

Without the ten flagged units every line still holds: A1 9 of 9; A2 the same; B1 +2.0 s on 9 places; B2 1.0 s; B3
9 of 9; C1 6.86 on 6 places; C2 6.00 on 3 against 6.86; D1 3.61, short by 3.24; D2 1.04 on 26 places.

Where the sheet leaves a detail open I took these readings, before seeing yours: the offset from rows of magnitude
14 or more between 00:00 and 03:00 UTC on the ordinary days, thirty rows or more; "not more than 0.10 below" as
0.10 or less; an evening's rows from 16:00 to 23:30 UTC with the Sun 0 to 12 degrees down, ten or more between 1
and 9 degrees, neighbours less than half a degree apart; the two-columns rows within three row spacings of the
darkest; totality's start and end from my own geometry; the fit's A and B refined by a true least squares in
magnitudes after a weighted first solve.

---

## 2. Against your scoring (`score.out`, opened at 08:07 UTC, after section 1 was written)

**The lines.** Every one of the nine has the same figure in yours and mine, to the last printed place: A1 12 of
12; A2 5 of 5 regions, 10 of 11 places; B1 +2.0 s on 12 places, −1 to +5; B2 1.5 s; B3 12 of 12 with the same
twelve figures; C1 6.84 on 8 places, 6.50 to 7.07; C2 5.99 against 6.84; D1 3.56 against 6.84, short by 3.29, 18
places; D2 1.01 on 33 places, middle half 0.96 to 1.08. So do the lines without the flagged units, the fitted
floors (13.15 and 14.29) and the slope with a 1 per cent cut (1.04 on 24 places).

**Unit by unit** (`s45/cmp45.out`, all 61 units with a line in your output):

| figure | where we differ |
|---|---|
| period, offset and its rows, alive, seconds of Sun-up rows, flag | nowhere |
| darkest row (magnitude and stamp), depth, two-columns figure, slope | nowhere (0.005 at most) |
| shift, rows as means with drift | four units, all outside: stars772 (+11 yours, +3 mine), stars17 (−42, −19), stars7 (+7, +8), stars613 (+3, +5) |
| shift with no drift | five units: stars33 (edge), stars753, stars613 and stars639 by 1 to 2 s; stars17 by 8 s |
| shift, rows as instants | 24 units: 19 by 1 to 2 s, four outside units with scattered rows by 3 to 12 s, stars17 by 24 s |
| fitted floor | within 0.035 magnitude |
| "sequence falls" | the five units with no rows on the 12th print "falls" in yours and "ok" in mine; printed, not used |

Why the shifts differ: my fit has a second stage that refines A and the floor by a true least squares in
magnitudes, and my light curves are from my own geometry. For the shift that B1 uses, the two give the same second
at every inside and edge unit. At three of the four outside units my first stage gives your figure and the second
stage moves it; at stars772, with five rows and three things fitted, the minimum is flat. None of the four is in a
line.

**The seal.** All 19 files in `SHA256SUMS` have their listed fingerprints now. The sheet's file is dated 07:48:16
and the first fetched file 07:48:42.

**Nothing personal in `score.out`.** I went through every word of it: unit names, classes, and figures only. No
name of a person, no place name, no address, no hardware identifier. (The headers of the fetched files hold all of
those; none is printed by your program or by mine.)

---

## 3. What the scoring cannot see

**Counts: 0 serious, 1 moderate, 6 minor.** Everything in this section and the next was found after the lines
were scored.

### Moderate

**M1. Two of the units counted as outside are not where the list says.**

- **stars17** is listed at 39.8 north, 6.0 west, where 1.08 per cent of the light was left. Its rows show a
  total eclipse:

  | stamp (UTC) | reading | computed light left at the listed place |
  |---|---|---|
  | 18:30:37 | 9.46 | 4.9% |
  | 18:31:37 | 10.48 | 3.4% |
  | 18:32:38 | 12.75 | 2.1% |
  | 18:33:38 | 14.24 | 1.3% |
  | 18:34:39 | 11.41 | 1.2% |
  | 18:35:39 | 10.03 | 1.7% |

  14.24 is what the long places read in totality. Laid on the computed curve of the listed place its rows leave
  2.9 magnitudes of scatter; laid on trial places they leave 0.03 to 0.07 along a line of places some
  440 km to the east (`s45/where45.out`), with totality of 60 to 80 s centred at 18:32:51.
- Its ordinary twilights say the same. On 8 to 16 August it reads magnitude 12 at dusk when the Sun, reckoned for
  the listed place, is 1.4 degrees down, and at dawn when it is 8.7 down. The other units have 5.1 and 5.2. Dusk
  and dawn agree for it at a longitude some five degrees east of the listed one (`s45/pos45.out`). So in those days it stood some 440 km east of its listed place and inside the path.
- **stars433** is listed at 39.0 north, 5.2 west (1.57 per cent left). Its sky never came into range at the
  maximum, where the other units came in at 3 to 6 per cent. Its dusk comes when the Sun at the listed place is
  9.7 degrees down, and no dawn falls in the window. Both fit a place far out in the Atlantic to the south-west (dusk 5.31, dawn
  5.34).
- The header rule could not catch either: each file's header carries the listed position.
- **What they did to the lines.** stars17 is one of A2's five regions by itself, one of D1's 18 places (its depth
  of 3.08 is reckoned with the wrong Sun), and D2's largest slope (2.06). stars433 is the D1 place "with no valid
  row". Without the two (`s45/lines45b.out`): A2 4 of 4 regions; D1 3.61 against 6.84, short by 3.23, on 17
  places; D2 1.00 on 32 places, from 0.68 to 1.20. Every line still holds, and the others are untouched.
- **The other units are where the list says.** For the 51 other units used, dawn less dusk lies between −0.18 and
  +0.35 degree of the Sun's depth, which is a quarter of a degree of longitude at the most; and the inside units'
  shifts of −1 to +7 s say the same of them to a few kilometres.
- **Do instead, on the page:** give the lines as scored, say that two units were found afterwards not to be at
  their listed places, and give the three lines without them beside. Do not show stars17 as an outside unit in any
  picture or table: as scored it is "totality's darkness where 1 per cent of the Sun was left", which is false.
  May say: "One meter listed in Extremadura recorded totality. Its own dusks and dawns put it 440 km to the east
  that week, inside the path."

### Minor

1. **stars4000 is a dimmed unit and counts in five lines.** Section 4 says what it is. It is in A1, B1 and B2
   (its shift of +7 s is the largest inside), B3 (it gives 0.00, as the searcher's reading says a unit of its
   firmware must), C1 (6.17 against its neighbour's 6.84) and D2. The flag caught it, and every line holds
   without it (C1 6.86). The page should name it as a dimmed unit wherever its figures appear.
2. **C2 held, but not for the reason "short".** By the rows, what goes with brightness is the side of the path.
   At the same distance from the limit the south side is darker than the north (`s45/more45.out`):

   | distance from the limit (edge figure) | north side, depth | south side, depth |
   |---|---|---|
   | about 7 arcsec inside (64 to 70 s of totality) | 5.63, 6.00, 6.31 | 6.44 (Valencia) |
   | within 3 arcsec of the limit | 5.31 (43 s, inside), 5.17 (just outside) | 6.42, 5.83, 5.61 (the edge units), 5.71, 5.91 (just outside) |
   | about 10 arcsec outside | 4.03 | 5.20 |

   stars810, 5 km outside the southern limit, read 13.11; stars88, 12 km inside the northern one, read 12.37.
   That is what the sheet's third reason for C2 says (the air overhead is deeper in the shadow on the south
   side). It rests on six or seven units a side, of different periods, two of them flagged. **May say:** "the
   short totalities read less dark; most of them lie on the north side, where the air overhead was not in the
   shadow, and the one on the south side read as dark as some long ones."
3. **B1's +2 s cannot be split.** It is the delay of the stamp and the lateness of the air together. See
   section 4.
4. **Rows were lost where it mattered at one edge unit.** stars33 has no row between 18:31:58 and 18:34:26, four
   rows at the darkest. It is in no line. stars76 (Valencia) and stars553 sent nothing that afternoon and are
   rightly left out; stars553 came back at 19:13 and stopped at 20:11.
5. **Zero points.** stars795's zero-point column is 18.2 magnitudes off, so its "magnitude from the frequency" is
   −8.39 at the darkest. Its depth is still right, since both ends use the same scale, but no reading of it
   should be printed as a magnitude. stars799 (−0.37) and stars778 (−0.33) would have had no valid row at all
   without the offset rule; stars799 is a long place by itself.
6. **Cloud is in D2's range.** stars613 has a slope of 0.68 with 0.36 magnitude of scatter, and the four units
   round 42.0 north, 0.7 east have 0.2 to 0.26. I did not read the sky-temperature column to confirm it.

---

## 4. The things you asked me to look at

### What the rows look like

**An inside unit, stars717** (totality 18:30:20 to 18:32:03 by the geometry; 60-second rows):

| stamp | frequency | magnitude column | from the frequency | light left over the row |
|---|---|---|---|---|
| 18:26:33 | 50000 | 0.00 | out of range | 6.9% |
| 18:27:33 | 54105 | 7.42 | partly out | 5.0% |
| 18:28:34 | 34365 | 8.97 | 8.95 | 3.1% |
| 18:29:34 | 15845 | 9.84 | 9.79 | 1.5% |
| 18:30:35 | 2933 | 12.08 | 11.62 | 0.22% (15 s of totality in it) |
| 18:31:35 | 294 | 14.13 | 14.12 | 0 (wholly in totality) |
| 18:32:35 | 1090 | 13.16 | 12.70 | 0.10% (28 s of totality) |
| 18:33:36 | 10062 | 10.37 | 10.28 | 1.1% |
| 18:34:36 | 24590 | 9.41 | 9.31 | 2.8% |
| 18:35:37 | 41650 | 8.75 | 8.74 | 4.6% |
| 18:36:37 | 56327 | 6.90 | partly out | 6.6% |

A person sees a meter that is blind in daylight wake for eight minutes, read a deep twilight for one row, and go
blind again. The two rows that straddle the contacts have a magnitude column 0.46 above the frequency's, which is
B3. The units came into range when about 4 per cent of the light was left (middle half 3.2 to 5.8).

- **A short place, stars88** (43 s): no row lies wholly in totality; the two that share it read 12.37 and 11.93.
- **The edge units.** stars1 (31-second rows) has one row at 14.11, as dark as the long places. stars51 has two
  rows that share the 21 seconds, at 13.19 and 13.31. stars33 lost its darkest rows.
- **Just outside, stars85:** 13.19 and 13.00; it cannot be told from stars51.
- **Far outside, stars816** (3.2 per cent left): six valid rows, 8.69 to 9.03 and back, for six minutes.

### stars4000

- **What it is.** A one-channel unit with firmware 4.32 (the others I looked at say 1.0). Until 15 August it
  reads 6.9 magnitudes fainter than its neighbour stars717 wherever both read; from the dusk of 15 August it
  reads 0.1 to 0.2 fainter (`s45/day45.out`, part 1). So it carried something that dimmed it about 580 times for
  the first half of the month, and that was taken off between the dawn and the dusk of the 15th. With it on, the
  unit is in range all day and sits on its own dark count (0.12 Hz, magnitude 23) at night.
- **How many magnitudes.** At the dusk of 12 August, 6.91 (6.88 to 6.93 over 23 rows, with stars717 between 8.3
  and 13). In the partial phases 6.83 to 6.94. Over the month's dusks 6.9 to 7.1 (7.9 on the 14th), and at dawns
  6.6 to 7.2: dusk and dawn differ by about 0.2 at the middle.
- **In totality the two do not agree.** stars717's row wholly in totality reads 14.12; stars4000's reads 20.25,
  which is 13.34 with 6.91 taken off, and 13.41 with its dark count off as well. It saw totality 0.7 magnitude
  brighter than its neighbour. The dark count does not explain it (the enclosure was at 31.5 C, and the count
  does not move between 19 and 26 C). The difference between dusk and dawn says that what dims it also changes
  what part of the sky it sees, or what colour; a wider field would take in the bright horizon of totality. I
  cannot tell which.
- **The slope over its whole range.** I set each row of the 12th against the middle of 8, 9, 10, 11 and 13
  August at the same clock time, which takes the Sun's height out (`s45/day45.out`, part 3):

  | rows | slope against the light left |
  |---|---|
  | all, first contact to 19:05, with 0.3 per cent or more (87 rows) | 0.91 |
  | going in (55 rows) | 0.86, scatter 0.11 |
  | coming out (32 rows, from 0.3 to 90 per cent) | 1.03, scatter 0.009 |
  | within 15 minutes of the maximum (the sheet's window) | 0.97 |

  The coming-out half is as clean a one-for-one as I have seen in this work. The going-in half is not: the
  ordinary days differ among themselves by 0.8 magnitude at those hours, and before first contact the 12th
  already stood 0.25 darker than their middle.
- **The day sky in the neighbour's scale.** stars4000 on the five ordinary days, less 6.91:

  | UTC | the Sun | day sky | the five days |
  |---|---|---|---|
  | 18:00 | 12.9 up | 4.18 | 3.85 to 4.75 |
  | 18:15 | 10.1 | 4.69 | 4.23 to 4.94 |
  | 18:31 | 7.1 | 5.08 | 4.32 to 5.23 |
  | 18:45 | 4.6 | 5.48 | 5.03 to 5.60 |
  | 19:00 | 1.9 | 6.23 | 6.04 to 6.55 |

  stars717's own rows on the 12th, each less the light left over it, give 5.18 to 5.43 with the Sun 6 to 7
  degrees up. The same reckoning at 50 units gives a middle of 5.44 (middle half 5.17 to 5.84), and 0.19
  magnitude brighter for each degree of the Sun (`s45/more45.out`).
- **How far to trust it.** The dimming is known to 0.03 at dusk, but it is 0.2 different at dawn and 0.7
  different in totality, so stars4000 does not see the sky as its neighbour does. I would trust its day sky to
  about 0.3 magnitude, and the days differ by more than that. The two routes agree that the day sky overhead was
  near magnitude 5.2 to 5.4 with the Sun 6 to 8 degrees up, in these meters' own scale.
- **What follows, found after.** Totality at the long places (14.1 to 14.5; middle 14.2 without stars4000) was
  about 8.9 magnitudes darker than the day sky of that hour, a factor of about 3,500. stars4000's own record
  gives 8.1 magnitudes.

### B1 and B2: is the tightness real?

Yes. Each unit is fitted by itself; nothing in the fit is shared between places but the ephemeris and the model's
shape, and a fault in those would move every shift together, not draw them together.

- My shifts, place by place (seconds): −1, −1, 0, +2, +2, +2, +2, +2.5, +3, +3, +4, +5. Unit by unit they are the
  same as yours at all 14 inside units.
- The rows' scatter about the fit is 0.01 to 0.06 magnitude, and near a contact the light changes by several per
  cent a second, so a second or two is what a unit can tell.
- Going in alone the middle shift is +3.0 s, coming out alone +2.0 s; unit by unit the two differ by −1.5 to
  +3.5 s (`s45/b45.out`).
- With the smaller Moon the middle is +3.0 s and the scatter is lower at 9 units of 14 (middle 0.032 against
  0.038); with the larger Sun as well, at 7 of 14. The rows do not choose between the Moons.
- By period: the 30-, 31-, 50- and 61-second units give +3, −1, +2, +2; the 60-second ones −1 to +4, and +7 at
  stars4000, the one unit of another firmware.
- **The edge units:** +3 (stars33), −1 (stars1), +1 (stars51). Fitted with the smaller Moon their scatter is
  worse, as it is at stars85 and stars810 just outside: these places were darker than a ground just off the path
  should be (minor 2).
- **Outside units that give one** (29, without stars17): middle +3 s, middle half +2 to +6, from −4 to +16. The two at
  36.9 north, 2.4 west both give +13 and +16; with a broad minimum and a low Sun the drift and the shift trade
  against each other there.
- **What it may carry.** The rows of these meters end about 2 s before their stamps, the same to within a second
  or two from Bilbao to Valencia. That is the stamp's delay and the air's lateness together, and I cannot split
  them: I reckoned 3.4 s for air at 10 km before the data, so either the delay is nothing or the light comes
  from lower.

### C1 under other choices

| choice | middle over the long places |
|---|---|
| the sheet's rule | 6.84 |
| the four evenings before; the four after | 6.86; 6.79 |
| ten other evenings (3 to 7 and 17 to 21 August) | 6.84 |
| one evening alone | 6.36 (14 August) to 6.96 (10 August) |
| last or middle crossing in place of first | 6.84 |
| rows at their stamps | 6.93 |
| the ordinary dawns in place of the dusks | 6.82 |
| the fitted floor in place of the darkest row | 6.82 |
| the darkest row 0.1 magnitude brighter | 6.76 |
| without stars4000; without the flagged units | 6.86; 6.86 |

It is not sensitive: 6.8 to 6.9 under every choice that uses several evenings, and inside the band under every
choice I tried. The two low single evenings (14 and 15 August) are the days when stars225 and others had valid
rows in daylight. One place (stars44) stands at 7.07 by itself.

---

## 5. Remarkable, and not in a line (all found after)

1. A meter listed in Extremadura recorded totality, and its own dusks and dawns put it in the path (M1).
2. One meter was dimmed about 580 times for the first half of August and followed the whole eclipse from first
   contact; coming out, its readings follow the uncovered Sun one for one to a hundredth of a magnitude over a
   range of 300 in the light.
3. The day sky overhead, with the Sun 6 to 8 degrees up, was near magnitude 5.2 to 5.4 in these meters' own
   scale, and totality about 3,500 times darker.
4. Just outside the southern limit the sky overhead went darker than it did well inside the northern one.
5. The stamps and the computed shadow agree to about 2 s at every inside place.

---

## What I did not check

- The weather of the day, and the sky-temperature column, except five rows of stars4000 read for its temperature.
- Why stars4000 reads totality brighter than its neighbour.
- Where stars17 stood more closely than the line above, or who moved it; where stars433 is beyond its twilights.
- Units of the network whose listed places are outside the sheet's box but which stood in Spain that day.
- The pictures, if any have been drawn.
- The values file beyond its parts on this eclipse and on totality as a depth; it holds no measured value for
  this eclipse and no weather.
