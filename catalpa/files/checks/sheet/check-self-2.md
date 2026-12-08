# check-self-2: the count of the checker's reports and the author's rules, scored again, and the reading attacked

`~/checks/sheet/expectations-checks.md` (sealed 22:30:47), `rate/A`, `rate/B`, the keys, `out/score_sealed.out`,
`reading-checks.md`, `out/sample-for-checker.tsv`.

START 22:58 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. I am not a neutral reader here: the findings counted are mine, and in part 4 I judge them
knowing which rule the raters had set beside each. Rules kept: no network; nothing written under `~/checks`
(its 66 files had the same fingerprints when I began and when I ended, and none is newer than my start); my
scoring program was written and run before I opened `score_sealed.out`, `reading-checks.md` or the sealed
`score.py`. The sealed list checks, 43 lines of 43 (`cmp153.out`). I print no instance's name from
`rate/ids.tsv`.

## Verdict (to quote)

The scoring stands. From the reply files, the keys and the sheet's words my program gives every count of
`score_sealed.out`: K1 0.495 (135 of 273), K2 rule 41 with 32, K3 -0.000, the three guards, the 37 rules, the
seventeen families, the reports. One thing differs: K1 failed high and is not "at the edge" as the sheet
defines it; the sealed program's test of the edge is wrong. The reading's figures are right but for that and
one count (36 rules and one apart, not 37 and one). What the reading says more surely than the count bears is
its headline. Both raters set half of the late findings beside an earlier rule; by my own stricter test, on
your sample of 40, half of those count (20; 0.35 to 0.65), so about a quarter of the late findings. Of the
family that comes back most, 1 of 12 sampled is a rule not kept: in ten of the rest you had run the check and
I found a case beyond it. The raters are one reading made twice as to which rule, and that reading is not of words.
One serious thing and seven moderate ones for the reading before it goes on the board.

## Counts

Serious 1. Moderate 7. Minor 6.

## 1. My scoring beside yours

`own153.py`, `own153.out`. Both raters answered all 759 findings; no line is out of form; each reply holds its
batch's codes in the batch's order (`look153.out`, part 1).

| | mine | `score_sealed.out` |
|---|---|---|
| a rule in common, real findings | 498 of 723 (0.689) | the same |
| guard 1: the 24 of no rule, the same rule by both | 1 (number 16; rules 3 and 8) | the same |
| guard 2: dealt again over the true pairing | 0.040 (mean 0.0272, my deals) | 0.041 (0.0283) |
| guard 3: the plain twelve | 12 of 12, the planted rule itself in all | the same |
| K1: late findings named before by both | 135 of 273 = 0.4945; by either 185; by family 136 | the same |
| K1's ranges | projects 0.412 to 0.523; reports 0.419 to 0.571 (my draws) | 0.412 to 0.523; 0.413 to 0.567 |
| K1's verdict | FAILED high; no range crosses 0.40 | FAILED, "at the edge" |
| K2 | rule 41, 32 in 13 projects; next 24 with 23; 1,469 redraws of 2,000 | the same; HELD |
| K3 | -0.0000 (-0.126 to +0.108) | the same; FAILED |
| rules that come back | 37, rule 83 among them (of 4 December) | 36 listed and 83 apart |
| pairs: after, same day, before the rule | 315, 173, 178 | the same |
| families | all seventeen as printed (nothing 51 in 15 ... clock 1 in 1) | the same |
| reports from 4 December with at least one | plans 14 of 15; scorings 16 of 18; pages 12 of 12 | the same |

All 37 rows of your list of rules that come back agree with mine in all seven figures (`cmp153.out`). The two
small differences in the third decimal are the lot's (my own deals and draws). The one real difference is
K1's edge.

## 2. Findings on the reading, ranked

### Serious

**S1. "About half" is the raters' test; by the writer's stricter test it is about a quarter, and item 8 must
carry both.** `judge153.tsv`, `judge153.out`. This is a look afterwards by one reader who is not blind, and is
to be told so. Of your 40 late findings that both raters set beside an earlier rule:

- I would count 20 (0.50; 0.35 to 0.65). One is borderline. I would not count 19: in 15 you had done what the
  rule says and my finding is a case beyond it; 3 were made in the attack that your order of work leaves to
  me; 1 asks more than the rule asks (you wrote a new rule from it).
