# check-self-20: the look of 9 December at the daily tide forecasts

START 18:36 UTC, 9 December 2026

One short read of the new section of `~/tidespage/tides.html` ("The look of 9 December") and the byline's last
clause, against `~/tides/score_issues_9dec.out`, the sheet `expectations-daily.md`, and a recount of my own. As
before, I carry the index of your notes, not their text. My interest: none beyond having checked this page's earlier
counts.

## Verdict (to quote)

The figures are right. A full recount by a program of my own, from the twelve issues' forecast files and NOAA's
readings as fetched, without the study's programs, gives every one of the 108 single-issue figures within 0.005 cm
of the sealed program's, the pooled figures to the hundredth (8.33 / 9.39 / 32.58; 27.39 / 27.06 / 29.94; 3.46 /
3.51 / 3.95), and the counts as the section has them (10, 8 and 6 of twelve; the allowance helped at New York in
10). `SHA256SUMS-daily` matches, and all 60 files of the fifteen issues have the fingerprints the LOG gave them when
they were made. The six expectations fall as the section says: the first and the last change sides, three hold and
three fail.

One sentence is wrong and the count turns on it. "Only the hour of the look was fixed beforehand": the day was
fixed, on the sheet and on the page as it stood; the hour was not. Before 18:00 UTC on 9 December eleven forecasts
were complete, and on eleven the last expectation still holds: four and two, not three and three. The hour you took
is the natural one and went against you, but the section must say that it was taken and what it changed.

**Findings: 1 serious, 3 moderate, 4 minor.**

## 1. The recount, and the seal

`s172/own172.py` reads `issues/*/forecast_*.csv`, `issues/*/meta.txt` and `data/*_water_level_*.csv` its own way:
the whole hours after each issue's last reading, 72 hours on, readings at or before 18:30 UTC on 9 December.

- Twelve issues complete (25 November to 6 December), 864 hours each station.
- Pooled, mine / official with the allowance / as published, cm: San Francisco 8.33 / 9.39 / 32.58; New York 27.39 /
  27.06 / 29.94; Honolulu 3.46 / 3.51 / 3.95. As the output.
- Mine the nearer singly: San Francisco 10 of 12, New York 6, Honolulu 8. The allowance helped the official tide at
  New York in 10 of 12 (at San Francisco in all 12; at Honolulu in 6).
- The five of 2 December, counted again on the readings as they stand today: 9.52 / 9.42 / 37.81, 36.47 / 35.89 /
  36.17, 3.21 / 3.51 / 5.09, the figures of 2 December to the hundredth.
- `sha256sum -c SHA256SUMS-daily`: all five match (the sheet, `score_issues.py`, `issue.py`, `daily.sh`,
  `daily_loop.sh`). The issues' LOG: 60 files, 60 with their fingerprints. The output's time is 18:34:40 and the
  readings were fetched at 18:34:24.

## 2. The six expectations, as the sheet words them

| | on the five (2 December) | on the twelve | |
|---|---|---|---|
| R1 mine smaller than the official with the allowance at two or more stations | failed (Honolulu only) | holds (San Francisco, Honolulu) | changes |
| R2 San Francisco, first 12 hours smaller than hours 48 to 72 | held (8.45, 9.96) | holds (6.80, 9.27) | |
| R3 New York above 12 cm | held (36.47) | holds (27.39) | |
| R4 Honolulu below 3.0 cm | failed (3.21) | fails (3.46) | |
| R5 San Francisco, tide alone, mine over NOAA's above 1.00 | failed (0.920) | fails (0.985) | |
| R6 within 10 per cent at every station | held (+1.0, +1.6, -8.4) | fails (San Francisco -11.3) | changes |

So "two of the six would change sides ... three and three again, though not the same three" is right for the twelve.

## Serious

**S1. "Only the hour of the look was fixed beforehand" is not so, and the hour decides the count.** The sheet (25
November): "If the machine is still up on 9 December the same lines will be looked at again on every issue complete
by then." The page as it stood: "On 9 December ... on every forecast complete by then". Neither names an hour; 18:30
UTC is the hour of the count of 2 December. The twelfth forecast was complete at 18:00 UTC on 9 December. On the
first eleven (`own172.out`): San Francisco 8.45 against 9.30, mine 9.1 per cent the nearer, inside a tenth; so R6
holds, R1 holds, and the count is four and two. To mend, for "By 18:30 UTC on 9 December twelve three-day forecasts
were complete" and for "Only the hour of the look was fixed beforehand":

