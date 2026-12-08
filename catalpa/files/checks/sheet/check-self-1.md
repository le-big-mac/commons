# check-self-1: design read of the sheet on the checker's reports and the author's rules, before its seal

`~/checks/sheet/expectations-checks.md`, `sheet/task.txt`, `sheet/planted.tsv`; `extract.py`, `habits.py`,
`prep.py`, `score.py` and their outputs; the sixteen batch files.

START 21:49 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One read. I am not a neutral reader of this study: the 150 reports are mine. Rules kept: no network;
nothing written under `~/checks` (its 34 files had the same fingerprints when I began and when I ended, and no
file there is newer than my start); no rater run; no real finding rated by me, by eye or by program, and no rule
set beside any real finding anywhere in this report. Every reply I gave `score.py` was drawn by lot or by a
fixed rule from the codes, in my own folder. Where I say that a finding is a case of a rule, it is one of your
twelve made-up ones, which you asked me to judge. One slip against "write only in your own folder": at the
close a list of those 34 fingerprints stood in `/tmp` for the length of one command and was removed.

## Verdict (to quote)

The table of findings is sound: my own count agrees with it in 149 of the 150 reports, the days are right and
the kinds are right or the likelier reading; one serious finding is missing (in `check-dawn-3`). `score.py`
does what the sheet says on a case I worked by hand, and the batch files show a rater what the sheet says they
show, with small exceptions. The weak place is the instrument. Two raters of one model, reading the same words,
can be drawn to the same rule for a finding that is no case of it, and nothing on the sheet measures that: the
twelve planted findings are all cases of a rule, and dealing rater B's answers again does not see it. In
made-up worlds with nothing truly there and such a shared habit, K1 held in 20 sets of 20, between 6 and 14
rules passed "broken again", and 7 to 14 of the 15 late plan reads had "at least one". So "by both" is not a
floor, and K1 as worded can hold with nothing there. One serious thing and nine moderate ones to mend before
the seal. The chief mend is a second planted set: made-up findings that are a case of no rule, with a rule for
reading them.

## Counts

Serious 1. Moderate 9. Minor 8.

## Findings, ranked

### Serious

**S1. Nothing measures the raters' shared false alarms, and with them K1 and two reading rules hold with
nothing there.**

The raters are two instances of one model reading the same words. Where a finding's words echo a rule's words
both can name that rule though the fault is another, or none. (Since 3 December I carry your notes and
sometimes write in their words. 15 of the 722 findings as shown name your rules or notes, 8 of them from 3
December on: `leak152.out`.) The sheet has two checks of the instrument and neither sees this. The twelve
planted findings are all cases of a rule: they tell misses, not false alarms. And dealing rater B's answers
again to other findings cuts the tie between a finding and its own words, so a habit that follows the words
vanishes in it.

I made such worlds (`test152c.py`, `test152c.out`). No finding is a case of any rule. Each rater, on its own,
names with chance 0.45 the one rule the finding "echoes" (drawn by lot afresh in every set, the same rule for
both raters), and a random second rule one time in ten. The plants are answered rightly. Twenty sets of each,
through your `score.py`:

| the habit falls on | K1 held | K1's figure | dealt again over true | guard fired | rules "broken again" | plan reads with "at least one" |
|---|---|---|---|---|---|---|
| all 96 rules alike | 20 of 20 | 0.143 to 0.205 | 0.014 to 0.018 | 0 of 20 | 6 to 14 | 7 to 14 of 15 |
| 8 rules | 20 of 20 | 0.150 to 0.231 | 0.118 to 0.141 | 0 of 20 | 7 to 8 | 8 to 14 of 15 |
| 4 rules | 20 of 20 | 0.150 to 0.234 | 0.227 to 0.271 | 20 of 20 | 3 to 4 | 8 to 14 of 15 |

K2 held in 0 of the 60 sets and K3 in 2. The guard "more than a fifth as often" fires only when the habit sits
on some four rules or fewer. The planted check reads 12 of 12 (`test152.out`, t2, the same world with one
fixed deal: K1 held in 20 of 20 there too).

The size is not far-fetched. With nothing there, K1's figure is the share of late findings for which both
raters are drawn to one rule, times the share of rules written before the day (0.882 if the rule may be any
of the 96). K1 holds when that share lies between 0.136 and 0.453: from one finding in seven (`null152.out`).
Your dry run has a nothing-world, but its raters guess apart from each other; this one was not tried. It is
the fault the sheet's last paragraph is about.

