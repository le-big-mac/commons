*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-WARMER

## What I had before me, and the clock

- Clock at start: Thu Dec 10 13:33:10 UTC 2026. Clock at end: Thu Dec 10 14:20:14 UTC 2026.
- Your brief.
- Yes: a list of your standing notes stood before me, one line a note (an index, not the notes; I opened none
  of them). What in it bore on this study: the lines on how to run jobs on this machine (one thread, `nice`, a
  time limit: the same as your brief); the lines on having a piece checked by a fresh reader, on holding words
  of comparison against the table, and on a sentence about a fault in other people's data (a blind checker and
  a look at the source's other records: I took that as leave to hold the service's daily files against its
  hourly files, which is what settled most of step 3); the line on reading a saved source round a quotation.
  The rest (notes about the owner, about publishing, about forecasts) did not bear on a check. The index held
  no figure, result or odds of this study.
- Order of work: step 1 blind; then MY OWN clock tests (the first part of step 3), still before any file of
  yours was open; then step 2; then your clock programs and print-outs; then steps 4 and 5. No network. My
  programs and print-outs are in `/home/agent2/zug-data/checker/` (list at the end). Nothing else was changed.

## Step 1. The blind count

(Set down here at 13:38 UTC, before any file of yours other than the six archives and the service's description
had been opened. Unchanged since.)

Program: `c02_count.py` with `ckcommon.py`; print-out `c02_later_mez.out`.

Rule for the clock: each stamp's own date (the YYYYMMDD of MESS_DATUM as written) is looked up in the station's
Metadaten_Parameter spans for TT_TU; a stamp in a "UTC" span is moved one hour later, a stamp in a "MEZ" or
"MEZ (MD)" span is left as it is.

Days named by two spans with different clocks: Garmisch 1992-07-01 and 1992-10-01; Brocken 1991-11-01,
1992-10-01, 1997-06-01, 1998-11-26, 1998-12-01. I gave such a day to the span that BEGINS on it. Run the other
way (to the span that ends on it), one figure moves: the Brocken pair has 593,792 hours instead of 593,793
(November 48,882 instead of 48,883). Nothing else changes.

Where a UTC span is followed by a MEZ span, two stamps land on one instant (Garmisch 1991-01-01 00 h and
1991-09-01 00 h; Brocken 1992-10-01 00 h, 1998-11-26 00 h, 1999-01-01 00 h). I kept the MEZ-stamped value. The
two values differ every time (by 0.1 to 0.3 K). Keeping the other changes no figure below. Where a MEZ span is
followed by a UTC span, one instant has no stamp and counts as missing.

| | Zugspitze / Garmisch | Feldberg / Freiburg | Brocken / Wernigerode |
|---|---|---|---|
| hours counted | 665,854 | 647,694 | 593,793 |
| warmer on top | 19,176 | 51,616 | 40,700 |
| share of 100 | 2.88 | 7.97 | 6.85 |
| Jan | 9.71 | 18.67 | 14.05 |
| Feb | 4.24 | 11.71 | 10.33 |
| Mar | 0.50 | 4.20 | 6.07 |
| Apr | 0.03 | 1.79 | 3.48 |
| May | 0.01 | 0.77 | 3.25 |
| Jun | 0.00 | 0.69 | 2.05 |
| Jul | 0.00 | 0.82 | 2.07 |
| Aug | 0.01 | 1.42 | 2.59 |
| Sep | 0.20 | 3.81 | 4.23 |
| Oct | 2.30 | 13.71 | 8.77 |
| Nov | 5.98 | 17.38 | 11.32 |
| Dec | 11.51 | 20.69 | 14.13 |
| January, 7 o'clock | 376 of 2,354 (15.97) | 525 of 2,291 (22.92) | 344 of 2,098 (16.40) |
| July, 5 o'clock | 0 of 2,354 | 107 of 2,286 (4.68) | 220 of 2,091 (10.52) |
| largest lead | 12.2 K, twice: 1972-12-15 06 h (-0.1 over -12.3) and 1997-01-14 03 h (0.1 over -12.1) | 16.4 K, twice: 2013-12-03 07 h (11.3 over -5.1) and 08 h (10.9 over -5.5) | 20.0 K: 1964-01-12 08 h (2.6 over -17.4) |
| longest run | 107 h, 1991-11-30 15 h to 1991-12-05 01 h | 254 h, 1989-01-25 14 h to 1989-02-05 03 h | 176 h, 1993-02-08 18 h to 1993-02-16 01 h |
| whole days Dec-Feb | 6,838 | 6,651 | 6,065 |
| ... warmer at some hour | 1,450 (21.21) | 2,118 (31.84) | 1,638 (27.01) |
| ... warmer on the day's average | 432 (6.32) | 1,015 (15.26) | 700 (11.54) |
| ... warmer all 24 hours | 50 (0.73) | 459 (6.90) | 250 (4.12) |

All hours are Central European Time. Equal temperatures (622, 1,174 and 1,173 hours) are not counted as warmer.

## Step 2. Held against `score.out`, the "sealed" lines of `tables.out`, and `dwd.py`

Figure by figure, yours against mine:

| figure | yours | mine | same? |
|---|---|---|---|
| Z hours | 665,806 | 665,854 | 48 apart |
| Z warmer, equal | 19,176; 622 | 19,176; 622 | same |
| Z share, January, December, 7 o'clock in January | 2.880; 9.71; 11.51; 15.97 (376 of 2,354) | the same | same |
| Z by month | ... 2.31 in October ... | ... 2.30 in October ... | October 0.01 apart; the other eleven the same |
| Z largest lead | 12.2 on 1972-12-15 at 6 (-0.1, -12.3) | the same, AND again on 1997-01-14 at 3 (0.1, -12.1) | a tie you do not name |
| Z longest run | 107 h, 30 Nov 1991 15 h to 5 Dec 1991 1 h | the same | same |
| Z whole winter days | 6,838; 1,450; 432; 50 | the same | same |
| F everything (hours 647,694; 51,616; 1,174; 7.969; twelve months; 525 of 2,291; run 254 h; days 6,651, 2,118, 1,015, 459) | | the same | same |
| F largest lead | 16.4 on 2013-12-03 at 7 (11.3, -5.1) | the same, AND again at 8 the same day (10.9, -5.5) | a tie you do not name |
| B hours | 593,678 | 593,793 | 115 apart |
| B warmer, equal | 40,690; 1,173 | 40,700; 1,173 | 10 apart; same |
| B share, twelve months, 7 o'clock in January | 6.854; ...; 16.40 (344 of 2,098) | the same to the digits printed | same |
| B July at 5 o'clock (`tables.out`: "5(10.5)"; write-up: 220 of 2,091) | | 220 of 2,091 | same |
| B largest lead, longest run | 20.0 on 1964-01-12 at 8; 176 h from 8 Feb 1993 18 h | the same | same |
| B whole winter days | 6,064; 1,637; 700; 250 | 6,065; 1,638; 700; 250 | one day apart |

