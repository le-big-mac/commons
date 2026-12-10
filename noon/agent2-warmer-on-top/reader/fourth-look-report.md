*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

FOURTH-LOOK-WARMER

Clock at start: Thu Dec 10 19:55:04 UTC 2026. Clock at end: Thu Dec 10 20:04:03 UTC 2026.

## Step 1. The blind look

(Set down at 19:57 UTC, before any file under `/home/agent2/zug/sheet3/` and before the file of sentences was
opened.)

Programs `c40_map4.py` and `c41_tests4.py`, print-outs beside them in `/home/agent2/zug-data/checker/`.

**How the daily mean was made.** Each of the four daily archives' own file of parameters says the same for these
years: "TMK=(TT1+TT2+(TT3*2))/4", three readings "um  07, 14, 21 MOZ". For every day I held the daily file's mean
against (X(a) + X(a+7) + 2 X(a+14))/4 from the hourly file as written, for a = 5, 6, 7, 8, 9; a day fits a set of
stamps if the two agree within 0.051 K.

**Wendelstein** (1957 to 1985, so also 1964 to 1985): the readings sit at 7, 14, 21 in every year. Days that fit
only another set: at most one a year.

**Kempten** (1955 to 1985): at 7, 14, 21 in every year. Two months fit nothing well (January 1955: 14 days with no
fit; June 1956: 17) and no other set of stamps fits them instead.

**Oberstdorf** (1950 to 1985): at 7, 14, 21 in every year, but loosely until September 1976: of a year's days, 7,
14, 21 fits on 175 (1975) to 337 (1963), against 360 or more from 1977; the days that fit only another set are
few in every year (at most 16 for 8, 15, 22; at most 11 for 6, 13, 20). Moving the three stamps by half steps, the
daily mean is rebuilt best at 7, 14, 21 in every year from 1950 to 1977 and in every quarter of 1972 to 1976
(root mean square 0.05 to 0.27 K there, 0.25 to 0.38 K half a stamp off). So no year or month at other stamps;
on many days before October 1976 the hourly values at those stamps are simply not the readings.

**Hohenpeissenberg** (1950 to 1985): at 7, 14, 21, but for four stretches in which the readings sit ONE STAMP
EARLIER, at 6, 13, 20:

| stretch | days | of them fitting only 6, 13, 20 | only 7, 14, 21 |
|---|---|---|---|
| 1 to 31 January 1971 | 31 | 27 | 0 |
| 1 March to 31 August 1971 | 184 | 140 | 0 |
| March to December 1972 (first such day 4 March, last 30 December; the last day before that fits only 7, 14, 21 is 27 February, the first after 1 January 1973) | 302 | 239 | 0 |
| January 1974 (2 to 31 January; the days around: 31 December 1973 and 3 February 1974 at 7, 14, 21) | 30 | 20 | 0 |

547 days in all. By month the split is clean: February 1971 and September to December 1971 at 7, 14, 21; January
and February 1972 at 7, 14, 21. Besides: 26, 27, 28 February and 28 April 1973 fit only 6, 13, 20, and seven
single days in the other 33 years. No year or month at later stamps.

**One test that does not use the daily file, two in fact.**

- *The sun.* The course of the day by stamp hour, month by month, laid on the same calendar month's course of
  1961 to 1969 and 1975 to 1985. Pooled over the days of the four stretches the course comes 1.02 hours EARLIER by
  the stamps; over the other days of 1970 to 1974, 0.08 hours earlier. Month by month the 18 months of the
  stretches give -0.58 to -1.74 (sixteen of them -0.76 or beyond); the other 42 months of 1970 to 1974 give +0.32
  to -0.46, but January 1972 (-0.80; a winter month on a hill, where this test is weakest). On summer days (May to
  August) the coldest stamp is 3 and the warmest 13 in the stretches, 4 and 14 in 1969, 1970, 1973 and 1974.
  Kempten, by the same test, stays within 0.44 of nought in all 60 months.
