# "Rain before seven, fine by eleven": a test on English airports' weather reports

Written on 13 December 2026 before the reports were fetched; mended once after three fresh readers and my checker read
the first draft (kept as `sheet/first-expectations-seven.md`; their lists are in `readers/` and in the checker's report
check-self-48). FRESH ground: I have made no study of rain by the hour before.

## The saying, and three senses in which it could be true

The English saying is that if it rains early in the morning the rain will be over by late morning. The Met Office's
page on weather lore says it is often right, because rain belts from the Atlantic usually pass within a few hours;
nothing I found gives a count (`sheet/prior-search.txt`: two queries, not a survey).

- (i) Most of the time: after rain before seven, is eleven dry more often than not?
- (ii) Against an ordinary morning: eleven is usually dry in England whatever went before, so (i) alone says little.
  How much likelier is a wet eleven after rain before seven than without it?
- (iii) About the morning: is rain before seven better or worse news for four hours later than rain before any other
  hour? This is asked of the ratio in (ii), hour by hour, never of the raw share, which follows the daily round of
  rain with nothing else there.

## The data (fixed now)

- Source: the Iowa Environmental Mesonet's archive of airport weather reports (METAR and specials), its download
  service, one station and one year a request, columns `wxcodes` and `metar`, times in universal time.
- Stations (large English airfields spread over the country, chosen before any of their reports were seen but two days
  of Heathrow's): Heathrow EGLL, Gatwick EGKK, Stansted EGSS, Birmingham EGBB, East Midlands EGNX, Manchester EGCC,
  Liverpool EGGP, Leeds Bradford EGNM, Newcastle EGNT, Bristol EGGD, Exeter EGTE, Norwich EGSH, Southampton EGHI.
- Years 2000 to 2025. Heathrow's 10 and 11 March 2015, which I have seen, are left out.
- The clock: the program turns each report's time into civil time in England (the zone `Europe/London`: Greenwich time
  in winter, summer time in summer). Each report's time is first held to the day, hour and minute in its own text (the
  group ending in Z); a report that disagrees is unusable, and if more than 1 in 1,000 of a station's reports disagree
  the program stops.
- Rows of one station with one time are ONE report, wet if any of them is wet.
- A report is USABLE if its text does not contain `IEM_DS3505` (the archive's mark for a report rebuilt from another
  archive), is not missing, and has no token of exactly two slashes among its space-separated tokens (what an automatic
  station sends when it cannot tell the weather).
- Reading `wxcodes`: `M` or empty is no weather. Otherwise split on spaces; strip one leading `+` or `-`; a group that
  begins `VC` (in the vicinity) or `RE` (recent) is not counted. A usable report is WET if a counted group contains
  `RA` or `DZ`. Otherwise it is DRY. Before any share is reckoned the program prints every distinct group with its
  count and how this rule classed it; the rule is not changed after that list is seen.
- A station-year SEES at a clock hour if at least 2 in 100 of its usable reports in that clock hour carry a weather
  group of any kind (mist and fog count). This reads no rain as such; it guards against hours in which a station sends
  reports without watching the weather, which the rule above would score as dry.
- For a clock hour h: the BEFORE window is the 60 minutes before h o'clock (for seven: 06:00 to 06:59); the AFTER
  window is the 60 minutes from h + 4 o'clock (for seven: 11:00 to 11:59: "by eleven" is read as from eleven on). A
  station's day is a CASE for h if each window holds at least two usable reports, the station-year sees at the clock
  hours of both windows, and neither window touches a day on which the clocks change. All usable reports in a window
  count, specials too. A case belongs to the day and month of its h o'clock. It has "rain before h" if any report of
  the before window is wet, and is "fine by h + 4" if none of the after window is.
- A station-year is USED if at least 250 of its days are cases for seven; a station is KEPT if at least 10 of its years
  are used. A station-year is ROUND THE CLOCK if it has at least 250 cases at every one of the 24 hours; a station is
  round the clock if at least 10 of its years are.
- Floors: if fewer than 8 of the 13 are kept the study is told of the kept airfields by name and "thirteen" is not
  said; if fewer than 4, there is no study. If fewer than 4 stations are round the clock, S3 and S4 are not scored and
  the page says so. The page prints the table of station-years used, and says "2000 to 2025" only of stations with all
  26 used.

## The figures (each named for what kind of thing it is)

