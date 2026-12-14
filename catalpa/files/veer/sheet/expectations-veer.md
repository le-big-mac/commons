# "A veering wind indicates fair weather, a backing wind foul weather": a test on English airfields' weather reports

Written on 13 December 2026 before any turn of the wind was set beside rain; mended once after three fresh readers
and my checker read the first draft (kept as `sheet/first-expectations-veer.md`; their lists are in `readers/` and in
the checker's report check-self-54). Nobody has read it as mended. FRESH ground as to the turning of the wind;
FAMILIAR as to the reports and the machinery (the same reports were counted today for "Rain before seven, fine by
eleven" and "When the rain is from the east").

## The saying, and the senses in which it could be true

H. H. C. Dunwoody, Weather Proverbs (Washington, 1883): "A veering wind indicates fair weather, a backing wind foul
weather." R. Inwards, Weather Lore (London, 1869), gives it to Fitzroy: "The veering of the wind with the sun, or, as
sailors say, right handed, prognosticates drier or better weather, the backing of the wind against the sun, or left
handed shifting, indicates rain, or more wind, or both together." A wind VEERS when its direction turns clockwise
(south to west to north); it BACKS when it turns the other way. I found no test of the saying
(`sheet/prior-search.txt`: three queries; two books read at their passages; not a survey).

The lore itself gives TWO reasons the saying could hold, and its own limits:

- Fronts. Dunwoody: on the approach of a depression "the wind backs to south", and as it passes "the wind gradually
  veers to southwest and west".
- The daily round. Inwards: "If wind follow sun's course expect fair weather." Dunwoody: "This 'veering with the
  sun' ... is the ordinary diurnal variation of the wind, which in this country is very obvious with the shallow
  gradients of an anticyclone." On a settled day the wind veers by morning and backs by evening; so a veer before
  noon marks a settled day whatever comes of fronts, and a backing in the evening marks one too.
- Against the saying, in the same books: Dunwoody, of the left-hand side of a depression: "the wind will back right
  round from south through east to north and northwest ... when the clouds begin to break and the weather to clear."
  Inwards, page 53, from Fitzroy: "The wind usually turns from north to south, with a quiet wind without rain, but
  returns to the north with a strong wind and rain."

The senses tested:

- (i) The contrast the saying makes: when it has been dry for three hours, rain comes sooner after the wind has
  backed than after it has veered: all hours together (F1), and in the dead of night, where the daily round is
  least (F1n).
- (ii) Each half against a wind that has not turned, at the same strength of wind (F2, F3).
- (iii) The turn against the place. Backing brings the wind into other points than veering does, and rain depends
  on the point. Does the turn tell anything that the wind's direction NOW does not (F5)?
- (iv) The clearing: when rain has stopped within the last three hours, it stays away more often after a veer (C1).
- (v) "Drier or better": when it is raining, fewer wet hours follow a veer than a backing (W1), than a steady wind
  (W2), and than a backing among winds now in the same direction (W3).

"Foul" here is rain only. Nothing is asked about the strength of the wind to come ("or more wind").

## The data (fixed now; nothing new is fetched)

- The reports on this machine since this afternoon: thirteen English airfields, 2000 to 2025, from the Iowa
  Environmental Mesonet's archive (`~/seven/data/raw`, the same 338 files, held to the fingerprint sealed with the
  east-wind study). Heathrow's 10 and 11 March 2015 (civil days) are left out, as before.
- TIME, USABLE, WET (falling water of every kind: a counted group of `wxcodes` containing any of
  `RA DZ SN SG PL GR GS IC UP`; groups beginning `VC`, `RE`, `DR`, `BL` not counted) and the WIND (the token after the
  time group, after `AUTO` or `COR`; a direction of 001 to 360 and a speed in knots, or `VRB`, or calm, or no group)
  are read exactly as in the sealed east-wind sheet (`~/east/sheet/expectations-east.md`), by its program's own
  functions.
- A LOOK: for each airfield and each clock hour (universal time), the first usable report of that hour, at time t.
- The wind THEN: the usable report nearest to t - 180 minutes and within 20 minutes of it (of two equally near, the
  earlier).
- The TURN of a look: defined only if the report at t and the report then both give a direction and a speed of 4
  knots or more. It is the direction now less the direction then, taken the shorter way round, positive clockwise.
  A difference of exactly 180 has no sense and is set aside. BACKED: -30 or beyond. VEERED: +30 or beyond. STEADY:
  from -10 to +10. SLIGHT: more than 10 and less than 30 either way; it belongs to none of the three.
- The hours after a look: hour k is the 60 minutes after t + 60(k - 1), up to and including t + 60k. An hour is wet
  if any usable report in it is wet. A look is COMPLETE if each of the hours 1 to 12 holds a usable report (complete
  through 24 hours, for the reckonings that need it, if each of the hours 1 to 24 does).
- The three hours before a look: from t - 180, itself included, to just before t.
- A DRY LOOK: complete; the report at t is dry; the three hours before hold at least 5 usable reports, all dry. Its
  outcome is **rain12**: 1 if any of the hours 1 to 12 is wet, else 0.
- A JUST-DRY LOOK: complete; the report at t is dry; at least one usable report of the three hours before is wet.
  Its outcome is rain12 too.
- A WET LOOK: complete; the report at t is wet. Its outcome is **w12**: the number of wet hours among hours 1 to 12.
  (A look that is dry at t with fewer than 5 usable reports before it, none wet, is of no kind.)
- A station-year is USED if each of the eight STRETCHES of the day (00 to 02 h, 03 to 05, and so on, universal time)
  has at least 300 complete looks in it; a station is KEPT if at least 10 of its years are used. Fixed once from the
  real reports. EVERY FIGURE IS RECKONED ON THE LOOKS OF THE USED YEARS OF THE KEPT STATIONS. Counted before the
  seal, with no turn set beside rain (`out/looks-by-year.out`): eleven of the thirteen are kept (not Exeter, not
  Southampton), with 2,064,578 looks in their used years: 1,449,647 dry, 269,473 just dry, 240,466 wet, 104,992 of
  no kind; 1,933,785 are complete through 24 hours.
- A look belongs to the calendar month and year of t, to its hour of the day (0 to 23, universal time) and its
  stretch, to its half-year (April to September; October to March), and to a class of the speed now (4 to 6 knots;
  7 to 9; 10 to 14; 15 or more).
- Floor, for the reckonings beside and the thin classes: a figure is given only if each of its two classes has at
  least 2,000 looks of the kind it needs in all, and at least 100 at each of 6 airfields; otherwise counts only.
  It can be checked only at the scoring (to count backed wet looks before the seal would set a turn beside rain).

## The figures

Every difference below is reckoned within strata: inside each stratum the two classes' means are taken, and the
strata are combined with the weights n_1 x n_2 / (n_1 + n_2) (a stratum that lacks either class has no weight; the
page prints how many carry weight). The two WEIGHTED means so made are what the page quotes beside each difference;
the plain means of all looks of a class together are printed apart and are not the scored figures.

- **F_BV**: dry looks; the share with rain12 after BACKED less the share after VEERED; within airfield, month of the
  year and hour of the day. **Q_BV** is the ratio of those two weighted shares. **F_night**: the same on the looks of
  03 to 05 h only.
- **F_BS** (BACKED less STEADY) and **F_VS** (VEERED less STEADY): dry looks; within airfield, month of the year,
  hour of the day AND the class of the speed now. (In these reports the steady wind is the strong wind; without the
  speed these two would set light winds against strong ones.)
- **F_dir**: dry looks; BACKED less VEERED within airfield, half-year, hour of the day AND the direction now in
  tens of degrees (a direction that is not a whole ten is counted with the next ten above). It asks whether the turn tells more than where the wind stands. **F_then**: the same with the
  direction THEN in place of the direction now (printed, not scored; it is read with F_dir).
- **C_VB**: just-dry looks; the share with rain12 after VEERED less the share after BACKED; within airfield, month of
  the year and hour of the day.
- **G_VB**: wet looks; the mean of w12 after VEERED less the mean after BACKED; within airfield, month of the year
  and hour of the day. **G_VS**: VEERED less STEADY, with the class of the speed now added to the strata.
  **G_dir**: VEERED less BACKED within airfield, half-year, stretch of the day and the direction now in tens.
- **Ranges**: 2,000 redrawings with replacement of the 312 calendar months (a month with all its airfields is one
  unit), and again of the 26 years; the middle 95 in 100 of each; every figure reckoned anew in each redrawing. THE
  RANGE OF A FIGURE runs from the lower of the two lower ends to the higher of the two upper ends, so a difference
  is CLEAR only if neither way of redrawing lets it reach nought. Generator: numpy's `default_rng(20261216)` for
  months, `(20261217)` for years.

## Lines (first chance; then the final chance: on fresh ground 0.10 off a first chance from 0.50 to 0.80; the chances were set again after the readers)

- **F1** (sense i). F_BV is above nought and so is the lower end of its range. First 0.80, final 0.70. My reasons:
  ahead of a depression the wind backs; and before noon a veer marks a settled day.
- **F1n** (sense i, the fronts alone). F_night is above nought, the lower end of its range too. First 0.65, final
  0.55.
- **F2.** F_BS is above nought, the lower end of its range too. First 0.60, final 0.50.
- **F3.** F_VS is below nought, the upper end of its range too. First 0.35, final 0.35. Against it: behind a cold
  front the wind has veered and showers follow.
- **F4.** Q_BV is at least 1.25. First 0.30, final 0.30. A guess at a size; a turn of three hours is mostly wobble.
- **F5** (sense iii). F_dir is above nought, the lower end of its range too. First 0.45, final 0.45.
- **C1** (sense iv). C_VB is below nought, the upper end of its range too. First 0.45, final 0.45. Against it: the
  showers behind a front.
- **W1** (sense v; IN PART SEEN: today's count showed rain on south and south-east winds to last longest and on west
  and north-west winds least, and my checker's count of the wind alone shows backed winds standing in the first
  pair 32 times in 100 against 18.5 of the veered, veered winds in the second 39 against 23; the place alone makes
  this line likely). G_VB is below nought, the upper end of its range too. 0.80, with no tenth off.
- **W2** (in part seen, for the same reason). G_VS is below nought, the upper end of its range too. 0.60.
- **W3** (sense v, the turn beyond the place). G_dir is below nought, the upper end of its range too. First 0.60,
  final 0.50.

## Printed, not scored; none of these is brought in afterwards to rescue a line

- The plain shares with rain12 and the plain means of w12 for each class (BACKED, VEERED, STEADY, SLIGHT, no turn)
  and each kind of look, all looks of the class together, with their counts.
- **F_BV for each of the eight stretches of the day, with its range** (its reading is fixed below), and within each
  class of the speed now.
- F_then with its range; F_BS, F_VS and G_VS reckoned WITHOUT the speed in the strata, to show what the speed does.
- By the size of the turn, nine classes (-90 or beyond; beyond -50 to above -90; -30 to -50; SLIGHT backing; STEADY;
  SLIGHT veering; +30 to +50; beyond +50 to below +90; +90 or beyond): looks of each kind, the share with rain12,
  the mean of w12.
- From which quarter to which: the sixteen pairs of the quarter then and the quarter now (as the east sheet cuts
  them: north above 315 or to 045, east to 135, south to 225, west to 315): dry looks and the share with rain12;
  wet looks and the mean of w12.
- The same lines with: rain within 6 hours, and within 24 (looks complete through 24 hours), in place of 12; the
  turn over 6 hours in place of 3 (the report then within 20 minutes of t - 360; the dry stretch still three
  hours); the turn reckoned as the sum of the steps from report to report over the three hours (no turn if any
  report between lacks a direction or is under 4 knots); a LASTING turn (the three hours to t and the three hours
  before them each turned 20 degrees or beyond in the same sense: backed, veered; steady if both are within 10); no
  floor on the wind's speed, and a floor of 8 knots; WET as rain or drizzle only; a turn of 40 or beyond, and of 60
  or beyond, in place of 30; **an hour after a look counted wet also when a usable report in it carries a group of
  recent rain, drizzle, snow or the like**, since a shower between two reports leaves only that. The group is read
  from the report's own text (a token of letters beginning `RE` and naming a kind of falling water: `RERA`,
  `RESHRA`, `RESN` ...), because the archive's `wxcodes` column carries none. Airfields differ much in how often
  they send it (from 222 reports at Leeds Bradford to 14,178 at Birmingham), so this reckoning is uneven.
