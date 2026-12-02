# Check of the cloud sheet, scored: my own scoring, and how the result may be told

Checker's report, 2 December 2026. Started 00:52 UTC, finished 00:59 UTC (both from the clock). The sealed
sheet (`expectations-cloud.md`, sha256 begins 742f399461c7cc1c) and the list `SHA256SUMS-cloud` (28 entries, all
matching when I began) were read first; the three sealed cloud programs are my patched copies byte for byte.

## Verdict

**The scoring stands: all eleven verdicts and every figure.** 5 held (K1 to K5), 6 failed (K6 to K11). None of
K6 to K9 is marked as resting on the cloud allowed for.

**The slope of +0.243 is the cloud's, and its likeness to the 0.25 you planted in the trial is chance.** My own
program plants nothing and reads the fetched files: +0.243 (+0.211 to +0.275). The same cloud read three, six
or nine days out of place gives nought every time. The fetched fields are the ones your look saw.

**After the fact, three things bear on the telling.** The slope is not one number (it is twice as steep east of
4 W as west of it, and in January as in the autumn of 2024). October's adjusted step depends on which slope:
+0.04 or +0.07. And January 2026, against the evening two before with cloud allowed for, reads +0.22, above
every one of 110 ordinary pairs: not a sealed line, and worth saying as a lead.

Findings: **serious 0, moderate 3, minor 4.** I do not need to read again.

## 1. My own scoring

Program `s98/own98.py`: my own step (`s93/own93.py`), my own reading of the cloud files (`s97/own97.py`), the
edge rule made from the sealed words, nothing planted. Your message gave me your figures, so I was not blind to
them; your files were opened only after my lines were written, at **00:53:02 UTC** (`s98/own_cloud.out`, sha256
begins 7d9792fb6d45859c).

| | as it is | high cloud, evening before to the night | adjusted | ordinary pairs above (of 132); of its own months |
|---|---|---|---|---|
| the slope | +0.243 (+0.211 to +0.275), 2,931 dark meter-pairs | | | |
| ordinary pairs' spread; largest | 0.096; +0.449 | | 0.078; +0.268 | |
| May 2024 | +0.555 (38 meters) | 0.19 to 0.10 | +0.589 | 0; 0 of 39 |
| October 2024 | +0.101 (12) | 0.17 to 0.40 | +0.043 | 37; 13 of 44 |
| January 2026 | +0.110 (14) | 0.07 to 0.08 | +0.110 | 10; 3 of 9 |
| March 2023 | +0.028 (36) | 0.64 to 0.42 | +0.058 | 30; 5 of 26 |
| April 2023 | -0.024 (16) | 0.11 to 0.38 | -0.026 | 86; 16 of 26 |
| 7 May 2024 | +0.165 (26) | 0.00 to 0.61 | +0.032 | 40; 10 of 39 |

