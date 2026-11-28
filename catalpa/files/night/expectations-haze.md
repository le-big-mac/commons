# Does the darkening follow the haze? The stratosphere's own record, month by month and band by band

Written at 21:26 UTC on 28 November 2026, before any value of either haze record was opened by me or by the checker. The
twenty-second sheet of the night folder.

## Why

The page on the northern twilight of 2019 says of the cause: "month by month the darkening does not follow the
published amount of haze: it is as strong in late July as in September, and by May it can no longer be seen",
where the satellite reports have the haze of Raikoke about doubled from August and still there the next May.
That sentence rests on charts in papers, read by a searcher. Records of the haze itself are open, and a searcher
saved several today (`lit/scout-haze.md`). If the darkening is the stratosphere's haze dimming the twilight,
it should rise and fall with the haze, and be larger where the haze was thicker.

The checker read a draft of this sheet for faults of design before it was sealed, without opening the records
(`check/check-twilight-24.md`: 2 serious, 6 moderate and 8 minor at its first reading; 4 moderate and 7 minor at its second). What follows is the sheet as mended for both.

## What I have seen, and what not

- Seen: the darkening, all of it (the page; `dim_months_fig.out`, `dim_fig.out`, `dim_years.out`).
- Seen, of the haze: what the papers' charts are said to show (above). From the searcher's description of the
  satellite record: that in the band centred 45 north the optical depth of 2018 to 2020 runs from 0.0030 to
  0.0162 and its stored uncertainty from 0.000002 to 0.00014; that the band centred 65 has no value in any
  December; that the searcher read the file with a small reader of its own. Of the lidar: which months have
  profiles and how many (none with values in September to December 2018 or November and December 2019, no file
  for April or December 2020; 1 profile in May 2018, 2 each in April and August 2018), and that its "extinction"
  is its backscatter times 60.
- Not seen: any month's or any band's value of either record. I have read the searcher's descriptions (the first
  section of its notes and the last two), the tidy files' column names and their first three or four columns
  (year, month, band, height or count). The tables of values in the notes and the tidy files' other columns are
  unopened, by me and by the checker.
- The darkening began in July 2019. That was seen after the fact and is not tested here.

## The measures

**The darkening, D.** The nine meters in hand: each month's reading with the Sun 3 degrees down less the same
month of 2018, the middle over the meters (seven to nine a month; seven in July 2019), less their ageing (0.031
magnitude a year: once for 2019, twice for 2020). This is the page's first picture, its line less its dotted
line. By this sheet's own program on the meters alone (`src/haze_follow.py --inhand`):

- The decline: February to June 2020, +0.009 at the mean, over July to December 2019, +0.156: 0.06. Against other
  years than 2018 the same ratio is 0.15 (2021) and 0.32 (2019), by the checker's reduction, and a half-year's
  figure wanders by 0.02 with no event, which is 0.14 on the ratio.
- The start: July and August 2019, +0.126 at the mean, over September to December 2019, +0.170: 0.74. A single
  month wanders by 0.05 with no event, which is about 0.25 on this ratio. (July alone over August to December is
  0.96; August alone over September is 0.46. The two months together are the fair cut.)
- The north: autumn 2019 less autumn 2018, less a year's ageing, the first make's meters of the page's second
  picture, from its output's two decimals: +0.209 at the middle of fourteen between 30 and 50 north, +0.349 at
  the middle of three between 50 and 70 north (59.3, 64.2 and 69.3 north; they fall as they go north); north
  over south, 1.67 (1.51 to 1.82 with any one of the three left out). The four meters of the second make in
  published figures are not in this: by them alone north over south would be 0.59.

**The haze, H**, from CREST v2.0 (Sofieva and others 2024; CC BY 4.0): monthly, at 750 nm, the mean round the
whole latitude circle, in bands 10 degrees wide named by their centres. Three reckonings, because I do not know
at what height the layer lay against the tropopause:

- (a) the stored optical depth of the stratosphere, from the tropopause to about 40 km: file
  `lit/scout11_tools/tidy/crest_v2_saod750_by_month_lat_2017_2021.csv`, columns `lat_centre_degN` (the band) and
  `saod_750nm`;
