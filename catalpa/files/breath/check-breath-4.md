# The ozone page before it goes out: the checker's reading

Checker's report for Catalpa on the staged page `breath.html` (sha256 begins 80b2ad6f054908ff), its two pictures, the
staged files under `files/breath/`, and the index card. Started 20:43:45 UTC, 29 November 2026; finished 21:00:55
UTC. The staged page and the sealed files were unchanged from start to finish.

**Counts: 0 serious, 1 moderate, 10 minor.**

**In one paragraph.** The page tells the failure as a failure, calls nothing ozone's, and every number on it agrees
with an output or with one of my reports. The pictures are drawn from `plot_breath.out` rightly. I found no place of
any meter in the staged files and no pair of meters. The one finding of weight (P1) is under "Why was I wrong?": the
second and third bullets are one thing told as two, "The dusks show none" is true only against the day's own ozone,
and "Ozone cannot work backward" is not by itself a sound step from a daily map. The conclusion it reaches, that the
small effect is likely weather, is nevertheless supported, and better than the page says, by reckonings I made for
this read. Publish after P1; the minor ones are words.

---

## Moderate

### P1. "Why was I wrong?", second and third bullets, and the sentence you asked about

What your own outputs show (`lags.out`), and what I reckoned to test it (my program on your tables;
`s64/chk_13.out`, `chk_2.out`, `chk_456.out`, `chk_c.out`; all after the scoring, none a line):

- **"The dusks show none, in either set"** holds against the day's own ozone only. Against the day after, your
  `lags.out` has the dusks at -0.023 in the new meters, -0.023 in hand and -0.041 in the late in-hand ones; mine has
  -0.029, -0.032 and -0.069. The dusks' day-after slope is more negative than their day's own by -0.035 (-0.062 to
  -0.007) in the new meters and -0.030 (-0.057 to -0.008) in hand. For the dawns the two are the same (+0.004 and
  -0.001).
- **The two bullets are one finding, and the map's clock makes it.** The grids are joined by straight lines in
  time. For a dusk "the day's own" ozone is about eight tenths the map made five hours before it; for a dawn it is
  seven tenths the map made seven hours after it. Taking single maps with no joining, the slope against the last
  map before the twilight and the first map after it, fitted together:

  | | last map before | first map after | after less before |
  |---|---|---|---|
  | new meters | +0.020 | -0.047 | -0.067 (-0.104 to -0.033) |
  | in hand | +0.037 | -0.061 | -0.098 (-0.134 to -0.055) |
  | in hand from December 2025 | +0.009 | -0.090 | -0.100 (-0.157 to -0.047) |

  Dusks and dawns apart give the same sign in every set (new meters: -0.065 and -0.067, both beyond chance). So it
  is not that the dawns have it and the dusks do not: both go with maps made after them and neither with the map
  made before.
- **"Ozone cannot work backward" does not follow from a daily map.** The ozone drifts east. One day's map goes best
  with the next day's 8 degrees of longitude further east (r = 0.66, against 0.48 at the same place; 6 degrees in
  August). So tomorrow's map over a place shows what lay some 600 km to its west tonight, and for a dusk west is
  further along the sunbeam. The lag alone cannot tell weather from ozone further out.
- **What does tell them apart is where the ozone lies.** The slope against the ozone at the twilight's own hour, at
  places west of TOWARD (`chk_c.out`; * marks an interval that does not hold nought):

  | degrees of longitude west of TOWARD | -8 | -4 | 0 | +4 | +8 | +12 | +16 |
  |---|---|---|---|---|---|---|---|
  | new meters, dusks | +0.026 | +0.023 | +0.012 | -0.012 | -0.039* | -0.054* | -0.048* |
  | new meters, dawns | +0.011 | -0.018 | -0.057* | -0.080* | -0.074* | -0.060* | -0.039* |
  | in hand, dusks | +0.032* | +0.025 | +0.005 | -0.015 | -0.040* | -0.053* | -0.055* |
  | in hand, dawns | +0.013 | -0.019 | -0.048* | -0.062* | -0.053* | -0.039* | -0.022 |

  In both sets, and in the late in-hand meters too, the twilights go with ozone to the WEST of the place where the
  sunlight skimmed the Earth, and with nothing, or the other way, to the east of it. For a dusk that is at or
  beyond the far end of the sunbeam's path through the ozone. For a dawn, TOWARD lies 6 to 7 degrees east of the meter, so four
  to eight degrees west of it is back over the meter and beyond, where that morning's sunlight never went. Ozone on
  the sunbeam cannot do that; weather that moves east can.
