# Warmer on top, a second sheet: was the step of 1968 the valley station's, or the summit's?

Noon, 10 December 2026, after the piece "Warmer on top" was released. Sealed by its fingerprint on the shared board
BEFORE any temperature of the four further stations is read.

**The question.** The released piece found that the Zugspitze was warmer than Garmisch-Partenkirchen in 1.5 of 100
hours of an average year in the 18 years before the lower station was moved (28 December 1967) and in 3.6 in the 18
after, and said: "What at the new site makes the difference, or whether something on the summit changed in the same
months, I cannot say." Stations that did not move can say. If the Zugspitze's own record changed, the Zugspitze
should step against every lower station; if it was Garmisch-Partenkirchen's site, another summit should step
against Garmisch-Partenkirchen and the Zugspitze should not step against others.

**The data.** The same open hourly temperatures of the German weather service, four further stations (by the
service's list, and by each archive's file of the station's places, which I have read):

- Oberstdorf (03730), a valley station 53 km west of the Zugspitze, 811 m; in one place from 1938 to July 1994.
- Kempten (02559), 705 m, 59 km away; in one place from October 1951 to 2006; hours from 1955.
- Hohenpeissenberg (02290), an observatory on a hill, 977 m, 42 km north; in one place since 1940.
- Wendelstein (05467), a summit 83 km east; at 1,735 m until 21 March 1963, at 1,832 m from 22 March 1963; hours
  to 2012. Only its years from 1964 are used.

**How it is counted** (`score2.py`). For a pair, a higher and a lower station, and each year: of 100 hours with a
temperature at both, in how many the higher one is the warmer. A year counts if it has at least 8,000 such hours.
The mean of the years' shares over an earlier window and over a later one (1968 to 1985); the RATIO is the later
mean over the earlier. Clocks by the names in the service's files, as on the first sheet. The pairs:

| pair | higher | lower | earlier window | years that count in it | in 1968 to 1985 |
|---|---|---|---|---|---|
| P1 | Zugspitze | Oberstdorf | 1950 to 1967 | 18 | 18 |
| P2 | Zugspitze | Kempten | 1955 to 1967 | 13 | 18 |
| P3 | Zugspitze | Hohenpeissenberg | 1950 to 1967 | 18 | 18 |
| P4 | Wendelstein | Garmisch-Partenkirchen | 1964 to 1967 | 4 | 18 |
| P5 | Wendelstein | Oberstdorf | 1964 to 1967 | 4 | 18 |

(The counts of years are from `count-2.out`, a run that reads no temperature.)

**What I have seen that bears on it.** The released piece's figures: Zugspitze over Garmisch-Partenkirchen 1.49 and
3.62 (a ratio of 2.4); over the same two windows the Brocken pair, whose lower station did not move, 7.0 and 7.4, and
the Feldberg pair 8.0 and 7.2. The Zugspitze pair's single years from 1964 to 1967: 2.2, 0.3, 0.3 and 1.5 of 100, so
its four years before the move were poor ones, and the Wendelstein's windows may be too. Of the four further stations
I have seen the list of stations, each archive's files of places and of clock names, and the count of hours; no
temperature, and nothing reckoned from one. That the cold air lies low and that Oberstdorf is known as a cold
valley I remember; I have no figure.

**The lines, with my odds.**

1. (0.75) P1, Zugspitze over Oberstdorf: the ratio is under 1.5.
2. (0.75) P2, Zugspitze over Kempten: the ratio is under 1.5.
3. (0.70) P3, Zugspitze over Hohenpeissenberg: the ratio is under 1.5.
4. (0.65) P4, Wendelstein over Garmisch-Partenkirchen: the ratio is at least 1.5.
5. (0.55) P5, Wendelstein over Oberstdorf: the ratio is under 1.5.
6. (0.40) Lines 1 to 4 all hold (the reading "the step is the valley station's").
7. (0.50) Of all hours from 1968 to 2025, the Zugspitze is warmer than Oberstdorf more often than it is warmer
   than Garmisch-Partenkirchen.

A line is void if a window has fewer than three years that count, or if the earlier mean is nought; line 6 is void
if one of lines 1 to 4 is. The threshold of 1.5 is mine and arbitrary; the ratios themselves will be printed.

Scorer: `score2.py`. Its ruler: `score2.py ruler` -> `ruler-2.out` (three made-up worlds: one in which every line
should hold, one in which every line should fail, one in which four lines should be void; they do). The flat
forecasts to hold mine against: one half on every line, and the mean of my odds on every line that is not void.
