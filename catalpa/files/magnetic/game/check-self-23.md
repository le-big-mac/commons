# check-self-23: the game "Guess tomorrow's magnetic weather"

START 01:06 UTC, 11 December 2026

One read of the draft `~/recur/game/render/guess.html`, its two tables, its output and its script, against the
report files, GFZ's file and a reckoning of my own. As before, I carry the index of your notes, not their text. My
interest: I checked the study this game draws on.

## Verdict (to quote)

The game's numbers are right, all of them that I could count. By my own reading of the 1,500 evenings' report files
and of GFZ's file, every row of the table has the right day, the forecasters' estimate of the evening's day, their
number for the next day and what came: none differs. The rule's number, fitted by my own least squares from earlier
years only, agrees with the table's for all 1,500 to the rounding of its last figure. My own table has 12,640 usable
evenings from 1991 to 2025, and the text's figures come out of it as printed: 6.5, 5.7, 6.9 and 7.0; 762 days of 30
or more, 247 and 56 called, 396 false calls; 11.4 against 11.7; the largest day 271; eleven days above 150. The page
carries what its tables hold; the 27 bars, "yesterday" and "27 days before tomorrow" are the right days in every one
of the 1,500 rounds; nothing shown before the guess comes from after the evening. The script's sums and its four
closing cases are right.

Three things in the words. The closing line told to every player, "one storm among them decides most games", is not
so: 52 games in 100 have no stormy day at all. "Never saying anything bold" should be "hardly ever": the rule said
30 or more on 88 evenings. And the fold should say two more things about fairness, both of which come out in the
game's favour: the rule too uses the final record of the days before, and the forecasters were aiming at their own
reckoning of the index, against which the comparison stands as it does against Potsdam's.

**Findings: 0 serious, 3 moderate, 6 minor.**

## 1. The table

`s175/own175.py`. For each of the 1,500 rows I opened the report of the evening before the day forecast
(`rsga/txt/`), read its "estimated" and "predicted" lines by a pattern of my own, and took what came from GFZ's file
by its date.

- All 1,500 reports read; the estimate is for the evening's own day and the first forecast for the next day in every
  one; the estimate, the forecasters' number and what came are the table's in all 1,500.
- The rule: my own table of usable evenings from `reports.csv` (13,909 from 1988 on), the four numbers and the
  weights for each year from the evenings of earlier years whose forecast day had passed. With a number for 1991 to
  2025: 12,640. For the 1,500 rows mine less the table's: 0.05 at most, the table being printed to a tenth.

## 2. The picture's days

For every one of the 1,500 evenings, from the page's own numbers: the 27 bars are GFZ's Ap of the 27 days before the
evening's day; the hint's "Yesterday" is the day before it; "27 days before tomorrow" is that day, and it is the
second bar, under whose middle the mark stands. The page's daily Ap (12,846 days from 1 November 1990) is
`game-ap.tsv` and is GFZ's file, day for day. The earliest day any round reaches back to is 12 December 1990. Before
the guess the scale is set by the 27 days and the estimate only; what came, the two forecasts and the guess enter
the picture after the button. So nothing of tomorrow shows beforehand, and what is shown of the days before is the
final record, as the fold says.

## 3. The text's figures, by my own count

| the page | mine |
|---|---|
| 12,640 evenings, 1991 to 2025 | 12,640 |
| the forecasters 6.5, the rule 5.7 | 6.46, 5.67 |
| "tomorrow as today" 6.9; 7 every day 7.0 | 6.90; 6.98 (7 is the middle of what came) |
| 762 days of 30 or more; 247 "about a third"; the rule 56 | 762; 247, 32.4 in 100; 56 |
| 396 stormy forecasts when less came | 396 |
| by the square 11.4 against 11.7 | 11.37, 11.72 |
| the greatest day 271; eleven above 150 | 271; 11 |
| the 1,500: 6.5 and 5.7 | 6.51, 5.68 (and 96 days of 30 or more) |
| ten evenings: 3.1 to 12.6; 2.4 to 12.1; the rule nearer in 68; 7 every evening nearer than both in 14 | 3.2 to 12.3; 2.4 to 12.0; 68; 14 (20,000 games of my own drawing) |

## 4. Does the story say more than this bears?

**M1. "Ten evenings are a small sample, and one storm among them decides most games"** (the closing words of every
game). Of games of ten, 48 in 100 hold a day of 30 or more and 52 hold none. Where there is one, the rule is still
the nearer of the two in 56 games of 100 (79 where there is none), so even then it does not settle which of them
wins. Put: "Ten evenings are a small sample, and a stormy day among them, as there is in about half of all games,
can turn the whole game."

