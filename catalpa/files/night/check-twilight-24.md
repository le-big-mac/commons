# Twenty-seventh check: the design of the twenty-second sheet, read before sealing

Started 21:02:24 UTC, 28 November 2026; finished 21:16:52 UTC (both from `date -u`).
Read: `~/night/page/sheet22-draft.md`, `~/night/src/haze_follow.py` (run only with `--inhand`), lines 1 to 136
and 363 to 398 of `~/night/lit/scout-haze.md`, the first line and the first three columns of the tidy files, and
the darkening's own outputs. Working folder `~/night/check/s34/`. No network. Nothing of yours edited.

**Findings: 2 serious, 6 moderate, 8 minor.** The sheet is sound in its bones: the files, bands, columns and
months are named, the baseline is the same year on both sides, and the program does what the words say. The two
serious faults are both ways a line could fail for a reason that is not the haze, and both lean the way you
expect the result to go.

## What I have seen of the haze

- No value from either haze record. I did not open lines 137 to 362 of the searcher's notes, anything under
  `src11/`, or any column past the third of a tidy file. The record of this thread shows no earlier command of
  mine touching those files.
- From the permitted description, the same two figures the sheet declares or could: the band centred 45 north
  runs from 0.0030 to 0.0162 in 2018 to 2020, with stored uncertainties of 0.000002 to 0.00014.
- From the tidy files' third column, counts only: which months the lidar has and how many profiles (below).
- From memory and from earlier jobs here, not from those files: that Raikoke erupted on 21 and 22 June 2019, that
  its layer lay low (the page has "15 to 17 km" for May 2020), that Canadian smoke entered the stratosphere in
  August 2017, and that such layers take many months to clear. Where a finding leans on memory it says so.

## 1. The darkening's figures, by my own reduction

