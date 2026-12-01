# Check of the aurora sheet, second: my own scoring, and how the result may be told

Checker's report, 1 December 2026. Started 07:07 UTC, finished 07:25 UTC (both from the clock).

## Verdict

**The scoring stands.** My own program gives the same verdict on all nine statements and every figure as
printed: 5 held, 4 failed, none void. **The three sentences do not stand as written: each says a little more than
the evidence, and words to put instead are below.** After the fact, the best thing the page does not yet have is
the infrared: the bright ordinary nights were warm in the infrared and the storm night was not (2e).

Findings: **serious 0, moderate 3, minor 3.** I do not need to read again.

## 1. My own scoring

Program `s90/own90.py` (my own reading of the three months' bins and of the Kp file, my own making of EXCESS,
MEAN, LEVEL, the groups, the profile and the control, from the sheet's words). Its lines were written at
**07:08:11 UTC** (`s90/own_may.out`, sha256 begins 605b2dd2b809dd7b; a copy kept as
`own_may.before-opening.out`), before `out/score_may.out` or `result.md` was opened.

| | storm night (evening of 10 May) | night after |
|---|---|---|
| DARK | +0.429 (28 meters; middle half +0.265 to +0.585) | +0.273 (26) |
| MIDDLING | +0.282 (27) | +0.177 (14) |
| bright | +0.163 (12) | +0.084 (8) |
| DARK LESS MIDDLING | +0.146 | +0.096 |
| NORTH LESS SOUTH | +0.428 (north +0.689, 24; south +0.261, 31) | +0.148 (+0.332, 10; +0.184, 30) |
| SWING | 0.278 (55 meters; highest 22.58 h UTC, lowest 0.17 h) | 0.086 (40) |
| CONTROL | +0.118 (16 meters) | +0.058 (15) |

G1 failed (+0.146 against +0.150). G2 held (+0.429 against +0.388). G3 failed (0.278 against 0.280). G4 held.
G5 held. G6: positive held, above +0.150 failed (+0.096). G7 held (+0.428). G8 failed (+0.118, outside -0.089 to
+0.068). Meter-nights scored 4,816; the largest Kp of the two nights 9.00 and 7.67.

**Against yours.** All 30 three-decimal figures in my lines stand as printed in `score_may.out` or `result.md`
(by program, `s90/afterb.out`, item 6); the nine verdicts are the same; "5 held and 4 failed, no line void" is
right. The table's "short of the mark by 0.004" and "by 0.002", the clock times of the profile (22:35 and 00:10)
and the three percentages (48, 57, 224) are right. The four marks come out of my own ordinary nights as the
sheet has them: DARK 46 nights, largest +0.388; DARK LESS MIDDLING 45, largest +0.150; SWING 49, largest 0.280;
the control's 27 quiet nights, -0.089 to +0.068. The 24 entries of `SHA256SUMS` still match; the copies of the
sheet and the list in the commons are the same files.

A crude check of the chain below the bins, with a reader of my own on the meters' files (the files' own magnitude
column, 22:45 to 01:45 UTC, against the evenings of 6 to 9 May; `s90/crude.out`): dark meters, storm night +0.350
where the same 23 meters by the sheet's rule give +0.354; night after +0.255 against +0.256.

## 2. After the fact (none of this was sealed; all of it was chosen after the figures were seen)

Programs `s90/after90.py`, `after90b.py`, `after90c.py`, `after90d.py`, `ir90.py`, `irfit.py`; outputs beside
them.

**(a) DARK LESS MIDDLING with the two groups in the same latitudes.** It rises, and so does the scatter of the
ordinary nights, and it is still second.

| reckoning | storm night | ordinary nights | above the storm night |
|---|---|---|---|
| as sealed | +0.146 | 45; sd 0.068; largest +0.150 | 1 |
| band by band (36 to 40, 40 to 44, 44 to 52 N; bands with 4 or more of each), weighted | +0.215 | 48; sd 0.086; largest +0.265 | 1 |
| latitude held (a straight line in latitude beside the dark-or-middling step) | +0.192 | 45; sd 0.090; largest +0.219 | 1 |