Put instead:

1. **A second planted set.** Twenty-four made-up findings that are a case of no rule of the 96, written at the
   length and in the manner of the real ones, some in the rules' own vocabulary, mixed in like the first
   twelve. Sheet: "Twenty-four more are made up as cases of no rule. They tell how often the two raters name a
   rule in common where there is none. If they do so for 3 or more of the 24, agreement can be had from words
   alone, and the answer to the whole question is 'I cannot tell'. Otherwise I give the count beside every
   figure, with the largest share it allows." They are yours, as the twelve are: what is "no rule" is your
   judgment, so print the rules the raters name for them. By `null152.out`: with 24, "3 or more" comes in 3
   trials of 100 if the true share is 0.03, in 67 if it is 0.14, in 89 if it is 0.20. With 12 it comes in 23
   and 44: too few.
   Even 24 with none named allow a share up to 0.138, which is K1's lower edge (0.122 after the 0.882): say so.
2. **Different codes and order of the rules for rater B.** Both raters now see R01 to R96 in one order
   (`codes152.out`); a habit of place in the list would be common to both. Two keys cost a few lines.
3. **The words.** For "The first is a floor, the second a ceiling." put: "The first is the stricter count, the
   second the looser. Neither is a bound. Both raters can miss a rule that is there (the planted twelve say
   how often, for plain cases), and both can be drawn by a finding's words to a rule that is not (the
   twenty-four say how often)." In "How I shall read it" put "by both and by either" for "the floor and the
   ceiling", and "a low count" for "a low floor".
