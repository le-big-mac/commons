# The outlook sheet scored a second time, with a reader and a program of my own

Started 02:56 UTC, 3 December 2026; finished 03:03 UTC (both from `date -u`). One pass, as asked.
Working folder `~/night/check/s102/score/`. No network. Nothing of yours changed or run. Nothing here touches this
week's saved outlooks or the days from 3 December on.

My table of the outlooks (`table102.py`) comes from my own reading of the bulletins. My scoring program
(`own102.py`) was written from the sealed sheet and run at 02:57:47 UTC; I opened `out/score_outlook.out` after it,
at 02:58. I knew your verdicts and figures from your message. The sealed list checks clean (8 files,
`sha256sum -c ~/recur/SHA256SUMS-outlook`).

**Verdicts: all thirteen as you have them; 9 held, 7 undecided by their own ranges.** Run on your sealed table, my
program gives every printed digit of your thirteen lines (`own102_sealedtable.out`). Run on my own table, no
verdict changes and no figure moves by more than 0.002 (`own102.out`).

**The headline survives every way I tried to break it, with two changes of wording.** Findings: 0 serious, 4
moderate, 6 minor. Everything below section 1 is a look after the scoring.

Output files: `table102.out` (my table and the copies), `own102.out`, `own102_sealedtable.out` (the lines),
`extra102.out` (A: what carries it; B: richer rules; C: the dates; D: storm days; E: the ratio against the level),
`extra102b.out` (F: which number adds; G: by what was printed; H: storm ranges), `extra102c.out` (storm calls
against the chance of their year), `extra102d.out` (C3 and C11 to more places).

## Findings, by weight

### Moderate

**M1. "About a fiftieth" is right against the sealed rule; against a fairer rule it is about an eightieth. It does
not go away.** (Your question 2.)

On days 15 to 27, MO/Mo is 0.981 (0.974 to 0.987).

- **Not a few years.** Under 1 in 23 of the 26 years (over 1 in 2001, 2009 and 2021). With one year left out in
  turn, 0.980 to 0.983 (`extra102.out`, A).
- **Not one era.** Tables that begin on a Wednesday: 0.985 (0.978 to 0.992). On a Monday: 0.976 (0.967 to 0.987).
- **Not the storms.** Without the day-instances of Ap 30 or more: 0.978 (0.971 to 0.984).
- **Not the dates.** With the rule given one day more (the Tuesday, or the Monday): 0.981 (0.975 to 0.987)
  (`extra102.out`, C). And no table was revised later: all 219 bulletins that have more than one file have the
  same bytes in every copy (`table102.out`).
- **Not a better reading of the index, as far as I could make one** (`extra102.out`, B). Each rule below is made
  from the index's past alone and fitted exactly as Mo is, with and without the outlook's number:

| the rule the outlook's number is added to | what it adds, days 15 to 27 | that rule's miss over the sealed rule's |
|---|---|---|
| the sealed rule | 0.981 (0.974 to 0.987) | 1.000 |
| and three-day means at the last two turns | 0.983 (0.977 to 0.989) | 0.999 |
| and the same phase three and four turns back, and the mean of three turns | 0.982 (0.976 to 0.989) | 1.002 |
| and the 27-day means of one and two turns ago, and the year's level | 0.983 (0.977 to 0.989) | 1.010 |
| and the season | 0.980 (0.974 to 0.987) | 1.007 |
| and the days either side of the same phase, each by itself | 0.985 (0.980 to 0.991) | 0.995 |
| and squares and highest values (four bends) | 0.982 (0.977 to 0.988) | 0.999 |
| and five-day and seven-day means | 0.983 (0.977 to 0.989) | 1.002 |
| and the two days before the last known day, and the mean of the last seven | 0.981 (0.975 to 0.987) | 1.000 |
| and all of these together, 32 numbers (scored 2006 to 2025) | 0.984 (0.979 to 0.990) | 0.995 |
| and the forecast of the 32-number rule fitted on every day from 1970 | 0.987 (0.981 to 0.992) | 0.979 |

  The last row is the strongest rule I could build. It beats your sealed rule by 2.1 per cent on these days, which
  is as much as the outlook adds to the sealed rule; and the outlook's number still adds 1.3 per cent to it, with
  1 well outside the range.

Sentence I would put: "In the third and fourth weeks of the outlook the forecasters' number still adds a little to
a rule made from the index's own past: about a fiftieth to my rule (0.981; 0.975 to 0.988), about an eightieth to
the best such rule I could build afterwards (0.987; 0.981 to 0.992). It does so in 23 of the 26 years, in both
eras of the bulletin, and as much without the stormy days."

**M2. What it adds is about which days, and it is not new that week.** (`extra102b.out`, F and G.)

- The number printed for a day three or seven days off, in the same outlook, adds nothing (1.000 to 1.002). The
  outlook's average over its days 8 to 27 adds 0.4 per cent (0.996). So it is about which days, not the level.