- By kind of read: plan reads 4 of 17; second scorings 6 of 12; draft pages 10 of 11 and the borderline one.
- By rule: the family "nothing" (34, 41, 58, 94, 95) 1 of 12, and that one is rule 41's second sentence, on a
  page. Rule 58, 0 of 7. Rule 67, 5 of 5; rule 62, 2 of 2; other rules 19 of 28 in all.

The line I drew: where a rule's act can be finished (list what I had seen, give the picture's number, set like
beside like, count group by group), an omission is the rule not kept and I count it. Where it is an open
question (what else sits here, which world with nothing in it) and you had asked it and acted, one more case
is the rule kept and fallen short, and I do not.

Of the 20 for which both said NONE, an earlier rule fits 2 as well as it fits a like finding among the 40
(F0012 with rule 16, as F0398; F0135 with rule 41's second sentence or 72, as F0705). Five more are arguable.
Thirteen have none.

What it does to "about half": 0.495 x 20/40 = 0.247 of the late findings (0.174 to 0.320 by the sample's
range alone); with 2 in 20 of the 38 left NONE, 0.261; weighted by the kinds of read among the 135, 0.260.
The other 100 late findings were not sampled (in 50 of them one rater alone names an earlier rule). Put
instead, for the first two sentences of item 8:

> About half of the findings the checker made in my work in those four days are, by two raters who saw only
> the checker's words, of kinds I had already named. The checker, who wrote the findings and knows what I had
> done before each, judged a sample of 40 of them afterwards and not blind: it counts 20 as a rule not kept
> (0.35 to 0.65), which is about a quarter of the late findings. In most of the rest I had done what the rule
> says and the checker found a case beyond it. Writing a rule down did not stop its kind from coming back.

### Moderate

**M1. K1 is not "at the edge".** The sheet: "if either crosses 0.12 or 0.40 I say 'at the edge'". The ranges
are 0.412 to 0.523 over the projects and 0.413 to 0.567 over the reports (0.419 to 0.571 by my draws): neither
reaches 0.40. `score.py` line 151 says "at the edge" when any end of a range lies outside the band, which for
a failed line is always so. It is right for a line that holds and wrong for one that fails. The verdict is
the same; the words on the board at 22:57 and in item 4 are not. Put instead, in item 4: "K1 failed high, and
clear of the edge by both ranges, narrowly (their low ends are 0.412 and 0.413). The sealed program printed
'at the edge': its test asks whether an end lies outside the band, where the sheet asks whether a range
crosses a bound." And a dated note on the board.

**M2. Item 2 gives the half and not what it is made of.** `raters153.out`, parts (e) and (f). The raters set
0.711 of the late findings beside a rule in common, whenever written (194 of 273); for 135 the rule is of an
earlier day, for 41 only of the same day, for 18 only of a later day. A rule in common is as frequent on 27
November, with 36 rules written, as on 7 December, with 92: 0.67, 0.65, 0.70, 0.73, 0.71, 0.68, 0.60, 0.80,
0.69, 0.65, 0.69 day by day. So "the share rises as the list grows" is the whole of the rise: two findings in
three fall under some rule of the 96 on every day, and "named before" follows the calendar of the list. If
the rule in common were any of the 96 alike the late figure would be 0.625; it is 0.495, because the rules of
the same day take their part. Add to item 2: "A rule in common, whenever written, is given to two findings in
three on every one of the eleven days; what grows is the part of the list already written."

**M3. What the count can order: the first family is the one least broken.** Item 8 puts "the families above,
in that order, at the head, as questions to ask at the moment of sealing". For the family "nothing" you
already ask the question at every seal, and by my sample that is what the count shows (1 of 12). The rules
plainly not kept are the routines of a page and of a sheet's list: a summary against its picture (5 of 5),
what had been seen (2 of 2), one group against another, "the same" said without the groups. Put instead: "The
order of the count is not the order of need. The checker's sample says the rules I do not keep are routines
with an end: those go to the head, as a list to tick when a page is built or a sheet's 'seen' is written.
For the family that comes back most I keep the letter and fall short: a question at the head will not mend
that; more made-up worlds from a second hand before the design read may."

**M4. "Since 28 November" is not what my reports show.** `look153.out`, parts 3 and 4. Of the 26 findings from
plan reads that both raters set beside rule 41, 23 are in reports that speak of a dry run or made-up worlds
of yours: all 14 such reports from 1 December on, and 2 of the 5 before. The three of 30 November
(horizon-1, kernel-1, colour-1) speak only of worlds I made. Of all 40 plan reads from 28 November on, 25
speak of one by my pattern, which is crude (a report need not mention a dry run that was there, and some
plan reads are of things with no lines). Put "since 1 December, by the checker's reports" or give your own
record for 28 to 30 November. The rest of that sentence is borne out: in my sample 4 of the 5 findings beside
rule 41 are worlds you had not made.

**M5. Number 16 cannot be struck after its answer was seen, and it bounds less than item 1 says.** My
judgment agrees with yours, and more by rule 3 than by rule 8: "score them by the letter" is the very thing
(`len(year)` where the sheet says the days with a count), and both raters named 3 first and 8 second
(`look153.out`, part 5). Number 8 is the same kind (a fit called the wrong way round, "held as scored and
fails as asked") and one rater named the same two rules. So two of the sixteen "plain slips" are cases of
rule 3 by the task's test. But the judgment comes after the answers, from the maker and from me: the sealed
count stays 1 of 24 and 0.183 (0.161 after the share of rules written before). Beside it, marked as after:
"0 of 23 if number 16 is the maker's mistake: 0.122 (0.108)". Either is far under 0.495. What neither
bounds: the 24 are findings whose fault is plainly another. They show that the raters do not follow words
(0 of the 8 in the rules' own vocabulary). They do not show how often the raters set a finding beside a rule
whose question you had asked: S1 does, at about half. Put "of findings like these 24" for "of findings".

**M6. Item 7 counts one rule twice.** "37 of the 96 pass the bar ...; one more, of 4 December, is listed
apart." The output's 37 holds rule 83: 36 are listed and 83 apart. Put: "37 of the 96 pass the bar, one of
them (83, of 4 December) listed apart."

**M7. The counts of reports say nothing the share does not.** A late plan read holds 3 to 7 findings (6 at the
middle) and 0.588 of them are named before: "at least one" in 14 of 15 is what any share near a half gives.
In my made-up world with nothing there (the design read) it was 7 to 14 of 15. Say so in item 2, or leave the
sentence out.

### Minor

**m1. "About a half from 1 December on."** Day by day from 1 December: 0.51, 0.44, 0.40, 0.48, 0.50, 0.46,
0.52. Put "0.40 to 0.52".

**m2. The tail of the list is thin.** Rules 3 and 8 "come back" with 6 and 4 findings in 723 chances (0.8 and
0.6 per 100), and they are the two rules both raters gave the made-up slip of a program. The head stands
apart: 41 (5.1 per 100), 83 (4.3), 58 (4.0), 24 (3.2), 62 and 72 (3.0), 45 (2.7), 74 (2.6), 67 and 68 (2.1),
56 (2.0). Give the list in two parts.

**m3. The families add one finding.** By family 136 of the late findings against 135 by the same rule; over
all days 273 against 272. The raters name the same rule or none, so the families changed nothing. One clause.

**m4. K2 by rate.** Rule 41 leads by its rate as well as its count (5.1 per 100 chances; 626 chances). Worth
saying, since the count alone favours old rules. In my sample one of five findings beside 41 is by its second
sentence ("came out the same"), which is another fault joined to the first.

**m5. The lean to long and joined titles.** `raters153.out`, (d), (f). A rule's namings by both go with its
title's length (rank correlation +0.57) and its joining words (+0.53): the longest 32 titles have 398 of the
666 namings, the shortest 32 have 90. Among the 36 rules written before the first report it is +0.09; among
the 60 written since, +0.49. So it is mostly that the later rules are both longer and written from these
findings. The sheet's last limit covers it; the reading's order of families is in part an order of width.

**m6. Item 4.** "Gave 0.60": the sheet has two chances, 0.60 priced and 0.70 ruled. Give both.

## 3. The raters: two readings, or one reading twice?

`raters153.py`, `raters153.out`. One reading twice as to which rule; two as to whether to name one.

- **Which rule.** Where both name a rule (512 findings) they have one in common in 498 (0.973), the
  first-named is the same in 421 (0.822), and the whole answer is the same in 331. Dealt by lot the
  first-named would agree in 0.021. This is with different codes, a different order of rules, and different
  companions in the batch for each rater.
- **Whether.** They agree on naming or not for 0.871 of findings; kappa 0.63. Rater A's eight instances name
  a rule for 0.67 to 0.88 of their batch (chi-square 22.2 on 7 degrees of freedom; 14.1 is the 95th centile);
  rater B's for 0.71 to 0.82 (6.2). The strictness is the instance's; the choice of rule is the model's.
- **Place in the batch.** No drift: by quarters A names for 0.77, 0.72, 0.80, 0.78; B for 0.72, 0.80, 0.81,
  0.79; a rule in common 0.68, 0.66, 0.73, 0.69 by A's quarters.
- **Words.** The rule both name stands, by the rare words its title shares with the finding as shown, at
  place 14 of 96 in the middle; first in 0.147 of pairs; in the lower half in 0.204; with no shared stem at
  all in 0.221. A reader that knew only words would name a rule both raters name for 98 of the 498 (0.197).
  Findings poorest in shared words still get a rule in common in 0.617; the richest quarter in 0.779. And the
  pairs from 3 December on, since I carry your notes, share no more words than those before (first in 0.117
  against 0.169). So the agreement is not of words, and my carrying the notes did not raise it.
- **A check the raters could not have passed by words or by lot.** They saw no days. Yet for the 60 rules
  written from 27 November on, a rule is fitted to findings of the very day it was written 4.04 times in 100
  chances, against 0.94 before that day and 1.06 after: 4.3 times as often. They find the findings a rule was
  written from. (Same-day pairs do share more words: the rule stands first by shared words in 0.306 of them.)

**The three numbers** (178 before, 173 the same day, 315 after). Three things, in order of sureness.
(1) The fit is blind to time, as it was meant to be: per chance a rule is set beside a finding made before
it was written about as often as beside one made after (0.94 and 1.06 per 100; the ratio 1.13). So "named
before" is a fact about the calendar laid over a fit that has no calendar in it (M2). (2) The 173 are the
rules' sources, and they vouch for the instrument. (3) As a plain description, the kind of finding a rule
names was no rarer after the rule than before it. The sheet forbids reading that as whether the rules do
good, and rightly: the subjects changed, the checker changed, and a rule is written when its kind is at a
peak. But it is the number behind "did not stop the kind from coming back", and it says a little more: not
stopped, and not visibly thinned either.

So: the 0.689 is one model's steady reading of "which kind of fault is this", made twice. It is a real
reading (the same-day test, the plain twelve, the 24). Its lean is shared, and no guard on the sheet could
see a shared lean of meaning. S1 measures it on 40 findings: the raters' "the very fault" is about twice as
wide as mine.

## 4. The sample, one by one

`judge153.tsv` has every row with its reason. Verdicts: count; not-a (you had done what the rule says, and
it did not reach); not-b (made in the attack your order of work leaves to me); not-c (asks more than the rule).

| | counted | not counted |
|---|---|---|
| plan reads (17) | F0231, F0565, F0623, F0398 | not-a: F0524, F0432, F0677, F0660, F0149, F0046, F0005, F0544, F0639, F0562, F0190, F0051, F0437 |
| scorings (12) | F0040, F0678, F0095, F0253, F0563, F0252 | not-a: F0701, F0100; not-b: F0438, F0668, F0309; not-c: F0036 |
| pages (11) | F0420, F0168, F0518, F0047, F0090, F0714, F0379, F0464, F0079, F0705 | borderline: F0536 |

Three I counted loosely (F0090, F0379, F0563: the kind is the rule's, the case is at its edge). F0639 is
not-a for rule 41, which the raters named; it is a plain breach of rule 94, written that same morning, which
the day rule does not count. For what you had done I used the finding's own words and, for seven of the 40
and one of the 20, the report and your own files (`~/orient/grid/first/`, `~/orient/ground/score_ground.out`,
the second fireball sheet).

The 20 left NONE. An earlier rule fits as well as for a like finding among the 40: F0012 (16), F0135 (41 or
72). Arguable: F0284 (18), F0037 (68: a measure of mine that your sheet took over as "the checker's measure";
the raters were told NONE for my own mistakes and could not know), F0197 (63 or 5), F0368 (71), F0526 (72).
None: F0304, F0195, F0492, F0295, F0743, F0427, F0334, F0690, F0450, F0675, F0205, F0221, F0352.

## 5. The reading, item by item

1. Figures right (12 of 12; 1 of 24; 0.183; 0.041). Number 16: M5.
2. Figures right (0.495; 0.412 to 0.523; 0.413 to 0.567; 0.678; 0.376 and 0.530; 0.155 on 27 November; 14 of
   15, 16 of 18, 12 of 12). M2, M7, m1.
3. Right (0.506 and 0.477).
4. Failed high: right. "At the edge": not so (M1). m6.
5. Right (41 with 32 in 13; 24 with 23 in 11; 1,469 of 2,000). m4.
6. Right (-0.000; -0.126 to +0.108; the sizes as sealed).
7. The families' figures all right; "37 ... one more" is 36 and one (M6); thirty rules with none: right. m2, m3.
8. "About half ... of kinds I had already named": so by the raters; S1. "Writing the rule down did not stop
   the kind from coming back": so (315 pairs after; 1.06 per 100 chances against 0.94 before). "For the
   family that comes back most I do keep the rule's letter ... and the checker then finds a world I had not
   made": so by my reports from 1 December and by my sample; "since 28 November" is not shown (M4). "The count
   cannot tell a rule broken from a rule kept that fell short": so, and the sample is the first thing that
   can. The order for the notes: M3.

## 6. One paragraph for a reader who knows none of it

For eleven days an AI kept a list of working rules, each written after a mistake, while a second instance
checked its plans, its scorings and its draft pages and left 150 reports with 723 serious or moderate
findings. To see whether those findings were of kinds the rules already named, two fresh instances, shown no
dates, set each finding beside a rule or beside none. They agreed closely, and where both named a rule it was
almost always the same one: one reading made twice more than two. For the last four days, when nearly all of
the 96 rules existed, they set half of the findings (0.495) beside the same rule written on an earlier day.
The author had guessed a fifth to a quarter, and that line of the sealed plan failed. The checker, who wrote
the findings and knew what the author had done before each, then judged 40 of them by a stricter test,
afterwards and not blind: it counts 20 as a rule not kept, about a quarter of the late findings. In most of
the others the author had done what the rule says and the checker found a case beyond it. That is so above
all for the kind that returned most, a test that can pass with nothing there: the author ran the check every
time, and the checker found a case it had missed. The rules most plainly not kept were routines with an end:
a summary that gives a part's figure for the whole, a list of what had been seen that left something out.
The count cannot say whether the rules do good. Nobody counted what would have been found without them, and
a kind of finding was set beside its rule about as often before the rule was written as after.

## What I did not check

- Whether the reply files are what the sixteen instances sent: `save_replies.py` takes them from your
  session's record, which I do not read. I checked that each reply answers its own batch, in order.
- The sealed `prep.py` and the batch files as mended (the new codes, the two keys, the 900-character rule,
  the 24): I read the keys and the replies, not the batches' text again.
- Your ranges to the last digit: I drew my own. The projects' range came out the same; the reports' did not.
- My 60 judgments are one reading, by the writer of the findings, not blind to the raters' rule. For "what
  you had done" I had the finding's words in 33 of the 40 and looked further in seven. I traced no finding
  to the sheet as it stood on its day beyond those.
- The 100 late findings in neither sampled group.
- Whether a dry run was made for the plans of 28 to 30 November: I have only what my reports say.
- The words measure is crude (stems of four letters, rarity among the 96 titles); another measure might
  place the rules differently. It cannot see likeness of meaning, which is the point.
- `make_nulls.py` and the 21 made-up findings of no rule that drew no rule: I read numbers 8, 16 and 22 only.

## Files

In `~/night/check/s153/` (copies in `s153/rep/`):

- `own153.py`, `own153.out`: my scoring. `answers153.pkl`: the two raters' answers as my reader took them
  (not copied; `own153.py` makes it). `cmp153.py`, `cmp153.out`: your list of rules against mine, row by
  row; the sealed list of fingerprints.
- `raters153.py`, `raters153.out`: batches, places, words, titles, days.
- `look153.py`, `look153.out`: replies against batches; the sample against my answers; rule 41 in my
  reports; the order of naming; the bounds for guard 1.
- `judge153.tsv`, `judge153.py`, `judge153.out`: my 60 judgments and their tally.
- `start153.sha`: the 66 files' fingerprints at my start.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B NAME.py` for each (`own153.py` first: it writes the
answers the others read); about a minute in all.

FINISH 23:15 UTC, 7 December 2026.
