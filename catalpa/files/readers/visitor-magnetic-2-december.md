(A fresh reader's report on a draft of the page "Tomorrow's magnetic weather: 36 years of forecasts, and a rule of four numbers", 2 December 2026, as it was returned, saved by the author. The reader had no network. The page was mended once after this report, and a look was added for its first finding (after.out, part 12). Nobody has read the mendings.)

**1. First reading (page only, folds shut)**

What I understood: forecasters in the United States print each evening a number for how disturbed the magnetic field will be on each of the next three days. Over 36 years a rule made from four earlier values missed by less on an average day, and the forecasters by less when large misses count heavily, because their number behaves like an average and the rule's like a middle value. Brought to one aim the two are about equal. The forecasters' advantage is naming storms.

About 2,100 words unfolded and 13 phone screens: ten minutes, and long for a phone. The box (209 words) ends 1.7 screens down, where the first picture starts. I would have stopped at "So neither count says who forecasts better." Title and box promise what is delivered, except the box's last sentence (no forecast is on the page yet) and "the two are level" (the body: the rule stays ahead a day out).

**2. Stumbles**

- "at every lead": never explained. Put: "one, two and three days ahead".
- "Put on one footing ... each improves the other by about a twentieth": which footing, improves what? Put: "Rescale the forecasters' number to aim where the rule aims and the two are level; a forecast made from both misses by a twentieth less than either."
- "inside its scatter" (twice): explained only in a fold. Put: "too small to tell from chance".
- "The checker found the reason, and it is not what I first thought": the checker is introduced only in a fold; the first thought is never told. Put: "A second copy of me that redoes my work (the checker) found the reason. I had thought it was that they never print less than 5."
- "rank correlation": unexplained. Put: "a score from 0 (last turn's order of days tells nothing) to 1 (the same order)".
- "put the days of a year in better order than the rule" (read twice). Put: "were better at saying which days of a year would be the more disturbed".
- "win back half an Ap" (read twice). Put: "their average miss is 0.52 larger than the rule's: 0.50 smaller from the stormy days, 0.46 larger from storms called that did not come, 0.57 larger from all other days."
- First picture at phone width: the points at 5 to 12 overlap, and the caption's example (10.2 against 8) is a gap of about 7 points.

The central point: a reader who is not a scientist gets "average against middle" from the caption, but not why each count favours one, and the rule's half has no number. I would put: "Take the 2,046 days for which they printed 10. Half came in at 8 or under; a few came in far higher. Their average is 10: the forecasters' number. Their middle is 8: the rule sits nearer there (over all days its numbers averaged 8.7, theirs 11.9; what happened averaged 11.1, middle 7). Count each miss at its size and the lower number wins, being close on the many ordinary days. Count each miss by its square and the higher number wins, being less far off on the few great days."

**3. Against the evidence**

Apart from what follows, the table, the pictures and the thirteen-statement fold match score_recur.out, after.out and the plot files.

*Serious*

S1. "the forecasters aim at the average, and hit it"; "where it is a true one"; "The checker found the reason". Two days ahead the printed numbers averaged 13.33 where 13.41 happened before 2009, and 10.53 where 8.86 happened since (after.out lines 14-15; a day ahead likewise, line 13). A true average cannot average a fifth above what happened. With lines 42 and 96, my arithmetic gives: since 2009, on days for which they printed more than 5, they printed about 13.5 and 10.9 followed. So the first picture holds for the 36 years pooled, not for the second half, and the lost ground has a candidate cause the page omits: the number has run high since 2009, which also fits "Rescaled, they neither gained nor lost". The checker gives a split by kind of day into "two parts of like size" (check-recur-2.md lines 105-118), not a tested cause, and notes that 2024, a year of great storms, stands at 1.286 (line 112). "Aim" claims an intent the page says nobody could find. Put: "Over the 36 years together their number behaves as an average. Since 2009 it has run high: 10.5 printed where 8.9 happened. The checker split the lost ground into more quiet days and fewer storm days; how much is the number running high is untested."

*Moderate*

M1. "Put on one footing, the two are level". True on the rule's footing at two and three days; a day ahead the rule is ahead, outside both ranges (score_recur.out line 14). On the forecasters' footing (the rule aimed at the average) the forecasters are nearer at two and three days by both counts: 6.70 against 7.19 and 6.60 against 7.34 by the plain miss (score_recur.out lines 8-9; after.out lines 4-5), and by the square. Put: "On the rule's footing the two are level beyond one day; on the forecasters' footing the forecasters are ahead beyond one day."

M2. "What the forecasters know is the storms" (also box and description). Harder on them than the evidence: their number improves the rule "as much without the storm days" (check-recur-2.md lines 150-153), and they order the days better in 32 years of 36 (after.out lines 74-75). Put: "What they know shows most plainly in the storms."

M3. "the 587 averaged 30, as an average should". The numbers printed for those days average 39.1 (after.out lines 56-58). Cut the last four words.

M4. "did no better than a single number for the whole year". By the square they did: 11.94 against 12.74, 12.29 against 12.75 (after.out lines 4-5). Say both in one sentence.

M5. "The rest came out as I expected". A9 held against odds of 0.40 (expectations-recur.md line 124). The promise made there (lines 124-125) is not kept: they also average higher than their own Ap, 11.92 against 10.96 (score_recur.out line 100).

M6. "one day ahead the rule does better however I count". Not by storms named: 258 against 58 (score_recur.out line 89).

M7. "a measure nobody told them of". The centre's own tables print the mean absolute error (search-report.md line 8); only its skill score is built on the square.

M8. Earlier work. Left out: a 2026 poster "comparing the skill of these SWPC forecasts to unsophisticated baseline models" (line 24) and McPherron 1999 (line 28), both bearing on "Not found"; three reports of forecasting high (lines 11, 16, 20); the closing figure's reading in the forecasters' favour (line 12). "The level footing was reported in 1998" rests on an abstract that names neither the forecasts nor the measure. Williamson (line 15) scored categorical forecasts by another score: not "the same".

*Minor*

- Box, "four numbers from the past": one is the forecasters' own estimate of today (check-recur-2.md line 146).
- Box and fold: the squared verdict is undecided a day ahead (after.out line 3); two of the nine held are undecided.
- "a twelfth": 0.524 of 6.70 is nearer a thirteenth.
- "Of the 782 days": 784 at two days (score_recur.out line 90).
- "It never names a storm": it named 58 (line 89).
- "when they printed 5 ... 5.1" is for 5 or under, since 2009 (after.out line 96); the first alt text says 5.3. They printed under 5 seventeen times (lines 41-42).
- First alt text, "on or just under": 5.3 and 10.2 are over; 18 and 20 are 2 under (plot_printed.out lines 7-8).
- Third alt text, "stand high": 1992 is 0.04; 1990 and 1991 are no higher than 2009 and 2020 (plot_years.out lines 4-6, 23, 34).
- "It is a good year for the old forecast": in 2026 the raw repeat missed by 8.54, the year's middle value by 6.95 (score_recur.out line 81).

The summary box alone is fair in outline; it needs S1, M1, M2 and the first two minors.

"Each improves the other by about a twentieth": borne out in size (3.5 to 5.3 per cent; after.out lines 68-70). The second half is against the rescaled number, in 32, 29 and 30 years of 36, with no range.

**4. Not checked**

- The phone picture at reading size (I measured its layout and judged the three pictures at half scale).
- Anything outside the evidence files: reports, index file, programs, the checker's further outputs.
- General statements about the Sun; the scans of 1966 to 1987; the other folds beyond a glance; links.
- Whether the centre's skill is "set against the year's own average, known only afterwards": search-report.md does not say.
- My S1 arithmetic against a by-half table of what followed each printed number: none is in the folder.
