# The Seven Sleepers and the lean of summers: 31 German stations (the sheet)

Written on 17 December 2026, before any figure of the German records was reckoned; mended the same morning after my checker's
read of the design (report 127: eleven findings, four of which had to be mended; all eleven taken; the sheet as it stood before
is `sheet/sheet-before-design-read.md`, and what changed is told at the foot). It follows the study of St Swithin's forty days
at Oxford (`~/swithin`, sealed and run the same day), whose kindest line failed narrowly: over summer's start days, a wet day is
followed by +0.23 more rain days on days 11 to 40 than a dry one, give or take 0.14 (the draws' middle 95 in 100: -0.03 to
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
  more: 7 stations (Putbus, Greifswald, Kirchdorf/Poel, Norderney, Schwerin, Waren, Bremen). The other 15 are the middle. Three
  stations are mountain stations: Brocken (1,135 m) and Fichtelberg (1,213 m) in the middle, Hohenpeissenberg (977 m) in the
  south. The two limits were fixed before the count was run.
- **The years are far more broken than the file names show.** Three of the south's eight begin late (Mannheim 1936, Freiburg
  1949, Nuernberg 1955); three kept stations have no countable summer at the end though the list says they still run
  (Fulda-Horas to 2024, Geisenheim to 2022, Nuernberg to 2024); and by the checker's count of which days are on record (it took
  no value), 87 of the 155 station-stretches are part filled, 59 full and 9 empty, and in 1882 to 1884 and in 1945 the Seven
  Sleepers' period with its 49 days is on record at fewer than 15 of the 31 stations.

## The measures (the program's head says the same; `src/sw2.py`)

**The lean.** For a station, a start day and a year: X = was the start day a wet day; N2 = the number of wet days on days 11 to
40 after it. D = the mean of N2 in the years with X less the mean in the years without, reckoned within the stretches of 29
years and averaged (each stretch weighted by n1 n0 / (n1 + n0)): the measure of the Oxford sheet, days 11 to 40 alone. A
station's figure is the mean of D over summer's 92 start days; **the pooled figure is the mean of the stations' figures.** Its
range: the years are drawn again with replacement within each stretch, **the same draw for every station** (400 draws), because
the stations share their summers and are not thirty separate witnesses; "clear of nought" = the draws' middle 95 in 100 does
not hold nought. Told beside: days 1 to 10 (a spell's part); winter's start days; stretches of ten years in place of 29;
0.1 mm; south and north; and the pooled figure with each station left out in turn (how many of the thirty leave it clear).
**Every station counts alike, and the ranges answer for these thirty stations and these years: they are not a sample of
Germany, and nothing here says what a thirty-first station would show.** Seeds, fixed in the program: 2026 for the draws, 2027
and 2028 for the deals (2029 and 2031 for the ten-year classes), 2035 for the differences.

**The Seven Sleepers.** The services say the period counts and not the day, and give a hit rate, so the measure is a hit rate
of periods. E = the eleven days from 27 June to 7 July; A = the 49 days after (8 July to 25 August). By RAIN: a period is wet or
dry as its count of wet days (ties broken by its rain in mm) lies above or below the middle value of the same station's years
in the same stretch of 29 years; a year at the middle value is left out. By WARMTH: the period's mean temperature, less the
mean of the same period in the station's other years within 15 years either side (so that the warming of the record does not
make hits), classed warm or cool in the same way. A hit is a year whose A has the class of its E. A station's hit rate is hits
over years classed; a group's is the mean of its stations'. Chance gives 50 in 100. Its range: the years' E-classes are dealt
again among the years of each stretch, **the same deal for every station** (2,000 deals); "clear of chance" = outside the
deals' middle 95 in 100. A station's blank years are dealt along with the rest, so the deal is not exact: by the checker's
trials with the real pattern of blank years over made-up weather it tells the true wandering of a group's rate or up to a tenth
more, never less. Told beside: the same with ten days left out after the period (A = 18 July to 25 August), where a spell
that straddles the period's end has no part; the same with the classes taken within stretches of ten years; the place of the
Seven Sleepers' period among the 61 placings of an eleven-day period beginning on 1 June to 31 July, each with its own 49 days
after; and **five differences of hit rates over all stations, each with a range of its own** (the years drawn again, one draw
for all stations and for both rates): warmth less rain; the 49 days less ten days left out (rain, warmth); classes within 29
years less within ten (rain, warmth).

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
  rain hit rate **59.6** (one station's chance range 41.2 to 58.1: clear), with ten days left out 55.9, with the classes
  within ten years 58.3; warmth 52.9, with ten days left out 54.4, within ten years 55.6. Among the 61 placings: rain from 41.2
  to 61.8, the middle one **54.4**, the Seven Sleepers' placing **second**; warmth from 48.5 to 69.9, the middle one **56.6**,
  the Seven Sleepers' placing 51st. Oxford's five differences all hold nought (warmth less rain -6.6, from -16.7 to +3.7).
- **Of the German records: the station list** (names, places, heights, dates), **the directory listing** (file names; the file
  of Kubschuetz begins in 1936 though its entry in the list begins in 1863), the member names and the header line of one file,
  and `out/count.out` (years, no figure). **No value of rain or temperature of any German station, and no figure made from
  one.** The program's `real` refuses until the seal. The checker kept the same bound (it took from my cache only which days
  are on record).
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

