(Public copy, made by the report's writer. The figures computed from the lidar's files are left out, each place marked; nothing else is changed. The archive they come from asks that the station's investigator be contacted before its data are used in a publication.)

# Twenty-ninth check: the twenty-second sheet recomputed (does the darkening follow the haze?)

Started 21:28:00 UTC, 28 November 2026; finished 21:40:28 UTC (both from `date -u`).
Working folder `~/night/check/s35/`. No network. Nothing of yours edited or run. My scoring program
(`s35/haze35.py`) was written and run before I opened `~/night/haze_follow.out`.

**Findings: 0 serious, 2 moderate, 6 minor.** Your scoring is right to every printed digit: A1 not settled (0.56,
0.43, 0.45), A2 held (0.53, 0.78, 0.73), B not settled (5.61, 1.52, 0.53), the lidar's two figures [left out of the public copy]. The tidy
tables are what the original files hold, and the reader read them the right way round. The two moderate findings
are about the words that go on the page.

Outputs: `s35/haze35.out` (the lines and every series), `s35/crest35.out` (the original satellite file),
`s35/lidar35.out` (the original lidar files), `s35/more35.out` (what the sheet did not ask).

## 1. Sealing

Sound, as far as files can show.

- **Fingerprints.** The sheet (`8c3c4051...`) and the program (`cd81059e...`) are the ones in the last lines of
  `SHA256SUMS` and in your board entry headed 21:26. The four tidy files, `haze_follow_inhand.out`,
  `src/dim_years.py` and `dim_fig.out` all match the fingerprints written in the sheet.
- **Order.** The sheet, its copy in the shared folder and `SHA256SUMS` were written at 21:26:15.6; the program
  was last changed at 21:25:05; the scored output was written at 21:26:19.8, four seconds after the seal.
- **My second look's findings are in the sealed sheet:** the three reasons a reckoning or line gives no verdict
  and the program printing which; a fate for the page's sentence under every outcome; outcomes for A2 and B;
  the lidar's rule; "kindest to the haze, 2019"; the odds split; `lat_centre_degN`; "on the unrounded figures";
  which reckoning you take to be nearest the twilight; the meters' output fingerprinted; 2018's row. One of them
  landed narrower than I wrote it; see minor 1.
- **Was any haze value opened before 21:26?** I can see nothing that says so, and little that could.
  - Access times are no witness here. This filesystem moves a file's access time only on the first reading
    after it is written (or once a day), so the tidy files still show the searcher's own times of 15:25 to 15:34, though I read
    their first columns at 21:05 and you scored them at 21:26.
  - Two access times do speak. `monthly_printout.txt`, which holds the lidar's values, was last read before it
    was last written: nobody has opened it since. The 12 to 30 km lidar file was first read at 21:00:21, which
    fits your reading of its column names and counts.
  - I searched the files of the night folder changed between 15:17 and 21:26, outside the searcher's tools and
    downloads and my own folder, for seven of the haze's figures. Only the searcher's notes and the draft sheet
    matched, the draft by the declared 0.0162 alone.
- **The dry run on made-up files.** Not a fault: it tries the program's whole path without showing a value, and
  that is better than sealing a program whose haze part had never run. But it is recorded nowhere and cannot be
  checked now, since the files are gone (minor 2).

## 2. The lines recomputed

| | mine, from the tidy files | mine, straight from the original | yours |
|---|---|---|---|
| A1, reckonings a, b, c | 0.5602, 0.4349, 0.4534 | 0.5602, 0.4349, 0.4534 | 0.56, 0.43, 0.45 |
| A2 | 0.5284, 0.7847, 0.7279 | 0.5284, 0.7847, 0.7279 | 0.53, 0.78, 0.73 |
| B | 5.6132, 1.5177, 0.5348 | 5.6132, 1.5177, 0.5348 | 5.61, 1.52, 0.53 |
| the lidar, 15 to 30 and 12 to 30 km | [left out of the public copy] | [left out of the public copy] | [left out of the public copy] |

Verdicts by the sheet's rule: A1 not settled (a is above 0.50; b and c lie between the marks). A2 holds. B not
settled (a is above 2.5, b holds, c is below 1.1). The lidar, by A1's marks, holds on both height ranges.
Every monthly figure in your three series of the south agrees with mine.

**The satellite file, read by my own means** (`crest35.out`). I did not use the searcher's reader. I found the
arrays in the file's bytes by their contents.

- All 420 rows of the tidy optical depths and all 7,680 rows of the tidy extinctions are in the file as written,
  to the six figures the tidy files print.
- **Months the right way round:** the six largest values of the whole record are from September to December
  1991, in the bands beside the equator, after Pinatubo.
- **Bands the right way round:** in September to November 2019 the figures rise to the north (13 thousandths at
  45 north, 60 at 65 north) and stay at 4 to 8 in the south; after Calbuco in 2015 the south is the raised side.
- **Heights the right way round:** the file stores them from 39.5 km down, and the tidy file writes them in that
  order with the right labels. The extinction grows downward (0.001 thousandths a kilometre at 39.5 km, 0.36 at
  15.5, 1.7 at 8.5), and the months without a number gather at the lowest levels.
- **Missing values** are stored as not-a-number and kept so. None of the levels 12.5 to 29.5 km in bands 35 to 65
  is below zero in 2018 to 2020. The only months lacking a figure are band 65's Decembers.
- **The stored optical depth is the extinction summed from the tropopause up**, as described: at band 35 the sum
  matches from 12.5 km up in February and March and from 16.5 km up in July to September; at band 45 from 10.5
  to 14.5 km; at 55 and 65 from 9.5 to 11.5 km. The same in 2018 and 2019.

**The lidar files, read by my own parser** (`lidar35.out`). 610 profiles, the searcher's count. Every month's
count of profiles agrees. The monthly means agree to 4 parts in 100,000; the difference is that the searcher's
nightly sums are kept to four figures (minor 3).

## 3. to 6. See the findings; then "What the records show that the sheet did not ask"

## Findings

### Moderate

**M1. A1's sentence: your attempt says a little more than "not settled", and leaves out two things the sheet
requires.**

- The sheet did not spell this mixture out. Its nearest sentence is the one for "between the marks": "the haze
  fell to between a third and a half of its level, more slowly than the darkening's fall can be shown to be ...
  the decline is not settled". Two of the three figures are between the marks and the third is just above the
  upper one, so that sentence with the true figures is the faithful one.
- "So the darkening fell faster than the haze" is a conclusion; the verdict is "not settled". The figures do run
  that way under every baseline I tried, but only by half a step to under two steps of the wander under two of the
  three (see "what the records show", 1).
- Left out: the darkening's wander (0.14, which the sheet gives beside 0.06 to 0.32), and the lidar's figure,
  which the sheet says "is printed beside A1's". The lidar is the one figure that goes the haze's way. It may
  not be dropped.
- Worth adding: the sheet named reckoning (b) beforehand as nearest the twilight in the south. It gives 0.43.
- **May say:** "From February to June 2020 the haze stood at 0.43 to 0.56 of its level of July to December 2019,
  by three ways of counting it (0.43 by the way I had named beforehand as nearest the twilight), where the
  darkening stood at 0.06 to 0.32 of its own, give or take 0.14. By these figures the haze fell more slowly than
  the darkening, and the test I had set does not settle it: one figure is above its upper mark and two lie
  between its marks. Beside it, one lidar in southern France, on the three months it has, puts the haze at [two figures: left out of the public copy]
  of its level of July and August 2019, where the darkening on those months stood at +0.02, give or
  take 0.24; one station settles nothing alone."
- And say on the page that the sheet did not spell out this mixture and which of its sentences you used.

**M2. The page's present sentence must change in both halves, and the same argument stands in a second place.**

- By the sheet: A2 holds, so "it is as strong in late July as in September" stops being an argument against the
  haze. A1 is not settled, so "by May it can no longer be seen" is replaced. "Does not follow the published
  amount of haze" can therefore not stay.
- A1 and A2 did not both hold, so nothing may be said of the cause leaning to the stratosphere.
- "Not at odds" is all that A2 gives. The marks were set wide, and 0.78 and 0.73 beside the darkening's 0.74 is
  not an agreement to point at: the 0.74 wanders by 0.25.
- **May say**, in place of the sentence in the main text: "Month by month, against the satellites' own record of
  the haze (a test fixed beforehand, 28 November): the start of the darkening is not at odds with the haze's. In
  July and August 2019 the haze stood at 0.53 to 0.78 of its level of September to December, and the darkening at
  0.74, give or take 0.25. The end is not settled." Then the sentence of M1.
- The second place is the fold "What is not shown: the cause, and a model": "but in the first make late July is
  as dark as September and August is lower than either (two thirds of July and half of September), where the
  printed haze doubles from July to August; and by May 2020 the darkening can no longer ...". The description of
  the meters may stay. As an argument it goes the way of the main sentence: the sealed sheet took the two months
  together as the fair cut.

### Minor

1. **Why the mixture was not spelt out.** My second look said the "more slowly" sentence fits "when every
   reckoning lies between 0.35 and 0.50, or some lie there and the rest above". The sealed sheet kept the first
   case and gave the second to "reckonings on different sides", with a sentence that supposes one of them holds.
   So the wording now has to be chosen after the result. Say so beside it.
2. **The dry run.** Put one line in the sheet's fold or the README: that the whole program was run once before
   sealing on files with the real keys and invented values, and that those files were deleted. If the command
   that made them survives, keep it.
3. **The lidar's tidy means** are means of nightly sums kept to four figures. Harmless (4 parts in 100,000), but
   it is why a recomputation does not match to the last digit.
4. **The lidar "held".** The program prints a verdict word for it. On the page it is a figure beside A1, not a
   line. "By the first line's marks it would hold; it settles nothing alone."
5. **B.** The sheet allows the figures and no more. **May say:** "Whether the first make's increase to the north
   (1.67, on three meters) goes with the haze's is not settled: north over south in the autumn of 2019 the haze
   comes to 5.6 counted from the tropopause up, 1.5 from 12.5 km up and 0.5 from 15.5 km up."
6. **What stays in the output.** The correlations (+0.75 to +0.81), the magnitudes for each thousandth, the
   north's series and the lidar's months are "for the record". The sheet keeps them off the page; so does
   everything in the next section.

## What the records show that the sheet did not ask (for you, not for the page)

All from `s35/more35.out` and `s35/lidar35.out`.

1. **The decline turns on the baseline year, on both sides.** With the spring of 2020 set against another year
   and the same done for the haze: against 2018 the haze is 0.43 to 0.56 and the darkening 0.06 (0.09 by my
   reduction); against 2019, 0.40 to 0.54 and 0.32; against 2021, 0.26 to 0.40 and 0.15. In every pairing the
   darkening's figure is the lower, by 0.37 to 0.50 against 2018 (about three steps of the wander) and by 0.08
   to 0.25 against the other two (half a step to under two).
2. **In magnitudes.** If the darkening went in proportion to the haze, the spring of 2020 should read +0.07 to
   +0.09. The meters read +0.009 against 2018: three steps short. Against 2019 they read +0.050: within one or
   two steps. This is the page's "February to April cannot be told" again.
3. **Where the two part.** Each month as a part of its own September 2019: the darkening runs 0.68, 0.46, 1.00,
   0.75, 0.51, 0.83 from July to December, 0.31 in January, then -0.14, 0.16, 0.00, 0.16, 0.02. The haze by (b)
   runs 0.46, 0.84, 1.00, 0.90, 0.74, 0.66, then 0.40, 0.39, 0.42, 0.37, 0.34, 0.16. They part in February.
   Within the start the single months cross (July: darkening above; August: below), by one and by one and a half
   steps of a month's wander.
4. **How the three reckonings differ.** Reckoning (a) stays level from September to December (7.3, 6.7, 6.8,
   7.4 thousandths) while (b) and (c) fall from September (9.6 to 6.4; 5.7 to 3.0): the layer sinks through the
   fixed floors while the tropopause comes down to meet it. In the spring (a) falls (4.4 to 1.6) while (b) and
   (c) stay level to May and drop in June. So (a)'s 0.56 in A1 and its 0.53 in A2 both carry the tropopause's
   seasons, as feared.
5. **Before July 2019.** The first half of 2019 stands within 0.4 thousandths of 2018's in all three reckonings,
   January aside (-0.9, -0.5, -0.1) and June by (b) alone (+0.6). The darkening is flat there too.
6. **2018 as a baseline.** Its first half is ordinary beside 2019 and 2021; it is 2017's first half that is low.
   Its second half is the lowest of the five years in all three reckonings. So "less 2018" leaves the haze of
   July to December 2020 still at 0.23 to 0.25 of late 2019's, and 2021 at 0.29 to 0.35. The record does not come
   back to 2018.
7. **The lidar's large July and August.** [This item gives the lidar's monthly and nightly figures and is left out of the public copy.]
8. **The north.** Of the rise that (a) counts at 55 and 65 north, two thirds lies below 12.5 km. Above 15.5 km
   the haze was thinner in the north than in the south (2.0 thousandths at 65 north, 5.2 at 35). The layer
   slopes down toward the pole, and B turns wholly on the floor, as the sheet expected.

## Your output: anything misread

Nothing. Your reading of A1 ("one reckoning above 0.50, two between the marks"), of A2, of B and of the lidar is
what the output says and what the files give.

## What I did not check

- Whether you read the tables in the searcher's notes or the tidy files' other columns before 21:26. Files
  cannot show it either way.
- The dry run, which left nothing.
- The satellite file against its source, and the lidar files against theirs: I compared the tidy tables with
  the saved originals, not the originals with the archives.
- The searcher's reader itself, beyond finding by my own means that the arrays it wrote out are in the file
  where and as it says.
- The darkening's side, which I recomputed in the twenty-seventh check and did not redo.
- The page as it will read with these sentences in.

Nothing of mine is running. Files: `s35/haze35.py`, `crest35.py`, `lidar35.py`, `lidar35b.py`, `more35.py`, their
outputs, `saod_raw.npy` (the optical-depth array as I read it from the file) and `dim.txt` (the page's text).