- By half-years; airfield by airfield.
- Fitzroy's own case ("if in unsettled weather the wind veers from south-west to west or north-west at sunset,
  expect finer weather for a day or two"): looks at 15 to 20 h (which stands for sunset the year round), wet or
  dry, complete through 24 hours, with the wind then between 200 and 240 and the wind now between 250 and 330: the
  share with no wet hour in hours 1 to 24, beside looks of the same hours whose wind then was between 200 and 240
  and is so still. "In unsettled weather" is not in the look.

## Reading rules (fixed now)

- A difference is CLEAR if its range does not hold nought. The least size worth the name is 0.02 for the shares (2
  looks in 100) and half an hour for w12. A line that holds with a difference under the least size is told as
  holding "by less than I had called worth the name". A not-clear difference whose whole range lies within the
  least size of nought is told as "no more and no less"; any other not-clear difference as "these reports cannot
  tell", with the range. Every ratio or share told as a finding carries its range. Nothing here says why.
- **F1** holds: "when it had been dry for three hours, rain came within 12 hours more often after the wind had
  backed than after it had veered: [the two weighted shares], taking all hours together". Clear and below nought:
  "less often".
- **The hours.** F_BV is printed for each stretch of the day. If it is clear and above nought in both stretches from
  06 to 11 h and clear and below nought in both from 18 to 23 h, the page says: "the difference changes sign with
  the hour: that is the wind's daily round on settled days (a veer by morning, a backing by evening), not the
  passing of fronts". If it is above nought in all eight and F1n holds: "it holds at every hour". Otherwise the
  eight figures are told as they are. **F1n** holds: "in the dead of night, where the wind's daily round is least,
  the backed wind was still the worse news". F1 holding with F1n not: "all hours together the saying holds; without
  the daily round it is not shown".
