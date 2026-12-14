# "A veering wind indicates fair weather, a backing wind foul weather": a test on English airfields' weather reports

First draft, written on 13 December 2026 before any turn of the wind was counted or set beside rain. FRESH ground as
to the turning of the wind; FAMILIAR as to the reports and the machinery (the same reports were counted today for
"Rain before seven, fine by eleven" and "When the rain is from the east").

## The saying, and the senses in which it could be true

H. H. C. Dunwoody, Weather Proverbs (Washington, 1883): "A veering wind indicates fair weather, a backing wind foul
weather." R. Inwards, Weather Lore (London, 1869), gives it to Fitzroy: "The veering of the wind with the sun, or, as
sailors say, right handed, prognosticates drier or better weather, the backing of the wind against the sun, or left
handed shifting, indicates rain, or more wind, or both together." A wind VEERS when its direction turns clockwise
(south to west to north); it BACKS when it turns the other way. I found no test of the saying
(`sheet/prior-search.txt`: three queries; two books read at their passages; not a survey).

- (i) The contrast the saying makes: when it is dry, rain comes sooner after the wind has backed than after it has
  veered (line F1).
- (ii) Each half against a wind that has not turned: a backed wind is worse news than a steady one (F2); a veered
  wind is better news than a steady one (F3).
- (iii) The turn against the place the wind has come to. Backing brings the wind into other quarters than veering
  does, and rain depends on the quarter (today's count: rain that begins on an east or south-east wind lasts
  longest). Does the TURN tell anything that the wind's direction NOW does not (F5)?
- (iv) "Drier or better": when it is raining, the rain is sooner over after the wind has veered than after it has
  backed (W1) or held steady (W2).

"Foul" here is rain only. Nothing is asked about the strength of the wind to come ("or more wind").

## The data (fixed now; nothing new is fetched)

- The reports on this machine since this afternoon: thirteen English airfields, 2000 to 2025, from the Iowa
  Environmental Mesonet's archive (`~/seven/data/raw`, the same 338 files, held to the fingerprint sealed with the
  east-wind study). Heathrow's 10 and 11 March 2015 (civil days) are left out, as before.
- TIME, USABLE, WET (falling water of every kind: a counted group of `wxcodes` containing any of
  `RA DZ SN SG PL GR GS IC UP`; groups beginning `VC`, `RE`, `DR`, `BL` not counted) and the WIND (the token after the
  time group, after `AUTO` or `COR`; a direction of 010 to 360 and a speed in knots, or `VRB`, or calm, or no group)
  are read exactly as in the sealed east-wind sheet (`~/east/sheet/expectations-east.md`), by its program's own
  functions.
- A LOOK: for each airfield and each clock hour (universal time), the first usable report of that hour, at time t.
- The wind THEN: the usable report nearest to t - 180 minutes and within 20 minutes of it (of two equally near, the
  earlier).
- The TURN of a look: defined only if the report at t and the report then both give a direction and a speed of 4
  knots or more. It is the direction now less the direction then, taken the shorter way round: from -170 to +170
  degrees, positive clockwise. A difference of exactly 180 has no sense and is set aside. BACKED: -30 or beyond.
  VEERED: +30 or beyond. STEADY: from -10 to +10. A turn of 20 either way is SLIGHT and belongs to none of the three.
- The hours after a look: hour k is the 60 minutes after t + 60(k - 1), up to and including t + 60k. An hour is wet
  if any usable report in it is wet. A look is COMPLETE if each of the hours 1 to 12 holds a usable report.
- A DRY LOOK: complete; the report at t is dry; and the 180 minutes before t hold at least 5 usable reports, all dry.
  Its outcome is **rain12**: 1 if any of the hours 1 to 12 is wet, else 0.
- A WET LOOK: complete; the report at t is wet. Its outcome is **w12**: the number of wet hours among hours 1 to 12.
- A station-year is USED if it has at least 4,000 complete looks; a station is KEPT if at least 10 of its years are
  used. Fixed once from the real reports. To be counted before the seal, with no turn set beside rain: the kept
  stations, the looks of each kind, and the looks in each class of turn (all looks together, wet and dry not apart).
- A look belongs to the calendar month and year of t, and to one of eight STRETCHES of the day by its hour (00 to
  02, 03 to 05, and so on, universal time).
- Floor: a line is scored only if each of its two classes has at least 2,000 looks of the kind it needs in all,
  and at least 100 at each of 6 airfields; otherwise the page gives counts only.

## The figures

For dry looks, **p_B, p_V, p_S**: the share with rain12 = 1 among BACKED, VEERED and STEADY looks.

- **F_BV** = p_B less p_V, reckoned within each airfield, month of the year and stretch of the day, and combined with
  the weights n_B x n_V / (n_B + n_V) of each stratum (a stratum that lacks either class has no weight; the page
  prints how many strata carry weight). In shares of looks. The stretch of the day is in the strata because the wind
  turns with the sun on a settled day (Dunwoody: "the ordinary diurnal variation of the wind"), and rain has its own
  daily round. **Q_BV** is the ratio of the two weighted shares.
