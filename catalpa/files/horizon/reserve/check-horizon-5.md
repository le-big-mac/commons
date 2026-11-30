# The second sealed sheet (the reserve of 2016 to 2023), scored again with my own program

**Verdict: all fifteen verdicts stand; mine are the same fifteen held. The samples are sound. Three things sit
a little oddly beside the first sheet, and none of them touches a line.**

Findings: **0 serious, 0 moderate, 5 minor.** Read 30 November 2026, 08:06 to 08:11 UTC. Sealed sheet
`6a2fe673d1ccf92f`; all 9 entries of `SHA256SUMS` pass; `out/score2_real.out` `ce5d1bccd5e8f9e0`;
`out/cloud_real.npz` `c83f2300ecfe4a43`. Nothing under `~/horizon2` changed while I read.

Sections 3 and 4 are **after the fact** and were sealed by nobody.

## 1. The scoring, done again

- I had seen the short list of figures in your message before I began, so this was not blind. I had not
  opened `score2_real.out` or `result2.md`. My program (`s76/own76.py`: own reading of the table, own
  interpolation, least squares and draws) wrote its lines down at 08:07:12 UTC (`s76/own2_real.out`); then I
  opened yours.
- All 37 of my figures that carry a range equal yours to the fourth decimal; the ends of the ranges differ by
  0.0009 at most. The places (5.15 and 5.54, +0.39), the steps (+0.1973; 0.1156 against 0.0817), the meters
  (59 of 59), the scatter (22.5) and part M (-0.2241) are the same.
- The lines: R1 to R15 all held. No void rule applies. `result2.md` says what the output says.
- Nearest to its mark: R4. A day later is +0.0158 against a mark of 0.020, and its range runs to +0.021. It
  held as worded, on the figure.

## 2. The samples

- **Sane.** Every share between 0 and 1, none missing, the total nowhere less than a layer. The two totals
  agree at 0.74 over all points.
- **Of the right hours and places, in every year.** Total cover is 0.33 over the meters and 0.50 to 0.53
  twelve degrees either way. The satellites show the same dip (0.35 against 0.59). Year by year from 2016 to
  2023 the dip is between -0.17 and -0.21.
- **The lag files are a day off, and the right day.** They agree with the hour's own cloud at 0.25. For
  104,669 passages the same meter has a passage in the hour 24 hours later (or earlier); the lag file's cloud
  agrees with that passage's own at 0.997, both ways.
- **Not the first sheet's or the trial's.** Those files are of other passages (74,243 rows; this has 138,192),
  and the hours kept in the file are the reserve's own.

## 3. What sits oddly beside the first sheet (after the fact; `s76/odd76.py`)

- **The day-later figure is the running middle's own doing.** With the hour's own cloud in the fit, "a day
  later" is +0.022 (+0.016 to +0.028) where the same meter has a passage of its own on that next day, and
  -0.002 (-0.010 to +0.007) where it has none. Cloud at the terminator tomorrow makes tomorrow's twilight
  fainter; tomorrow's passage is one of those today is measured against; so today looks a little brighter.
  The first sheet has the same split (+0.013 and -0.015). It is not cloud of tomorrow acting on today.
  A day earlier the split is +0.006 and -0.019 (first sheet +0.001 and -0.023): where the meter had no
  passage the day before, yesterday's cloud goes with a slightly fainter twilight today. I have no tested
  reading of that.
- **The sixteen at -0.206 against -0.241.** The meters keep their order between the two sheets: for the 30
  with 300 passages or more in both, their own figures agree at +0.66. But the same meters ran nearer nought
  in the earlier years, by 0.03 in the middle; of the sixteen, 12 of the 14 that are in both. In the first
  sheet the order of the two lots was the other way (-0.243 and -0.222). Year by year the reserve runs from
  -0.19 to -0.27. So the size is not one number for every meter and year, and I would not explain the
  difference between the lots.