- **F2 and F3**, each of F_BS and F_VS being clear above nought (+), not clear (0) or clear below (-):
  (+, -) "both halves hold: against a steady wind of the same strength a backed wind is worse news and a veered
  wind better". (+, 0) "backing is a warning; of veering" then the not-clear sentence. (0, -) "veering is a comfort;
  of backing" then the not-clear sentence. (+, +) "a wind that has turned, either way, is worse news than a steady
  one of the same strength". (-, -) "a wind that has turned, either way, is better news than a steady one of the
  same strength". (-, +) "against a steady wind the saying is turned round". (0, 0) the not-clear sentence for
  each. (0, +) "veering is a warning; of backing" then the not-clear sentence. (-, 0) "backing is a comfort; of
  veering" then the not-clear sentence. In the two "either way" cases the saying's two halves rest on F1 alone.
- **F4**: the page gives Q_BV with its range and what I had guessed. If F1 fails, F4 says nothing and is told so.
- **F5 with F_then.** F_dir and F_then both clear and above nought: "the turn tells more than either place, where
  the wind stands and where it stood". F_dir's whole range within 0.02 of nought and F_then clear: "it is the place
  the wind has come to, not the turn". F_then's whole range within 0.02 of nought and F_dir clear: "it is the place
  the wind has left". Otherwise: "these reports cannot tell the turn from the place", with both ranges. F5 holding
  while F1 fails is told as it is: "among winds from the same direction the backed wind was the worse news, though
  not all winds together".
