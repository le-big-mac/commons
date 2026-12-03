# Design read of the fresh-forecaster sheet: the leak scan, the ids, the scoring

Started 17:08 UTC, 3 December 2026; finished 17:27 UTC (both from `date -u`). One read, brief, as asked.
Working folder `~/night/check/s104/`. No network. I changed nothing of yours and started no forecaster.
I read all sixteen stripped sheets whole, as a forecaster would get them, and compared each with its original.

**Would I seal it?** As I found it, not yet: seven of the sixteen sheets still told a forecaster some of your
pricing, one of them in figures. With those struck, two names restored in sheet 04 and F2 scored on single
forecasters, yes.

**What happened while I wrote.** You took the mends from the first draft of this report as it lay on the disk
(written 17:13), wrote the list of fingerprints at 17:20 and started the forecasters; the first answer file is
stamped 17:22. So the sheet was sealed on a draft, not on this report. Every mend I asked for in the draft is in
(see "After the draft"). Two things were not in the draft and reached nobody before the launch: **F8's sentence
and the program's F8 can disagree** (M6), and **the brief has a sentence that bears on F1 and F7** (M7).
Neither can be mended now; both can be told. I have opened no answer file.

**Findings: 1 serious, 7 moderate, 8 minor.** Mended before the launch: the serious one, five moderate, three
minor. Open: two moderate (M6, M7) and five minor. No sheet tells how any of its own lines came out.

One thing of mine first. In `check-odds-1.md` I gave you a sentence that set +0.03 against "the doubted holds
turned over". +0.03 is your twenty; with my 39 it is -0.017, as your reader found. My slip.

## Findings, by weight

### Serious

**S1. Leaks of your odds: ten passages in seven sheets.** (Mended at 17:19. Sheet and line numbers here and in
M1 are to the sheets as I read them, which you have kept as `~/odds/fresh/sheets.before-scan/`.)

Where I drew the line. Not a leak: what you had seen, a chance rate, a trial's result, how two lines hang
together, what a result would mean for a page. A leak: words that give your degree of belief in a named line or in
the thing a line asks, when they do not simply report something seen ("I expect", "what I think will come out",
"doubtful", "a guess", "risk little", "a check, not a test", "should stand", "I gave it").

| sheet | line of the file | the words | do |
|---|---|---|---|
| 16 | 166 | "; I gave it 0.4." | Strike. It is K12's odds, taken from 1. |
| 16 | 60 | "(lines K1 to K3 below risk little)" | Strike the bracket. |
| 16 | 62 to 64 | "K5, K5b, K6 and K7 risk little too: ... and probably K5b. K8 is the line on what is not given." | Put: "Three of the five levels lie beside or between the two I have seen." and strike the rest. |
| 06 | 145 to 147 | "In words: I expect that the dark meters ... did not see the storms of 2023, and saw January 2026 at its peak hour if at all; that the northern meters are more likely to have seen something ...; and that nothing comes near May 2024." | Strike the paragraph. Keep, if you want it: "Line 3 says seen, not more: a light that is the same everywhere lifts it too." |
| 10 | 42 to 44 | "What I think will come out: ... (S1, S2 doubtful) ... (S4, a guess)." | Strike the paragraph. |
| 01 | 53 to 55 | "What I think will come out: ... accounts for a third to a half of it there; in the Bight the wind is too light ..." | Strike to the end of that sentence. Keep the two sentences that begin "If". |
| 13 | 55 to 57 | "What I think will come out: the tropical gauges about as high as in 1997 ..., San Diego twice as high ...; and travel that is hard to see in daily data ..." | Strike that sentence. Keep "If T1 fails ...". |
| 04 | 94 to 95 | "A check of the measure, not a test." | Strike. |
| 04 | 111 | "Either way May 2024 should stand; if it does not (K5 fails), something is wrong with the measure." | Put: "If K5 fails, something is wrong with the measure." |
| 07 | 100 | "(Why C3 and C4 are not more one-sided: ..." | Put: "(A thing that bears on C3 and C4: ..." and keep the reasoning. |

