# "When the rain is from the east, it is for four-and-twenty hours, at least": a test on English airfields' weather reports

Written on 13 December 2026 before any wind was counted or set against rain; mended once after three fresh readers
and my checker read the first draft (kept as `sheet/first-expectations-east.md`; their lists are in `readers/` and in
the checker's report check-self-51). Nobody has read it as mended; what I changed after them while writing the
program is listed at the foot. FRESH ground as to wind; FAMILIAR as to the reports and the machinery (the same
reports of the same thirteen airfields were counted this afternoon for "Rain before seven, fine by eleven").

## The saying, and the senses in which it could be true

R. Inwards, Weather Lore (London, 1869), page 50: "When the rain is from the east, / It is for four-and-twenty hours,
at least." An American collection of 1883 has "if the rain comes out of the east / 'Twill rain twenty-four hours at
least" and "If rain falls during an east wind, it will continue a full day." I found no test of it
(`sheet/prior-search.txt`: two queries; three sources opened; not a survey).

- (i) To the letter: 24 wet hours in a row. Told as a count; it is no test of the wind (see "Printed, not scored").
- (ii) A wet day follows: when rain begins with the wind in the east, are there more wet hours in the next 24 than
  when it begins with the wind elsewhere? This is the sense that decides the saying in spirit (line E2).
- (iii) The rain itself lasts: is the first unbroken run of wet hours longer (line E4)?
- (iv) Is the east the quarter of the longest rain, against each other quarter by itself (line E6)?

## The data (fixed now; nothing new is fetched)

- The reports on this machine since this afternoon: thirteen English airfields (Heathrow EGLL, Gatwick EGKK, Stansted
  EGSS, Birmingham EGBB, East Midlands EGNX, Manchester EGCC, Liverpool EGGP, Leeds Bradford EGNM, Newcastle EGNT,
  Bristol EGGD, Exeter EGTE, Norwich EGSH, Southampton EGHI), 2000 to 2025, from the Iowa Environmental Mesonet's
  archive, columns `valid` (civil time in England), `wxcodes`, `metar`. The fingerprint of the list of their
  fingerprints is sealed with this sheet. Heathrow's 10 and 11 March 2015 (civil days) are left out, as this
  afternoon.
- TIME: the universal time is reckoned from the civil label (an hour less in summer time) and held to the day, hour
  and minute of the group ending in Z in the report's own text; a report that disagrees is unusable; more than 1 in
  1,000 at a station stops the program. Rows of one station with one time are one report (wet if either is; the wind
  of the first that has a wind group).
- USABLE: the text is not missing, does not contain `IEM_DS3505` (a rebuilt report), has no token of exactly two
  slashes, has a time group (six digits and Z), and is an observation: the token that follows the time group (after
  `AUTO` or `COR` if they stand there) is not `NIL` (or `NIL=`) and is not a run of six digits (a forecast's row).
- WET, for this study: `wxcodes` is split on spaces, one leading `+` or `-` is stripped, groups beginning `VC`, `RE`,
  `DR` or `BL` are not counted, and the report is wet if a counted group contains any of `RA DZ SN SG PL GR GS IC UP`:
  falling water of every kind. (Snow comes chiefly on east and north winds; to call a snowy hour dry would cut the
  east's wet spells short for a reason that is not about how long they last.) Otherwise the report is DRY.
- WIND: the token that follows the time group (after `AUTO` or `COR`), if it has the form of three digits or `VRB`,
  then two or three digits of speed, then optionally `G` and a gust, then `KT`; otherwise the report has no wind
  group. A group like `240V300` after it is ignored. The direction is the first three digits, in degrees, the
  direction the wind blows FROM. NORTH is above 315 or from 001 to 045; EAST is above 045 to 135; SOUTH above 135 to
  225; WEST above 225 to 315. `VRB`, direction 000, a direction above 360 and no wind group are NO QUARTER.
- An ONSET is a usable wet report with at least 10 usable reports in the 360 minutes ending just before its time,
  every one of them dry. Its quarter is the quarter of its own wind. Onsets with no quarter are counted by kind
  (`VRB`, calm, no group) and set aside from the lines.
- The hours after an onset at time t: hour k is the 60 minutes after t + 60(k - 1) minutes, up to and including
  t + 60k. An hour is wet if any usable report in it is wet. The onset is a CASE if each of the hours 1 to 24 holds
  at least one usable report and the 24 hours hold at least 40 together.
- A station-year is USED if it has at least 30 cases (cases with no quarter count towards the 30); a station is KEPT
  if at least 10 of its years are used. These are fixed once, from the real reports, and not found anew in the
  redrawings. Every figure is reckoned on the cases of the used years of the kept stations. Counted before the seal,
  no case sorted by its wind: eleven of the thirteen are kept, with 45,983 cases in their used years; Exeter and
  Southampton, which do not report through the night, have next to no cases and fall out (the table of cases by
  airfield and year is in `out/cases-by-year.out`).
- A case belongs to the calendar month and year of its onset (universal time).
- Floor: if there are fewer than 500 EAST cases in all, or fewer than 6 airfields with 30 EAST cases each, the lines
  are not scored and the page gives counts only.

## The figures (each named for what kind of thing it is)

For each case: **w24**, the number of wet hours among hours 1 to 24 (0 to 24); **run**, the number of wet hours in a
row from hour 1 to the first dry hour, stopping at 24 (0 if hour 1 is dry); **day**, 1 if hour 24 is wet, else 0.

- **D**, the scored difference: the mean of w24 over EAST cases less the mean over the cases of the other three
  quarters, reckoned within each airfield and month of the year and combined with the weights n_east x n_rest /
  (n_east + n_rest) of each stratum (a stratum with no EAST case, or with nothing else, has no weight; the page
  prints how many strata carry weight). In wet hours of 24. It asks whether the east is news beyond the place and the
  season. **Q** is the ratio of the same two weighted means.
- **D_place**: the same within airfield only: the saying as a man at one place meets it.
- **D_month**: the same within airfield and calendar month (the 312 months apart): the east against other rain of the
  same weeks.
- **Run_D** and **Day_D**: as D, for run (in hours) and for day (a difference of two shares).
- **D_ES, D_EW, D_EN**: as D, the EAST against the SOUTH alone, the WEST alone, the NORTH alone.
- **Ranges**: 2,000 redrawings with replacement of the 312 calendar months (a month with all its airfields is one
  unit), and again of the 26 years; the middle 95 in 100 of each; every figure reckoned anew in each redrawing. THE
  LINES USE THE WIDER OF THE TWO RANGES (the one whose two ends lie farther apart). Generator: numpy's
  `default_rng(20261214)` for months, `(20261215)` for years.
- **A known weakness of these ranges, and the figure that sizes it.** D compares within 156 strata (airfield and
  month of the year). If the east cases of a stratum come from few of its 26 years, a redrawing cannot show how much
  the east's mean there could have differed, and the range comes out too narrow. So the page prints, for the median
  stratum, in how many of the 26 years it has an east case, and the worlds V1 and V4a to V4c print the same beside
  how often their ranges held nought: the real reports are read against that ladder. D_month has no such weakness
  (inside a calendar month nothing is redrawn).

## Lines (first chance; then the final chance: on fresh ground 0.10 off a first chance from 0.50 to 0.80)

- **E2** (sense ii). D is above nought and so is the lower end of its range. First 0.75, final 0.65. My reason: ahead
  of a warm front the wind backs towards the south-east, and frontal rain lasts; rain that begins with the wind in
  the west or north is more often a shower. (The reason points at the corner between EAST and SOUTH, so E2 failing
  would not by itself tell against it; the eight points printed beside will show the south-east.)
- **E3.** Q is at least 1.25. First 0.50, final 0.40. A guess at a size.
- **E4** (sense iii). Run_D is above nought and so is the lower end of its range. First 0.70, final 0.60.
- **E5.** Day_D is above nought and so is the lower end of its range. First 0.50, final 0.40.
- **E6** (sense iv). D_ES, D_EW and D_EN are all above nought. First 0.35, final 0.35. (The south is the rival.)

## Printed, not scored; none of these is brought in afterwards to rescue a line

- **The letter** (IN PART SEEN: this afternoon's count of how long rain lasts all but settles it): the number and
  share of EAST cases with all 24 hours wet, and the same for the rest. It holds or fails whatever the wind does.
- D_place and D_month with their ranges (their part in the reading is fixed below).
- The median of w24 and of run, the share of cases with no wet hour among the 24, and the share with 12 or more wet
  hours, for EAST and for the rest (all cases together).
- The curve: for k = 1 to 36, the share of cases whose hour k is wet, among the cases whose hour k holds a usable
  report, EAST and the rest (all cases together; for the picture).
- The same lines with: the wind of the last usable report within the 60 minutes before the onset (none: no
  quarter); a dry stretch of 3 hours (at least 5 usable reports) and of 12 (at least 20); onsets under 4 knots set
  aside; WET as rain or drizzle only; WET as groups containing `RA` only. Each with its own used years.
- The eight points of the compass, each 45 degrees wide: mean w24 (their counts are not comparable: on directions
  given in tens they hold five tens and four tens in turn).
- By half-years; airfield by airfield (D_place with its range, and the share of quartered cases that are EAST).

## Reading rules (fixed now)

- A difference is CLEAR if its range (the wider one) does not hold nought. The least size worth the name is half an
  hour for D and Run_D and 0.03 for Day_D.
- E2 holds: "rain that began with the wind in the east was followed by more wet hours in the next 24: W_east against
  W_rest". D clear and below nought: "fewer". Not clear, and the whole range within half an hour of nought: "no more
  and no fewer". Not clear otherwise: "these reports cannot tell", with the range.
- Beside E2, always: D_place and D_month. If D_place is clear and D is not: "more wet hours, but no more than other
  rain of the same season". If D is clear and D_month is not: "more than other rain of the same season, but no more
  than other rain of the same month: the east wind marks the long wet spells; it does not lengthen the rain inside
  them".
- E4 holds: "the rain that began went on longer: a first run of Run_east hours against Run_rest". Otherwise as E2,
  of its own figure. E5 holds: "it was more often wet a day later". Otherwise as E2, of its own figure.
- If E2 holds and E4 does not: "the east wind brought a wetter day, not shown to be a longer rain". If E4 holds and
  E2 does not: "a longer first rain, not shown to be a wetter day". Sense (ii) is decided by E2 alone.
- E3: the page says the ratio and what I had guessed.
- E6 holds and all three differences are clear: "the east is the quarter of the longest rain". E6 holds and one is
  not clear: "the east comes out longest, and cannot be told apart from the [quarter]". E6 fails: the quarter that
  beats the east is named with its difference and range.
- "Rain" on the page means falling water of every kind unless it says otherwise. Nothing here says why.

## Made-up worlds, run by the scoring program before any real wind is counted (fixed seeds; 1,000 worlds each)

Reports at 20 and 50 minutes past every hour for 26 years at six stations; rain in SPELLS, chance drawn spell by
spell; spells begin at random at a rate of 0.6 a day, with lengths from an exponential law of mean three hours unless
said; the wind takes a quarter (north 0.20, east 0.15, south 0.30, west 0.35) for runs of half a day unless said.
In the worlds the ranges come from 400 redrawings of months and 400 of years. A range "holds" a value if the value
lies inside the wider range. THE PASS MARK for 1,000 worlds whose ranges should hold a value 95 times in 100 is 930
to 980: the wider of two ranges should hold it a little more often than either alone, so the mark leans upward; the
misses above and below, and the counts for each range alone, are printed.

- **V1, nothing there.** Wind and rain unlinked. Pass: the ranges of D, Run_D and Day_D each hold nought in 930 to
  980. Also printed: how often E2 to E6 "hold" (E6 should hold about one time in four); all three of E6's
  differences clear and above nought in fewer than 20 worlds (part of the pass).
- **V2, places and seasons.** Stations 1 and 2 have spells 1.6 times as long and the east wind with chance 0.45; from
  October to March spells are 1.5 times as long everywhere and a quarter of the half-day runs are turned to the
  east. No link inside a station and month. Pass: the pooled difference of w24 (all cases together) has a range clear
  of nought, above it, in at least 950 worlds; D's range holds nought in 930 to 980.
- **V3, an effect of known size.** As V1, but a spell that begins with the wind in the east is twice as long on
  average. The truth (D, Q, Run_D) from one run of 2,002 years. Pass: the ranges hold the truth in 930 to 980 each;
  D is clear and above nought in at least 990. **V3b** (no pass mark): the same with east spells 1.4 times as long;
  the page prints how often D came out clear, as the chance that an effect of about the size I guessed would be found.
- **V4, weather in runs of days: a ladder.** Spells only on unsettled days, which come in runs; spells cross the
  stations an hour apart; ONE wind for all stations, a new quarter with every run; nothing between wind and rain.
  Three rungs: runs of mean 5 days (V4a), 12 days (V4b) and 40 days (V4c). **V4a has the pass mark of V1.** V4b and
  V4c have none: with one unbroken wind for twelve or forty days at a time the east cases of a stratum come from a
  handful of years, and I expect the ranges to be too narrow there (in a try of 16 worlds, made while writing the
  program, V4c's range for D held nought 13 times of 16). What they are for is fixed now: the page prints, rung by
  rung, how often the ranges held nought and from how many years a stratum's east cases came, and says where the
  real reports stand on that ladder. If the real reports stand at or below V4b's count of years and V4b's ranges
  held nought fewer than 930 times, the page says of every "clear" that it is less sure than its range makes it look,
  and by how much (V4b's count).
- **V5, the definitions.** Part one: a spell of three hours every second day from 09:20, east wind on odd days of
  the month: every spell an onset; w24 = run = 3; day = 0; the share of EAST cases is the share of odd days. Part
  two, on hand-made report texts and stretches, each with its expected answer: winds of 040, 045, 050, 130, 135, 140,
  225, 230, 315, 320, 360 and 010; `VRB03KT`, `00000KT`, `/////KT`, a direction of 370, a gust, a speed of three
  digits, `AUTO` and `COR` before the wind, `COR` and `METAR` before the station, a `240V300` group, a missing wind
  with a trend's wind after it (no quarter), `NIL`, a forecast's row, a token of two slashes, a rebuilt report, a
  text with no time group (unusable); 29 weather groups (wet: rain, drizzle, snow, hail, showers; not wet: in the
  vicinity, recent, blowing, drifting, mist, fog, thunder alone); a spell that begins 5 hours 30 minutes after the
  last wet report (not an onset) and one 6 hours 30 after (an onset); an onset with 9 usable reports before it (not
  an onset); a case with one empty hour, and one with 39 reports (not cases), one with 40 (a case); a spell of 30
  hours (w24 = run = 24, day = 1); a spell of two hours, a gap of three, and two more (w24 = 4, run = 2); the onset's
  own wind against the report's before; no report within the 60 minutes before; an onset at 3 knots.
- **V6, wet spells of weeks with their own wind.** In a third of the calendar months, drawn at random, spells are
  twice as long and the east wind three times as likely; no link inside a month. Pass: D_place and D are clear and
  above nought in at least 950 worlds each; D_month's range holds nought in 930 to 980.

If a world fails, the program (or the sheet, if the fault is the sheet's) is mended and all are run again before the
seal; what failed is told on the page.

## What I have seen, and what I have not

- Everything of this afternoon's study and its page: the share of wet reports by airfield, how often rain before an
  hour is over four hours later (about six times in ten at every hour), how the share climbs with the wait, the
  airfields' years, the list of weather groups. Nothing in it is by wind.
- Wind groups in the text of a few dozen reports printed while I looked at formats: two days of Heathrow in each of
  March 1955, 1985 and 2015; rows of Cardiff in October 2019; a few rows of Heathrow of late March whose times
  disagreed with their text. A printed row carries its wind and its weather on one line; I did not note either. The
  two days of 2015 are left out of the data; the Heathrow rows of late March are not.
- The Met Office's page on weather lore, of which I read the paragraph on rain before seven. My checker tells me it
  also says that air from the north-east brings "bitterly cold winds in winter and dry, warm winds in summer".
- Dunwoody's Weather Proverbs and Inwards's Weather Lore: searched by words (seven, eleven, east, rain, hours) and
  read at the lines found.
- The count of cases by airfield and year (no case sorted by its wind), the checker's count of how the wind is
  written, and my own (`out/formats.out`: so many with a direction, `VRB`, calm, `NIL`, and the 390 odd tokens; and
  per airfield how many usable reports have a quarter at all; no quarter counted apart, no wind set beside rain).
- This program's runs on made-up worlds: the first version on 6 of each, this one on 16 of each (what I took from
  the 16: the ladder of V4, and the figure of years with an east case).
- NOT seen: how often the wind is in each quarter at these airfields; any figure of rain by wind.

## What is not promised

- That an airfield's wind at the moment rain begins is where the rain "comes from": rain comes with the weather
  system, whose path is not the surface wind. The saying's makers judged by the wind they felt, and so does this.
- Rainfall amounts; Scotland, Wales and Ireland; years before 2000.

## Changed after the readers, while the program was written anew (read by nobody before the seal)

- The count of cases showed eleven airfields kept, not thirteen as my mend had it; the sentence was corrected.
- The pass mark for ranges became 930 to 980 of 1,000 (my mend had 935 to 965, which forgot that the wider of two
  ranges holds a value more often than one).
- V4 became a ladder whose two upper rungs have no pass mark, after a try of 16 worlds and some arithmetic showed
  that the ranges must come out narrow when a stratum's east cases come from a few years; with it came the printed
  figure of years with an east case, and the rule for what the page says if the real reports stand low on the ladder.
  This weakens a test after a look at 16 made-up worlds (no real wind); I say so here so that it can be held against me.
- Small things settled in words because the program needed them: how two rows of one time are joined; a text with
  no time group; `NIL=`; the least reports for the dry stretches of 3 and 12 hours; which cases the curve counts.
- The full run of the worlds (1,000 of each, `out/worlds.out`) then put all three rungs of V4 inside the mark (the
  ranges held nought 941 to 963 times in 1,000, even where a stratum's east cases came from 3 of 26 years). My
  expectation that the upper rungs would fail was wrong, and the 13 of 16 was chance. The ladder and its rule stay
  as written; they now have little to do.