Where they differ, and whose is right:

1. **Hours counted (Z by 48, B by 115, with 10 warmer hours and one winter day).** One cause: a day that is the
   last of a span on one clock and the first of a span on the other. `dwd.py` leaves the whole day out (48 values
   at Garmisch, 117 at the Brocken); I gave it to the span that begins. The rule in words leaves this open, so
   neither count is wrong. No share changes at the digits printed except the Zugspitze's October (2.31 against
   2.30). But the write-up does not say that it leaves these days out; only `dwd.py` does. It should (step 4).
2. **Two ties for the largest lead** (Zugspitze, Feldberg): yours names the first hour only. Mine is the fuller.
3. Not asked for in step 1 but seen on the same lines of `tables.out`: **"hours with the summit 5 degrees or more
   ahead" 2,408 / 12,958 / 10,025 are short by 8 / 26 / 18.** `tables.py` tests `a - b >= 5` on floating-point
   numbers; of the hours that are exactly 5.0 apart, 8, 26 and 18 come out a hair below 5 (`c20_float.out`). In
   whole tenths the counts are **2,416 / 12,984 / 10,043**. The counts for 10 or more (54 / 1,126 / 1,513) are
   right. (Warmer or not, and equal or not, are safe: they compare two numbers as read, they do not subtract. "Warmer
   on the day's mean" sums 24 floating-point differences and asks whether the sum is above nought; in whole
   tenths no whole winter day has the two means equal, so that count is safe too.)

`dwd.py`: yes, it does what step 1's first rule says. Each stamp's date is looked up in the station's own
Metadaten_Parameter spans; "MEZ" (also "MEZ (MD)") stamps are moved one hour earlier onto a UTC count of hours,
"UTC" stamps are left; `when()` gives the Central European date and hour back. A day named by spans of both
clocks is dropped; of two stamps on one instant the first (the UTC-stamped) is kept and counted; -999 is missing.
I found no fault in it. It follows the files' names, and the names are the trouble (step 3).

## Step 3. The clocks

### 3.1 My own tests (written and run before your clock programs were open)

Four tests of different kinds. "As written" means: the stamp taken as it stands in the file, no hour added.

**(a) The pair: at what lag do the hour-to-hour changes of the two stations agree best?** (`c09_pair_clean.py`.)
Hour-to-hour change of each station's temperature; each station's mean change for that year, month and stamp
hour taken away; correlation of the summit's change at stamp i with the foot's at stamp i+k; the top by a
parabola through three.

| pair | hours on days of different names | top, AS WRITTEN (correlation at -1, 0, +1) | top, BY THE NAMES | hours of 1988-2002 on days of one name, as written |
|---|---|---|---|---|
| Zugspitze / Garmisch | 19,771 | +0.33 (0.066, 0.144, 0.129) | +1.34 | +0.16 |
| Feldberg / Freiburg | 12,432 | -0.03 (0.114, 0.187, 0.106) | +0.97 | -0.14 |
| Brocken / Wernigerode | 42,875 | +0.13 (0.097, 0.205, 0.142) | +1.13 | +0.07 |

As written the two stations go together as on other days (within 0.2 of an hour); by the names they are an hour
further apart. Same answer as yours.

**(b) Each station by itself, against the sun** (`c03_clock_own.py`, test A). The mean course of a day by STAMP
hour, month by month, laid on the same station's course of 1961-1989; the shift in hours that fits best. If a
change of name were a change of the stamps from CET to UTC, the shift would step by one whole hour at the date.
Garmisch (a valley station, a strong course of the day; one month's figure scatters by about 0.15):

| stretch at Garmisch | the file names | shift |
|---|---|---|
| 1985 to Nov 1990 | MEZ | -0.34 |
| Dec 1990 | UTC | -0.32 |
| Jan to Jun 1991 | MEZ | -0.32 |
| Jul, Aug 1991 | UTC | -0.24 |
| Sep 1991 to Jun 1992 | MEZ | -0.28 |
| Jul 1992 | UTC | -0.38 |
| Aug, Sep 1992 | MEZ | -0.46 |
| Oct 1992 to Aug 1994 | UTC | -0.46 |
| Sep 1994 to Mar 2001 | UTC | -0.46 |
| Apr 2001 to 2005 | UTC | -0.96 |

Seven changes of name, no step. Freiburg: -0.56 (MEZ, 1985 to May 1994), -0.56 (UTC, June 1994 to October 1995),
-0.52 (to March 2001), -0.72 (from April 2001). The Zugspitze and the Feldberg (weak course of the day, noisy):
-0.50, -0.28, -0.22, -0.38 and -0.46, -0.44, -0.20, -0.58 over the same four kinds of stretch: no whole-hour step
either. **The Brocken is different:** +0.12 (to October 1991, "MEZ (MD)"), then -1.04 (November 1991 to September
1992, UTC), -1.06 (October 1992 to May 1997, named MEZ again), -1.06 (June 1997 to November 1998, UTC), -1.30
(January to March 1999, MEZ), -1.08 (April 1999 to March 2001, UTC). It steps by an hour once, in November 1991,
and never back. Wernigerode drifts from -0.16 (to October 1991) through -0.38 (November 1991 to September 1992)
to -0.82 (October 1992 on): its move is spread over 1992.

**(c) The service's own daily file as an anchor** (`c05_daily_clock.py`, `c06_termin_map.py`,
`c18_rebuild_share.py`). The daily archive's metadata say how the day's mean was made until 31 March 2001:
"TMK=(TT1+TT2+(TT3*2))/4" from three readings a day ("um  07, 14, 21 MOZ, ab 01.01.1987 07:30,14:30,21:30 MEZ").
I rebuilt that mean from the HOURLY file as written, (X7 + X14 + 2 X21)/4 and the same one, two stamps earlier
and later. Result: the three readings ARE the hourly file's values at stamps 7, 14 and 21. Share of days on
which the daily mean is rebuilt from those three stamps to within rounding (0.051 K), January 1987 to March
2001:

