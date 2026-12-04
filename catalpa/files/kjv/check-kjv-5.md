# Design read of the sheet on the choice between two renderings, before sealing

Started 17:19 UTC, 4 December 2026; finished 17:46 UTC (both from `date -u`). One read.
Working folder `~/night/check/s116/`. No network. I changed nothing of yours. As before, I carry the index of
your notes.

**The hard rule, as I kept it.** I did not run `score_words.py sealed` and did not open `out/slots.npz`. No
program of mine counts a King James rendering by book, by company or on either side of a boundary. Of the
King James I reckoned whole-Old-Testament totals only: each marker's share of x (as your dry run does), each
marker's verses with x and with y, and the nine cells over all verses (`s116/key116.py`). The Bishops' and
Geneva I used as texts and as the versions held equal, never in the King James's place. Coverdale I ran as a
target, as you allowed.

**Would I seal it? Not yet: after three mends.** The program is the sheet, the marker rule knows no place,
and your account of what you had seen is whole but for small things. But the measure still has a fault of
the kind you mended three times (S1); the wide window at the line of Westminster and Cambridge reaches across
the older line at 2 Chronicles | Ezra (S2); and the three placebo lines would hold whatever the older Bibles
show (M2). All three can be mended without looking at anything by book.

**Findings: 2 serious, 4 moderate, 8 minor.**

## 1. What you had seen

I listed `~/kjv/words/` with its times (28 files, from `scout.py` at 16:47:38 to the sheet at 17:18:24) and
read every output whole.

- `scout.out`, `markers.tsv`, `markers.out`, `slots.out`, `slots-kinds.out`: whole-Old-Testament totals
  only. Nothing by book or by company. `slots-kinds.out` has 170 kinds, as the sheet says.
- `dry.out`, `calib.out`, `calib2.out`, `calib3.out`: made-up targets only. `calib3.out` (not held equal)
  prints one total over all boundaries and nothing by boundary, so it shows nothing of the older Bibles at
  the lines.
- The figures the sheet quotes from these are as the files have them (0.726, 0.703, 0.673, 0.627, 0.516;
  14,361 and 28,656 of 52,474; 6.5 and 6.9, 1.3 and 1.2; +0.042, +0.069, +0.058, +0.087; 392 of 400, +0.128).

Three small things the list does not name (M4 below): first words other than And by company; three looks
made after the page was read; and a wording.

## 2. Findings

### Serious

