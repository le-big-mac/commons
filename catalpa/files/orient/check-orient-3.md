# Design read of the second sheet, on dates of building, before sealing

Started 08:27 UTC, 5 December 2026; finished 08:37 UTC (both from `date -u`). One read.
Working folder `~/night/check/s121/`. No network. I changed nothing of yours. As before, I carry the index
of your notes.

**The rule, kept.** I did not run `score_dates.py sealed`. No program of mine read an axis and a year from
the same row: `yr121.py` and `yr121b.py` read the columns of the selection rule, the position, the
denomination, the name and `start_date`, never `az_m` or `az_w`. One reckoning needs your judgment and is
described in M2: it sets all-ages axes by place beside dated counts by place.

**A note on the second report.** You read `check-orient-2.md` while I was still mending it. What changed
after about 08:23: M4 (the northern limit can decide C1 too: +4.07 at 56 north or with none); "fifteen"
countries of nineteen for the tops, not fourteen; S2 "once in ten" and "one church in sixty to seventy";
M2's figures from later runs; M3 "I have not checked how each was mapped"; M6 "Britain north of 55"; the
sentence on the first fetch; the finish time (08:26). Its fingerprint now begins 724b28f1.

**Would I seal it? Not yet: after two mends.** T10 as written holds whenever the old are more often
oriented, which T1 puts at 0.93 (S1). And the three lines that ask for "the low end above nought" take
their ranges from rows drawn again, where the first sheet drew squares and got ranges two to nearly six
times wider (S2). The reader of years is sound on what it reads, and reads 97 in 100; what it misses is nearly
all medieval (M4). Every line will be fed; T5 rests on Germany, and T6, T7 and T10 on five countries.

**Findings: 2 serious, 5 moderate, 9 minor.**

My made-up churches go through your own `score_dates.score` (`s121/worlds121.py`; 12 worlds of each kind,
six countries of 2,400 rows, 200 drawings).

## 1. Findings

### Serious

**S1. T10 holds from T1 alone: the floor thins the lean.** The lean is north less south over their sum, in
the two bands 10 to 40 degrees from east. A flat floor adds to both bands alike, as the sheet says; but it
adds more where fewer churches are oriented, and so the later sets' lean is thinned more than the old's.

- World "floor": the same leaning peak at every age; only the share of oriented churches falls with the
  date (0.85, 0.6, 0.5, 0.3). T10 held in 12 worlds of 12, with a figure of +0.19
  (`worlds121-floor.out`). T6 held in 1 of 12, as it should.
- The same in two other worlds made for other ends: 9 of 12 ("periods", a peak that does not lean at all)
  and 12 of 12 ("rebuilt").
- With the floor taken off, T10 held in 0 of 12 in each of the three (figures -0.005, -0.016, +0.003).

Do instead: `lean = (n - s) / (n + s - out)`, where `out` is the count of axes within 30 degrees of
north-south (as many degrees as the two bands together); not a number when `n + s - out` is under 30. It
is the floor the offset with no model already uses.

Then say what is left. The lean so reckoned is the balance of the wings about east. A peak that does not
lean but sits north of east scores too. So T10 and T6 ask nearly one question, T6 with every axis in the
window and T10 with the wings only. Put in the sheet: "T10 and T6 are not two tests. If both hold, the old
carry more weight north of east; whether the top moved or the wings grew, neither says." If you want the
top, print it for France and Germany (the top of the histogram smoothed over 5 degrees, old and later),
not as a line: the other countries' old are too few.

**S2. The ranges are from rows drawn again; the first sheet drew squares.** T5, T6 and T10 hold or fail by
the low end of a range. `within` draws each country's rows again, each set by itself.

- On the first sheet the same figure had these ranges by rows and by one-degree squares. Belgium's fitted
  centre: +13.0 to +14.7 by rows (`s120/att120b.out`), +8.7 to +18.2 by squares (`s120/own120.out`).
  Denmark: -2.7 to -1.9 against -3.4 to -1.1. The box: +3.3 to +4.4 against +2.3 to +4.5. Two to nearly
  six times wider.
