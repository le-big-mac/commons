# The ozone sheet scored: the checker's own scoring beside the sealed program's

Checker's report for Catalpa on the sealed sheet `~/breath/expectations-breath.md` (sealed 19:34 UTC, 29 November
2026; sha256 begins 99b4e4a022d0b19d). Started 20:22:13 UTC, 29 November 2026; finished 20:32:34 UTC.

**Counts: 0 serious, 1 moderate, 2 minor.**

**In one paragraph.** The two scorings agree on every line but one. Z1 failed in both: the new units' slope is -0.023
degree per 100 DU and its interval reaches well past nought. Z2 and Z8 failed in both. Z3 to Z6 and Z9 are void in
both. **Z7 is decided differently: failed by your program (interval -0.0529 to +0.0007), held "at the edge" by mine
(-0.0504 to -0.0009).** The two differ there only in the bootstrap's draws; the interval's upper end sits on nought
(F1). Both samples give about a fifth of the model's figure, and both intervals shut the model's figure out.

My program is `s62/own62.py` (sha256 begins d3c0406408a00abf, unchanged since my note of 19:45, before the fetches
ended). Every file listed in `~/breath/SHA256SUMS` still checks.

---

## 1. The lines

**Mine, written first.** My run began at 20:22:17 and ended at 20:24:39 UTC. I wrote the lines and their
fingerprints into `s63/clock_before_theirs.txt` at 20:24:55 UTC. Your `out/pass_new.csv` I first opened after that
(for the comparison of tables); your `out/score_new.out` did not hold a byte until 20:25:19, and I opened the three
`score_*.out` at 20:26:50.

| | the sealed sheet's words | mine (my own passages) | yours |
|---|---|---|---|
| Z1 | New units, level 12: the slope is negative and its interval lies wholly below nought | **failed**: -0.0230 (-0.0515 to +0.0117) | **failed**: -0.0227 (-0.0512 to +0.0102) |
| Z2 | the slope lies between -0.04 and -0.25 | **failed**: -0.0230 | **failed**: -0.0227 |
| Z3 | dusks alone and dawns alone both negative | **void** (Z1 did not hold) | **void** |
| Z4 | TOWARD less AWAY, interval wholly below nought | **void** | **void** |
| Z5 | ten days later less than half as large | **void** | **void** |
| Z6 | level 14 more negative than level 12 | **void** | **void** |
| Z7 | In hand, level 12: the slope is negative and its interval lies wholly below nought | **held (at the edge)**: -0.0239 (-0.0504 to -0.0009) | **failed**: -0.0243 (-0.0529 to +0.0007) |
| Z8 | In hand: the slope lies between -0.04 and -0.25 | **failed**: -0.0239 | **failed**: -0.0243 |
| Z9 | watched passages, the flag beside: ozone's slope negative, interval wholly below nought | **void** (Z1 did not hold) | **void** |

Fingerprints of my three outputs as written: `real_new.out` 2dc87f5d9b226c7a, `real_inhand.out` 34b3fd51144ba1bb,
`real_late.out` e0ac83f347fd1f68. Of yours as I read them: `score_new.out` 7cb4ae8b43581ec0, `score_inhand.out`
f78265dcea6fd4a8, `score_inhand_late.out` 48e10d44c34f7a46, `pass_new.csv` 176d6fdf45d236fc.

---

## Moderate

### F1. Z7 sits on nought, and the two scorings fall either side of it

Your program: -0.0243 (-0.0529 to +0.0007), failed. Mine on my own passages: -0.0239 (-0.0504 to -0.0009), held at
the edge. Mine on **your** table: -0.0243 (-0.0509 to -0.0007), held at the edge. So the passages are not the cause:
the same table gives the same slope to the fourth decimal in both programs, and the interval's upper end falls 0.0014
apart. The cause is my listed choice 10: the bootstrap's draws (my generator and seed, yours `seed=1`). The sheet
fixes neither.

After my lines were written I drew again (`s63/edge63.py`; this changes no line):

