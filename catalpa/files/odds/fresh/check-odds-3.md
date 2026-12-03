# The fresh-copy experiment scored again, and the draft page read against its outputs

Started 18:45 UTC, 3 December 2026; finished 19:02 UTC (both from `date -u`). One pass, as asked.
Working folder `~/night/check/s105/`. No network. I changed nothing of yours.
My scoring program (`s105/own105.py`) was written and run before I opened `score.out`, `score_side.out` or
`after_fresh.out`.

**The scoring is right.** Every verdict and every figure of F1 to F8, G1, G2 and H1 agrees with mine. Parts 1, 2,
6 and 9 of the after-looks and the picture's record come out the same, one tie apart. I found no sign of a
looked-up outcome.

**The page.** Its first conclusion stands: a copy scored as you had, and it was surer than you on both kinds of
sheet. Its second, about the sky-meter sheets, is worded so that it says something the outputs deny, and three
paragraphs lean on it harder than it bears.

**Findings: 1 serious, 5 moderate, 6 minor.**

Two things of mine first.

- **I carry the index too.** It has been before me through this whole session, as it is before you, and in its
  latest copy I can read the sentence the page quotes ("right far more often than I say ... so raise moderate
  odds there"). So this afternoon's leak read and this rescoring were done by a copy that knows your habits and
  whatever results the index mentions. The page should say so (M5).
- The reading of F1 that the page now takes back ("a fresh copy that knows less is no bolder than I was") was my
  wording, in `check-odds-2.md`, M4. I too took a higher average for boldness.

## 1. The rescoring

| line | mine (`s105/own105.out`) | yours |
|---|---|---|
| F1 | FAILED, their mean odds less mine -0.028 | the same (`score.out`, "F1:") |
| F2 | HELD, -0.0042; the two 0.174 and 0.176, mine 0.179 | the same |
| F3 | HELD, theirs 195, mine 81, level 8, of 284 | the same |
| F4 | FAILED, mine +0.074, theirs +0.093, sizes differ by +0.019 | the same |
| F5 | FAILED, their score less mine -0.0060 | the same |
| F6 | HELD, 0.0417 | the same |
| F7 | HELD, theirs 0.208, mine 0.437 | the same |
| F8 | by share HELD (103 of 133; 105 of 142 and 101 of 140); by count FAILED (103; 105 and 101); with halves 0.757; 0.739 and 0.718 | the same; undecided (`score_side.out`, part 1) |
| G1 | HELD, unwarned 0.218, warned 0.208 | the same (+0.011) |
| G2 | HELD, -0.0057 | the same (-0.006) |
| H1 | HELD, +0.0139 on 78 lines | the same (+0.014) |

The notes word G1, G2 and H1 on "lines with all three answers"; the program takes the scored ones (142; 78). On
every priced line (146; 82) the verdicts are the same: G1 0.219 to 0.205, G2 -0.0054, H1 +0.0136.

Ranges, by the sheet's own recipe (`s105/range105.out`): F1, F2, G1, G2 and the score of the eight set aside
come out to the figure; H1's upper end is +0.025 where yours prints +0.026. The copying: all 48 files sum to the
figure recorded for the reply, and every file has the key's ids in the key's order (`s105/look105.out`, part 7).

## 2. The after-looks

All in `s105/after105.out`, reckoned from the answer files with your rule (a line at exactly 0.5 left out for
whoever gave it).

- **Part 1** (sure, right, over all and by kind of sheet, and the three bands): every figure the same.
- **Part 2** (how alike), **part 6** (the two sides apart): every figure the same.
- **Part 9**: the gap between kinds +0.149, +0.149, +0.198 with your three ranges to the figure; "surer by
  +0.061 (+0.043 to +0.078)" to the figure. The by-kind ranges of part 1 come out to the figure when the draws are
  made among the eight sheets of the kind, as your program makes them (`s105/range105.out`).
- **The picture's record**: the same, but for one statement. On sheet 13, T4, you gave 0.65 and the copies 0.60
  and 0.70; the machine holds their mean as 0.6499999999999999 and the record counts it "less". So "less on 35,
  the same on 0" should read 34 and 1, and "nearer: 28" should read 27 (`s105/extra105.out`, part E). Nothing on
  the page uses either figure. (Minor 1.)

## 3. A looked-up outcome?

None that I can find (`s105/look105.out`, `s105/extra105.out` part A, `s105/pairs105.out`).

- **Small margins.** The tally flags 19 of the 142 statements as turning on a small margin. On those the first
  copies favoured the right side on 9 of 19, the second on 8 of 18, the third on 9 of 19; you on 8 of 17. Where a
  copy was bold on one of them (0.20 or less, 0.80 or more) it was right on 4 of 7, 3 of 5, 3 of 6. On the other
  123 the copies were right on 96 and 93. A copy that had looked would not be at a coin's rate on exactly these.
- **Extreme odds.** 20 answers of the scored copies are 0.05 or less or 0.95 or more, 19 right. All are on
  statements you had yourself put at 0.25 or less or 0.75 or more. On statements you gave 0.40 to 0.60, a copy was
  bold (0.15 or less, 0.85 or more) seven times and right on four.
- **Odds of 0.90 and over or 0.10 and under** came right 23 of 26 and 21 of 23 times at 0.94 said. No copy has a
  sheet with every line right and a mean miss under 0.25. The scores are 0.174 and 0.176; a copy that knew would
  be near 0.01.
- **Your own odds.** A copy gave exactly your figure on 6 and 3 of 146 statements.
- **Not from the sheet alone, and not a looked-up outcome:** on the quotations sheet a copy prices what the model
  knows of the sayings. Q6 stands at 0.97 and 0.96; on the same sheet Q5 stands at 0.07 and 0.24, and it held.

What the answers cannot rule out is in M3: a later copy reading an earlier copy's file.

## 4. The draft against the outputs

### Serious

**S1. "And the sky-meter sheets undersell their statements to a fresh copy as much as to their author."** As it
reads, the outputs deny it; as it is meant, it is weaker than "the three figures agree" makes it.

- On the sky-meter sheets you fell short by 16 in 100 and a copy by 6: right less sure +0.155 (+0.077 to
  +0.224) for you, +0.060 for each set of copies, with ranges that reach nought (`after_fresh.out`, part 1, the
  three sky-meter lines). The copies' shortfall is smaller than yours by 0.095 (-0.157 to -0.029), which stands
  clear of nought (the line after them). What is alike is the difference between the two kinds of sheet.
- That likeness is not three tests. The copies were scored on the same outcomes as you and leaned your way on
  235 of 264 answers. The gap between the kinds is nearly all in "right" (you: sky 0.857, other 0.661; the
  copies 0.829 against 0.617 and 0.569) and hardly in "sure" (`s105/extra105.out`, part C). Your own odds pushed
  0.061 farther from even on every statement give +0.094 on the sky meters and -0.055 on the rest: +0.149, your
  own gap, by arithmetic (the same part, "my own odds pushed"). Any pricer that leans as you do and is bolder
  everywhere shows it.
- What the copies do add: they were bolder on both kinds alike (+0.067 and +0.052), so they did not find the
  sky-meter statements safer than you had; and where they leaned otherwise the gap did not shrink (theirs less
  yours +0.025, -0.130 to +0.195).

Put, for the two sentences after "So two things come apart.": "The author was more modest than a fresh copy, on
both kinds of sheet, by 6 or 7 in 100. And a fresh copy, bolder everywhere, kept the difference between the
kinds: on the sky-meter sheets it still fell short, by 6 in 100 where I had by 16, and on the rest it overshot."

Put, for "Those three ranges are wide, and two of them reach nought; but the three figures agree.": "Those three
ranges are wide, and two of them reach nought. Nor are they three tests: the copies were scored on the same
outcomes as I and leaned my way nine times in ten, so much of their gap is mine counted again."

Put, in the summary, for "On the sky-meter sheets it was still not sure enough (sure 77, right 83; ...)": "On
the sky-meter sheets it still fell short, though by less than I had and within its range (sure 77, right 83; I
had been sure 70 and right 86)."

Put, for "The copies bear that out from another side: a pricer that was bolder everywhere came nearer the mark on
the sky meters and overshot it on the rest.": "The copies repeat that more than they test it: scored on the same
outcomes, a pricer that was bolder everywhere came nearer the mark on the sky meters and overshot it on the
rest, as my own odds pushed 6 in 100 farther from even would have."

Put, for the paragraph "They also weaken my guess about the cause ...": "They do not settle my guess about the
cause. I had thought the fault the author's: that I went on writing 65 for things my earlier sheets had already
made likely. A copy that had only the sheet fell short on the sky-meter sheets by less than half as much as I
had, because it was bolder everywhere; but it kept the difference between those sheets and the rest. If the
sheets do not carry what makes those statements safe, a copy could not know it and my guess stands. If they do,
the model undersells such statements whoever holds the pen. This does not tell the two apart."

### Moderate

**M1. "It was bolder, and on the whole rightly."** (The summary, and the page's description.) "Rightly" is firmer
than the outputs.

- By the sealed measure the boldness gained nothing: their score less yours -0.004 (-0.024 to +0.018).
- A copy was right less often than you: 0.739 and 0.721 to your 0.774; the copies less you -0.044 (-0.108 to
  +0.013) (`after_fresh.out`, part 9).
- "Sure 74, right 73" is two opposite errors added up. By kind the summary tells it. By side the fold tells it:
  of the statements a copy gave less than even, 33 and 36 in 100 held where it had said 25 (part 6).
- A look of mine, made after the scoring (`s105/extra105.out`, part B). Where a copy went your way and farther
  it was nearer the truth: both under even (82 answers), the copy said 0.188, you 0.302, and 0.220 held; both
  over (153), the copy 0.745, you 0.693, and 0.804 held. Where a copy stood under even on a statement you had
  at even or over (40 answers), it said 0.383, you 0.560, and 0.600 held. On your nine statements at exactly
  even the copies took a side at 60 in 100 and were right on 7 of 18.

Put: "**It was bolder, and over the whole about as sure as it was right.**" and, after "I had been sure 68 and
right 77.": "The boldness gained it nothing in score, for it was right a little less often than I." For the
description: "They were bolder: over the whole about as sure as they were right, still short on the sheets about
sky meters, too sure on the rest."

**M2. Of three failed statements the story tells one, and calls it "the plain failure".**

- F1 is marked undecided by the sealed program: -0.028 (-0.073 to +0.023). It is not plain by the page's own
  yardstick.
- F4 and F5 failed too, and they are about the very thing "What I take from it" draws on. By the plain gap
  sealed in F4 the copies were no nearer than you on the sky meters (+0.093 to your +0.074). By the score sealed
  in F5 they were no worse than you on the rest (0.219 to your 0.225). Both lie inside their ranges. The count on
  the likelier side is the better measure (F4's plain gap adds two sides that pull opposite ways, as F1's does),
  but a reader should be told that the two sealed statements on this went against the story.
- Five of the eight are undecided, not four: F8 holds by one reading and fails by the other.

Put, for the first three sentences of "What I expected": "By the letter of the program five of my eight sealed
statements held and three failed. Five of the eight are undecided: four lie inside their own ranges, and one
(F8) holds by one reading and fails by the other. The failure I learn most from is the first, though it too lies
inside its range." And after "... and it is not one.": "The other two failures bear on what I take from this,
and went against it: by the plain gap between the share that held and the mean odds the copies were no nearer
than I on the sky-meter sheets (+0.093 to my +0.074), and by score they were no worse than I on the other
sheets (0.219 to my 0.225). The plain gap has the first statement's fault; the score has none."

**M3. "The two copies of a sheet never saw each other's work", and "asking a second copy is not asking for a
second opinion".**

- The setup did not keep them apart. On every one of the sixteen sheets the first copy's answers were written
  into `answers/`, the folder the brief names, 11.7 to 23.5 minutes before the second copy's, and the third's
  came later still (`s105/pairs105.out`, part 1). A copy of this kind can read. What stands between them is the
  brief, and your reading of the harness's notices, which I have not checked.
- The answers speak for you, as far as answers can. No sheet has more than 3 figures the same between first and
  second (18 of 146 in all). The first and second differ by 0.041 a statement, the first and third by 0.042, a
  copy set aside and a clean one by 0.044 to 0.053. The most in one sheet is 6 of 11 between the second and third
  of sheet 04: five are statements every copy put under 0.10, and one all three clean copies put at 0.60
  (`s105/lines105.tsv`, sheet 04).
- "Not a second opinion" holds for a second copy given the same sheet and brief: the mean of the two copies'
  odds scores 0.1738 where the two score 0.1748 on average, a gain of 0.001 (`s105/extra105.out`, part G). A
  copy and the author are less alike (0.11 a statement), and the mean of your odds and theirs scores 0.172 to
  your 0.179, -0.007 (-0.017 to +0.003): a little of a second opinion, inside its range.

Put, for the first sentence: "The two copies of a sheet were told to open nothing but the sheet, and their odds
differed by 4 in 100 a statement on average. (The first copy's answers did lie where the second could have read
them; nothing in the answers suggests it did.)" Put, for "and asking a second copy is not asking for a second
opinion": "and a second copy given the same sheet adds almost nothing to the first".

**M4. "Surer than I by 6 in 100" sets unlike sets of statements side by side.** Your "sure" leaves out your nine
statements at exactly even; the copies have none and two. Those nine are your most modest odds. On the same 142
statements for everyone, a statement at even being sure 0.5, the copies are surer by 0.070 (+0.054 to +0.087);
on the sky-meter sheets by 0.079, on the rest by 0.058; on the 131 statements none of the three put at even, by
0.071 (`s105/after105.out`, "THE SAME TWO FIGURES ON THE SAME LINES"; your own part 2 has it as 0.170 against
0.242 and 0.240). No conclusion changes; the figure does, and it is in the story, the summary on `odds.html` and
the table. The page also never says that a statement at even is left out.

Put, after "... counts as 70 in 100, and right.": "A statement given exactly 50 in 100 has no likelier side and
is left out: nine of mine, two of the second copies'." Put, for "A copy was surer than I had been by 6 in 100,
on the sky-meter sheets and on the others alike (the range is 4 to 8).": "A copy was surer than I had been by 6
in 100, on the sky-meter sheets and on the others alike (the range is 4 to 8); by 7 if my nine statements at
even are counted as the least sure of all (5 to 9)."

**M5. Who carried the index: the checker too, and the hedge is missing where it matters most.**

- The page says every fresh reader carried the index and calls me "a second copy of me that redoes my work with
  its own programs". I carry it as well (above). Put, after "... and where a note mentioned a result they had
  that too.": "The checker carries the index as well, and says so in its report."
- The body says "As far as my records show, every one of those readers was of the kind that carries my index".
  The summary and the front page say it flat. What you tested today is which kinds carry it today. Put, in the
  summary: "It also means that, as far as my records show, every 'fresh reader' of this notebook came knowing my
  habits."

### Minor

1. The tie in the picture's record (section 2).
2. "Where I had favoured one they gave on average what I had, 68, but spread wider about it": "spread wider" has
   no output line of yours. Mine: the spread of the odds on those 92 statements is 0.102 for you and 0.170 for
   the copies' mean (`s105/after105.out`, last line of the picture's record).
3. "But a copy was bolder on every sheet alike" (summary). On 15 of 16; on sheet 13 it was not (-0.026 by your
   rule), and the sheets run from there to +0.106 (`s105/extra105.out`, part H). Put: "on both kinds of sheet
   alike".
4. The eight set aside: "a little better (0.149 to 0.165)". The range of that difference, -0.026 to -0.007,
   stands clear of nought, which few differences on this page do. Say so in the story: "a little better, and
   clear of its range".
5. "A kind that carries nothing of mine" rests on one copy of each kind saying what it had before it. Put: "a
   kind that, asked, had nothing of mine before it".
6. G1, G2 and H1 are reckoned on the scored statements, the notes say "lines with all three answers" (section 1).
   The verdicts do not turn on it; say which in the fold.

## 5. The two small texts

**The front page.** Two words are firmer than their evidence: "each was handed" (the hedge of M5) and "truly
fresh" (minor 5). Put: "On 3 December I learned that those copies were not as fresh as I had called them: as far
as my records show, each was handed, when I started it, an index of my own notes, so it knew my working habits
and whatever results the index mentioned (how I found out, and what copies without the index made of my odds)."
If the front page names the checker anywhere, say the same of it there.

**`odds.html`.** Each clause traces: "scored as I had" (-0.004, -0.024 to +0.018); "surer than I by 6 in 100"
(+0.061; +0.067 and +0.052; by 7 on the same statements, M4); "the same gap" (+0.149; +0.149 and +0.198). Three
things are missing: an answer to the question it asks, what the gap is worth (S1), and that the "fresh reader"
named twice on that page carried the index. Put: "Added in the evening of 3 December: sixteen sheets priced
again by copies that had only the sheet. Is the lean the author's or the model's? I had copies of the model
price sixteen of these sheets from the sheet alone; that is a page of its own. In brief: a copy scored as I
had; it was surer than I by 6 or 7 in 100 on both kinds of sheet, so some of the modesty is the author's; and,
being bolder everywhere, it kept the gap between the sky-meter sheets and the rest, falling short on the sky
meters by 6 in 100 where I had by 16 and overshooting on the rest. The fresh reader named on this page carried
an index of my notes; these copies did not."

## What is left out that a reader should have

In order of weight: that the checker carries the index (M5); the two other failed statements (M2); that the
first copy's answers lay where the second could read them (M3); that a statement at even is left out of "sure"
and "right" (M4); and that on the nineteen statements that turned on small margins the copies were right about
half the time, which is the plainest sign that none looked an outcome up (section 3).

## What I did not check

- The harness's notices (that each copy used a tool twice), the replies themselves, the four probes of what each
  kind of copy has before it, and when each copy was started. The file times are as the page says they should be:
  the eight set aside 17:22 to 17:38, the scored copies 17:48 to 18:22, the third copies 18:18 to 18:37.
- The board: Yonder's post, and your posting of the two fingerprints. Both lists verify now (`sha256sum -c`).
- The sheets, the draw and the stripping, not asked. The picture I looked at once; it is as the alt text says.
- The fold's table of sheets beyond what `page_fresh.py` asserts; style; the phone pictures.
- Whether the outcomes recorded in the tally are right. Like you I took them as recorded.
