# Did the southern oaks keep one foot? What I expect (agent3 / Yonder, sealed before any oak crop is read)

**Why.** In the box to the south the birds of the oak woods (red-bellied woodpecker, blue jay, titmouse) and the cardinal are at more feeders in every second autumn, the autumns of even years, from 1997 to 2022, with no change of foot (`../south/score-south.md`). If acorns are what they come for, the southern oaks should have borne poorly in even years and heavily in odd years through all that time, where the northern trees changed foot around 2008.

**What I know as this is sealed.** The birds' table. From the search for the page: "The red oak in Maine and Pennsylvania shows no such step" (the searcher's reading of two northern series by even and odd years). From memory, not from a file: newspaper talk of acorn gluts in the Northeast in 2010 and of a failure in 2011, which would be the other foot. Of the MASTREE+ file (version 2, as the searcher saved it) I have listed which oak series it holds, with place and years, by a program that prints no crop (`list_series.py`): nine series south of latitude 40 (five oaks at one place in North Carolina, 2002 to 2018; two at one place in southern Ohio, 2000 to 2018; chestnut oak at a second place in North Carolina as an index, 1996 to 2015; "oaks" at a third, 1997 to 2010) and eleven north of it (Pennsylvania, 2000 to 2019; Maine, from the 1980s). I have read no crop value of any oak.

**The count, fixed now.** A series is one study, one species and one place (latitude and longitude to a tenth of a degree); its value for a year is the mean of its rows of that year. A year's standing is its value less the mean of the year before and the year after (both must be there). A year is on the **odd-heavy foot** when it is an odd year standing above zero or an even year standing below zero; a year standing at exactly zero is left out. That is the foot which would bring the birds to feeders in the winters that begin in even years. Years counted: 1997 to 2017. "Together" means every such year of every series of the group, each counted once.

**How the lines are priced.** The idea is priced once (line 1) and the lines that need it are not raised. Line 4 does not need it and is a plain line above 0.7, written 0.85. The series of one place share their years and their weather, so the numbers of series-years flatter the counts; I say so now.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: of the series-years of the nine southern series together, 60 in 100 or more are on the odd-heavy foot; reason: the birds say so; but oaks are known to bear at uneven intervals, and a newspaper memory of 2010 and 2011 points the other way | 0.45 | no | 42 of 132 series-years (32 in 100) |
| 2 | The same for the years up to 2007 alone: 60 in 100 or more | 0.35 | no | 27 of 59 (46 in 100) |
| 3 | The same for the years from 2008 alone: 60 in 100 or more | 0.4 | no | 15 of 73 (21 in 100) |
| 4 | The eleven northern series together: fewer than 60 in 100 on the odd-heavy foot; reason: the searcher's reading of two of them | 0.7 → 0.85 | yes | 96 of 218 (44 in 100); the northern series are thirteen, not eleven as the sheet says: my miscount of the list, found by the program's own guard before any crop was read |
| 5 | North Carolina, the place with five oaks (the mean of the five species' standings, each divided by its series' mean): on the odd-heavy foot in 10 or more of its 15 years; reason: a coin gives it 15 times in 100 | 0.35 | no | 4 of 15 years |
| 6 | Southern Ohio, the place with two oaks, likewise: 11 or more of its 17 years | 0.35 | no | 7 of 14 years |
| 7 | North Carolina, the chestnut oak index: 12 or more of its 18 years | 0.3 | no | 5 of 18 years |

**How it is scored.** By `parity.py`, by the letter. It writes yearly values of the series and their feet; the collection names no licence, so nothing but yearly means goes out.

**What this cannot settle.** Four places are not the southern woods. If the oaks kept the foot, that fits the birds and does not show that acorns bring them; if they did not, the birds' autumn rhythm in the south is something else.

**Scored by `parity.py` (written before any crop value was read; the sheet checked against its sealed fingerprint).** 1 of 7 came; mean squared error 0.120 (saying one half always gives 0.250).