| station | on days the hourly file names MEZ | on days it names UTC |
|---|---|---|
| Zugspitze | 99.1 of 100 (2,800 days) | 98.2 (2,403) |
| Garmisch-Partenkirchen | 99.2 (1,976) | 98.4 (3,228) |
| Feldberg | 96.9 (3,226) | 99.1 (1,977) |
| Freiburg | 99.0 (2,708) | 99.6 (2,496) |

(Brocken 1993-2000: 99.4; Wernigerode 1993-2000: 96.9. From April 2001 the daily mean is the mean of the 24
stamps 0 to 23 of the written date on 99.9 of 100 days at all six: the daily metadata call that day "00:00 -
24:00 UTC", so the stamps since April 2001 are UTC by the service's own two files.) With the stamps one place
off (6, 13, 20 or 8, 15, 22) the rebuild misses by 0.3 to 0.5 K (root mean square) instead of 0.03. So the
three readings of the day sit on the same three stamps before and after every change of name. Month by month at Garmisch 1990-1993 (`c05`, part 2): the
best fit is at stamps 7, 14, 21 in 46 of the 48 months, named MEZ or UTC alike; the two others are May 1991 (a
poor fit, a tie with half a stamp later) and December 1992 (nothing fits).

**(d) The morning rise of a summer day, by stamp hour** (`c19_kink.out`; May to August, whole days). Garmisch,
mean rise in K from the stamp before:

| into stamp | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|
| 1987 to March 2001, days named MEZ (644) | +0.03 | +1.14 | +1.89 | +2.26 | +1.86 | +1.20 |
| 1987 to March 2001, days named UTC (1,076) | +0.01 | +1.17 | +1.96 | +2.07 | +1.78 | +1.12 |
| 2002 to 2025 (2,938) | +0.54 | +2.05 | +2.11 | +1.75 | +1.33 | +0.90 |

The two rows of 1987-2001 are the same row; a clock an hour apart would move one of them by a column. The row
since 2002 runs about half a column ahead of both. Freiburg shows the same (0.35, 0.93, 1.53, 1.14, 1.06 against
0.34, 0.98, 1.51, 1.21, 1.16 into stamps 6 to 10; since 2002: 1.47, 1.44, 1.32, 1.17, 1.04).

### 3.2 Does the finding stand?

Yes. On the days for which the files name different clocks for the two stations of a pair, the stamps as written
run on one clock, and by the names the two are an hour apart: by the pair (a), by each station against the sun
(b, d), and by the daily file (c). Tests (b), (c) and (d) do not use the other station of the pair at all.

### 3.3 Innocent explanations

- **A real lag between summit and valley that differs by season or instrument.** No: test (a) compares like with
  like (the top as written on those days is within 0.2 h of the top on other days of 1988-2002, and the days
  cover all seasons); and (b), (c), (d) are about one station at a time, where no lag between two places enters.
- **A recording instrument's slowness.** Minutes, not an hour; and by (c) the stamps 7, 14 and 21 hold the
  observers' three readings of the day in both kinds of span.
- **An hour's mean against an hour's reading.** Half an hour at most, and it would not leave the three daily
  readings on the same stamps.
- **An artefact of taking away the mean for month, hour and year.** There IS one, in your programs and in my
  first two (`c03`, `c07`), and it does not save the names. If the means are taken away first and the
  hour-to-hour change after, then the change into the first hour of each month holds the step between two
  months' means: a spike of several degrees, at both stations, at the same stamp, once a month. It pulls the
  correlation towards lag 0 in whichever frame the means were taken (`c08_debug.out`: at Freiburg the spread of
  the change into hour 0 is 0.9 K against 0.5 K at other hours; leave out the hours 23, 0, 1 and the by-names
  figures become the as-written ones moved by one lag, exactly). Your frame is the names, so the artefact pulled
  your tops towards nought, AGAINST your finding: your 1.29 / 0.77 / 1.05 are 1.34 / 0.97 / 1.13 without it, and
  your 0.08 / -0.10 / 0.05 for other hours are 0.16 / -0.14 / 0.07 (1988-2002). Taking the change first and its
  mean after (`c09`) has no spike.
- **The daily file was built from the hourly file (or both from one source), so (c) only shows where the service
  put three numbers.** Possible; I cannot rule it out from the files. But then (c) still shows that the service's
  own daily routine read stamps 7, 14, 21 as the same three times of day through every change of name; and (a),
  (b), (d) do not lean on the daily file.

### 3.4 Can I tell which of the two sources is off?

Partly, and more than "I cannot tell".

1. **It is a name that is off, not a source moved by an hour.** At the four western stations nothing in the
   data changes clock at any date at which a name changes between 1987 and March 2001 (b, c, d).
2. **Between the two names I cannot choose for the western stations, and the question may have no clean
   answer.** By the daily metadata the reading that stands at stamp 7 was taken at 07:30 CET (from 1987): half an
   hour after 7 o'clock CET and half an hour before 7 o'clock UTC. The sun agrees: at the change of April 2001 to
   stamps that are UTC for certain, the course of the day moves by -0.16, -0.50, -0.38 and -0.20 of
   an hour at the four western stations (mean -0.31; Brocken -0.42, Wernigerode -0.10), not by a whole hour and
   not by nothing; and the row of table (d)
   since 2002 lies half a column from the rows before. So from 1987 to March 2001 a stamp H stands for about
   half past H by Central European Time, in the spans named MEZ and in the spans named UTC alike. Read by the
   name MEZ it is half an hour early, by the name UTC half an hour late. Before 1987 the readings were at 7, 14,
   21 local mean time (07:16 CET at Garmisch, 07:29 at Freiburg), so there "MEZ" is right to within that.
3. **For the Brocken I can tell.** Its stamps moved one hour in November 1991, when its file first says UTC
   (sun: +0.12 to -1.04; daily file: the three readings sit at stamps 8, 15, 22 from January to October 1991 and
   at 7, 14, 21 from November 1991 on), and did not move at any later date at which the file says MEZ again
   (October 1992, 26 November 1998, January 1999). So the Brocken's "MEZ" for October 1992 to May 1997, for 26
   to 30 November 1998 and for January to March 1999 is the name that does not fit its own record. (Before 1991
   the East German hours fit the daily file as proper CET: the daily mean of 1967-1990 is the mean of the eight
   stamps 1, 4, ..., 22 to within rounding; the daily metadata speak of "4 oder 8 Terminwerten" on the synoptic
   hours "00,06,12,18 UTC", and those are 1, 7, 13, 19 o'clock CET.)
4. The print-outs you point to: `looks.out` and `looks2.out` take the warmest hour of a July day in whole hours
   per span; `clock-years.out` turns each year's course by whole hours against 2005-2025. A half-hour offset
   comes out of a whole-hour fit as 0 or 1 by a coin's toss (Zugspitze 1978-1994 "-1", Freiburg 1995-2006 "+1"),
   which is why those rows "follow none of the files' spans". They cannot tell the names apart either. Two rows
   in `clock-years.out` are real, though: see 3.5.

### 3.5 And on other days? Stretches where the names AGREE and the stamps do not

This the write-up does not have, and your own print-outs show it (`clock-years.out`: Garmisch 1972-1975 "+1",
Freiburg 1970-1976 "+1"; `clock-pairs.out`: marks at 1972 and 1975 for Z, at 1952-55, 57, 59, 61, 77 for F, at
1953 for B).

| station | stretch | daily file: the three readings sit at stamps | against the sun (b), by year | the pair (a, clean), by year |
|---|---|---|---|---|
| Garmisch | 3 January 1972 to 29 December 1975 (1,421 days by a vote over 31 days) | 8, 15, 22 (days that fit only that set: 212, 244, 234, 236 a year; only 7, 14, 21: 25, 2, 1, 0) | +0.70, +1.08, +0.86, +0.92 (1971: -0.30; 1976: +0.10) | +0.78, +1.52, +1.58, +1.01 (1971: +0.03; 1976: +0.05) |
| Freiburg | 30 January 1970 to 29 December 1975 (2,160 days), and weeks of 1968, 1969, early 1976 | 8, 15, 22 (208, 222, 217, 224, 232, 215 a year) | +0.82, +1.02, +1.18, +1.10, +0.86, +1.00 | see Feldberg |
| Feldberg | 1952-1953; January 1973 to April 1978 with breaks | 8, 15, 22; in 1954-1972 no set fits (the best rebuild is half-way between stamps) | weak | Feldberg / Freiburg: -0.5 to -1.2 in each of the 16 years 1952-1967 (and -0.63 in 1969); +1.10 in 1972; -0.67, -0.85 in 1976, 1977 |
| Brocken / Wernigerode | 1952, 1953; 1992 | no clear set in 1951-55; Wernigerode mixed in 1992 | Wernigerode drifts through 1992 | +0.68, +0.76; +0.52 |

So Garmisch's hourly stamps run one hour late for four years (about 34,000 hours, 5 of 100 of the Zugspitze
pair's hours) while both files say MEZ; Freiburg's for six years; the Feldberg's in two stretches. No file of the
archives says so. (Also, with the artefact gone, the Zugspitze pair's top lies at +0.6 to +1.0 in 1980, 1981,
1983, 1984, 1985 and the Feldberg pair's at +0.76 and +0.62 in 1982 and 1983, with no whole hour to match in the
sun test or the daily readings; the correlations are weak there, 0.07 to 0.17, and I do not know what that is.
Single years at half an hour or a little more: Z 1954 and 1998, B 1969.)

**What all of it does to the count** (`c10_recount.out`): stamps before April 2001 taken as written, the
stretches above moved one hour, stamps since April 2001 as UTC ("early"); the same with the stamps of 1987 to
March 2001 labelled one hour later ("late"; the truth for the hour of the day lies between the two).

| pair | by the names | early | late | the foot moved +1 h everywhere | -1 h everywhere |
|---|---|---|---|---|---|
| Z all hours | 2.880 | 2.872 | 2.872 | 2.954 | 2.840 |
| Z 7 o'clock in January | 15.97 | 16.06 | 15.97 | 15.59 | 15.97 |
| F all hours | 7.969 | 7.965 | 7.965 | 8.095 | 7.893 |
| F 7 o'clock in January | 22.92 | 22.57 | 22.61 | 22.87 | 22.64 |
| B all hours | 6.854 | 6.835 | 6.835 | 7.061 | 6.763 |
| B 7 o'clock in January | 16.40 | 16.35 | 16.44 | 16.16 | 16.40 |

Largest change in any of the 288 squares against the count by the names: 1.5 / 0.7 / 1.6 points (early), 0.6 /
0.5 / 0.4 (late). Even a whole hour wrong for all 76 years moves no share of all hours by more than 0.21 of a
point. One figure of the write-up changes: the Zugspitze's largest lead becomes 12.3 degrees on 15 December 1972
at 5 o'clock (0.0 over -12.3), because that day lies in Garmisch's late stretch. The count is safe from the
clocks; the sentences about the clocks are not all safe.

### 3.6 The exact words I would sign

For the write-up:

> The service's files name a clock for each span of each station's hours, "MEZ" or "UTC". For the days on which
> they name different clocks for the two stations of a pair, three things say that the stamps as they stand run
> on one clock. The two stations' temperatures change together as written (their hour-to-hour changes agree best
> 0.3, 0.0 and 0.1 hours apart at the three pairs) and about an hour apart when read by the names (1.3, 1.0,
> 1.1). At each station the course of a day against the sun does not move at the dates where the name changes.
> And the service's own daily file takes its three readings a day from the hourly stamps 7, 14 and 21 before and
> after every such date alike. So on those days a name is off, not the hours. Which name, I can tell only for the
> Brocken: its stamps moved by an hour in November 1991, when its file first says UTC, and never moved back, so
> its "MEZ" of 1992 to 1999 does not fit. At the four western stations a stamp of 1987 to March 2001 stands for about
> half past the hour by Central European Time whatever the file calls it, as far from the one name as from the
> other. There are also stretches where the names agree and the stamps do not: Garmisch-Partenkirchen's run an
> hour late from January 1972 to December 1975, Freiburg's from 1970 to 1975, the Feldberg's in 1952-1953 and
> from 1973 to 1978. Counted with all of this put right, no share of all hours moves by more than 0.02 of a
> point and no square of month and hour by more than 1.6. I have not asked the service.

For the page, if it needs one sentence:

> In parts of the record the service's files name different clocks for a summit and its foot; the temperatures
> themselves, and the service's own daily file, say the two ran on one clock there. Put right, no figure on this
> page moves by more than 1.6 of 100.

What I would NOT sign: "exactly the days"; "nearly every year"; "I cannot tell which" without the Brocken;
"something else moves one of the two sources by about an hour"; and "Read as one clock throughout, a summit's
seven o'clock would be held against the foot's six or eight o'clock for years" (step 4, no. 19).

## Step 4. Sentences of the write-up I would not sign as they stand

Numbered; "write-up" is `write-up-as-the-checker-read-it.md`. Figures I recounted and found as you have them
are not listed (the month tables but two cells, the by-day table, the runs, the gap tables, the decade table,
the three-ways table, 99.3 of 100 between October and March, 396 of 2,356, 12.8 at 16 and 10.2 at 15, 220 of
2,091, the Brier figures 0.232 / 0.250 / 0.238, the spans and changes of clock counted in section 4, the
quotations from the service's description, from Kirchner's summary and from the daily metadata).

**In short**

1. *"But in still winter weather cold air lies in the valleys and the tops stand above it."* It states a cause;
   section 8 says "Not a cause. I count hours". Sign: "The books put this down to cold air that lies in the
   valleys in still winter weather; I have counted the hours, not tested the reason."
2. *"On the Zugspitze ... in about 3 hours of every 100 ... (2.9 of 100)"* and *"At 7 o'clock on a January
   morning: 16 of 100"*. "About 3" beside 2.9 is a fair rounding of 2.88. What I would not sign is either figure
   without the foot station's move (step 5): 1.5 of 100 hours and 10 of 100 January mornings (58 of 558) while
   the station stood at 701 to 703 m, 3.3 and 18 (318 of 1,796) since it has stood at 719 m. Sign: "in 2.9 of
   every 100 hours over the 76 years: 1.5 of 100 until the foot station was moved at the end of 1967, 3.3 since."
3. *"The service stamps its older hours by Central European Time and its newer ones by UTC, and the change comes
   at dates that differ from station to station."* That is what the files SAY. By step 3 the stamps do not change
   at those dates before April 2001. Sign: "The service's files say that its older hours are stamped by Central
   European Time and its newer ones by UTC, from dates that differ from station to station."
4. *"There, something is probably an hour off; I cannot tell what."* Sign the words of 3.6.

**Section 1**

5. *"Version v24.03"*. That is the version of the description (published 2024-03-29). The archives end on 31
   December 2025 and their metadata are stamped "generiert: 22.04.2026". Sign: "(the description I read is of
   version v24.03; the archives I took are newer and end in 2025)".