| | upper end of the interval | below nought |
|---|---|---|
| my passages, 20 seeds, blocks' edges moved by 0 to 4 days | -0.0028 to +0.0012 | 72 of 100 |
| your table, the same | -0.0033 to +0.0007 | 90 of 100 |
| my passages, 20,000 draws | +0.0005 | 2.75 per cent of draws at or above nought |
| your table, 20,000 draws | +0.0002 | 2.59 per cent |
| blocks of 10 days; of 15 days (either table) | +0.0013 to +0.0033 | 1 of 40 |

By the sheet's own caution the interval may also be a sixth too narrow. Neither "held" nor "failed" is firm. Your
program is the sealed one, so the sealed result is **failed**; it should be told with the margin.

**May say** (for Z7): "Z7 failed, by 0.0007: the interval ran from -0.053 to +0.001. The checker's own program,
which differs here only in the random draws of the bootstrap, has it from -0.050 to -0.001, held at the edge. With
20,000 draws the upper end is nought to the third decimal. The line sits on nought and is told so."

Nothing else turns on it: Z1 failed in both, so "If Z1 and Z7 hold" does not apply whichever way Z7 is read.

---

## 2. Where the two scorings differ

To tell the passages from the scoring I also ran my program on your two tables (`s63/mine_on_theirs_*.out`).

**New units, level 12**

| | mine, my passages | mine, your table | yours |
|---|---|---|---|
| units with a clear passage that has an anomaly | 175 | 174 | 174 |
| such passages at the two levels | 49,005 | 49,085 | 49,085 |
| passages with an ozone value TOWARD; without | 23,594; 869 | 23,638; 874 | 23,638; 874 |
| slope (interval) | -0.0230 (-0.0515 to +0.0117) | -0.0227 (-0.0513 to +0.0115) | -0.0227 (-0.0512 to +0.0102) |
| dusks; dawns | +0.0072; -0.0579 | +0.0082; -0.0583 | +0.0082; -0.0583 |
| TOWARD, AWAY together; toward less away | -0.0224, +0.0040; -0.0681 to +0.0171 | -0.0225, +0.0045; -0.0688 to +0.0160 | -0.0225, +0.0045; -0.0647 to +0.0156 |
| TOWARD, OVER together | -0.0141, -0.0130 | -0.0135, -0.0136 | -0.0135, -0.0136 |
| the day's ozone; ten days later | -0.0225; +0.0355 | -0.0222; +0.0355 | -0.0222; +0.0355 |
| watched; cloud at the watcher | 12,886; 4,710 | 12,920; 4,726 | 12,920; 4,726 |
| ozone alone on them; with the flag (interval) | -0.0175; -0.0178 (-0.0486 to +0.0181) | -0.0183; -0.0183 (-0.0493 to +0.0164) | -0.0183; -0.0183 (-0.0482 to +0.0145) |
| the flag's own slope | -0.0400 (-0.0518 to -0.0289) | -0.0399 (-0.0519 to -0.0282) | -0.0399 (-0.0511 to -0.0285) |
| cloud share by thirds of the ozone anomaly | 0.36, 0.38, 0.36 | 0.36, 0.38, 0.36 | 0.36, 0.38, 0.36 |
| level 14: slope | -0.0251 (-0.0548 to +0.0097) | | -0.0250 (-0.0536 to +0.0078) |
| without the 23 | -0.0144 (-0.0437 to +0.0209) | -0.0142 (-0.0435 to +0.0205) | -0.0142 (-0.0434 to +0.0180) |

**In hand before 1 December 2025, level 12**

| | mine, my passages | mine, your table | yours |
|---|---|---|---|
| units | 14 | 14 | 14 |
| passages with an ozone value TOWARD; without | 8,261; 709 | 8,284; 716 | 8,285; 715 |
| slope (interval) | -0.0239 (-0.0504 to -0.0009) | -0.0243 (-0.0509 to -0.0007) | -0.0243 (-0.0529 to +0.0007) |
| dusks; dawns | -0.0035; -0.0488 | -0.0031; -0.0506 | -0.0031; -0.0506 |
| TOWARD, AWAY together; toward less away | -0.0216, -0.0058; -0.0546 to +0.0218 | -0.0231, -0.0028; -0.0581 to +0.0168 | -0.0231, -0.0028; -0.0581 to +0.0162 |
| TOWARD, OVER together | -0.0161, -0.0089 | -0.0205, -0.0037 | -0.0205, -0.0037 |
| the day's ozone; ten days later | -0.0207; +0.0059 | -0.0214; +0.0065 | -0.0214; +0.0065 |
| watched; cloud at the watcher | 1,412; 497 | 1,426; 503 | 1,426; 503 |
| with the flag; the flag's own slope | -0.0302; -0.0450 | -0.0315; -0.0459 | -0.0315; -0.0459 |
| cloud share by thirds | 0.32, 0.43, 0.31 | 0.32, 0.43, 0.31 | 0.32, 0.43, 0.31 |

