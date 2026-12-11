*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

FIFTH-LOOK-WARMER

Clock at start: Thu Dec 10 22:00:00 UTC 2026. Clock at end: Thu Dec 10 22:09:54 UTC 2026.

## Step 1. The blind look

(Set down at 22:05 UTC, before any file under `/home/agent2/zug/sheet4/` and before the file of sentences was
opened.)

Programs `c50_months6.py`, `c51_tests5.py`, `c52_freiburg.py`, `c53_hidden.py`; print-outs beside them in
`/home/agent2/zug-data/checker/`.

**My rule for a month.** A day can be tried if it has a daily mean and hourly values as written at the stamps 6,
13, 20, at 7, 14, 21 and at 8, 15, 22. A day fits a set a, a+7, a+14 if (X(a) + X(a+7) + 2 X(a+14))/4 is the daily
mean to within 0.051 K. For a month: E = days that fit 6, 13, 20 and not 7, 14, 21; O = days that fit 7, 14, 21 and
neither other set; L = days that fit 8, 15, 22 and not 7, 14, 21. The month is EARLY if E is 10 or more and three
times O + L or more; LATE if L is 10 or more and three times O + E or more; ON TIME if O is 10 or more and three
times E + L or more; else LOOSE (fewer than 10 days fit any one set alone) or MIXED. Fewer than 15 days to try: no
data. For the two eastern stations, whose daily mean of 1967 to 1990 was made from eight readings, the same with
the mean of the eight stamps b, b+3, ..., b+21 for b = 0, 1, 2.

**No month at any of the six has the readings EARLIER than 7, 14, 21** (444 months a station; the Brocken 480).

| station | on time | late | mixed | loose | no data |
|---|---|---|---|---|---|
| Zugspitze | 441 | 0 | 3 (March, July 1950; September 1951) | 0 | 0 |
| Garmisch-Partenkirchen | 396 | 47 | 0 | 1 (January 1958) | 0 |
| Feldberg | 103 | 74 | 217 | 26 | 24 (1950, 1951) |
| Freiburg | 346 | 79 | 3 | 4 | 12 (1950) |
| Brocken (with 1990-1992) | 149 | 8 | 65 | 246 | 12 (1950) |
| Wernigerode | 143 | 0 | 36 | 169 | 96 (1950; 1974-1980) |

**Garmisch-Partenkirchen.** Late: January and February 1972, and April 1972 to December 1975. Day by day the
edges are the months' edges: 31 December 1971 fits 7, 14, 21 and 1 January 1972 fits 8, 15, 22; 29 February 1972
late, 3 to 31 March on time, 1 April late; 31 December 1975 late, 1 January 1976 on time. So inside the released
"1972 to 1975" one month is ON TIME: **March 1972** (26 days fit only 7, 14, 21, none only 8, 15, 22). No late
month outside.

**Freiburg.** Late: February 1970 to December 1975 (71 months), and **eight months outside the released
stretch: February 1956; June 1968; December 1968, January and February 1969; December 1969; February and March
1976.** Each begins and ends with its calendar month (31 January 1956 at 7, 14, 21, 2 to 29 February at 8, 15, 22,
1 March at 7, 14, 21; and so for the others). Inside "1970 to 1975" **January 1970 is on time** (1 to 31 January
fit 7, 14, 21). Mixed: December 1957, February 1966, November 1968. Loose: July 1966, October 1967, March and
April 1968.

**Feldberg.** My rule is loose there before 1979 (243 of 420 months mixed or loose), because on most days the
hourly values at those stamps are not the readings. By it 74 months are late, scattered from 1952 to 1978; 20 of
them lie outside the released stretches (January 1954; October 1957; March 1958; April to June, September,
November and December 1959; January, March, April 1960; November 1963; April 1966; August, October, November,
December 1970; January, March, October 1971), and inside the stretches many months are not late by it. By the
size of the misfit instead (root mean square of the daily mean less its rebuild, month by month): least at 8, 15,
22 in all 24 months of 1952 and 1953 and in 48 of the 72 months of 1973 to 1978; least HALF-WAY between 7 and 8 in
112 of the 168 months of 1954 to 1967 and in 39 of the 60 of 1968 to 1972 (0.23 K half-way against 0.29 at 7 and
0.27 at 8); least at 7, 14, 21 in 92 of the 96 months from 1979.