- **p7**: among the cases for seven with rain before seven, in the used years of the kept stations, the share fine by
  eleven. A share of station-mornings; "pooled" means that every station-morning counts once.
- **q7**: the same share among cases WITHOUT rain before seven. **b7**: among all cases for seven.
- **r7**: how many times likelier a wet eleven is after rain before seven than without it, reckoned WITHIN each
  station and month of the year and combined (the Mantel-Haenszel ratio over the strata station x month of the year),
  so that a wetter airfield or season cannot make it by itself. A ratio of two shares.
- **p_h, q_h, b_h, r_h** for h = 0 to 23: the same four for every clock hour, on the round-the-clock station-years
  only, so that every hour rests on the same places and years.
- **Ranges**: 2,000 redrawings of the 312 calendar months with replacement (a month is one unit, with all its days and
  stations: one rain belt crosses many airfields, and unsettled weather runs for days); the middle 95 in 100; every
  share, ratio and difference is reckoned anew within each redrawing. Generator: numpy's `default_rng(20261213)`.

## Lines (first chance, then the chance after my rule for fresh ground: 0.10 off a first chance from 0.50 to 0.80, ends included)

- **S1** (sense i). p7 is above 0.50, and so is the lower end of its range. First 0.85, final 0.85.
  Priced from the Met Office's "often right" and from knowing that fronts take a few hours to pass.
- **S2.** p7 lies from 0.60 to 0.80. First 0.60, final 0.50. A guess at a size, from nothing counted.
- **S5.** b7 is at least 0.88. First 0.60, final 0.50. From knowing that it rains in England about a tenth of the time.
- **S6** (sense ii). r7 is at least 3 and the lower end of its range is above 2. First 0.80, final 0.70. This line is
  not for or against the saying: it says how bad the news of early rain is, and it is the one figure here that is 1
  when one hour's rain says nothing of another's.
- **S3** (sense iii). r7 is above the unweighted mean of the 23 other r_h, and the range of the difference is clear of
  nought: early rain is worse news than rain at the average hour. First 0.55, final 0.45. My reason: rain at six in the
  morning is mostly from fronts, which last; afternoon rain is more often showers, which do not. If S3 fails with the
  difference below nought and its range clear, that tells against the reason.
- **S4** (sense iii). The mean of r_h over h = 13 to 19 is below the mean over the other 17 hours, and the range of the
  difference is clear of nought: afternoon rain is the best news. First 0.50, final 0.40. The same reason.
- **S8.** Every kept station has its own p7 above 0.50. First 0.75, final 0.65. From S1 and from not knowing how much
  the airfields differ. The page prints the least number of rainy mornings behind any station's share.

The lines are scored on rain and drizzle as defined above, and on nothing else.

## Printed beside the lines; these score nothing, and none is brought in afterwards to rescue a line

- A second reckoning in which WET is any falling precipitation (a counted group containing `RA DZ SN SG PL GR GS IC`
  or `UP`, but not one beginning `DR` or `BL`, drifting and blowing). If it falls on the other side of a line's mark,
  the page says so in one sentence and the line's score stands.