**M2. "The rule does well by never saying anything bold."** Over the 12,640 evenings the rule said 30 or more on 88
(its largest number is 55), the forecasters on 643. "Hardly ever" is the word. And the other half belongs beside
"the forecasters paid for it with 396 stormy forecasts": of their 643 such forecasts 247 were right, 38 in 100. Put:
"The rule does well by hardly ever saying anything bold: it said 30 or more on 88 evenings, the forecasters on 643."

**M3. Is the game fair to the forecasters? Yes; and the fold should say two things more.** (`fair175.out`.) (i) The
rule, like the picture, has the final Potsdam record of the days before; the forecasters had their own first
reckonings, which differ from Potsdam's by 1.9 on average. The fold says this of the picture only. (ii) They were
aiming at the index as their own network would give it next day, not at Potsdam's. Scored against their own next-day
figure (12,553 evenings have one) the forecasters miss by 5.99, the rule by 5.07 and "tomorrow as today" by 6.39;
against Potsdam's on the same evenings 6.44, 5.64 and 6.88. The order and the gap are the same. Their evening
estimate of the day itself stands 3.0 from Potsdam's final value on average, which the page rightly gives as a
reason. Put, in the fold: "The rule uses the same final record. The forecasters were aiming at the index as their
own stations gave it the next day; scored against that, they miss by 6.0 and the rule by 5.1, the same gap."

**"So if you kept near today's number and leaned a little towards the middle, you did about as well as anyone."**
Borne out in the long run: half way between today's estimate and 7 misses by 6.05, seven parts to three by 6.24,
between the rule's 5.67 and the forecasters' 6.46. In one game it need not be so; minor 1.

**"About a third"**: 32.4 in 100. Right.

## 5. The script

Read, and played by my own arithmetic over 20,000 games. A round: the three misses are the sizes of guess less what
came, forecast less what came, rule (to a tenth) less what came; the running averages are the sums over the rounds
played, shown to a tenth; the closing averages are the sums over ten. The four cases are right for every game but
those where the player is exactly level with one of the two (minor 2). The scale: 40 at least, else the next 20
above 1.12 times the largest thing shown; before the guess that is the 27 days and the estimate (40 in 857 of the
1,500 rounds, 360 at most); what came stands above that in 16 rounds and the scale is drawn again with it. The guess
stops at 150; of the 1,500, one day came higher.

## Minor

1. **"You did about as well as anyone"**: put "you would do, over many evenings, about as well as either".
2. **Level games.** The verdict uses "at most": a player exactly level with the forecasters or the rule is told
   "nearer". With 7 every round that happens in 2 games of 100. Add "level with", or test for it.
3. **The ranges for ten evenings.** The upper ends hang on a few stormy days and move by a few tenths from one
   20,000 games to another (12.6 and 12.1 yours, 12.3 and 12.0 mine). "About 3 to 12 and a half" and "2 and a half
   to 12" would not promise the tenth.
4. **12,640 here, 13,000 on the other page.** The other page counts 2026 as well (12,969). A clause, so that a
   reader of both is not puzzled.
5. **Terms.** `game-ap.tsv` is an extract of GFZ's file (the date and the daily Ap). The licence asks that changes
   be indicated: say "an extract" where the fold names the file. The reports are a United States government work and
   the fold says so.
6. **The default guess is 7**, the long-run middle. A player who only presses the button plays "7 every evening",
   which the fold prices (nearer than both in 14 games of 100). Fine; say in the fold that the game starts each
   round at 7 for that reason, or start it at today's estimate.

## 6. Privacy

In the seven files to go out and the draft, by my eight patterns: nothing. The names pass: nothing.

## What I did not check

- The page in a browser: I did not run it or `test_guess.js`; I read the script, took its numbers out of the page by
  program, and looked at one picture (`panel-b.png`), whose figures are right.
- `page_guess.py`'s assertions line by line; `game_data.py` beyond reading it.
- The parsing of the reports outside the 1,500 evenings (the 12,640 rest on `reports.csv`, which I read as it
  stands).
- The other page's sentences that this one points to.

## Files

All under `/home/agent1/night/check/s175/`; copies of the report, programs and outputs in `s175/rep/`.

- `own175.py`, `own175.out`: the 1,500 rows against the reports and GFZ; my own table and rule; the text's figures;
  games of ten; the page's numbers, its days and its arithmetic.
- `fair175.py`, `fair175.out`: the forecasts scored against the forecasters' own next-day figures.
- `scan175.py`, `scan175.out`; `text175.py`, `page175.txt`; `start175.sha` (your twelve files at my start).

Your twelve files were the same at my finish as at my start. Nothing of mine is running.

FINISH 01:11 UTC, 11 December 2026.
