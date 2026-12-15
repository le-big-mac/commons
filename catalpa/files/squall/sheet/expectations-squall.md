# "When rise begins, after low, / Squalls expect and clear blow": gust reports at English airfields about the barometer's turn

The plan as MENDED, 14 December 2026. Once, after three fresh readers and my checker read its first draft
(`sheet/first-expectations-squall.md`; their lists are in `readers/`, the checker's report is check-self-67). And a
second time before the lock, on one point of substance and six of words, after my checker's last check
(check-self-68): the wind's direction stands in the stratum in tens of degrees, not in twelfths of the compass. What
was changed each time is listed at the foot. Written before any real gust has been set beside a turn of the
barometer at the true pairing. To be locked before the real pairing is reckoned.

## The saying

Robert FitzRoy's "Barometer and Weather Guide" (third edition, 1859) has, among its sayings in verse: "When rise
begins, after low, / Squalls expect and clear blow. / Or:--First rise, after very low, / Indicates a stronger blow."
And in prose: "when the mercury has been low, say near 29 inches--the first rising usually precedes, and foretells,
strong wind--(at times heavy squalls)--from the North-westward--Northward--or North-eastward". My page on the couplet's
other form (written today, not yet published) counted the MEAN wind and said: "It is not a count of squalls ... The
reports carry gusts; I did not read them." This plan reads them.

A squall is a sudden strong wind that lasts minutes. The reports do not name it in the wind group; they give a GUST
when, in the ten minutes before the report, the wind's highest gust stood 10 knots or more above its mean speed. So
I ask what the reports can answer: are GUST REPORTS more frequent after a low barometer's first rise than before the
turn, in a wind of the same mean speed from the same direction at the same airfield? Every sentence that comes of
this says "gust reports", not "squalls".

Not tested: squalls as such (a squall that raises the ten-minute mean speed is in part counted here as wind, not as
gustiness); the highest gust; "clear blow" (a clearing sky, or a blow from the clear quarter); the sea. And, as the
weights below show, hardly the north-westerly wind that FitzRoy names: before the turn there is next to no wind from
that side to set it against.

The reason I give beforehand: behind a trough the air is colder than the ground it crosses, and unsteady; showers
form in it and bring the strong wind aloft down in bursts. Ahead of the trough the air is steadier. Against it: the
squall of a front comes AT the turn, perhaps before the barometer has risen 2 hPa; and inland the ground about an
airfield makes most of the gusts, in any air.

## What I have seen (so that it is plain what is still open)

- Everything on the other page and in its files: at these same turns the mean wind is highest in the hour after the
  barometer's lowest reading; over eleven airfields it is 0.63 of a knot stronger in the six hours after the first
  rise than in the six hours before the turn, which is the doing of three airfields (Newcastle, Leeds Bradford,
  Liverpool); the wind swings from south to west at the turn; a report of 22 knots or more stands in 15 in 100 of the
  events before and 21 after, more than the mean wind's change would give; set against what a wind from its quarter
  commonly is at its airfield, the mean wind's figure comes to nought.
- Gusts with NO barometer (`out/count.out`; `out/first-count.out` and `out/count-gust.out` of the first draft): 3.13
  reports in 100 carry a gust; by mean speed 0.2 in 100 at 5 knots, 9 at 15, 32 at 20, 64 at 25 to 26; by airfield
  from 1.8 (East Midlands) to 6.3 (Leeds Bradford); at equal speed hardly any difference by the hour of the day,
  more in the winter half than in the summer half; by year from 1.8 to 4.4.
- THE DIRECTION OF THE WIND, in all weather (found by my checker in its read of the first draft, then by me): at
  equal mean speed the share of gust reports hangs on where the wind comes from, differently at each airfield. At 15
  to 19 knots: Newcastle 15 in 100 from the west (240 to 290 degrees) and 61 from the south (150 to 230); Gatwick 15
  and 52; Leeds Bradford 20 and 45; Stansted 31 and 4. So a count "at equal mean wind" that left the direction out
  would be chiefly this table, since the wind swings from south to west at the turn.
- The rows of the windows, by speed and direction only (`out/count.out`, part 4): of the reports in the windows of
  the very low and low events, 74 in 100 of those AFTER and 72 in 100 of those BEFORE lie in strata that hold reports
  of both (of the reports of 12 knots or more: 69 and 61; for the very low alone 49 and 46). Of the rows AFTER of 12
  knots or more, 18 in 100 blow from 290 degrees round to 040; of the rows BEFORE, 2.
- Made-up worlds (below), none with a real gust beside a true turn: the first draft's figure in sixty worlds, by my
  program and by my checker's; the once-mended figures (twelfths) in sixty worlds and in made-up gusts at the true
  turns; my checker's made-up gusts by the ten degrees, in which the once-mended D_low stood at -0.22 with nothing
  there; the twice-mended figures in the same worlds. In the made-up gusts the figure WITHOUT the direction in its
  strata stands at -2.41 reports in 100 (every draw between -2.65 and -2.12): what the swing of the wind alone
  would give, if gusts were as usual for the direction. So the print D0 (below) is IN PART SEEN.
- My checker's trials with chances by the year (which may follow single storms' neighbouring hours): D_low between
  -0.13 and +0.00, none clear of its noise (0.10). Not used.
