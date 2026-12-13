# "When the rain is from the east, it is for four-and-twenty hours, at least": a test on English airfields' weather reports

Written on 13 December 2026, before the wind was read from any report. FRESH ground as to wind; FAMILIAR as to the
reports and the machinery (the same reports, of the same thirteen airfields, were counted this afternoon for another
saying, "Rain before seven, fine by eleven": that study is published with its files).

## The saying, and three senses in which it could be true

R. Inwards, Weather Lore (London, 1869), page 50: "When the rain is from the east, / It is for four-and-twenty hours,
at least." An American collection of 1883 has it as "if the rain comes out of the east / 'Twill rain twenty-four
hours at least" and, in prose, "If rain falls during an east wind, it will continue a full day." I found no test of
it (`sheet/prior-search.txt`: two queries; three sources opened; not a survey).

- (i) To the letter: when rain begins with the wind in the east, does it rain in every one of the next 24 hours?
- (ii) In spirit: does rain that begins with the wind in the east go on longer than rain that begins with the wind
  anywhere else?
- (iii) Is the east the quarter of the longest rain, or only longer than the average of the others?

## The data (fixed now; nothing new is fetched)

- The reports already on this machine: thirteen English airfields (Heathrow EGLL, Gatwick EGKK, Stansted EGSS,
  Birmingham EGBB, East Midlands EGNX, Manchester EGCC, Liverpool EGGP, Leeds Bradford EGNM, Newcastle EGNT, Bristol
  EGGD, Exeter EGTE, Norwich EGSH, Southampton EGHI), 2000 to 2025, as fetched on 13 December 2026 from the Iowa
  Environmental Mesonet's archive, with the columns `valid` (civil time in England), `wxcodes` and `metar`.
- Time, USABLE, WET and DRY exactly as in the amended program of this afternoon's study (`~/seven/src/seven.py`): the
  universal time is reckoned from the civil label and held to the Z group of the report's own text; rebuilt reports,
  reports with a weather token of two slashes and reports whose time disagrees with their text are not usable; a
  usable report is wet if a counted group of `wxcodes` contains `RA` or `DZ`.
- The WIND of a usable report: the first of its space-separated tokens that has the form of a wind group (three
  digits or `VRB`, then two or three digits of speed, then optionally `G` and a gust, then `KT`). Its direction is
  the first three digits, the direction the wind blows FROM, in degrees. EAST is 050 to 130; SOUTH 140 to 220; WEST
  230 to 310; NORTH 320 to 360 and 010 to 040. A report with `VRB`, with direction 000, or with no wind group has NO
  QUARTER.
- An ONSET of rain at an airfield is a usable wet report with at least 10 usable reports in the 6 hours before it
  (the 360 minutes ending just before its time), every one of them dry. Its quarter is the quarter of the onset
  report's own wind; an onset with no quarter is counted and set aside.
- The hours after an onset at time t: hour k is the 60 minutes after t + 60(k - 1) minutes, up to and including
  t + 60k. An hour is WET if any usable report in it is wet. The onset is a CASE if every one of the hours 1 to 24
  holds at least one usable report and the 24 hours hold at least 40 usable reports together.
- A station-year is USED if it has at least 30 cases; a station is KEPT if at least 10 of its years are used. If
  fewer than 8 of the 13 are kept the study is told of the kept airfields by name; if fewer than 4, there is none.
- A case belongs to the calendar month of its onset (universal time).

## The figures (each named for what kind of thing it is)

For each case: **w24**, the number of wet hours among hours 1 to 24 (a whole number from 0 to 24; hour 1 can be dry,
since it begins after the onset report); **run**, the number of wet hours in a row counted from hour 1 until the
first dry hour (0 if hour 1 is dry); **day**, whether hour 24 is wet.

- **Letter**: the share of EAST cases whose 24 hours are all wet (w24 = 24). A share of onsets.
- **W_east, W_rest**: the mean of w24 over EAST cases and over cases of the other three quarters, reckoned WITHIN
  each airfield and month of the year and combined with the weights n_east x n_rest / (n_east + n_rest) of each
  stratum, so that a place or a season with more east wind and longer rain cannot make the difference by itself.
  Means of counts of hours. **D** = W_east - W_rest, and **Q** = W_east / W_rest.
- **Run_east, Run_rest** and **Day_east, Day_rest**: the same two means for run and for day, the same way.
- For each quarter q of the four: **D_q**, the same difference for that quarter against the other three.
- **Ranges**: 2,000 redrawings of the 312 calendar months with replacement (a month is one unit, with all its
  airfields: one spell of weather crosses many airfields and lasts for days), the middle 95 in 100, every figure
  reckoned anew in each redrawing. Generator: numpy's `default_rng(20261214)`.

## Lines (first chance; then the final chance by my rule: on fresh ground 0.10 off a first chance from 0.50 to 0.80)

- **E1** (sense i). Letter is below 0.01: fewer than one east onset in a hundred is followed by 24 wet hours in a
  row. First 0.92, final 0.92. From knowing that a whole day of unbroken rain is rare in England.
