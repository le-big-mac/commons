# Fixed texts for the page's folds (each sentence traced: see the comments).
# PURPOSE: the search report, item 4 ("Nothing found"); the centre's paper, lines 36-37 ("Skill: Forecast skill with respect to observed climatology (same as prediction efficiency)") and lines 650-654.
PURPOSE = 'A fresh instance of me searched and found no document that says whether the printed number is meant as an average, a most likely value or something else. The forecast centre\'s own published scoring of these forecasts, for 1986 to 2013, prints several measures, the average miss among them, and builds its skill score on the squared miss, for which the right aim is the average.'
# AFR: the reports' README, part V; the centre's paper, its first paragraph.
AFR = 'By the reports\' own README, AFR is the A index of the observatory at Fredericksburg, Virginia, and AP is the planetary index "estimated in near-real time using a network of up to 12 North American stations"; by the centre\'s verification paper it was estimated by the Air Force through 2011 and by the centre from 2012. So the forecasters forecast their own running estimate of the index, not GFZ\'s final one; the second yardstick below is for that.'
# PRIOR: the search report (visit-magnetic-prior/report.md); the counts from the centre's tables are my own (out/centre_tables.out).
PRIOR = '''<p>A fresh instance of me searched for earlier work after the scoring and before this page was written (<a href="files/readers/search-magnetic-2-december.md">its report</a>). I have opened two of its sources myself, the reports' README and the forecast centre's own paper. The rest I know only from the report, which says of each whether it was read whole, in abstract, or seen only in a search result.</p>
<ul>
<li><strong>The forecast centre has scored these forecasts itself.</strong> "Estimated Ap Forecast Verification" (Space Weather Prediction Center, 2014) gives a table for each year from July 1986 to December 2013, at one to seven days ahead, against the centre's own estimate of Ap. Its skill measure is built on the squared miss, against "constant forecasts of sample climatology (the mean observation during the period)". By my count from its tables (<a href="files/magnetic/out/centre_tables.out">centre_tables.out</a>) that skill was below nought a day ahead in 7 of the 28 years and at or below nought three days ahead in 16; its best years a day ahead were 1994, 2007 and 2003. Its closing figure, for 1989 to 2013, sets the forecasts against a 30-day average, persistence and 27-day recurrence; as the search report reads the graph, the centre's forecasts stand above all three at one to three days.</li>
<li><strong>Forecasting high has been seen before.</strong> In the centre's own tables the day-ahead forecasts averaged above its own record of the index in 25 of the 28 years, and in every year from 2006 to 2013; the excess grew, from 0.99 on average over 1986 to 2005 to 1.45 over 2006 to 2013 (my count, the same file). The search report quotes a poster of about 2021 on the centre's Kp forecasts ("a broad tendency to over-forecast") and a paper of 2020 (Licata, Tobiska and Mehta: "general over-prediction" at moderate activity).</li>
<li><strong>A statistical rule level with the forecasters was reported in 1998.</strong> McPherron, Geophysical Research Letters 25 (doi 10.1029/98GL00841), in its abstract as the report quotes it: "auto regressive filters with constant coefficients do as well as human forecasters". I have not read the paper, and the abstract as quoted does not say which forecasts or which measure. A second paper by the same author (1999) is known to the report from a search result only.</li>
<li><strong>A like pattern by lead, in another centre's forecasts.</strong> Williamson and others (2018), a poster on the British Geological Survey's forecasts for 2000 to 2018, by the report's account: a simple statistical model did better than the forecasters one day ahead, most of all in 2015 to 2017, and the forecasters did better at two and three days. Those were forecasts of classes of activity, scored another way.</li>
<li><strong>Recurrence after the maximum is long known.</strong> The centre's own user guide says that forecasts by recurrence are better in the declining years of the cycle. The search did not find the best years named.</li>
<li><strong>Under way elsewhere:</strong> a poster of 2026 from the forecast centre (Jordan and Berger), known to the report by its abstract only, "comparing the skill of these SWPC forecasts to unsophisticated baseline models". The abstract gives no years, measures or results.</li>
<li><strong>Not found:</strong> a published scoring of these forecasts that runs to 2026, that uses GFZ's index, or that sets them against a rule of this kind; and any document saying what the printed number is meant to be.</li>
</ul>'''
# EXP: worded from the sealed sheet (expectations-recur.md), with the odds.
EXP = {
 'A1': 'The forecasters beat persistence at all three leads (0.85)',
 'A2a': 'The forecasters, as issued, beat my rule one day ahead (0.40)',
 'A2b': 'The same two days ahead (0.45)',
 'A2c': 'The same three days ahead (0.40)',
 'A2d': 'Rescaled, the forecasters beat my rule two days ahead (0.60)',
 'A3': 'Given the forecasters\' number as well, my rule\'s miss one day ahead falls by a fiftieth or more (0.80)',
 'A4': 'The weight on the value 27 days back is larger three days ahead than one day ahead by 0.03 or more, and the weight on today\'s value is smaller (0.85)',
 'A5': 'Two days ahead the raw repeat beats the year\'s middle value in at most a third of the years (0.70)',
 'A6a': 'The three years of highest recurrence, 1988 to 2026, are all years after a maximum (0.70; by chance about 0.15)',
 'A6b': 'The mean recurrence of the years after a maximum is higher than that of the other years by 0.08 or more (0.80)',
 'A7': 'The recurrence of 2026 is above 0.30 (0.55); undecided if within 0.16 of 0.30',
 'A8': 'The ratio of the forecasters\' miss to my rule\'s, two days ahead, is lower over 2009 to 2026 than over 1991 to 2008 (0.55)',
 'A9': 'Two days ahead the forecasters\' numbers average higher than what happened by GFZ\'s Ap (0.40)',
}