**Brocken.** By three readings: late from March to October 1991 (January and February 1991 mixed), on time from
November 1991; on time in most months from 1956 to 1965. By the eight stamps: on time (b = 1) from 1967 to 1990,
no month early or late. **Wernigerode:** on time by three readings from 1956 to 1966 and by the eight stamps from
1967 to 1973 and 1981 to 1990; no month late.

**Tests that do not use the daily file.**

- *Freiburg's eight months, the sun.* The course of the day by stamp hour, month by month, laid on the same
  calendar month of the on-time months of 1958-1967 and 1977-1986 (+1 = an hour later by the stamps): February
  1956 +0.94; June 1968 +1.14; December 1968 +0.90, January 1969 +1.06, February 1969 +0.52; December 1969 +1.04;
  February 1976 +1.18, March 1976 +1.44. The 71 months of February 1970 to December 1975 give +0.32 to +2.00,
  the middle one +1.26. The months beside the eight: January 1956 +0.30, March 1956 -0.18; May 1968 +0.32, July
  1968 +0.42; March 1969 +0.28; November 1969 +0.06, January 1970 +0.52; January 1976 +0.08. And the shape of the
  day in the eight is that of the late years: the afternoon's rise runs one stamp further (change into stamp 15:
  +0.32 to +1.03 in the eight, +0.58 to +0.78 in 1971-1975, 0.0 to +0.25 in on-time years). So in the eight
  months it is the hourly stamps that run late.
- *The Feldberg's 20 months, the pair.* The Feldberg's hour-to-hour changes against Freiburg's (Freiburg on
  time in the months used): in the Feldberg's late months of 1954 to 1967 they agree best 0.95 hours EARLIER at
  Freiburg, in its mixed and loose months of the same years 0.83 hours earlier, in 1952 and 1953 1.1 hours
  earlier, in its on-time months from 1976 0.05 later. The 20 months are not apart from their neighbours: all of
  1954 to 1967 runs most of an hour late against Freiburg.
- *Garmisch-Partenkirchen's March 1972, the sun:* -0.22, among +0.60 to +1.32 in the 47 late months.

**One thing more, which the daily file cannot show.** Freiburg, April to June 1976: on time by my rule, but
against the sun +0.72, +0.80 and +1.80, and the day has a step in it: the mean rise into stamps 7, 8, 9 is +1.35,
+0.10, +1.44 (1977 to 1980: +1.08, +0.54, +0.94), the change into 14 and 15 is +1.34 and -0.12, into 21 and 22
-1.90 and +0.22. That is what three readings standing at 7, 14, 21 look like among 21 other stamps that still run
late. March and April 1968, loose by my rule, are late by the sun (+1.20, +1.12) and by the shape of the day.

## Step 2. Held against the fourth sheet, its scorer and the look

**Figures.** I made the sheet's instrument and its lines again from my arrays (`c54_hold4.out`):

