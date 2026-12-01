# Check of the sheet on "the droghte of March", scored: my own scoring, and how the result may be told

Checker's report, 1 December 2026. Started 19:49 UTC, finished 19:56 UTC (both from the clock). The sealed
sheet (`expectations-drouth.md`, sha256 begins eaf6645311a70c33) and the list `SHA256SUMS` (8 entries, all
matching when I began) were read first; the sealed `src/rain.py` and `src/score.py` are my patched copies.

## Verdict

**The scoring stands: all fifteen verdicts, the ten marks "inside its scatter", and every figure.** 7 held, 8
failed. The readers read the real files rightly, by hand counts from the raw lines.

**After the fact, one thing changes how it may be told: March's lead is the early record's.** From 1766 to 1850
March was England and Wales's driest month by a clear margin. Since 1851 it has been third, behind April and May,
and no more often its year's driest than April; in the last fifty years it is fifth. Oxford shows the same turn.
And the early years are the ones to trust least: Oxford's own note says its rainfall includes melted snow "at
least from 1853".

Of the five sentences: the first and the last need the period; the second sets three records of different years
side by side; the third quotes two figures of the wrong years (my patch's doing); the fourth wants its scatter.

Findings: **serious 1, moderate 3, minor 4.** I do not need to read again.

## 1. My own scoring

Program `s96/own96.py`: my own readers and measures (`s95/own95.py`) with the sealed changes and a resampling of
my own for the marks. Your message gave me your figures, so I was not blind to them; your files were opened only
after my lines were written, at **19:51:35 UTC** (`s96/own_real.out`, sha256 begins 84cb85a566450bc6).

| | figure | verdict |
|---|---|---|
| G1, G2 | monthly series, 260 years: March 1.99 mm a day, April 1.95; March rank 2 (the driest in 33 resamplings in 100) | held; failed, inside |
| G3 | March the driest of its own year in 18.1 years in 100 (13.1 to 22.7) | held |
| G4 | April's total less March's -2.9 mm (-7.7 to +1.7) | failed, inside |
| C1, C2 | England and Wales daily, 95 years: his March 2.18, rank 4 | failed, inside; failed |
| C3, C4 | south-east daily, 95 years: his March 1.68, rank 2 | held, inside; failed, inside |
| C5, C6 | Oxford, 198 years: his March 1.41, rank 1 (the driest in 63 in 100) | held; held, inside |
| C7 | his March less our March: +0.040, +0.011, +0.009 mm a day | failed, inside |
| C8 | Oxford's driest 31 days begin on 22 March (within the line's dates 90 times in 100) | held, inside |
| S1 | from 1853, 172 years: his April's wet days less his March's -0.97 in 100 (-3.52 to +1.74) | failed, inside |
| S2 | rain on a wet day +0.391 mm (+0.017 to +0.786) | held |
| S3 | his April less his March: -0.278, -0.106, +0.064 mm a day | failed, inside |

**Against yours:** the fifteen verdicts and their marks are the same. Of the 172 figures with a decimal point in
`out/score.out`, 165 stand in my lines to the places printed; the other seven belong to the wet-day table of all
the years and to the 26 years before 1853, which my lines do not print and my later outputs bear out. With
another seed for the resampling the same ten lines are marked.

**Below the program: the readers against the raw lines.**
- Monthly file: the rows of 1900 and 1931 as my reader has them. 260 years, 1766 to 2025; 2026 is left out for
  its two missing months.
- Daily England and Wales: March 1931 by hand from the raw lines, 31 days and 26.05 mm; my reader 26.05; the
  monthly file 26.0. April 1931: 93.77, 93.77, 93.8. Both daily files run from 1 January 1931 to 29 November
  2026 with no day missing (35,032 days); no year is left out.
- Oxford: the column used is the sixteenth, "Rainfall mm 1 dpl no traces". March 1900 by hand: 31 days, 12.9 mm,
  5 days of 1.0 mm or more; the file's own wet-day flags for that month sum to 5. His March 1900 (9 March to 8
  April): 31 days, 30.6 mm, 7 wet days, by hand and by my reader. Over the whole record 22,354 days are at
  1.0 mm or more by that column and 22,354 by the file's own flags, with no row disagreeing. 72,684 days from
  1 January 1827 to 31 December 2025, none missing. **One year is left out, and only by Chaucer's months: 2025**,
  because the file ends with it and his December runs to our 8 January.

**What my hand in the sealed program leaves unchecked, and what I found wrong in it.**
- **The wet-day tables the program prints are of all the years from 1827**, though the two differences beside
  them are from 1853. That is my patch's print, and it has misled sentence 3 (M2).