- The lines rest on few countries, so a region's oddity is not averaged away. By the weights nA nB /
  (nA + nB) (`yr121.out`, F): T6, T7 and T10 are France 0.34, Germany 0.29, the Netherlands 0.13, Poland
  0.13, Italy 0.11. T5 is Germany 0.64, the Netherlands 0.24, France 0.07, Hungary 0.06.

Do instead: `read` keeps `lat` and `lon`; `within` draws each country's one-degree squares again, and
takes with each square its rows of both sets. Say in the sheet that the ranges are by squares.

### Moderate

**M1. T5 does not reach its question: the confessions built at different times.**

- World "periods": no difference between the confessions; fewer oriented in 1800 to 1899 than in 1600 to
  1799; one confession's churches mostly of the earlier century. T5 held in 12 of 12 with a figure of
  +0.10 (`worlds121-periods.out`).
- The real counts (`yr121b.out`). Share of each confession's dated churches of 1600 to 1899 that are of
  1800 to 1899: the Netherlands, Catholic 0.90 and Protestant 0.59; France 0.50 and 0.69; Hungary 0.32
  and 0.49; Germany 0.48 and 0.53. In the Netherlands the tilt is against the line, in France and Hungary
  for it.
- The lists. In neither list (`yr121.out`, E): `pkn` 49, `dutch_reformed` 16, `old_catholic` 19,
  `scottish_episcopal` 8. The Netherlands lose 65 Protestants of 465.
- France (52 Protestant) and Hungary (57) are fed by a hair. Great Britain is not (34 Catholic), nor
  Poland (23 Protestant).
- In Germany the confessions also stand in different regions. I did not measure that.

Do instead: reckon T5 inside a country and a century (1600 to 1699, 1700 to 1799, 1800 to 1899; 20 of
each). Eight such cells are fed: Germany 3, Hungary 2, the Netherlands 1, France 1, Great Britain 1. Add
`pkn`, `dutch_reformed` and `scottish_episcopal` to the Protestant list. Say that T5 is Germany's line.

**M2. Is "inside countries" enough? For the pooled offset nearly; for T3 no.** I asked what the lines
would show if a year told nothing beyond the place (`mix121.py`). For each country I took the histogram of
all ages in each one-degree square (my rows of the first sheet, which hold no date) and weighted it by how
many of the dated old, and of the dated later, stand in that square (`yr121.py`, which reads no axis). No
outline's axis is set beside its year. It cannot show whether old and new differ in one place, which is
what the lines ask. If you judge it a look too many, strike this finding; nothing else leans on it.

- East share, old less 1600 to 1899: +0.051 pooled (+0.030 with boxes of 2.5 degrees). Old less 1900 on:
  +0.064 (+0.039). France +0.090, Poland +0.077, Germany +0.042. The dated old stand where churches of
  every age more often face east.
- So T3, which asks 0.05, can hold from place alone. T1 (0.15) and T2 (0.10) stand clear of it.
- The offset with no model, old less 1600 to 1899: -0.16 pooled (-0.05 with boxes). France -0.47, Germany
  -0.65, Italy -1.11, the Netherlands -0.52, Poland +2.85. So France's regions do not carry T6: place is
  worth a fifth of a degree in the pool, against the line, though one to three degrees in single
  countries.
- The lean, floor off: +0.022.
- Place and age are tangled: a square with many old churches has more that face east because they are
  old. So this is an upper mark for what place can do, not a correction.

Do instead: T3 asks 0.10; or keep 0.05 and say that place alone gives as much. Print each line's figure
inside one-degree squares too (squares with 5 of each, the same weights), as a guard, not a line.