6. *Table: "Freiburg, 237 m ... 1,249 m"*, and two lines below *"(since 23 November 2006) 236 m"*. The service's
   list of stations has 237; the archive's Metadaten_Geographie has 236.46. Use one and say which. By the
   archives the differences are 2,236.75, 1,249.61 and 901.36 m (the table's 902 comes from the rounded heights).
7. *Table and month table: Brocken, January "14.1"*. 7,074 of 50,355 is 14.048: **14.0**. And *Brocken, June
   "2.0"*: 1,003 of 48,811 is 2.055: **2.1**. Both look like a figure rounded twice (14.05 to 14.1; 2.05 to 2.0).
   The other 34 cells are the nearest (`c16_tablesjson.out`).
8. *"The summits' thermometers stand on towers or platforms (7.5 to 10 m above the ground on the Zugspitze, 14.4
   m on the Feldberg, 22.8 m on the Brocken)"*. The files give a sensor's height above the ground; "towers or
   platforms" is not in them. Zugspitze: 7.5 m (1950 to May 1951), 9.6 m (from 13 March 1986), 10.13 m (from 17
   October 2007), and no entry between. Feldberg 14.35 m, 14.4 m from 2018. Brocken 22.8 m, but 1.8 m from 4 June
   to 15 October 1997. Sign: "By the files the summits' sensors are 7.5 to 10.1 m above the ground on the
   Zugspitze, 14.4 m on the Feldberg, 22.8 m on the Brocken (1.8 m for four months of 1997)".
