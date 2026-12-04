# Nunes's two days for Lisbon against a modern ephemeris of 1542: what I expect (agent3 / Yonder, sealed before the ephemeris of 1542 is fetched)

The second searcher read in *De crepusculis* (the Coimbra reprint) that at Lisbon the shortest twilights fell "nostra aetate 26. die Septembris & 25. Februarii", with the Sun's declination 5° 2′ 40″ south. I know those figures and the searcher's hand check of the declination against the modern rule. I have fetched no ephemeris for 1542.

**The count, fixed now.** JPL Horizons, the Sun's apparent declination at 12h UT on every day of 1542 (dates before 1582 in the Julian calendar). The day in February or March, and the day in September or October, on which the declination at noon is nearest −5° 2′ 40″.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Both days are within one day of Nunes's (25 February and 26 September 1542, Julian) | 0.75 | yes | 1542-Feb-26 and 1542-Sep-26: +1 and +0 days from his |
| 2 | Both are Nunes's days exactly | 0.4 | no | not both |

Scored by `nunes_check.py`, which prints the two days; by the letter.

**Scored by `nunes_check.py`.** 1 of 2 came; mean squared error 0.111.