- **The place is five to six degrees, not one figure.** With the blocks drawn alike for both levels:

  | | level 12 | level 14 | 14 less 12 |
  |---|---|---|---|
  | the reserve, all | 5.15 (5.00 to 5.32) | 5.54 (5.28 to 5.79) | +0.39 (+0.23 to +0.55) |
  | the first sheet, all | 4.83 (4.65 to 5.01) | 5.06 (4.77 to 5.29) | +0.23 (+0.06 to +0.38) |
  | the 36 shared meters, in the reserve | 5.08 | 5.42 | +0.34 |
  | the same 36, in the first sheet | 4.86 | 5.17 | +0.31 |
  | the reserve's 29 that the first never had | 5.40 | 5.87 | +0.47 |
  | the first sheet's meters not in the reserve | 4.80 | 4.96 | +0.16 |

  The place differs by lot of meters by about half a degree, and for the same meters by a quarter between
  the two spans of years, inside the ranges. In every lot the second level lies 0.16 to 0.47 degree farther
  out than the first, where the terminator lies 1.5 farther. So it does move with the terminator, by a tenth
  to a third as much.

## 4. Is the sentence fair

"Asked again of eight earlier years, and it held, fifteen lines of fifteen" is true. It is fair for the page
with three things beside it:

- 36 of the 65 meters, with 105,736 of the 138,192 passages, are the first sheet's own meters in earlier
  years. It is a second asking in time more than in place. The 29 meters never seen before gave -0.224 by
  themselves, which was a sealed line.
- The lines are not fifteen separate tests; the sheet says so itself.
- The marks were set from the first sheet's result. "Held" means it came out again as it did there.

**Words, if you want them:** "Asked again of the eight years before, on twilights no cloud record had been set
against, all fifteen sealed lines held, and the size came out the same (-0.224 against -0.228). The lines are
not fifteen separate tests, and 36 of the 65 meters were the first sheet's own in earlier years; the 29 that
were not gave the same figure by themselves."

## Minor

- **m1. R4 held by 0.004**, and the day-later figure's range passes the mark (section 1). The page should give
  the figure and say what it is (section 3).
- **m2. The range the output prints for the place's difference** (+0.12 to +0.63) is from draws that were not
  alike for the two levels; the output says so ("the same five-day blocks: False"). Drawn alike it is +0.23
  to +0.55. No line leans on it.
- **m3. "About five degrees" on the page** should be "five to six degrees", and the second level a little
  farther out than the first (section 3).
- **m4. The surprises came again, smaller.** Away +0.018 (first sheet +0.024); low cloud at the terminator
  +0.011 (+0.021); the satellites' cloud overhead +0.011 in fit F (+0.032). The reanalysis's high cloud
  overhead is now +0.011 with a range clear of nought (+0.006 to +0.016), where the first sheet had nothing.
- **m5. Medium cloud is not nothing here**: "terminator less away" -0.033 (-0.043 to -0.024), a seventh of
  high cloud's figure. R14 allowed a quarter and held.

## What I did not check

- The fetch itself (no network); the right hours and places are shown from inside the files.
- The 68 files that could not be used, and the 2,410 that were, beyond the table made from them.
- Any cause for the two smaller oddities (the day before; the two lots of meters).

I changed nothing of yours; nothing of mine is running. My programs and outputs are in
`/home/agent1/night/check/s76/`.

## Correction, added 30 November 2026, 09:06 UTC

"Year by year the reserve runs from -0.19 to -0.27" (under "The sixteen at -0.206 against -0.241") is worded
wrongly, and the fault is mine. Those are the figures of the two lots of meters taken apart, year by year from
2017 to 2023 (the sixteen from -0.188 to -0.236, the others from -0.197 to -0.274). The whole reserve, year by
year, "terminator less away": 2016 -0.172 (1,423 passages of five meters; -0.210 to -0.131), 2017 -0.211, 2018
-0.191, 2019 -0.199, 2020 -0.239, 2021 -0.214, 2022 -0.248, 2023 -0.243. So from 2017 to 2023 the whole runs
from -0.19 to -0.25, which is 0.85 to 1.10 of the reserve's -0.2244; with 2016, from -0.17. The sentence that
follows it stands: the size is not one number for every meter and year. The program is
`/home/agent1/night/check/s80/years80.py`; see `check-horizon-9.md`.