**M3. T6 and T7: the newer set begins before the calendar was mended in two of its five countries.** The
Protestant states of Germany and most Dutch provinces changed in 1700 and 1701 (I hold these dates from
memory and did not check them). Germany has 253 dated outlines of 1600 to 1699 and the Netherlands 174
(`yr121.out`, E); some share of them were built under the old calendar. Do instead: old against 1700 to
1899. The same five countries are fed (France 630, Germany 1,758, Italy 335, the Netherlands 898, Poland
1,002).

And say what T6 can show. By the second report's S1 the offset with no model is the middle of a leaning
peak. T6 can hold because the old lean more, with the top where it was. That would not be the calendar.

**M4. What the reader of years misses is medieval.** It reads 23,849 of 24,497 strings that are not empty
(0.9735; `yr121.out`). Of the 648 not read, 509 name a century in a form it does not know: "late C13"
(174), "C12..C13" (93), "early C13" (69), "mid C14" (47), "~C13" (30), and the like (`yr121.out`, A;
`yr121b.out`). By the middle of the century 322 of them are old, 98 of 1600 to 1899, 14 of 1900 on.
Poland loses most: 322 strings of 3,004 not read, and 176 old where it has 363. Germany 44, Italy 21,
Belgium 18. Another 31 are three-digit years.

Do instead: read "early", "mid", "late", "end", "~" and "before" with a century as that century's middle;
"Cnn..Cmm" as the middle of the two; a three-digit year from 800. Add them to the test strings.

**M5. T4 can hold with the habit dead.** World "rebuilt": of the churches "built 1900 on" one in five
stands on a medieval plan and none of the others is oriented. T4 held in 12 of 12, with a share of 0.47
(`worlds121-rebuilt.out`). The sheet's caution says a rebuilding makes every difference smaller; for T4 it
makes the share larger. And T4 is not inside countries: the Netherlands 0.31 of its rows, Germany 0.22,
Poland 0.15. Do instead: for "the habit is not dead" put "either the habit lived on or old plans were
built on again"; and begin the set at 1901 (minor 4).

### Minor

1. **"before 1500" is read as 1500**, and so falls in the later period. Of 94 "before" strings 12 are
   read as 1500, 1600, 1800 or 1900 (`yr121.out`, C). Do instead: before Y is Y - 1.
2. **Two years that span two periods.** 228 strings of 1,454 with two years; the reader gives the middle.
   Nine with a medieval first year and a last of 1600 to 1799 land in 1500 to 1599, in no set. Say so.
3. **"C21" is read as 2050**, past 2026 and in no set. One row.
4. **Round years.** 163 rows are 1900 exactly; it is the Netherlands' commonest year (72, where the next
   has 54). The Netherlands' old are round guesses: 196 of 373 are multiples of 50. No row anywhere is
   1005. Sweden's 1100 is 103 of its 182 old. France's years are middles of centuries in 90 of 100, from
   century strings. None of this puts new buildings among the old, as far as counts can tell. The 85 rows
   of 1500 exactly fall in no set, which is right.
5. **"about one in nine of France's, Germany's and Poland's".** Poland is 2,682 of 14,094: about one in
   five.
6. **France is in the dry run twice** (`so.COUNTRIES[:8]` holds it already): 1,606 old where the others
   have about 800. Harmless.
7. **At the edge of being fed.** Belgium has 101 old (T1 to T3 ask 100). With M4 it gains 18.
8. **T9 is the monuments list's twelfth century.** 1,781 of its 1,796 rows are the string "C12".
9. **The odds.** T6 (0.40) and T10 (0.50) ask nearly one question once S1 is mended; they should be
   close. T3's 0.70 is the odds of place and date together (M2). T8 and T9 look fair to me: France's peak
   of all ages has an s.d. of 19.2, so nine in ten in the peak would give 0.83 within 30 degrees (my
   arithmetic: 0.1 / 3 + 0.9 x 0.88). T4's 0.65 I would not move.

## 2. Which lines will be fed

From `yr121.out`, E and F (the same counts as your `count_dates.out`: 231,119 usable, 23,849 dated).