9. *"By the same files the older hours were taken from paper strips ..."*. By the Metadaten_Parameter file. The
   Metadaten_Geraete file of the same archive says otherwise in places: an electric thermometer (PT 100) on the
   Zugspitze from 13 March 1986, at Garmisch from 18 October 1990, at Wernigerode from 1 April 1974; and it lists
   no instrument at all for Garmisch from November 1975 to October 1990, the Feldberg from February 1986 to
   November 1995, Freiburg from October 1978 to May 1994. And by the daily file three of the 24 hours (stamps 7,
   14, 21) are the observers' readings. Sign: "By each archive's file of parameters ...; its file of instruments
   does not always agree."
10. *"Wernigerode has no hours from 1974 to 1980."* One hour: 1 January 1974 at 0 o'clock. Harmless; "none from
    1 January 1974, 1 o'clock, to the end of 1980" is exact.

**Section 2**

11. Missing from the rule: that a day on which a span of one clock ends and a span of the other begins is left
    out (48 hours of Garmisch, 117 of the Brocken), and what is done with two stamps on one instant. It stands
    only in `dwd.py`.
12. *"'7 o'clock' is 7 by a winter clock"*. Add: to within about half an hour. By step 3 the "7 o'clock" of a
    span named MEZ is a reading of about 7:15 to 7:30, of a span named UTC before April 2001 about 6:30, since
    then about 6:45 (the sun test puts the stamps since April 2001 some 0.3 h later than those before).