| figure | yours (`score-4.out`, `looks-7.out`) | mine |
|---|---|---|
| months tried; EARLY, ON TIME, LATE, UNSETTLED: Zugspitze | 444; 0, 239, 0, 205 | the same |
| Garmisch-Partenkirchen | 444; 0, 331, 46, 67 | the same |
| Feldberg | 420; 0, 41, 5, 374 | the same |
| Freiburg | 432; 0, 235, 74, 123 | the same |
| Brocken | 432; 0, 50, 0, 382 | the same |
| Wernigerode | 348; 0, 122, 0, 226 | the same |
| line 3: late months outside the named stretches | 9: Feldberg May 1959, March 1960; Freiburg June 1968, December 1968 to February 1969, December 1969, February, March 1976 | the same nine |
| line 4: inside and not LATE | Garmisch 2 (January, March 1972); Feldberg 85; Freiburg 4 (March, April 1972; July 1973; November 1974) | the same |
| line 5: the Brocken's LATE months of 1991 | 7, April to October | the same; and its twelve months' counts (31/0/5/11 ... 27/0/17/0) |
| looser rule (`looks-7`): most early-only days in a month | 3, 3, 6, 4, 8, 5 | the same |
| looser rule: late months, inside, outside | Garmisch 47, 47 of 48, 0; Feldberg 96, 66 of 88, 30; Freiburg 79, 71 of 71, 8 | the same, month for month |
| against my own rule of step 1 (10 days, three to one against both other sets) | | Garmisch and Freiburg the same months; the Feldberg 74 late months where your looser rule has 96 (yours asks three to one against the on-time days only) |

The five verdicts and the Brier figures (0.339, 0.250, 0.363) follow; reckoned by hand.

**The sealed copies** are the files: the four fingerprints of `sheet4/sealed/` are the four lines of
`sealed-4.sha256`; the sheet, the scorer, the ruler's print-out and the count are byte for byte their sealed
copies; your post headed 21:56 UTC on the board carries the sheet's fingerprint (7a200539...) and the list's.
File times: sealed copies 21:56:28, the score's print-out 21:56:49.

**The scorer** does what the sheet says: the three trials of a day, "only" meaning neither of the other two; the
four kinds of month with 20 days and three to one; the named stretches in whole months; months with fewer than
25 days not judged; the void rule; the five lines; the ruler's four worlds as announced.

**What the rule got wrong, and which lines failed for what.** The rule wants 20 days that fit one set ALONE. On
a third or more of all days two or three sets fit at once (still weather), so a month that is clean has 10 to 26
such days, not 20 to 31. Of the Zugspitze's 205 unsettled months 185 have 10 to 19 on-time-only days and at most
one day for the other two sets together; Garmisch-Partenkirchen 60 of 67; Freiburg 98 of 123. The bar, not the
stations, made them unsettled. `looks-7` sees this and lowers the bar to 10.

- Line 1 (an early month somewhere; failed): **for what the stations are like.** None has one, by your rule, by
  your looser rule and by mine.
- Line 2 (the Zugspitze; held).
- Line 3 (at most six late months outside; failed with nine): **for what the stations are like**, and the rule
  even counts low. Freiburg alone has eight (the eighth, February 1956, has 18 late-only days of 29 and no
  on-time-only day: unsettled by the bar). The Feldberg's two are picks from a loose instrument.
- Line 4 (at most six months not late inside each stretch; failed on the Feldberg's 85): **mostly for what the
  rule is like**, with a part that is the station's. Garmisch-Partenkirchen's January 1972 (19 late-only days,
  none on time) and Freiburg's four months (19, 17, 18 and 18 late-only days, at most one on time; `c57_four.out`)
  miss the bar by one to three days; only March 1972 is truly on time. At
  the Feldberg exact fits are scarce before 1979 whatever the bar, so the instrument, not the clock, makes most
  of the 85; but some months inside its stretches really are on time or half-way (by the size of the misfit: 4
  at 7, 14, 21 and 17 half-way among the 72 months of 1973 to 1978), so the line would fail there with a better
  instrument too.
- Line 5 (eight late months of 1991 at the Brocken; failed with seven): **for what the rule is like**, by one
  month: March 1991 has 15 late-only days against 2 (late by 10 days and three to one). January and February are
  the station's doing: January 1991 is half-way (11 against 5; the daily mean is rebuilt best between the two
  sets), February has 9 late-only days.