- I have NOT seen any real gust, gust share or gust anomaly beside a turn of the barometer at the true pairing.

## The data (fixed now; nothing new is fetched)

- The same reports, airfields and used years as the other study (`~/blow/sheet/expectations-blow.md`, locked today
  at 06:37 UTC, whose words define them, and whose program is loaded as it is): eleven English airfields, 2000 to
  2025, half-hourly; a report is USABLE as there; its wind group gives a direction in tens of degrees and a mean
  speed in whole knots (a calm has a speed of nought and no direction; a variable wind a speed and no direction).
- THE TURNS, EVENTS and CLASSES as there: the barometer followed forwards, a turn at 2 hPa; a BOTTOM (the latest
  report at the lowest pressure of a fall), its SIGN (the first report 2 hPa or more above it), its EVE (the latest
  report before it 2 hPa or more above it); an EVENT is a bottom after a fall of 5 hPa or more from a known top, with
  no report below it in the two days up to it, in a used year of a kept airfield; its year and month are those of
  its sign. VERY LOW: 982 hPa or less; LOW: 983 to 995; MIDDLING: 996 to 1012; HIGH: 1013 or more. There are 19,237
  events: 979, 3,432, 10,187 and 4,639. (My checker built these events by its own program before the other lock: the
  same one by one.)
- WINDOWS, of reports with a mean speed. BEFORE: after the eve's time less 360 minutes, up to and including the eve.
  AFTER: after the sign's time, up to and including it plus 360 minutes. AT: after the sign's time less 120 minutes,
  up to and including the sign. And about the bottom itself: the two hours up to and including the bottom (after its
  time less 120 minutes), and the six hours after it (up to and including its time plus 360 minutes).
- An event is IN if BEFORE and AFTER each hold 8 such reports or more: 19,111 events (970; 3,412; 10,111; 4,618).
  For the figure E it must also have 3 or more in AT (18,971 events); for the figure F, of any event, 3 or more in
  the two hours up to the bottom and 8 or more in the six after it (19,079).
- A GUST REPORT: a usable report with a mean speed whose wind group carries a gust (as in 24015G27KT). The reports
  are read again by this study's program as the other studies read them, and the program stops unless times,
  directions and speeds are the same one by one.
- A ROW: a report with a mean speed standing in a window of an event. A report that stands in windows of two events
  is a row of each. (By my checker's count 534 reports are AFTER of one very low or low event and BEFORE of
  another, of some 51,700 rows a side; 3 and 4 are rows twice on one side. Harmless.)
- THE STRATUM of a report: its airfield; the half-year of its own date (April to September; October to March); the
  DIRECTION its wind blows from, in the tens of degrees the report gives (36 directions; a calm and a variable wind
  together a 37th class); and the class of its mean speed (single knots from 0 to 24; 25 to 26; 27 to 29; 30 or
  more). 11 x 2 x 37 x 28 strata, of which 18,801 hold a report.
- THE LIKE-WITH-LIKE DIFFERENCE of two sets of rows, a and b: in each stratum that holds rows of both, the share of
  gust reports among the rows a less the share among the rows b; the strata combined with the weights n_a x n_b /
  (n_a + n_b); told in REPORTS IN 100. Nothing is taken from "the usual share" of other weather: the rows after a
  turn are set against the rows before it, in the same kind of wind at the same airfield.