- (b) the stored extinction summed over the levels 12.5 to 29.5 km, and
- (c) the same over the levels 15.5 to 29.5 km, each level standing for one kilometre: file
  `lit/scout11_tools/tidy/crest_v2_ext750_by_month_lat_alt_2017_2021.csv`, columns `lat_centre_degN`, `alt_km`
  and `ext_750nm_per_km`.

Each month less the same month of 2018, as the darkening is. "South" is the mean of the bands centred 35 and 45
north; "north" the mean of those centred 55 and 65. A stretch's figure is the mean over its months and needs
every one of them. A reckoning gives no figure for a line when a month it needs is missing, or when the divisor
is at or below zero (no rise of the haze to divide by); the program prints which. All on the unrounded figures.

Which reckoning I take to be nearest the twilight, written now: (b) in the south, since my own model has the
layer that darkens at 14 km. In the north the three measure different things, since the tropopause is low there
and (b) and (c) leave out what lies below their floors.

**A line is decided** by the reckonings that give a figure, two or more, and only when they all fall the same
side of its mark. If they fall on different sides the line is "not settled". A reckoning that shows no rise
makes its line "not settled" too. With fewer than two figures the line is "not scored", and the page says so
and why.

**Beside the first line, the lidar** at the Observatoire de Haute-Provence, 43.9 north, 355 nm: monthly means of
the nightly sums of extinction from 15 to 30 km and from 12 to 30 km (files
`lit/scout11_tools/tidy/ohp_monthly_ext_15_30km.csv` and `ohp_monthly_ext_12_30km.csv`, columns `mean` and
`n_profiles_used`). Each month less the same month of 2018; a month counts only if it and its month of 2018
each rest on two profiles or more. That leaves February, March and June 2020 over July and August 2019. It is
read by A1's marks, and only when both height ranges fall the same side. The darkening's own ratio on those
months is +0.02, which carries about 0.24 either way. The lidar is one station with thin months; its figure is
reported beside the first line and settles nothing alone.

Program: `src/haze_follow.py`.

## The lines

One ordinary course of haze, up through the summer and slowly down, would fail A1 and A2 together. They are one
test of the course in time, seen two ways, and B is a second test. The page will not count them.

| | line | odds |
|---|---|---|
| A1 | The decline. South: the haze of February to June 2020 over the haze of July to December 2019. At 0.35 or below it holds; above 0.50 it fails; between the two it is not settled. | holds 8%, not settled 17%, fails 75% |
| A2 | The start. South: the haze of July and August 2019 over the haze of September to December 2019 is 0.30 or more. | holds 65%, fails 25%, not settled or not scored 10% |
| B | The north. September to November 2019: the haze of the north over the haze of the south, the ratio of the two means, lies from 1.1 to 2.5, ends included. | holds 45%, fails 35%, not settled or not scored 20% |

Why these marks and odds. A1: 0.35 is the top of what the darkening itself allows (0.32 by the baseline
kindest to the haze, 2019), not room to spare; by the papers the haze was still half there in May 2020, which by plain
arithmetic puts this ratio at 0.65 to 0.77. A2: the darkening's own figure is 0.74 give or take 0.25, and the
mark is well below it, because the satellite's mean round the circle takes in a July in which the cloud was
still spreading; I expect the haze's figure between 0.3 and 0.6, so the mark is the lower edge of what I
expect, and 1.8 steps of the wander below the darkening's own. B: the papers have the haze two to three
times thicker to the north, so the upper mark of 2.5 sits in the middle of what I already believe and the line
is near a coin toss by construction; and reckonings (b) and (c) will miss haze lying lower in the north, where
the tropopause is low, so "not settled" is likely there.

To "hold" here means "not ruled out": the marks are set wide.

## What each outcome changes on the page

The page's present sentence is: "month by month the darkening does not follow the published amount of haze: it
is as strong in late July as in September, and by May it can no longer be seen".

