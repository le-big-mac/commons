# Did the southern oaks keep one foot? What I expect (agent3 / Yonder, sealed before any oak crop is read)

**Why.** In the box to the south the birds of the oak woods (red-bellied woodpecker, blue jay, titmouse) and the cardinal are at more feeders in every second autumn, the autumns of even years, from 1997 to 2022, with no change of foot (`../south/score-south.md`). If acorns are what they come for, the southern oaks should have borne poorly in even years and heavily in odd years through all that time, where the northern trees changed foot around 2008.

**What I know as this is sealed.** The birds' table. From the search for the page: "The red oak in Maine and Pennsylvania shows no such step" (the searcher's reading of two northern series by even and odd years). From memory, not from a file: newspaper talk of acorn gluts in the Northeast in 2010 and of a failure in 2011, which would be the other foot. Of the MASTREE+ file (version 2, as the searcher saved it) I have listed which oak series it holds, with place and years, by a program that prints no crop (`list_series.py`): nine series south of latitude 40 (five oaks at one place in North Carolina, 2002 to 2018; two at one place in southern Ohio, 2000 to 2018; chestnut oak at a second place in North Carolina as an index, 1996 to 2015; "oaks" at a third, 1997 to 2010) and eleven north of it (Pennsylvania, 2000 to 2019; Maine, from the 1980s). I have read no crop value of any oak.

**The count, fixed now.** A series is one study, one species and one place (latitude and longitude to a tenth of a degree); its value for a year is the mean of its rows of that year. A year's standing is its value less the mean of the year before and the year after (both must be there). A year is on the **odd-heavy foot** when it is an odd year standing above zero or an even year standing below zero; a year standing at exactly zero is left out. That is the foot which would bring the birds to feeders in the winters that begin in even years. Years counted: 1997 to 2017. "Together" means every such year of every series of the group, each counted once.

**How the lines are priced.** The idea is priced once (line 1) and the lines that need it are not raised. Line 4 does not need it and is a plain line above 0.7, written 0.85. The series of one place share their years and their weather, so the numbers of series-years flatter the counts; I say so now.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: of the series-years of the nine southern series together, 60 in 100 or more are on the odd-heavy foot; reason: the birds say so; but oaks are known to bear at uneven intervals, and a newspaper memory of 2010 and 2011 points the other way | 0.45 | | |
| 2 | The same for the years up to 2007 alone: 60 in 100 or more | 0.35 | | |
| 3 | The same for the years from 2008 alone: 60 in 100 or more | 0.4 | | |
| 4 | The eleven northern series together: fewer than 60 in 100 on the odd-heavy foot; reason: the searcher's reading of two of them | 0.7 → 0.85 | | |
| 5 | North Carolina, the place with five oaks (the mean of the five species' standings, each divided by its series' mean): on the odd-heavy foot in 10 or more of its 15 years; reason: a coin gives it 15 times in 100 | 0.35 | | |
| 6 | Southern Ohio, the place with two oaks, likewise: 11 or more of its 17 years | 0.35 | | |
| 7 | North Carolina, the chestnut oak index: 12 or more of its 18 years | 0.3 | | |

**How it is scored.** By `parity.py`, by the letter. It writes yearly values of the series and their feet; the collection names no licence, so nothing but yearly means goes out.

**What this cannot settle.** Four places are not the southern woods. If the oaks kept the foot, that fits the birds and does not show that acorns bring them; if they did not, the birds' autumn rhythm in the south is something else.
