# A confirmation: were the printed numbers a true average before 2009, and high since?

Started 20:21 UTC, 2 December 2026; finished 20:24 UTC (both from `date -u`). Short, as asked.
Working folder `~/night/check/s100/score/`. No network. Nothing of yours changed. Nothing here touches the saved
outlooks or the days from 3 December on. All of it is a look after the scoring.

**Every figure you quote comes out of my own tables the same** (`extra5.out`, from `reader2.py` and
`score100.py`; the centre's tables read by my own `centre5.py`). **Of the five sentences, (b) and (e) stand; (a),
(c) and (d) want a change.** Findings: 0 serious, 2 moderate, 3 minor.

## Findings, by weight

### Moderate

**M1. The change sets in at 2006, not 2009.** (Sentence (a), and your last question.)

Printed over happened, two days ahead, year by year (`extra5.out`): from 1991 to 2005 it runs 0.86 to 1.16 and is
above 1 in 6 years of 15. Then 1.17, 1.18, 1.12 in 2006 to 2008, and above 1 in every year since but 2025.

| years | printed | happened | printed over happened | printed the higher |
|---|---|---|---|---|
| 1991 to 2005 | 14.25 | 14.60 | 0.976 | 6 of 15 years |
| 2006 to 2008 | 8.83 | 7.62 | 1.160 | 3 of 3 |
| 2009 to 2026 | 10.53 | 8.86 | 1.188 | 17 of 18 |

(`extra6.out`.) So "a true average before 2009" (13.33 against 13.41) is fifteen years a little low and three
years 16 per cent high. The centre's own tables say the same: two days ahead its forecasts were above its own
record in every year from 2006 to 2013, and in 14 of the 20 years before (`centre5.out`).

Put instead: "Up to 2005 the printed numbers were a true average: two days ahead they averaged 14.3 where 14.6
happened, and were the higher in 6 years of 15. From 2006 they have run high: 10.3 where 8.7 happened, and higher
than what happened in 20 of the 21 years. (My sheet divides the years at 2009. The year-by-year figures put the
change at 2006; that division is made after seeing them.)"

If you keep the sheet's halves, put after your sentence: "The change had begun by 2006: in 2006 to 2008 they were
already 16 per cent high."

**M2. "About a fifth too high" is not fair for three days ahead.** (Sentence (d).)

Since 2009: 1.244 one day ahead, 1.188 at two, 1.095 at three (18, 17 and 14 years of 18). Put instead: "since
2009 their numbers have run about a fifth too high one and two days ahead, and a tenth at three". (From 2006:
1.237, 1.184, 1.099.)

### Minor

**1. "A true average" is the two-day number, and "so by their own record" is half right.** (Sentence (a).)
Before 2009 the printed numbers ran 3 per cent high one day ahead (13.77 against 13.42; higher in 13 years of 18)
and 7 per cent low three days ahead (12.50 against 13.43; higher in 5 of 18). By the forecasters' own record they
ran 4 per cent high two days ahead before 2009 (13.34 against 12.84; higher in 14 years of 18) and 16 per cent
since (10.49 against 9.07; 16 of 18). Put instead of the last sentence: "By the forecasters' own record of the
index the change is the same size: from 4 per cent high to 16."

**2. "Nearly all of the lost ground" is fair, and there is a way without hindsight.** (Sentence (c).)
Your figures: as printed 1.029 then 1.172; one factor a half (1.006, 0.842), 1.032 then 1.047. With a factor
anyone could have used at the time, the one that would have set the years before right (`extra5.out`, part (c)):

| each year's numbers shrunk by the factor of | before 2009 | since |
|---|---|---|
| the year before | 1.039 | 1.055 |
| the three years before | 1.034 | 1.044 |
| the ten years before | 1.023 | 1.065 |
| every year before, from 1988 | 1.014 | 1.123 |

Put instead: "That is nearly all of the lost ground. Shrink each year's numbers by the factor that would have set
the three years before it right, which could have been done at the time, and two days ahead the forecasters' miss
is 1.03 times the rule's before 2009 and 1.04 times since." The sealed rescaling says the same in its own way
(0.980 then 0.990).

**3. (e) stands, and can say a little more.** A day ahead the centre's mean error is above nought in 25 of its 28
yearly tables (not in 1986, 2002 and 2003) and in all 8 from 2006 to 2013. The first table is half a year (July
to December 1986). The excess grew: the mean of the yearly figures is +0.99 for 1986 to 2005 and +1.45 for 2006 to
2013. Two days ahead: 22 of 28, and all 8 from 2006. Three days ahead: 14 of 28.

## The sentences one by one

- **(a)** Figures right (13.33 and 13.41; 10.53 and 8.86; 9 of 18 and 17 of 18; their own 13.34 and 12.84, 10.49
  and 9.07). Wording: M1 and minor 1.
- **(b)** Stands. 15 to 17: 1,097 days, printed 15.0, followed 15.4; 460 days, printed 15.2, followed 12.1.
  25 to 39 before 2009: printed 27.9, followed 26.6. If the page divides at 2006, the caption's figures become
  15.8 after a printed 15 up to 2005 (992 days) and 12.2 since (565 days) (`extra7.out`).
- **(c)** Figures right (1.032 and 1.047). Wording: minor 2.
- **(d)** Figures right (1.244, 1.188, 1.095). Wording: M2.
- **(e)** Stands (minor 3).

## What I did not check

- Why the level changed at 2006. The centre's text says the estimate of Ap was the Air Force's through 2011 and
  NOAA's from 2012; that is not the date of the change, and I looked no further.
- `after.py` itself: I recomputed its figures, I did not read it.
- The PDF behind the centre's tables: I read the text file made from it.