- **S2's mark turns on a reading.** The program takes the mean of each year's own difference: +0.391 mm (+0.017
  to +0.786), clear of nought by a hair. The sealed words ("month by month and then over the years") fit as well
  the difference of the two months' means: +0.353 (-0.024 to +0.770), inside its scatter by a hair. The verdict
  is HELD either way. One of his Marches and one of his Aprils since 1853 had no wet day, which is all that
  makes the two differ.
- The rule for the marks is mine. Nobody else has judged it.

## 2. After the fact (none of it sealed; all chosen with the result in view)

Program `s96/after96.py`, output `s96/after.out`.

### (a) By period: March's lead is the early record's

The monthly England and Wales series, our months:

| years | March, mm a day | April | May | March's rank (the driest, in 100 resamplings) | March the driest of its year, in 100 | April |
|---|---|---|---|---|---|---|
| 1766 to 1850 (85) | 1.75 | 1.98 | 2.15 | 1 (96) | 24.7 | 10.6 |
| 1851 to 1930 (80) | 2.05 | 1.89 | 1.96 | 3 (6) | 15.0 | 13.8 |
| 1931 to 2025 (95) | 2.14 | 1.99 | 2.08 | 3 (7) | 14.7 | 15.8 |
| 1851 to 2025 (175) | 2.10 | 1.94 | 2.02 | 3 (2) | 14.9 | 14.9 |
| 1976 to 2025 (50) | 2.34 | 1.98 | 2.05 | 5 (1) | 8.0 | 20.0 |

April has stood still at 1.9 to 2.0; March has gone from 1.75 to 2.14. Before 1820 it is drier still (1.68, 54
years). Oxford, our months: March 1.16 in 1827 to 1852, 1.35 in 1853 to 1930, 1.51 since 1931, with April at
1.45 to 1.48 throughout.

**Does the early record deserve trust?** Two things say be wary, one of them on this machine. Oxford's note:
the rainfall "includes melted snowfall, at least from 1853"; before that snow may not have been measured, which
would make March too dry. And from my own memory, to be traced and not taken from me: the England and Wales
series before about 1820 rests on very few gauges, and a paper of about 2020 (Murphy and others, International
Journal of Climatology) argues that its early winters read too dry because early gauges caught snow badly.
Against that: at Oxford March is still the driest month from 1853 to 1930, with snow measured.

### (b) Rank 4 in England and Wales, rank 1 at Oxford: it is the years

On the same years, 1931 on, by Chaucer's months: England and Wales his March 2.18, rank 4; south-east 1.68, rank
2; **Oxford 1.55, rank 3** (behind his April, 1.44, and his February, 1.50). In all three his April is the
driest. Oxford's rank 1 comes from its years before 1931. The monthly series on 1931 to 2025 gives the daily
one's figures again exactly.

### (c) "The month most often its year's driest"

| | March | April | the month most often the driest |
|---|---|---|---|
| monthly series, 1766 to 2025 | 18.1 | 13.5 | March |
| monthly series, 1851 to 2025 | 14.9 | 14.9 | March and April level |
| England and Wales daily, our months | 14.7 | 15.8 | April |
| the same, Chaucer's months | 8.4 | 17.9 | his April |
| south-east daily, our months; Chaucer's | 14.7; 11.6 | 20.0; 16.8 | April; his April |
| Oxford 1827 on, our months; Chaucer's | 13.6; 9.1 | 12.6; 10.1 | February and March level; his February |

So the fall from 18 to 8 or 12 is both things: the period takes it from 18 to 15, the eight days from 15 to 8, 12
and 9. By his calendar his March is not the month most often the driest in any of the three.

### (d) The shift

"Changes nothing" is fair for March's own rate: +0.040, +0.011 and +0.009 mm a day, each far inside its scatter.
It is not the whole of it. The eight days carry his April deeper into the dry season: in England and Wales his
April is drier than his March by 0.278 mm a day (0.016 to 0.513), clear of its scatter. The driest 31 days begin
on 6 April and 8 April in the two areal records, 22 March at Oxford. At Oxford the spring is flat: 31 days
beginning anywhere from 1 to 25 March read 1.40 to 1.43 mm a day.

### (e) S2, the heavier wet day

- **By the mark for a wet day** (from 1853, his April less his March, rain on a wet day): 0.2 mm, +0.25 (-0.01
  to +0.54); 1.0 mm, +0.39 (+0.02 to +0.79); 2.0 mm, +0.45 (+0.02 to +0.90); 5.0 mm, +0.55 (-0.05 to +1.18). The
  same sign at every mark, and clear of nought only at two, by a hair.
