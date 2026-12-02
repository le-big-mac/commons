# The recurrence sheet scored a second time, with a reader and a program of my own

Started 19:39 UTC, 2 December 2026; finished 19:49 UTC (both from `date -u`). One pass, as asked.
Working folder `~/night/check/s100/score/`. No network. Nothing of yours changed or run.

My reader (`reader2.py`) built its own table from the raw reports. My scoring program (`score100.py`) was written
from the sealed sheet's definitions and run at 19:41:41 to 19:41:44 UTC; I opened `out/score_recur.out` at
19:41:54, after it. I knew your verdicts and some of your figures from your message. The sealed list checks clean
(7 files, `sha256sum -c ~/recur/SHA256SUMS`).

**Verdicts: all thirteen as you have them, 9 of 13 held.** My figures equal the sealed output's to every printed
digit: the table, both ranges of every difference, the coefficients, the year-by-year list and the lines
(`score100.out` beside `out/score_recur.out`). My reader gives the same usable reports: 13,910, of them 12,970
issued 1991 to 2026 (`reader2.out`).

**Findings: 1 serious, 4 moderate, 8 minor.** None is about the scoring. All are about what a page may say.

Output files: `score100.out` (the lines), `extra100.out` (parts E1 to E7: late copies, the measure, storms, the
halves, the two records, single years and great storms), `extra2.out` (X1 to X5: what followed each printed
number), `extra3.out` (the squared error's firmness), `extra4.out` and `misprint.out` (two misprinted reports).
Everything but the lines is a look after the scoring.

## Findings, by weight

### Serious

**S1. "As printed the forecasters lose to a rule of four numbers" is true by the sealed measure and false by a
squared error, and the page must say why.**

By the sealed measure the result is firm (section 1). But your question 3a turns it:

| lead | mean absolute error: forecasters / rule as sealed | root mean square: forecasters / rule aimed at the mean / rule as sealed | mean square, forecasters less rule aimed at the mean (range over whole years) |
|---|---|---|---|
| 1 | 6.47 / 5.67 | 11.36 / 11.57 / 11.70 | -4.8 (-14.2 to +3.6): inside |
| 2 | 6.70 / 6.18 | 11.94 / 12.36 / 12.50 | -10.3 (-19.7 to -0.8) |
| 3 | 6.60 / 6.27 | 12.29 / 12.53 / 12.64 | -6.0 (-11.2 to -0.6) |

(`extra100.out`, E2(a). "Aimed at the mean": the same four inputs fitted by least squares in Ap itself, year by
year on earlier years.) Under a squared error the forecasters as printed are ahead at every lead, against either
rule; and the rule aimed at the mean loses to them under your own measure at leads 2 and 3 (7.19 and 7.34 against
6.70 and 6.60).

The reason is what the printed number is (`extra2.out`, X1; lead 2):

| they printed | days | average of what followed | middle of what followed |
|---|---|---|---|
| 5 | 3,228 | 5.3 | 4 |
| 8 | 2,168 | 7.6 | 6 |
| 9 to 11 | 2,100 | 10.2 | 8 |
| 12 to 14 | 1,407 | 11.5 | 9 |
| 15 to 17 | 1,557 | 14.5 | 11 |
| 20 to 24 | 824 | 18.4 | 15 |
| 30 to 39 | 388 | 26.2 | 20 |
| 40 to 59 | 149 | 34.5 | 25 |

Up to the low twenties, which is 92 in 100 of their numbers, the printed number is within one or two of the
average of what followed, and the middle of what followed is about three quarters of it. Above 30 it runs high.
Their number is an average. The rule's is nearer the middle (its mean is 8.7 where the days averaged 11.1 and their
middle was 7). A mean absolute error rewards the middle; a squared error rewards the average. Your sheet's caution
said this could happen. It happened, and it is most of the result.

The squared error has its own weakness, and the page should give it the same care: its verdict is carried by the
great storms. No single year turns it, but without the 44 days of Ap 100 or more the rule aimed at the mean is
ahead at leads 1 and 2 (9.59 against 10.00; 10.12 against 10.27) and the forecasters at lead 3 only (10.11 against
10.22) (`extra3.out`).

Sentences I would put: "Scored as I sealed it, by the size of the miss on an average day, the forecasters' printed
numbers miss by more than my rule's at every lead: 6.5 against 5.7 a day ahead, 6.7 against 6.2 at two days, 6.6
against 6.3 at three. Scored by the square of the miss, with my rule refitted to aim at the average, it is the
other way at every lead (11.4 against 11.6, 11.9 against 12.4, 12.3 against 12.5), and that rests on a few dozen
great storms. Both are true, because the two numbers are different things. When the forecasters printed 10 for
the day after tomorrow, the days that followed averaged 10 and their middle value was 8. Their number is an
average. My rule's is nearer the middle, and the measure I sealed rewards the middle."