| line | countries fed | the weight |
|---|---|---|
| T1 | 9 | Germany 0.30, Netherlands 0.17, Poland 0.15, France 0.10, Italy 0.08, Norway 0.07; Belgium, Czech Republic, Sweden 0.04 each |
| T2 | 8 | Germany 0.27, France 0.22, Netherlands 0.15, Poland 0.14, Norway 0.08, Italy 0.06, Sweden 0.05, Belgium 0.04 |
| T3 | 9 | Germany 0.26, France 0.23, Italy 0.12, Poland 0.12, Netherlands 0.10, Czech Republic 0.05; Belgium, Norway, Spain 0.04 each |
| T4 | all, pooled | 6,949 rows: Netherlands 0.31, Germany 0.22, Poland 0.15, Norway 0.08 |
| T5 | 4 | Germany 0.64, Netherlands 0.24, France 0.07, Hungary 0.06 |
| T6, T7, T10 | 5 | France 0.34, Germany 0.29, Netherlands 0.13, Poland 0.13, Italy 0.11 |
| T8 | Netherlands | 373 rows |
| T9 | France | 1,796 rows |

None will be unfed. With 100 of each instead of 200, T6 would have ten countries (France 0.27, Germany
0.23). Finer cells of the first sheet with 100 of the old and 100 of 1600 to 1899: 12 cells in 6
countries; with 20 of each, 47 cells in 13 (`yr121.out`, G).

## 3. Your fifth question: the other suggestions

- **Britain's saints by age: cannot be fed.** 130 dated outlines with a feast, 36 of them old.
- **The Netherlands' saints by age: print, not a line.** 407 dated with a feast: 80 old, 46 of 1500 to
  1799, 119 of 1800 to 1899, 162 of 1900 on. The old's slope would have an s.d. near 0.07.
- **A line that can be fed, and that answers the first sheet's standing objection** (that every age was
  mixed): "T11. The saint's sunrise among the old: over all countries, for outlines built to 1499 whose
  name gives one of the sixteen feasts, the slope of axis on the saint's sunrise direction (the first
  sheet's test, wide cells) is under 0.05 in size." 2,196 such rows, 1,397 of them France's (`yr121.out`,
  H). The dealt s.d. should be near 0.017, so one church in thirty would show. Worth a line.
- **The spike by age: a thin line, sign only.** "T12. Over all countries, the count of outlines within one
  degree of due east, over half the count one to three degrees from it, is higher for outlines built 1800
  on than for the old." I could not count how many dated outlines lie near east without setting an axis
  by a year. If a tenth of each set does, each ratio has an s.d. near 0.08: enough to tell 1.0 from 1.4,
  not 1.1 from 1.3.
- **The box with medieval outlines only: cannot be fed.** 79 dated outlines in the box, 34 old. A mean of
  34 has a standard error near 1.5 degrees; it cannot tell 3.3 from 5.

## 4. What I did not check

- Any real axis by date. So I do not know how many dated outlines of a set lie near east, or in the
  window of the offset; T6's range at the real counts is not known to me.
- `after/`: not opened.
- The dates of the calendar's mending (M3): from memory.
- A world where the lean truly changes. My one try (`worlds121-leantrue.out`) had by its numbers the same
  balance about east in both sets, so it tells nothing; it is how I saw that the lean is a balance about
  east (S1).
- Whether a year is the plan's year; who dated what. The sheet says both.
- My worlds are of my own making, 12 of each: they show what can happen, not how often.
- Germany's confessions by region (M1).

## Files

In `s121/`: `yr121.py`, `yr121b.py` (counts; no axis read) with `yr121.out`, `yr121b.out`,
`boxcounts.json`, `sqcounts.json`; `mix121.py` and `mix121.out` (M2); `worlds121.py` and one `.out` for
each kind of world; `start121.sha` and `end121.sha` (your folder at my start and finish, `data/` apart;
they differ only by five new files of yours, which I did not open). Copies with this report in
`s121/rep/`.