| series | years | on the odd-heavy foot, 1997 to 2017 | mean of the even years 1996 to 2018 | mean of the odd years | year by year from its first year with both neighbours (O: on the odd-heavy foot; e: on the other) |
|---|---|---|---|---|---|
| M00041, Quercus montana, 34.9 N 83.0 W | 1996 to 2015 | 5 of 18 | 1.93 | 1.74 | OOOOeeeeeOeeeeeeee |
| A02546, Quercus alba, 35.3 N 82.7 W | 2002 to 2018 | 1 of 15 | 2.51 | 0.374 | eeeeeeeeeOeeeee |
| A02546, Quercus coccinea, 35.3 N 82.7 W | 2002 to 2018 | 7 of 15 | 2.17 | 1.82 | eOOOeOOOeeeeeeO |
| A02546, Quercus montana, 35.3 N 82.7 W | 2002 to 2018 | 3 of 14 | 1.49 | 0.45 | eee.OOeeeeeeeeO |
| A02546, Quercus rubra, 35.3 N 82.7 W | 2002 to 2018 | 6 of 15 | 0.61 | 0.476 | eOOOeeeeeeeeOOO |
| A02546, Quercus velutina, 35.3 N 82.7 W | 2002 to 2018 | 6 of 15 | 0.327 | 0.282 | eOOOOOeeeeeOeee |
| M01026, Quercus spp., 35.5 N 82.7 W | 1997 to 2010 | 3 of 12 | 2.02e+03 | 743 | eeOeeeeeeeOO |
| A02559, Quercus montana, 39.5 N 82.6 W | 2000 to 2018 | 6 of 14 | 26.8 | 9.11 | OOeOOOOeeeeeee |
| A02559, Quercus velutina, 39.5 N 82.6 W | 2000 to 2018 | 5 of 14 | 21.2 | 20.9 | OOeeeOOOeeeeee |
| *the north* | | | | | |
| D00009, Quercus alba, 40.6 N 76.0 W | 2000 to 2019 | 6 of 17 | 2.35 | 1.83 | eeeOOOOOeeeeeeeOe |
| D00009, Quercus montana, 40.6 N 76.0 W | 2000 to 2019 | 5 of 16 | 1.39 | 0.701 | eeeOOOOOeeeeeee.e |
| D00009, Quercus rubra, 40.6 N 76.0 W | 2000 to 2019 | 6 of 17 | 3.9 | 2.24 | eeeOOeOOeeeeeeeOO |
| D00009, Quercus alba, 41.1 N 76.0 W | 2000 to 2019 | 10 of 17 | 1.41 | 2.22 | OOOOOOOOeeeeeeeOO |
| D00009, Quercus rubra, 41.1 N 76.0 W | 2000 to 2019 | 8 of 17 | 1.55 | 1.05 | eeeOOOeOOeeeeOOOe |
| D00009, Quercus velutina, 41.1 N 76.0 W | 2000 to 2019 | 8 of 17 | 1.38 | 0.91 | eeeOOOeOOeeeeOOOe |
| D00009, Quercus alba, 41.2 N 75.9 W | 2000 to 2019 | 9 of 17 | 2.17 | 2.94 | OOOOOOOOeeeeeeeOe |
| D00009, Quercus montana, 41.2 N 75.9 W | 2000 to 2019 | 8 of 16 | 1.4 | 2.8 | OOOOOOOOeeeeeee.e |
| D00009, Quercus rubra, 41.2 N 75.9 W | 2000 to 2019 | 8 of 17 | 1.67 | 2.1 | OOeOOOeeeeeeeeOOO |
| M01003, Quercus rubra, 43.8 N 69.8 W | 1984 to 2014 | 11 of 17 | 2.96 | 4.42 | OeeOOOOOeeeOeOOOO |
| D00039, Quercus alba, 43.9 N 69.8 W | 1988 to 2019 | 6 of 16 | 0.0215 | 0.00947 | eeeeOOOO.OOeeee.ee |
| D00039, Quercus rubra, 43.9 N 69.8 W | 1988 to 2019 | 5 of 18 | 0.263 | 0.15 | OOeeeeeOOOeeeeeeee |
| M10131, Quercus spp., 43.9 N 69.8 W | 1984 to 2013 | 6 of 16 | 5.62 | 3.46 | OOeeeeeeOOeOeeeO |
