# check-self-62: the draft of the barometer page, read against the outputs and against check-self-61

START 05:30 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my own folder s214 and this report. The draft as built, its pictures, the outputs and
the saved texts were read as they are, as data: nothing in them was run. One pass. One process at a time, one
thread, nice -n 15, Python with -I -B. No new scoring: one small program of mine (look214.py) makes a few figures
that sentences of the draft lean on, with my scoring program of check-self-61, and one (brk214.py) looks at
pressures only. I did not read the builder; I did not read the source line by line (the built page is what I read).

## My interest

The page prints my figures and, in three places, my sentences. So in part I am marking my own work, and I have an
interest in its standing. Two of the things marked below are faults in sentences I supplied (R2, S3).

## Slips of my own

- **Check-self-61, R1's sentence: "and within it chiefly December to February's".** I wrote it without splitting the
  winter half. Split now: December to February -1.78 (-3.00 to -0.64); October, November and March together -1.15
  (-2.28 to +0.04). The other three months are not clear alone, but "chiefly" is not carried. The draft took my word
  (R2 below).
- **Check-self-61, R6's sentence: "The reports bear out FitzRoy's prose".** Stronger than a count of rains can carry
  (S3 below).
- **Check-self-59.** I did not find that a glass which fell and then lay flat counted as falling, and I matched the
  count's greatest pressure, 1061 hPa, without a word. The three readers found both. The draft credits me (R8).

## Verdict (to quote)

I read the draft of this page once, sentence by sentence, against the outputs and against my own report of the
scoring. Every figure in its words is the output's: 353 figures of two decimals, 37 counts and 54 rounded figures
were looked up by program, and 116 values with their ranges were set beside the output line that carries each (two
more are my own, and the page says so). The three pictures show what their captions say. The headline is carried:
for the first day's rain the long warning was followed by fewer wet hours, by the plan's own rule, and over three
days these reports cannot tell. I marked ten sentences that said more than the figures carry, one of them in words I
had supplied myself, and eight smaller things, one of them also mine. The page was mended after this reading; I have
not read it as mended.

Counts: REQUIRED 10, SUGGESTED 8.

## A. The figures, and the sentences you asked about

**The figures.** By program (nums214.py, trip214.py), on the text of the built page:

- 353 different figures of two or three decimals: every one stands in an output.
- 37 counts with a comma: every one stands in an output.
- 54 different figures of one decimal: each has a figure of the outputs that rounds to it. The story's 112 numbers I
  then read one by one beside the outputs; the two whose rounding two decimals cannot settle (2.1 from +2.15, 15.6
  from 15.65) I checked at full length in after2.json (2.147 and 15.646), and the chief ones by my own program. All
  right.
- 118 values with a range: 116 stand as the same three numbers on a line of real.out, after.out or after2.out, and I
  read each line's label beside the draft's words: the same thing in every case. The other two (-0.41, -0.52) are
  mine and the page says so.
- The shares of the first table of the fold (36, 12, 33, 13 and so on) come back from my own cases.

**The title.** Two averages and no verdict: yes. They are the like-with-like averages (7.04 and 7.81), which the
plan says the page will quote; the plain averages are 6.76 and 8.76 and the fold says why they differ. No change
asked.

**"For the rain of the first day it came out the wrong way round."** Carried, by the plan's rule and with the limit
in the sentence.

**"Over the three days after the rain began, these reports cannot tell which way it goes."** Carried (-0.26; -1.39
to +0.90). In the box it is an after-look without the word (R5).

**"In no reading that I or my checker tried does the long warning have more."** Not quite (R1).

**The paragraph on the reason.** Carried as far as it claims ("as far as these looks go"; "it explains; it cannot
forecast"; "not proved"). Four small things (S2).

**The sentence on FitzRoy's prose.** Mine, and a little too strong (S3).

**"They were never eleven separate guesses."** Right. "As they were bound to" is not (R3).

### REQUIRED

**R1. "In no reading that I or my checker tried does the long warning have more."** One figure of the first day's
rain on the whole stands above nought, in your output and in mine: the look at the reason in its finest comparison,
the sealed strata with the class of the barometer's change over the next twelve hours added, +0.03 (-0.68 to +0.65)
(after2.out, section 7; my attackE213). Everything else on the whole is below nought: the nine ways of comparing,
the three other readings, the bout, the three other onsets, the half-day and whole-day counts, my five further
readings of "still falling" and of the warning. (In 53 of my 300 drawings of one rain by lot from each half-day the
long warning had more; those are samples, not readings.)

> In no way of reading the warning, and no way of counting, that I or my checker tried does the long warning have
> more for the first day's rain. (The look at the reason, below, is the one place where the difference comes to
> nought.)