- **F_BS** = p_B less p_S and **F_VS** = p_V less p_S, reckoned the same way.
- **F_dir** = p_B less p_V within airfield, month of the year, stretch of the day AND the direction now by the eight
  points of the compass (each 45 degrees wide). It asks whether the turn tells more than where the wind stands.
- For wet looks, **G_VB** = the mean of w12 after VEERED less the mean after BACKED, and **G_VS** = VEERED less
  STEADY, within airfield, month of the year and stretch of the day. In wet hours of 12.
- **Ranges**: 2,000 redrawings with replacement of the 312 calendar months (a month with all its airfields is one
  unit), and again of the 26 years; the middle 95 in 100 of each; every figure reckoned anew in each redrawing. THE
  LINES USE THE WIDER OF THE TWO RANGES (the one whose ends lie farther apart). Generator: numpy's
  `default_rng(20261216)` for months, `(20261217)` for years.

## Lines (first chance; then the final chance: on fresh ground 0.10 off a first chance from 0.50 to 0.80)

- **F1** (sense i). F_BV is above nought and so is the lower end of its range. First 0.75, final 0.65. My reason:
  ahead of a depression the wind backs towards the south and south-east, and behind a front it veers to the west and
  north-west.
- **F2.** F_BS is above nought, the lower end of its range too. First 0.70, final 0.60.
- **F3.** F_VS is below nought, the upper end of its range too. First 0.40, final 0.40. Against it: behind a cold
  front the wind has veered and showers follow.
- **F4.** Q_BV is at least 1.25. First 0.50, final 0.40. A guess at a size.
- **F5** (sense iii). F_dir is above nought, the lower end of its range too. First 0.55, final 0.45.
- **W1** (sense iv). G_VB is below nought, the upper end of its range too. First 0.70, final 0.60. My reason: the
  veer is the front going through.
- **W2.** G_VS is below nought, the upper end of its range too. First 0.65, final 0.55.

## Printed, not scored; none of these is brought in afterwards to rescue a line

- The plain shares p_B, p_V, p_S and the share for SLIGHT turns and for looks with no turn, all looks of each class
  together, with their counts; the same for the mean of w12.
- By the size of the turn, nine classes (-90 or beyond; -80 to -50; -40 and -30; -20; -10 to +10; +20; +30 and +40;
  +50 to +80; +90 or beyond): looks, the share with rain12, the mean of w12.
- From which quarter to which: the sixteen pairs of the quarter then and the quarter now (north above 315 or to 045,
  east to 135, south to 225, west to 315): dry looks and the share with rain12; wet looks and the mean of w12.
- The same lines with: rain within 6 hours and within 24 in place of 12; the turn over 6 hours in place of 3; the
  turn reckoned as the sum of the steps from report to report over the three hours; no floor on the wind's speed,
  and a floor of 8 knots; WET as rain or drizzle only; a turn of 40 or beyond, and of 60 or beyond, in place of 30.
- By half-years; airfield by airfield; by day (looks from 06 to 17 h) and by night.
- F_BV, F_BS and F_VS reckoned within airfield and month of the year only (the stretch of the day left out), to show
  what the daily round does.
- Fitzroy's own case ("if in unsettled weather the wind veers from south-west to west or north-west at sunset,
  expect finer weather for a day or two"): looks at 15 to 20 h, wet or dry, with the wind then between 200 and 240
  and the wind now between 250 and 330: the share with no wet hour in hours 1 to 24, beside all looks of those hours.

## Reading rules (fixed now)

- A difference is CLEAR if its range (the wider one) does not hold nought. The least size worth the name is 0.02 for
  the shares (2 looks in 100) and half an hour for w12.
- F1 holds: "when it was dry, rain came within 12 hours more often after the wind had backed than after it had
  veered: p_B against p_V". F_BV clear and below nought: "less often". Not clear and the whole range within 0.02 of
  nought: "no more and no less often". Not clear otherwise: "these reports cannot tell", with the range.
- F2 and F3 are read together. If F_BS and F_VS are both clear and of one sign: "a wind that has turned, either way,
  is [worse, better] news than a steady one", and then the saying's two halves rest on F1 alone. If F2 holds and F3
  does not: "backing is a warning; veering is no comfort". If F3 holds and F2 does not: the reverse.
- F5 holds: "the turn tells more than the quarter the wind has come to". F5 fails with F1 holding: "a backed wind is
  followed by rain more often because of where it stands, as far as these reports can tell: among winds from the
  same point, the turn [made no clear difference; pointed the other way]".
- W1 holds: "when it was raining, fewer wet hours followed a veer than a backing: w_V against w_B". Otherwise as F1,
  of its own figure. W2 likewise against the steady wind.
- A line that holds with a difference under the least size is told as holding "by less than I had called worth the
  name".