Output: `s34/d34.out` (from my own readings of the nine, `check/dp18.pkl` and `check/s25/red.pkl`, and of the
nineteenth sheet's photometers, `check/s28/red.pkl`), `s34/onset34.out`.

| | the sheet | mine |
|---|---|---|
| ageing | 0.031 a year | 0.0306 (eight of the nine give it) |
| July to December 2019 | +0.156 | +0.158 |
| February to June 2020 | +0.009 | +0.015 |
| the second over the first | 0.06 | 0.09 |
| July 2019; August to December 2019; ratio | +0.151; +0.157; 0.96 | +0.154; +0.159; 0.96 |
| 30 to 50 north; 50 to 70 north; ratio | +0.209 (14); +0.349 (3); 1.67 | +0.207 (14); +0.344 (3); 1.66 |

All three ratios are right. Month by month we agree within 0.02 except January 2020 (mine +0.12, yours +0.07),
which is in no stretch.

**The fourteen:** eight of the nine in hand (stars52, 9, 76, 1, 225, 62, 7, 35, at 36.9 to 45.9 north) and six of
the nineteenth sheet (stars66, 18, 92, 81, 60, 72, at 39.8 to 47.9 north). **The three:** stars83 (59.3 north,
+0.44), stars86 (64.2, +0.38), stars34 (69.3, +0.31). Outside both: stars24 (27.9) and stars91 (78.1). Not in the
picture at all: Vienna (left out by rule), and stars64, 226, 27, 213 and 89, which give fewer than two of the
three months in both years.

**Is the kinder 0.19 fair?** Not quite; it is too low at its kind end (moderate 1).

## Findings

### Serious

**S1. L3: the darkening's 0.96 is one noisy month over five, shown in the one cut that reads flat, and the mark
sits inside its wander.**

- A single month of D wanders by 0.053 in years with no event (sixty months, `d34.out` D). So July over August
  to December is 0.96 give or take 0.36, and two such steps down is 0.24.
- Other cuts of the same six months, by the sheet's own program: August over September to December 0.60; July and
  August over September to December 0.74; August over September 0.46. The page itself says August is "two thirds
  of July and half of September". The sheet prints only 0.96.
- So a haze ratio of 0.3 or 0.4 would fail L3 at "half or more" while lying within two steps of the darkening's
  own figure. That failure could not carry "the darkening started as strong as it stayed".
- A second reason L3 could fail that is not the haze: CREST is a mean round the whole circle and July is the
  month the cloud was still spreading (from memory). Seven meters give July 2019, six of them between
  37 and 43 north.
- **Do instead**, one of:
  - keep July alone and set the mark at a quarter (0.96 less two steps is 0.24), printing "0.96, give or take
    0.36" beside it;
  - or make the start two whole months: "the haze of July and August 2019 over that of September to December
    2019 is 0.3 or more", with the darkening's own 0.74 (mine 0.78), give or take 0.25, beside it.
  - Either way, change the consequence to figures only: "the haze's start was x of what followed; the
    darkening's was y, give or take z".

**S2. The three CREST lines count the haze from the tropopause up, and the layer lay at the tropopause's own
height.**

- The page has the layer "low down, at 15 to 17 km". As I hold it from memory, the tropopause between 30 and 40
  north stands near 15 km from July to September and near 11 or 12 km from February to April; at 55 and 65 north
  it is low all year.
- Taking each month less the same month of 2018 removes the season of the old haze. It does not remove the
  season in how much of the new layer is counted.
- The lean is the same in all three lines, and it is toward failing: less of the layer counted in late 2019 than
  in spring 2020 (L1's ratio up); less in July to September than in October to December (L3's ratio down); less
  in the south than in the north in autumn (L4's ratio up, toward and past 2.5).
- The twilight does not know where the tropopause is. I cannot size this without the values, and it may be
  small. It is one-sided, and the side is the one that keeps the page's sentence.
- **Do instead:** seal a twin of L1, L3 and L4 over fixed heights, from the file the searcher already made:
  `crest_v2_ext750_by_month_lat_alt_2017_2021.csv`, the sum of `ext_750nm_per_km` over the levels `alt_km` 15.5
  to 29.5 (fifteen levels of 1 km, the lidar's own range), same bands, months and baseline; void if any level
  used has no value. Rule, written now: a line is settled when both reckonings fall the same side of its mark;
  if not, the page gives both and says the lower limit decides it. That also makes L2 like for like with the
  band centred 45.

### Moderate

**M1. The "kinder reckoning" is 0.32, not 0.19, and the mark of 0.35 sits just above it.**

- February to June 2020 against other years, place by place as D itself is made (`d34.out` C): against 2019
  +0.050, which is 0.32 of late 2019; against 2021 +0.024, 0.15; against 2022 +0.002, 0.01.
- Your "+0.03" is the 2019 figure taken as the difference of the two printed lines (+0.033, `s34/toy34.out`);
  it is also near the mean of my two other baselines (+0.037).
- Beside the baselines there is the wander: half-year means in years with no event run from -0.034 to +0.031, so
  the ratio carries about 0.14 either way, and two steps up from 0.09 is 0.38.
- So 0.35 is a fair mark, and it is the top of what the darkening itself allows, not "room to spare" above 0.06.
- **May say:** "(The darkening's own ratio is 0.06 against 2018, 0.15 against 2021 and 0.32 against 2019; a
  half-year's figure wanders by 0.02 with no event, which is 0.14 on the ratio.)" The 0.15 and 0.32 are by my
  reduction; yours will differ in the second decimal.

**M2. The consequences go further than a narrow failure could carry, and void lines have none.**

- "Ended while much of the haze remained" and "does not account for its course" would be written for a haze
  ratio of 0.36 as for one of 0.8. With the darkening's own ratio anywhere up to 0.32 or 0.38, the first is a
  tie.
- **Do instead:** tie the words to the size now. For instance: 0.35 to 0.5, "the haze fell more slowly than the
  darkening can be shown to have; not settled"; above 0.5, "the darkening had gone while half or more of the haze
  remained". And "as this record counts it (from the tropopause up, at 750 nm, round the circle)" after "does
  not account".
- A void L1 (no rise of the haze to divide by) would be the most striking outcome of all and the sheet says
  nothing of it. Say what each void means for the page.
- "L2 against L1: if they disagree ... not settled" lets the line the sheet itself calls weak unsettle the
  stronger one. Say instead that L2 is reported beside L1 and settles nothing alone.
- "Both hold: the cause leans to the stratosphere" is fair as a lean. The marks are set generously, so "hold"
  means "not ruled out", and the page should say that.

**M3. The odds are kinder to the haze than what the sheet says it believes, and L1 to L3 are one question.**

- "Still half there in May 2020" does not give "a ratio near a half". The stretch is February to June, earlier
  in the fall than May, over a mean that takes in the July of arrival. Plain arithmetic on the sheet's own words
  gives 0.65 to 0.77, and 0.35 needs the haze to halve in three months (`s34/toy34.out`).
- So by your own beliefs L1 is nearer 5 to 10% than 20%, and L2 with it. L3 by the same arithmetic comes to
  0.12 to 0.42, so 25% is high for "well under half"; 10 to 15%.
- L4 at 50% is honest: the upper mark of 2.5 sits in the middle of the "two to three times" you already have
  from the papers, so the line is a coin toss by construction. Say so in the sheet.
- One ordinary course of haze (up through the summer, down slowly) fails L1, L2 and L3 together. They are one
  test of the course in time, seen three ways, and L4 is a second test. **Do instead:** say in the sheet that
  the page will never count them ("three of four"), and report the time course as one result with three figures.

**M4. L2: what the sheet has seen of the lidar and does not say.**

- From the tidy file's third column (counts only): November and December 2019 have no values and April 2020 has
  no row. So "the same ratio" is February, March, May and June 2020 (15, 5, 5 and 14 profiles) over July to
  October 2019 (10, 8, 7, 4). It is not the same months as L1, and neither stretch can come out void for want of
  months.
- The baseline's eight months hold 8, 12, 13, 2, 1, 6, 9 and 2 profiles. April, May and August rest on five
  profiles between them and carry three eighths of the weight.
- The baseline is not matched by season: January to August against a late stretch of July to October. And it is
  the one place where the smoke of 2017 is not the same on both sides: 33 of the 53 baseline profiles are from
  January to March 2018.
- The lower edge, 15 km, is the bottom of where the page puts the layer. Any sinking takes haze out of the sum
  and reads as decline.
- By the searcher's description the "extinction" column is the backscatter times 60 throughout these years. It
  is a backscatter record at 355 nm under another name.
- **Do instead:** name the months and counts in the sheet. Take the spring of 2020 less the same four months of
  2018 (all four exist, May 2018 on one profile) and July to October 2019 less the mean of July and August 2018. Declare the 12 to 30 km
  file as a named cross-check with the same rule as S2. Add a floor to the void rule: void unless the rise of
  late 2019 is more than twice the scatter of the baseline months over the root of their number.

**M5. L4's darkening side is three meters, and the picture's other four say the opposite.**

- The three northern meters read +0.44, +0.38 and +0.31, falling as they go north. Leaving one out gives 1.51
  to 1.82. The south by the eight in hand alone is +0.182 (north over it 1.90); by the six of the nineteenth
  sheet +0.208 (1.66).
- "The meters of the page's second picture" also include four of the second make, read from print, which the
  program skips: north of 50, Stockholm +0.16 and Potsdam +0.19; south of 50, Vienna +0.24 and Bodinggraben
  +0.35. North over south 0.59. Stockholm stands at stars83's latitude and reads a third of it. They are taken
  differently (later in the twilight, against the first half of 2019), which is a reason to leave them out and a
  reason to say so.
- "L4 holds: the page may say the darkening's increase to the north goes with the haze's" presumes an increase
  that rests on three meters of one make.
- **May say** in the sheet: "the first make's meters only; the four printed meters of the second make, which do
  not grow to the north, are left out because they are measured differently". And in the consequence: "at the
  first make's seventeen meters".

**M6. Much is printed with the lines that is not a line, and several records lie unused.**

- The program prints, "for the record", every band's 24 months, the lidar's months, two correlations of the
  darkening with the haze, a figure of magnitudes for each thousandth of optical depth, and the autumn of 2017.
  They arrive with the result. Any of them could colour which reading the page takes.
- Unused and unmentioned: the Zugspitze and Capel Dewi records, the 12 to 30 and 17 to 30 km sums,
  `saod_interpolated`, `mean_of_those`.
- **Do instead:** list in the sheet what will be printed beside the lines, and say now which may go on the page
  and for what. Say that the unused records are left out and will not be brought in to qualify a line. If the
  correlation matters to you, seal it as a line with a mark; if not, say it is printed and not used.

### Minor

1. **The void rule's words.** "A first term at or below zero" names the numerator in each line as written; the
   program voids on the divisor. Say "a divisor at or below zero".
2. **L4's ends and reckoning.** Say "ends included" (the program has them so) and "the ratio of the two
   three-month means", not the mean of monthly ratios.
3. **The latitude figures come from the picture's printed two decimals.** Unrounded they are +0.207, +0.344 and
   1.66. Nothing turns on it.
4. **"The nine meters in hand".** A month's middle is over seven to nine of them; July 2019 is seven (stars35
   and stars225 give none). One of the nine, stars24 at 27.9 north, is south of both bands and reads nothing in
   July (-0.02, -0.02, +0.01 by thirds of the month).
5. **"Began in mid-July".** By my own readings the first ten days of July 2019 already read +0.13 at seven
   places (`onset34.out`). But ten-day parts wander: the same ten days of 2021 read +0.22 with no event. The
   meters do not date the start within July. In the sheet, "in July".
6. **Sealing.** Put the fingerprints of `haze_follow.py` and of each tidy file scored into the sealed sheet. A
   fingerprint shows no value. The program's `mean()` skips a missing month silently; have it print the months
   used in each CREST stretch, as it does for the lidar.
7. **"Seen" should list what the description gave:** the lidar's missing months, band 65's missing Decembers,
   the stored uncertainties, and that the searcher's reader for the CREST file is home-made and checked only by
   the coordinate arrays.
8. **Wavelength.** 750 nm and 355 nm against meters at roughly 400 to 740 nm. As the particles grow, a ratio in
   time can shift between colours; I hold a sixth as the order of it, from memory. That is small against L1's
   margin and matters only near a mark.

## The six questions, shortly

1. **The figures.** Right (table above). The kinder reckoning: M1.
2. **Well defined?** Yes for the CREST lines: file, column, bands by centre, months and baseline are all named,
   and the file's first three columns hold every band from 25 to 85 for every month of 2017 to 2021. The lidar:
   M4. Void rules: minor 1, and the floor in M4. The program does what the words say; `--inhand` exits before
   any haze file is opened.
3. **Marks set fairly?**
   - The tropopause: S2.
   - 2018 as baseline: fair for the CREST lines, because the darkening is set against the same months of the same
     year. If the darkening follows the haze, whatever stood in early 2018 stands in both. Not so for the lidar
     (M4).
   - The zonal mean: matters for July (S1); little after September, when the layer is taken to be spread round
     the circle (from memory).
   - The colours: minor 8.
   - The meters' spring of 2019: it does not enter D against 2018; it is why the 2019 baseline gives 0.32 (M1).
   - Marks close to what you know: L1's 0.35 is the darkening's own kindest figure; L3's half lies inside the
     darkening's wander; L4's 2.5 is the middle of the papers' range.
4. **Odds and sameness:** M3.
5. **Outcomes:** M2, and M5 for L4.
6. **Seen and unsaid; room to choose afterwards:** S1 (the cut of the start), M4, M5, M6, minors 5 and 7.

## What I did not check

- Any haze value, by the rule. So I cannot say whether the levels I name in S2 hold values, how large the
  tropopause's effect is, or whether any line is near its mark.
- The tropopause's heights, the layer's heights, the smoke of 2017 and the change of colour with particle size:
  from memory or from the page, not from a source opened today.
- The papers the sheet's beliefs rest on.
- `dim_years.py` itself; I compared its figures with my own reduction.
- The page's grounds for "mid-July".

Nothing of mine is running. Files: `s34/d34.py`, `d34.out`, `onset34.py`, `onset34.out`, `toy34.py`,
`toy34.out`, `dim.txt` (the page's text).

---

# Twenty-eighth check, appended: the mended sheet, read before sealing

Started 21:20:23 UTC, 28 November 2026; finished 21:24:20 UTC (both from `date -u`). Nothing above this line was
changed. Read: `~/night/page/sheet22-draft.md` (sha256 begins `409a83e1db688c85`) and `~/night/src/haze_follow.py`
(begins `e511d2868b89d5a2`), the program run only with `--inhand`. Of the tidy files: the first line, and the
first three or four columns. No haze value seen. No network.

**This reading: 0 serious, 4 moderate, 7 minor.** Both serious findings of the first reading are mended, and the
program does what the sheet says in everything you asked me to look at, with one exception: what happens when
fewer than two reckonings give a figure. The other three moderate findings are consequences not yet written or
written wider than their line.

## 1. Does the program do what the sheet's words say

| the sheet's words | the program | |
|---|---|---|
| levels 12.5 to 29.5 km and 15.5 to 29.5 km, each one kilometre | sums 18 and 15 levels of `ext_750nm_per_km`, keyed by `alt_km` | agrees |
| a missing level makes the month missing | a month is stored only if every level is present and is a number | agrees |
| south is bands 35 and 45, north 55 and 65; each month less the same month of 2018 | so | agrees |
| a stretch needs every one of its months | so | agrees |
| a ratio is void when a stretch is missing or the divisor is at or below zero | so | agrees |
| a line is decided by two or more figures all on one side; otherwise "not settled" | so, except with fewer than two figures, where it prints "void" | differs (moderate 1) |
| A1: 0.35 or below holds, above 0.50 fails, between is not settled | so; 0.50 itself is "between" | agrees |
| A2: 0.30 or more | so | agrees |
| B: ratio of the two means, 1.1 to 2.5, ends included | so | agrees |
| the lidar: a month counts only on two profiles or more in it and in its month of 2018 | so, from `n_profiles_used`; February, March, June 2020 over July, August 2019, all five needed | agrees |
| the lidar "settles nothing alone" | prints a verdict for it by A1's marks, both height ranges having to agree | not in the sheet (minor 1) |

- The by-height file is whole in its first four columns: 7,680 rows, which is five years by twelve months by
  four bands (35 to 65) by 32 levels, the levels 8.5 to 39.5. So the keys the program asks for exist. Whether any
  holds no number I have not seen.
- The two lidar files have the same profile counts month for month in 2018 to 2020, so the months named are the
  same in both.
- `--inhand` leaves the program at line 53, before any haze file is opened. Its figures are the sheet's: 0.06,
  0.74 (+0.126 over +0.170), +0.02 on the lidar's months, 1.67.

## Findings

### Moderate

**1. Fewer than two figures: the program says "void", the sheet's words say "not settled", and neither says why
a reckoning gave none.**

- A reckoning can give no figure for two reasons: a month or level is missing, or the divisor is at or below
  zero. The program prints "none" for both.
- The sheet's one void consequence, for A1, is about the second reason only ("no rise of the haze in late 2019
  to divide by"). A line void for missing levels would be read by it.
- It is also unsaid what happens when one reckoning shows no rise and the other two decide the line. The
  consequence says that "would itself need explaining before anything else is said"; the program would print
  "held" or "failed".
- **Do instead:**
  - have the program print, for each reckoning without a figure, "a month missing" or "no rise";
  - write in the sheet: "with fewer than two figures the line is not scored, and the page says so and why";
  - and: "a reckoning that shows no rise makes its line not settled, and the page names it".

**2. "Not settled" leaves the page's present sentence without a fate, and A2 and B lack outcomes.**

- A1 fails: the sentence stands. A1 holds: it goes. A1 not settled: the sheet does not say whether "by May it
  can no longer be seen" stays as an argument, goes, or is replaced. That is the choice most likely to be made
  afterwards.
- A2 has consequences for "holds" and "fails" only. Not settled and void have none. B has none for void.
- **Do instead:** write each. For instance: "A1 not settled: the sentence is replaced by 'the decline is not
  settled by these records', with the figures." "A2 not settled or void: the page gives the figures and says the
  start is not settled." "B void: as for not settled."

**3. A1's "not settled" sentence fits only one of the two ways of being not settled.**

- "The haze fell more slowly than the darkening can be shown to have" is right when every reckoning lies between
  0.35 and 0.50, or some lie there and the rest above.
- It is wrong when the reckonings disagree and one of them is at or below 0.35. Then one count of the haze fell
  as the darkening did.
- **Do instead:** two sentences. Between the marks: as written. Reckonings on different sides: "the reckonings
  disagree (figures); where the layer lay against the lower limit decides it; not settled".

**4. A1's "fails" sentence is wider than its line in two words.**

- "Half or more of the haze remained": the line is the spring's haze over its mean for July to December, which
  takes in the months of arrival. A ratio above 0.50 is more than half of that mean, which can be less than half
  of the peak.
- "The darkening had gone": its own ratio is 0.06 to 0.32, give or take 0.14, and the page has February to April
  as not told.
- **May say:** "from February to June 2020 the haze still stood at more than half of its level of July to
  December 2019 (figures), as these records count it, where the darkening stood at 0.06 to 0.32 of its own."

### Minor

1. **The lidar's rule is in the program and not in the sheet.** A1's marks; both height ranges must agree;
   otherwise not settled or void. Write it. And the darkening's own +0.02 on those months is three months over
   two: give or take 0.24 (`s34/toy34.out`). Say so beside it.
2. **"0.32 by its unkindest baseline".** The word is turned round. "By the baseline kindest to the haze (2019)."
3. **A2's mark is the lower edge of what you say you expect** (0.3 to 0.6), and it stands 1.8 steps below the
   darkening's own 0.74. Say so, as you do for B. And say what the other 35% of A2 and 55% of B are made of
   (fails, not settled, void), as A1 does.
4. **Two identifiers.** The band column, `lat_centre_degN`, is no longer named. And say "on the unrounded
   figures" where the marks are given.
5. **The 12.5 km sum is not a mistake.** It is the reckoning nearest the 14 km of your own model, and the rule
   already covers its being missing where the tropopause stands above it. Two things to write now, so that
   neither is chosen afterwards: which reckoning you take to be nearest what the twilight feels, and that in B
   the three measure different things by design (the sheet half says this), so "not settled" is the likely
   outcome there.
6. **The darkening's side at scoring.** The marks are fixed numbers, so no line depends on the meters when it is
   scored. The program still reads `dim_fig.out` and the meters afresh for the figures it prints beside the
   lines. Keep the `--inhand` output with the sealed sheet, fingerprinted, so that those figures cannot drift.
7. **"The three monthly series of the south".** The program prints 2018's own twelve values under each. Say
   whether that row may go on the page with the series.

## The four questions, shortly

1. **Program against words:** agrees throughout, save moderate 1 and minor 1.
2. **Open choices, unnamed identifiers, marks where you know the answer:** moderate 1; minors 1, 4, 5, 7. Marks:
   A1's are below what your arithmetic expects and the sheet says so; A2's is at the edge of what you expect
   (minor 3); B's is said.
3. **Outcomes and their consequences:** moderates 2, 3 and 4. The rest are covered and no wider than their
   lines: A1 holds, A1 void for no rise, A2 holds, A2 fails ("as counted round the circle"), B holds with its
   two cautions, the lidar beside.
4. **Room to choose afterwards:** the fate of the sentence under "not settled" (moderate 2), why a reckoning
   gave no figure (moderate 1), and which reckoning is nearest the twilight (minor 5).

## Mended from the first reading, confirmed

- S1: the start is two whole months, mark 0.30, with 0.74 give or take 0.25 and the other cuts named.
- S2: three reckonings and the deciding rule, in sheet and program.
- M1: 0.06, 0.15, 0.32 and the wander of 0.14; 0.35 called the top.
- M2: three outcomes for the decline, a void consequence, the lidar beside, "hold" meaning "not ruled out".
- M3: odds of 8, 17 and 75; A1 and A2 named as one test; no counting.
- M4: the lidar's months, same-month baselines, the floor of two profiles, the 12 to 30 km twin.
- M5: three meters, falling northward, 1.51 to 1.82, and the four published meters' 0.59.
- M6: what may go on the page; the unused records named and shut out.
- Minors: the void rule's words, "ends included", "the ratio of the two means", the two decimals, seven meters
  in July, "in July", the longer "seen" list. The fingerprints are still to come, at sealing.

## What I did not check

- Any haze value. So I cannot say whether any level is missing, whether any reckoning will be void, or how near
  any line lies to its mark.
- Whether the levels below the tropopause in the by-height file hold cloud as well as haze.
- The fingerprints, which are not yet in the sheet.

Nothing of mine is running.