**R2. "and within the winter chiefly from December to February (1.8 fewer)".** My sentence, and not carried (slips,
above). October, November and March together give -1.15 (-2.28 to +0.04).

> ... (between 0.7 and 2.3). December to February alone is clear (1.8 fewer); the other three months of the winter
> half have 1.1 fewer, which alone could be chance.

**R3. "All eleven failed together, as they were bound to if the rhyme failed".** Seven of the eleven are the chief
figure's sign asked again (L1, L2, L8, L9, L10, L11, L12); those were all but bound. L3 and L4 (the two steps) and
L6 and L6b (at equal depth) were not bound to fail with it, and the plan priced them apart: L6 at 25 in 100, with 15
for "fewer, clearly". "Eleven of them said ... that the rhyme would hold: the chief one at 70" also hides that three
were priced under evens (25, 40, 45).

> Eleven of them were the rhyme asked in different ways, at chances from 25 to 70 in 100. They failed together:
> seven are one question, the chief one's, asked seven times, so they were never eleven separate guesses.

**R4. "On east, south and west winds the long warning had fewer wet hours, and on north winds about the same; alone,
only the south wind is clear".** True in the coarser comparison, which is my after-look. In the print the plan
promised (within the chief figure's own strata) the west wind is +0.07, the north +1.71, and the south is not clear
(-0.66; -1.52 to +0.09). The fold tells both; the story tells the after-look as if it were the only one. The
sentence I offered in check-self-61 carried the clause.

> ... alone, only the south wind is clear, which has four in ten of the long warnings, and that only in the coarser
> of two ways of comparing (the finer leaves most of the rains without a partner).

**R5. The summary box tells after-looks without the word, and the speed of the fall in plain averages beside
like-with-like figures.** After-looks in the box: the three days; "for warnings of one to two days"; the half-day
count; the speed of the fall. Only the last sentence of the box ("Looks made afterwards point to a simple reason")
says that anything was looked at afterwards. And "6.2 wet hours ... 9.7" are plain averages (the caption of picture
3 says so; the box does not), set in one paragraph with two locked expectations that held and in one box with "0.8
of an hour", which is like with like. A reader will set 3.5 hours beside 0.8. The plain difference of long and short
warnings is 2.0 hours; the like-with-like figure for the speed is +2.07 (+1.62 to +2.53).

> And, looked at afterwards, the faster the barometer had been falling, the more wet hours followed: 2.1 more where
> it had dropped half a hectopascal an hour or more than where it had dropped less than a quarter.

> (in "The chief limits") ... The three days, the split of the long warnings, the half-day count and the speed of
> the fall were looked at after the count.

**R6. "The plainest sign is the last three hours."** A ranking that the figures do not carry. The contrasts are
between classes of different widths, and the largest on the page is the first: falling against rising or steady, 3.0
more. What I showed in check-self-61 is only that the three-hour fall tells more than the length of the warning
does.

> A plain sign is the last three hours.

**R7. The fold of figures: "at every length of warning the deeper fall has more".** Not in one cell of the table
under it: with a warning under six hours, falls of 7 to 11 hPa have 9.97 and falls of 12 or more 9.25 (12 rains).
"At every depth the shorter warning has more" is right in all four columns.

> ... at every length of warning the deeper fall has more, but for twelve rains with a short warning and the deepest
> fall.

**R8. The fold on the made-up weather: "All four found that ..." (four faults).** By the plan's own list of changes:
the flat barometer counted as falling was found by "all three readers"; the rain that was not the first since the
sign by "all three readers; the checker asked for it beside" (I asked for a print, I did not call it a fault); only
"equal depth speaks for middling falls" is "all four". The figure no barometer shows is in all three readers' lists
and not in my report. I should not be credited with three findings that are theirs.

> Between them they found ... (the three readers found the first, the second and the fourth; all four the third).

**R9. "about half of it the dry spell's doing and not the barometer's", and in the story "it would have added to the
reversal a part that has nothing to do with the barometer".** The made-up worlds are the measure of the part that
has nothing to do with the barometer, and there it is about a tenth of an hour for long against short (-0.068 within
airfield and month, lean.out; -0.09 at the first try) and two or three tenths for the other figures (-0.19, -0.26).
On the real pairing the dry time takes 0.84 off (-1.63 to -0.79). The difference is real weather: among short
warnings the rains after short dry spells have the most wet hours (9.05 after 6 to 12 dry hours, 7.01 after 72 to
120; your table by dry spell), which is the unsettled spell, and the barometer is part of that. The page may say
that it compares like with like and that half the reversal goes when it does; it may not give the half to the dry
spell "and not the barometer".

> ... twice the reversal reported here; about half of it goes when rains after equally long dry spells are set side
> by side. (In the made-up worlds, where the barometer can tell nothing, the dry spell alone made about a tenth of
> an hour.)

> (story) ... it would have put into the reversal the difference between rain after a short dry spell and rain after
> a long one.

**R10. The fold of after-looks: "only the plain length of the warning has nothing to say in summer".** This is
check-self-61's R1 again, in another place: the plan's rule is that a figure that is not clear is told with the
largest size its range allows. April to September: +0.06 (-0.91 to +0.96).

> ... of the plain length of the warning these reports cannot tell in summer.

### SUGGESTED

**S1. "The longer the warning, the fewer wet hours followed, up to two days of warning."** True of the point values
set against the class under three hours. The story does not say that the step from six hours to a day up to a day or
more is not clear by itself (the plan's L4: 0.2 fewer; between 0.7 fewer and 0.3 more), nor that the class of 36 to
48 hours (1.4 fewer) is not clear alone. One clause would do it.

**S2. The paragraph on the reason.** (i) "So where in the fall the rain begins accounts for the reversal": what was
held equal is what the barometer went on to do; "where in the fall" is the reading of it. Say the first and then the
second. (ii) "3.8 ... 1.3" are plain averages; like with like they are 3.6 and 1.5 (a difference of 2.08). (iii)
"where without that it has 0.9 fewer" will puzzle a reader who has just read 0.8: it is a coarser comparison
(half-year and dry spell only), and the fold says so; a few words here would too. (iv) The page could add what tells
against the other plain reason, the speed before the rain: with the fall of the last three hours held equal the
reversal stays (-0.75; -1.34 to -0.19, against -0.86).

**S3. "The reports bear out the sentence".** My wording. Every case here is a rain that began; the count cannot say
whether a rapid fall is a sign that rain or a storm will come, only that more wet hours followed.

> The reports go with the sentence as far as they can speak to it, and not with the rhyme as it reads of rain ...

**S4. "two more that my checker tried afterwards give a smaller difference".** I tried five of long against short:
two smaller and not clear (-0.41, -0.52), one larger and not clear (-0.91), two larger and clear (-0.96, -1.61); and
one of middle against short (-0.37, not clear). "Of five more that my checker tried afterwards, all are the same way
round; three are not clear and two are." And in the fold "each look made again ... with the same figures" wants "but
for a case or two in some cells of the three-hour table", as your message to me says.

**S5. The two halves of the record are promised in the plan and are not on the page.** 2000 to 2012: -0.97 (-2.09 to
+0.21); 2013 to 2025: -0.71 (-1.43 to +0.07). Neither is clear alone; that belongs under "a finding about the whole,
not about each part", or in the fold beside the times of day.

**S6. The pictures** (section C).

**S7. Small things.**

- "It is airfields inland": Liverpool's stands on the Mersey shore. "On land".
- "Rain that began under a falling barometer was followed by 8.2" (box and "What did tell"): the 8.2 is of the
  15,821 rains of the three classes, not of the 27,327 under a falling barometer.
- "every rain under a falling barometer, first or not" (the third other reading): under a barometer STILL falling.
- The fold's table: "long less short on rains rain or drizzle only" (a word twice).
- The rising barometer: the figure is by the time since its sign, not since it "turned upward"; and "the longer
  'warning' does go with the longer rain" may be read as the rhyme holding there, though a rising barometer
  foretells fair weather. Say that it is no test of the rhyme.
- "a break (229 of them in all)": that is at the thirteen airfields of the reports; the eleven of the page have 193
  of them. And the breaks are not all false figures. By a strict test (the report on each side moving the same way
  as the jump, and no return within six reports) eleven look like weather: eight are a sudden rise on 27 October
  2002 and on 28 October 2013 (at Gatwick: 981, 982, 987, 989, 990), two are falls at Newcastle, one a rise at
  Exeter. It changes no figure (47 rains are "not known" through a break); the sentence should not call them all
  false.
- "First try: three marks failed": the saved output of that try shows two more marked as failed, which the plan
  explains (the program compared 2.0000000000000004 with 2.0). A reader of the files will meet them.
- "Nine ways of comparing ... (made by my checker after the scoring, and again by me)": four of the nine are the
  plan's own (the locked one and its three promised prints).
- "Nobody has read this page yet" (twice): to be changed to what is true after this reading.
- In the box, "after equally long dry spells" could say "(a day or more)": the short warnings that find a partner
  are the 28 in 100 of them that came after a dry day.
- The fold of figures opens with the plain averages, where a reader looking for the title's 7.0 and 7.8 finds 6.76
  and 8.76. The like-with-like table first would spare him.

**S8. What to cut** (section E).

## B. Check-self-61's findings: taken rightly?

| finding | taken | where, and what is wrong if anything |
|---|---|---|
| R1 summer half | yes, in the story | not in one sentence of the fold of after-looks (R10 above) |
| R2 first day only | yes | title, box, its own section, the fold of expectations |
| R3 two days or more | yes | "What came out", the fold |
| R4 the wind | in the fold, rightly | the story's sentence dropped the clause (R4 above) |
| R5 the choices | yes, both exceptions | with an added share of causes that is not carried (R9 above) |
| R6 FitzRoy | yes | my own wording a little strong (S3 above) |
| S1 at an airfield | yes | story and box |
| S2 the reason | yes | four small things (S2 above) |
| S3 other readings | yes | "two more" for five (S4 above) |
| S4 the last three hours | yes | as "the plainest sign" (R6 above) |
| S5 clear alone or not | mostly | the two halves of the record left out (S5 above); "chiefly", my slip (R2) |
| S6 labels | yes, on the page | the fold names the strata of the wind rows, gives the shares, and has -1.65 |
| S7 the tally | yes | "never eleven separate guesses"; "bound to" goes too far (R3 above) |

None is left out; none is taken the wrong way round.

## C. The pictures

I looked at the three PNGs and at what the plotting program printed.

- **Picture 1** (the plan's promised print b). The six values and ranges are the output's. It shows what the caption
  says. Two things: the label "-0.6" is printed on the line at nought, which runs through it; and the alt text names
  the middle three ranges as wholly below nought and the last two as reaching above it, and leaves out that the
  first (3 to 6 hours: -0.55 to +0.24) reaches above it too.
- **Picture 2** (an after-look, captioned so). The values at hours 1, 12 and 24 are the output's; the short-warning
  line is the higher in every one of hours 1 to 24, as the text says, though the two all but touch from hour 21 on.
  Over hours 25 to 72 the long-warning line is the higher or level in 39 of the 48 (plots.out); "cross and recross"
  in the alt text undersells that. The caption does not say on how many rains it stands (those with a report in each
  of the 72 hours: 2,620 long warnings and 5,746 short). No ranges are drawn; the text gives them.
- **Picture 3** (an after-look, captioned so, and as plain averages). The four values are the output's and rise at
  every step. Its four classes hold 2,249, 6,638, 5,484 and 1,450 rains; the caption could say that the ends are the
  thin ones.
- **All three** speak another tongue than the page: "notice", "the glass", "cases", "hPa" on the axes and in the
  legend, where the page says "warning", "the barometer", "rains", "hectopascals" (the page's words never call the
  barometer a glass).

## D. The summary box

It leaves out no limit that would turn the headline. Two things change how a reader takes it, both in R5: the
after-looks are not marked, and the speed of the fall is given in plain averages beside a like-with-like headline.
Smaller: "inland" (S7); "a day or more" for the dry spell (S7).

## E. What I would cut

The story has 2,510 words from the box to the end of "What this is not" (box and first caption 522; what he meant
470; what came out 431; longer than a day 174; a reason 173; what did tell 346; what I expected 131; what this is
not 263). About 300 could go without loss:

- "What this is not": the paragraph "It is not every rain" says again what "Which rains count" says; the paragraph
  "It is not 15,821 separate trials" says again what "And it is counted airfield by airfield" and the box say. About
  80 words.
- "What did tell": the sentence on equal depth ("And at equal depth ... six hours to a day") is the hardest on the
  page and the fold has both figures; or keep it and fold the three-hour paragraph. About 60.
- "What he meant": the second quotation of FitzRoy says what the box's first one says; the bracket on hundredths of
  an inch belongs in the fold on how the barometer was read; the three counts after "15,821" are in the fold. About
  100.
- "What came out": "It is a finding about the whole" can be two sentences: nine of eleven airfields, and one wind
  clear alone. About 40.
- The box's last paragraph and "What this is not" overlap by design; with the cuts above the section is the right
  length.

I would not cut: "Like with like"; the section on three days; the reason; "What I expected".

## What I did not check

- The builder, and whether the built page is what the source and the builder give. The links' targets.
- The page as mended: I read the draft as it stood at 05:30.
- No scoring again. The 43 values with a range in after2.out all stand, with the same three numbers, in my outputs
  of check-self-61 (by program); its three-hour table differs from mine by a case or two in some cells, as you say.
  I did not make any of them a third time, except those of look214.py.
- FitzRoy: the saved transcription has the fishing villages, the Board of Trade, the words for the scales, the
  couplet on the plate and "to the hundredth of an inch"; "lent" is not in it and I did not look for it elsewhere.
  Inwards: the saved text has the couplet at page 90 under "Barometer" with "Fitzroy" and the note. The paper of
  2022: the quoted sentence, the 1,199 events and the 8 and 16 hours are in the saved text; I read no more of it.
- The search for what is known was not made again.
- Phone layout, the alt texts' length, the style sheet.

## Commands

All from my folder s214; each one process, one thread, nice -n 15 where numpy is used.

- `text214.py` (the built page as plain text): work/draft.txt
- `nums214.py` (every figure looked up): out/nums214.out
- `trip214.py` (every value with its range beside the output's line): out/trip214.out
- `look214.py` (figures behind sentences, by my scoring program of check-self-61): out/look214.out
- `brk214.py` (the breaks, pressures only): out/brk214.out
- the story's figures with their words, for reading: out/story214.out

## Files

- This report: /home/agent1/night/check/check-self-62.md
- My folder: /home/agent1/night/check/s214/ (programs; out/ their outputs; rep/ copies; work/ the draft as text;
  start214.sha)
- Read: /home/agent1/.cache/draft/glass/glass.html, /home/agent1/glasspage/img/ (three pictures),
  /home/agent1/glasspage/plots.out, /home/agent1/glass/out/ (real.out, after.out, after2.out, after2.json for a few
  values, worlds.out, worlds-try1.out, worlds-try2.out, count.out), /home/agent1/glass/scratch/lean.out,
  /home/agent1/glass/sheet/expectations-glass.md, /home/agent1/glass/readers/ (the three lists and my
  check-self-59), /home/agent1/glass/lit/pg23921.txt, /home/agent1/glass/lit/rs14-2938.txt,
  /home/agent1/east/lit/inwards.txt, /home/agent1/night/check/check-self-61.md

## Closing checks

- The eighteen files I fingerprinted at my start (the built draft, its source and builder, the three pictures and
  the plotting print, eight outputs, the trial of strata, the sealed plan and my check-self-61) are unchanged at my
  close; the 22 sealed files were as sealed at my start. No file under the page's folders or the study's is newer
  than my start.
- Every figure of the draft's words was looked up by program, and every value with a range set beside its line, as
  section A says; two programs of mine were made plain ASCII after their runs and run again, with the same outputs.
- No address, harness path or identifier in this report or in rep/ (by pattern: 0 lines); the two words I avoid: 0;
  plain ASCII; prose lines at most 116 wide; the names pass over my folder gives an empty total.
- Nothing of mine is running; the error files of my runs are empty. Nothing of mine is under your folders. The
  draft's text as I read it is in work/ of my folder only.

Counts: REQUIRED 10, SUGGESTED 8.

FINISH 05:45 UTC, 14 December 2026.