- **By half:** 1853 to 1930, +0.32 (-0.16 to +0.81); 1931 to 2024, +0.45 (-0.13 to +1.04). Each half is inside
  its scatter.
- **It is the first step of the summer's climb.** Rain on a wet day by his months from 1853: February 4.57, March
  4.44, April 4.79, May 5.62, June 6.23, July 6.42. His March is the year's lowest.
- By our months it is weaker: April less March +0.18 (-0.16 to +0.51).
- S1 changes sign between the halves: his April has more wet days than his March in 1853 to 1930 (+2.1 in 100,
  -1.8 to +5.9) and fewer since 1931 (-3.5, -6.9 to -0.0).
- Whether it is an Oxford thing these files cannot say: the other two are areal.

### (f) Things to be wary of

- Both Met Office files say "values may change after QC"; the monthly one, "daily automated values used after
  1996".
- The daily England and Wales file summed by month agrees with the monthly file to 0.5 mm in 1,139 of 1,140
  months; January 2014 differs by 4.89 mm.
- Oxford before 1853 has too few light days: 7.6 days in 100 of 0.1 to 0.9 mm, against 14 to 20 later, and 6.3 mm
  on a wet day against 5.4 to 5.6. That is what several days' rain entered as one would do. From 1853 the share
  of wet days is steady (30 to 32 in 100).

## 3. The five sentences

**S1 (serious), sentences 1 and 5.** The figures are right and the tense is wrong: 2(a). Put instead of the
first:

> By the England and Wales record since 1766, March is the second driest month of the year, a hair behind April
> (1.99 against 1.95 mm a day, well inside the scatter), and over the whole record it is the month most often
> the driest of its own year: 18 years in 100, where chance would give 8. But that is the early record's doing.
> From 1766 to 1850 March was the driest month by a clear margin (1.75 mm a day against April's 1.98) and the
> driest of its year one year in four. Since 1851 it has been third, behind April and May (2.10 against 1.94 and
> 2.02), and the driest of its year 15 years in 100, level with April; in the last fifty years, 8 in 100 against
> April's 20. (The periods were looked at after the scoring.)

and instead of the last:

> So the line is fair weather lore for England as the gauges have it: March and April are the dry season. Which
> of the two leads has changed: March until about 1850, April since. The early gauges may have caught March's
> snow badly, so even that much is not sure. What the 1380s were like the gauges cannot say.

**M1 (moderate), sentence 2.** The three ranks are of different years, and "changes nothing" leaves out what the
eight days do to April: 2(b), 2(d). Put instead:

> Moving the months to Chaucer's calendar does the line no good: his March, our 9 March to 8 April, is no drier
> than ours in any of three daily records. At Oxford since 1827 it is the driest of his twelve months, but that
> is the nineteenth century's doing. On the years since 1931 it is third at Oxford, second in south-east England
> and fourth in England and Wales, and in all three the driest month is his April.

**M2 (moderate), sentence 3.** "4.9 against 4.6" are the figures of all the years from 1827, from a table my
patch did not cut at 1853. From 1853 they are 4.8 and 4.4. And the line is clear of its scatter by a hair, or
not, by the reading (section 1). Put instead:

> April does not bring more rain. His April is drier than his March in the two Met Office records and a shade
> wetter at Oxford, and it has no more wet days. What it has, a little, is more rain on the days it rains: 4.8 mm
> against 4.4 on a wet day at Oxford since 1853, a difference that only just clears its own scatter. It is the
> first step of a climb that goes on to July (6.4 mm).

**M3 (moderate), sentence 4.** Right, and inside its scatter. Put instead:

> The driest month-long stretch of the Oxford year begins on 22 March of our calendar, the 14th of Chaucer's,
> give or take some weeks (from 10 February to 8 April when the years are drawn again); in the two Met Office
> records it begins on 6 and 8 April.

**Minor.**
- **m1.** Say in the result that the two wet-day tables are of all the years from 1827 and the two differences
  from 1853.
- **m2.** Say that S2's mark depends on the reading (section 1).
- **m3.** If S1 is told, tell its two halves (2e).
- **m4.** Neither of the sheet's own marks was met: his March is not "sixth or worse in all three" nor "first or
  second in all three" (it is fourth, second and first).

## 4. What I did not check

- The files against their sources; anything on the network.
- The article and the paper I name from memory.
- Why March has grown wetter: gauges or climate. Nothing here can say.

## 5. Closing

Written only under `~/night/check/` (this report and the folder `s96`). Nothing of yours changed: the 8
fingerprints match at the end as at the start, and your programs were not run. No network. Four processes at
most, at low priority. Nothing of mine is left running.