- A ratio or a share told on the page carries its range. Nothing here says why.

## Made-up worlds, run by the scoring program before any real turn is counted (fixed seeds; 1,000 worlds each)

Reports at 20 and 50 minutes past every hour for 26 years at six stations. The wind's direction is drawn in tens of
degrees and its speed is 10 knots unless said. Rain comes in SPELLS drawn spell by spell (0.6 a day, lengths from an
exponential law of mean three hours) unless said. In the worlds the ranges come from 400 redrawings of months and 400
of years. THE PASS MARK for 1,000 worlds whose ranges should hold a value 95 times in 100 is 930 to 980; the misses
above and below, and the counts for each range alone, are printed.

- **V1, nothing there.** The direction walks at random (a step of -10, 0 or +10 degrees each half hour, and a jump
  to a fresh direction once in three days); rain unlinked. Pass: the ranges of F_BV, F_BS, F_VS, F_dir, G_VB and
  G_VS each hold nought in 930 to 980. Printed: how often each line "holds".
- **V2, the daily round and the seasons.** On settled days (half of all days, in runs of mean 5 days) the wind veers
  60 degrees between 06 and 12 h and backs 60 between 18 and 24 h, and no spell begins; on the other days spells begin
  twice as often between 12 and 18 h as at other hours; stations 1 and 2 have spells twice as often; from October to
  March spells are 1.5 times as long. Nothing links the turn to rain inside a station, month and stretch of the day.
  Pass: the plain difference p_B less p_V (all looks together) has a range clear of nought in at least 950 worlds;
  the ranges of F_BV and G_VB hold nought in 930 to 980. Printed, no pass mark: F_BS and F_VS (a turning wind marks
  the settled days here, so both should come out below nought: the case the reading rule for F2 and F3 is for).
- **V3, an effect of known size.** As V1, but in the six hours before each spell the wind backs by 60 degrees, and
  in the hour in which it ends the wind veers by 60. The truth (F_BV, Q_BV, G_VB) from one run of 2,002 years. Pass:
  the ranges hold the truth in 930 to 980 each; F_BV is clear and above nought in at least 990.
  **V3b** (no pass mark): the same with only one spell in three so heralded; printed, how often F1 and W1 hold.
- **V4, the place and not the turn.** The wind goes round in a set order: it stands in the south for a time
  drawn at random (mean 12 hours), veers to the west within three hours, stands (mean 12 hours), veers to the north
  within three hours, stands, then backs slowly by way of the west to the south over a day. Spells begin four times
  as often while the wind stands between 150 and 210 as otherwise, whatever it did before. Pass: F_BV is clear and
  above nought in at least 950 worlds (the saying "works"); F_dir's range holds nought in 930 to 980 (and the turn
  adds nothing to the place).
- **V5, the definitions,** on hand-made stretches of reports, each with its expected answer: a turn through north
  (350 then 020: +30, veered; 020 then 350: -30, backed); 090 then 270 (no sense, set aside); `VRB` or calm at either
  end, and 3 knots at either end (no turn); a turn of 20 (slight); the report then at 21 minutes from t - 180 (no
  turn) and at 20 (a turn); two reports equally near (the earlier); the first usable report of the clock hour when
  the report at twenty past is unusable; a wet report 170 minutes before a dry look (not a dry look) and 190 before
  (a dry look); 4 usable reports in the 180 minutes before (not a dry look); a wet report at t + 720 (rain12 = 1)
  and at t + 721 only (rain12 = 0); an hour among the 12 with no usable report (not complete); a wet look followed
  by wet reports through 5 hours and then dry (w12 = 5).

If a world fails, the program (or the sheet, if the fault is the sheet's) is mended and all are run again before the
seal; what failed is told on the page. No pass mark is changed on the strength of a small try.

## What I have seen, and what I have not

- Everything of today's two studies on these reports and their pages: how long rain lasts and how often it is over
  four hours on; that rain beginning on winds from the east round to the south-south-east is followed by the most wet
  hours and on west and north-west winds by the fewest; how many beginnings of rain fall in each quarter (south
  18,898, west 14,412, east 5,497, north 5,112); that 32 in 100 of all reports with a direction are in the north and
  east quarters; how the wind is written (so many `VRB`, calm, no group); that easterly beginnings are a little
  commoner by night. All of that is about the wind's DIRECTION at one moment.
- Wind groups in the text of a few dozen reports printed while I looked at formats, each with its weather on the
  same line; I noted neither.
- The two books' passages named in the search record.
- NOT seen: any count of how the wind turns, by hour, by season or at all; any figure of rain set beside a turn.

## What is not promised

- That a turn between two reports three hours apart is the turn a sailor meant. He watched the vane and the clouds
  for hours; this takes two readings in tens of degrees.
- "Or more wind": the strength of the wind to come is not looked at.
- That it holds outside England, at sea, or before 2000. South of the equator the saying's own makers turn it round.