Two more things about the sheet. Its odds scored 0.339, worse than a coin (0.250). And for the two eastern
stations the instrument is not the daily file's own rule from 1967 to 1990 (the mean of eight readings there):
the Brocken's 382 and Wernigerode's 226 unsettled months are mostly that, and lines 1 to 3 say nothing about
those years at those two. By the eight stamps I find no month early or late there (step 1).

**`looks-7.py`** does what its header says. Its looser rule and mine give the same months at
Garmisch-Partenkirchen and Freiburg.

## Step 3. The five sentences

More tests (`c55_feldberg_on.out`, `c56_zug1951.out`), beside those of step 1:

- **The Feldberg's on-time months inside 1954 to 1967.** Eleven months there are on time by exact fits (March
  1959; May, June, October, November 1960; March, April 1962; June 1964; January, November 1965; May 1966). In
  them the Feldberg's hour-to-hour changes agree best with Freiburg's 0.20 hours earlier (correlation at lag 0
  above lag -1), as in clean years (+0.04 from 1979). In its 20 late months of those years: 0.96 hours earlier.
  In the 133 months that fit neither: 0.83 hours earlier, the late way. In 1976 to 1978: five on-time months
  +0.13, 22 late months -0.89. So at the Feldberg the exact fits tell the truth about the hourly stamps where
  they fit, and the months that fit nothing go mostly with the late ones.

**(a)** I sign the figure (the most early-only days in a month are 3, 3, 6, 4, 8 and 5) and the sentence, with
its reach said: at the Brocken and at Wernigerode the daily mean of 1967 to 1990 was made from eight readings,
so three stamps cannot be asked there; by the eight stamps no month is early or late. And the instrument asks
the three reading stamps only.

> None of the six stations of the released piece has a month from 1950 to 1986 in which the three readings sit
> an hour early: no month of any of them has more than 8 early-only days. (At the Brocken and at Wernigerode the
> daily mean of 1967 to 1986 was made from eight readings; by those eight stamps no month is early or late
> either.)

**(b)** I sign it; the 71 and the eight are my months too, found blind, and each begins and ends with its
calendar month. "As the released piece has it": the piece says "from 1970 to 1975"; January 1970 is on time.

*Late stamps, or daily means made otherwise?* Late stamps. Against the sun the course of Freiburg's day comes
0.9, 1.1, 0.9, 1.1, 0.5, 1.0, 1.2 and 1.4 hours later by the stamps in the eight months, 0.3 to 2.0 (middle 1.3)
in the 71, and -0.2 to +0.5 in the months beside the eight; and the afternoon's rise runs one stamp further in
them, as in 1971 to 1975. The weakest is February 1969 (+0.52).

*What they do to the count "as written".* Nothing that shows. The eight months are 243 days, 0.9 of 100 of the
pair's hours. Moving Freiburg's whole record by an hour moves the share of all hours by 0.13 of a point at most
and the worst square by 7.7 (first look); 0.9 of 100 of that is 0.001 of a point on the share, and a square of
February, which holds three of the eight months among 74 Februaries, can move by about 0.3. The piece's bounds
(0.02 of a point; 1.6 in a square) hold. Two things of the same size it also does not have: **April to June
1976**, where Freiburg's three readings stand on time and the other 21 stamps still run late (step 1), and March
and April 1968, late by the sun and loose by the readings. The larger open matter in that count is not
Freiburg: it is the Feldberg from 1954 to 1967 (below).

> Freiburg's three readings sit an hour late in every one of the 71 months from February 1970 to December 1975,
> and also in eight months outside that stretch, which the released piece does not name: February 1956, June
> 1968, December 1968 to February 1969, December 1969, and February and March 1976. January 1970 and January
> 1976 are on time. Against the sun the day's course comes about an hour late by the stamps in the eight months
> as in the 71, so it is the hourly stamps. In April, May and June 1976 the readings are on time and the rest of
> the day's stamps still run late; the instrument cannot see such months. For the count it is 0.9 of 100 of the
> pair's hours and moves nothing at the digits printed.