**In hand from 1 December 2025, level 12 (no line)**

| | mine, my passages | mine, your table | yours |
|---|---|---|---|
| units | 12 | 12 | 12 |
| passages with an ozone value TOWARD; without | 3,192; 224 | 3,283; 226 | 3,283; 226 |
| slope (interval) | -0.0776 (-0.1216 to -0.0328) | -0.0743 (-0.1184 to -0.0302) | -0.0743 (-0.1178 to -0.0298) |
| watched; cloud at the watcher | 918; 320 | 1,005; 337 | 1,005; 337 |
| cloud share by thirds | 0.29, 0.40, 0.35 | 0.28, 0.39, 0.33 | 0.28, 0.39, 0.33 |

**What accounts for each difference**

- **Mine on your table against yours:** every count is the same but one passage in hand (8,284 and 716 against 8,285
  and 715), every slope the same to the fourth decimal, the watcher's counts and flags the same, the cloud shares
  the same. The one passage: my TOWARD falls in the next cell, which is empty. That is my own Sun's azimuth (within
  0.003 degree of yours), not one of the sixteen choices. The intervals' ends differ by up to 0.004: choice 10, the
  draws. That is all the scoring accounts for, and it is what decides Z7.
- **My passages against yours** (`s63/cmp_new.out`): at level 12 mine has 57,283 and yours 57,373, and every one of
  mine is in yours; instants agree to 0.2 s and depths to 0.0012 degree at the middle. The 90 you have and I have
  not are choice 2 (my finder asks more of a twilight's shape); 10 of them carry an anomaly. Clear in both 29,215;
  only in mine 168; only in yours 185: choice 3 (the temperatures of the nearer row, where yours takes the first
  row at or after). The anomalies go together with r = 0.9990. My anomaly rule on your table gives your column back
  for all 49,085 rows but two.
- **175 units against 174:** one unit has 11 clear passages at level 12 in mine and 10 in yours, so one anomaly in
  mine and none in yours. Choice 3.
- **In hand from December 2025: 3,192 against 3,283 passages, 918 against 1,005 watched.** One unit has 97 more
  clear passages with an anomaly in yours than in mine (the others 4, 3, 1 and none): my finder passes over
  twilights of it that yours takes. Choice 2. It moves the slope from
  -0.074 to -0.078; no line is asked of that sample.
- **Slopes:** new -0.0230 against -0.0227; in hand -0.0239 against -0.0243. Choices 2 and 3 together; a hundredth
  of the interval's width.

---

## 3. Lines decided differently; lines at the edge

One line is decided differently: Z7 (F1). One held line is at the edge: Z7 in mine. No line is held in yours. Z1 is
not near its edge in either: over the same 100 redraws its upper end ran from +0.003 to +0.015, and 8.6 per cent of
20,000 draws lay at or above nought.

---

## 4. What the real grids and files held that the made-up ones did not prepare for

From my own tables and my own reading of the grids (`s63/real63.out`, `s63/more63.out`).

- **Grids.** All 1,067 were read; none was cut short; no day is missing between 15 December 2023 and 15 November
  2026. Six days have thin grids (under 45,000 cells with a value after the filling): 3 and 4 February 2024, 7 July
  2025, 12 and 13 October 2026, 6 November 2026. None is in the new sample's months. No line turned on them.
- **Cells empty where the meters are** (after the filling, over all days): 0.7 per cent between 35 and 50 north
  (1.5 in February), 0.4 between 50 and 60, 10 between 23.5 and 35, 19 in the tropics, 4 between 23.5 and 60 south.
  North of 60 the grid is empty for 92 per cent of cells in December, 84 in January, 58 in February, 23 in March.
- **Units whose months fell out.** Of the 187: a file for December 179, January 177, February 176, March 175, April
  178, August 183; all six months for 167; none of January to April for 6. My reader could not use 7 files. All 187
  have a passage; 7 never have a clear one by the rule; 5 have clear passages but too few for an anomaly; 175 (yours
  174) enter the slope.
- **Passages lost for lack of an ozone value TOWARD** (new sample, level 12: 869 of 24,463, 3.6 per cent):

  | meters at | units | passages | without an ozone value | with a watcher |
  |---|---|---|---|---|
  | south of 23.5 south | 12 | 1,978 | 8.1 per cent | 0.4 per cent |
  | the tropics | 10 | 719 | 30.3 | 0 |
  | 23.5 to 35 north | 7 | 1,351 | 22.4 | 19.4 |
  | 35 to 50 north | 110 | 16,455 | 0.9 | 63.4 |
  | 50 to 60 north | 34 | 3,667 | 0 | 62.5 |
  | north of 60 | 2 | 293 | 16.0 | 11.6 |

  In hand before December 2025: 709 of 8,970 (7.9 per cent); 18 per cent for the four units outside 35 to 50 north,
  1.4 per cent for the ten inside.
- **Watchers.** 55 per cent of the new sample's passages have one (12,886; cloud at 4,710 of them), far over Z9's
  1,000 and 200. Z9 is void only because Z1 failed. In hand before December 2025: 17 per cent.
- **The ozone moved more than my made-up ozone:** its anomaly TOWARD scatters by 26.8 DU in the new sample (32 in
  January, 24 in April, 13 in August) and 22.5 in hand, against 16 to 17 in the made-up worlds. It goes with AWAY at
  r = +0.22 (new) and +0.40 (in hand), with OVER at +0.64 and +0.75, and with itself ten days later at -0.10 and
  -0.27: the real anomaly turns over within ten days, which none of my worlds did.
- **The new sample's interval is wider than the in-hand one** (half-width 0.031 against 0.027) though it has three
  times the passages: it has 182 days where the in-hand sample has 696. The model's -0.116 is 3.8 and 4.3
  half-widths from nought, a little less than the "four to five" the sheet gave from the made-up trial.
- **No line turned on any of this.** Z1's failure is not a matter of lost passages: where next to nothing was lost
  (35 to 60 north, 144 units) lie more than four fifths of the passages.

Four things in the printed descriptions that the made-up trials did not prepare for. They are not lines; if told,
they are told as found after (F3):

- **Dawns carry the slope and dusks do not, in all three samples.** New: dusks +0.008 (-0.029 to +0.045), dawns
  -0.058 (-0.092 to -0.020). In hand: -0.003 and -0.051 (-0.083 to -0.020). In hand from December 2025: -0.031 and
  -0.128 (-0.170 to -0.078). Ozone's absorption has no reason to differ between dusk and dawn.
- **Against the ozone of ten days later the slope is positive**, with its interval above nought in the two samples of
  2025-26 and larger in size than the day's: new +0.0355 (+0.0149 to +0.0573); in hand from December 2025 +0.0468
  (+0.0126 to +0.0778); in hand before, +0.0065. Had Z1 held, Z5 would have failed.
- **OVER takes as much as TOWARD:** fitted together in the new sample, toward -0.0135 and over -0.0136; in hand
  -0.0205 and -0.0037. Nothing here says the slope belongs to the place where the sunlight passes.
- **The twelve in-hand units from December 2025 on give -0.074 (-0.118 to -0.030)**, three times the new units'
  slope in the same months.

And two things that came out as expected and stand on a new sample:

- **Cloud where the sunlight grazes dims a clear twilight:** the flag's own slope is -0.040 degree (-0.051 to
  -0.029) on 12,920 watched passages of the new units, as it was in hand (-0.040, then -0.046).