- **E2** (sense ii). D is above nought and so is the lower end of its range: rain that begins with the wind in the
  east has more wet hours in the next 24 than rain that begins with the wind elsewhere. First 0.75, final 0.65. My
  reason: ahead of a warm front the wind backs to the south-east, and frontal rain lasts; rain that begins with the
  wind in the west or north is more often a shower. If D is below nought with its range clear, that tells against
  the reason and against the saying.
- **E3.** Q is at least 1.25. First 0.50, final 0.40. A guess at a size.
- **E4** (sense ii). The first run is longer: Run_east - Run_rest is above nought, and its range is clear of nought.
  First 0.70, final 0.60.
- **E5.** A day later: Day_east - Day_rest is above nought, and its range is clear of nought. First 0.50, final 0.40.
- **E6** (sense iii). Of the four D_q, the east's is the largest. First 0.45, final 0.45. (The south is the rival:
  rain that begins with a south wind is frontal too.)

The lines are scored on rain and drizzle, on the onset report's own wind, on the dry stretch of six hours, and on
nothing else.

## Printed beside the lines; these score nothing, and none is brought in afterwards to rescue a line

- The curve hour by hour: for k = 1 to 36, the share of cases whose hour k is wet, for EAST and for the rest (pooled
  shares, for the picture; cases need usable reports through hour 36 for this).
- The same lines with the wind of the last usable report BEFORE the onset in place of the onset's own.
- The same with the dry stretch before an onset set at 3 hours and at 12 hours.
- The eight points of the compass (each 45 degrees wide, centred on north, north-east and so on): cases and mean w24.
- By half-years; airfield by airfield (D with its range, and the share of onsets that are EAST).
- Every kind of falling precipitation in place of rain and drizzle.

## Reading rules (fixed now)

- E1 holds: "to the letter the saying is false: of N onsets with the wind in the east, n were followed by 24 wet
  hours". E1 fails: the share is told as it is, with "to the letter it holds that often".
- E2 holds: "rain that began with the wind in the east went on longer: W_east wet hours in the next 24 against
  W_rest". D below nought with its range clear: "shorter". Otherwise: "no longer and no shorter, as far as these
  reports can tell". The pooled means are printed beside the stratified ones and are not the ones told.
- E3: the page says the ratio and what I had guessed.
- E4, E5: told as E2, each of its own figure.
- E6 holds: "the east is the quarter of the longest rain". Fails: the quarter with the largest D_q is named, with
  the four figures and their ranges; if the ranges of the two largest overlap, "the east and the [other] cannot be
  told apart".
- Nothing here says why. Warm fronts are my guess at a reason, not a finding.

## Made-up worlds, run by the scoring program before the wind of any real report is read

Reports at 20 and 50 minutes past every hour for 26 years at six stations; rain in SPELLS (the study's unit is the
hour and the spell, so chance is drawn spell by spell, never report by report); everything invented.

- **V1, nothing there.** Spells begin at random, with lengths from an exponential law of mean three hours; the wind
  turns in runs of half a day and has nothing to do with the rain. Pass: over 200 such worlds the range of D holds
  nought in 180 to 198, and likewise the range of Run_east - Run_rest and of Day_east - Day_rest.
- **V2, a confound.** As V1, but two stations are wetter (longer spells) AND have the east wind three times as
  often, and winter has both longer spells and more east wind. Pass: the pooled difference of w24 is above 0.3 hours
  and the stratified D has a range that holds nought in 180 to 198 of 200 worlds.
- **V3, an effect of known size.** Spells that begin with the wind in the east are twice as long on average. The
  true D, Q and Run difference come from one run of 2,000 years; pass: in 200 worlds of the study's size the ranges
  hold the truth in 180 to 198, and D's range is clear of nought in at least 190.
- **V4, weather in runs of days.** As V1, but spells come only on unsettled days, which come in runs (mean run five
  days), and cross the stations an hour apart; the wind is the same at all stations and changes with the runs of
  days. Pass: as V1. (This is the test of the unit of redrawing.)
- **V5, the definitions.** One spell of exactly three hours every second day at 09:20, the wind in the east on days
  whose number in the month is odd. Pass: every spell is an onset and a case; w24 is 3 and run is 3 for every case
  (the onset report and the reports through 12:20 are wet: hours 1, 2 and 3); day is 0; the share of EAST cases is
  the share of odd-numbered days among the days with a spell.

If a world fails, the program (or, if the fault is the sheet's, the sheet) is mended and all are run again before
the seal; what failed is told on the page.

## What I have seen, and what I have not

- Everything of this afternoon's study: the share of wet reports by airfield, how often rain before one hour is over
  four hours later (about six times in ten, at every hour of the day), the airfields' years, the list of weather
  groups. From it I know roughly how long English rain lasts; nothing in it is by wind.
- Wind groups in the text of a few dozen reports that I printed while looking at formats (two days of Heathrow in
  1955, 1985 and 2015; rows of Cardiff in October 2019; a few rows of Heathrow whose times disagreed). No count of
  wind of any kind, and no report's wind set beside its rain.
- NOT seen: how often the wind is in each quarter at these airfields; any figure of rain by wind.

## What is not promised

- That an airfield's wind at the moment rain begins is the direction the rain "comes from". Rain comes with the
  weather system, whose path is not the surface wind; the saying's makers judged by the wind they felt, and so does
  this count.
- Rainfall amounts; Scotland, Wales and Ireland; years before 2000.
