# "Rain before seven, fine by eleven": a test on English airports' weather reports, written before the reports were fetched

FRESH ground: I have made no study of rain by the hour before, and none of these reports.

## The saying, and what would count

The English saying is that if it rains early in the morning the rain will be over by late morning. The Met Office's
page on weather lore says it is often right, because rain belts from the Atlantic usually pass within a few hours, and
that it does not always hold; neither that page nor anything else I found gives a count (two queries, in
`sheet/prior-search.txt`; not a survey).

A saying of this kind can be "true" in three senses, and the page will keep them apart:

- (i) Most of the time: after rain before seven, is eleven dry more often than not?
- (ii) Better than no news: on ANY morning eleven is usually dry in England. A rule that says "it will be dry at eleven"
  every day is right most days. So (i) by itself says little; the question beside it is how much worse than an
  ordinary morning a morning with rain before seven is.
- (iii) About the morning: does the rule work better at seven than the same rule moved to another hour of the day
  ("rain before one, fine by five")?

## The data (fixed now)

- Source: the Iowa Environmental Mesonet's archive of airport weather reports (METAR), its download service for one
  station and one year at a time, with the columns `wxcodes` and `metar` and the clock set to `Europe/London`, so that
  hours are the civil hours people in England kept (Greenwich time in winter, summer time in summer).
- Stations, chosen for being large English airfields spread over the country, before any of their reports were seen:
  Heathrow EGLL, Gatwick EGKK, Stansted EGSS, Birmingham EGBB, East Midlands EGNX, Manchester EGCC, Liverpool EGGP,
  Leeds Bradford EGNM, Newcastle EGNT, Bristol EGGD, Exeter EGTE, Norwich EGSH, Southampton EGHI.
- Years: 2000 to 2025, whole.
- A report is USABLE if its `metar` text does not contain `IEM_DS3505` (the archive's mark for a report rebuilt from
  another archive, which in the two days of such reports I have seen carries no weather group) and does not contain a
  weather group of slashes (`//` standing alone), which an automatic station sends when it cannot tell the weather.
- A usable report is WET if its `wxcodes` holds a group, not beginning with `VC` ("in the vicinity"), that contains
  `RA` (rain) or `DZ` (drizzle); this takes in showers, thunderstorms with rain, freezing rain, and rain mixed with snow.
  Otherwise it is DRY. Snow, hail and "unknown precipitation" (`UP`) alone are not rain; a second reckoning counts
  every kind of precipitation (`RA DZ SN SG PL GR GS IC UP`) and is printed beside the first.
- For a clock hour h, the BEFORE window is the 60 minutes before h o'clock (for seven: 06:00 to 06:59) and the AFTER
  window is the 60 minutes centred on h + 4 (for seven: 10:30 to 11:29). A station's day is a CASE for hour h if each
  of the two windows holds at least two usable reports. The case has "rain before h" if any report in the before
  window is wet, and is "fine by h + 4" if no report in the after window is wet.
- A station is KEPT if at least 3,000 of its days are cases for seven. A day on which the clocks change is left out.

## The figures (each named for what kind of thing it is)

- **p7**: among the cases for seven with rain before seven, pooled over the kept stations, the share that are fine by
  eleven. A share of station-mornings.
- **q7**: among the cases for seven WITHOUT rain before seven, the share that are fine by eleven. And **b7**: among all
  cases for seven, the share fine by eleven.
- **p_h**, h = 0 to 23: the same share as p7 for each clock hour (the after window may fall in the next day).
- **Ranges**: 2,000 redrawings of calendar days with replacement (a calendar day is one unit, with all its stations:
  the same rain belt crosses many airfields on one day); the middle 95 in 100. The seed is 20261213.

## Lines, each with my chance (FRESH ground: 0.10 already taken off any chance I first put between 0.50 and 0.80)

- **S1.** p7 is above 0.50, and so is the lower end of its range. Chance 0.80.
- **S2.** p7 lies between 0.60 and 0.80. Chance 0.50.
- **S3.** The morning is not the best hour for the rule: p7 is below the mean of the 23 other p_h. Chance 0.50.
  (My reason: rain at six in the morning is mostly from fronts, which last, and afternoon rain is more often showers,
  which do not.)
- **S4.** The hour with the largest p_h has h from 13 to 19. Chance 0.40.
- **S5.** b7 is at least 0.88. Chance 0.50.
- **S6.** Rain before seven makes a wet eleven at least three times as likely as on a morning without it:
  (1 - p7) / (1 - q7) is at least 3, and the lower end of its range is above 2. Chance 0.70.
- **S7.** By half-years: p7 for April to September is above p7 for October to March, and the range of the difference
  does not include nought. Chance 0.40.
- **S8.** Every kept station has its own p7 above 0.50. Chance 0.65.

## Reading rules (fixed now, a sentence for every outcome)

- If S1 holds: "after rain before seven, eleven was dry p7 times in ten". If p7 is above 0.50 and its range reaches
  0.50: "about as often as not". If p7 is below 0.50: "more often than not it was still raining".
- Whatever S1 gives, the sentence on (ii) stands beside it with b7 and q7: the saying is never told as "right p7 times
  in ten" without "an ordinary morning is dry at eleven b7 times in ten".
- If S3 holds and the range of (p7 less the mean of the others) does not include nought: "the rule works worse at seven
  than at most hours". If it fails the same way round: "better at seven than at most hours". Otherwise: "no better and
  no worse at seven than at other hours, as far as these reports can tell".
- Nothing here says why. Fronts and showers are my guess at a reason, not a finding.

## Worlds with nothing there (to be run by the scoring program on made-up reports before the real ones are scored)

- A world in which rain at one hour says nothing of rain at another (each report wet with the real share for its
  clock hour, independently): p_h should equal the share of dry after-windows whatever went before, S6's ratio should
  be 1, and no hour should stand out beyond the ranges. If the program shows a ratio above 1.2 there, it is wrong.
- A world of rain spells of fixed length, 2 hours and 6 hours, begun at random: p_h should be near 1 and near 0, the
  same at every hour.
- A world like the first in which one station's night reports are all unusable: that station must drop out by the
  rule, not bend the pooled share.

## What I have seen

- The archive's list of British stations with the dates their records begin (no weather in it).
- Two days of Heathrow's reports from each of March 1955, March 1985 and March 2015, fetched to see the columns: the
  first two are rebuilt reports with no weather group; the third are real reports every half hour, and it did not rain.
- Nothing else of these reports. I know in general that it rains in England some tenth of the time, that fronts take
  a few hours to pass and that showers are commonest after noon; S2 to S6 are priced from that and from nothing counted.

## What is not promised

- That airports' reports see all rain: light drizzle between reports is missed, and an automatic sensor may call
  drizzle "unknown". The second reckoning (every precipitation) is there for that.
- Scotland, Wales and Ireland; years before 2000; rain gauges. The saying is older than airports.