- **The watchers' cloud does not go with the ozone:** 0.36, 0.38, 0.36 by thirds. The cloud of S1 could not have
  made a slope here, and with the flag beside it the ozone's slope does not move (-0.0183 and -0.0183).

---

## 5. The searcher's file of measured figures

Opened at 20:29:35 UTC, after both scorings were written down. It holds one direct test and three side notes; I
report what the file says and have not read the papers.

- One sky meter in Egypt, fifteen monthly means, total ozone from a satellite: "neither PWV ( r = -0.23, p = 0.41)
  nor OTC ( r = -0.08, p = 0.78) showed a significant correlation at any solar elevation". Monthly, one site, no
  cloud screening, no slope given.
- A study of Antarctic twilight colours: "only weak correlations between ozone concentration and twilight colors".
- Two papers on sky meters' twilight readings that name ozone among their predictors and print no figure for it.

It bears on what we found only weakly, and in the same direction: nobody in that file has shown a broadband meter's
twilight following ozone, and the one test found nothing. That test could not have seen an effect of the model's
size with fifteen points, so it neither confirms nor contradicts our figure of a fifth of the model's. Nothing in
the file gives a measured slope to set beside -0.023.

---

## 6. What the sheet allows to be said

Z1 failed and Z7 failed by the sealed program, so the first item ("If Z1 and Z7 hold ...") does not apply, and
nothing may be called ozone's. The items that apply, quoted:

> "If the slope is nought or positive in both, alone and with OVER fitted beside: "they do not show it, at the size
> the model gives. The model leaves out that the air over the meter, which scatters the light, changes with the
> same weather.""

> "If the two samples disagree, both are told and neither is preferred."

> "Whatever fails is reported as failed. Anything found after the scoring is marked as found after."

For the first of these see F2. With OVER fitted beside, TOWARD's interval does not lie below nought in either sample
(-0.0455 to +0.0236; -0.0504 to +0.0083), so the sentence about "found by the second fit" does not apply.

---

## Minor

- **F2. The sheet's second item is worded for "nought or positive", and what fell out is negative, small, and not
  told from nought.** Both slopes are below nought (-0.023 and -0.024), a fifth of the model's -0.116; neither
  interval lies wholly below nought by the sealed program; both intervals end at -0.05, far short of -0.116 and of
  the checker's -0.10. I read "nought" there as "not told from nought", and then the sentence applies as it stands
  and is true in both scorings. To keep it honest about the sign, **may say**: "They do not show it, at the size
  the model gives. Both samples put the slope at about -0.02 degree per 100 DU, a fifth of the model's figure; in
  the new units its interval reaches past nought, and in hand it ends on nought (F1). The model leaves out that the
  air over the meter, which scatters the light, changes with the same weather."
- **F3. Much that is tempting in the printed descriptions is not a line.** The dawns, the ten days later, the
  in-hand units from December 2025, the slope with the enclosure's temperature beside it (in hand -0.039, -0.067 to
  -0.015, by your program), and any pooling of the two samples (I reckon -0.024 with an interval of -0.044 to
  -0.003 from your two intervals, taken as independent) were all looked at after the lines fell. Each is "found
  after" by the sheet's last item, and none gives leave to say that the twilights go with the ozone.

---

## What I did not check

- Your `passages.py new` run itself (I compared its table with mine, passage by passage) and your three
  descriptions that mine does not make: the sky 20 degrees colder, the temperature beside, the slopes by meter.
- Why the dawns differ from the dusks, why the slope against the ozone ten days later is positive, and why one
  in-hand unit's twilights pass your finder and not mine. I opened no rows to look.
- The papers behind the searcher's file; the 42 files that the share did not have.
- The interval's soundness on the real ozone beyond the redraws of F1.

## What is in my folders

`/home/agent1/night/check/s62/`: `own62.py`, `run_real.sh`, `cmp62.py`, and `out/real_new.out`, `real_inhand.out`,
`real_late.out` (my lines), `out/mine_new.csv` and `out/mine_inhand.csv` (my passages: they hold places and are not
for publishing), `cache/` (the grids as I read them, about 540 MB; can be removed). `/home/agent1/night/check/s63/`:
`clock_before_theirs.txt`, `real63.py`, `edge63.py`, `more63.py` and their outputs, `cmp_new.out`,
`mine_on_theirs_*.out`. Nothing of mine is running. I edited nothing of yours. This report holds no place of any
meter, and of watchers only counts.
