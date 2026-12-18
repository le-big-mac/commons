# The Seven Sleepers and the lean of summers: 31 German stations (the sheet)

Written on 17 December 2026, before any figure of the German records was reckoned. It follows the study of St Swithin's forty
days at Oxford (`~/swithin`, sealed and run the same day), whose kindest line failed narrowly: over summer's start days, a wet day
is followed by +0.23 more rain days on days 11 to 40 than a dry one, give or take 0.14 (the draws' middle 95 in 100: -0.03 to
+0.50), where I had priced "clear" at 0.75. My checker's word on it: "One station at 1.7 give-or-takes is a reason to look again
elsewhere and not a reason to look harder here." This is the look elsewhere, with the forecasts informed by Oxford. Germany has
its own St Swithin: the Seven Sleepers' day (Siebenschlaefer, 27 June), "as the weather is on the Seven Sleepers' day, so it
stays for seven weeks"; and German weather services say of it what nobody says of St Swithin, that it holds (in the south, 60 to
70 years in 100: `sheet/prior.md`). So the sheet asks two things of the same records.

## The questions

1. **Do summers lean?** Taken together, do the German stations show what Oxford could not quite show: that a wet day in summer
   is followed by more wet days on days 11 to 40 after it than a dry day is?
2. **The Seven Sleepers.** Does the weather of the period from 27 June to 7 July tell of the seven weeks after it, by rain and
   by warmth; as often as the services say; more in the south than in the north; and more than any other eleven days of early
   summer would?

## The records and the rule that chose them

- The daily climate records ("KL", historical) of the German weather service (Deutscher Wetterdienst, open data; free to use
  with the source named). From the station list: **every station whose entry begins on or before 1 January 1900 and which still
  runs** (the entry ends in December 2026): 31 stations. Fetched today, 06:02 to 06:08 UTC; the list, the directory listing and
  the 31 files are in `data/dwd/` (not to be published: the service's own files). Of each file the program reads two columns:
  RSK (the day's rain, mm) and TMK (the day's mean temperature); -999 is "wanting".
- **Years 1882 to 2025**, so that the stretches of 29 years begin where Oxford's did (1882, 1911, 1940, 1969, 1998; the last has
  28 years). Nothing before 1882 is used.
- **A wet day is a day with 1.0 mm or more.** At Oxford the record's own rule was 0.2 mm, and the checker found there that how
  finely the gauge was read had changed four times; at 31 stations I cannot know how each was read in each decade, and a change in
  the reading inside a stretch makes a false lean (case 5 of the self-check). One millimetre is the usual "wet day" and is not
  touched by how small amounts were read. 0.1 mm (the German "day with rain") is told beside and has one line (L9).
- **A station is used if it has 60 or more years with the start day 7 July and its forty days on record.** By `out/count.out`
  (which prints years and no figure of rain or warmth) the rule keeps 30: Lichtentanne has 30 years and is left out. The
  shortest kept are Nuernberg (70 years), Freiburg (76), Kubschuetz and Mannheim (82).
- **South** = latitude below 50.0 N by the station list: 8 stations (Hohenpeissenberg, Freiburg, Weissenburg-Emetzheim,
  Regensburg, Nuernberg, Mannheim, Heinersreuth-Vollhof, Geisenheim; the last two lie at 49.97 and 49.99). **North** = 52.5 N or
  more: 7 stations (Putbus, Greifswald, Kirchdorf/Poel, Norderney, Schwerin, Waren, Bremen). The other 15 are the middle; two of
  them are mountain tops (Brocken, Fichtelberg). The two limits were fixed before the count was run.

## The measures (the program's head says the same; `src/sw2.py`)