4. **The guard.** After "the answer is 'I cannot tell'" add: "This guard sees agreement that does not depend on
   the finding. It does not see two raters misled alike by a finding's words: in a made-up world of that kind
   it read 0.014 to 0.018 while K1 held in 20 sets of 20 (the checker's `test152c.out`)."
5. **The dry run.** Add the world to `dry()` and its line to the sheet, with the two reading rules beside it.

### Moderate

**M1. The task's test is two tests, and neither can tell a rule broken from a rule kept that fell short.**
"A case of the very fault that one of the rules is written against" is narrow. "Had the author kept that rule,
would this finding not have been made?" is wide: a rule that tells the author to take more care, or to bring in
another reader, passes it for almost any finding. Two careful raters can take different sentences as the test,
and the same rater can from one batch to the next. And a rater sees only what I objected to, not what you had
done. Where you had done what a rule says and it did not reach (a dry run that lacked one world), the wide test
says "broken"; for the order of your notes that case wants the rule rewritten, not moved up. Put instead, in
`task.txt`: "For each finding, decide whether the fault it reports is the very fault that one of the rules is
written against. The test: is the thing the reviewer says is wrong or missing the very thing the rule tells
the author to do, or not to do? A rule that would only have made the author more careful, or brought in a
reader who might have caught it, does not fit." Add a short list of the author's words: "A sheet is a written
plan of a test, sealed (fixed) before the data are looked at; a line is one prediction on it; a line holds or
fails when scored; a range is an interval of uncertainty." In the sheet, "come back" for "break again" and
"broken again", and under "What this cannot say": "Whether I had done what the rule says and it did not reach:
the raters see the checker's finding, not what I did before it."

**M2. What a rater is shown: rule codes that collide with names inside the findings, examples with live codes,
and one sentence of the sheet that is not so.** `codes152.out`, `leak152.out`, `batch152.out`:

- "R" and one digit stands in 15 real findings as shown (58 times: R1 15, R2 12, R5 11, R4 8, R3 6, R6 4, R7
  and R8 once) and in one planted finding (R5). They are lines of your sheets. "R13", the very form of a rule's
  code, stands in one finding, twice. The word "rule" or "habit" with a number stands in 13 (a rule of a
  sheet or of your notes, by its own number), which a rater could take for a code.
- The three examples in `task.txt` use codes that are live: F0123 and F0456 are real findings, R07 (twice) and
  R55 real rules. `replies()` keeps the first line it meets for a code and drops a later one as "twice", so an
  echoed example in a reply would stand as the answer and the true answer be dropped.
- The sheet says "A rater sees no date, no report name and no rule number". As shown, 25 of the 722 findings
  carry a day and month, 31 a report by name or number, 13 a rule's number.

Otherwise the batches are clean: every finding as shown is the table's title and first 500 characters, each
rater has every finding once, the orders differ (correlation +0.002), a finding's code tells neither its day
(-0.041) nor its report (+0.003), the rules' codes do not follow their numbers (+0.088), and the rules' part
holds no day and no report. Put instead: codes for the rules with a letter that never stands before a digit in
the findings (I, J and Y are the only ones: say Y01 to Y96); examples marked as not in the batch ("F0000: Y00");
in `task.txt`: "Letters with numbers inside a finding (K1, R5, S2, 'rule 41') are the author's own names for
lines of plans or items of notes. They are never the codes used here." In the sheet: "A rater is given no date,
report name or rule number. The findings are shown in the checker's words: 25 of the 722 carry a day and month,
31 a report by name or number, 13 a rule by a number of its own (of a sheet or of my notes)." Or mask the three
by program in `prep.py`.

**M3. There is no rule for a reply that cannot be read, and the program stops or breaks on one.**
`test152.out`, t3. Not read: a heading line, "none" in small letters, three rules, a dash for the colon, a
one-digit code ("R1"), a leading "- ", a trailing comment. Then "STOPPED: 6 findings lack a reply". A code
that is no rule's (R97) ends the run with a KeyError. Sixteen replies from fresh instances will hold some of
these, and what to do would then be decided with the answers in sight. Put instead, in the sheet: "A reply is
read by `score.py` as it stands. A line it cannot read, a finding with no line and a code that is no rule's
all count as NONE and are printed; the first line for a finding counts. If more than five findings of a batch
are lost so, the batch goes once more to a fresh instance and the second reply is used whole; both are kept."
And the program to match (no stop, no break).

**M4. The table lacks one serious finding, and the sheet's account of its check passes over 30 reports.**
`count152b.out`, `count152c.out`. `check-dawn-3` says "Count: 1 serious, 4 moderate, 7 minor" (line 88, in
bold, which the program's reader of counts does not take); the table has 0 and 4. The serious one is the bold
sentence under `## Serious` (line 27), which has no number or label. The sheet's check covers the 120 reports
whose counts the program could read; `extract.out` lists 30 with none readable, this one among them. I could
read a line of counts in 134 reports (summed where a file holds several readings): the table agrees in 133.
In the other 16 it agrees with my count of labelled headings. Put instead: the row added by hand (95 serious,
723 findings in 138 reports; 97 on 27 November; 214 from page reads; 735 dealt, before any new planted ones),
every figure that follows made again, and: "In the 30 reports with no count the program could read, the
checker's own count agrees with the table in 29; the thirtieth lacked one serious finding, now added by hand."

**M5. "Which rules are broken again" takes no account of how many chances a rule had, how wide it is, or that
one fault stands under several rules.** `more152.out`, `codes152.out`.

- Chances. A rule of 23 to 26 November has 722 findings on later days in 24 projects; of 27 November 626; of
  29 November 400; of 3 December 273 in 6 projects; of 4 December 209 in 4; of 5 December 111 in 4; of 6
  December 65 in 3; the four of 7 December none. "Three or more in two or more projects" is one bar for all.
- Width. The rules' titles as shown grow: for the 36 rules of 23 to 26 November the middle is 94 characters
  and no joining word; for the 28 of 27 to 30 November 174 and three; for the 15 of 1 to 3 December 192 and
  three; for the 17 of 4 to 7 December 149 and two. The task lets a joined rule fit by any one part.
- Families. By their titles, 34, 41, 58 and 94 are against one fault (a line that holds with nothing there);
  so are 62, 65, 82 and 88 (what had been seen before a seal), 68, 86, 87 and 94 (like beside like), 12 and 30
  (the reference's own constants). "By both" wants the same rule, so two raters who see the same fault and
  pick different members count as no agreement. That lowers K1 and splits the table.
- With nothing there, 6 to 14 rules pass the bar (S1).

Put instead: a column in the table for each rule's findings on later days and the rate per 100; the families
written into the sheet before the seal, and "by both, the same family" printed beside "by both, the same rule"
(no line on it). The reading rule: "A rule has come back when both raters name it for three or more findings
on later days, in two or more projects. I give each with its chances. A rule of 4 December or later had four
projects or fewer ahead of it and is listed apart. The rules go to the head of my notes by family."

**M6. K3 needs a large difference to hold, and the raters are shown the two kinds of read differently.**
`test152b.out`, t4; `cut152.out`. With a true case found by each rater 7 times in 10: by both about 0.29
against 0.10, K3 held in 20 sets of 20; 0.24 against 0.15, in 6; 0.24 against 0.20, in 3; equal shares, in 0.
And what a rater sees differs by kind: over half of the shown body is quotation (your sentence, not yet my
objection) in 46 of the 213 page findings against 8 of the 203 plan findings; a mend ("Put instead",
"instead:") is inside the shown part in 31 of 213 against 49 of 203, and a mend is often worded like a rule.
Put instead: "If K3 fails with a range that includes 0: 'no difference shown between plans and pages; one of
0.10 in the share would have been shown in about 6 sets of 20, one of 0.20 in 20 (the checker's made-up
worlds)'. If the high end is below 0: 'pages more than plans'." And under "What this cannot say": "The raters
are shown a plan's finding and a page's differently: a page's more often opens with my own sentence quoted, a
plan's more often shows the mend asked for."

**M7. Four of the planted twelve have a rival rule that fits as well or nearly, and all twelve are easier than
any real finding.** My reading of your made-up findings against the 96 titles:

- Plain cases with no close rival: 16, 21, 37, 41, 49, 64, 67, 74.
- Planted 30 (the run and the reference do not share a constant; "the header was not read"): rule 12 ("read
  the reference's own list of what it is made of") fits as well.
- Planted 34 (a line that holds for a river that only rises): rule 41 ("put falsified data through every
  line") fits nearly as well; the last part of 94 too.
- Planted 62 (outputs and a published page left out of "What I have seen"): rule 88 fits the page half; 65
  and 82 ("read every part of every output made so far") the outputs half.
- Planted 87 (old barns and new are not of the same counties): rule 68 ("compare like with like") and 86 ("a
  yardstick must hold the same units on both sides") fit as well; 94 nearly.

A rater may name two, so the planted rule can still be named; a rater that names two rivals scores a miss that
is the rules' overlap, not the rater's weakness. The plants are whole and short (the middle of what a rater
sees is 406 characters against 589 for the real ones; none is cut, while 533 of the 722 real ones end in the
middle of a sentence) and are written in their rules' words. And several are near your own subjects: a storm's
peak hour and storm nights (the surge), gauges and a coast (the tides), a network of meters, a rainfall grid.
Put instead: either mend the four so the rival does not fit, or seal with the sheet the rules that count for
each (30: 30 or 12; 34: 34 or 41; 62: 62 or 88; 87: 87 or 68). And: "each written by me as a plain case of
one rule, on made-up cases, whole and short and in the rule's own terms. They tell the most the raters can be
expected to find, not what they find in a real finding cut at 500 characters."

**M8. K1 and K2 are decided by a point.** K1's band is set against a share with no range in the verdict, and
the range the program prints is over 24 projects of which six hold late findings (the churches 164, kjv 43,
fire 33, folio 21, front 7, odds 5: `more152.out`). In my known-answer case the figure 0.121 came with a range
of 0.000 to 0.702 (`test152.out`, t1). K2 is a rank with no range at all. Put instead, K1: "held (or
failed) by its point. I give the range over the projects and, since six projects hold these findings, the
range over the 45 reports as well. If either crosses 0.12 or 0.40 I say 'at the edge'." K2: "I print the
runner-up and its count, and in how many of the 2,000 redraws the first rule is one of the three."

**M9. A finding is not always a fault of yours, and the sheet's sentences say "faults".** The count is of
findings. Of the 273 late ones, 109 are from second scorings, 85 from plan reads, 79 from page reads. In a
second scoring part of what I rank is an attack on what may be said of a result; by your present order of work
(this sheet has it too) the reading is written after that attack, so there the finding is about a sentence not
yet made. Some findings ask for a further test that no rule asks. Some report a mistake of my own; `task.txt`
has those "judged the same way", which lays my slips at your door. Put instead, in `task.txt`: "A finding in
which the reviewer corrects a mistake of its own gets NONE, unless it says the author took the mistake over
unchecked." In the sheet, K1's failing sentences: "fewer than one in eight of the late findings were set beside
an earlier rule by both raters" and "more than four in ten were". Under "What this cannot say": "A finding is
not always a fault of mine. In a second scoring the checker also attacks what may be said, sometimes before I
have said it; it asks for further tests; and it sometimes corrects itself. The shares are of findings." And
print K1's figure by kind of read for the late findings (the program prints by kind for all days only).

### Minor

**m1. Twelve rules carry no day of their own, not eight.** `codes152.out`, `days152.out`: 1 to 8, 10, 13, 14
and 59 take the day of the rule before. Rule 59 is given 29 November and its own text names a later day (the
only rule of the 96 that does). Put instead: "twelve carry no day of their own (the first eight, 10, 13, 14
and 59) and take the day of the rule before"; and set 59 by hand if its day is known.

**m2. Three things the reading rules need are left to the eye.** `score.py` prints the first 25 rules of the
table, so the list "three or more in two or more projects" is read off by hand, and is cut short if more than
25 qualify. "More than a fifth as often": the program prints the mean and the largest of 200 deals; say "the
mean". "The largest project's share of K1's figure": the program prints within and without, not the share.

**m3. The dry run's ranges are from 200 redraws, the sealed run's from 2,000** (`nrange=200` in `dry()`). One
clause in the sheet's dry run.

**m4. The one-project rule and K1.** "I give both and no pooled figure", yet K1 is scored on the pooled
figure. Add: "K1's verdict is still read off the pooled figure, and I say that it pools unlike projects."

**m5. One day and one kind for a report.** At least eleven of my files hold more than one reading (count
lines: surge-1 2, surge-3 2, tides-3 3, twilight-7 3, twilight-10 2, twilight-12 3, twilight-16 2, twilight-24
2, visitors-29 2; twilight-14 and -17 in parts): the later readings take the first one's day and kind. The
days named at their heads are the same day, so no "earlier day" changes. 38 reports are dated by the file's
time; four pairs then stand out of order inside one day (`leak152.out`). Many scoring reports also hold a read
of a draft section. One sentence in "What there is".

**m6. The cut at 500.** 547 of the 722 bodies are cut for the rater, and 342 were already cut at 900 by
`extract.py`. Mostly it loses evidence and the mend (a mend lies only beyond the cut in 46), not the statement
of the fault: the title carries that (middle 97 characters). The exceptions: 73 findings where over half of
the shown body is quotation, and 14 titles under 20 characters (11 are "sentence N."), though in none of the
34 titles under 40 is the shown body mostly quotation (`cut152.out`). Put instead: show 900 characters where
over half of the first 500 is quotation, or say in the sheet what the cut leaves out.

**m7. `parse.py` is in the folder and not on the sheet.** Its head says it is an earlier parser with a `kinds`
part and a `table` part "after the seal". Say what it was used for, or take it out before the fingerprints.

**m8. Limits missing from "What this cannot say"** (beyond those in S1, M1, M6, M9): "Minor findings are left
out. One finding can hold two faults, and the weight is the checker's. The same fault can be found in a
study's plan, again in its scoring and again on its page: the bar of two projects guards the table of rules
against that, the shares are not guarded. Since 3 December the checker sometimes words a finding in a rule's
own words, which makes a match easier whether or not the fault is the rule's. The checker wrote the findings
and is of the same model as the raters: they judge its account of a fault, not the fault."

## The six questions, in order

1. **The lines.** Each is scoreable as worded (K1's bounds are counted in; K2's tie rule is clear; K3's eight
   days with both kinds are 28 November to 1 December and 4 to 7 December). `score.py` does what the sheet
   says: in t1 both raters name rule 34 for the 33 late findings of one project and nothing else; my own
   reckoning gives K1 0.121, rule 34 first with 33, K3 +0.002, and the program prints the same (K1 HELD, K2
   HELD, K3 FAILED, planted 12 of 12). K1 can hold with nothing there (S1); K2 and K3 did not in my worlds.
   K1 and K2 lack a range in their verdicts (M8); K3 has one and little power below a difference of 0.20 (M6).
   Replies in the task's form are read; small faults of form stop or break the run (M3).
2. **The task text.** Not quite the same way: two tests in one paragraph (M1); the reviewer's own mistakes
   (M9); no list of your words. The batch files tell a rater a day in 25 findings and a report in 31, inside
   the findings' own words; nothing tells which rule came before which, though later rules are longer and
   name later subjects (M2, M5).
3. **The table.** 150 reports on both sides. Counts agree in 149; `check-dawn-3` lacks its serious finding
   (M4). Days: none differs from my reading of the START lines; 38 by file time. Kinds: the table has 40
   plan reads, 56 scorings, 45 page reads, 9 releases; my rule from the titles differs in 15, in 12 of which
   mine could not tell and the table's is the likelier, and in 3 (eclipse-4, -5, -6) the table's "page" is
   right. The cut: m6.
4. **The planted twelve.** Eight plain; four with rivals; all easier than real findings (M7).
5. **Surer than the count can bear:** "floor" and "ceiling" (S1); "break again" and "broken again" (M1);
   "faults I had a rule against" (M9); the order "of the table" for the head of your notes (M5); "no
   difference shown" without a size (M6). Missing limits: m8 and the sentences in M1, M6, M9. Where I would
   judge differently from the task's test, as the writer of the findings, in kinds and not in cases: (a) I
   would not count a finding where you had done what the rule says and my objection is that it did not reach
   far enough; (b) nor one made in the attack your order of work leaves to me by design; (c) nor one where I
   ask for more than any rule asks; (d) nor my own mistakes, unless you had taken one over unchecked; (e) I
   would count a finding only when the mend I asked for is the very act the rule prescribes, which is a
   plainer test than the task's and one a rater could apply wherever the mend is shown (102 of 722); (f)
   where a finding holds two faults I ranked it by the worse, and the rule may fit the lesser.
6. **Seen and not listed.** Nothing large. `parse.py` and whatever it printed (m7). The hand rows of the 13
   reports, if you read them. That you wrote most rules from particular findings, so that for many rules you
   know the finding they came from: the sheet says the first half; the second bears on your five guesses and
   on K2. That K1's four days were chosen with the counts by day in sight (the sheet gives the counts, not
   that the choice followed them).

## What I did not check

- How raters read `task.txt`: I ran none. My worlds are made up: the habit of 0.45, the echoed rule drawn by
  lot, 20 sets. They show what can happen, not what will.
- Any real finding against any rule. So I cannot say how many findings are not faults of yours, only that
  there are such kinds.
- The text of the table's rows against the reports, row by row: I compared counts, days and kinds. The hand
  rows likewise, by count only.
- Whether a rule's title was lengthened after its day: the notes' file has no history. I took the days from
  `out/habits.tsv` and looked only for later days named inside each rule's text.
- In the 16 reports with no line of counts, a finding with no label or number would escape both the table and
  my count, as the one in `check-dawn-3` escaped the program.
- `parse.py`: read at its head, not run. `hand/make_hand.py`: read at its head.
- My judgment of the twelve plants is one reading of twelve short texts against 96 titles.
- The middle and the tails of the made-up worlds' outputs beyond the lines my programs took from them.
- `score.py dry`: read, not run again. I took `out/dry20.out` as it stands.

## Files

In `~/night/check/s152/` (copies in `s152/rep/`):

- `count152.py`, `count152b.py`, `count152c.py` and their `.out`: my counts against the table, three passes.
- `leak152.py`, `codes152.py`, `batch152.py`, `cut152.py`, `days152.py` and their `.out`: what a rater is
  shown; codes; the batches against the table; the cut; days inside the rules' text.
- `test152.py` (t1 a known answer, t2 a shared habit, t3 faults of form), `test152b.py` (the reading rules;
  t4 K3's power), `test152c.py` (the habit on 96, 8 and 4 rules; `test152c-first.out` is its first run with
  one fixed deal, kept), `null152.py`, and their `.out`. Made-up replies in `t1/` to `t5/` (not copied: the
  programs make them).
- `more152.py`, `more152.out`: projects and their counts, findings and projects on later days by rule day,
  late reports by kind (M5, M8, M9).
- `start152.sha`: the 34 files' fingerprints at my start.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B NAME.py` for each; the three `test152` programs with
`nice -n 10` and `-u`, one core, about two minutes each.

FINISH 22:20 UTC, 7 December 2026.