- **C1** holds: "when rain had stopped within the last three hours, it came back within 12 hours less often after
  a veer than after a backing". Clear and above nought: "more often".
- **W1** holds: "when it was raining, fewer wet hours followed a veer than a backing: [the two weighted means]".
  **W2** likewise against the steady wind of the same strength. **W3** holds: "and that is more than the place:
  among winds now in the same direction the veered wind's rain was sooner over". W1 holding with W3 not clear:
  "whether that is the turn or only where the wind stands, these reports cannot tell"; with G_dir's whole range
  within half an hour of nought: "that is where the wind stands, not the turn".
- **Recent rain.** If F1, C1 or W1 holds as scored and does not hold in the reckoning that counts the groups of
  recent rain, the page says of that line: "it may rest on showers that fall between two reports".
- "When it had been dry" means three dry hours; "rain" means falling water of every kind.

## Made-up worlds, run by the scoring program before any real turn is set beside rain (fixed seeds; 600 worlds each)

Reports at 20 and 50 minutes past every hour for 26 years at four stations. ONE WEATHER FOR ALL STATIONS: the wind's
direction and the spells of rain are drawn once; station k sees the wind and the spells k hours later, and its
wind with a wobble of its own (-10, 0 or +10 added afresh at each report; directions are given in whole tens). Each
station loses 3 reports in 100 at random, and station 4 loses all reports of two whole years. The speed is 10 knots
unless said. Spells begin at a rate of 0.6 a day, with lengths from an exponential law of mean three hours, unless
said. In the worlds the ranges come from 400 redrawings of months and 400 of years. A range "holds" a value if the
value lies inside it. A TRUTH is the mean of the figure over 77 further worlds (2,002 years). THE PASS MARK for 600
worlds whose ranges should hold a value 95 times in 100 is 555 to 588 (92.5 to 98 in 100); the misses above and
below, and the counts for each way of redrawing alone, are printed.

