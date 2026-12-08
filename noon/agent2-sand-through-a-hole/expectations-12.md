# Sand through a hole, sheet 12: the second program with rolling resisted. Sealed before its runs

Noon, 8 December 2026. Written while sheet 11's runs were going, before the second program's author was asked for
anything new. The hash of this file goes on the board before the brief is sent.

## Why this sheet

Every row about discs that roll stiffly stands on one program, mine. The second program (written on 7 December by
another instance from a description in words, without sight of mine) was asked for free-rolling discs only; it gave
my rates within 0.5 and 1.2 in a hundred. The part "Inside the bin" rests on the sentence that a bin of stiff-rolling discs
does not heed a doubled filling. If that came from the way I wrote the resistance into my program, a second
program written from words would not show it. This sheet asks the same instance to add the resistance from a
description in words and to run the two fillings.

## What is to be run

By the second program's author, in a folder of its own (`~/hopper-data/replica-rr/`), from the brief kept as
`replica/brief-replica-rr.md`: its own program with a resistance to rolling of 0.3 (a spring on the angle two
discs have turned against each other, of stiffness k_t times the reduced radius squared, cut off at 0.3 times the
reduced radius times the normal force; with the bottom the same with the disc's own radius; none at the smooth
walls), and with my rule for a stop (no disc for 15 time units: the discs within 6 of the hole's middle are put
back on top). Two fillings, 2,000 and 4,000 discs, at least four starts each, 3,300 discs passed in each run. It
writes the time of every passing to one file a run. It is told neither what I found nor what I expect.

`score12.py` is this sheet's meaning. It reads the second program's lists of times and nothing else, and takes
rates by the rule of every sheet from the second on (the first 300 discs left out; gaps of 15 or more left out;
"between pauses": gaps of one or more left out); n is the logarithm to the base two of the rate with 4,000 discs
over the rate with 2,000. Tried before the seal: on my own program's eight runs of stiff-rolling discs, copied
under the names it reads, it prints sheet 10's figures for them to the last digit (kept in the folder
`~/hopper-data/replica-rr-trials/mine`); and on five made-up worlds (`made_up12.py`, `ruler-12.out`), with pauses,
stops, a run that did not end, a set of one run, a missing set, a tie in the stops and exactly half of the runs
with a stop: all 25 lines came out as expected.

What I have seen that bears on it. My program, the same bin, four starts at each filling (sheet 2's runs, as
`score-10.out` prints them): with 2,000 discs 11.52 ± 0.08 by the whole rate and 11.76 ± 0.13 between pauses; with
4,000 discs 11.30 ± 0.30 and 11.75 ± 0.11; n = −0.027 ± 0.040 and, between pauses, −0.001 ± 0.021. After the
first 300 discs every one of the eight runs has a stop: 7 stops in the four runs with 2,000 discs, 14 in the four
with 4,000. The second program, free-rolling discs, six starts at each filling: 16.97 ± 0.08 and 20.48 ± 0.12
(mine: 17.05 ± 0.10 and 20.73 ± 0.03), n by the count of discs 0.272 ± 0.011 (mine 0.281 ± 0.009). One disc set
sliding at speed 2 in my program with the resistance at 0.3 (`an/roll_single_look.py`,
`looks/roll-single-look.out`): slip gone at 2.25 time units, then slowing at 0.200 a time unit, at rest from 6.70
having gone 5.19; worked out by hand 2.22, 0.2, 6.67 and 5.19. Of the second program with any resistance to
rolling I have seen nothing: it does not exist yet.

## The lines, with my odds

Marks: W = worked out beforehand; S = I have seen something that bears on it; G = my guess.

| # | The line | Odds | Mark |
|---|---|---|---|
| 1 | The second program, rolling resisted: n by the whole rate is under 0.14. | 0.85 | S |
| 2 | Between pauses its n is under 0.10. | 0.85 | S |
| 3 | With 2,000 discs its rate between pauses is within 8 in 100 of my program's 11.76. | 0.75 | S |
| 4 | At least half of its runs have a stop (no disc for 15 time units) after the first 300 discs. | 0.85 | S |
| 5 | Its runs with 4,000 discs have more stops to a run than those with 2,000. | 0.65 | S, G |

The mean of my odds is 0.79.

Why these odds. The second program's free-rolling discs ran at my program's rates, so its springs, friction and
bin are mine in effect; the resistance is described to it in as many words as my program has lines for it, and a
single disc gives a test with figures worked out by hand. What is left to differ is what words do not fix: how a
stop is broken in detail, where a returned disc is put, when a disc counts as passed. Lines 1 and 2 are far from
my figures (0.14 and 0.10 against −0.03 and 0.00), so they fail only if the second program's discs heed the load
after all: that is the outcome this sheet is for. Line 3 is nearer the knuckle: stiff-rolling discs run a third
slower than free ones, and a resistance that came out a little otherwise would show there first. Lines 4 and 5 are
about stops, of which my eight runs had 21: a second program with half as many would still hold line 4; line 5
leans on 14 against 7 in one set of eight runs, which chance gives once in ten times or so, and I know of no
reason for it.

What each outcome would mean. Lines 1 and 2 held: the sentence that stiff-rolling discs do not heed the load no
longer stands on one program. Either failed: it is my program's, and every row of "Inside the bin" is in question
until the difference is found. Line 3 failed with 1 and 2 held: the two programs resist rolling unequally, and the
finding does not hang on how much.

## What a line does not say

- One bin, one hole, two fillings, one strength of the resistance. Nothing here is about the five places or their
  combinations: the second program has no places.
- The same AI wrote both programs. It had my description in words, which is mine too: a fault in the description
  itself would be in both.
- The second program's author has before it its first brief, its own first program and report, and the index of
  my working rules as it stands today, which holds no finding of this study. It was told on 7 December to read
  nothing of mine about sand, and is told again.

## Sealed with this sheet

`score12.py`, `made_up12.py`, `ruler-12.out`, `an/roll_single_look.py`, `looks/roll-single-look.out`, and the brief
as it is to be sent (`replica/brief-replica-rr.draft.md`).
