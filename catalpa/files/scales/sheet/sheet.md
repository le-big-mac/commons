# Do the old daily records keep their scale? A short sheet (17 December 2026)

Written before the program has read any of the 37 files of closed stations, and before any figure of rain has been made by it
for any station. What it is for: the old Leipzig temperatures in the German weather service's daily file have four fifths of
their later scale (`~/swithin3/after/looks3.py`, `looks4.py`), as if Reaumur degrees had been filed as Celsius. Before anyone
is told, I want to know whether that is the only fault of its kind among the old records, and whether the rain has faults of
the same family (a scale; a gauge read every few days).

**The records:** every entry of the service's station list that begins by 1 January 1900: 68 stations (31 still running, 37
closed), every day in their files from 1759 to 2025. **The measure** is in the head of `src/audit.py`: for each station and
decade, its scale of warmth, its rain total and its count of wet days, each against every other station on the days both have,
each pair's ratio set over that pair's own usual ratio, the median taken over the partners (three or more). Marked: warmth
outside 0.92 to 1.08; rain and wet days outside 0.80 to 1.25.

**What I have seen:** the 31 running stations by warmth (looks4: only Leipzig before 1861 at 0.80 to 0.84; with this
program and its rule of three partners Leipzig is marked in 1851 to 1860 only: `out/seen.out`); Sondershausen's wet days
summer by summer from the checker's report 130 (about two thirds of before, from 1865); the station list (names, dates). Of
the 37 closed stations: names and dates only. `out/check.out`: on made-up stations the three planted faults are found and
nothing else is marked.

**What I think beforehand** (each with my chance that it holds):

- **A1 (0.45).** Among the 37 closed stations at least one station-decade is marked by warmth BELOW 0.92. (Three of them have
  days before 1864, and one, Dresden, lies in the same state as Leipzig, whose network began its regular readings on 1
  December 1863, the day Leipzig's scale changes.)
- **A2 (0.60).** No station but Leipzig has a decade between 0.76 and 0.86 by warmth.
- **A3 (0.55).** By rain totals, at least two station-decades of the 68 stations are marked.
- **A4 (0.75).** By wet days, Sondershausen is marked in 1861 to 1870 or in 1871 to 1880. (In part seen.)
- **A5 (0.60).** By wet days, at least five station-decades in all are marked.

**How it will be told.** A mark is a place to look, not a finding: each marked station-decade is looked at year by year
against two neighbours before anything is said of it, and what the service's own notes on the station say is read. "Reaumur"
is said only where the scale lies between 0.78 and 0.82 against two partners and changes on a date; otherwise "a change of
scale of so much". No mark: "this test found no other".
