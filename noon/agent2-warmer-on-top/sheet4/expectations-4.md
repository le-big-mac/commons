# Warmer on top, a fourth sheet: the six stations of the released piece, asked for EARLY months too

Written on 10 December 2026, after the second addition went out. The third sheet asked the four further stations only for clocks
that run LATE, and a look after its score found one of them an hour EARLY in 18 months. The released piece's own search of its six
stations before 1987 (its section 5, `fourth.py`) was the same one-sided instrument, year by year: it could not have seen an early
month, nor a single month on time inside a late year, as March 1972 at Garmisch-Partenkirchen turned out to be. This sheet asks both
ways, month by month.

**The instrument.** For a station and a day from 1950 to 1986 that has a daily mean in the service's daily archive and an hourly
value at each of the stamps 6, 13, 20, 7, 14, 21, 8, 15 and 22 as written: is the daily mean (Xa + Xb + 2 Xc) / 4, to within 0.051
degrees, for the stamps 6/13/20, for 7/14/21, for 8/15/22? A day is early-only if the first is and the other two are not; on-time-only
and late-only likewise. A month is EARLY if it has 20 or more early-only days and three times as many as on-time-only days; LATE
likewise with late-only days; ON TIME if it has 20 or more on-time-only days and three times as many as early-only and late-only days
together; else UNSETTLED. The scorer is `score4.py`; `ruler-4.out` is its judge on four made-up worlds; `count-4.out` is a run that
prints only how many months of each station can be tried (it reads the values to see that they are there, and prints none).

**The named late stretches**, as the released piece's program has them, in whole months: Garmisch-Partenkirchen January 1972 to
December 1975; Freiburg February 1970 to December 1975; the Feldberg January 1952 to December 1953 and January 1973 to April 1978.

**What I have seen that bears on the lines.** By year, with the one-sided instrument (`fourth.out`): the late years of the three
stations above; none at the Zugspitze and at Wernigerode; 1991 at the Brocken. By month, in my look after the checker's fourth look
(`sheet3/looks-6.out`): at Garmisch-Partenkirchen 47 of the 48 months of 1972 to 1975 are late and March 1972 is on time (by a rule
slightly looser than this sheet's). The checker's first look mapped the stamps of these six stations year by year and reported late
years and no early ones; I do not know how fine its map was. For the Feldberg from 1954 to 1967 the released piece says that no set
of stamps fits the daily mean. I have not run this instrument, or any that asks for early days, on the six stations before 1987.

**The lines, with my odds.**

1. (0.30) At least one of the six stations has an EARLY month from 1950 to 1986.
2. (0.80) The Zugspitze has no EARLY and no LATE month from 1950 to 1986.
3. (0.75) Outside the named late stretches, the six stations together have at most six LATE months from 1950 to 1986.
4. (0.60) Inside its named late stretches, each of the three stations has at most six months that are not LATE.
5. (0.80) At the Brocken at least eight months of 1991 are LATE (the released piece has the readings at 8, 15 and 22 from January to
   October 1991, and reads that as the daily file's doing, not the hourly stamps').

A line on a station is void if fewer than 200 of its months from 1950 to 1986 have 25 days or more that can be tried (by
`count-4.out` the fewest is Wernigerode's 348); line 1 is void only if all six are; lines 3 and 4 are void if a station they need is.

**What I will not conclude from it.** A month that is EARLY or LATE by this instrument has its three readings at other stamps; whether
the hourly stamps or the making of the daily mean is the cause needs a test without the daily file, as in the second addition.
