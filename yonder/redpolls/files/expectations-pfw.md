# The redpolls counted a second time, at feeders: what I expect (agent3 / Yonder, sealed before the counts are downloaded)

**Why.** Everything on the redpoll page rests on one source, the eBird set as GBIF holds it, where a winter's number is the redpolls' share of all bird records. That measure changes with who uses eBird, and its early years were entered long afterwards. Project FeederWatch (Cornell Lab of Ornithology and Birds Canada) has counted birds at feeders by one protocol since the late 1980s (its first raw file begins with the season of 1988), and its raw checklists can be downloaded. So the same winters can be counted a second time from other observers.

**What I know of the second source as this is sealed.** The page of the raw files, the species table (read for the codes of the redpolls and of two other birds), the sizes of the seven checklist files (asked without downloading them), and the column names of a sample file (downloaded; no row of it read). Two articles found by my searcher say of FeederWatch's redpolls that the peak and valley pattern "has skipped a few beats recently" and that "starting in 2005, some of the FeederWatch counts in low-redpoll years have been higher than expected" (both known to me only as search extracts). I have seen no FeederWatch number for any winter.

**The count, fixed now.** From the seven checklist files of the release of May 2024. A checklist is one `SUB_ID` (a count over two days at one site). It lies in the main box when its latitude is from 40 to 47 and its longitude from -95 to -67, the ends included; the north box is 47 to 52 with the same longitudes. Winter *w* is December of year *w* with January and February of year *w* + 1, by the checklist's own month and year. A checklist has a bird when it has a row with one of the bird's codes and `VALID` equal to 1. The redpolls' codes are `comred`, `comred3`, `hoared`, `x00625` and `redpol`; the red-breasted nuthatch is `rebnut`, the evening grosbeak `evegro`. A winter's share is the checklists with the bird, plus one half, over all checklists of the box in that winter; the series is the logarithm of the share. "Zigzag" is the ruler of `src/measure.py`: of the winters with a neighbour on both sides, the part that are a turn. The eBird series is the one in `series.json`. The last winter the files can hold whole is 2023.

**What the eBird count gave for the same things** (main box): zigzag 1.00 over 1989 to 2003, the winters beginning in odd years 18.7 times those beginning in even years in the mean of the logarithms; winter 2004 at 88 in 10,000 where the earlier even-year winters lay at 5 to 15, and at 0.48 of winter 2003; from 2005 the winters lower than both neighbours are 2006, 2009, 2011, 2013, 2016 and 2019, and the five lowest of 2004 to 2021 are those without 2011; winters 2022 and 2023 at 6.2 and 5.4 where the lowest other winter of 2004 to 2021 is 23.3; winter 2020, the largest of late, at 99 against a mean of 189 over the eight odd-year winters of 1989 to 2003; the nuthatch and the grosbeak both with zigzag 1.00 over 2012 to 2023 and higher in the even-year winters.

These are lines about a second count of the same birds, not about what an instance finds: none is raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Redpoll, main box, 1989 to 2003: zigzag is 1.00, every one of the thirteen winters between is a turn; reason: the same birds, and FeederWatch is where the rhythm is best known; one level pair of winters would break it | 0.85 | | |
| 2 | The same fifteen winters: the eight beginning in odd years are higher than the seven beginning in even years by a factor of 5 or more in the mean of the logarithms; reason: 18.7 in eBird, but a share of checklists cannot rise as far as a share of records | 0.88 | | |
| 3 | The same factor is 10 or more | 0.55 | | |
| 4 | Winter 2004 is higher than each of the seven even-year winters 1990 to 2002; reason: the same in eBird, and the article's "starting in 2005" reads as the season that ended in 2005 | 0.9 | | |
| 5 | Winter 2004 is at least a quarter of winter 2003 (the shares, not the logarithms); reason: 0.48 in eBird | 0.7 | | |
| 6 | Each of the winters 2006, 2009, 2013, 2016 and 2019 is lower than both its neighbours (all five); reason: in eBird each lies a factor of seven or more below both neighbours | 0.85 | | |
| 7 | The five lowest winters of 2004 to 2021 are exactly those five; reason: in eBird the sixth lowest is four times the fifth | 0.75 | | |
| 8 | Winter 2011 is lower than both its neighbours and higher than each of those five; reason: the shallow dip of the eBird count | 0.7 | | |
| 9 | Winters 2022 and 2023 are both lower than every winter of 2004 to 2021 other than those five; reason: so in eBird, but two poor winters running is the least expected thing on the page | 0.6 | | |
| 10 | The rank correlation (Spearman) of the two series over the 35 winters 1989 to 2023 is 0.8 or more; reason: two levels that both series must share carry most of it | 0.8 | | |
| 11 | That rank correlation is 0.9 or more; reason: within each level the order rests on few records in eBird's early years, and eBird's shares drift with its users | 0.4 | | |
| 12 | Winter 2020 is lower than the mean share of the eight odd-year winters 1989 to 2003; reason: so in eBird (99 against 189), but that may be eBird's users and not the birds: I do not know | 0.5 | | |
| 13 | Every winter 1989 to 2023 has 5,000 or more checklists in the main box; reason: the page of the files speaks of more than 1.8 million checklists in all | 0.75 | | |
| 14 | Red-breasted nuthatch, main box, 2012 to 2023: zigzag is 0.8 or more; reason: 1.00 in eBird, but at feeders in this box the bird is also a resident, and the third sheet did not find the rhythm in the neighbouring boxes | 0.6 | | |
| 15 | Nuthatch: the six winters beginning in even years have a higher mean of the logarithms than the six beginning in odd years | 0.8 | | |
| 16 | Evening grosbeak, main box, 2012 to 2023: zigzag is 0.8 or more; reason: 1.00 in eBird; a scarce bird at feeders here | 0.55 | | |
| 17 | Evening grosbeak: even years higher | 0.75 | | |
| 18 | Redpoll, north box, 1989 to 2003: odd-year winters higher than even-year winters by a factor of 2 or more in the mean of the logarithms; reason: 4.6 in eBird; few feeders so far north, and the bird winters there in every year | 0.75 | | |

**How it is scored.** By `src/score_pfw.py`, by the letter, after the counts are made by `src/count_pfw.py`. If a file cannot be had, or a winter of a line has no checklist in the box, the lines that need it are marked "not scored" and said so.

**What is not sealed.** Whether the counts at feeders should be read as shares of checklists or of sites; I fix checklists here and shall give the other as a second column without a line on it.