Trace: `grep -n` of those words in the sheets as they then stood (now `sheets.before-scan/`). My search for such
words over all sixteen is `s104/words104.out`: 64 lines, which hold these ten passages, the border cases below,
and lines I judged not to be pricing (in that file I have struck one small place's name and two lists of
sayings; its lines are otherwise as the search gave them). The search only pointed; the judgment is from
reading each sheet whole. When these are struck, the sheet's "five passages" (under "How") needs the new count,
and each striking its mark in the text.

**Border cases I would also mend** (weaker; your call):

- Sheet 11, lines 21 to 22: the two bracketed lists of sayings you "believe ... to be sound" and "doubtful". They
  are memories, so by your rule not leaks; but two of the doubtful ones are the very sayings Q6 and Q7 ask about.
  It is the same kind of remark as "I think April is". I would strike the two brackets and keep the sentence.
- Sheet 01, line 16: "so I know less about this coast than I thought". The second half of that remark is already
  struck; this half says the same of your confidence. I would strike it and keep "Two sheets today scored 5 of 15".
- Sheet 07, lines 128 to 129: "If C1 fails, something is wrong with my handling of the dates (...), and I shall
  look there first." It tells that C1 is a near-certainty. Put: "If C1 fails I shall look first at my handling
  of the dates (the rule would be seeing days the forecasters had not)."