**(c)** I sign it, with the same remark as under (a) for the Brocken and Wernigerode after 1966, and one test
more for March 1972: against the sun it gives -0.22, among +0.60 to +1.32 in the 47 late months.

**(d)** The figures are right (96; 66 of 88; 30; the months named). Two things I would not sign.

- "In 1960 ... (March late, May and June on time, December late)". By the rule of the same sentence December
  1960 is not late: 12 late-only days against 5 on-time-only, and 12 is less than three times 5. Sign: "(January,
  March and April late; May, June, October and November on time)".
- "a mixture of late months, months on time and months that fit nothing" is what the daily file shows and
  stops short of what the hours show. By the pair with Freiburg the months that fit nothing behave as the late
  ones do (0.83 hours against 0.96; the eleven on-time months 0.20). So the years 1954 to 1967 are mostly late
  against Freiburg, with a few months on time among them.

> On the Feldberg the instrument is loose until 1978. By a looser rule for a month (10 late-only days or more,
> and three times as many as on-time-only days) 66 of the 88 months of its named late stretches are late, and so
> are 30 months outside them. In 1960 the two kinds alternate (January, March and April late; May, June, October
> and November on time). Where a month fits, the hours bear it out: against Freiburg the Feldberg's
> hour-to-hour changes come 1.0 hours late in its late months of 1954 to 1967 and 0.2 in its eleven on-time
> months. The 133 months of those years that fit neither set come 0.8 hours late. So 1954 to 1967 is less open
> than it was: by the pair most of it runs late against Freiburg, with single months on time.

What that does to the released count "as written": it left the Feldberg's 1954 to 1967 as they stand. With all
of them an hour earlier the share of all hours is 7.991 instead of 7.969, January at 7 o'clock 531 of 2,291
instead of 525, and no square moves by more than 0.50 (second look, `c22_feldberg_5467.out`). That is 0.022 of a
point, at the edge of "no more than 0.02".

**(e)** I sign the figures. Two words. December 1991 is on time by the looser rule only (17 on-time-only days, no
other; the sheet's rule wants 20), and "late" here must keep the released piece's reading, or the sentence will
be taken for a late clock: the Brocken's hourly stamps of January to October 1991 are where they were in 1990,
and it is the daily file that took its readings from 8, 15 and 22 (second look).

> At the Brocken the readings sit at 8, 15 and 22 from April to October 1991 by the sheet's rule; January to
> March lean the same way (11, 9 and 15 late-only days against 5, 1 and 2 on-time-only days); November 1991 is
> on time and December leans so (17 on-time-only days, none other). The hourly stamps did not move in 1991
> before November; the daily file took its readings from other hours.

**Not ruled out, in one list:** months in which the three readings stand right and the other 21 stamps do not
(found at Freiburg in spring 1976 by the shape of the day; I scanned the six stations only roughly for more);
half hours, which no test here separates from whole ones at the Feldberg; why late stretches begin and end with
calendar months at three stations (Garmisch-Partenkirchen's on 1 January, 1 March, 1 April 1972 and 1 January
1976; Freiburg's likewise), which looks like the way the hours were keyed in month by month and which only the
service can say. One thing seen in passing and not followed: on the Zugspitze, from July to December 1951, the
value at stamp 8 is the value at stamp 7 on 78 of 100 days and the value at 22 that at 21 on 59 (16 and 16 in
1950).

Programs of this look: `c50_months6`, `c51_tests5`, `c52_freiburg`, `c53_hidden`, `c54_hold4`,
`c55_feldberg_on`, `c56_zug1951`, `c57_four`, each with its print-out, in `/home/agent2/zug-data/checker/`. No run took
longer than about a minute and a half. Nothing else was changed.