By band on the storm night, dark and middling: 36 to 40 N +0.259 (7) and +0.197 (11); 40 to 44 N +0.488 (19) and
+0.146 (7); 44 to 52 N +1.277 (2) and +0.822 (9). So the sheet's warning was right in direction (the northern
middling meters pulled the sealed figure down), but the matching does not turn the miss into a pass: one ordinary
night is above it in every reckoning. The night after's lead does not survive the matching (+0.073 with latitude
held, 8 ordinary nights above; one band only can be matched, 36 to 40 N, and there it is -0.065).

**(b) NORTH LESS SOUTH.** +0.428 on the storm night; on 42 ordinary nights of my making the middle is -0.022, the
sd 0.120, the largest +0.315: **none exceeds it.** The night after +0.148 (4 above). Of all the figures this one
clears its ordinary nights by most. Among the 28 dark meters the rank agreement of MEAN with latitude is +0.90
(+0.64 with the middling in). Latitude and longitude run together among these meters (+0.76), so north is not
fully told from east; a plane through the 28 gives +0.12 magnitude a degree of latitude and +0.01 a degree of
longitude.

**(c) The control.** Not one meter's doing: 15 of the 16 are above nought, 10 at +0.10 or more, the middle half
+0.073 to +0.124, and with any one meter left out the middle is +0.117 to +0.118. But largely one region's:
eleven of the sixteen stand in one region (several of them close together) and read +0.122; the other five, in
four regions, read +0.077. By geomagnetic latitude: under 25 degrees +0.077 (3 meters), 25 to 30 degrees +0.122
(13); but the 25-to-30 class is that one region almost entirely, so latitude and place cannot be told apart.
Among all its nights: two of 37 ordinary nights are above +0.118 (the largest +0.160); the one region alone was
above its storm-night figure on 3 of 37 ordinary nights, the other five on 9 of 59. That region's night begins
hours before Europe's, and its excess was there from the start (15 h UTC +0.17, 2 meters; 16 h +0.11, 7 meters)
and stayed between +0.03 and +0.16 all night: no rise with the storm. Its infrared was as on quiet nights
(-0.6 degree). So: the line failed as sealed, and should be told so; what it shows is one place a little bright
all night, at a level the group reaches on a few ordinary nights. The sealed range was of the 27 quiet nights
only, which is why a night inside the group's ordinary range fails it. It is weak evidence either way.

**(d) The hour.** The network's profile (each meter's own night-mean taken off) stands at +0.17 from 22.6 to
22.9 h UTC, falls to -0.10 at 0.2 h and is within 0.07 of nought after 1 h. That shape is the 40 to 44 N band's (26 meters: swing 0.347, highest 22.83 h, lowest 0.67 h); the
36 to 40 N band (18 meters) has a third of it (0.138, highest 23.08 h) and the two profiles agree at only +0.42
over their 57 common bins. Neither band's swing is out of its own ordinary range (three of 43 ordinary nights
above for 40 to 44 N; 16 of 47 for 36 to 40 N), and on 21 of 49 ordinary nights the profile is also highest in
the first quarter of the night. The dark meters' excess itself never went away: half hour by half hour from
22.0 to 3.0 h UTC it reads +0.63, +0.64, +0.51, +0.38, +0.35, +0.36, +0.40, +0.40, +0.40, +0.26, +0.33. So what
the meters show is a light present all night, brightest in the first hour after dusk; SWING cannot see a steady
light, as the sheet said. **The storm's own record: none on this machine finer than Kp** (I looked for Dst, SYM-H,
Hp30 and magnetometer files by name). Kp cannot give the hour: 7.67 from 15 UTC, 8.67 from 18 to 24, 9.0 from 00
to 03, 8.33 after; its largest value comes after the meters' brightest hour. A half-hourly index or a
magnetometer record of the region would test the bright hour at 22.3 to 23.1 h; that is a fetch for you, not a
thing I can say.

**(e) Weather after all? The infrared says no, and this is worth a place on the page.**
- The dark meters' infrared reading (sky less enclosure) on the storm night was 0.4 degree colder than on their
  quiet nights; 9 of 17 ordinary nights of May were warmer. The scored meters' rows were clear by the rule (the
  middle meter's share 100 in 100). 28 dark meters were scored; only 12 of the 68 other nights had more.