- The number that the outlook of the week before had printed for the same day adds as much: 0.982 (0.975 to 0.988)
  where the sealed ratio on the same days is 0.979. This week's number adds 0.3 per cent to last week's (0.997;
  0.994 to 1.000).
- It comes when the outlook says quiet or disturbed, not in between: printed 5 or under (half the days) 0.972;
  6 to 8, 0.995; 9 to 12, 0.998; 13 to 19, 0.984; 20 or more, 0.950.
- By day of the outlook the ratio climbs from 0.924 to 0.987 over days 1 to 7 and then lies flat from day 8 to
  day 27 (0.971 to 0.988).

Sentence I would put: "What the number adds in the later weeks is about which days will be quiet and which
disturbed, not about the general level: the number printed for a day three days off adds nothing. And it is not
news: the number printed for the same day a week earlier adds as much. That is what one would see if the
forecasters know which of the Sun's streams will come round again; I could not get it from the index by any rule
I tried, and I cannot show it is that."

**M3. C10 and yesterday's page: the outlook's numbers follow the level half way and show no step at 2006; the
three-day numbers do show one.** (Your question 3; `extra102.out`, E.)

A straight line of ln(printed) on ln(happened), year by year, with a step at 2006:

| | slope | step at 2006 (range over years drawn again) | printed over happened, before and from 2006 |
|---|---|---|---|
| outlook, days 8 to 27 | 0.55 (0.32 to 0.73) | times 0.97 (0.83 to 1.09) | 0.77, 0.91 |
| three-day forecast, one day ahead | 0.81 (0.75 to 0.89) | times 1.12 (1.06 to 1.19) | 1.01, 1.24 |
| two days ahead | 0.75 (0.69 to 0.84) | times 1.07 (1.01 to 1.15) | 0.98, 1.18 |
| three days ahead | 0.66 (0.58 to 0.75) | times 1.02 (0.95 to 1.10) | 0.91, 1.10 |

So for the outlook the two periods lie on one line, and C10's +0.139 is the level: the Sun was quieter from 2006
and the numbers follow it only half way. For yesterday's three-day forecasts it is not all the level: one and two
days ahead there is a step at 2006 beyond it; three days ahead there is none.

Sentence for the new section: "The outlook's numbers for the second to fourth weeks follow the year's level about
half way: when a year's Ap is twice as high, the printed numbers are about one and a half times as high. So they
stand high in quiet years (1.42 times what happened in 2009) and low in active ones (0.53 in 2024). Once that is
allowed for there is no change at 2006."

Sentence for yesterday's page, as a dated note: "3 December. 'Since 2006 the printed numbers have run high' has two
parts. The Sun has been quieter since 2006, and the printed numbers follow a year's level only part of the way
(four fifths one day ahead, two thirds at three days), so they stand high in quiet years. Beyond that there is a
step at 2006: the numbers run higher by about a ninth one day ahead (1.12; 1.06 to 1.19) and a fourteenth at two
days (1.07; 1.01 to 1.15), and by nothing at three days (1.02; 0.95 to 1.10). The division at 2006 was chosen
after seeing the years."

**M4. "Five times better than chance" is the stormy years; against the chance of each call's own year it is
twice, and last turn's day does the same.** (Your question 4; `extra102.out`, D; `extra102c.out`.)

Days 8 to 27, my table. On yours the same count gives 75 of 329 for the outlook (2.1 times the chance of the
year) and 208 of 1,248 for last turn's day (1.9 times) (`extra102c_sealed.out`):

| | said 30 or more | of which came | share of the stormy days it had named | times the chance of all years (4.6 in 100) | times the chance of each call's own year |
|---|---|---|---|---|---|
| the outlook | 327 | 75 (22.9 in 100) | 6.1 in 100 | 5.0 | 2.1 (1.4 to 4.8) |
| last turn's day | 1,249 | 207 (16.6 in 100) | 16.8 in 100 | 3.6 | 1.9 (1.5 to 2.6) |

120 of the outlook's 327 calls were made in 2003, when 20 day-instances in 100 reached 30; 241 were made in four
years (2003, 2016, 2017, 2025). The difference between 22.9 and 16.6 in 100 is inside its range (-0.7 to +10.6).
Of the outlook's calls, 261 were on days when last turn's day had been 30 or more (61 came) and 66 on days when
it had not (14 came).

So the sentence you ask about is half right. "No better than last turn's day would": true, as far as the count
can tell. "Five times better than chance": true only against the chance of all years together.

Sentence I would put: "When the outlook printed 30 or more for a day two to four weeks ahead, the day reached 30
about one time in four (75 of 329). Most of those calls were made in stormy years, and against the chance of the
year they were made in they did twice as well as chance. Last turn's day, taken as a call, did the same (208 of
1,248, 1.9 times). The outlook is the choosier: it named 6 in 100 of the stormy days, last turn's day 17."

### Minor