**The lean.** For a station, a start day and a year: X = was the start day a wet day; N2 = the number of wet days on days 11 to
40 after it. D = the mean of N2 in the years with X less the mean in the years without, reckoned within the stretches of 29
years and averaged (each stretch weighted by n1 n0 / (n1 + n0)): the measure of the Oxford sheet, days 11 to 40 alone. A
station's figure is the mean of D over summer's 92 start days; **the pooled figure is the mean of the stations' figures.** Its
range: the years are drawn again with replacement within each stretch, **the same draw for every station** (400 draws), because
the stations share their summers and are not thirty separate witnesses; "clear of nought" = the draws' middle 95 in 100 does
not hold nought. Told beside: days 1 to 10 (a spell's part); winter's start days; stretches of ten years in place of 29;
0.1 mm; south and north.

**The Seven Sleepers.** The services say the period counts and not the day, and give a hit rate, so the measure is a hit rate
of periods. E = the eleven days from 27 June to 7 July; A = the 49 days after (8 July to 25 August). By RAIN: a period is wet or
dry as its count of wet days (ties broken by its rain in mm) lies above or below the middle value of the same station's years
in the same stretch of 29 years; a year at the middle value is left out. By WARMTH: the period's mean temperature, less the
mean of the same period in the station's other years within 15 years either side (so that the warming of the record does not
make hits), classed warm or cool in the same way. A hit is a year whose A has the class of its E. A station's hit rate is hits
over years classed; a group's is the mean of its stations'. Chance gives 50 in 100. Its range: the years' E-classes are dealt
again among the years of each stretch, **the same deal for every station** (2,000 deals); "clear of chance" = outside the
deals' middle 95 in 100. Told beside: the same with ten days left out after the period (A = 18 July to 25 August), where a spell
that straddles the period's end has no part; the same with the classes taken within stretches of ten years (a step or a drift
in a station's measuring inside a long stretch makes false hits as it makes a false lean); and the place of the Seven Sleepers' period among the 61 placings of an eleven-day
period beginning on 1 June to 31 July, each with its own 49 days after.