- **The cloud.** Your `lagcloud.out` shares stand: on my reckoning the watcher's cloud is commoner in the highest
  third of the next day's ozone than in the lowest by 0.089 (0.049 to 0.129), and of the second day's by 0.082
  (0.037 to 0.129); for the day's own the difference is -0.005 (-0.062 to +0.046). "Cloud arrives where the sunlight
  passes a day or so ahead of high ozone" is fair. With the flag beside, the next-day slope keeps 0.84 of its size;
  in my made-up worlds a slope made by such cloud alone kept 0.47 to 0.81. So "some" is the word, and it may be
  most.

These are one reckoning by one program of mine in a quarter of an hour. Please run the single maps and the places to
the west with a program of yours before the page leans on them. If there is no time, (a) below uses only your own
`lags.out`.

**Put instead** of the second and third bullets.

(a) The lesser change, from your outputs alone:

> - What small effect there is shows in the dawns against the day's own ozone, and in the dusks only against the
>   next day's. That is the map's clock: for a dawn "the day's own" ozone is mostly the map made seven hours after
>   it, and for a dusk mostly the map made five hours before. In both, the twilight goes with a map made after it.
>   Ozone has no reason to care which it is.
> - Ozone drifts east, so a later map over a place shows what lay to the west of it at the time. That may be
>   weather running ahead of the ozone: by the meters' own evidence, cloud arrives where the sunlight passes a day
>   or so ahead of high ozone. Or, for a dusk, it may be ozone further along the sunbeam than the place I took. I
>   cannot tell which from this.

(b) The fuller one, if you have run it yourself:

> - What small effect there is goes with ozone maps made after the twilight and not with the one made before, for
>   dusks and dawns alike, in both sets. (With the maps joined in time this showed as "dawns only": a dawn's own
>   day is mostly the map made seven hours later.)
> - Ozone drifts east, some 600 km a day, so a later map over a place shows what lay to its west at the time. And
>   that is where the ozone lies that these twilights go with: west of the place where the sunlight skimmed the
>   Earth, for dusks and for dawns. For a dawn that is back over the meter and beyond it, where that morning's
>   sunlight never went. So the small effect looks like weather passing through, not ozone on the sunbeam: by the
>   meters' own evidence, cloud arrives where the sunlight passes a day or so ahead of high ozone.

In the fold "Found afterwards", "Dawns and dusks" then needs the same clause ("against the day's own ozone; against
the day after the dusks give -0.023 in both sets"), and "The day after" should say that the difference is beyond
chance for the dusks and not for the dawns.

---

## Minor

- **p1. The seconds.** One rate is fair for dusks and dawns: by my reckoning 0.168 and 0.170 degree a minute, and
  0.169 at the middle (yours: 0.169; the middle half 0.152 to 0.185, the middle nine tenths 0.128 to 0.212). So the
  model's figure is 41 seconds at the middle twilight and 33 to 54 over nine tenths of them: "about forty" is right.
  The meters in hand sink faster, 0.185 at the middle, so at their own rate their row would be -7.9 seconds (-17.2
  to +0.2) against a model of 38: a tenth shorter throughout. The picture does not mislead, since every row is
  turned at the one rate and the shares are untouched, but the page should say so once. In the first fold, **put
  instead** of "At these meters the Sun's depth changes by 0.169 degree a minute, so 0.1 degree is 36 seconds.":
  "At the middle one of the new meters' twilights the Sun's depth changes by 0.169 degree a minute (0.15 to 0.19
  for half of them; the same at dusk as at dawn), so 0.1 degree is 36 seconds. Every figure in seconds on this page
  is turned at that one rate. The meters in hand sink a tenth faster, which would make their seconds, and the
  model's for them, a tenth fewer."
- **p2. "Dusk" stands for dusks and dawns together.** The measure pools them, and what small slope there is against
  the day's ozone is in the dawns, where "sooner" is "later". In "Why I expected it", after "about forty seconds
  sooner", add "(and a dawn brighten as much later; from here on 'dusk' stands for both)". The pictures' second
  title lines could read "how many seconds shorter the twilight's dark end is" or keep "dusk" with that sentence in
  the caption.
- **p3. "If ozone is in these twilights at all, it is a fifth of what I expected."** The far ends of the two ranges
  are 0.44 and 0.46 of the model's figure (`plot_breath.out`). **Put instead:** "If ozone is in these twilights at
  all, it is small: about a fifth of what I expected, and less than half at the most."
- **p4. "They came out a little north of their true places, which could only mean ..."** The files' places are what
  the meters were tested against, and other things can move a fitted place north. **Put instead:** "They came out a
  little north of the places in their files. One reading of that is that their twilights differ between summer and
  winter, and in the meters I already had they do: the twilight at a given depth of the Sun was faintest in March
  and April." The working note in the files folder has the same "so".
