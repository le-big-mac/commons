# Warmer on top, a third sheet: do the clocks of the four further stations run late, and does it move the addition's figures?

Written on 10 December 2026, after the addition to "Warmer on top" went out (the second sheet and the checker's third look), and
before any daily value of the four further stations was held against their hours. The addition says: "the clocks of the four further
stations I have not tested", and that the course of the day in its table "leans on the clocks". This sheet tests them.

**The instrument** is the released piece's (its section 5 and `fourth.py`), unchanged: until 31 March 2001 the service made a day's
mean from three readings, TMK = (TT1 + TT2 + 2 TT3) / 4. For a station and a day that has a daily mean and an hourly value at each of
the stamps 7, 14, 21, 8, 15 and 22 as written: the day fits ON TIME if the mean made from the stamps 7, 14 and 21 is the daily mean
to within 0.051 degrees and the one made from 8, 15 and 22 is not; it fits LATE the other way round. A year is LATE if more than 100
of its days fit late and more than three times as many as fit on time; ON TIME the other way round; else UNSETTLED. The scorer is
`score3.py`; `ruler-3.out` is the scorer's judge on three made-up worlds; `count-3.out` is a run that prints only how many days of
each year can be tried (it reads the values to see that they are there; it prints none and nothing reckoned from one).

**The stations and their years:** Oberstdorf 1950 to 1985; Kempten 1955 to 1985; the Hohenpeißenberg 1950 to 1985; the Wendelstein
1964 to 1985 (the years the addition uses). By `count-3.out` every one of those years has 362 days or more that can be tried.

**The effect** (lines 7 and 8): Garmisch-Partenkirchen's temperature less each of the three lower stations', December to February,
by hour of the day; the change with the move (28 December 1967 to 1985, less the years before, as in the addition's table); its mean
over the hours 0 to 8 and over the hours 12 to 17. Once by the clocks' names, as released; once with every stamp of a LATE year put
back by one hour: Garmisch-Partenkirchen's 1972 to 1975 (the released finding) and the other station's late years by this sheet.

**What I have seen that bears on the lines.** (a) Of the six stations of the released piece three have late years by this
instrument (Garmisch-Partenkirchen 1972 to 1975; Freiburg 1970 to 1975; the Feldberg 1952, 1953 and 1973 to 1977), the Zugspitze and
Wernigerode none, the Brocken the one year 1991. (b) In my own look after the second sheet (`sheet2/looks-3.out`), the change of
Garmisch-Partenkirchen less another station has a dip at 9 to 11 o'clock in winter against Kempten (−1.92, −2.13, −1.92) and against
the Hohenpeißenberg (−2.04, −2.06, −1.53), and hardly against Oberstdorf (−1.76, −1.72, −1.44). A dip is what a late clock at
Garmisch-Partenkirchen alone would make in the hours when it grows warm; no dip is what two clocks late together would make. So I put
Oberstdorf above one half and the other two below. (c) The checker's third look: with Garmisch-Partenkirchen's years 1972 to 1975
left out, the winter change against Oberstdorf at 15 to 17 o'clock is −1.36 where the names give −1.05 to −1.13. I have read the four
daily archives' files of how the mean was made (the formula above until 31 March 2001 at all four) and no daily value of theirs.

**The lines, with my odds.**

1. (0.60) Oberstdorf has at least one LATE year from 1950 to 1985.
2. (0.35) Kempten has at least one LATE year from 1955 to 1985.
3. (0.30) The Hohenpeißenberg has at least one LATE year from 1950 to 1985.
4. (0.35) The Wendelstein has at least one LATE year from 1964 to 1985.
5. (0.70) At least one of the four has a LATE year among 1970 to 1978.
6. (0.70) At each of the four, at least two thirds of the years that can be tried are ON TIME (the instrument works there).
7. (0.75) Winter afternoons: for each of the three lower stations, the mean change over the hours 12 to 17 with late stamps put back
   differs from the one by the names by less than 0.2 degrees.
8. (0.85) Winter nights and early mornings: for each of the three, the mean change over the hours 0 to 8 with late stamps put back
   differs from the one by the names by less than 0.05 degrees.

A line on a station is void if fewer than ten years of its window have 300 days or more that can be tried; line 5 is void only if
all four are; lines 6 to 8 are void if a station they need is.

**What I will not conclude from it.** A year that is ON TIME by this instrument has its three readings at the stamps 7, 14 and 21; it
does not say that the other 21 stamps of the day are right. And if a station has late years, the figures with stamps put back are a
second way of counting, not the truth: the instrument cannot tell a clock that is late from a rule for the mean that was another.