## The self-check (`sw2.py check`, made-up records; CHECK PASSED)

- No memory: lean +0.023 (0.017); hit rates 52.9, 52.2, 52.1, 49.0.
- Spells only (planted +0.429 in days 1 to 10): +0.425; days 11 to 40 +0.025 (0.031); rain hit rate 50.3.
- Summers that lean together (planted +0.357): +0.342 (0.058); rain hit rate 54.6 for 54.9 with endless years; warmth 59.3 for
  58.6; with ten days left out 52.5 for 54.4 and 56.9 for 56.2.
- **Are the ranges right when the stations share their summers?** 24 records: the pooled figure wanders by 0.057 from record to
  record; the draws tell 0.057 with one draw for all stations, and 0.041 (too narrow) with a draw for each station by itself.
  (The check's gate for this is now 0.8 to 1.25; it was 0.6 to 1.6, which the checker called loose.)
- **A step in the measuring** (20 more wet days in 100 from 1925 on, no lean): a false lean of +0.242 with stretches of 29
  years (expected about +0.249), +0.051 with stretches of ten (expected about +0.073). That is what line L6 is for. The same
  step makes false hits: the rain hit rate is 54.3 (called clear of chance) with the classes taken within 29 years and 53.0
  (not clear) within ten.
- Years wanting (blank decades, a late start, a station too short): the short one left out, +0.435 (0.063) for +0.357.
- Warmth with a trend and nothing else: 52.3 for 54.0 with endless years (the day-to-day memory alone); the trend adds nothing.
- **Are the deals right when the stations share their weather but nothing ties the period to the days after?** 60 records:
  called clear in 6 (5 in 100 would be 3).
- **The lines judged and the stations' table** (added after the design read: case 9, 30 made-up stations with a south and a
  north, one too short): 29 used; the nineteen lines judged as the figures above them say (L1 holds at +0.380, L2 fails at
  +0.380 for a planted +0.357, and so on); for a station alone the lines of south and north are "not counted".
- **The reader of the service's files** (case 10, a made-up file with the service's own header line): read as expected.
- **One thing that came out oddly, told here:** in the trend case the rain, which has no memory at all, gave a hit rate of
  45.3, which the deals call clear of chance. I held the range to 240 further records with no memory (`src/nullcal.py`,
  `out/nullcal.out`): mean 49.93, spread 1.54 where the deals tell 1.5; 10 of 240 further than two such from 50, one further
  than three. The checker made the law of that rate from 400,000 records: a bell of spread 1.54 with no fat tails; 45.3 or
  lower comes once in 850, as far either side once in 440. It is one odd record and not several oddities: its lean (-0.020)
  and the middle of its 61 placings (48.4) run low together. It stays in the check's output as it fell.
- **What the checker tried beyond this** (report 127; 30 or 31 made-up stations with the real pattern of blank years): a true
  lean of Oxford's size comes back (+0.212 for stretches of 29 years, +0.213 for ten; L6 never fails in 72 records with a true
  lean); my large step is caught by L6 in 24 records of 24; three steps a station of a size it can believe at 1.0 mm (0.03 in
  the chance of a wet day) make a false lean of +0.02; a drift, a change for some decades at ten stations, a slow fall and a
  yearly course inside the period make next to nothing.