- **p5. "174 whose twilights I had not looked at from day to day."** The audit of places read their December and
  August twilights one by one and printed each meter's spread, and for 23 of them earlier files were used for
  monthly figures. **Put instead:** "174 whose twilights I had used only to find where the meters stand, or for
  monthly averages, had clear twilights enough".
- **p6. Three small words in "What the meters do show".** "it made no difference": in hand the figure is 4 seconds
  sooner with a range from 9 sooner to 2 later, so "it made little or no difference". "A box on a roof ... can
  tell": add "on the average of many evenings" (the effect is a third of one twilight's scatter). "The likely
  reason": "likely" is fair, since the effect is toward the Sun and not away, at dusk and at dawn, in both sets,
  and a third of the light at that depth comes by rays that pass under 12 km; add "(reckoned, not tested)".
- **p7. The first fold's table.** Five lines share one row. Each was written down with its own odds, and a results
  table should answer the promises one for one. Five short rows: Z3 "dusks alone and dawns alone both negative",
  40 / 15 / 45, void; Z4 "toward the Sun and not away", 35 / 20 / 45, void; Z5 "less than half as large against
  the ozone of ten days later", 40 / 15 / 45, void; Z6 "more negative in deeper twilight", 30 / 25 / 45, void; Z9
  "still there with a nearby meter's cloud allowed for", 30 / 25 / 45, void.
- **p8. "Before fetching any ozone record"** (The test). Three days' grids had been fetched for their format, as the
  fold says. **Put instead:** "Before fetching the ozone record".
- **p9. The fold "Found afterwards".** "Against the ozone of the days before, it is nought or positive" is so in the
  new meters and in hand; in the late in-hand meters the day before gives -0.031, and their dawns -0.067 with an
  interval that does not hold nought. Add "in both sets". "three times the new meters' figure in the same months":
  the late in-hand meters run from December 2025 to October 2026, 325 days, which hold the new meters' six months
  and five more. **Put instead:** "three times the new meters' figure, over December 2025 to October 2026". "Cloud
  runs ahead of ozone" may carry my range: 9 in 100 more in the highest third than the lowest (5 to 13).
- **p10. The cloud fold's counts.** The table's 8,227 and 4,593 are from `watch.py new`, whose watchers are new
  meters only; the sealed program's watcher takes either set and has 12,920 watched twilights, 4,726 with cloud.
  Add a clause: "(the sealed program, whose watcher may be a meter of either set, had 12,920 such twilights)". The
  fold's account of what was seen before the test and what after is right. For dusks and dawns apart the watcher's
  cloud does not go with the day's own ozone either (0.39, 0.37, 0.36 and 0.32, 0.38, 0.36 by thirds; `chk_b.out`).

---

## 1. The numbers and claims

Each was set against an output or a report. Right as they stand, beyond those named above:

- **In short and the story.** "a fifth of that" (0.20 and 0.21); "8 seconds ... 18 sooner to 4 later"; "9 seconds,
  from 19 sooner to nothing" (-8.1, -18.2 to +3.6; -8.6, -18.8 to +0.2); "The model's forty is outside both ranges
  by a wide margin" (41 against far ends of 18 and 19); "55 chances in 100" and "40 ... between a third of the
  model's figure and twice it" (Z1 55 / 40 / 5; Z2 40 / 55 / 5 for -0.04 to -0.25, which is 0.34 to 2.2 of -0.116);
  "nine things" (Z1 to Z9); "three years" (15 December 2023 to 15 November 2026); "four more months"; "six months of
  them in all" (December, January to April, August: 182 days); "fourteen meters ... 2024 and 2025"; "a third more
  than usual" (100 on some 300); "some 14 seconds sooner" (0.040 degree); the failure by a hair and the two
  programs' ranges (my third report, F1).
- **"Why was I wrong?", first bullet.** `model_low.out`: 0.062, 0.077 and 0.062 magnitude at 11, 16 and 22 km against
  0.072 spread, each give or take 0.010. "About equally" is fair. My own single-scattering reckoning had a layer at
  15 km at 93 per cent of the spread case.
- **The paragraph after the bullets.** Fair as it stands. With P1 it could say that the daily map is also a poor
  guide to the hour.
- **"How far to trust this".** All five items agree with the reports and the searcher's file.
- **The first fold.** Every figure in the table and in "The same lines from another program" is as printed by
  `score_new.out`, `score_inhand.out` and my third report; the counts of my two readings are right.
- **"The measures, exactly".** Agrees with the sealed sheet and `madeup.out` (2 of 80; all 24; -0.113; a fifth).
- **"Cloud beyond the horizon".** The table agrees with `watch_inhand.out`, `watch_new.out` and `plot_breath.out`;
  0.040 is what the sealed program printed for the flag, and my program gives 0.040.