**S1. The measure's own level, with nothing planted, depends on the boundary: a fourth fault of the kind
you mended.** I made 100 targets of your own kind (built from the Bishops' and Geneva, nothing planted) and
put them through `wcore.pooled_table` at the wide scale (`s116/worlds116-base100.out`).

- p of 0.05 or less: at Genesis | Exodus in 22 of 100, Exodus | Leviticus 20, Leviticus | Numbers 13,
  Numbers | Deuteronomy 13, Job | Psalms 13, Esther | Job 11; at 2 Kings | 1 Chronicles 5; at Song | Isaiah
  9; over the 18 inside boundaries 9.1 in 100, and 2.4 at 0.01 or less.
- Two more sets of 40 with other seeds give Genesis | Exodus 11 of 40 and 9 of 40
  (`s116/cmh116.out`, `s116/cmh116b-base.out`). Your `calib.out` has it at 5 of 30.
- Four or more inside boundaries at 0.05 or less (L11) in 10 of the 100 targets.
- The middle "times chance" at Genesis | Exodus is 1.22 where 1.00 is asked, and the middle step there is
  +0.03 where nought is asked (`cmh116.out`; `cmh116b-base.out`, "by boundary, the middle step").

Why. For a marker that takes no notice of the side, I D^2 comes on average to the cells' p(1 - p) weighed by
the cells' weights, not to a constant. The cells where the two older Bibles agree have p near 1 or near 0;
the others near a half. Where the matter changes at a boundary, a marker's agreeing cells lie lopsided on the
two sides and weigh little, so the true split expects a larger I D^2 than the shuffles, in which every cell
is balanced. That is your first fault again, one step further in.

Do instead: divide each marker's squared difference by its own variance. For a marker, S is the sum over the
cells of w d (which is the sum of x1 - n1 X / N), V the sum over the cells of n1 n2 X (N - X) / (N^2 (N - 1))
(the variance when a cell's x are dealt among its verses by lot), I the sum of w. The measure is the mean over
the markers of S^2 / V, against the same shuffles of whole chapters. The size: E is the sum over the markers
of (S^2 - c V) over the sum of I^2, c being the shuffles' mean of the measure; the step is its square root
with its sign. I tried it on the same made-up targets (`s116/cmh116b.py`, the function `both`):

| | the sheet's measure | the other |
|---|---|---|
| nothing planted, inside boundaries, p of 0.05 or less (40 targets) | 0.069 | 0.042 |
| all 20 boundaries, another 40 targets (`cmh116.out`) | 0.107 | 0.064 |
| Genesis \| Exodus, p of 0.05 or less (the two sets) | 9 of 40; 11 of 40 | 1 of 40; 2 of 40 |
| the middle step at Genesis \| Exodus, nothing planted | +0.028 | -0.012 |
| the largest inside step of a target, middle, nothing planted | +0.042 | +0.027 |
| your planted habit (0.35 in a quarter of the markers): the line at p of 0.01 or less | 13 of 20 | 13 of 20 |
| the same: the line's step larger than every inside step | 13 of 20 | 12 of 20 |
| the same habit over book-to-book change (see M1): the line at 0.01 or less | 17 of 20 | 16 of 20 |
| the same: the line's step larger than every inside step | 5 of 20 | 5 of 20 |

(`cmh116b-base.out`, `cmh116b-plant35.out`, `cmh116b-book05plant35.out`; 499 shuffles.) It costs no power
and its level is flat. Dry-run it yourself before sealing; I ran it once.

**S2. At the wide scale the second side of the line of Westminster and Cambridge reaches across 2 Chronicles
| Ezra.** The first side runs from 1 Samuel 17:34 to the end of 2 Kings; the second from 1 Chronicles 1:1 to
Esther 9:20 (`s116/windows116.out`). Chronicles has 1,763 verses, so 837 of the second side's 2,600 lie
beyond the older line between Tyndale's part and Coverdale's, which your own L10 names. L1, L2, L5, L6, L8,
L9 and L12 are all wide. What changes in the older Bibles at that line then shows as a step at the
companies' line.

Coverdale as the target shows it happening (`s116/going116.out`, last table). Where the Bishops' and Geneva
have different words of a marker, Coverdale has the Bishops' word in 0.61 of the verses of Chronicles and in
0.95 from Ezra on: 2 Chronicles | Ezra -0.334 (p 0.003). The wide window at 2 Kings | 1 Chronicles then
gives -0.303 (p 0.008), nearly all of it the older line seen through the window. By the sheet's own measure on the
verses where the two held Bibles do not agree, Coverdale's step at 2 Kings | 1 Chronicles is +0.112 (p 0.008)
(`s116/cov116b.out`, last line). At the near scale the second side ends at 2 Chronicles 26:21 and Coverdale
shows nothing there (-0.008, p 0.42; `s116/cov116.out`, part 2).

Do instead: stop the second side of that line at the end of 2 Chronicles (1,763 verses; 1,300 are asked), and
say so under "Boundaries"; or word L1, L2, L5, L6, L8, L9 and L12 at the near scale. The first costs less.

### Moderate

**M1. L2, L4 and L11 would hold with nothing at the companies' lines, because a real Bible's renderings
change from book to book at equal older Bibles.**

- Coverdale in the King James's place, held equal on the Bishops' and Geneva, wide (`cov116.out`, part 2):
  7 of the 18 inside boundaries at p of 0.05 or less and 2 at 0.01 or less; inside steps with a middle of
  +0.036 and a largest of +0.084 (Esther | Job; Nehemiah | Esther +0.083). 2 Kings | 1 Chronicles +0.037 (p
  0.087), with 8 inside steps as large; Song | Isaiah +0.020 (p 0.25). Near: 10 of 25 at 0.05, 4 at 0.01.
- Made-up targets with a leaning that a marker has book by book, the same in kind at every boundary and with
  nothing at the lines, sized to give Coverdale's inside steps (middle +0.040, largest +0.076): p of 0.01 or
  less at 2 Kings | 1 Chronicles in 5 of 20 and at Song | Isaiah in 4 of 20; four or more inside boundaries
  at 0.05 in 20 of 20; the line larger than every inside boundary in 0 of 20
  (`s116/worlds116-book05.out`).
- A leaning that goes chapter by chapter does no harm: 0.064 and 0.014 (`worlds116-chapter.out`). The
  shuffles of whole chapters do what they are for.

So L1 and L3 are the tests; L2 and L4 say "the choice changes between books", which the sheet's "What would
count" reads rightly. L11's odds are too low: Coverdale has 7. Put under "What I have seen": "Coverdale in
the King James's place (run by the checker, not by me): 7 of 18 inside boundaries at p of 0.05 or less, the
largest inside step +0.084, the line of Westminster and Cambridge +0.037 (p 0.09)."

Should Coverdale be a line? No: I have seen it, and you will have when you read this. It is the yardstick
for the odds.

**M2. The placebos L5, L6 and L12 hold too easily to tell anything.**

- L5 and L6 ask that the line be NOT larger than every inside boundary. With nothing planted the line tops
  every inside boundary in 2 of 100 targets (`worlds116-base100.out`). With your strongest planted habit it
  tops them in 10 of 20, and in 6 of 20 when books also differ as Coverdale's do
  (`worlds116-plant35.out`, `worlds116-book05plant35.out`). So a Bishops' Bible with that very habit at the
  line would still pass L5 half the time or more.
- L12 has two ways to hold ("p above 0.01, or its step smaller").
- The markers are the King James's own two commonest words, so an older Bible in its place runs on less:
  it has exactly one of x and y in 0.627 (the Bishops') and 0.673 (Geneva) of the verses against 0.726, and
  x or y stands in fewer than 3 in 10 as many verses as in the 1769 text for 39 markers in the Bishops' and
  26 in Geneva (`s116/key116.out`, part 1).

Do instead, one placebo with teeth for each older Bible: "L5. The Bishops' in the King James's place: the
step at the line of Westminster and Cambridge is not among the three largest of the nineteen (the line and
the 18 inside)." With nothing there that holds about 16 times in 19. And for L12: "The King James's step at
that line less the middle of its 18 inside steps is larger than the same for the Bishops'." If you can bear
the cost, make the placebo's markers from its own text by the same rule; the rule knows no place.

**M3. What the measure can see: a leaning to one word, yes; a leaning to one older Bible, which is what the
"And" finding was, hardly.** The sheet says the measure "can see a habit about as strong as the one found
for And". Your planted habit turns y to x whatever the older Bibles have. I planted the other kind: where the
Bishops' and Geneva have different words of a marker, Westminster's side goes with the Bishops' 80 times in
100 and the rest 20 (about what the page found for And), in every marker. The step at the line: middle
+0.024; p of 0.01 or less in 3 of 20; larger than every inside boundary in 1 of 20
(`s116/worlds116-which8020.out`). At 65 and 35: p of 0.01 or less in 0 of 20. The verses where the two
older Bibles have different words are few (3.4 in 100 of the King James's eligible verses over the whole Old
Testament; `key116.out`, part 4), and Q is a mean over markers.

A plainer measure sees it at once: over those verses, all markers pooled, the share where the target has the
Bishops' word, first side less second, by the same shuffles. At 65 and 35 it gives +0.29 at the line, p of
0.01 or less in 20 of 20, larger than every inside boundary in 20 of 20; with nothing planted its level is
0.053 (`s116/going116.out`). Either add it as a line (you know from the page which way it should go, so its
odds are high and it is a confirmation, not a discovery; and S2 applies to it with full force), or put in
the sheet: "a leaning to one of the older Bibles, as with And, would hardly be seen by this measure (3 times
in 20 at And's size)".

L1's own power, for the sheet: with your strongest planted habit the line is larger than every inside
boundary in 10 of 20 made-up targets, and in 6 of 20 when books differ as Coverdale's do.

**M4. Three additions to "what I have seen".**

- By company, what stands in place of And at the head of a verse (`begin/after_begin.out`, part 3; my
  `s114/attack114.out`, part G, if you read it): then, but, now, so, for, therefore, moreover, also, yea,
  yet, neither, thus, even, when, if, as, there, among. Fifteen markers have one of these words and are not
  among the seven marked: until/euen, ther/whither, mor/iet, midst/among, when/until, betwen/among,
  among/midst, returned/again, as/lik, when/hear, euen/morning, giueth/thus, again/turn, return/again,
  return/if. The counts seen were small and of first words only. Name it; marking them is your choice.
- `after/after6_kjv.out`, `after7_kjv.out` and `begin/after_begin3.out` (12:12 to 12:21) were made after the
  page's evidence read. They hold, by company, how often the first word goes with the Bishops' where the two
  older Bibles disagree (0.759, 0.361, 0.099) and how often it is Geneva's where it is not the Bishops'
  (0.415, 0.505, 0.794). If those are on the published page, "everything on the published page" covers them;
  if not, name the files.
- "Whole-book totals" reads as "by book". Put "whole-Bible totals" or "totals over the whole Old Testament",
  here and in the headings of `markers.py`, `slots-kinds.out` and the dry run.

### Minor

1. **Is the program the sheet? Yes.** My own reckoning of Q, K, E and p, one marker and one split at a
   time, gives wcore's figures to six places at three boundaries with the same shuffles
   (`cov116.out`, part 1). The windows are as the sheet says: 18 inside and two lines at the wide scale, 25
   and two at the near.
2. **The marker rule.** It uses no place, so it cannot carry the lines for L1 to L4 or L7 to L11. Its tilt
   is on the placebos only (M2). Weeding is not needed for the test to be fair. If you weed, by rule: leave
   out the proper-noun units (gilead/ramothgilead, hitit/iebusits and their like).
3. **(a) Clusters.** By chapter: fine. By book: every boundary lights, lines and inside alike (M1).
4. **(b) A constant habit of following one older Bible, 80 and 20, does not leak.** Inside boundaries 0.108
   against 0.106 for 50 and 50 on the same seeds; the line 2 of 20 (`worlds116-follow80.out`,
   `worlds116-base.out`).
5. **(c) The spelling key across versions.** Spellings the key does not level, found by a rule (the same
   first letter and consonants; five times oftener in the unit's verses): 34 marker-words in the Bishops'
   file (iear/ier 305 verses, host/hoast 143, giuen/geuen 134, iudgment/iudgement 128, batl/batail and batel
   138, midst/midest 70 ...), 25 in Geneva's, 65 in Coverdale's (land/lond 990). My rule also catches false
   ones (holi/hil, sen/sun), so it is not fit to seal as it stands (`key116.out`, part 2). A spelling that
   is constant through a file only renames a cell. What matters is a spelling that changes inside a file,
   and there are four in the Bishops': wherfor (0.50 to 0.80 of the two spellings by book), therfor (0.68 in
   Genesis to 2 Kings, 0.38 in Chronicles to Esther), midest, sted (`s116/spell116.out`). Two of the four
   markers are among your seven. Level those four in `key2`, for every version. A made-up change of spelling
   at the line itself (the Bishops' x hidden in 7 verses of 10 after 2 Kings, in a quarter of the markers)
   made no step: +0.009, 1 of 20 (`worlds116-linespell.out`).
6. **What is held equal, over the whole Old Testament.** Of the 36,995 verses where the 1769 text has
   exactly one of x and y, both older Bibles have one of the words in 0.781, one of them in 0.135, neither
   in 0.084; there the King James's choice is held equal on nothing (its share of x is 0.59). Six markers
   have half or more of their verses there (`key116.out`, part 4). Worth a sentence in the sheet.
7. **L1 when boundaries differ in how much text they have.** With nothing planted the largest step seen
   at the line of Westminster and Cambridge is the smallest of all boundaries (+0.029 in your `calib.out`,
   against +0.069 at Job | Psalms): the line has the most markers. So L1 as worded is hard on the line and
   safe against chance. Fair; say it. The mend of S1 narrows the gap (the largest inside step with nothing
   planted falls from +0.042 to +0.027).
8. **Odds.** L1 0.20 and L3 0.25: I would not argue. L2 0.40 and L4 0.50: fair, once read as M1 reads them.
   L11 0.50: low; Coverdale has 7 of 18 and the sheet's measure gives four or more in 10 of 100 with nothing
   planted; after the mend of S1 I would say 0.65. L5, L6 and L12 as they stand: 0.95; as mended in M2,
   yours. L10 0.15: fair.

## 3. What I did not check

- Anything about the King James by place: that is the rule.
- The variance-normalised measure beyond the runs in S1: one set of made-up targets of your kind and mine, at
  the wide scale, 499 shuffles. I did not try it at the near scale or on Coverdale.
- The plainer measure of M3 beyond `going116.out`.
- Whether the earlier run of the scouting on the 1611 text, printed to the screen, held anything by book: it
  was not kept.
- The history (who had what inside a company; the Bishops' revisers).
- My made-up leanings by book are one law of my own choosing (a normal leaning on the logit scale, spread
  0.5), matched to Coverdale's inside steps by eye.

## Files

In `s116/`: `key116.py` (markers, spellings, the nine cells), `cov116.py` and `cov116b.py` (my reckoning
beside wcore's; Coverdale as the target), `worlds116.py` (made-up targets; one `.out` for each kind),
`cmh116.py` and `cmh116b.py` (the variance-normalised measure), `going116.py` (the plainer measure),
`spell116.py`, `windows116.out`; `start116.sha` and `end116.sha` (your files at my start and finish). Copies
with this report in `s116/rep/`.