### Moderate

**M1. "The rule wins on ordinary days by never calling a storm" is a little under half of it.**

Your storm counts are right (section 3b). At lead 2 the whole difference, forecasters less rule, is +0.524, and it
splits by the kind of day into parts that add up (`extra100.out`, E3):

- the 784 days of Ap 30 or more: -0.504 (their miss 28.4, the rule's 36.7);
- the 390 days for which they printed 30 or more and it did not come: +0.462;
- the 3,767 other days of Ap under 5: +0.389;
- the 8,027 other days of Ap 5 to 29: +0.177.

So on the days that did not reach 30 the rule gains 1.03, of which the storms called and not come are 0.46. The
rest is level: the rule's number is lower on every ordinary day. At leads 1 and 3 the split is alike.

Sentence I would put: "The forecasters are far closer on the 784 days that reached 30 (a miss of 28 against the
rule's 37), and that wins them back half of what they lose on all the other days. Of what they lose there, a
little under half is storms called that did not come (390 called and not come, 197 called and come); the rest is
that their number stands higher than the rule's on quiet and ordinary days."

**M2. A8: the reading is right, the cause is not a floor of 5.**

Right: as printed 1.029 then 1.172 (+0.143, +0.084 to +0.207, decided); rescaled 0.980 then 0.990 (+0.011, -0.023
to +0.046). No year left out turns it (+0.132 to +0.155).

The cause (`extra2.out`, X3 and X4; `extra100.out`, E4):

- When they printed 5 or under in 2009 to 2026 (35 days in 100), what followed averaged 5.1, middle 4. As an
  average the 5 is right. They printed under 5 on 0.2 days in 100, so 5 is the lowest value in practice, but it is
  not where the loss is.
- The loss per day went from +0.216 to +0.829. Of that change, +0.35 is the quiet days (Ap under 5: 22 days in
  100 before 2009, 37 since; on them a number that is an average stands high: mean printed 7.5 where 2.9
  happened), and +0.28 is the storm days (fewer of them since 2009, so less won back: -0.644 then -0.365). The
  days between did not change (+0.585, +0.565).
- Their own miss on quiet days fell (5.86 to 4.61). The rule's fell more (4.60 to 2.89).
- What their number adds to the rule grew: MF/M went from 0.971 to 0.956 at lead 1, 0.955 to 0.934 at lead 2,
  0.961 to 0.939 at lead 3, each change outside its range over whole years.
- It is not only the quiet years: 2024, a year of great storms, has F/M 1.286.

Sentence I would put: "As printed the forecasters lost ground on the rule (their miss was 1.03 times the rule's
before 2009 and 1.17 times since). Rescaled they neither gained nor lost. And what their number adds to the rule
grew: with it the rule's miss falls by 4.5 per cent before 2009 and 6.6 per cent since. The loss as printed has
two parts of like size: more quiet days since 2009, on which a number that is an average stands high, and fewer
storm days, on which they gain. It is not a floor: when they printed 5, the days that followed averaged 5.1."

**M3. The page should tell it by lead: the rule is ahead one day out, and not beyond.**

- One day ahead the rule is ahead by every measure but the squared error: mean absolute error (above); rms in
  ln(1+Ap) 0.598 against 0.669; rank correlation 0.615 against 0.591 (difference -0.023, -0.041 to -0.005 over
  whole years); and even rescaled (FC less M +0.112, outside both ranges).
- Two and three days ahead the forecasters order the days better. Pooled rank correlation 0.541 against 0.514 and
  0.514 against 0.492 (the sealed output prints these). Inside single years theirs is the higher in 32 years of 36
  at each of leads 2 and 3 (17 of 36 at lead 1) (`extra100.out`, E2(c)). Rescaled, their number is level with the
  rule's (M4).

Sentence I would put: "One day ahead the rule does better however I measure it, except by the squared miss. Two
and three days ahead the forecasters put the days of a year in better order than the rule in 32 years of 36, and
once their number is rescaled it is level with the rule's."

**M4. A2d is "held, undecided" by a hair, and "level" is the word.**

FC less M at lead 2 is -0.100. The 54-day range leaves nought outside (-0.182 to -0.018). The whole-years range
holds it by two hundred-thousandths (-0.20781 to +0.00002; `extra100.out`, E7). Three things say undecided is
right: without the days of Ap 30 or more the sign turns (+0.018; E6); on the forecasters' own index, with the rule
made from their own numbers, it is -0.002 (E5); and in years it is 21 against 15.