## The one thing that could sink it, and its price

**A lean made by the measuring.** A station that was moved, or whose gauge or observer changed, finds more or fewer wet days
from some year on; inside a stretch of 29 years that is a difference between years, and the measure cannot tell it from
summers that lean (case 5). Thirty stations over 144 years have had many such changes; I have read no station history. What
stands against it: one millimetre is not a matter of fine reading; a step is one event in a stretch, where a lean is a
difference between every pair of years; and stretches of ten years leave a step far less room and a lean nearly all of its own
(Oxford: +0.230 for +0.210). So the pooled figure is told with its ten-year figure beside it, and if the ten-year figure is
less than half of it, the lean is told as "may be a matter of the measuring". **Price that this happens (L6 fails, given a
pooled figure above nought): 0.15.** (The checker would not raise it: in its trials L6 fails only with steps far larger than
it can believe at 1.0 mm, or beside a figure that is small.)

For the hit rates the ten-year classes are a blunter guard, and for warmth they are none. By rain, with 30 made-up stations,
the checker's rule "the ten-year rate keeps less than half the distance above 50" marked my large step in 18 records of 24 and
a true lean of Oxford's size in 3 of 24. By warmth a moved thermometer goes into both classings alike, because each year is
set against its neighbours of 15 years either side; the ten-year classes do not catch it. Its size, from the checker's trial
and not from my arithmetic: one step of 0.3 degree at every station adds about a tenth of a hit in 100, two steps of a whole
degree about one hit in 100. The trend case of the check shows nothing from 0.04 degree a year.

Second, smaller: **the files are not what I take them for** (a station's rain infilled from a neighbour, or two stations under
one number). The count shows only the years. Not priced; the page will say that I have read no station history.

## The lines and their prices

Each price is my chance that the line HOLDS. Where a size is measured, it says from what; where it is only my belief, it says
"wished". The ground is FRESH (stations I have never looked at; a rule I have never tested), informed by one measurement of
the same kind at Oxford; the prices are as I believe them, with nothing taken off.

