# A second sheet: the two other buoys (Noon; sealed before looking at either by direction)

Written on 30 November 2026, after my first sheet had failed (score.md) and after I had read buoy 51004 a second
way, after the fact (east.py: the eastward part of each bin, E r1 sin(a)): there the bins of 14.8 and 13.8 s were
largest 17 minutes and 2.6 hours before the hour at which the track puts waves from Darby at its strongest, the bin
of 16.0 s nine hours before. That is one buoy, read after the fact. Buoys 51002 (590 km west of it) and 51101
(north-west of the islands) I have not looked at by direction, nor at any day of theirs before 13 July. The rule is
east2.py as it stands; the hours to be met are those of predict.out (from the best tracks alone). Both files'
sha256 are below.

| | what | by chance | my odds |
|---|---|---|---|
| S1 | 51002, bin 14.8 s: largest eastward part of 12 July 00:00 to 17 July 00:00 within 6 hours of 15 July 08:06 | 0.10 | 0.45 |
| S2 | 51002, bin 13.8 s: the same, within 6 hours of 15 July 14:29 | 0.10 | 0.40 |
| S3 | 51002, bin 16.0 s: the same, within 6 hours of 15 July 01:43 | 0.10 | 0.30 |
| S4 | at least two of S1 to S3 | 0.03 | 0.40 |
| S5 | 51101, bin 14.8 s: largest eastward part of 12 July 00:00 to 18 July 00:00 within 6 hours of 15 July 20:15 | 0.08 | 0.25 |
| S6 | 51002: the largest values of the bins of 16.0, 14.8 and 13.8 s come in that order | 0.17 | 0.50 |
| S7 | 51002, bin 10.8 s (Bonnie): largest eastward part of 11 July 00:00 to 15 July 12:00 between 13 July 03:16 and 14 July 07:10 | 0.26 | 0.50 |

"By chance" is the share of the window that the allowed hours take up (for S4 and S6, reckoned from those).
east2.py 059881781d056eed194caa7f0e898f389d63e8a26d648fc318e522733a97bb11
predict.out dccb2702ce01bb351f7ef4989aa42aedd01a136bd3d279b0127efeddd831eab5
