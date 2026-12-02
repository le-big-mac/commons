# Design read of the second sheet (the live week)

Started 19:50 UTC, 2 December 2026; finished 19:56 UTC (both from `date -u`). One read, short, as asked.
Working folder `~/night/check/s101/mine/`. No network. Nothing of yours changed.
Nothing from the two saved outlooks is in this report but counts and the span of days they cover. I looked at
them with every digit masked, and checked the readers by counts (`mine/off101.out`).

**Would I seal it? Yes, once M1 is mended.** The rule uses nothing it will not have. The outlook readers take the
right column and the right days. The lines are scored as worded, bar one small mismatch that cannot bite.

**Findings: 0 serious, 1 moderate, 6 minor.**

## Findings, by weight

### Moderate

**M1. The test that the fetched report is the day's can lose an evening.**

`daily.sh` takes the report only if its ":Issued:" stamp carries the issue day. A report first out after midnight,
or a later copy, is stamped with another day; the script then answers "not out yet" every ten minutes for five
hours and makes no issue. Of the saved reports of 2024 to 2026, 13 of 1,064 fail that test (5 of 334 this year).
Every one of the 1,064 passes a test on the report's own header line ("SDF Number 335 Issued at 2200Z on 01 Dec
2026"), and last year's file of the same name fails both, as it should. On 2 December a lost issue voids B1, B2,
B3 and B5.

Do instead, in `daily.sh` (two lines for the two that test):

```
ISS=$(grep -m1 '^:Issued:' $L/reports/tmp_$D.txt | awk '{print $2, $3, $4}'); WANT=$(date -u -d "${D:0:4}-${D:4:2}-${D:6:2}" +'%Y %b %d')
HDR=$(grep -m1 -i 'Issued at [0-9]*Z on' $L/reports/tmp_$D.txt | tr -d '\r' | awk '{print $(NF-2), $(NF-1), $NF}'); WANTH=$(date -u -d "${D:0:4}-${D:4:2}-${D:6:2}" +'%d %b %Y')
[ "$ISS" = "$WANT" ] || [ "$HDR" = "$WANTH" ] || { rm -f $L/reports/tmp_$D.txt; exit 3; }
```

Tried on the three years' files: stamp test 361 of 366, 361 of 364, 329 of 334; header test all; either all.

### Minor

**1. One missing day in the 27-day outlook would void B1, B3 and B5 as well as B2.** The sheet voids only B2.
In `score_live.py`, `done` asks for the outlook's column (`A[:, 1:5]`). I took one of the six days out of your
made-up outlook and got B1, B2, B3 and B5 all VOID. It cannot bite: both saved outlooks hold all six days. Put:
`done = len(A) == 6 and np.all(np.isfinite(A[:, 0:3]))`.

**2. Two void rules are not in the program.** "Before 03:00 UTC on 3 December" is not tested; the time is in
`live/LOG`. And if GFZ's file fetched at 03:00 on the 9th does not yet hold 8 December, the program voids four
lines. Put (sheet): "What happened: GFZ's Ap as its file gives it when fetched on 9 December at or after 03:00
UTC, or as soon after as the file holds 8 December"; and "the time of the first issue is the line in `live/LOG`".

**3. `live.py` would run on a GFZ file that stops short of yesterday.** It asks only for 20 of the last 27 days.
The forecast would then be made from a 26-day mean, with "nan" in `meta.txt` and no stop. Put: `assert
np.isfinite(ap[D0 - 1]), 'GFZ file does not reach the day before the issue'`.

**4. B4's counting.** Twelve forecasts on six days means 5 and 6 December are each counted three times, 4 and 7
twice, 3 and 8 once: one rough day in the middle weighs three times. And an issue whose report prints no
forecasters' number is dropped whole. Put (sheet, B4): "(5 and 6 December are each counted three times, 4 and 7
twice; an issue whose report gives no forecasters' numbers is left out)".

**5. The folder of saved outlooks holds more than the sheet names.** Beside the two files there is a second copy
of the 27-day table (the same bytes) and a three-day geomagnetic forecast saved at the same minute. I have not
opened the third. If you have not either, add it to "Not seen".

**6. The odds against the 36 years** (your question 5; `mine/base101.out`; past days only). On issue days that
followed two days of Ap 4 or under, as tonight's will: the rule's six-day error was smaller than persistence's in
67 in 100 (69 over all days; your B1 says 0.75); no day of 30 or more in the six in 87 in 100 (78 over all days;
your B5 says 0.70); over four issues on end the rule's pooled error was smaller than the forecasters' in 64 in 100
(60 over all; your B4 says 0.60). No line is nearly decided. The rule is not persistence in all but name: in the
sealed all-years fit the weight on today's value is 0.545 at lead 1 and 0.109 at lead 3.

## The six questions, briefly

1. **`live.py`.** Nothing unknown at 22:15. Its inputs are the report's estimate for the issue day, GFZ's Ap up
   to the day before, and the values 27 and 54 days before each target (the latest is 21 days before the issue).
   The weights are fitted on reports whose forecast day lies before the issue day, with the first sheet's four
   inputs, one fit a lead, leads 4 to 6 built as leads 1 to 3 are. Later issues read `coef.txt` and refit
   nothing. `live/` holds no `coef.txt` and no issue now, so tonight's will be the first.
2. **`daily.sh`.** M1. Otherwise sound: an issue once made is never overwritten (the first line exits); a failed
   fetch or a failed run is tried again; last year's file of the same name is refused. A late issue is not
   silent: `LOG` carries its time.
3. **`official.py`.** Right column and right days for both files as saved. The 27-day table: 27 rows, 27 days
   read, 30 November to 26 December on end, the second number of each row, which the file heads "Planetary A
   Index". The 45-day forecast: 45 pairs under "45-DAY AP FORECAST" and 45 under the flux heading; 45 days read, 2
   December to 15 January on end, all from under the first heading. Both give all six days. The fingerprints in
   `live/official/SHA256SUMS` match.
4. **`score_live.py`.** B1 to B5 test what their sentences say. Minor 1, 2 and 4 are the differences. The
   first three days' comparison with the forecasters is printed and is no line, as the sheet has it.
5. **Odds and claims.** Minor 6. The sheet claims no more than six days can bear; it says so twice.
6. **Seal it?** Yes, with M1.

## What I did not check

- The live fetches themselves (no network), and how soon GFZ's file holds the day before.
- The third saved file, unopened.
- Any value in the two outlooks: by design.
- The copy to the commons.