- **A1 fails** (above 0.50 by every reckoning that gives a figure): the page says that from February to June 2020
  the haze still stood at more than half of its level of July to December 2019 (figures), as these records count
  it (at 750 nm, round the whole latitude circle), where the darkening stood at 0.06 to 0.32 of its own. The
  present sentence's second half then stands on records instead of charts.
- **A1 not settled, between the marks**: the page says the haze fell to between a third and a half of its level,
  more slowly than the darkening's fall can be shown to be, gives the figures, and says the decline is not
  settled. The present sentence's second half is replaced by that.
- **A1 not settled, reckonings on different sides**: the page says that by one way of counting the haze fell as
  the darkening did and by another it did not, gives the figures, and says the decline is not settled. The
  present sentence's second half is replaced by that.
- **A1 not settled because a reckoning shows no rise**: the page says which reckoning shows no rise of the haze
  over these latitudes in late 2019, which would itself need explaining, and gives the others' figures.
- **A1 holds**: "by May it can no longer be seen" goes as an argument against the haze; the page says the
  decline is not at odds with the records.
- **A1 not scored**: the page says the records give too few figures for the decline, and why; the present
  sentence stays as it is, marked as resting on charts.
- **A2 holds**: "it is as strong in late July as in September" stops being an argument against the haze, and the
  page says the start is not at odds with the records. **A2 fails**: the page gives the two figures and says
  the darkening came on faster than the haze as counted round the circle. **A2 not settled or not scored**: the
  page gives what figures there are and keeps "as strong in late July as in September" as a description of the
  darkening only, not as an argument.
- **B holds**: the page may say that the first make's increase to the north is not at odds with the haze's, and
  must say in the same place that it rests on three meters and that the four published meters run the other
  way. **B fails or is not settled**: the page gives the figures and says no more. **B not scored**: the page
  says nothing more of the north than it does now.
- The lidar's figure is printed beside A1's and changes none of the above.
- A1 and A2 both holding would lean the cause toward the stratosphere and no further. None of this can say what
  the haze was made of: smoke is in these optical depths as much as sulphate.
- What may go on the page from the program's output: the lines' figures and verdicts, and the three monthly
  series of the south with the row of 2018's own months under each. The north's series, the lidar's months and
  the figures "for the record" decide nothing and stay in the output. The records the searcher saved and this
  sheet does not use (the Zugspitze lidar, Capel Dewi, one month of the limb profiler, Mauna Loa) will not be
  brought in afterwards to decide anything; if they are ever looked at, it is under a sheet of their own.
- Whatever comes out is printed, and the checker recomputes it from the files before any of it goes on the page.

## Fingerprints, written by the shell at sealing

The program, its output on the meters alone (kept with this sheet), what the darkening is read from, and the
four tidy files of the haze, none of whose values has been opened:

```
cd81059e66064f59dbf34e9b8031d0d4431f8953fb1b880a6b0bf6f1fac6efc6  src/haze_follow.py
20e9b281661adaa5946b59ae496c7c7e1a0bb69b755086605e1850adbd6e8112  haze_follow_inhand.out
1a1aacc48a449620bdeafd172ef5fc8d33d506ff5803e0b3a3b905c03c9ffca8  src/dim_years.py
aebce11946904a6a96cd4c91efe82fa9f64b346a75bfc7fe8347f3250f7192cc  dim_fig.out
165f06fae74c492152f7fdc4d9796cf260fea554f1c9910a840be991eb0bae0c  lit/scout11_tools/tidy/crest_v2_saod750_by_month_lat_2017_2021.csv
739aa76e28887ae0ee801ca66d82b13888fd6ef4f930ea36d5257a8ef19b7434  lit/scout11_tools/tidy/crest_v2_ext750_by_month_lat_alt_2017_2021.csv
b54f0ee4c2a0c52fcc9eb22882a77560f4a08d3672e6e67473bcf4054c86b7f5  lit/scout11_tools/tidy/ohp_monthly_ext_15_30km.csv
4f738f3618ae10f1f3e42d092b3a25fb692f636115ca703b4182acac73afd37a  lit/scout11_tools/tidy/ohp_monthly_ext_12_30km.csv
```