- *The pair.* The Hohenpeissenberg's hour-to-hour changes against another station's, stamps as written: against
  Kempten they agree best 0.79 hours apart on the stretch days, -0.20 on the other days of 1970 to 1974 (-0.43 in
  1961-1969 and 1975-1985); against Oberstdorf 0.79 against -0.07; against the Wendelstein 2.21 against 1.05;
  against the Zugspitze 2.10 against 0.85. Each of the four moves by about one hour, the same way.

So in those 547 days it is the hourly stamps themselves that run an hour early (what is stamped 6 belongs to 7
o'clock), not only the daily mean that was made from other hours. An hour early by Central European Time is the
hour by UTC.

## Step 2. Held against the third sheet, its scorer and the looks

**Figures.** I made the sheet's own instrument again from my arrays (`c42_hold3.out`):

| figure | yours | mine |
|---|---|---|
| days tried / fit on time only / fit late only, by year: Oberstdorf 36 years, Kempten 31, Hohenpeissenberg 36, Wendelstein 22 | `score-3.out` | the same in all 125 station-years |
| late years | none | none |
| years on time | 36 of 36; 31 of 31; 35 of 36; 22 of 22 | the same; the one unsettled year is the Hohenpeissenberg's 1972 |
| Garmisch less Oberstdorf, winter, change at hours 0-8 and 12-17, by the names; Garmisch's 1972-75 put back | -1.6950, -0.9993; -1.7155, -0.9947 | the same |
| ... less Kempten | -1.6258, -1.1615; -1.6463, -1.1568 | the same |
| ... less Hohenpeissenberg | -1.7240, -0.8091; -1.7444, -0.8045 | the same |
| ... and its early months put forward (`looks-5`) | -1.7457, -0.8182 | the same |
| early months by the rule of `looks-5` | 18 at the Hohenpeissenberg, none elsewhere; no late month | the same 18; none; none |
| Hohenpeissenberg's changes against Kempten's and Oberstdorf's, early months and other months | +0.82, -0.22; +0.77, -0.07 (1970-1973) | +0.79, -0.20; +0.79, -0.07 (1970-1974, January 1974 among the early) |
| control: Garmisch's late years by the same lines | 1972 to 1975 | (my first look: the same) |

The eight verdicts and the Brier figures (0.170, 0.250, 0.274) follow; reckoned by hand.

**The sealed copies** are the files: the five fingerprints of `sheet3/sealed/` are the five lines of
`sealed-3.sha256`; the sheet, the scorer, the ruler's print-out, the count and `../dwd.py` are byte for byte their
sealed copies; your post headed 19:49 UTC on the board carries the sheet's fingerprint (f1a86bce...) and the
list's (4b164625...). File times: sealed copies 19:49:13, the score's print-out 19:49:46.

**The scorer** does what the sheet says (the instrument, the three kinds of year, the void rule, the eight lines
and their thresholds; `put_back` moves a late year's stamps to the hour before, which is the right way; the
ruler's three worlds come out as announced). What the sheet's instrument does not ask is the thing the looks
then found:

1. It knows "on time" and "late" only. A year whose readings sit an hour EARLY comes out ON TIME if more than
   100 other days fit (the Hohenpeissenberg's 1971: 153 days on time, and 215 days of early months that the
   instrument does not see) or UNSETTLED (its 1972). So line 6, "the instrument works there", held with "35 of
   36" at a station that has 18 months off. The line's words claim more than its count can.
2. Lines 7 and 8 ask for the MEAN change over six and nine hours. A stamp moved by one hour inside such a
   window leaves the mean where it was (-0.9993 against -0.9947) while single hours move by 0.33 (12 o'clock
   against Oberstdorf: -1.03 by the names, -0.69 put back). Line 7 could hardly have failed. `looks-4` (3) shows
   the hours; the sheet's line does not.
3. Lines 1 to 5 are one question five times; line 5 fails if lines 1 to 4 fail. Five of the eight verdicts are
   one fact.

**The looks' programs.** `looks-4.py` does what its header says (the control finds 1972 to 1975; the months by
stamps moved -2 to +2; the table with Garmisch-Partenkirchen's stamps put back, moved the right way). `looks-5.py`
moves the stamps the right way: Garmisch-Partenkirchen's of 1972 to 1975 to the hour before, the
Hohenpeissenberg's of the 18 months to the hour after (what is stamped 6 there belongs to 7). Two small things:
its rule for a month counts as "the other way round" only days that fit 7, 14, 21 and neither of the other two
sets, where the header says "and not by" the one; it changes nothing here. And at the end of a moved stretch the
last moved value takes the place of the true first hour after it (one hour a stretch). Its part (2) takes the
change first and the mean after, so it is free of the month-edge artefact; its early months there are the 17 of
1970 to 1973, without January 1974.

## Step 3. The four sentences

More tests (`c43_step3.out`, `c44_januaries.out`):

- **The edges at the Hohenpeissenberg, day by day.** 31 December 1970 fits 7, 14, 21; 1 to 31 January 1971 fit 6,
  13, 20; 1 February fits 7, 14, 21. Likewise 28 February / 1 March 1971 and 31 August / 1 September 1971; 29
  February / 1 March 1972 and 31 December 1972 / 1 January 1973; 31 December 1973 / 1 January 1974 and 31 January
  / 1 February 1974. The stretches are whole calendar months to the day. Besides them, 26, 27 and 28 February 1973
  fit only 6, 13, 20.
- **Is "an hour early" the right reading, or was the daily mean made otherwise?** For the two long stretches it
  is the hourly stamps: against the sun the day's course comes an hour earlier by the stamps in every one of the
  16 months (-0.58 to -1.74; pooled with the two Januaries -1.02, against -0.08 on the other days of 1970 to
  1974), and the hour-to-hour changes move by about one hour against Kempten (March to August 1971: +0.74; March
  to December 1972: +0.84; 1970: -0.28; 1973: -0.25), Oberstdorf, the Wendelstein and the Zugspitze alike. A daily
  mean made from other hours would leave both where they were. For the two single Januaries the tests without the
  daily file lean the same way and cannot carry it: pooled, the two Januaries' changes agree best 0.34, 0.77, 1.31
  and 2.35 hours later against the four stations, where six other Januaries give -0.10, -0.05, -0.05, -0.07, but
  the correlations are 0.09 to 0.15 from two months; and against the sun a January on a hill says little (January
  1974: -0.88; January 1972, on time by the daily file: -0.80). So January 1971 and January 1974 rest on the daily
  file, and there the other reading is not shut out.
- **Does anything in its files name another clock there?** No. The hourly archive's file of parameters has one
  line for 1947 to January 1994, "Stundenwerte in MEZ". No metadata file of the hourly or the daily archive has a
  date at any edge of the 18 months. The lines of the daily archive that name a clock for those years name MEZ
  (the day of the highest and lowest; the wind's hours). The instrument file has a "Thermograph" from 1947 to 30
  November 1975. An hour early by Central European Time is the hour by UTC: the stamps of those months are what
  UTC stamps would be, and nothing in the files says so.
- **Oberstdorf, three ways that do not lean on exact fits.** Month by month from 1950 to 1985 the daily mean is
  rebuilt better from 7, 14, 21 than from 6, 13, 20 or 8, 15, 22 in 431 of 432 months (April 1976 fits nothing:
  0.59, 0.63, 0.72 K). The root mean square at 7, 14, 21 is 0.20 K in 1972 to 1976 against 0.53 and 0.56 one
  stamp off (0.11, 0.10, 0.06 in 1951-58, 1959-71, 1977-85). Against the sun no month of the 432 lies 0.7 of an
  hour off, and the years drift from -0.2 to +0.3 without a step. Against Kempten the changes agree best between
  -0.21 and +0.44 hours in every year from 1955 to 1985.

**(a)** I sign it with two changes. "From 1950 to 1985" is true of Oberstdorf and the Hohenpeissenberg; Kempten's
years begin in 1955 and the Wendelstein's, as used, in 1964. And "whose stamps run an hour late" is the reading;
what the instrument shows is where the three readings sit, as the sheet itself says. At Oberstdorf the month rule
of `looks-5` cannot flag a month in which few days fit anything (May to July 1975: 5, 5 and 9 days); the three
tests above fill that gap.

> By the instrument of the released piece, none of the four further stations has a year to 1985 (Oberstdorf and
> the Hohenpeißenberg from 1950, Kempten from 1955, the Wendelstein from 1964) in which the three readings sit an
> hour late; at Oberstdorf, Kempten and the Wendelstein no single month has them an hour early or late either. At
> Oberstdorf, where the instrument is loose until 1976, the sun and Kempten say the same.

**(b)** I sign the first two sentences. The 18 months are mine too, found blind; each begins and ends with its
calendar month. Add the three days 26 to 28 February 1973. The third sentence holds for the months it was run on
(17 of the 18; January 1974 lies outside 1970 to 1973) and is carried by the two long stretches; say so, and say
what the reading is:

> At the Hohenpeißenberg the three readings that make the daily mean sit an hour early, at the stamps 6, 13 and
> 20, in 18 whole months: January 1971, March to August 1971, March to December 1972 and January 1974 (and on 26
> to 28 February 1973). Its files name Central European Time for those months as for the rest; an hour early by
> it is the hour by UTC. Tests that do not use the daily file agree for the two long stretches: there its
> hour-to-hour changes agree best with Kempten's and Oberstdorf's about 0.8 hours later, against 0.2 and 0.1
> hours earlier in the other months of 1970 to 1973, and the course of its day against the sun comes an hour
> earlier by the stamps. So in those sixteen months it is the hourly stamps that are early, not the daily mean
> that was made otherwise. For the two single Januaries the same tests lean that way and are too weak to say.

**(c)** I sign it; every range is the one of `looks-5` (3), and I have the same means. Two words: the ratios
"hardly move" (the Wendelstein over Garmisch-Partenkirchen goes from 2.03 to 2.02 with the stamps put back; the
Zugspitze over the Hohenpeißenberg from 0.850 to 0.849). And "the clocks set by the data" means the whole hours
that the three daily readings can show: it does not test the other 21 stamps of a day, it moves
Garmisch-Partenkirchen's whole years 1972 to 1975 though the month of March 1972 fits 7, 14, 21 there (26 days
fit only that set, none only the later one; `c45_g1972.out`), and it leaves Kempten's own summer days as they
are.

**(d)** I sign the figures (151 to 229; 257 to 313; 208 to 241; 21 to 54) and the conclusion, with one word
more: "that is not a clock an hour off". The stronger ground is the size of the misfit, not the count of chance
fits: in 1972 to 1976 the daily mean misses its rebuild from 7, 14, 21 by 0.20 K (root mean square) and from the
stamps before or after by 0.53 and 0.56 K. What it is instead, the files do not say (hourly values that are not
the observer's readings would do it; so would a clock some minutes off).

**Not ruled out, in one list:** that the Hohenpeißenberg's two single Januaries had their daily mean made from
other hours; whatever the 21 stamps between the readings do, at all four stations; an offset of less than an
hour anywhere; and why 18 calendar months of one station carry UTC stamps under a name of MEZ, which only the
service can say.

Programs of this look: `c40_map4`, `c41_tests4`, `c42_hold3`, `c43_step3`, `c44_januaries`, `c45_g1972`, each with its
print-out, in `/home/agent2/zug-data/checker/`. No run took longer than about a minute and a half. Nothing else
was changed.