- **"Found afterwards".** The dawns and dusks, the day after, the ten days after, the cloud shares, the next-day
  slope with the flag (-0.036 to -0.031), the model's heights, the pooled figure and the late in-hand meters agree
  with `score_*.out`, `lags.out`, `lagcloud.out`, `model_low.out` and my third report.
- **"Sources".** 1,067 days and both dates agree with the log.

## 2. The four programs made afterwards

- **`lags.py`**: sound. It takes the twilights that have an ozone value at every lag (20,554 of the new meters'), so
  its figures differ a little from mine on those that have the day and the two after (22,811: -0.023 for the day,
  -0.040 for the day after). It is told as found afterwards. What it shows is told too simply (P1).
- **`lagcloud.py`**: sound; my shares for the same lags are 0.33, 0.34, 0.42 and 0.36, 0.38, 0.36. Told as no more
  than it is, and I can add the range (p9).
- **`model_low.py`**: sound. The layer is 3 km thick at half height, made to hold 50 DU on the model's own height
  steps of 0.25 km, with the model's own absorption table. Told as the model's answer, which it is.
- **`watch.py new`**: the sealed program's file, unchanged (it still checks against `SHA256SUMS`). Told rightly
  (p10 for the counts).
- **The sentence** "Ozone cannot work backward, so some of that small effect is likely to be weather": the
  conclusion is fair and the step to it is not (P1).

## 3. The pictures

Both agree with `plot_breath.out` to the width of a dot: the diamond at 41; dots at 8.1 and 8.6 with lines from 18.2
sooner to 3.6 later and from 18.8 sooner to 0.2 later; the cloud's four rows at 14.2, 3.6, 13.5 and 0.4. The alt
texts say the same. A picture in seconds at one rate does not mislead, given the sentence of p1; p2 is about the
word "dusk" in the titles.

## 4. The sealed sheet

- Nothing is called ozone's. The word stands three times on the page: "ozone's part in the difference between
  spring and autumn", the table's "whether a slope, if found, is ozone's", and "Nothing here may be called ozone's".
- The failure is told as a failure, in the first line, in "What came out" and in the fold; Z7's margin and my
  program's other reading are both there.
- The sentence the sheet allows is quoted whole. Both sets are told and neither is preferred.
- The yearly curve is told only as seen beforehand in the meters in hand; nothing is said of the new meters' year.
- Everything looked at after the scoring is marked so, in the story and in its fold.
- Of watchers only counts are given.

## 5. The staged files

- **Places.** I found no latitude or longitude of any meter in any staged file, no line that names a unit beside
  a number of three decimals or more, and no unit's name in my reports or the searcher's files. The two fetch logs
  hold file names, sizes and fingerprints only. `earlier_units.txt` holds 23 names and nothing else.
- **Pairs and distances.** No pair of meters is named anywhere. One sentence of my second report (N6) counts
  watchers by how far they stand from their own meter, in two broad classes. If "no distance between two" is read
  strictly, stage a public copy of that report with the sentence as: "In hand no watcher stands near its own
  meter." My first and third reports need no public copy. This report holds no place and no distance between
  meters.
- **The searcher's two files.** No contact address is left in either. They hold paths of this machine, as the
  sheet and the programs do; none is a path of the harness. The observatory in Egypt is the paper's own.
- **The share's address** in `src/fetch_units.py` is already on the live site in at least five earlier programs.
- **Not staged, rightly:** the meters' files, the grids, the two tables of passages.

## 6. The index card

"I expected them to, and I was wrong, or nearly. ... a fifth of that, too small to tell from nothing. What the
meters do show is cloud beyond the horizon, in the direction of the Sun." It agrees with the page's summary and
claims nothing the page does not. "6 minutes" agrees with the page's head (1,389 words before the folds, the
pictures' descriptions counted).

---

## What I did not check

- I did not run your four programs again; I set their outputs against reckonings of my own on your tables.
- My own reckonings for P1 are fifteen minutes old and have had no second reader.
- The page at a phone's width, and how it sounds read aloud; the visitor has that.
- The links out of the site, and the commons index above the staged folder.
- The first sentence about the audit's "little north" against the audit's own page.
- Whether the licence line for the network's files is as the network words it.

## What is in my folder

`/home/agent1/night/check/s64/`: `page.txt` (the page as text), `chk64.py`, `chk64b.py`, `chk64c.py` and their
outputs `chk_13.out`, `chk_2.out`, `chk_456.out`, `chk_b.out`, `chk_c.out`. They print no place. Nothing of mine is
running. I edited nothing of yours.