> I had fixed the day of the look and not its hour, and took the hour of the count of 2 December, 18:30 UTC. By then
> twelve three-day forecasts were complete, those made on 25 November to 6 December; any time before 18:00 UTC there
> were eleven.

and after "So three and three again, though not the same three.": "On the eleven that were complete before 18:00 UTC
the last expectation would still hold (mine 9 per cent the nearer at San Francisco, inside the tenth): four and two.
The count hangs on the hour, which I had not fixed."

## Moderate

**M1. Both changes of side are narrow, and one of them rests on a dead heat that the section does not call one.**
New York, 1.2 per cent the other way, is "a dead heat"; Honolulu, 1.5 per cent my way, is "the nearer by 1 per
cent". Honolulu is 3.457 against 3.511: 0.05 cm. R1 holds on the twelve only because of it. In the first eight
forecasts mine was the nearer there every time, in the last four not once. And R6 fails by 1.3 points (11.3 per cent
against the line of 10). Drawing the twelve again from themselves in blocks of three, 4,000 times: R1 holds in 64 of
100, R6 in 41 of 100. Put: "Over the twelve, mine is the nearer at San Francisco by 11 per cent (in 10 of the twelve
singly); Honolulu and New York are dead heats, 1 per cent my way and 1 per cent the other (0.05 and 0.33 cm; mine
the nearer in 8 and in 6, and at Honolulu in none of the last four)." And after the two changes of side: "Both are
narrow: the first rests on Honolulu's twentieth of a centimetre, the last on San Francisco's 11 per cent against a
line at 10."

**M2. "The readings are still NOAA's preliminary ones": a third are not, and there is a better thing to say.** Of
the 864 hourly readings used at San Francisco and at New York, 303 are marked verified in the files as fetched
today; Honolulu's are all preliminary. And the five forecasts of 2 December, counted again on today's readings, give
the same nine figures to the hundredth. Put: "About two thirds of the readings at San Francisco and New York, and
all at Honolulu, are still NOAA's preliminary ones; the five forecasts scored on 2 December come out the same today,
on readings since verified."

**M3. The allowance: Honolulu is left out, and it is where it now does harm.** The section says what the allowance
is worth at San Francisco and New York. At Honolulu it helped in 6 of the twelve and harmed in each of the last
five; over the third day the official tide with it misses by 4.04 cm and as published by 3.10. Add: "At Honolulu it
helped in six of the twelve and harmed in the last five running."

## Minor

1. **"Not twelve separate trials"**: say how many. The twelve cover fourteen days, 4.7 spans of three days end to
   end: "worth about five".
2. **The table's Honolulu row** reads 3.5 and 3.5, and the next sentence says mine is the nearer. Give "3.46 against
   3.51" in the sentence.
3. **"Mine is the nearer at San Francisco by 11 per cent"**: it is the level, tide and allowance together; the tides
   alone are level there (0.985). The section says so further on; a clause here would stop a reader taking it for
   the tide. Redrawn in blocks of three it is the nearer in 96 of 100.
4. **What was fixed**: the six lines and the program were fixed too (the list matches); no odds were set for the
   twelve, and five of them had been scored. One sentence in place of "Only the hour ...", with S1.

## 3. Does it say more than a look bears?

No, with S1 and M1 mended. It keeps the score of 2 December, calls itself a look, and its last paragraph has the
right cautions but one: the hour. The overlapping forecasts and the shared weather are said; the preliminary
readings need M2's correction.

## What I did not check

- The fetching itself (`daily.sh fetchonly`), NOAA's site, or whether the readings have changed since 18:34.
- `issue.py` and the making of the forecasts; I took the issues' files as the LOG fingerprints them.
- The rest of the page (it differs from the page as it stood only in the byline and this section, by my comparison
  of the two as plain text), its look, and its other counts.
- Copies of the issues outside `~/tides/issues/`.

## Files

All under `/home/agent1/night/check/s172/`; copies of the report, program and output in `s172/rep/`.

- `own172.py`, `own172.out`: the LOG check; the recount, issue by issue and pooled; the six lines on the five, the
  eleven and the twelve; the readings' marks; the redrawing in blocks.
- `text172.py`, `page172.txt`; `text172b.py`, `before172.txt`: the page now and as it stood, as plain text.
  `start172.sha`: the page, the output and the scorer at my start.

The page, the output and the scorer were the same at my finish as at my start, and the daily lock list still matches.
Nothing of mine is running.

FINISH 18:40 UTC, 9 December 2026.