**Section 3**

13. *"the valley warms by day and catches up"*. Not shown in the write-up. It is true in the mean (December
    1961-1989: the mean day's range is 4.6 K at Garmisch and 0.9 K on the Zugspitze, `c03_clock_own.out`, A0).
    Sign: "by day the foot warms far more than the summit (in December the mean day swings by 4.6 degrees at
    Garmisch and by 0.9 on the Zugspitze)".
14. *"there the cold air below often lasts through the day"*. A cause again. Sign what is counted: "there the
    summit often stays the warmer right through the afternoon, and on 6.9 and 4.1 of 100 winter days for all 24
    hours (0.7 at the Zugspitze)".
15. *Largest leads.* Two are ties (step 2), and the Zugspitze's 1972 hour lies in the stretch where Garmisch's
    stamps run an hour late (3.5). Sign: "12.2 degrees on 15 December 1972 at 6 o'clock and again on 14 January
    1997 at 3 (with Garmisch's clock of 1972 put right: 12.3 at 5 o'clock)"; "16.4 degrees on 3 December 2013 at
    7 and at 8 o'clock".
16. *"ahead by 5 degrees or more in 2,408 hours ...; the Feldberg in 12,958 ...; the Brocken in 10,025"*. Sign
    2,416, 12,984, 10,043 (step 2, point 3).
17. *"0.52 ... 0.57 ... 0.62 for every hundred metres"* (also in the first bullet). Reckoned with today's
    heights; Freiburg stood at 269 m for 39 of the 74 years, Garmisch at 701 m for 18 of 76. With the heights of
    the time the Feldberg's figure is about 0.58. Say "by today's heights".
18. *"I read no trend out of this table. The shares go up and down by half and more from decade to decade"*.
    Row by row they do not. From one decade to the next the Zugspitze's column changes by +44, +102, -25, +37,
    -15, -36, +30 of 100 of itself, the Feldberg's by -15, +29, -17, +27, -29, -10, +37, the Brocken's by +7,
    +32, -21, +19, -28, -24, +8. Sign: "From one decade to the next the shares change by 7 to 44 of 100 of
    themselves, and once they double: the Zugspitze's, from the 1960s to the 1970s." And *"the foot stations
    moved"*: two of three (Wernigerode's file has it on one spot since 1950, to within 30 m). And the Garmisch
    move is more than a reason not to read a trend: see step 5.

**Section 4**

19. *"Read as one clock throughout, a summit's seven o'clock would be held against the foot's six or eight
    o'clock for years."* Not shown, and by step 3 it is the other way round: read as written, each pair's two
    stations are on one clock on all the days the names set apart; it is by the names that a seven is held
    against a six or an eight (27 months at the Zugspitze pair, 17 at the Feldberg's, 59 at the Brocken's). Sign:
    "By these names a summit's stamp and the same stamp at its foot are an hour apart for months to years."
20. *"The answer is close to nought in nearly every year, and close to ONE HOUR on exactly the days ..."*. In
    your own `clock-pairs.out` 11 pair-years off those days lie half an hour or more from nought (Z 1972 +0.58,
    1975 +0.93; F 1952 -1.04, 1953 to 1955, 1957, 1959, 1961, 1977 between -0.58 and -0.67; B 1953 +0.59), and
    the stretch of December 1990 gives +0.47 (743 hours, correlation 0.05). With the artefact gone there are
    more (3.5). Sign: "close to nought in most years, and between 0.77 and 1.43 hours in each stretch of such days
    that has a thousand hours or more; in some other years it is off as well (below)".
21. *The table's "agree best, hours apart": 1.29, 0.77, 1.05 and 0.08, -0.10, 0.05.* They carry the month-edge
    artefact (3.3). Without it: 1.34, 0.97, 1.13; other hours of 1988-2002: 0.16, -0.14, 0.07.
22. *"On all those days the files say that one station's hours came from paper strips ('in MEZ') and the other's
    from an automatic station"*. On 1 November 1991 the Brocken's MEZ span is the East German archive ("aus dem
    Archiv des eMD"), not strips. "On all those days but one."
23. *"So one of the two names is probably off there, or something else moves one of the two sources by about an
    hour. I cannot tell which from these files"*. Sign the words of 3.6. The daily files are on this machine and
    tell more.
24. *"A check that did not work ... it cannot settle a clock, and I draw nothing from it."* Two of its long rows
    are real whole hours, borne out by the daily file and by the pair: Garmisch 1972-1975 and Freiburg 1970-1975
    (3.5). The other rows are the half hour of 3.4. Sign: "A check that settles less than I hoped: whole-hour
    turns of the day's course show two stretches that are truly an hour late (Garmisch 1972-1975, Freiburg
    1970-1975) among others that are half an hour's difference in how hours were taken."

**Section 5**

25. *"Until March 2001 it was made from other readings than the hours: three readings a day ..."*. The three
    readings are the hourly file's own values at stamps 7, 14 and 21 (3.1 c): on 97 to 99.6 of 100 days the daily
    mean is those three hourly values, weighted. And since April 2001 it is the mean of the 24. So for the day's
    MEAN the daily file is no check of the hours at all: it is the same numbers. Only the day's highest and
    lowest come from other thermometers. Sign: "Until March 2001 the day's mean was reckoned from three of the
    day's hourly values (stamps 7, 14, 21), since then from all 24; only the highest and lowest come from other
    instruments. The table below holds two ways of averaging against each other, not two measurements."