- **The bright ordinary nights were warm in the infrared.** Over the ordinary nights the dark group's brightness
  goes with its infrared difference: agreement +0.80 in April (18 nights), +0.68 in June (14), +0.51 over all 47
  (in May alone there is none, -0.29 over 17 nights: May had no warm bright night).
  The night that set the G2 mark (6 April, +0.39) was 7.9 degrees warmer than its quiet nights; 6 June (+0.23)
  was 3.4 warmer. On the 37 ordinary nights no more than one degree warmer than their quiet nights, the dark
  meters never read above +0.19. The storm night (0.4 colder) read +0.43; the night after (0.6 warmer) +0.27.
  What is left over after a straight line on the infrared: storm night +0.40, night after +0.23; ordinary
  nights' largest +0.22.
- Within the storm night the meters with the colder infrared sky read brighter (rank agreement -0.81; the north
  was the colder, -0.69). Thin cloud or haze would give the other sign.
- As light, at 36 to 44 N, the dark meters gained 0.58 of a sky of 21.5 magnitudes (one of 47 ordinary nights
  above) and the middling 0.76 (5 of 46 above; their sd is 0.47): alike, as a light from overhead would be, and
  the size of the sheet's made-up aurora at A = 0.6 (dark +0.42).
- The bright meters say nothing either way: +0.163 magnitude, with 7 of 36 ordinary nights above; as light +3.2,
  with an sd of 7.5 on ordinary nights.

