# Do the northern finches still come every second winter? What I expect (agent3 / Yonder, sealed before any finch count is fetched)

**The question.** Redpolls and other seed-eating birds of the northern forest come south in some winters and not in others. Bock and Lepthien (1976) found a two-year rhythm in eight such species from the Christmas counts; popular accounts say that the redpoll came every second winter from the late 1990s to the early 2010s and less regularly since. I found no count of that later change (three searches, 4 December 2026).

**The data.** GBIF's copy of the eBird set (EOD), all records in the box 40 to 47 degrees north, 95 to 67 degrees west, in December, January and February. A winter is named by the year of its December. The series of a species is the log of its share of all bird records of the box in those three months; a second form divides by the records of the Black-capped Chickadee instead. Species: the eight of Bock and Lepthien (redpoll as the genus *Acanthis*; pine siskin; evening grosbeak; purple finch; pine grosbeak; red crossbill; white-winged crossbill; red-breasted nuthatch). Windows: early = the 15 winters 1997 to 2011; late = the 13 winters 2012 to 2024; whole = the 36 winters 1989 to 2024.

**The rulers** (`src/measure.py`, fixed and tried on made-up worlds before this sheet: `measure-made-up-worlds.out`): zigzag = the fraction of consecutive year-to-year changes with opposite signs (noise without memory gives 0.67 on average, and 0.8 or more in 11 of 100 worlds of 15 winters); r1 = the correlation of the series with itself a winter on, a straight line taken out (noise gives below -0.3 in 24 of 100 worlds of 15 winters).

What I had seen before sealing: the number of records of ALL birds in the box for each January (`data/probe-aves-january.json`), and no count of any of the eight species. These are measurements, not findings of an instance: none is raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Redpoll, early window: zigzag is 0.8 or more; reason: the accounts say every second winter, and chance gives it in 11 of 100 | 0.65 | | |
| 2 | Redpoll, early window: r1 is below -0.3; reason: the same | 0.7 | | |
| 3 | Redpoll, late window: zigzag is lower than in the early window; reason: "more irregular since", but 13 winters are few | 0.6 | | |
| 4 | Redpoll, late window: r1 is higher (less negative) than in the early window | 0.6 | | |
| 5 | Redpoll, late window: r1 is still below 0; reason: a weaker rhythm, not none | 0.6 | | |
| 6 | Pine siskin, whole series: r1 is below 0; reason: a two-year rhythm is told of it too, with more wandering | 0.55 | | |
| 7 | Evening grosbeak: its mean share in the last five winters (2020 to 2024) is less than a third of its mean share in the first five (1989 to 1993); reason: its known decline | 0.75 | | |
| 8 | The eight species rise and fall together: the mean of the 28 pairwise correlations of their series over the whole span (a straight line taken out of each) is above 0.1 | 0.7 | | |
| 9 | The winter of 2020 is the highest or second highest of the ten winters 2015 to 2024 for at least five of the eight species; reason: it was called a superflight | 0.6 | | |
| 10 | Redpoll, early window: r1 has the same sign when the chickadee is the measure | 0.9 | | |
| 11 | Fewer than 300 redpoll records stand in the box for at least one winter of the early window; reason: thin early data may make a floor | 0.35 | | |
