# The dates sheet scored again, and the reading attacked

Started 08:43 UTC, 5 December 2026; finished 08:53 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s122/`. No network. I changed nothing of yours. As before, I carry the index
of your notes.

**The scoring stands: all eleven verdicts are mine too, and the figures agree to the second place.** The
reading mostly stands. Of the ten sentences two stand as they are (4 and 6), seven stand with a change,
and one falls (2). The two things that matter most:

- There is a step. Inside countries the 1500s are no lower than 1300 to 1499, and the 1600s are 0.10
  lower than the 1500s (S1).
- "Protestant more often east-facing" is each region's own confession. In Germany north of 51 north the
  Protestants are ahead by 0.13; south of it the Catholics are, by 0.04. In France the Catholics are
  ahead, in Britain the Anglicans (S2).

**Findings: 2 serious, 7 moderate, 6 minor.**

## 1. Part 1: my scoring beside yours

My program is `s122/own122.py` (output `own122.out`): my own tables of axes, the first sheet's rule on my
unrounded figures, my own reader of years written from the sheet's list of forms, my own east share,
offset, lean, differences inside countries, squares drawn again, and saint test. From your programs I took
the two lists of denominations, which the sheet says are "the list in `score_dates.py`"; the `start_date`
strings come from your tables, joined by id. It was written and run before I opened
`dates/score_dates.out`, `dates/reading-dates.md`, or the mended `score_dates.py` and `year.py`. The sealed
list checks: 21 files of 21; the sheet begins 69bb3c8b; the list is of 08:42:07 and the scoring ended at
08:42:38.

| line | mine | yours |
|---|---|---|
| T1 | HELD, +0.451 (+0.426 to +0.469); in squares +0.432 | HELD, +0.450 (+0.426 to +0.467); in squares +0.439 |
| T2 | HELD, +0.304 (+0.280 to +0.330); +0.300 | HELD, +0.303 (+0.280 to +0.326); +0.300 |
| T3 | HELD, +0.188 (+0.167 to +0.209); +0.157 | HELD, +0.187 (+0.166 to +0.208); +0.158 |
| T4 | HELD, 0.447 of 6,790 | HELD, 0.446 of 6,800 |
| T5 | FAILED, -0.055 (-0.112 to -0.000); 8 groups; -0.046 | FAILED, -0.055 (-0.106 to -0.006); 8 groups; -0.063 |
| T6 | FAILED, -0.17 (-2.87 to +1.75); 5 countries | FAILED, -0.15 (-3.00 to +1.87); 5 countries |
| T7 | FAILED, -0.17 | FAILED, -0.15 |
| T10 | FAILED, -0.056 (-0.213 to +0.072); 4 countries | FAILED, -0.055 (-0.227 to +0.081); 4 countries |
| T8 | HELD, 0.960 of 373 | HELD, 0.960 of 373 |
| T9 | HELD, 0.832 of 1,800 | HELD, 0.832 of 1,799 |
| T11 | HELD, -0.0043 (s.d. 0.0130; p 0.739); 2,300 rows | HELD, -0.0041 (s.d. 0.0125; p 0.756); 2,301 rows |

The countries inside each line agree to 0.005 of east share and 0.1 of a degree (`own122.out` beside
`score_dates.out`).

**The two readers of years, string by string** (`cmpyear122.out`; 24,470 strings on my usable outlines,
3,496 different ones). Both read 24,339 and give the same year for 24,287. The 52 that differ: 41 decades
(I took the middle, you the first year), 7 strings of three centuries, 4 others; 7 are more than ten years
apart. Mine alone reads 18 (a century written "C 12" with a space, 12 of them); yours alone reads 4;
neither reads 109. **25 rows change period**, 14 of them old by mine and not read by yours. No verdict
moves and no figure by more than the table shows.

**Where the sheet's words left a choice.** The thresholds on unrounded figures (230,769 usable against
your 231,119). A decade's middle. Three-digit years from 800 read. The lean not a number when the wings
hold fewer than 30 above the floor. In T5 a country's squares drawn once for all its centuries. For T6 and
T10 I reckoned no guard inside squares: five rows cannot carry an offset.

## 2. Findings

### Serious

**S1. Sentence 2 falls: there is a step, between the 1500s and the 1600s.** Each period less the one
before, inside countries with 50 rows of each, ranges by squares drawn again (`att122.out`, section 1-2):

| | difference | range | countries |
|---|---|---|---|
| 1300 to 1499 less to 1299 | -0.037 | -0.057 to -0.021 | 7 |
| 1500s less 1300 to 1499 | -0.012 | -0.037 to +0.012 | 5 |
| 1600s less 1500s | -0.100 | -0.136 to -0.058 | 6 |
| 1700s less 1600s | -0.040 | -0.076 to -0.006 | 8 |
| 1800s less 1700s | -0.119 | -0.149 to -0.090 | 10 |
| 1901 on less 1800s | -0.159 | -0.178 to -0.134 | 12 |

- The 1500s are not lower than the two centuries before, inside countries. The pooled fall there (0.853 to
  0.777) is the mix of countries: the 1500s have more of Italy (0.487) and Spain (0.561).
- The first clear drop is into the 1600s: France -0.15, the Netherlands -0.14, Poland -0.08, Italy -0.08,
  Germany -0.05.
- "Each period is lower than the one before" holds for the pooled figures only. Of 64 steps from one
  period to the next in single countries, 51 go down and 13 do not.
- A caution that cuts the other way: France's 1500s are the monuments list's "C16" and the Netherlands'
  include 37 outlines at 1500 exactly, a register's round year for the old.

Put instead: "Inside countries the fall comes by steps. From before 1300 to 1300-1499 it is small
(-0.04); into the 1500s there is none (-0.01; -0.04 to +0.01); into the 1600s the east share drops by
0.10 (-0.14 to -0.06), into the 1700s by 0.04, into the 1800s by 0.12, after 1900 by 0.16. So the first
clear drop comes with the churches built after the Reformation; these periods cannot say more about why."

**S2. Sentence 5: it is each region's own confession, not Protestants, that more often faces east.**
(`att122.out`, section 5.)

- Germany, built 1700 to 1899: Catholic 0.632 (736 outlines), Protestant 0.699 (911). North of 51 north:
  Catholic 0.622 (254), Protestant 0.752 (597), a difference of -0.130. South of it: Catholic 0.637
  (482), Protestant 0.599 (314), +0.038. Two thirds of the Protestant outlines stand north of 51 and two
  thirds of the Catholic south of it.
- By tag, Germany: `lutheran` 0.802 (329); `protestant` 0.640 (542); `roman_catholic` 0.647 (476);
  `catholic` 0.604 (260). The outlines tagged "protestant" are no different from the Catholic ones. The
  whole difference is the tag "lutheran".
- Inside single one-degree squares of Germany with 3 of each: -0.031 over 33 squares, less than half of
  the country's -0.067.
- Elsewhere the confession with more churches is ahead too. France, 1600 to 1899: `catholic` 0.561 (603), `protestant`
  0.318 (44). Britain: `anglican` 0.785 (144), `roman_catholic` 0.407 (27). The Netherlands: `protestant`
  0.775 (311), `roman_catholic` 0.590 (307).
- The range. Yours tops at -0.006; mine, with a country's squares drawn once for all its centuries, at
  -0.000. T5 without Germany: -0.032. No single group carries it: with one left out, -0.044 to -0.067.

Put instead, after the first sentence: "Inside a country and a century the Catholic east share is 0.055
lower (-0.11 to -0.00). But it is not the confessions. In Germany north of 51 north, where most of the
dated Protestant churches stand, they are ahead by 0.13; south of it, where most of the Catholic ones
stand, the Catholics are, by 0.04. Of the Protestant tags it is 'lutheran' that stands above the Catholic
ones (0.80 against 0.65); 'protestant' does not (0.64). In France the Catholics are ahead by 0.24, in
Britain the Anglicans by 0.38 (on 27 Catholic outlines). It looks as if whoever was the church of the
place faces east more often; I have not tested that as such."

### Moderate

**M1. Sentence 7: the 0.94 after 1900 is not a lean, and the rise before it is the mix of countries.**
(`att122.out`, section 6-7.)

- After 1900 the wings hold hardly more than the floor: 1,269 outlines 10 to 40 degrees north of east and
  1,002 south, where the floor alone gives 992 each. The lean is 277 less 10 over 277 plus 10. For the
  Netherlands it is 2.31 and for Germany 1.24, which no balance can be; for Poland, France and Italy it
  is not a number. What is true is plainer: after 1900 there are 277 outlines more on the north side than
  the floor gives, and none on the south.
- Inside countries, to 1899. Germany is flat: 0.53, 0.55, 0.47, 0.53 (to 1299, 1300 to 1499, the 1700s,
  the 1800s). France rises from 0.01 and 0.03 to 0.27 in the 1500s and 0.18 in the 1800s. The Netherlands
  rise: 0.52 (old), 0.56, 0.80 (1700 to 1899). Poland falls: 0.36, then 0.03 and 0.10.
- The pooled rise is mostly France. France, which hardly leans, is 2,850 of the 4,632 outlines built to
  1299 and 423 of the 4,847 of the 1800s.

Put instead of the last sentence: "Pooled over all countries the lean rises with the date (0.10 to 0.42
by the 1800s), but that is mostly France, which hardly leans and dates mostly its oldest. Inside Germany
the lean is the same at every age to 1899 (about 0.5); in France and the Netherlands it grows; in Poland
it shrinks. After 1900 too few outlines stand above the floor for a lean; there are 277 more on the north
side than the floor gives and none on the south."

**M2. Sentence 6 stands, and can say more.**

- Could the range have seen 4 degrees? Yes. Its half-width is about 2.4; a difference of 4 would have put
  the low end above +1.
- The countries are not scattered alike. Italy's +6.6 is noise: its outlines of 1700 to 1899 give -8.5
  with a range of -27.6 to +1.0. France, Germany and the Netherlands all have the later churches further
  north, by 1.2 to 2.4.
- The old less 1500 to 1699, inside the same five countries: -2.36 (-4.44 to -0.96). The later point
  further north, the opposite of what the calendar would give.
- **Among the old alone the first sheet's countries still differ.** Offset with no model, ranges by
  squares: Germany +4.9 (+3.6 to +6.1), the Netherlands +4.2 (+2.9 to +5.5), Poland +4.2 (+1.7 to +6.1);
  France +0.1 (-1.5 to +1.7), Norway -3.0 (-4.7 to -1.5). So the first sheet's differences between
  countries are not differences of age. And the calendar's equinox, near +6, is not far from Germany's
  old, and far from France's and Norway's.
- Your guard beside T6 (+0.64 over 181 squares) is another measure, the plain mean within 45 degrees of
  east, and has the other sign. The guard beside T10 is over 2 squares. Neither should be quoted.

Add to sentence 6: "Among the old alone Germany's, the Netherlands' and Poland's point 4 to 5 degrees
north of east, France's due east and Norway's 3 degrees south: the countries of the first sheet differ in
their medieval churches already."

**M3. Sentence 1: what fades is how many are oriented, not how well; and when differs by country.**
(`att122.out`, section 1-2.)

- The fitted peak's share by period: 0.92, 0.88, 0.78, 0.57, 0.58, 0.45, 0.17. Its s.d.: 17, 16, 17, 13,
  14, 14, 10. Fewer are oriented; those that are, are no less exact.
- It is not who dated what. The Netherlands, where a register dates everything: 0.993, 0.940, 0.960,
  0.822, 0.842, 0.575, 0.430. France, where the monuments list does: 0.845, 0.824, 0.828, 0.679, 0.538,
  0.482, 0.447.
- It is not towns. In open country alone the old stand +0.457, +0.263 and +0.149 above the three later
  sets; in towns alone +0.430, +0.346, +0.235. With large churches only: +0.440, +0.310, +0.188.
- The time differs. In the 1800s France is at 0.48 and Italy at 0.43; Germany 0.59, the Netherlands 0.58;
  Poland 0.70, Sweden 0.72, Norway 0.80.
- "Steadily" does not fit (S1).

Put instead of "East-facing fades steadily with the date of building": "East-facing fades with the date
of building, by steps, and earlier in France and Italy than in Poland and Scandinavia." And add: "Fewer
are oriented; those that are, are no less exact (the peak's s.d. is 17 degrees before 1500 and 10 to 14
after 1600)."

**M4. Sentence 3 stands, with these counts.** (`att122.out`, section 3.)

- Towns 0.404 (1,847 outlines), open country 0.482 (3,232), between 0.426.
- The Netherlands alone: 0.430 (0.401 to 0.477 with squares drawn again); towns 0.373, open country 0.475.
  Germany 0.461 (0.422 to 0.514). Poland 0.446 (0.408 to 0.485). Italy 0.341 and Hungary 0.340 are at the
  flat value.
- It does not go on falling inside the century: 0.500 (1901 to 1918), 0.429, 0.459, 0.385 (1966 to 1990),
  0.443 (1991 on).
- The fitted peak holds 0.17 of them. And there is a second, smaller peak at north-south: 388 and 400
  outlines in the two ten-degree bins there, against about 290 in the bins of the floor.

**M5. Sentence 9: together the two later sets are not under two scatters.** (`att122.out`, section 9.)
The Netherlands, 1800 on: slope +0.119 (s.d. dealt again 0.047; p 0.015) on 281 outlines; to 1799: +0.023
(p 0.45) on 126. Of the 281, 186 are tagged `roman_catholic`. And the old's +0.024 with a scatter of
0.034 does not shut out 0.08 either. Put instead: "The Netherlands' slope lies in its churches of 1800
on: +0.12 on 281 outlines (p 0.015), against +0.02 on the 126 before. It is the same outlines as the
first sheet's p of 0.007, so it is no new evidence; but it is not a medieval habit."

**M6. Sentence 8 stands for sunrise alone and for sunset alone.** (`att122.out`, section 8; 40 plantings
each.) One old church in thirty on its saint's sunrise gives a slope of +0.030 and passes two dealt s.d.
in 32 plantings of 40; one in fifty, in none; one in twenty, in all. One in thirty on the sunset: -0.038,
in 40 of 40. One in thirty each way: -0.004, in none: as on the first sheet, the test is blind to both at
once. France is 1,399 of the 2,300 rows; its slope is -0.013 (s.d. 0.017) and the others' +0.009 (0.017).
Add: "for sunrise or for sunset alone".

**M7. Sentence 10: the 1800s lack the spike, beyond their scatter.** (`att122.out`, section 10.) The old:
433 within a degree and 688 at one to three, ratio 1.26 (s.d. about 0.08). 1600 to 1799: 1.57 (0.13). The
1800s: 167 and 349, 0.96 (0.09). 1901 on: 1.34 (0.12). The 1800s stand 2.5 s.d. from the old and 3.9 from
1600 to 1799. The sentence's conclusion holds: the old have it. Add the scatters, and that the 1800s do
not have it.

### Minor

1. **T5's range tops at nought.** Yours -0.006, mine -0.000. "It went the other way" is at two scatters,
   not beyond.
2. **The offset with no model is unfit after 1900.** Germany +14.7 (+7.0 to +25.7), the Netherlands +11.1
   (+3.6 to +23.0), Poland -22.0 (-59.0 to -6.6); the tops are +4.2, +1.7 and -2.4. The "+8.67" in the
   first table of `score_dates.out` should not be read.
3. **Sentence 4, "where almost everything is dated"** is the Netherlands only. Among the old of other
   countries: Germany 0.965 and 0.910 (to 1299; 1300 to 1499), Poland 0.975 and 0.921, Norway 0.969,
   Sweden 0.970. France's 0.845 and 0.824 are low beside them, and Italy's 0.687 and 0.534 lower.
4. **The readers of years** differ on 52 strings and 25 rows change period (section 1).
5. **Rows.** Mine 24,357 dated of 230,769 usable; yours 24,370 of 231,119. The thresholds on rounded
   figures, as before.
6. **The header** is right: seven held, four failed, none unfed.

## 3. The ten sentences

| | verdict | by what count |
|---|---|---|
| 1 | stands with a change | by steps, not steadily; peak share 0.92 to 0.17 with the s.d. no larger (M3) |
| 2 | falls | 1500s less 1300-1499: -0.012 (-0.037 to +0.012); 1600s less 1500s: -0.100 (S1) |
| 3 | stands with a change | towns 0.404, open country 0.482; the Netherlands 0.430 (M4) |
| 4 | stands | 0.960 of 373; 0.832 of 1,800 (minor 3) |
| 5 | stands with a change | Germany north -0.130, south +0.038; "lutheran" 0.802 against "protestant" 0.640 (S2) |
| 6 | stands | -0.17 (-2.87 to +1.75); half-width 2.4 (M2) |
| 7 | stands with a change | after 1900: 277 above the floor north, 10 south; Germany flat at 0.5 (M1) |
| 8 | stands with a change | one in thirty: 32 plantings of 40; both ways at once: none (M6) |
| 9 | stands with a change | 1800 on together: +0.119, p 0.015, 281 outlines (M5) |
| 10 | stands with a change | the 1800s 0.96 (0.09) against the old 1.26 (0.08) (M7) |

## 4. What a reader should have that the ten sentences lack

- That what fades is the share of churches that are oriented at all.
- When each country falls: France and Italy first, Poland and Scandinavia last.
- That the medieval churches of the countries already differ in where they point (M2). This is the
  dates' answer to the first sheet's largest caution, and no sentence gives it.
- That "Catholic" and "Protestant" here mean today's tag, and that the difference follows who was at
  home (S2).
- After 1900: the second peak at north-south, and the east peak's share of 0.17.
- Your own last line (one dated outline in ten; a year may be a rebuilding's) belongs in the sentences.

## 5. What I did not check

- Why the first drop comes into the 1600s. The periods are a century wide and the 1500s are thin outside
  France.
- Whether the north side's excess in later churches is the compass. From memory the needle pointed west
  of north in western Europe from the seventeenth century to the twentieth, which would turn "east" north.
  But the tops are near east in every period and Poland's excess after 1900 is on the south, so I doubt
  it. A table of the needle's declination by place and year would settle it; I have none here.
- Norway's wooden churches: my tables hold no tag for the material.
- Whether a year is the plan's year. Nothing here can tell.
- "Towns" is my own rule, as in the second report.
- `after/`, `dates/first/` and the mended `dates/dry.out`: not opened.
- Everything in section 2 is looking after the scoring. None of it is sealed.

## Files

In `s122/`: `own122.py` and `own122.out` (my scoring; my reader of years is in it), `cmpyear122.py` and
`cmpyear122.out` (the two readers), `att122.py` and `att122.out` (the ten sentences); `start122.sha` and
`end122.sha` (your folder at my start and finish, `data/` apart; they differ only by files of yours: the
new `page/` and `ref/hinton/`, and a bytecode file in `dates/` written at 08:44:34 with your `page/src/`).
Copies with this report in `s122/rep/`.
`own122.npz` holds positions and the strings and is not copied there.