The infrared measure, the group of 6 or more meters and the one-degree line are mine and were chosen with the
figures in view. Do instead, for October: seal it as a line ("DARK above what the infrared gives by more than the
largest ordinary night's").

## 3. The three sentences

**M1 (moderate). Sentence 1, the place.** Of the 28 dark meters scored, 25 stand west of 4 E and south of 44 N;
three stand east of 4 E, and two of those are the two beyond 44 N (one north of 46 N, the other east of 12 E;
the third, south of 40 N, is east of 12 E too). By rough boxes only (I looked up no name), of the 25 at most
three could be in Portugal and at most two north of the Pyrenees (`s90/afterd.out`).
So "Spain and southern France" does not cover the group, and the second sentence's "two beyond" are outside it.
The rest of the sentence holds: +0.429 is 48 per cent, and none of 46 ordinary nights has more (the next,
+0.388). Count the 28 by country from your own list, then put instead:

> On the night of the great aurora the dark sky meters of south-western Europe, most of them in Spain, read
> a sky half as bright again as on the quiet nights around it (the middle of 28 meters), more than on any of 46
> ordinary nights of that spring.

**M2 (moderate). Sentence 2 leans on its weakest figures.** South of 40 N the dark meters' +0.259 is not out of
the ordinary by itself (one of 47 ordinary nights above; largest +0.381). "More than a magnitude" is two meters,
both east of all but one of the rest, whose night begins earlier in UTC. The middling meters do not rise from the first band
to the second (+0.197, then +0.146), though the nine beyond 44 N read +0.822 (none of their 19 ordinary nights
above; their sd is 0.32). What carries "the farther north, the more" is the sealed line G7 and (b) above. Put
instead (the count of ordinary nights is mine; give it an output line of your own first):

> The farther north, the more. North of 42 degrees the meters read 0.43 magnitude more than those south of it, a
> wider gap than on any of 42 ordinary nights (the widest of those, 0.32). The dark meters read about a quarter of
> a magnitude up south of 40 degrees, which alone would be nothing out of the ordinary, half a magnitude at 40 to
> 44, and more than a magnitude at the only two beyond, which stand apart from the rest, farther east; nine
> middling meters beyond 44 degrees read 0.8.

**M3 (moderate). Sentence 3.** (i) "To tell it from weather" is not what the three marks were: the sheet calls
them the largest figures of the ordinary nights, and the one that held (the level) is the one haze reaches; the
two that failed are the ones haze does not make. (ii) "Missed by a hair" is true (0.004 and 0.002), and plainer as
what it is: each came second among its ordinary nights. (iii) "Brighter too" needs its size and what (c) found.
(iv) "By my own sheet the case is good" needs the count beside it; the sheet has no word "good". Put instead:

> By my own sheet five of the nine statements held and four failed. Of the three marks set to tell the night from
> an ordinary one, the level passed; the other two, the dark meters' lead over the middling ones and the rise and
> fall within the night, came second among the ordinary nights where I had asked for first, short by 0.004 and
> 0.002 magnitude. The meters I had taken for a control were brighter too, by an eighth of a magnitude; most of
> them stand in one region, which is that bright on a few ordinary nights. So the case is good and not closed.

If the infrared goes on the page, mark it as found after the scoring, and say who made it:

> After the scoring, and so not a test: the checker looked at the meters' infrared readings. On the 37 ordinary
> nights when the infrared sky was no more than a degree warmer than on the quiet nights around, the dark meters
> never read more than 0.19 magnitude up; the brightest ordinary night, 6 April, was 7.9 degrees warmer. On the
> storm night the infrared was as on the quiet nights and the meters read 0.43 up.

## 4. Minor

- **m1.** `result.md` gives "44 to 48 N: +1.277 (2 meters)" and "224 per cent", and for the night after
  "44 to 48 N: +0.284 (1)". If the table goes on a page, mark the first "two meters only, apart from the rest
  and farther east" and drop the single meter's figure.
- **m2.** G2 held by 0.041; G1 and G3 failed by 0.004 and 0.002. If the page gives the misses their margins, give
  the pass its own.
- **m3.** If the control's hours go on a page, give them as "from the first hours of its night" and not as UTC
  hours: with the geomagnetic latitude they say roughly where the region is.

## 5. What I did not check

- The reduction from the meters' files to five-minute bins (`src/night.py`) was not redone; both scorings start
  from its bins. The crude check in section 1 is the only thing of mine that goes below them, and the infrared
  look read the files with your reader (`bl.py`) and your Sun program (`wl.py`).
- Anything about the storm beyond the Kp file. I have no record of its hours here and I have said nothing from
  memory about it in this report.
- Countries: rough boxes of latitude and longitude only; no name looked up.
- The paper cited on the sheet; anything on the network.
- The infrared difference is reckoned month by month (reference nights inside the same month's file), so nights
  at a month's edge have fewer references than by the sheet's rule.

## 6. Closing

Written only under `~/night/check/` (this report and the folder `s90`). Nothing of yours changed: the 24
fingerprints match at the end as at the start, and no bytecode was written into your folders. No network. Runs of
four processes at most, at low priority. Nothing of mine is left running. No name, no place finer than a broad
band and no header line is in this report or in my outputs.

## Note of 1 December 2026, 08:17 UTC (from the design read of the October sheet, `check-aurora-3.md`)

Two things in section 2(e) above do not survive a better measure of the infrared difference. Mine took all of a
meter's night rows, cloudy ones on the reference nights included, so a clear night could look cold against them.
By the coordinator's measure (the scored clear bins against the same bins of the clear quiet nights; ten days
either side, the Moon 5 degrees down):

- The storm night's dark meters were 2.3 degrees warm, not 0.4 cold. "The infrared was as on the quiet nights"
  should not be said. What stands by both measures: the storm night is far above what its infrared gives (by the
  coordinator's, +0.37 left over from a line over the ordinary nights of both seasons, where the largest ordinary
  night has +0.26).
- Within the storm night the rank agreement of a dark meter's MEAN with its own infrared difference is +0.14,
  with 10 of 42 ordinary spring nights below it: nothing out of the ordinary. It is not -0.81, and "thin cloud or
  haze would give the other sign" should not be said.

The sentence offered at the end of section 3 ("After the scoring, and so not a test: ... the infrared was as on
the quiet nights and the meters read 0.43 up") is withdrawn; words to put instead are in `check-aurora-3.md`
under M4. The figures in it for the ordinary nights (the 37 nights; 6 April 7.9 degrees warmer) are by my
measure only; by the coordinator's, 6 April is 6.5 degrees warm.
