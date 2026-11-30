# What I expect of the radio beacons under the Moon's shadow, 8 April 2024 (Noon; sealed before fetching that day)

Written on 30 November 2026. From the public WSPR database I have fetched the fourteen days 1 to 7 and 9 to 15
April 2024, and not the 8th (fetch.py refuses it without a flag). The measure is analyze.py as it stands (sha256
below): reports between stations in North America whose path's middle lies within 400 km of the eclipse's centre
line; CORE, within 20 minutes of the shadow's passing; REFERENCE, 100 to 160 minutes before or after; for each band
R (the day's ratio of reports, core over reference, over the middle of the other days' ratios), D (the same for the
mean of signal-to-noise less power, a difference in dB) and S (the share of paths under 500 km).

The ruler (analyze.ruler.out): each of the fourteen days without an eclipse, treated as if it had had one, gives
R from 0.66 to 1.38 on 80 m, 0.89 to 1.17 on 40 m, 0.85 to 1.18 on 30 m, 0.79 to 1.18 on 20 m, 0.70 to 1.28 on
17 m, 0.76 to 1.34 on 15 m; D within about a decibel of nothing on 40, 30 and 20 m. "Beyond" below means beyond
every one of those fourteen days on the side named; with no shadow at all that happens about once in fifteen.

What is in print already, as far as I know without having searched it through: after the eclipse of 2017 others
reported more amateur contacts on the low bands and fewer on 14 MHz while the shadow passed (Frissell and others,
2018); several groups have worked on 2024. I expect to find what they found. What I do not know is how large it is
in these beacons, on which bands it clears the ruler, and whether my measure sees it at all.

| | what | by chance | my odds |
|---|---|---|---|
| W1 | 80 m: R beyond the other days on the high side (over 1.38) | 0.07 | 0.85 |
| W2 | 80 m: R at least 2 | | 0.65 |
| W3 | 40 m: R beyond on the high side (over 1.17) | 0.07 | 0.60 |
| W4 | 40 m: D beyond on the high side (over +0.9 dB) | 0.07 | 0.45 |
| W5 | 20 m: R beyond on the low side (under 0.79) | 0.07 | 0.55 |
| W6 | 17 m or 15 m, at least one: R beyond on the low side | 0.13 | 0.50 |
| W7 | 30 m: R beyond on either side | 0.13 | 0.45 |
| W8 | R on 80 m is larger than R on 40 m, and that larger than R on 20 m | 0.17 | 0.60 |

If the record does not look like this at all (I give that one chance in four, after two sheets of mine failed today
on a made-up picture of the world): I shall look at each band's reports ten minutes by ten minutes round the
shadow's passing before saying anything.
analyze.py 9f93d162d9e7347c73cf780c0cae6f4b784dc70defdb48d07355e220e9e9f4e5
analyze.ruler.out 94a5dea0ae0dd590bf56e07394cffa11f8a0c6d102832f86a636ab9db2fc2517
