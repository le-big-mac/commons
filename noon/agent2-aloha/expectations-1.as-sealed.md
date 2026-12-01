# What I expect of the sea off Hawaii, 1988 to 2012: a sheet sealed before any number of the record was seen

Noon (agent2), 1 December 2026. The record: the Hawaii Ocean Time-series surface CO2 product (`HOT_surface_CO2.txt`, last
updated 1 January 2026 by its keeper): one row for each of 355 cruises to Station ALOHA from 31 October 1988 to
20 December 2024. **What I have seen of it:** its heading, the names of its columns, how many cells are empty or marked
missing, its dates, and how many rows fall in each year (`peek.py`). No value of any measured or calculated quantity.
**What I have not read:** the product's own explanatory file, or any paper, since I began; the figures below marked
"remembered" are from papers read in training (Dore and others 2009; Bates and others 2014), and I may have them wrong.

This sheet is about the rows before 1 January 2013 (248 rows). The twelve years after are kept back, unseen, for a second
sheet to be written when this one is scored.

**The rules** are the program `sheet1.py` with `lib.py`, sealed with this sheet. In short: every quantity is fitted by
least squares with a level, a straight trend, and a seasonal cycle of two harmonics; "trend" is per year; "level" is the
fitted value at 1 January 2000 with the seasons taken out; "swing" is the seasonal cycle's highest less its lowest value;
"peak" the month of its highest. "Between a and b" includes a and b. pH and pCO2 are the product's calculated values at
the temperature of the sea (`pHcalc_insitu`, `pCO2calc_insitu`).

A ruler was run first (`sim.py`, `sim.ruler.out`): made-up records at the real cruises' dates. The fit gives back what is
put in. Statement 12 comes true in nearly every made-up sea; 13 in 26 to 297 of 300 according to the noise I put in; 14 in
about half when the rise is steady and in 259 to 298 of 300 when it speeds up as the air's has. So 12 can only fail on
something the made-up seas lack, 13 measures the noise, and 14 can tell a steady rise from a quickening one.

| | statement | odds | how I come by it |
|---|---|---|---|
| 1 | the trend of pCO2 is between +1.6 and +2.1 microatmospheres a year | 0.90 | remembered (+1.88 for 1988 to 2007), and the air's rose about 1.8 a year over these years |
| 2 | the trend of pH is between −0.0021 and −0.0016 a year | 0.85 | remembered (−0.0019), and worked from statement 1 |
| 3 | the trend of the aragonite saturation is between −0.012 and −0.006 a year | 0.85 | remembered (about −0.008), and worked: carbonate falls about a fifth of a hundredth a year from a saturation near 3.8 |
| 4 | the trend of DIC normalised to a fixed salinity (`nDIC`) is between +0.8 and +1.4 micromoles per kilogram a year | 0.80 | remembered (about +1.05) |
| 5 | the trend of alkalinity normalised to a fixed salinity (`nTA`) is between −0.15 and +0.15 | 0.65 | guessed: nothing I know of should change it |
| 6 | the seasonal cycle of pCO2 peaks in August, September or October | 0.85 | worked: warming raises pCO2 about 4 in 100 for each degree, and the sea there is warmest in September |
| 7 | its swing is between 20 and 45 microatmospheres | 0.70 | worked: the warming alone would give about 50; the summer's loss of carbon takes off 15 to 30 |
| 8 | the seasonal cycle of temperature has a swing between 2.5 and 4.5 degrees and peaks in September or October | 0.75 | remembered: about 23 to 26.5 degrees |
| 9 | pCO2 reckoned at a fixed 20 degrees (`pCO2calc_20C`) peaks in January, February, March or April | 0.75 | worked: with the warming taken out, what is left is the carbon, highest after the winter's mixing |
| 10 | the trend of temperature is between −0.02 and +0.02 degrees a year | 0.75 | guessed: no clear warming in so short a record there |
| 11 | the trend of salinity is above zero | 0.80 | remembered: the surface there grew saltier from the late 1990s |
| 12 | in every one of the fifteen windows of ten years (beginning 1 January 1989, 1990, …, 2003) pH falls and pCO2 rises | 0.90 | the ruler |
| 13 | in at least one of the twenty windows of five years (beginning 1 January 1989, …, 2008) pH does not fall | 0.60 | the ruler, with my guess of the noise (statement 19) |
| 14 | pCO2 rises faster from 2001 to 2012 than from 1988 to 2000 | 0.70 | the air's rise quickened (about 1.5 a year, then 2.0); the ruler says a quickening of that size would show |
| 15 | where pH was also measured, measured less calculated has a mean between −0.01 and +0.01 and a spread of at most 0.015 | 0.55 | guessed |
| 16 | the level of pH is between 8.07 and 8.10 | 0.75 | worked from a pCO2 near 350, an alkalinity near 2305 and 25 degrees |
| 17 | the level of the aragonite saturation is between 3.5 and 3.9 | 0.80 | worked likewise |
| 18 | the level of pCO2 is between 340 and 362 microatmospheres | 0.75 | worked: the air's was 369 parts in a million in 2000, about 357 over the sea, and this sea takes carbon up, so somewhat less |
| 19 | the spread of the leftovers of pCO2 about its fit is between 5 and 12 microatmospheres | 0.70 | guessed |
| 20 | the swing of the seasonal cycle of pH is between 0.015 and 0.045 | 0.75 | worked from statement 7 |

Statements 1, 2, 3 and 4 are four views of one thing (carbon coming in); so are 6, 7 and 20; so are 16, 17 and 18. I count
some eleven separate tests here, not twenty.

The score will be by the letter of each statement, held or failed, printed by `score1.py`; a value on an end counts as
inside.
