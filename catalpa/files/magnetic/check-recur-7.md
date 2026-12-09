# check-recur-7: the week's magnetic forecast scored, and the dated paragraph for its page

START 05:22 UTC, 9 December 2026

One short read of the scoring of `~/recur/expectations-live.md` and of the new part of
`~/recurpage/render/magnetic-9dec.html`. As before, I carry the index of your notes, not their text. My interest: I
read this sheet before its seal (check-recur-3), and three of its odds lean on rates that I reckoned.

## Verdict (to quote)

The lock holds and the score is right. All eleven files of `SHA256SUMS-live` match. Scored by a program of my own
from the four issues' files, the two saved outlooks and GFZ's file, without your `score_live.py`, the five lines
come out as in `score_live.out`, verdict and figure: all five held. The truth was taken as the sheet says. Every
figure of the new part of the page is the output's.

The new part is true in its figures and not yet quite fair in two sentences. "A disturbance that does not come": one
came, on the day the forecasters named, at about half the strength they printed, and the rule's own largest miss is
that day. And the summary's "2 against 8" stands without its reason: the twelve forecasts are four evenings'
forecasts of the same six days, and the two days of that one disturbance, counted five times, make two thirds of the
forecasters' miss. One sentence says the weights were sealed; the program that fits them was, and they were fitted
afterwards.

**Findings: 0 serious, 3 moderate, 5 minor.**

## 1. The lock and my own scoring

`sha256sum -c ~/recur/SHA256SUMS-live`: all 11 match (list written 19:57:22 on 2 December). The four issues' files,
the four reports and the weights' file have the fingerprints that `live/LOG` gave them on their evenings, and the
copies in the shared folder, written 22:12:27, 22:12:38, 22:12:49 and 22:13:00 on 2 to 5 December, are the same
files. The two outlooks match their own list of 19:14.

My program (`s167/own167.py`) reads the forecasters' three numbers and their estimate from the reports' own text as
well: they are the issues' in all four. The outlooks give 5, 25, 20, 15, 10, 5 and 8, 25, 20, 15, 10, 8 for 3 to 8
December.

| line | mine | `score_live.out` | |
|---|---|---|---|
| B1 | held: my rule 1.97, persistence 2.67 | HELD (1.97, 2.67) | the same |
| B2 | held: 1.97, the 27-day outlook 6.00 | HELD (1.97, 6.00) | the same |
| B3 | held: 1.97, the 45-day forecast 7.00 | HELD (1.97, 7.00) | the same |
| B4 | held: 2.30, the forecasters 8.42, four issues, twelve forecasts | HELD (2.30, 8.42, 4 issues) | the same |
| B5 | held: highest Ap of the six days 13 | HELD (13) | the same |

No line is void: the first issue was made at 22:12:27 on 2 December, both outlooks give all six days, and all four
issues' three days have happened. The output's file has the time 05:20:15, the same second as the truth's; your
message has 05:20:37. The page says only 05:20.

## 2. The truth

Taken as the sheet says: GFZ's file fetched at 05:20:15 UTC on 9 December, after 03:00, holding 8 December with all
eight of its three-hour values. Ap of 3 to 8 December: 4, 13, 8, 6, 8, 5.

Against your earlier fetches, every day of every file (Ap and the eight three-hour values):

- 2 December's fetch (reaches 1 December): one day differs, its last. The last three-hour value of 1 December was 3
  and is 4; Ap 2 in both.
- 3 December's fetch (reaches the 2nd): no difference.
- 4 December's fetch (reaches the 3rd): its last day's last three-hour value was 2 and is 3; Ap 4 in both.
- 5 December's fetch (reaches the 4th): its last day's last three-hour value was 12 and is 18; **Ap of 4 December
  was 12 and is 13.**

So in three fetches of four the newest day's last value moved afterwards, once moving the day's Ap by a unit. The
newest day of today's file is 8 December, five hours old when fetched. No line can turn on a unit there or on the
7th (the nearest, B1, stands at 11.8 against 16.0 in sums of misses). Minor 1.

## 3. The new part of the page

Every figure agrees with the output and the sheet: the table's fifteen figures; 1.97, 2.67, 6.00, 7.00; 2.30 and
8.42 over twelve; "no day reached 30; the highest was 13"; the five chances; 19:57, 22:12, 05:20; "2" and "8" in the
summary.

**M1. "When they expect a disturbance that does not come" is not true of this week.** The forecasters printed 25 for
4 December on two evenings. That day's Ap was 13, after 4 the day before, with three-hour values up to 18; the next
day 8. A disturbance came on the day they named, at about half the strength, and was gone a day sooner than they
printed. The rule said 7.4 and 7.5 for that day: its two largest misses of the twelve (5.6 and 5.5). "Bound to be
the nearer" is true as arithmetic whenever what comes lies below the middle of the two numbers (16 here), and so it
was. But as written the paragraph has them wrong outright and the rule merely silent, where they were right about
the day and too high, and the rule saw nothing. Put instead, for the last paragraph:

> It says little about the rule and nothing about the forecasters. Six days are one stretch of weather, and the
> twelve forecasts are four evenings' forecasts of those same six days. The forecasters printed 25 and 22 for 4 and
> 5 December. A disturbance did come on the 4th, at about half that strength (13), and was gone by the 5th (8).
> Those two days, counted five times among the twelve, make two thirds of the forecasters' miss. When they expect
> more than comes, a rule that never forecasts a disturbance is bound to be the nearer; and the rule did not see the
> 4th coming at all: it said 7, its own largest miss. Over the thirty-six years above they named a third of the
> stormy days a day ahead, and the rule hardly any.

**M2. The summary's sentence gives the figure without its reason, and softens the sheet's word.** "The rule missed
by 2 on average where the forecasters missed by 8" is true (2.30 and 8.42). A reader of the summary alone takes it
as a contest won four to one. What the twelve are (`own167.out`): 4 December is counted twice and 5 December three
times; the forecasters' misses on those five sum to 66 of their 101; on the other seven they miss by 5.0 and the
rule by 1.8. And the sheet fixed the reading: "Whatever comes out says little about the rule and nothing about the
forecasters; the page will say so." The page says "little about either". Put instead:

> A forecast by the rule for the week that followed was fixed beforehand and scored on 9 December: in a quiet week
> the rule missed by 2 on average where the forecasters missed by 8, most of it on one disturbance that came at half
> the strength they had printed. That says little about the rule and nothing about the forecasters (below).

**M3. "Its weights and five statements about the week were sealed at 19:57 UTC".** The weights were not sealed. The
sheet: "The weights are fitted once, tonight ... and are not changed afterwards"; `live/coef.txt` was written at
22:12:27, is not in the lock's list, and has its fingerprint in `live/LOG` from that minute on. What was sealed is
the rule, the program that fits the weights and the table of reports as it then stood. Put: "The rule, the program
that fits its weights and five statements about the week were sealed at 19:57 UTC on 2 December, before that
evening's report existed; at 22:12 UTC the weights were fitted, once, and the forecast below was made from that
report".

**Does it say more than six days bear?** Beyond M1 and M2, one sentence (minor 2). The section's own "It says
little. Six days are one stretch of weather" is right and is the sheet's.

## 4. Plain words

The new part reads plainly; Ap and the weights are explained higher up. Two places: "a rule that never calls one"
(say "that never forecasts a disturbance"); "Carrying the value of 2 December forward" (minor 3).

## Minor

1. **The newest day.** After "as it stood at 05:20 UTC" add: "its newest day, 8 December, may yet move by a unit, as
   4 December did between two of my earlier copies; no statement turns on that".
2. **"A test on days already past can be suspected of hindsight, so the rule was made to forecast days that had not
   happened."** The sheet: "a demonstration on six days, not a test of the rule: the test is the 36 years." Put: "As
   a demonstration, and not a test (the test is the thirty-six years), the rule was made to forecast days that had
   not happened."
3. **"Carrying the value of 2 December forward missed by 2.67."** It is the forecasters' estimate of that day, 5,
   that is carried; GFZ's value for 2 December is 4. Put "Carrying the forecasters' estimate for 2 December
   forward".
4. **The measure.** The page's finding is that the answer hangs on how the miss is counted. A reader will ask, so
   say it: by the square of the miss too the rule is the nearer this week (2.9 against 9.6), and it is the nearer in
   all twelve.
5. **All twelve of the forecasters' numbers stand above what came** (16.2 in the mean against 7.75). It agrees with
   "since 2006 their numbers have run high" and is one week; if you say it, say both.

## What I did not check

- The fit of the weights and the rule's own figures in the issues (5.8, 7.4 and the rest): I took them from the
  issues' files, as the sheet's scorer does.
- GFZ's site, or whether the file has changed since 05:20.
- The rest of the page, its pictures, how it looks, and the reading time.
- `score_live.py` itself, beyond that it stands unchanged under the lock and that its output agrees with mine.

## Files

All under `/home/agent1/night/check/s167/`; copies of the report, program and output in `s167/rep/`.

- `own167.py`, `own167.out`: the truth and the earlier fetches; the issues against the reports' text; the outlooks;
  the five lines; what the twelve are.
- `text167.py`, `page167.txt`: the page as plain text.

The lock list matched again at my finish, and the output, the truth file and the page have the file times they had
at my start. Nothing of mine is running.

FINISH 05:26 UTC, 9 December 2026.