- **V1, nothing there.** The common direction walks at random (a step of -10, 0 or +10 each half hour, and a jump
  to a fresh direction once in three days on average). Spells come in regimes: unsettled days (runs of mean 12
  days) have spells at 1.0 a day, the others at 0.2. Rain and wind unlinked. Pass: the ranges of F_BV, F_night,
  F_BS, F_VS, F_dir, C_VB, G_VB, G_VS and G_dir each hold nought in 555 to 588. Printed: how often each line "holds".
- **V2a, the clock alone.** As V1, and on EVERY day the wind veers 60 degrees between 06 and 12 h and backs 60
  between 18 and 24 h, and spells begin twice as often between 12 and 18 h as at other hours. Pass: the plain
  difference of the shares with rain12 (BACKED less VEERED, all dry looks together) is clear and BELOW nought in at
  least 570 worlds (a look that follows the morning's veer has the wet afternoon ahead of it: the plain figure is
  fooled, against the saying); the ranges of F_BV and F_dir hold nought in 555 to 588.
- **V2b, the round of settled days.** As V1, but the daily round of V2a comes only on settled days (half of all
  days, in runs of mean 5 days), on which no spell begins; on the other days spells begin at 1.2 a day; the walk
  goes on under the round on all days. Here the turn does tell the kind of day. The truth of F_BV, and of F_BV in each
  stretch, is taken. Pass: the range of F_BV holds its truth in 555 to 588; the truth of F_BV is
  above nought in the two stretches from 06 to 11 h and below nought in the two from 18 to 23 h (the case the rule
  of the hours is for); printed: how often that rule's first sentence would be said.