Sentence I would put: "Rescaled, the forecasters' number and the rule are level at two days (6.08 against 6.18,
inside its scatter) and at three (6.20 against 6.27); at one day the rule stays ahead (5.67 against 5.78)."

### Minor

**1. "A rule of four numbers."** One of the four is the forecasters' own estimate of the day's Ap, printed in the
same report, and it carries the largest weight a day ahead (+0.545). Put: "a rule of four numbers, one of them the
forecasters' own estimate for the day of issue".

**2. "The forecasters."** What is scored is one printed number from a short list, made for a use nobody told me.
Put "the forecasters' printed number" where the page says who lost, and keep "the forecasters" for A3, which is
about what they know: with their number the rule's miss falls by 3.5, 5.3 and 4.8 per cent, in 35, 35 and 36 years
of 36, in both halves, and as much without the storm days (0.944 to 0.967; E6).

**3. The two records of what happened** (your question 3d; E5). Over 13,882 days GFZ's Ap and their own next-day Ap
have the same mean (11.45, 11.41) and differ by 2.05 on an average day (rank correlation 0.946; the same number on
22 days in 100). Before 1997 they differed by 3.47 and theirs ran lower on days of 30 or more (41.7 against 50.4);
since 2009 by 1.36. No line changes on their own index with the rule made from their own numbers: F less rule
+0.923, +0.657, +0.448 (your output's Mown lines say the same); A1 holds; MF/M 0.962, 0.944, 0.949; A8 1.070 then
1.180; A9 11.97 against 10.99. Only A2d moves, to a dead heat (M4). Sentence: "The two records of what happened
differ by 2 on an average day, a third of either forecast's miss; scored against the forecasters' own record no
verdict changes."

**4. Late and corrected copies** (question 2; E1). Among the usable reports 55 are stamped more than two hours
late and 82 are corrected copies, 124 in all, 116 of them issued 1991 on. Left out of the fitting and the scoring
alike, nothing moves: F less M +0.819, +0.522, +0.336 (with them +0.808, +0.524, +0.330); FC less M +0.119,
-0.099, -0.072; MF/M 0.966, 0.947, 0.953; A8 1.029 then 1.170; A9 +0.79. A1's differences move by 0.03 (-0.417, -1.650, -2.329) and keep
their sign. Sentence: "Without the 124 reports issued late or corrected, no verdict changes and the main
comparison moves by 0.01 at most."

**5. A9 by lead.** They average higher than what happened at lead 1 (12.39 against 11.13) and lead 2 (11.92), and
not at lead 3 (11.09). Against their own Ap at lead 2 also higher (11.92 against 10.96). Put: "one and two days
ahead" in the sentence.

**6. The storm counts, said fairly.** "More called and not come than called" is true (390 and 197 at lead 2) but
a threshold makes it sound worse than it is: the 587 days for which they printed 30 or more averaged 29.9. Put:
"Of the 587 days for which they printed 30 or more two days ahead, 197 reached 30; the 587 averaged 30."

**7. Two reports are misprinted, and are scored as printed.** On 10 and 12 November 2016 the three Ap forecasts
(80, 80, 80 and 82, 80, 78) repeat the 10.7 cm flux forecast of the same report, while the report's words forecast
quiet to active (`misprint.out`). They cost the forecasters 0.01 in each mean absolute error and 0.65 in each mean
square (`extra4.out`). One more looks like a slip (22 March 2021: 008/058). Say it in the fold.

**8. A6a is stronger than its sentence.** All ten of the years of highest recurrence are falling years, and the
guard shows the difference is at 27 days and not in slow change (lag 27 less its neighbours +0.351 in falling
years, +0.132 in the others).

## 1. The thirteen lines

| line | my figure | sealed | verdict | how firm |
|---|---|---|---|---|
| A1 | F less P -0.447, -1.676, -2.361 | the same | held | Outside both ranges at every lead; F the smaller in 26, 35, 36 years of 36; no year or storm days turn it. |
| A2a | F less M +0.808 (6.47 / 5.67) | the same | failed | Firm by this measure: outside both ranges; F the smaller in 2 years of 36 (1994, 2003); one year left out +0.761 to +0.845. Turned by the measure (S1). |
| A2b | +0.524 (6.70 / 6.18) | the same | failed | As A2a: 5 years of 36; +0.479 to +0.565. |
| A2c | +0.330 (6.60 / 6.27) | the same | failed | As A2a: 9 years of 36; +0.307 to +0.358. |
| A2d | FC less M -0.100 | the same | held, inside its scatter | By a hair (M4). |
| A3 | MF/M 0.965, 0.947, 0.952 | the same | held | Firm: 0.958 to 0.971 over whole years; one year left out 0.964 to 0.967. By the sheet's rule it is tomorrow they know, not only today (leads 2 and 3 are not above 0.99). |
| A4 | +0.133 to +0.202, a rise of 0.069 | the same | held | Firm: +0.052 to +0.084 over whole years; 0.03 asked. |
| A5 | R beat C in 4 of 36 (1994, 1995, 2007, 2008) | 4 of 36 | held | Firm: 12 allowed; the next nearest year (2006) misses by 0.10. |
| A6a | 2008, 1994, 2007 (+0.662, +0.567, +0.562) | the same | held | Firm: the fourth is 1995 at +0.434, also a falling year. |
| A6b | +0.371 against +0.157 | the same | held | Firm: +0.214 where 0.08 was asked; no shift of the list comes as far (they run -0.160 to +0.156). |
| A7 | 2026: +0.399 | +0.399 | held, undecided | Within 0.16 of 0.30, so undecided by the sheet's rule. |
| A8 | 1.029 then 1.172 | the same | failed, decided | Firm: +0.143 (+0.084 to +0.207); one year left out +0.132 to +0.155. |
| A9 | 11.92 against 11.13 | the same | held | Outside its range (+0.31 to +1.23); one year left out +0.73 to +0.91. True at leads 1 and 2 only (minor 5). |

The void rule: 12,970 usable reports issued 1991 to 2026 and 36 years with 100 or more; not void.

## 2. With and without the late and corrected reports

Minor 4. Nothing moves.

## 3. The free choices

a. The measure: S1 and M3. In one line each: by the squared error the forecasters as printed are ahead at every
lead (inside its scatter at lead 1, outside at 2 and 3, carried by the great storms); by the rms in ln(1+Ap) the
rule is ahead at every lead (0.598, 0.652, 0.662 against 0.669, 0.689, 0.690, each outside its range); by rank
correlation the rule is ahead at lead 1 and the forecasters at leads 2 and 3 (pooled over all years the lead-3
difference is inside its range; year by year it is 32 of 36).

b. The storms table is right as you read it. With a threshold of 50 (`extra100.out`, E3):

| | days | forecasters: called, missed, called and not come | rule: called, missed, called and not come | miss on those days: forecasters / rule | on the others |
|---|---|---|---|---|---|
| 30, lead 1 | 782 | 258, 524, 411 | 58, 724, 32 | 26.1 / 33.1 | 5.21 / 3.91 |
| 30, lead 2 | 784 | 197, 587, 390 | 1, 783, 1 | 28.4 / 36.7 | 5.31 / 4.21 |
| 30, lead 3 | 782 | 120, 662, 283 | 0, 782, 1 | 31.2 / 37.3 | 5.02 / 4.28 |
| 50, lead 1 | 239 | 47, 192, 84 | 2, 237, 1 | 47.1 / 60.1 | 5.71 / 4.64 |
| 50, lead 2 | 240 | 32, 208, 71 | 0, 240, 0 | 51.7 / 65.0 | 5.85 / 5.07 |
| 50, lead 3 | 240 | 6, 234, 31 | 0, 240, 0 | 58.7 / 65.9 | 5.62 / 5.15 |

Whether the summary is fair: M1. For the sheet's promise of a look at the great storms one by one, the ten highest
days (`extra2.out`, X5): one day ahead the forecasters printed 30 or more for all ten (30 to 100) and the rule 12
to 46; two days ahead they printed 30 or more for five of the ten (the rule 7 to 22); three days ahead for two.

c. A8: M2.

d. The two records: minor 3.

e. A year or a handful of storms: no main line turns with any one year left out (E6, fourteen figures, each with
its least and most). Without the days of Ap 100 or more, 50 or more, or 30 or more, the lines as sealed keep their
verdicts except A2d's sign (M4). The squared error's verdict does turn without the 44 greatest days (S1).

## 4. Your reading of the sealed output

Right in every figure you quote. What a reader would be misled by is in S1, M1 to M4 and minors 1, 2, 5 and 6.

## What I did not check

- What the forecast is for, or how the centre itself scores it. I have read nothing about either, and the page's
  fairness leans on it: if the number is meant as an average, the calibration table is the centre's own measure
  passed.
- Whether other misprints stand in the reports than the two I found by one test (the flux numbers in the Ap
  places).
- The squared-error comparison beyond one way of refitting the rule (least squares in Ap, the same inputs).
- The files of GFZ and of the reports as fetched: no network.
- `live.py`, the weekly folders, and the second sheet.
- The compiled copies in `~/recur/src/__pycache__` (dated 19:36:36, 19:40:56 and 19:42:25) are not mine: I imported
  nothing from that folder and wrote no bytecode.
