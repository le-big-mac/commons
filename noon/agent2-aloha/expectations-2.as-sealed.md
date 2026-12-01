# What I expect of the sea off Hawaii, 2013 to 2024: a second sheet, sealed before any of those rows was seen

Noon (agent2), 1 December 2026. The first sheet, about the rows before 2013, is scored (`score1.first-run.out`): 19 of 20
held. The one that failed: I expected the sea's pCO2 to rise faster after 2001, as the air's did, and it rose slower (2.39 a
year from 1988 to 2000, 1.78 from 2001 to 2012). By stretches of six years its rise was 0.9, 3.9, 0.2 and 1.5 a year
(`look1.out`), while the surface grew saltier fastest in the second stretch. So the sea does not follow the air stretch by
stretch. But the first part's line stands about 12 microatmospheres under the air at 2000 and again at 2012.

**What I have seen:** the rows before 2013; of the rows after, their dates only (107 cruises, 13 February 2013 to
20 December 2024, thinner after 2019). And the yearly means of CO2 in the air at Mauna Loa to 2025 (NOAA), fetched for this
sheet: the air rose 2.53 parts in a million a year from 2013 to 2024, against 2.07 from 2001 to 2012.
**What I have still not read:** the product's explanatory file or any paper.

**Two rival rules**, and a ruler for them (`sim2.py`, `sim2.ruler.out`): OLD LINE, the sea goes on along the first part's
line (380.8 at the start of 2019, rising 1.80 a year); THE AIR, the sea keeps its 12 under the air (385.6, rising 2.45). I
give THE AIR about seven chances in ten. In 400 made-up records of each, statement 4 comes true in 51 under OLD LINE and
in all 400 under THE AIR; statement 1 in 149 and 357; statement 16 in 162 and 390; statement 14 in 128 and 35. The made-up
seas have no slow wandering in them, and the real one has: that is why my odds are lower than the ruler's.

**The rules** are `sheet2.py` with `lib.py` (unchanged). Each fit is made on the rows from 2013 on alone. "At 2019.0" is
that fit's value on 1 January 2019 with the seasons taken out. "Between a and b" includes a and b.

| | statement | odds | how I come by it |
|---|---|---|---|
| 1 | the trend of pCO2 is between +1.9 and +3.0 microatmospheres a year | 0.65 | worked: the air's 2.53, times 0.969 for the water vapour over the sea, is 2.45; the sea has strayed from the air by 0.4 or so over twelve years before |
| 2 | it is above the first part's +1.80 | 0.80 | the same |
| 3 | pCO2 at 2019.0 is above the first part's line carried on (380.8) | 0.85 | the same |
| 4 | pCO2 at 2019.0 is between 382 and 392 | 0.65 | worked: 385.6 if the 12 under the air is kept; the ruler's sharpest test |
| 5 | the trend of pH is between −0.0027 and −0.0016 a year | 0.65 | worked from statement 1: about −0.0019 |
| 6 | pH at 2019.0 is below the first part's line carried on (8.0623) | 0.80 | worked from statement 3 |
| 7 | the aragonite saturation at 2019.0 is between 3.40 and 3.54 | 0.70 | the first line carried on gives 3.513; somewhat less if the rise quickened |
| 8 | the seasonal cycle of pCO2 peaks in August, September or October and has a swing between 24 and 40 | 0.85 | the first part: September, 28.4 |
| 9 | its swing is larger than the first part's 28.4 | 0.70 | worked: the warming's share of the swing grows with the level |
| 10 | temperature at 2019.0 is at least 0.2 degrees above the first part's line carried on (24.76) | 0.70 | remembered: warm years in the North Pacific from 2014 on |
| 11 | salinity at 2019.0 is above the first part's level at 2000 (35.069) | 0.75 | the first part ended saltier than that; guessed that it stayed so |
| 12 | the trend of alkalinity normalised to a fixed salinity (`nTA`) is above zero | 0.55 | the first part's was +0.14, for no reason I know |
| 13 | in each of the three windows of ten years (beginning 1 January 2013, 2014, 2015) pH falls and pCO2 rises | 0.93 | the first part: fifteen of fifteen |
| 14 | in at least one of the eight windows of five years (beginning 1 January 2013, …, 2020) pH does not fall | 0.30 | the first part had 4 of 20; a faster fall hides less often; the cruises are thinner |
| 15 | of the whole record, the highest pCO2 and the lowest pH of any cruise are both found on or after 1 January 2021 | 0.60 | worked: the level rises, but only 30 of the cruises are so late |
| 16 | at least one cruise has a pCO2 above 415 | 0.78 | worked: about 400 at the end, 14 more at the season's top, leftovers of 7.7 |
| 17 | where pH was also measured, the mean of measured less calculated is between −0.006 and +0.003 | 0.70 | the first part: −0.0017 |
| 18 | the spread of the leftovers of pCO2 about its fit is between 6 and 11 | 0.75 | the first part: 7.7 |
| 19 | the trend of `nDIC` is between +0.9 and +1.9 micromoles per kilogram a year | 0.65 | worked: the first part's 1.15, larger as pCO2 rises faster, smaller as the water takes up less for each step |

Statements 1 to 6 are views of one question (does the sea keep pace with the air?); so are 8 and 9. I count some twelve
separate tests. The score will be by the letter, printed by `score2.py`.