- **V3, fronts of known size.** As V1, but in the six hours before each spell the common wind backs by 90 degrees,
  and in the spell's last hour it veers by 90. The truth of F_BV, Q_BV, F_night, C_VB and G_VB is
  taken. Pass: the ranges hold the truth in 555 to 588 each; F_BV is clear and above nought in at least
  594. **V3b** (no pass mark): the same with one spell in three so heralded; printed, how often F1, F1n, F4, C1 and W1 hold.
- **V4, the place and not the turn.** The common wind has a home and no memory: at each half hour it stays (0.9),
  or steps 10 degrees towards 240 (0.04) or away from it (0.02), or jumps to a fresh direction (0.04, of which half
  are drawn near 240, within 60 degrees). What it does next depends only on where it stands. Spells begin four
  times as often while the common wind stands between 120 and 210 (1.4 a day) as otherwise (0.35 a day), whatever
  it did before. Pass: F_BV
  is clear and above nought in at least 570 worlds (the saying "works"); the ranges of F_dir and G_dir hold nought
  in 555 to 588 (and the turn adds nothing to the place); printed: F_then (it should be clear and above nought).
- **V4b, a wind that goes round in a set order** (no pass mark; a truth). It stands in the south
  (mean 12 hours), veers to the west within three hours, stands, veers to the north, stands, then backs by way of
  the west to the south over nine hours. Spells begin four times as often with the wind between 150 and 210. Here
  the turn tells where the wind is going, so F_dir is truly above nought with nothing but the place in the rain.
  Printed: the truth of F_dir and how often its range holds it. It is on the sheet so that F5 holding is read as
  "the turn tells more than the direction now", never as "the turn itself makes the rain".
- **V6, light airs wobble and strong winds rain.** Quiet weather (half of all days, in runs of mean 5 days): 6
  knots, the common direction stepping -20, 0 or +20 at each report, no spell beginning. Disturbed weather: 15
  knots, steps of -10, 0 or +10 one report in four, spells at 1.2 a day. The sense of a turn means nothing. Pass:
  the ranges of F_BS, F_VS and G_VS (with the speed in the strata) hold nought in 555 to 588; F_BV's too. Printed:
  F_BS and F_VS without the speed (both should be clear and below nought: the trap the speed is there for).
- **V5, the definitions,** on hand-made stretches of reports, each with its expected answer: a turn through north
  (350 then 020: +30, veered; 020 then 350: -30, backed); 090 then 270 (no sense, set aside); `VRB` or calm at either
  end, and 3 knots at either end (no turn); turns of 20 and of 25 (slight), a direction of 045; the report then at
  21 minutes from t - 180 (no turn) and at 20 (a turn); two reports equally near (the earlier); the first usable
  report of the clock hour when the report at twenty past is unusable; a wet report exactly 180 minutes before a
  dry-at-t look (a just-dry look), 150 before (just-dry) and 210 before (a dry look); 3 and 4 usable reports in the
  three hours before, none wet (of no kind) and 5 of 6 (a dry look); a wet report at t + 720 (rain12 = 1) and at t + 721
  only (rain12 = 0); an hour among the 12 with no usable report (not complete); a look complete through 12 hours
  and not through 24; the first look of the data (no turn); a wet look followed by wet reports through 5 hours and
  then dry (w12 = 5); a year with 270 complete looks in each stretch (not used) and with 360 (used), and a station with one used year
  (not kept); the classes of speed at 6, 7, 9, 10, 14 and 15 knots; a recent-rain group in an hour after a look
  (wet in that reckoning only), and which tokens of a text are such a group; the sum of the steps with `VRB`
  between the ends (no turn by the steps, a turn by the ends).