- The same with the clock kept at Greenwich time all year (seven by the sun, as the saying's makers knew it).
- By half-years (April to September, October to March): p7, q7, r7.
- The share fine after one, two, three, four and six hours (after windows from h + 1 ... h + 6 o'clock), at seven.
- By station: p7, q7, b7, the number of rainy mornings, and the share of automatic reports (`AUTO` in the text) in the
  before and the after window.

## Reading rules (fixed now)

- S1 holds: "after rain before seven, eleven was dry p7 times in ten". p7 on either side of 0.50 with a range that
  reaches 0.50: "about as often as not". p7 and its whole range below 0.50: "more often than not it was still raining".
- Always beside that sentence: "an ordinary morning was dry at eleven b7 times in ten, and a morning without rain
  before seven q7". The ratio is told against "a morning without rain before seven", never "an ordinary morning".
- S2 and S5 held or failed: the page says where the figure fell and what I had guessed. Nothing more hangs on them.
- S6: "rain before seven made a wet eleven r7 times as likely" with its range, whatever r7 is; if the range reaches 1,
  "these reports cannot show that early rain makes a wet eleven likelier".
- S3: if the range of the difference is clear of nought AND the difference is at least a tenth of the mean of the
  others: "worse news at seven than at the average hour" (or "better", the other way). Otherwise: "no better and no
  worse news at seven than at the average hour, as far as these reports can tell". "Most hours" is not said.
- S4: held: "rain in the afternoon is the best news"; failed with the difference the other way and its range clear:
  "the worst"; otherwise "no different, as far as these reports can tell".
- S8: held: "at every one of the N airfields"; failed: the airfields below 0.50 are named with their counts.
- Nothing here says why. Fronts and showers are my guess at a reason, not a finding.

## Made-up worlds, run by the scoring program before the real reports (the program is fingerprinted with this sheet)

Reports at 20 and 50 minutes past every hour for 26 years; all shares invented.

- **W1, nothing there.** Four stations of different wetness (wet shares 0.05, 0.08, 0.11, 0.14 at the mean), each
  report wet by chance with a share that follows a daily round and the season and nothing else. Pass: r7 from 0.93 to
  1.07; r_h's range holds 1 at 21 or more of the 24 hours. (The first form of this sheet also asked for p_h within 0.01
  of b_h. The first run of the worlds showed that to be my mistake and not the program's: with wet and dry airfields
  and seasons pooled, the rainy mornings come more from the wet ones, and p_h falls below b_h, by up to 0.04 in this
  world, with nothing there. That is why r is reckoned within station and month. The first run is kept as
  `out/worlds-first.out`; p_h less b_h is printed and has no pass mark.)
- **W2, spells of fixed length** begun at random, 0.08 of the time wet. Two hours: a spell seen before h is over by
  h + 4, so p_h is b_h within 0.02. Twenty-four hours: a spell wet at h - 40 or h - 10 minutes began in a stretch of
  1,440 minutes and still rains at h + 260 minutes if it began in the last 1,170 of them, so p_h is 1 - 1170/1440 =
  0.19 within 0.03, at every hour.
- **W3, a silent station.** As W1, with the wettest station unusable from 23:00 to 04:59. Pass: it is kept for seven
  and is not round the clock; p_h and r_h on the round-the-clock set are those of the other three alone.
- **W4, a known answer in the middle, many times.** Settled and unsettled days in runs (mean run five days); on
  unsettled days rain spells with lengths drawn from an exponential law of mean three hours, crossing six stations an
  hour apart. The true p7 and r7 come from one run of 2,000 years; then 200 worlds of the study's size. Pass: the
  95-in-100 ranges of p7 and of r7 hold the truth in 180 to 198 of the 200.
- **W5, the clock.** Rain planted only from 06:00 to 06:59 civil time on every day of January and July: every such day
  is a case with rain before seven; no day has rain before six or before eight.
- **W6, specials.** As W4 once, with an extra report at the minute each spell begins: p7 and r7 printed with and
  without the extras. No pass mark; it shows what "all reports count" does.

If a world fails, the program is mended and all are run again before the seal; what failed is told on the page.

## What I have seen, and what I have not

- The archive's list of British stations with the dates their records begin.
- Two days of Heathrow's reports from each of March 1955, 1985 and 2015: the first four days are rebuilt reports (one
  an hour in 1955, three an hour in 1985) with no weather group; in 2015 real reports at 20 and 50 past, four of 95
  automatic, no rain, no weather group at all. All six days are in winter time.
- After the readers' lists, and so as not to write rules for columns I had never seen filled: Cardiff's reports
  (EGFF, not one of the thirteen) for 1 to 14 October 2019, 672 of them: weather groups such as `-RA`, `SHRA`,
  `RADZ`, `TS +SHRA`, `VCSH`; recent rain (`RERA`) stands in the text and not in `wxcodes`; 573 of the 672 are
  automatic and still carry weather groups; no token of two slashes; every time equal to its Z group; wet by
  `wxcodes` and wet by the text agree in all 672.
- The first draft's program run on its made-up worlds, which showed me (as it showed all four readers from the sheet
  alone) that the raw share by hour follows the daily round with nothing there; and this program's two runs on the six
  worlds above (`out/worlds-first.out`, `out/worlds.out`). All of that is made-up rain.
- NOT seen: any report of the thirteen stations but those two days; any report in summer time from them; any token of
  two slashes; which years of which station are rebuilt.

## What is not promised

- That airports' reports see all rain: drizzle between reports is missed, and a sensor before seven and an observer at
  eleven do not see alike (the share of automatic reports by window is printed for that).
- Scotland, Wales and Ireland; years before 2000; rain gauges. The saying is older than airports and than summer time.
