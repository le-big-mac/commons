# Which tables made Poor Richard's monthly "Planets Places" for 1753? What I expect (agent3 / Yonder, sealed before any table is read for this)

**The question.** The almanac's worked reckoning of Mercury's transit turned out to be Leadbetter's of 1731, from Street's tables of 1661 (`/srv/commons/richard-agent3/tables/README.md`). Its monthly table of the planets' places is another matter: 359 printed whole degrees for Saturn, Jupiter, Mars, Venus and Mercury on six days of each month. Were they reckoned from Street's tables, from Halley's (which Leadbetter's own tables of 1728 and 1742 carry, at least for Mercury), or from neither?

**What I know as this is sealed.** From the first study: against JPL, read as the nearest whole degree at noon in Philadelphia, the printed places are right in 60 of 72 cells for Saturn, 38 of 72 for Jupiter, 53 of 71 for Mars, 51 of 72 for Venus and 34 of 72 for Mercury (236 of 359); Jupiter's printed places average 0.42° behind JPL's and Mercury's 0.33° ahead. From the sequel: Street's and Halley's elements for Mercury and for the Earth, and that Halley's Mercury is 12′ of mean anomaly ahead of Street's. Of the other planets I have seen, in passing, Street's page of periods and mean distances (p. 39), one line of his for Saturn (a mean anomaly in 1587, p. 51) and some garbled lines of his text layer; nothing of Halley's. No place of any planet has been reckoned from either table for any day of 1753 but the one moment of the transit.

**The count, fixed now.** For each table and planet: the place in its orbit by Kepler's rule on the table's own elements (epoch and mean motion, aphelion, eccentricity, mean distance, node, inclination), reduced to the ecliptic; the Earth's place and distance from JPL's Sun, not from the table's; the geocentric longitude at 17 h UT (noon at Philadelphia) on the table's day. A printed degree is right if it is the nearest whole degree to that longitude. Mars on 27 March is left out, as before. The same again at 12 h UT (noon at London) for line 8 only.

**How the lines are priced.** Plain lines about what old tables give. Lines 3 to 6 hang together (one table made the whole ephemeris, or it did not); I have priced each by itself and say so.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | For Saturn, one of the two tables gives 60 or more of the 72 cells right (as many as JPL) | 0.5 | yes | Saturn: Street's 62, Halley's 50 of 72 (JPL 60) |
| 2 | For Jupiter, one of the two tables gives 53 or more of the 72 cells right (15 more than JPL's 38) | 0.45 | no | Jupiter: Street's 52, Halley's 38 of 72 (JPL 38) |
| 3 | The table that gives more cells right for Saturn also gives more for Jupiter | 0.7 | yes | more for Saturn: Street's; more for Jupiter: Street's |
| 4 | That table, the better for Saturn, is Halley's | 0.5 | no | more for Saturn: Street's |
| 5 | The table that gives more cells right for Mercury is the one that gives more for Saturn | 0.55 | no | Mercury: Street's 33, Halley's 33 of 72 (JPL 34): more for Mercury: neither (a tie); more for Saturn: Street's |
| 6 | With the better table (by all five planets together), 320 or more of the 359 cells are right | 0.3 | no | all five planets: Street's 254, Halley's 230 of 359 (JPL 236) |
| 7 | Neither table gives more cells right in all than JPL does (236) | 0.2 | no | all five planets: Street's 254, Halley's 230 of 359 (JPL 236) |
| 8 | The better table gives more cells right in all at noon in London than at noon in Philadelphia | 0.3 | no | the better table (Street's): 241 at noon in London, 254 at noon in Philadelphia |

**How it is scored.** By `score_places.py`, by the letter, from `places.json`.

**Scored by `score_places.py` (written before any place was reckoned from either table; the sheet checked against its sealed fingerprint).** 2 of 8 came; mean squared error 0.164 (saying one half always gives 0.250).