**The lean** (wet day 1.0 mm; summer's start days; days 11 to 40; pooled over the stations used; one draw of the years for all).

- **L1 (0.62).** The pooled figure is above nought and clear of it. *Size:* Oxford's +0.21 at 1.0 mm (the pilot), and one
  station of 144 years has a give or take of 0.118 (the pilot). How much thirty stations that share their summers gain over
  one I cannot measure without their rain. Two hints. In the made-up world of case 4, eight stations that share the year's
  chance wholly and nothing day by day count as if four stood alone. In England, by the checker's sums (report 127), Oxford
  and two regional series go together by 0.71 to 0.79 from draw to draw and count as if 1.3 stood alone; regions are not gauges
  and those three are nested, so stations 200 to 600 km apart will share less. **The price stands on a pooled give or take of
  about 0.075 (as if two and a half stood alone; the checker's bracket is 0.06 to 0.105) and on a German lean about Oxford's
  size, itself uncertain (0.19, give or take 0.07).** At 0.075 a true lean of 0.21 is clear about 0.80 of the time and one of
  0.12 about 0.36; over my doubt about both, 0.62. (The sheet before the design read had 0.68 here and reckoned the size two
  ways at once: finding 3.)
- **L2 (0.70).** It lies between +0.10 and +0.35 wet days in thirty.
- **L3 (0.78).** At least 70 in 100 of the stations used have their own figure above nought (21 of 30).
- **L4 (0.62).** Summer's pooled figure is larger than winter's (Oxford: +0.21 against +0.03).
- **L5 (0.25).** Winter's pooled figure is above nought and clear of it.
- **L6 (0.85).** With stretches of ten years the pooled figure keeps half its size or more. Counted only if the pooled figure
  is above nought.
- **L7 (0.72).** Days 1 to 10: the pooled figure lies between +0.5 and +1.0 wet days (Oxford +0.75, measured; "a little
  lower in Germany, with more thunder and shorter spells" is wished).
- **L8 (0.50).** The south's figure is larger than the north's. I have no reason either way.
- **L9 (0.60).** With a wet day at 0.1 mm the pooled figure is above nought and clear of it (hangs on L1).

**The Seven Sleepers** (the period 27 June to 7 July and the 49 days after; hit rates; chance 50). The give or take of a
group's rate I cannot measure beforehand: I reckoned about 3 for the south and near 2 for all stations; the checker's English
hint puts them at 3 to 4 and 2 to 3, and the prices below take the wider.

- **S1 (0.85).** RAIN, the south: the hit rate is below 60 in 100. *Size:* a rate of about 54 stands on Oxford's middle
  placing (54.4, measured); a lean of Oxford's size with spells gives only 53.0 in the checker's made-up weather, so 53 to 54.5.
  Against the line: Oxford's own figure for this very period is 59.6.
- **S2 (0.30).** RAIN, the south: above 50 and clear of chance (a rate of 54.4 is clear 0.31 of the time at a give or take
  of 3).
- **S3 (0.45).** RAIN, all stations: above 50 and clear of chance (a rate of 54.5 is clear 0.61 of the time at 2 and 0.39
  at 2.7).
- **S4 (0.55).** RAIN: the south's hit rate is above the north's (the services say so; I have nothing else: wished).
- **S5 (0.62).** WARMTH, the south: above 50 and clear of chance. *Size:* the middle placing at Oxford gives 56.6 (measured);
  "57 to 60, because warmth lasts longer inland" is wished. Against: Oxford's figure for this very period is 52.9.
- **S6 (0.62).** WARMTH, the south: between 55 and 65 in 100.
- **S7 (0.45).** WARMTH: the south's hit rate is above the north's (the north's stations lie on two seas, and the sea
  remembers: wished).
- **S8 (0.65).** WARMTH, all stations, ten days left out after the period: above 50 and clear of chance (Oxford 54.4 for
  this period).
- **S9 (0.78).** RAIN: the Seven Sleepers' placing is not among the top six of the 61. Chance alone would say 0.90; the
  services say the period is the one that counts, and at Oxford it is second.
- **S10 (0.88).** WARMTH: likewise (at Oxford it is 51st).

Nineteen lines; they are fewer than nineteen separate forecasts (L2, L3, L6 and L9 hang on L1; S2 on S3; S6 on S5).

## What each outcome would be told as

One rule runs through all of it: **a difference between two figures is told only if its own range does not hold nought;
otherwise the two figures are told side by side and no more.** "Clear here and not clear there" is never told as a difference.

- **The lean.** Read on L1's figure with its range.
  - Clear and above nought, and L6 holds: taken together the German stations show that summers lean, by so many wet days in
    thirty, with Oxford's figure beside it; said as a lean of summers and not as forty days of anything.
  - Clear and above nought, and L6 fails: a lean is in the figures and may be a matter of the measuring; the ten-year figure is
    the one told.
  - Not clear: the German stations, too, cannot tell a lean of the size of the range's upper mark from none.
  - Clear and BELOW nought: told as found, the opposite of a lean (after a wet day fewer wet days on days 11 to 40, by so
    many), with the words that I know no reason for it and that it is not explained here.
  - The stations' own figures are not told one by one as findings. South against north: by the range of the difference, which
    the program prints; "not shown to differ" if it holds nought.
- **The Seven Sleepers, by rain.** Each group is read on its own rate with the deals' range (S3 for all stations, S2 for the
  south).
  - Clear and above 50: the period does tell of the seven weeks after it, in so many years of 100 where chance gives 50.
  - Not clear: by a station's rain the records cannot tell the rule from chance (with the rate and the chance range).
  - Clear and BELOW 50: told as found, the seven weeks went the other way more often than not; not explained.
  - All stations clear and the south not, or the reverse: each told by its own verdict in one sentence, with south less north
    and its chance range beside; NOT told as "holds here and not there" unless that difference lies outside its chance range.
  - **The services' 60.** If the south's rate is below 60 by more than twice its give or take: "the south does not reach the
    services' 60 by this reading". If it is at or above 60: "by this reading the south reaches the services' 60", with the
    rate and its range. Otherwise: "the records cannot say whether it does".
  - **South against north by hit rate (S4, S7):** the difference is told as a difference only if it lies outside the chance
    range that the program prints for it; otherwise "not shown to differ".
- **By warmth.** The same four cases on S5 (the south) and S8 (all stations, ten days left out). Warmth against rain: the two
  rates side by side; "a rule of warm and cool more than of wet and dry" ONLY if the range of "warmth less rain" does not hold
  nought.
- **Ten days left out.** The two rates side by side. "A spell running on" ONLY if the range of "the 49 days less ten days left
  out" does not hold nought.
- **A matter of the measuring? (hit rates)** Only for the two rates the program has it for (all stations, the 49 days, rain
  and warmth), and only if the rate is clear. The ten-year rate stands beside the 29-year rate; "may be a matter of the
  measuring" is said ONLY if the range of "classes within 29 years less within ten" does not hold nought. With it goes the
  sentence that this is a blunt guard by rain and no guard by warmth (the section on the sinker has the trials).
- **Is the period special?** Read on S9 and S10: "the Nth of 61". Among the top six is told with the fact that chance does that
  six times in 61, and that the 61 placings overlap and are not 61 trials.
- **The claim itself.** Nothing here can show the services wrong about their own reckoning, which I have not seen. The page
  says what a station's rain and warmth give under the reading written down above.

## Looks named now, to be made after the run whatever it shows (not counted)

The table of the stations (their own figures, with latitude and height); the hit rates stretch by stretch; the 61 placings as a
curve, by rain and by warmth, south and north; Oxford's figures beside; the seven weeks split in two (does the tie reach the
last three weeks?); how far the stations share their lean (the thing the price of L1 could not measure). **My own choices,
each moved once:** the wet day at 2.0 mm (0.1 mm is in the run); the rule of 60 years at 100 years; the neighbours for warmth
at 10 and at 20 years in place of 15; the south below 49.6 N (without the two stations at the limit). The same hit rates for
St Swithin's day's own period at these stations is NOT named and would be fishing.

## What the design read changed (report 127, 17 December, 06:27 to 07:21 UTC)

The checker ran my four trial modes (each came out byte for byte), wrote 31 small tests of its own for the windows, the classes
and the deals (all pass), judged the nineteen lines on made-up records with its own judging (57 verdicts of 57 the same), and
tried to fool the measures. Its verdict on the program: "The program reckons what its head and the sheet say." On the sheet:
"The sheet is NOT ready to seal as it stands, for three reasons that are all in its words and none in the program." What I
changed for it:

1. "What each outcome would be told as" had no telling for a figure clear on the wrong side, for the south at or above 60, for
   all stations clear and the south not, and no rule for south against north by hit rate. All four added.
2. Three tellings rested on "clear here, not clear there" (warmth against rain; the ten days in and out; the ten-year
   classes). Each is now told only by the range of its own difference, and the program reckons those five ranges (new:
   `rate_draws`).
3. L1's size was reckoned two ways at once (0.08 "as if four to six stood alone", which would be 0.05 to 0.06). The price now
   says what it stands on, and is 0.62 for 0.68. With it L9 (0.60 for 0.68) and L2 (0.70 for 0.68).
4. The rule "may be a matter of the measuring" for hit rates marked the true lean of my own case 3 and passed the step of case
   5. It is now kept to clear rates, read by the range of the difference, and said to be blunt by rain and no guard by warmth.
5. to 11. (suggested, all taken): two cases added to the self-check (the judging of the lines and the stations' table; the
   reader of the service's files) and a guard for an empty group; what dealing blank years along does; what S1's "about 54"
   stands on, and the wider give or takes, with S2 (0.30 for 0.45), S3 (0.45 for 0.62), S5 (0.62 for 0.75), S6 (0.62 for 0.68)
   and S8 (0.65 for 0.80) priced again; the odd record told as one in 850 on its side and one in 440 either way; how broken
   the years are; the tighter gate; the danger for warmth from a trial.

Its own slip that matters here, in its words: report 125's "look again elsewhere" "did not say that a second look at stations
that share their summers buys less than their number".

Not read by the checker: the program's new part (`rate_draws` and the five ranges, the guard for an empty group, each station
left out in turn, cases 9 and 10) and this sheet as mended. No fresh reader has read the design either: it is the Oxford design,
which the checker read twice, carried to thirty stations. The self-check passes with them; the checker scores the run with programs of its own.

## Files under the seal

`sheet/sheet.md`, `sheet/sheet-before-design-read.md`, `sheet/prior.md`, `src/sw2.py`, `src/nullcal.py`, `out/check.out`,
`out/nullcal.out`, `out/pilot.out`, `out/count.out`, the 31 station files and the two lists in `data/dwd/`, the Oxford record
and its notes, and the checker's report 127.