**1. Which outlooks.** Mine: 1,467 used (748 begin on a Wednesday, 719 on a Monday). Yours: 1,464 (745 and 719).
1,461 are in both, with the same first day and the same 27 values. Yours has three that my reader misses (1469,
1563, 1611); mine has six that yours still misses (1259, 1368, 1377, 1433, 1468, 1655). It does not matter: the
largest move in any line is 0.002 (C1 0.929 against 0.927; C13 0.973 against 0.972; C11 75 of 1,235 against 75 of
1,237).

**2. C3 holds by two hundred-thousandths on your table** (0.97998; 0.97978 on mine). "Undecided" is the word, as
you have it.

**3. C11's failure hangs on 2003.** 75 of 1,237 is 6.1 in 100; without 2003 it is 43 of 1,036, 4.2 in 100; over
whole years drawn again the share runs 1.6 to 10.0. The sheet gave C11 no range; I would tell it as undecided.

**4. C7 held, and the mean-square figure beside it says otherwise.** M/C 0.961 (0.937 to 0.985), but M2/C2 by mean
square 1.001 (0.976 to 1.029): aimed at the average, the rule is no better than the year's mean on days 8 to 27.
The sheet promises to say so in the same sentence. The same for C8: O/M 1.029, by mean square 1.016 (0.983 to
1.046).

**5. The sealed rule is not the best the index allows.** The 32-number rule fitted on every day from 1970 misses
by about 2 per cent less on days 8 to 27 (M1's last row: 0.979 on days 15 to 27, 0.981 on days 8 to 14). Worth one sentence on the page, since the headline is
measured against "the rule".

**6. C2 by era.** On days 4 to 7 the adding is 0.981 (0.966 to 0.995) for tables that begin on a Wednesday and
0.957 (0.936 to 0.975) for Monday ones. The held-back Tuesday is not what makes C2 hold; the later era is the
stronger.

## 1. The thirteen lines

| line | on my table | on yours (sealed output) | verdict | how firm |
|---|---|---|---|---|
| C1 | MO/Mo 0.929 (0.911 to 0.949) | 0.927 (0.909 to 0.948) | held | Firm. Both eras (0.920, 0.936 in your output). |
| C2 | 0.969 (0.956 to 0.982) | 0.969 (0.956 to 0.981) | held, undecided | 0.98 lies at the edge of the range. Minor 6. |
| C3 | 0.980 (0.973 to 0.988) | 0.980 (0.973 to 0.988) | held, undecided | By a hair (minor 2). |
| C4 | 0.981 (0.974 to 0.987) | 0.981 (0.975 to 0.988) | failed, decided | Firm: 0.995 is outside the range; M1. |
| C5 | O/C 0.989 (0.957 to 1.024) | 0.989 (0.957 to 1.025) | held, undecided | 1 well inside the range. |
| C6 | O/C2 1.017 (0.973 to 1.056) | 1.017 (0.973 to 1.055) | failed, undecided | 1 well inside the range. |
| C7 | M/C 0.961 (0.937 to 0.986) | 0.961 (0.937 to 0.985) | held | By the average miss; not by mean square (minor 4). |
| C8 | O/M 1.029 (1.013 to 1.047) | 1.029 (1.014 to 1.048) | held | By the average miss; undecided by mean square. |
| C9 | OC/M 1.010 (0.997 to 1.025) | 1.011 (0.997 to 1.026) | failed, undecided | 1 just inside the range. |
| C10 | 0.767 then 0.905; +0.138 (+0.048 to +0.235) | 0.767 then 0.906; +0.139 (+0.050 to +0.235) | held, undecided | It is the level (M3). |
| C11 | 75 of 1,235 (6.1 in 100) | 75 of 1,237 (6.1 in 100) | failed | Hangs on 2003 (minor 3). |
| C12 | M3/M 0.999 (0.995 to 1.002) | 0.999 (0.995 to 1.002) | held, undecided | The wider rule is no better. |
| C13 | MO4/Mo4 0.973 (0.961 to 0.984) | 0.972 (0.960 to 0.984) | held, undecided | 0.98 inside the range; 0.982 and 0.983 beyond day 7. |

The void rule: 1,344 outlooks scored on my table (1,342 on yours), 26 years with 30 or more; not void.

## 2. Your reading of the sealed output

Right in every figure you quote. Three things a page could mislead by: "about a fiftieth" without saying against
which rule (M1); "five times chance" (M4); and C10 told as the forecasters running high since 2006, when for the
outlook it is the level (M3).

## What I did not check

- Whether some rule from the index alone, cleverer than mine, takes the adding away. I tried eight families of
  inputs, a rule of all 32 numbers, and that rule fitted on every day from 1970; none did.
- What the forecasters actually use for the later weeks. I have read nothing about it.
- The straight line in logarithms of M3 against other shapes of line.
- The six bulletins your reader still misses and the three mine misses: I did not look at why.
- `after_outlook.out`, which you made while I worked: I have not read it.