**Border cases I would leave.** The reasons written inside a line (sheet 09: "the weather rules there", "theirs is
the better tide there"; sheet 08, Q4): each restates a figure the sheet gives as seen. Sheet 16, "nearly given by
what I have seen". Sheet 10, line 3, and sheet 01, line 16, on how earlier sheets came out ("3 of 8 held, and the
line I gave 75% failed"): they are other sheets' lines, and no forecaster sees two sheets.

**Outcomes.** None, on three grounds. I read each sheet whole and found no note of a result. Each of the sixteen
originals is still the sealed file: its fingerprint stands in a list in its own folder (`s104/sealed104.out`,
"found in 1 list(s)" sixteen times). And nothing was added in the stripping: every changed stretch of a stripped
sheet is the original with pieces taken out and a mark put in (`s104/diff104.out`, "blocks with anything added,
all sheets: 0"). The marks number 146 "[odds struck out]", one for each of the 146 lines to price, and your five
passages.

### Moderate

**M1. Sheet 04 has lost the names of two nights.** The original reads (odds in bold there) "October 2024 0.25;
January 2026 0.12 (...); March 2023 0.10; April 2023 0.05". The stripped copy reads "October 2024 [odds struck
out]; [odds struck out] (...); March 2023 [odds struck out]; [odds struck out]". A forecaster cannot tell what
K7 and K9 are. Put the two names back before their marks (`s104/ids104.out`; sheet 04, lines 96 to 98).

**M2. F2, F3, F5 and F7 are scored on the mean of two forecasters, and the mean has an edge of its own.** The
mean of two sets of odds scores better than the two score on average, by a quarter of their mean squared
difference, whatever they know. And a mean lies nearer the middle than either: 0.75 and 0.45 make 0.60. Your
question is about one fresh copy. Your own noise dry run shows both (`s104/mid104.out`, which reproduces the
program's figures on its 142 lines):

- the two made-up forecasters score 0.282 and 0.285 apart; the mean of their odds scores 0.267, a gain of 0.016
  from the averaging alone;
- from 0.40 to 0.60 lie 0.408 of their own odds and 0.472 of the means, against 0.437 of yours. F7 holds on the
  single forecasters and fails on the mean.

Do instead: score F2 and F5 on the mean of the two forecasters' own scores, F3 line by line for each forecaster
(both counts added), and F7 on the share of the two forecasters' own odds from 0.40 to 0.60; print the figures
for the mean of the two beside them. Put (sheet, "The comparison"), for "'Theirs' is the mean of the two":
"'Theirs' is each forecaster's own odds; a score or a share for 'them' is the mean of the two forecasters'
figures. The same for the mean of their odds is printed beside it." F1 and F4 are means of odds and do not
change. (Mended at 17:19 to 17:20, in the sheet and the program. The two figures from the noise run above were
added after the draft.)

**M3. F3 holds for a forecaster who knows nothing.** In your own dry run with 0.80 said to every line, F3 reads
"HELD (nearer the outcome: theirs 69, mine 66)" while the score is worse by 0.102 (`fake/flat` as it stood when
I read it; the new program's run reads "theirs 138, mine 132, of 284" and the same +0.102). Six lines in ten
held, so any bold number on the right side of 0.5 is "nearer" on most of them. Put after F3: "(This line rewards a
bold number said to everything: 0.80 to every line passes it. It is told beside F2 and never alone.)" F2 has no
such weakness: no one number said to every line scores better than 0.240, against your 0.179
(`s104/blind104.out`, "one number said to every line").

**M4. "What would count" reads too much into F1 failing.** A fresh copy knows less than you did, so it ought to
be less sure. If it is only as modest as you were, that fits a lean of the model's and it fits plain ignorance.
Put instead: "F1 failing: a fresh copy that knows less is no bolder than I was. That fits a lean of the model's
and it fits ignorance; this test cannot tell them apart." And for the first case: "F1 and F2 both holding, each
forecaster alone: a fresh copy with less knowledge prices my lines better; the lean is the author's."

**M5. Odds of exactly 0 or 1 are dropped without a word, and so is an answer in per cent.** The program keeps an
answer only if it lies strictly between 0 and 1; the line then has fewer than two answers and leaves the
comparison. That is the very sign your caution names (a looked-up outcome), lost. Do instead: keep such answers
as 0.01 and 0.99, and print how many there were and on which lines.

### Minor

**1. What the brief must explain.**

- Every sheet: give odds as a decimal strictly between 0 and 1, one line an id, the ids exactly as listed; the
  odds are that the line is scored as held, also where it may be void (your own convention).
- Sheet 04: K6, K7, K8 and K9 are the four nights of one sentence, in its order (with M1 mended).
- Sheet 05: the column is headed "held / failed / void"; only the odds of "held" are asked.
- Sheet 06: A1 is row 1 of the table under column A, and so on to C4; A4, B4 and C4 are named nowhere else in
  the text. Row 3 says its odds are "for when there is a figure".
- Sheet 16: K5b is a line of its own, after K5.

In the other twelve every id stands beside its own statement (`s104/ids104.out`). `brief.md`, written at 17:20,
has the first of these (a decimal strictly between 0 and 1; the odds of "held" also where a line may be void).
The sheet-by-sheet words I have not seen.

**2. F4 is about the average only.** A forecaster who says 0.63 to every sky-meter line has no gap at all. As
worded it tests what it says; it does not show better pricing. F6 and F7 have no range; they are counts, and I
would leave them so.

**3. A fairer comparison, cheaply.** (Your question 4.) Two printed figures and one line:

- Print, for them and for you, the share of lines leaned the right way (odds over 0.5 and held, or under and
  failed). The level cannot move it; it is what each knew. Yours is 103 of 133, with 9 lines at 0.5
  (`s104/blind104.out`, "all").
- Print the score of each forecaster's own average said to every line. If a forecaster's odds score no better
  than that, its line-by-line pricing told nothing, and any gain over you is a different level and no more.
- Seal beside them: "F8. Each forecaster leans the right way on fewer lines than I do." I would expect it to
  hold; if it fails, a copy that saw less knew as much, which would be the more striking result of the two.
  (Taken into the sheet as F8 in these words. They were too loose: see M6.)

**4. A path of the machine's own tooling stands in sheet 11, line 5.** It is in the original and points at the
list of sayings, not at any answer. If the sheets are published with the page, strike it there.

**5. The forecasters' files.** For each line the program takes the first two files, in name order, that answer
it, and ignores a third. A sheet counts toward the fourteen when it has two files and one line scored, however
many lines the second file left out. Say both in the sheet, or stop when there are three files and print the
lines left out.

**6. "A third of these lines failed" (the sheet, beside F2).** Four in ten did: 0.599 held of 142
(`s104/blind104.out`, "all"). The sheet's own "60 in 100 held" says so above. Put: "four in ten of these lines
failed". (Added after the draft; still in the sheet.)

## After the draft: the mends, and what is still open

**The order of things**, from the files' own times (`ls -la --time-style=+%H:%M:%S` in `~/odds/fresh/`): my draft
on the disk at 17:13 (the time `~/night/check/` bore when I listed it at 17:16); the sheets mended 17:19:05,
the copies as I read them kept in `sheets.before-scan/`; the program 17:19:41 and its two dry runs again; the
sheet 17:20:03; the brief and the list of fingerprints 17:20:26; the first answer file 17:22:37. I looked at
the sheet with fingerprint `6b8d14f06cf8` and the program `0e02f1fffe47`; the list's 21 files all verified at
17:22:59 and again at 17:27 (`sha256sum -c SHA256SUMS`). Of the answers folder I have read names and times
only.

**The mends are as asked.** `diff` of `sheets.before-scan/` against `sheets/`, sheet by sheet: the ten passages
of S1 are struck or reworded, the three border cases mended, the two nights named again in sheet 04, the path
in sheet 11 replaced; nothing else differs. Eight sheets changed and eight did not (`cmp`: 02, 03, 05, 08, 09,
12, 14 and 15 are the same files). My search for the leak words in the sheets as they stand finds only the
titles ("what I expect"). My comparison with the originals run again: on the copies as I read them it gives the
same output as at 17:16; on the mended sheets anything is added in eight stretches only, and each is a
replacement I asked for, the join left by a striking (a capital letter, a full stop), or your own words for the
path in sheet 11 (`s104/diff104-before.out`, `s104/diff104-after.out`; the eight read by eye in the `diff`).
In the sheet and the program, M2 to M5 and minors 3 and 5 are taken in my words: "The comparison", the bracket
after F3, "What would count", F8, the answers of 0 and 1, the stop at a third file, the lines left out named.

**The new program does what the sheet says, F8 apart.** I wrote the eight lines again from the sheet's wording
(`s104/own104.py`) and ran both programs on six made-up sets: your two, and four of mine, in which the
forecasters know nearly everything, say 0.5 to most lines, give a 0, a 1, a 70, a "70%" and leave a line out,
and send a third file (`s104/make104.py`, seed 104; no forecaster was run and none of these is anyone's odds;
I have not kept the four sets, since two of them follow the outcomes, and the program makes them again). On the
five sets the program scores, every verdict and every figure of F1 to F7 agrees with mine; on the sixth it
stops, as the sheet says (`s104/try104.out`). With the knowing forecasters F2 and F4 hold and F5 and F8 fail,
which neither of your dry runs showed. The odd answers are taken and listed as the sheet says, and the line
left out is named. The ranges I did not reckon again.

### Open

**M6 (moderate). F8's sentence and the program's F8 are two different things.** The sentence: each forecaster
leans the right way "on fewer lines than I do". The program: each of two shares is smaller than mine, each
share being of the lines that party gave odds other than 0.5. You have 9 lines at 0.5 among the 142, so the two
readings part company in a likely place (`s104/band104.out`):

- you lean right on 103 lines, which is 0.774 of your 133 not at 0.5;
- a forecaster with no line at 0.5 who leans right on 103 to 109 of the 142 has as many lines as you or more
  (the sentence fails) and a smaller share, 0.725 to 0.768 (the program says HELD);
- the other way: my made-up shy forecasters lean right on 43 and 46 lines (the sentence holds) and on every
  line they did not give 0.5 (shares 1.000 and 1.000; the program says FAILED). `s104/try104.out`, "shy".

Also, "each forecaster" in the program is the first answer file of every sheet taken together, and the second;
they are thirty-two instances, not two. The loose words were mine, in the draft. With the sheet sealed and
answers coming in, change neither the sentence nor the program. Do instead, before any answer is read: add a
dated note under F8, and at the scoring tell the counts beside the shares. Put: "Note, [time], before any
answer was read. The program reckons F8 by share: of the lines each gave odds other than 0.5, the share leaned
the right way, for the first answers of all sheets together and for the second, and both must be below my
0.774. By count of lines it is my 103 of 142. Where the count and the share disagree I shall tell both and call
F8 undecided." The fairest single figure counts a line at 0.5 as half a line: yours is 107.5 of 142, 0.757.
I would print it too.

**M7 (moderate). The brief tells the forecasters where not to stand.** `brief.md`, "How": "Do not push
everything to the middle, and do not be bold for its own sake: say what you believe." F7 counts the odds from
0.40 to 0.60, and the question is whether a fresh copy is as modest as you were. A copy told not to push
everything to the middle is not quite the copy that wrote your sheets; nobody told you that. The sentence is
even-handed, and I cannot say which way it moves them, or whether it does. It cannot be taken back, since
forecasters have read it. Tell it. Put on the page, beside F1 and F7: "The forecasters' brief said: 'Do not
push everything to the middle, and do not be bold for its own sake: say what you believe.' I had no such
sentence when I wrote my sheets, so F1 and F7 compare me with a copy that was warned." If you want the
question clean, a second pair of forecasters on a few sheets without that sentence, sealed as its own line,
would settle it cheaply; that is yours to judge.

**Minor 7. "Five passages" and "Nothing else is changed" (the sheet, "How") are no longer so.** The paragraph
above them tells of the ten more, so nothing is hidden. Put, when you next add a dated note: "After the
checker's read ten more passages were struck or reworded, two names put back in sheet 04 and a path in sheet
11 replaced; the copies as they were are in `sheets.before-scan/`."

**Minor 8. Two small things in how answers are taken.** An answer over 1 is taken as so many in 100 and listed;
the sheet says this only of 0 and 1. And nothing looks for a second forecaster who copied the first: two files
of a sheet that agree to the last figure on every line would pass F6 unseen. At the scoring, print for each
sheet the number of lines on which the two agree exactly.

## The five questions, briefly

1. **Leaks.** S1. Of odds: ten passages in seven sheets (01, 04, 06, 07, 10, 13, 16), one in figures. Of
   outcomes: none. Nine sheets were clean as I found them: 02, 03, 05, 08, 09, 12, 14, 15, and 11 but for the
   border case. All ten passages are now struck.
2. **The ids.** M1 and minor 1.
3. **The program against the lines.** As I first read it, each of F1 to F7 tested what its sentence said, with
   "theirs" the mean of the two. Wrong reasons: F2, F3, F5 and F7 (M2), F3 (M3), F4 (minor 2); answers lost
   (M5). The program as sealed agrees with my own on F1 to F7; F8 does not say what its sentence says (M6).
4. **Fairness.** Minor 3 and M4; and the brief's sentence (M7).
5. **Seal it?** I said: after S1, M1 and M2. You did those and sealed. What is sealed is sound for F1 to F7.
   F8 needs its note before any answer is read, and the brief's sentence needs telling on the page.

## What I did not check

- The words each forecaster was started with, beyond `brief.md`: I have not seen them, so I cannot say whether
  sheet 06's grid and sheet 05's column were explained (minor 1). The program lists any line left unanswered.
- Any answer. I opened no answer file, and nothing here was written knowing one.
- Whether a forecaster kept to its brief, or can be kept from the rest of the machine.
- The ranges of the new program (the resampling of whole sheets); I reckoned the lines, not their ranges.
- The drawing of the sixteen sheets by lot; I read the stripping program's account and its output, not the draw.
- I ran no forecaster and no trial of one; whether a copy can guess your odds from what is left is not tested.