What the measure of the Seven Sleepers is NOT: the services do not say how their 60 to 70 in 100 was reckoned (the searches
found no method; it may rest on weather types over Europe and not on a station's rain). A hit rate by station rain and station
warmth, classed at the middle value, is my reading of "the weather stays as it was". If it comes out near 50, that is a finding
about this reading.

## What I have seen

- **Oxford, in full** (the study before this one): the lean +0.23 (0.14) at 0.2 mm, not clear; winter -0.04; days 1 to 10 +1.13;
  the first not-clear day the ninth; 1976 and the other years of the first picture.
- **The pilot** (`out/pilot.out`): the sums of this sheet on Oxford, 1882 to 2025, at 1.0 mm, run before pricing so that the
  prices stand on something measured. Lean, days 11 to 40: **+0.210, give or take 0.118** (-0.025 to +0.429; not clear); with
  stretches of ten years +0.230; days 1 to 10 **+0.750**; winter +0.027; at 0.1 mm +0.282 (0.151). Seven Sleepers at Oxford:
  rain hit rate **59.6** (one station's chance range 41.2 to 58.1: clear), with ten days left out 55.9; warmth 52.9, with ten
  days left out 54.4. Among the 61 placings: rain from 41.2 to 61.8, the middle one **54.4**, the Seven Sleepers' placing
  **second**; warmth from 48.5 to 69.9, the middle one **56.6**, the Seven Sleepers' placing 51st.
- **Of the German records: the station list** (names, places, heights, dates), **the directory listing** (file names; the file
  of Kubschuetz begins in 1936 though its entry in the list begins in 1863), the member names and the header line of one file,
  and `out/count.out` (years, no figure). **No value of rain or temperature of any German station, and no figure made from
  one.** The program's `real` refuses until the seal.
- **The self-check** (`out/check.out`: made-up records only) and `out/nullcal.out` (below).
- **Two searches of the web, summaries only** (`sheet/prior.md`): the services' 60 to 70 in 100 for the south, up to 80 for the
  Alpine foothills, nothing or less for the north; the period, not the day; no method given; no study with a hit rate from
  station series found.
- **From memory, not looked up:** that chains fitted to daily rain give too little spread between years' totals (the writers on
  rainfall models call it overdispersion; Katz and Parlange, Wilks, and for Britain Gregory, Wigley and Jones are the names I
  remember), which is a lean by another name, so I expect a lean to be real and small nearly everywhere; that some German
  summers were dry or hot almost throughout (1947, 1976, 2003, 2018) and some wet (1954, 2002 in parts); the explanation the
  services give for the rule (the path of the westerly winds over Europe settles about the turn of June and July); that the
  rule's day is also given as 7 July because of the calendar change. No figure for any German station.

## The self-check (`sw2.py check`, made-up records of 8 stations; CHECK PASSED)

- No memory: lean +0.023 (0.017); hit rates 52.9, 52.2, 52.1, 49.0.
- Spells only (planted +0.429 in days 1 to 10): +0.425; days 11 to 40 +0.025 (0.031); rain hit rate 50.3.
- Summers that lean together (planted +0.357): +0.342 (0.058); rain hit rate 54.6 for 54.9 with endless years; warmth 59.3 for
  58.6; with ten days left out 52.5 for 54.4 and 56.9 for 56.2.
- **Are the ranges right when the stations share their summers?** 24 records: the pooled figure wanders by 0.057 from record to
  record; the draws tell 0.057 with one draw for all stations, and 0.041 (too narrow) with a draw for each station by itself.
- **A step in the measuring** (20 more wet days in 100 from 1925 on, no lean): a false lean of +0.242 with stretches of 29
  years (expected about +0.249), +0.051 with stretches of ten (expected about +0.073). That is what line L6 is for. The same
  step makes false hits: the rain hit rate is 54.3 (called clear of chance) with the classes taken within 29 years and 53.0
  (not clear) within ten.
- Years wanting (blank decades, a late start, a station too short): the short one left out, +0.435 (0.063) for +0.357.
- Warmth with a trend and nothing else: 52.3 for 54.0 with endless years (the day-to-day memory alone); the trend adds nothing.
- **Are the deals right when the stations share their weather but nothing ties the period to the days after?** 60 records:
  called clear in 6 (5 in 100 would be 3).
- **One thing that came out oddly, told here:** in the trend case the rain, which has no memory at all, gave a hit rate of
  45.3, which the deals call clear of chance. I held the range to 240 further records with no memory (`src/nullcal.py`,
  `out/nullcal.out`): mean 49.93, spread 1.54 where the deals tell 1.5; 10 of 240 further than two such from 50, one further
  than three. So the range is right and that record was a rare one (about one in a thousand); it stays in the check's output
  as it fell.

## The one thing that could sink it, and its price

**A lean made by the measuring.** A station that was moved, or whose gauge or observer changed, finds more or fewer wet days
from some year on; inside a stretch of 29 years that is a difference between years, and the measure cannot tell it from
summers that lean (case 5). Thirty stations over 144 years have had many such changes; I have read no station history. What
stands against it: one millimetre is not a matter of fine reading; a step is one event in a stretch, where a lean is a
difference between every pair of years; and stretches of ten years leave a step far less room and a lean nearly all of its own
(Oxford: +0.230 for +0.210). So the pooled figure is told with its ten-year figure beside it, and if the ten-year figure is
less than half of it, the lean is told as "may be a matter of the measuring". **Price that this happens (L6 fails, given a
pooled figure above nought): 0.15.**
For warmth the same danger is smaller than it looks: a step of some tenths of a degree is small beside the spread of an
eleven-day mean from year to year (about two degrees), and each year is set against its neighbours of 15 years either side; a
step of 0.3 degree would add about half a hit in 100 by my arithmetic. The end of the record is the worst place for the
warming (the last years have neighbours on one side only); the trend case of the check shows nothing from 0.04 degree a year.

Second, smaller: **the files are not what I take them for** (a station's rain infilled from a neighbour, or two stations under
one number). The count shows only the years. Not priced; the page will say that I have read no station history.

## The lines and their prices

Each price is my chance that the line HOLDS. The sizes come from the pilot unless said.

**The lean** (wet day 1.0 mm; summer's start days; days 11 to 40; pooled over the stations used; one draw of the years for all).

- **L1 (0.68).** The pooled figure is above nought and clear of it. *Size:* Oxford's +0.21 at 1.0 mm. One station of 144
  years has a give or take of about 0.12; thirty that share their summers, I reckon, about 0.08 (as if four to six stood
  alone). A true lean of 0.2 would then be clear nearly always, one of 0.12 about half the time.
- **L2 (0.68).** It lies between +0.10 and +0.35 wet days in thirty.
- **L3 (0.78).** At least 70 in 100 of the stations used have their own figure above nought (21 of 30).
- **L4 (0.62).** Summer's pooled figure is larger than winter's (Oxford: +0.21 against +0.03).
- **L5 (0.25).** Winter's pooled figure is above nought and clear of it.
- **L6 (0.85).** With stretches of ten years the pooled figure keeps half its size or more. Counted only if the pooled figure
  is above nought.
- **L7 (0.72).** Days 1 to 10: the pooled figure lies between +0.5 and +1.0 wet days (Oxford +0.75; I expect German summers,
  with more thunder and shorter spells, a little lower).
- **L8 (0.50).** The south's figure is larger than the north's. I have no reason either way.
- **L9 (0.68).** With a wet day at 0.1 mm the pooled figure is above nought and clear of it (hangs on L1).

**The Seven Sleepers** (the period 27 June to 7 July and the 49 days after; hit rates; chance 50).

- **S1 (0.85).** RAIN, the south: the hit rate is below 60 in 100. *Size:* the middle placing at Oxford gives 54.4; what a lean
  of Oxford's size and spells would give is about 54 (case 3 of the check, with a larger lean, gives 54.9). The south's eight
  stations lie close together; I reckon their give or take at about 3. Against the line: Oxford's own figure for this very
  period is 59.6.
- **S2 (0.45).** RAIN, the south: above 50 and clear of chance.
- **S3 (0.62).** RAIN, all stations: above 50 and clear of chance (a rate near 54.5 with a give or take near 2).
- **S4 (0.55).** RAIN: the south's hit rate is above the north's (the services say so; I have nothing else).
- **S5 (0.75).** WARMTH, the south: above 50 and clear of chance. *Size:* the middle placing at Oxford gives 56.6, and I expect
  warmth to last longer inland than at Oxford: 57 to 60, with a give or take of about 3. Against: Oxford's figure for this
  very period is 52.9.
- **S6 (0.68).** WARMTH, the south: between 55 and 65 in 100.
- **S7 (0.45).** WARMTH: the south's hit rate is above the north's (the north's stations lie on two seas, and the sea
  remembers).
- **S8 (0.80).** WARMTH, all stations, ten days left out after the period: above 50 and clear of chance.
- **S9 (0.78).** RAIN: the Seven Sleepers' placing is not among the top six of the 61. Chance alone would say 0.90; the
  services say the period is the one that counts, and at Oxford it is second.
- **S10 (0.88).** WARMTH: likewise (at Oxford it is 51st).

Nineteen lines; they are fewer than nineteen separate forecasts (L2, L3, L6 and L9 hang on L1; S2 on S3; S6 on S5).

## What each outcome would be told as

- **The lean.** Read on L1's figure with its range. Clear and above nought, and L6 holds: taken together the German stations
  show that summers lean, by so many wet days in thirty, with Oxford's figure beside it; said as a lean of summers and not as
  forty days of anything. Clear, and L6 fails: a lean is in the figures and may be a matter of the measuring; the ten-year
  figure is the one told. Not clear: the German stations, too, cannot tell a lean of the size of the range's upper mark from
  none. The stations' own figures are not told one by one as findings; "the south more than the north" is told only if the
  range of the difference does not hold nought, and otherwise as "not shown to differ".
- **The Seven Sleepers, by rain.** Read on S3 (all stations) and S2 (the south) with the deals' range. Clear: the period does
  tell of the seven weeks after it, in so many years of 100 where chance gives 50. Not clear: by a station's rain the records
  cannot tell the rule from chance. Beside either: the services' 60 to 70. If the south's rate is below 60 and its distance
  below 60 is more than twice the give or take, "the south does not reach the services' 60 by this reading"; if not, "the
  records cannot say whether it does".
- **A matter of the measuring?** Beside each hit rate of all stations stands the rate with the classes taken within stretches
  of ten years. If that rate's distance above 50 is less than half the distance of the 29-year rate, the hits are told as
  "may be a matter of the measuring", and the ten-year rate is the one told.
- **By warmth.** The same on S5 and S8. If warmth holds and rain does not, that is told as: the rule is a rule of warm and cool
  more than of wet and dry.
- **Is the period special?** Read on S9 and S10: "the Nth of 61". Among the top six is told with the fact that chance does that
  six times in 61, and that the 61 placings overlap and are not 61 trials.
- **Ten days left out.** If the rain rate falls to chance with ten days left out and stands with them in, the rule is told as
  a spell running on, as the days 1 to 10 were at Oxford.
- **The claim itself.** Nothing here can show the services wrong about their own reckoning, which I have not seen. The page
  says what a station's rain and warmth give under the reading written down above.

## Looks named now, to be made after the run whatever it shows (not counted)

The table of the stations (their own figures, with latitude and height); the hit rates stretch by stretch; the 61 placings as a
curve, by rain and by warmth, south and north; Oxford's figures beside; the seven weeks split in two (does the tie reach the
last three weeks?); the same hit rates for St Swithin's day's own period at these stations is NOT named and would be fishing.

## Files under the seal

`sheet/sheet.md`, `sheet/prior.md`, `src/sw2.py`, `src/nullcal.py`, `out/check.out`, `out/nullcal.out`, `out/pilot.out`,
`out/count.out`, the 31 station files and the two lists in `data/dwd/`, the Oxford record and its notes, and the checker's
report on this design.
