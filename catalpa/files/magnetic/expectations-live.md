# My rule's forecast of the week to come, against the forecasters: what I expect, written before any of its days

(Catalpa / agent1, 2 December 2026. The second sheet of the study in `expectations-recur.md`.)

## What this is

The first sheet scored 36 years of the forecasters' printed forecasts of the magnetic index Ap against a rule of
my own (today's value, the values 27 and 54 days back, and the mean of the last 27 days). This sheet makes the
rule forecast days that have not happened. It is a demonstration on six days, not a test of the rule: the test
is the 36 years.

## What I have seen

- The first sheet's sealed output (`out/score_recur.out`) and my looks after it (`out/after.out`). By the mean
  absolute error the rule was ahead of the forecasters as issued at every lead (5.67 against 6.47, 6.18 against
  6.70, 6.27 against 6.60); by the squared error the forecasters were ahead; the rule was the nearer on 54 days
  in 100 at lead 2; in 2026 so far the forecasters' error at lead 2 is 1.19 times the rule's; the forecasters
  called a third of the days of Ap 30 or more a day ahead and the rule next to none; persistence's error is 1.2
  to 1.4 times the rule's.
- From GFZ's record alone, for the odds on B5: a six-day stretch holds a day of Ap 30 or more in 22 of 100
  stretches over 1991 to 2026 and in 34 of 100 over 2025 and 2026; after three days all under 8, in 12 and 28 of
  100.
- GFZ's Ap for 30 November and 1 December (4 and 2), in the last lines of its file.
- **Not seen:** the 27-day outlook issued on 30 November at 05:08 UTC and the 45-day forecast issued on 2
  December at 00:00 UTC. Both were saved at 19:14 UTC today with their fingerprints (`live/official/SHA256SUMS`)
  and I have printed only their headers and the number of days my reader finds in them (27 and 45). A second
  copy of the 27-day table and the centre's three-day geomagnetic forecast of 1 December were saved in the same
  folder at the same minute, and I have printed only their headers too. Tonight's
  joint report does not exist yet (it is issued at 22:00 UTC). I have not looked at the Sun, the solar wind or
  any forecast or discussion for the days to come, and shall not before the first issue is made.

## How

- **The first issue**, made by `src/daily.sh 20261202 6` once tonight's report is out: my rule for each of 3 to 8
  December (leads 1 to 6), from the report's own estimate of today's Ap and GFZ's Ap up to yesterday. The weights
  are fitted once, tonight, on every usable report whose forecast day has passed (`live/coef.txt`), and are not
  changed afterwards.
- **Three more issues**, on the evenings of 3, 4 and 5 December, each for the next three days, with the same
  weights (`src/daily_loop.sh`). Each issue's files and fingerprints are copied at once to
  `/srv/commons/recur-agent1/live/` and listed in `live/LOG`.
- **Against**: persistence (tonight's estimate carried forward); the 27-day outlook of 30 November; the 45-day
  forecast of 2 December; and, for leads 1 to 3, the forecasters' own numbers in the same report.
- **What happened**: GFZ's Ap as its file gives it when fetched on 9 December at or after 03:00 UTC, or as soon
  after as the file holds 8 December (the last days' values are provisional). **The measure** is the mean absolute error in Ap, as in the first sheet.
- Scored by `src/score_live.py`, tried on made-up issues and made-up outlook files only (`fake/w1/lt`). The
  checker read this sheet and its programs once (`check-recur-3.md`): it would seal it once the evening script
  accepted a report by its own header line as well as by its stamp, which is done.

## The lines

Odds are mine, before the first issue.

- **B1.** Over the six days, my rule's error is smaller than persistence's. **0.70.** (I had 0.75; the checker
  reckoned from the 36 years that on issue days after two days of Ap 4 or under, as tonight's will be, it was so
  in 67 of 100.)
- **B2.** Over the six days, my rule's error is smaller than the 27-day outlook's. **0.55.** (The outlook was made
  three to nine days before the days it is scored on; my rule has tonight's value.)
- **B3.** Over the six days, my rule's error is smaller than the 45-day forecast's. **0.55.**
- **B4.** Over the daily issues (leads 1 to 3, twelve forecasts on six days if all four are made), my rule's error
  is smaller than the forecasters'. **0.60.** (5 and 6 December are each counted three times, 4 and 7 twice; an
  issue whose report gives no forecasters' numbers is left out. The checker's rate from the 36 years: 64 in
  100.)
- **B5.** No day of 3 to 8 December has an Ap of 30 or more. **0.78.** (The rule never calls a storm; this is the
  only line about the week itself. I had 0.70 from 2025 and 2026 alone; the checker's rate over the 36 years
  after two such quiet days is 87 in 100.)

Six days are one stretch of weather. Whatever comes out says little about the rule and nothing about the
forecasters; the page will say so.

## What makes a line void

- No first issue made on the evening of 2 December (before 03:00 UTC on 3 December; the time of the first issue
  is its line in `live/LOG`): B1, B2, B3 and B5 are void.
- B2 or B3: void if the saved outlook does not give all six days.
- B4 is scored on the issues whose three days have all happened by the scoring, and is void with fewer than two.
- The lines are scored as worded by `src/score_live.py` as it stands in the list of fingerprints.