**Against yours:** all 47 signed figures of my lines stand as printed in `out/score_cloud.out`; the eleven
verdicts are the same; beside K6 to K9 both programs print FAILED four times over (adjusted, unadjusted, and at
each end of the slope's range) and no mark.

**Two things in my own lines to own.**
- My tally line says "held 4". The eleven verdicts above it are right (5 held); the count missed one because of
  the kind of truth value it was handed. The line is wrong and I have left it as written.
- For March the two ends of the slope's range give +0.064 and +0.067 with +0.058 between them. That is not a
  slip: the figure is a middle over meters, and a middle need not move one way as the slope grows.

**What my hand in the sealed programs leaves unchecked.** The edge rule and the marks beside K6 to K9 are mine
in both programs. The mark's words have still never been printed, because no line turned. Nobody else has
judged either.

**The fetch, below the program** (`s98/fetch.out`). Each of the ten files has seven fields a day and four on the
first of the next month (214 or 221, as wanted), at 00, 03, 06, 09, 15, 18 and 21 UTC, in order, none repeated,
none flat. From the fetched file of May 2024 I made the look's two boxes again for 6 to 10 May at 21, 00 and
03 UTC: all thirty figures agree with `out/may7cloud.out` to 0.005.

**Is the slope the cloud's?** (`s98/after.out`)
- The same cloud read out of place by -9, -6, -3, +3, +6, +9 days: -0.015, +0.005, +0.011, -0.012, -0.003,
  -0.004, each range astride nought.
- Evenings of odd day number +0.255, of even +0.236. With each load left out in turn: +0.223 to +0.268.

## 2. After the fact (none of it sealed; all chosen with the result in view)

Programs `s98/after98.py`, `after98b.py`, `after98c.py`, `after98d.py`; outputs beside them.

### (a) Is the slope one thing? In kind yes, in size no

| by | slope (range) |
|---|---|
| cloud coming; cloud going | +0.227 (+0.182 to +0.276); +0.257 (+0.200 to +0.319) |
| later evening's cover; earlier evening's | +0.251; -0.234 |
| dark meters of level 20.5 to 21.2; 21.2 or darker | +0.238; +0.260 |
| middling meters; bright meters | +0.351 (+0.282 to +0.429); +0.338 (+0.246 to +0.439) |
| **west of 4 W; 4 W and east** | **+0.147 (+0.115 to +0.181); +0.314 (+0.271 to +0.360)** |
| 36 to 40 N; 40 to 44 N; 44 N and beyond | +0.234; +0.219; +0.355 (+0.278 to +0.437) |
| spring 2023; spring 2024 | +0.287 (+0.222 to +0.371); +0.230 (+0.183 to +0.282) |
| **autumn 2024; January 2026** | **+0.159 (+0.102 to +0.215); +0.375 (+0.262 to +0.465)** |
| November 2025 | +0.252 (+0.144 to +0.362) |

- It is the same either way the cloud moves and straight in the cover, and the darkest meters have it as much
  as the rest. Lit places have more of it, in magnitudes too.
- **Cover or the hour?** Within one night, a meter's step after midnight UTC less its step before goes with the
  same difference in its cloud at +0.201 (1,638 meter-pairs). So the brightness follows the model's cover
  through the night nearly as it does from night to night. My point about 7 May was one evening.

### (b) The meters' own infrared does see the model's cloud, in part

Meter-pair by meter-pair the infrared step goes with DHC at +0.34: 4.2 degrees warmer for a change from none to
full cover, against a scatter of 5.4. STEP goes with the infrared step at +0.47 and with DHC at +0.41. Together:
STEP = +0.169 x DHC + 0.018 x the infrared step, so each carries something the other does not. The "clear" rule
passes cloud that the same sensor reads as a few degrees warmer. But not always: on 7 May the infrared moved
+0.6 degrees under 0.61 of cover, and on October's storm night -0.2 under a rise of 0.24.

### (c) October 2024 at its first hour

Meters of level 19 or darker, 23.5 to 0.5 h UTC, 10 meters: high cloud over them in that hour 0.05 on the
evening before and 0.30 on the night. The hour's step goes from +0.162 to +0.065.

| ranked against | as it is | adjusted |
|---|---|---|
| ordinary pairs in the same clock hour | 3 of 101 above; 0 of 40 in its own months | 20 of 101; 7 of 40 |
| ordinary pairs' own first hours | 13 of 153; 1 of 53 | 34 of 153; 11 of 53 |

So what the page kept of October, its first hour, mostly goes too. The six dark meters among the ten keep theirs
(+0.278 to +0.248), which is too few for a yardstick.

### (d) January 2026 and March 2023

- **January, against the evening before:** +0.110 either way; to hold it needed +0.268 (its own month's largest
  adjusted pair, 8 January; among all the pairs +0.129). Before the adjustment those bars were +0.449 and +0.150.
  A made-up light on the night would now be told at 0.35 of a dark sky (yesterday 0.7); by all the pairs alone,
  at 0.05.
- **January, against the evening two before** (17 January), with cloud allowed for: **+0.224** (13 meters; cloud
  0.48 to 0.14), **above every one of 110 ordinary pairs two nights apart reckoned the same way** (largest
  +0.179). Unadjusted it was +0.199 with 5 of 110 above. The meters' own infrared agrees that the 17th was the
  cloudier (5.5 degrees warmer). Three cautions: this baseline was not sealed; by the same reckoning the quiet
  evening of the 18th is itself +0.128 above the 17th; and January's own months give only four such pairs.
- **March 2023: its bright evening before was under cloud.** 22 March against the 21st: +0.121, cloud 0.27 to
  0.65, adjusted +0.011. The storm night then reads +0.058 against the 22nd and +0.064 against the 21st:
  yesterday's puzzle of the two baselines is the cloud's doing. (Against the 20th it reads +0.227, cloud 0.79 to
  0.44; against the evening two before, 22 of 110 above.)

### (e) The largest ordinary steps, and what the adjustment makes worse

| evening | step | cloud | adjusted |
|---|---|---|---|
| 8 January 2026 | +0.449 | 0.00 to 0.73 | +0.268 |
| 6 April 2024 | +0.314 | 0.71 to 0.82 | +0.237 |
| 4 April 2024 | +0.204 | 0.63 to 0.84 | +0.129 |
| 26 October 2024 | +0.173 | 0.28 to 0.28 | +0.155 |
| 30 April 2024 | +0.166 | 0.12 to 0.33 | +0.163 |
| 9 January 2026 | -0.426 | 0.76 to 0.04 | -0.240 |

- 24 pairs move 0.05 or more toward nought and 17 away (28 November 2025: -0.076 to -0.196; 21 March 2023:
  -0.053 to +0.139; 18 January 2026: +0.005 to +0.128).
- **By load the spread goes:** January 0.231 to 0.142; spring 2024 0.090 to 0.068; spring 2023 0.082 to 0.073;
  November 2025 0.078 to 0.077; **autumn 2024 0.062 to 0.071, wider.** That autumn's own slope is 0.16, and the
  one slope over-corrects it.
- **Each load by its own slope:** the pooled spread goes to 0.072 (0.078 by the one slope). The storm nights:
  May +0.587, October **+0.071**, January +0.106, March +0.071, April -0.031. No verdict changes.

## 3. The five sentences

**M1 (moderate), sentence 1.** "Is what makes quiet evenings bright" is too much: the cloud takes a fifth off the
ordinary spread, not all of it, and the largest adjusted steps are still +0.27 and +0.24. And the slope is not
one size: 2(a). Put instead:

> High cloud thin enough to pass the meters' own infrared rule is one thing that makes quiet evenings bright.
> Over 132 ordinary pairs of evenings in ten months, a dark meter's change from one evening to the next goes
> with the change in a weather model's high cloud over it: about a quarter of a magnitude brighter for a change
> from none to full cover (0.24; 0.21 to 0.28). It is not one size everywhere: about 0.15 west of 4 W and 0.3
> east of it, 0.16 in the autumn of 2024 and 0.38 in January 2026. The meters' infrared does read such cloud as
> a few degrees warmer, and the rule passes it all the same.

**M2 (moderate), sentence 4.** October's figure hangs on the slope; January has a lead that should be said; and
March's evening before is explained: 2(d), 2(e). Put instead:

> With cloud allowed for, May 2024's storm night stands a little higher (+0.59, cloud having fallen). About half
> of October 2024's lean goes: high cloud rose that night from 0.17 to 0.40 of the sky, and the step falls from
> +0.10 to +0.04 by the one slope, or to +0.07 by that autumn's own smaller one. January 2026's stays where it
> was (+0.11, no change of cloud), with one ordinary pair in thirteen still above it. March 2023 reads +0.06
> (its bright evening before was under cloud), April 2023 nothing. None of the four passes.

**M3 (moderate), sentence 5.** Right by the sealed lines. January is the one the cloud does not explain; say so,
and mark it. Put instead:

> So a sharper yardstick did not bring the other storms out: of five great storm nights the meters show one.
> January 2026 is the nearest. After the scoring, and so not a test: against the evening two before, with cloud
> allowed for, it reads +0.22, above every one of 110 ordinary pairs two nights apart. That baseline was not
> sealed, and by the same reckoning the quiet evening before the storm is itself up by +0.13.

**Minor.**
- **m1, sentence 2.** Right. Add that it is not blind: "(an evening picked for its brightness, whose cloud I had
  seen)".
- **m2, sentence 3.** Right for the ten months together. Add: "in the autumn of 2024, whose own slope is
  smaller, it widens the scatter a little (0.062 to 0.071)".
- **m3.** If October's first hour is still on the page, it wants a dated note: 2(c).
- **m4.** My tally line (section 1).

## 4. What I did not check

- ERA5 against anything but your look's thirty box means; no network.
- Why the slope differs east and west, or by season. Lamps, cloud height, the model: nothing here can say.
- Yardsticks for six meters (October's dark meters in its first hour) or for January's four pairs two apart.

## 5. Closing

Written only under `~/night/check/` (this report and the folder `s98`). Nothing of yours changed: the 28
fingerprints match at the end as at the start, and your programs were not run. No network. Four processes at
most, at low priority. Nothing of mine is left running. No name, no place finer than a broad band and no header
line is in this report or in my outputs.