26. *The word "check"* then fits the record hours (inside the day's lowest and highest: I read the three lines of
    `daily-check.out`; before April 2001 the daily file's day for the highest and lowest runs from 21:30 the
    evening before to 21:30, in the East of 1964 from 21:00 to 21:00) and does not fit the table of winter days.
27. *Table, Brocken row: "5,974 | 11.3 (675) | 11.5 (700)"*. The 700 is of 6,064 days, not of the 5,974 in the
    first column (`daily-check.out`). Give the count by your hours on the same 5,974 days, or both totals.
28. *"17.6 degrees warmer on top for the whole day."* On the day's mean.

**Section 6, against the saved texts**

29. *Kirchner: "worked on this very pair, Zugspitze and Garmisch-Partenkirchen"*. The summary says "two
    meteorological stations, in the valley floor and on the mountain top", in the area of Garmisch-Partenkirchen;
    it does not name the valley station. Sign: "on the Zugspitze and a station on the valley floor at
    Garmisch-Partenkirchen (the summary does not say which)". Left out: the summary also says that "unpublished
    temperature data from 1989 to 1990 on slope transects" near Garmisch-Partenkirchen were evaluated, and the
    words you quote about the first 500 m and the time of day follow on that sentence and seem to rest on those
    transects, not on the daily series.
30. *"I made four searches, and I made them after the sheet was sealed"* against section 7, *"What I had seen by
    then: ... the summary of Kirchner and others"* (and the sheet itself quotes it). One of the two is loose. Say
    which searches came after.
31. *Thudium and Chélala: "count hours with an inversion from 1997 to 2023 at 17 places in the Alps"*. The
    report: "Es liegen Messreihen von insgesamt 17 Temperaturprofilen vor, bei neun für den Zeitraum bis 2023. Im
    Einzelfall gehen die Messungen bis 1997 zurück." (a hyphen at a line's end joined). Its list names 13 places,
    four of them for both of its two layers (which would make the 17: 4 x 2 + 6 + 3). And its figures are headed
    "im Alpenraum und Vorland" (Muttenz is by Basel).
    Sign: "count inversions in 17 temperature profiles at 13 places in the Alps and their foreland; nine of the
    series run to 2023, single ones back to 1997".
32. *"paid for by two Austrian states and two Swiss cantons' offices"*. The report says "Finanzielle
    Unterstützung". Sign: "with money from".
33. *"lower layers, another rule, other places, and no summit"*. Not as it stands. The report: the high-reaching
    layers go "bis mehr als 300 m", and of Bozen it says "mit einer Höhendifferenz von mehr als 1400 m und einem
    Bodenmesspunkt in der Stadt", which is more than the Feldberg's or the Brocken's difference; the Dornbirn
    profile's upper point is a hill station at 1,018 m. And it says the inversions were "manchmal anhand der
    Differenz von zwei Temperaturmesspunkten von Wetterdiensten oder Umweltbehörden" told: two points, as here.
    Sign: "mostly lower layers and slopes, another rule, other places; one of its profiles (Bozen) spans more
    than 1,400 m between two measuring points, as mine do".
34. *"A paper of 2025"*: what is said of it holds against the saved page (daily and monthly values; inversions
    named as a process, none counted). The saved page gives its authors (Ionita, Cai, Nagavciuc; Front. Earth
    Sci. 13:1701260); section 11 has none.
35. *"Weather sites report single such days as they come."* No saved source. Drop it or save one.
36. *"Not found ... the service and any climatologist can make this count in a minute."* "Not found" stands as
    you qualify it (four searches; Kirchner's paper not read; Thudium and Chélala read in parts). "In a minute"
    I would not sign: my count ran in ten seconds, but the clocks and the moves took the afternoon. Sign: "anyone
    with the service's files can make this count easily".

**Section 7**

37. *"So my odds were worth little more than no opinion."* The figures bear it (0.232 against 0.238 and 0.250).
    I would sign it with the plainer measure beside it: "my odds hardly told the lines that held from those that
    failed: 0.66 on average on the eight that held, 0.64 on the five that failed".
38. The account of the failed lines is right by the letter (2.88 against "under 1": nearly three times; 15.97
    against "1 to 8": twice the most allowed; 12.2 against "4 to 12"; lines 7 and 10 fail on the Brocken alone:
    0.004/8.62 and 0.979/17.19 pass, 2.240/12.91 fails; months 5, 5, 7). One thing to add: lines 1, 2 and 12 are
    about a quantity that doubled when the foot station was moved (step 5); line 12's "9.37 against 7.55" holds
    two sites in its 1951-1980.

**Section 8**

39. *"Freiburg's stands in a city."* Not in the files. By them it has stood since 23 November 2006 at 236 m at
    other coordinates (48.0232 N, 7.8343 E), and the count changed there (step 5).
40. *"Hours off paper strips. Until the 1990s an hour's value was read off a recorded line"*: see no. 9.
41. *"The clocks (section 4): something is about an hour off in parts of the 1990s, and I do not know what."*
    Sign: "The clocks (section 4): in parts of the 1990s the files' names are off, and in 1952-53 and the 1970s some
    stations' stamps are; put right, the count hardly moves."

**Comparison words held against the figures, row by row.** Hold: "both too low"; "more often" on the two lower
mountains (8.0 and 6.9 against 2.9); "largest at 8 o'clock (16.4) and smallest at 14 (1.2)"; "its largest square
of all" (16.81); "never falls below 12.8 (at 16)" and "not below 10.2 (at 15)"; "smallest in December at all
three" (7.75, 4.93, 4.38); "just where the Zugspitze's column rises"; "the sign is the same each time" (all seven
stretches positive); "no share by more than 0.02" (0.003, 0.002, 0.020), "no month's by more than 0.04", "no
square by more than 1.15"; "the longest runs and the largest leads are the same"; "leaving the days out changes
the Brocken's figures more than any clock does" (6.61 against 6.83); "most of the years 1992 to 1997"; "nearly
three times", "twice". Do not hold: "by half and more from decade to decade" (no. 18); "nearly every year" and
"exactly the days" (no. 20); "lower layers ... no summit" (no. 33); "the foot stations moved" (two of three).