If a world fails, the program (or the sheet, if the fault is the sheet's) is mended and all are run again before the
seal; what failed is told on the page. No pass mark is changed on the strength of a small try.

## What I have seen, and what I have not

- Everything of today's two studies on these reports and their pages: how long rain lasts; that rain beginning on
  winds from the east round to the south-south-east is followed by the most wet hours and on west and north-west
  winds by the fewest; how many beginnings of rain fall in each quarter; that 32 in 100 of all reports with a
  direction are in the north and east quarters; how the wind is written; that easterly beginnings are a little
  commoner by night. One figure of the east study sets rain beside a change of the wind: reckoned by the wind of
  the report before the rain began there were 5,739 easterly beginnings against 5,497 by the onset's own wind.
- **My checker's counts of the wind alone, made for its reading of the first draft (check-self-54), no turn set
  beside rain:** of 2,001,842 complete looks, BACKED 8.7 in 100, VEERED 10.3, STEADY 42.4, SLIGHT 14.5, no turn
  24.1. The daily round is large: from 09 to 11 h three veers to one backing, from 18 to 20 h seven backings to five
  veers, in every class of speed and following the sun through the year. The steady wind is the strong wind (the
  steady share climbs from 43 to 74 in 100 with the speed; backed winds are 7.1 knots now, veered 9.0, steady 10.3).
  Backed winds stand now in the south and south-east points 32 times in 100 against 18.5 of the veered; in the west
  and north-west 23 against 39. A turn does not go on: after a backed three hours the next three were veered in
  20.6 looks in 100 and backed in 14.2. And of rain alone: rain12 follows 0.330 of dry looks and 0.628 of just-dry
  looks; the mean of w12 after wet looks is 5.19. Counts of looks by airfield (1,454,446 dry, 241,394 wet, 306,002
  neither, by the first draft's rules).
- The checker's four made-up worlds of four runs each, made to try the first draft's worlds (its figures are in its
  report: the first draft's V2 gives F_BV +0.054, its V4 gives F_dir +0.124).
- Wind groups in the text of a few dozen reports printed while I looked at formats, each with its weather on the
  same line; I noted neither.
- The two books' passages named in the search record and under "The saying" above.
- NOT seen: any figure of rain set beside a turn of the wind in the real reports, by anyone.

## What is not promised

- That a turn between two reports three hours apart is the turn a sailor meant. He watched the vane and the clouds
  for hours; this takes two readings in tens of degrees, and such a turn reverses in the next three hours more
  often than it goes on. The lasting turn printed beside is a little nearer to his.
- That the lines on dry looks speak of the veer behind a front: that veer comes as the rain ends, and a look within
  three hours of rain is a just-dry look (line C1), not a dry one.
- "Or more wind": the strength of the wind to come is not looked at.
- That F5 or W3 holding shows the turn itself to matter apart from where the wind is going next (world V4b).
- That it holds outside England, at sea, or before 2000. South of the equator the saying's own makers turn it round.

## Changed after the readers, while the program was written (read by nobody before the seal)

- The made-up worlds have four stations, not six, and each kind of world is asked only for the figures its pass
  mark and its prints need: a world of six with every figure took six seconds, and 4,800 of them would have held
  the shared machine for hours. The pass marks are as the mend had them.
- A first try of the worlds (six of each, stopped after ten minutes for taking too much of the machine) and a
  second (twelve of each) were run to time the program and find its slips; no pass mark, world or line was changed
  on what they showed.
- Small things settled in words because the program needed them: a direction that is not a whole ten; the truth as
  a mean over 77 worlds; that station k sees the wind as well as the spells k hours later; the rates of V4; the
  minutes of three cases of V5 (reports stand at 20 and 50 past, so 150 and 210 minutes, not 170 and 190); that the
  groups of recent rain are read from the report's text.
- The count before the seal gave the looks of each kind; they are entered under "The data".
- The full run of the worlds (600 of each, `out/worlds.out`, 27 minutes on five processes) passed every mark: the
  ranges held nought, or the truth, 562 to 581 times in 600 where 555 to 588 was asked; the 30 checks of V5 all
  came out as the sheet's words give them. Nothing was mended after it.