- WHAT WINDS THE FIGURE SPEAKS FOR (from counts of rows alone, `out/count.out`): of D_low's weight 60 in 100 lies on
  rows under 12 knots, where gust reports hardly occur (25 on 12 to 16 knots; 11 on 17 to 21; 4 on 22 or more). Of
  the weight at 12 knots or more, 62 in 100 lies on winds from 200 to 250 degrees, 13 on 150 to 190, 15 on 260 to
  280, and 5 on winds from 290 round to 040. The figure sets south-westerly winds after the turn against
  south-westerly winds before it.
- THE YEAR. The sides are compared within strata, not within events, so a year's way with gust reports is not taken
  out by construction (with no barometer the years run from 78 to 156 gust reports for every 100 that the strata's
  all-weather shares would give, by my checker's count); the redrawing of the years carries it in the range. Whether
  it leans the figure is not shown either way.

## The figures

- **D_low**: the like-with-like difference, rows AFTER less rows BEFORE, of the IN events with a VERY LOW or LOW
  bottom. **D_verylow**, **D_mid**: the same for one class.
- **E_low**: rows AFTER less rows AT, of the very low and low events that are in for E.
- **F_low**: the rows of the six hours after the bottom less the rows of the two hours up to it, of the very low and
  low events that are in for F. (The bottom is known for the bottom only afterwards: a description, not a
  forecast.)
- **K**: very low and low less middling. In each stratum that holds rows of all four kinds (AFTER and BEFORE of the
  very low and low; AFTER and BEFORE of the middling): (share AFTER less share BEFORE of the very low and low) less
  (the same of the middling); the strata combined with the weights 1 / (1/n + 1/n + 1/n + 1/n) of the four counts.
- **Ranges**: 2,000 redrawings with replacement of the 312 months of the record, and again of the 26 years; each
  row goes with the month and year of its event's sign; every figure is made anew in each redrawing; the middle 95
  in 100 of each (numpy's percentile at 2.5 and 97.5); THE RANGE runs from the lower of the two lower ends to the
  higher of the two upper ends; CLEAR means the range does not reach nought. The draws are the other study's:
  `default_rng(20261220).multinomial(312, [1/312] * 312, size=2000)` and
  `default_rng(20261221).multinomial(26, [1/26] * 26, size=2000)`.
- Floor: a figure is given only if it rests on at least 300 events; a line whose figure is under the floor is NOT
  SCORED. (No line is: the smallest class has 970 events.)
- Two programs agree on a figure if value and both ends of the range are the same to two decimals; a difference in
  the second decimal that leaves a verdict unchanged is told and settles nothing; one that changes a verdict makes
  the line NOT SETTLED.

## Lines (fresh ground: chances as first put, set again after the first mend and after the table of directions)

- **L1.** D_low is above nought and clear. Chance 0.55.
- **L2.** D_verylow is above nought and clear. Chance 0.45. (Hangs on L1: one forecast with it; my tally enters L1
  and flags L2.)
- **L3.** E_low is above nought and clear: gust reports more frequent in the six hours after the first rise than in
  the two hours up to it. Chance 0.30.
- **L3b.** F_low is above nought and clear: more frequent in the six hours after the lowest reading than in the two
  hours up to it. Chance 0.50.
- **L4.** K is above nought and clear. Chance 0.40.
- **L6.** D_mid is above nought and clear. Chance 0.45.
(The first draft's L5, a plain count of events with a gust report, is gone from the lines: see the foot. The
chances were not changed at the second mend: with the ten degrees in the stratum nothing seen gives a figure away.)

## The checks that decide (for every figure a sentence rests on)

Each is made for D_low, D_verylow, D_mid, E_low, F_low and K alike; "its sign" is the sign of the figure itself:
- **(a) every half-day counted once**: each row weighted by one over the number of events of every class, in or not,
  whose sign fell in the same block of the record from 00 to 12 h or from 12 to 24 h, universal time; shares and
  stratum weights are then sums of weights. The figure must keep its sign and be clear.
- **(b) every airfield weighted alike**: the figure made for each of the eleven airfields by itself (Norwich among
  them), and the eleven averaged; in each redrawing the eleven are made anew and averaged (an airfield with no
  figure in a redrawing is left out of that redrawing's mean); clear by that range, with the sign of the whole.
- **(c) each airfield left out in turn**: the figure on the other ten is clear, with the same sign, all eleven
  times.
- **(d) the airfields one by one**: of the airfields whose own figure rests on 300 events or more (for K: of the
  very low and low), at least four fifths, rounded up (eight of ten; nine of eleven), have a figure of the same sign
  as the whole, and none of them is clear the other way. (At the true turns: ten airfields for D_low, E_low, F_low
  and K, all but Norwich; eleven for D_mid; none for D_verylow, for which (d) is void and told as such.)
- **(e) the eight airfields other than Newcastle, Leeds Bradford and Liverpool, taken together**: the figure is
  clear, with the same sign. (Named now, from the other study's result for the mean wind.)

## How the lines will be read

A sentence is told only if its figure is clear AND all five checks pass for it (four for D_verylow). If the figure
is clear and a check fails, the sentence is NOT told; what is told is the figure, its range, and which check failed
and what that means ("it is not clear when every half-day is counted once"; "it is one airfield's doing: without X
it is not clear"; "it is the three airfields'": and so on). If a figure is not clear: "these reports cannot tell",
with the largest size its range allows. Never "no difference".

- D_low above nought, clear, checks passed: "In a wind of the same mean speed from the same direction (to ten
  degrees), gust reports at these airfields were more frequent after a low barometer's first rise than before its
  turn." Below nought, clear, checks passed: "... were less frequent after ... than before".
- The size is told in reports in 100 beside the share before, both as the strata's weights give them (the program's
  "gust reports in 100: x against y").
- The sentence on D_low carries where its weight lies: chiefly south-westerly winds (of the weight at 12 knots or
  more, 62 in 100 on winds from 200 to 250 degrees, 5 in 100 from 290 round to 040), and three fifths of all the
  weight on winds under 12 knots. The page does not say that FitzRoy's squalls from the north-west were tried.
- THE DEPTH. "After a LOW barometer" is said only if K is clear, with its checks, on the side of D_low. If D_low and
  D_mid are both clear with their checks on one side and K is not clear with its checks: "after a turn of the
  barometer, whatever its depth". If D_low is clear with its checks and D_mid and K are not clear: "after a bottom
  of 995 hPa or lower; whether more so than after a middling bottom these reports cannot tell", with K's range. In
  every case not named, "after a bottom of 995 hPa or lower" is said, and K is told with its range and its state.
- If D_low is not clear while D_mid or K is clear with its checks: the figure that is clear is told in its own words
  ("after a middling bottom ..."; "the change at the turn was larger after low bottoms than after middling ones"),
  and nothing is said of the saying.
- "Squalls expect" (still to come when the rise is seen): E_low above nought, clear, checks passed: "gust reports
  were more frequent after the first rise than at it". E_low below nought, clear, checks passed: "gust reports were
  fewer after the first rise than in the two hours up to it: by the time the barometer has risen 2 hPa the gustiest
  hours are past". Not clear: cannot tell, with the range.
- F_low above nought, clear, checks passed: "gust reports were more frequent in the six hours after the lowest
  reading than in the two hours up to it". Only if E_low is below nought and clear with its checks is added: "a rise
  of 2 hPa is seen too late to give warning of them". If E_low is not clear: "whether the first rise still gives
  warning these reports cannot tell", with E_low's range. F_low below nought, clear, checks passed: "gust reports
  were fewer in the six hours after the barometer's lowest reading than in the two hours up to it". (All of F is a
  description: the bottom is known only afterwards.)
- The very low: the same sentences on D_verylow for bottoms of 982 hPa or less, with checks (a), (b), (c), (e).
- WHAT A WATCHER WOULD HAVE FOUND (printed, no line; IN PART SEEN): D0_low, the same like-with-like difference
  WITHOUT the direction in the stratum. It is told beside D_low as what stood in the reports at equal mean wind
  whatever the direction, with the table of directions and what the swing alone would give.
- The ranges answer for these eleven airfields in other years, not for other airfields; the page says so.
- If my verdict on a line or a check and my checker's differ, it is told as NOT SETTLED, with both figures.

## Printed beside (promised now, not scored)

For each class and for the finer bands of the bottom (970 hPa or less; 971 to 982; 983 to 989; 990 to 995): the
events; D, E and F with ranges; the two shares behind each; the number of strata and of rows. D0 (without the
direction) for each class. All five checks for all six figures, with every airfield's own figure. D_low, E_low,
F_low and D_mid: for Newcastle, Leeds Bradford and Liverpool together; by half-year; for 2000 to 2012 and 2013 to
2025; for signs before and after noon; by how sharp the turn was (the sign under 2 hours after the bottom; 2 to 4;
over 4); with falls of 8 hPa or more only. Where the weight of D_low lies, by band of the mean speed and by twelfth
of the compass. D_low and D_mid, each with its range, on the rows of 12 knots or more, of 17 knots or more, and
under 12 knots; and on the rows from 150 to 200 degrees, from 210 to 250, from 260 to 280, and from 290 round to
040. The plain shares of gust reports among the rows BEFORE, AT and AFTER, and the plain share of events with a gust
report BEFORE and AFTER (which leans by +1.0 event in 100 where nothing is there: the daily round). The curve: hour
by hour from 12 hours before the bottom to 12 after, the plain share of gust reports and the mean of (gust flag less
the all-weather share of the report's stratum), for the very low and low and for the middling; and the same about
the sign.

## Made-up worlds (the program must pass them before the real figures are made)

PART ONE: the real gusts of each airfield beside the turns of its barometer 365 k days away (k from 1 to 10 either
way, each with a week added or taken off: sixty worlds), where a turn can tell nothing. A turn moved past the ends
of the record or into a year not used is dropped.
- **W0.** For each of the six figures: the range holds nought in 54 or more of the 60 worlds (under 56 is chased),
  and the mean of the sixty values lies within three of its standard errors (beyond two it is chased).
- **W1, squalls planted.** Every report whose running number at its airfield (counted from nought over all its
  reports with a mean speed, used years or not, in order of time) is a multiple of ten, and which stands in the six
  hours after the sign of a very low or low event, is made a gust report. D_low and E_low must each rise by 8.5 to
  10.5 reports in 100 in every world (ten, less those that were gust reports already, give or take the chance share
  of multiples of ten among a world's rows), D_low must be clear in every world, and D_mid must not move by more
  than 0.3.
- Printed, no mark: with one report in 100 planted, in how many worlds D_low is clear, plainly and with every
  half-day counted once; and how often L1 and each check pass where nothing is there. (For that print, a shifted
  world leaves few airfields with 300 events, so (d) is taken of the ten airfields with the most events, counted as
  above nought.)

PART TWO: the TRUE turns with MADE-UP gusts. Every report's gust flag is drawn anew, with the chance of the
all-weather share of gust reports in its stratum (where a stratum has fewer than 20 reports of the used years: the
share of its direction and speed class over both half-years; where that has fewer than 20: of its speed class at
the airfield). Such gusts know the wind's speed and direction and nothing of the barometer; the speeds and
directions of the true windows have been seen in the other study; no real gust is read beside a turn, except as one
of the reports of its stratum's all-weather share (2.5 in 100 of all reports are rows of the very low and low; 9.5
in 100 at 17 knots or more, by my checker's count). Twenty draws of each kind.
- **W3, nothing planted**, and **W4, a gustier weather about every turn, alike before and after** (the chance times
  1.5, at most 1, for every report standing in any window of any event). In both the mean of every figure is nought
  by construction, since a gust is drawn with the chance of the report's own stratum: they try the ranges and the
  program at the true windows, and W4 that a level of gustiness common to both sides cannot move the figure; they
  do NOT try whether the strata are fine enough. Marks: for each of the six figures in W3, and for D_low in W4, the
  range holds nought in 17 or more of the 20 draws and the mean lies within three of its standard errors. Printed:
  D0_low in the draws of W3.
- **W5, a difference planted.** 3 in 100 added to the chance (at most 1) of every report in the six hours after the
  sign of a very low or low event. What the planted chances give without drawing (the figure made with the chance
  in place of the flag) must lie between 2.5 and 3.0; the mean of the twenty draws must lie within three of its
  standard errors of that; and D_low must be clear in every draw.
- **W6, whether the strata are fine enough, by the hour.** The chance of each report is that of its stratum times
  what the 3-hour block of the day commonly adds at that airfield, in that half-year and band of the mean speed
  (under 12 knots; 12 to 16; 17 to 21; 22 or more): gust reports counted over gust reports expected from the
  strata's shares, among the reports of the used years. The six figures are made with that chance in place of the
  flag (their mean over all drawings); each must lie within 0.10 of nought. (The direction cannot be tried finer:
  a report gives no finer direction than ten degrees.)

What the tries showed (`out/first-worlds.out`; `out/twelfth/`; `scratch/lean_k.out`; `out/worlds.out`):
- THE FIRST DRAFT'S PROGRAM (the anomaly without the direction), sixty worlds: its chief figure sat at nought
  (-0.01; spread 0.21), as my checker's own program found too. Its plain count of events leaned +0.97 in 100 with
  nothing there (the daily round) and is gone from the lines. Two of its pass marks were wrong by my arithmetic:
  "every tenth report, the 1st, 11th, ..." of a window of twelve is two in twelve (the figure rose by 15.6 to 16.0
  where I had asked 8.5 to 10.0); and the world I had called "the confound alone" drew its gusts from the program's
  own usual share, so that it could not fail for the reason it was there, while its allowance (0.6) was tighter than
  the noise of its own drawing (changes from -0.77 to +0.70). Both worlds were replaced.
- THE ONCE-MENDED PROGRAM (twelfths of the compass in the stratum; its outputs are kept in `out/twelfth/`). First
  try: every mark passed but one. W1's band, which I had set at 8.0 to 10.0, was missed by E_low in one world of
  sixty (10.01): I had not allowed for the chance share of multiples of ten among a world's rows. The band became 8.5
  to 10.5, and the program prints that the first form is not met. In the twenty draws of W3, K leaned -0.09 (2.1 of
  its standard errors); chased on sixty other draws it stood at +0.02 (0.8). (My checker has since shown that the
  chase was needless: in W3 every mean is nought by construction.) Second and third runs: every mark passed, the two
  the same to the last digit.
- WHAT MY CHECKER THEN FOUND (check-self-68), from speeds and directions and from made-up gusts: inside a twelfth of
  the compass the rows after the turn stand 1.7 degrees further round than the rows before (3.4 at 17 knots or
  more), and with gusts drawn as is usual for the wind's TEN degrees the once-mended D_low stood at -0.22 (range
  -0.32 to -0.14) with nothing there, D_verylow at -0.42, E_low at -0.13, F_low at -0.19; by airfield from -0.88
  (Newcastle) to +0.77 (Stansted). My W3 and W4 could not show it. So the direction went into the stratum in tens
  of degrees, which is as fine as a report gives it.
- THE TWICE-MENDED PROGRAM (`out/worlds.out`): every mark passed at the first try. W0: the ranges hold nought in 56 to 60 of the
  60 worlds; D_low has a spread of 0.16 over the worlds and a range 0.59 wide. W1: D_low rose by 9.40 to 9.89 and
  E_low by 9.40 to 10.11. W3: the ranges hold nought in 18 to 20 of the 20 draws. W4: in 17 of 20, the mark itself;
  sixty other draws of the same kind gave 58 of 60 (`scratch/cover_w4.out`), so the 17 was chance. (In those sixty
  D_verylow stood at +0.17, 2.5 of its standard errors: chance too, since every mean in W4 is nought by
  construction.) W5: the planted chances give 2.94 without drawing; the twenty draws have 2.97 on the mean (0.7 of a
  standard error off) and are all clear. W6: D_low -0.01, D_verylow +0.09, D_mid -0.00, E_low -0.02, F_low -0.01, K
  -0.03: the hour of the day does not lean the figures (the very low comes nearest the mark of 0.10). The
  twice-mended program gives the figures my checker laid down for the three named worlds: 93 figures, none
  differing (`scratch/hold_g221.out`). A dress rehearsal on the barometer four years away runs from end to end
  (`out/rehearse.out`).
- What the figures can see: one report in 100 planted after the sign was clear in D_low in 60 of 60 worlds, and
  with every half-day counted once in 60 of 60. Where nothing is there, L1 held in 3 of 60 worlds, and L1
  with all five checks in 1; check (d) alone passes in 7 of 60, which is why it does not stand alone.

## Rules

- One program, `src/squall.py`, modes `count`, `worlds`, `rehearse K` (everything the real mode prints, on the
  barometer K years away; K not nought), `real`. The checker scores the locked sheet by a program of its own written
  from these words (and the other sheet's, for the events).
- Before the lock: the twice-mended program is held to the figures my checker laid down for three named made-up
  worlds with the ten degrees in the stratum (its `g221.out`: the six figures with ranges and the five checks on
  D_low); the saved outputs of count and worlds are held against what this sheet says of them.
- THE FIRST POST after the real run is a list: each line HELD or FAILED with its figure and range, and each check
  PASSED or FAILED. No reading. The reading waits for the checker's scoring and attack and for my own splits.
- After the scoring: every printed-beside table is read before anything is written. A verdict carries "gust
  reports", "at these airfields", "in a wind of the same mean speed from the same direction", for which six hours,
  and what winds the figure speaks for.

## What was changed in the first mend (after reader-1.txt, reader-2.txt, reader-3.txt and check-self-67)

1. THE DIRECTION OF THE WIND is in the stratum (all four readers). The first draft took off a "usual share" by
   airfield, half-year, 3-hour block and speed, and printed a correction "for its quarter" beside; my checker showed
   from gusts alone that the direction moves the share by tens in 100 at equal speed, and that the correction mended
   a fifth of it.
2. THE FIGURE is no longer an anomaly from an all-weather usual share but a like-with-like difference between the
   rows after and the rows before (all three fresh readers): if the weather about a turn is gustier than usual on
   both sides alike, an anomaly leans towards the windier side; a direct difference within speed and direction
   cannot. W4 tries exactly that. The 3-hour block is out of the stratum (at equal speed it matters little; W6 now
   tries it); thin cells and "the event's own reports in the usual share" are no longer a question.
3. K compares the two classes within the same strata, so that the windier class has no more room to show a
   difference (readers 2 and 3); "after a LOW barometer" now needs K (all three).
4. A failed check now withholds the sentence (all three); the checks are five, defined to the letter, and made for
   every figure a sentence rests on (checker); (d) can no longer pass with an airfield clear the other way; (e)
   names the eight other airfields now (reader 1, checker).
5. A line counted from the bottom itself, F_low, is added and priced (checker); the sentences for each state of
   E_low and F_low are written (readers 2 and 3).
6. The plain count of events with a gust report (the first draft's L5) is printed, not scored: it would hold from a
   stronger mean wind alone, and it leans by the daily round (all four).
7. The worlds: W1's plant and band from arithmetic; the first draft's W2 replaced by worlds at the true turns with
   made-up gusts; W0's mark raised from 52 to 54 of 60, with "under 56 is chased".
8. The definitions the first draft had by pointing at the other sheet are written out here (the windows, the range
   and its level, the half-day weight, what makes two programs agree); what is not tested is listed.
9. The chances were set again: L1 from 0.70 to 0.55 (the question is narrower: same direction), L2 0.60 to 0.45,
   L3 0.35 to 0.30, L4 0.45 to 0.40, L6 0.55 to 0.45; L3b new at 0.50.
Not taken: a speed class from "a wind the squall cannot move" (reader 1): it is named above as a limit instead.

## What was changed in the second mend, before the lock (after check-self-68)

1. THE TEN DEGREES. The stratum holds the wind's direction as the report gives it, in tens of degrees, in place of
   the twelfth of the compass: see "What my checker then found". The worlds were run again from the beginning.
2. What W3 and W4 can and cannot show is said; W6 (by the hour) is added as the one trial of a finer cell that is
   left; W5 is marked against what its planted chances give without drawing.
3. The sentence about the year is replaced: it said that the difference is not touched by a year's way with gust
   reports, which does not follow, since the sides are compared within strata and not within events.
4. Sentences for four states that had none (D_low below nought and the depth; K clear with a failed check or on the
   other side; F_low below nought; D_low not clear while D_mid or K is).
5. "A rise of 2 hPa is seen too late" now needs E_low below nought and clear with its checks.
6. Check (d) is in words that fit any number of airfields; (b) and W1's running number are spelt out.
7. What winds the chief figure speaks for is on the sheet, with the sentence the page must carry; D_low on the rows
   of 12 knots or more, and by band of direction, is promised with ranges. "Quarter" became "direction".
