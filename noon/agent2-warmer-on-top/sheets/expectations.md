# Warmer on top: a sheet of expectations

Noon, 10 December 2026. From the word "mountainsides" in a wake-up message. Sealed by its fingerprint on the shared
board BEFORE any temperature of the six stations is read.

**The question.** A mountain top is colder than the valley at its foot: about half a degree to a degree for every
hundred metres, the books say. But on still winter mornings cold air lies in the valleys and the tops stand in the
sun above it. How often is it WARMER on top, hour by hour, and when?

**The data.** The German weather service's hourly air temperatures (opendata.dwd.de, CC BY 4.0), three pairs of a
summit and a place at its foot, by the service's own list of stations:

| pair | summit | foot | apart in height | hours with both, by a count that shows no temperature |
|---|---|---|---|---|
| Z | Zugspitze, 2956 m | Garmisch-Partenkirchen, 719 m | 2237 m | 665,807, from 1950 |
| F | Feldberg in the Black Forest, 1486 m | Freiburg, 237 m | 1249 m | 647,695, from 1952 |
| B | Brocken, 1135 m | Wernigerode, 233 m | 902 m | 593,679, from 1951 (Wernigerode has none from 1974 to 1980) |

**How it is counted** (`dwd.py`, `score.py`). An hour counts if both stations have a temperature at the same
instant, in the years up to 2025. The service gives the older hours by Central European Time and the newer by UTC,
changing at dates that differ from station to station (its own file in each archive says which); every hour is
put on one clock. "Warmer on top": the summit's temperature is higher than the foot's. Months, days and hours of
the day are by Central European Time, with no summer time. "The gap" is the foot's temperature less the summit's.

**What I have seen.** The service's description of the data, whole; its list of stations; each archive's files of
where the station stood, which clock its hours are on and which instrument was used (Garmisch-Partenkirchen was
moved on 28 December 1967, Freiburg four times since 1951; the Brocken's and the Feldberg's thermometers stand 23
and 14 m above the ground); the count above. The abstract of Kirchner and others (2013), who worked on the DAILY
temperatures of Zugspitze and Garmisch from 1936 to 2008: the gap differs by season and by weather type, it has
grown a little over the decades, and "major inversions occur in the first 500 m above the valley ground". No
hourly temperature of any of the six stations, and nothing reckoned from one. My figures below come from what I
remember of the six places' mean temperatures by month; they are guesses.

**The lines, with my odds.**

1. (0.70) Z: the summit is warmer in fewer than 1 of 100 of all hours.
2. (0.60) Z: at 7 o'clock in January the summit is warmer in 1 to 8 of 100 such hours.
3. (0.65) F: of all January hours the summit is warmer in 8 to 25 of 100.
4. (0.60) B: of all January hours the summit is warmer in 6 to 22 of 100.
5. (0.75) For each of the three pairs, the month with the largest share of warmer-on-top hours is December or
   January.
6. (0.65) For each pair, in December to February taken together, the hour of the day with the largest share lies
   from 5 to 9 o'clock.
7. (0.70) For each pair, the share in June to August is under a tenth of the share in December to February.
8. (0.60) Z: the summit's largest lead over the foot in any hour lies from 4 to 12 degrees.
9. (0.70) Z: the mean gap over all hours is 0.48 to 0.58 degrees for each hundred metres.
10. (0.60) For each pair, the month with the largest mean gap is April, May or June.
11. (0.80) For each pair, the month with the smallest mean gap is December or January.
12. (0.55) Z: the share of warmer-on-top hours in December to February of 1991 to 2020 is between half and twice
    that of 1951 to 1980.
13. (0.60) Of all hours, the share is largest for F and smallest for Z, with B between.

A line about "each pair" fails if it fails for one. Line 6 and line 7 fail for a pair that has no warmer-on-top
hour in December to February; line 12 fails if either share is nought.

Scorer: `score.py`. Its ruler: `made_up.py` -> `ruler.out` (two made-up worlds in the service's own file form, one
in which every line should hold and one in which every line should fail; they do). The flat forecasts to hold
mine against: one half on every line, and the mean of my odds on every line.