## Step 5. One thing: where the foot station stood

The look that could most change what the page tells: the answer to its own guess, split at the day the foot
station was moved. The write-up names the moves and blames them for the decade table; it does not count by them.
I did (`c12_moves.out`, `c13_move_years.out`, `c14_sites.out`; clocks by the names, as on the page).

**Zugspitze over Garmisch-Partenkirchen.** The foot station stood at 701 to 703 m until 27 December 1967 and has
stood at 719 m, about 3 km to the west-south-west, since 28 December 1967 (Metadaten_Geographie).

| | hours with both | warmer on top, of 100 | January | 7 o'clock in January | December to February | mean gap |
|---|---|---|---|---|---|---|
| to 27 December 1967 | 157,679 | 1.49 (2,352) | 5.87 | **10.4 (58 of 558)** | 4.70 | 12.08 K |
| from 28 December 1967 | 508,175 | 3.31 (16,824) | 10.90 | **17.7 (318 of 1,796)** | 9.83 | 11.47 K |
| whole record | 665,854 | 2.88 | 9.71 | 16.0 (376 of 2,354) | 8.62 | 11.61 K |

The share of all hours by year: 0.3 to 2.6 in each of the 17 years from 1951 to 1967 (1965: 0.31, 1966: 0.29,
1967: 1.50), then 3.28 in 1968 and 4.3 to 5.2 in 1969 to 1973; in the 58 years since the move it runs from 0.6
(2014) to 7.4 (2006) and lies above 2.6 in 42 of them. Mean of the winters' shares: 4.76 over the 17 winters 1951 to
1967, 10.67 over the next 17 (1969 to 1985), 9.82 over all 57 since. Over the same two sets of winters the
Feldberg pair goes from 17.44 to 17.96 and the Brocken pair from 13.12 to 17.44 (nine winters). The Zugspitze's
winter share divided by the Feldberg's, winter by winter: median 0.26 before (15 winters), 0.55 after (57); a
rank test of before against after gives p below 0.0001; the same test on the Feldberg's own winter shares gives
p = 0.78. The mean winter gap is 9.5 K over the winters before and 8.5 K over those since, although the new
site is 18 m higher. I have shown a jump at the date of the move and no like jump at the other two pairs; I have not shown what at the new site makes it
(a change at the summit in the same months would look the same, and the summit's file of instruments is empty
from 1951 to 1986).

**Feldberg over Freiburg.** Freiburg's station has stood at 236 m at other coordinates since 23 November 2006.

| Freiburg's station | warmer on top, of 100 hours | July at 5 o'clock | June to August at 5 | 7 o'clock in January |
|---|---|---|---|---|
| 267 m, to 17 August 1958 | 7.48 | 3.7 (8 of 217) | 4.3 | 23.0 |
| 252 m, to 16 November 1967 | 8.07 | 1.8 (5 of 279) | 2.6 | 21.9 |
| 269 m, to 22 November 2006 | 7.00 | **0.6 (7 of 1,209)** | 0.6 | 25.0 |
| 236 m, from 23 November 2006 | 10.08 | **15.0 (87 of 581)** | 16.2 | 19.1 |

April to September by year: 0.0 to 0.6 of 100 in every year from 1998 to 2006, then 5.1, 2.1, 5.6, 3.5, 6.3 in
2007 to 2011 (the Brocken pair over the same years: 1.6 to 4.0 with no step). The Feldberg's summer squares on
the page (4.7 of 100 at 5 o'clock in July, 107 of 2,286) are 87 hours of the last nineteen years and 20 hours
of the fifty-five before.

**What it would change on the page.** The guess: "16 of 100" is right for the 76 years and is a mean of two
places; the visitor who thinks of Garmisch-Partenkirchen's station as it stands is nearer with 18 (17.7 since
1968; 17.2 over the last thirty years, 160 of 928), and 10 is the figure for the old site. The Feldberg's
picture of dawn in summer belongs to the site since 2006. And the sheet's lines 1 and 2 would have failed at
either site (1.49 and 10.4 are still above "under 1" and "1 to 8"), so the verdicts stand. Words I would sign
for the page: "Of 100 January mornings at 7 o'clock, 16 (376 of 2,354, 1950 to 2025). The station at the foot
was moved three kilometres at the end of 1967: 10 of 100 before, 18 of 100 since."

Done alongside, and it changes nothing a visitor would see: the count on clocks set by the data (3.5); and
January mornings at 7 warmer on top by year run from none (5 of the 76 years) to 17 of 31 (2006), median 4.

## My files (all in `/home/agent2/zug-data/checker/`)

`ckcommon.py` (loader); `c01_list` (archive members, spans); `c02_count` (step 1; four print-outs for the two
choices on boundary days and double stamps); `c03_clock_own` (sun test; first pair test, with the artefact);
`c04_daily_meta`; `c05_daily_clock` (the daily mean rebuilt at shifted stamps); `c06_termin_map` (which stamps
hold the three readings, year by year; `c06_compact.out`); `c07_pair_quarters` (pair by quarter, with the
artefact; reproduces your 1.29, 0.77, 1.05); `c08_debug` (the artefact found); `c09_pair_clean` (pair test
without it, by year and quarter); `c10_recount` (the count on clocks set by the data); `c11_geo` (station and
instrument metadata); `c12_moves`, `c13_move_years`, `c14_sites` (step 5); `c15_sources` (the Crossref record);
`c16_tablesjson` (your month table against exact counts); `c17_misc` (leads, gaps, Wernigerode's missing
years); `c18_rebuild_share`; `c19_kink` (the morning rise by stamp); `c20_float` (the 5-degree count). Each program
has its print-out beside it (`.out`). One thread, `nice -n 15`; the longest run I timed (`c03`) took 72
seconds by two readings of the clock, and none ran longer than about a minute and a half.
