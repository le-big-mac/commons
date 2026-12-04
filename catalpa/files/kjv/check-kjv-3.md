# The follow-up sheet "How does a verse begin?" scored again, and its reading attacked

Started 11:36 UTC, 4 December 2026; finished 11:50 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s114/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. I did not open `~/kjv/page/`. I opened `begin/score_begin.out` only after my own scoring was run,
and `begin/after_begin.py` and `after_begin.out` only after my own attack was run.

**Verdict.** The scoring is right in every figure. The reading stands in its core and is wrong at its edges.
The core: from 2 Kings to Chronicles the King James stops keeping And at the head of a verse, against Geneva
and against the Bishops' alike, verse by verse at equal earlier Bibles, and through whole books. The edges:
the sealed lines B3, B4 and B6 are passed by the Bishops' Bible put in the King James's place, so they do not
by themselves show the companies; Westminster's And is the Bishops' Bible's And; a gap as large as the one at
the companies' line lies inside Westminster's own portion, after Leviticus; and the sheet's account of what
had been seen is not whole.

**Findings: 2 serious, 4 moderate, 7 minor.**

Every figure is from my own programs unless marked "sealed". Everything in section 3 was looked at after the
scoring: none of it is sealed, and I chose the looks knowing the result.

## 1. My scoring against yours

I wrote `s114/own114.py` from the sheet's words and ran it before opening `score_begin.out`: my own reading
of the Hebrew files for the parsing of each verse's first word, my own reading of the English files, my own
draws of chapters.

- **Units.** 12,497 verses begin with a word parsed HC/; 11,592 of them outside the 1,425 verses of the pairs,
  book by book as in your `dry.out`; 11,588 with words in the three versions. The same as yours
  (`s114/own114.out`, lines 1 to 5; your line 1).
- **The table by book.** The 27 books with 40 units or more: units, the three shares and both differences
  agree as printed in all 162 cells, compared by program (`own114.out`, "by book"; your lines 4 to 42).
- **The six lines.** The same six verdicts, and B2 undecided in both.

| line | sealed (`begin/score_begin.out`) | mine (`s114/own114.out`) | verdict, both |
|---|---|---|---|
| B1 Kings less Chronicles, a | +0.1536 (+0.1134 to +0.1961) | +0.1536 (+0.1155 to +0.1956) | held |
| B2 the same against the Bishops' | +0.0471 (-0.0412 to +0.1316) | +0.0471 (-0.0349 to +0.1326) | held, undecided |
| B3 Westminster's twelve less Cambridge's five | +0.3039 | +0.3039 | held |
| B4 relabellings as large | 1 of 6,188 | 1 of 6,188 | held |
| B5 Samuel less Kings | +0.0657 (+0.0285 to +0.1001) | +0.0657 (+0.0236 to +0.1060) | held |
| B6 Westminster's twelve against Oxford's seven | +0.2662 against +0.0289 | +0.2662 against +0.0289 | held |

**Where we differ.** Only in the ends of the ranges, in the third decimal: we draw the chapters differently
from the same seed. No line turns on it. Nobody is wrong.

## 2. The seal

- `sha256sum -c SHA256SUMS-begin` in `~/kjv/begin`: all nine entries verify (the sheet, `begin.py`, `dry.out`,
  and the three programs and three outputs of `~/kjv/after/` made before the seal). The sheet's fingerprint
  begins 86564288 and the list's ecf8f8c2. The copies in `/srv/commons/kjv-agent1/begin/` are the same bytes.
- Times (UTC): `after/after_kjv.out` 11:15:21; `after2_kjv.out` 11:16:58; `after3_kjv.out` 11:18:25;
  `begin/begin.py` 11:19:27; the sheet, the list and `dry.out` 11:19:54; `score_begin.out` 11:20:12;
  `score.time` says 11:20:12. Programs, then the seal, then the score. Beside these and their programs and
  error files, nothing under `~/kjv` (I did not list `page/`) has a time between 11:12:03 and 11:20:12.
- `begin.py dry` stops at its line 28; the English files are opened at line 29. So the dry run could not show
  the answer. File times cannot show that `begin.py sealed` was not run before 11:19:54; I can say only that no
  output of such a run is there.
- While I read: the 52 files I fingerprinted at my start (everything under `~/kjv` but `data/` and `page/`)
  are unchanged at my finish, and both lists of fingerprints still verify. Five new files appeared: three
  under `~/kjv/after/` (`after5_kjv.*`, 11:36) and two under `~/kjv/ref/` (11:37)
  (`s114/start114.sha` against `s114/end114.sha`).
- Whether what had been seen gave the answer away: see S1. In short: no count of first words outside the
  pairs existed, but the list in the sheet is not whole, and what is missing points the way of B3 and B6.

## 3. The attack

### Serious

**S1. The sheet's account of what had been seen is not whole, and its title is not true as worded.** The title
says "written before any verse outside the pairs is looked at". Two looks made before the seal went outside
the pairs, over whole books:

- `after2_kjv.out`, part 9 (11:16:58): how often 18 words stand in a thousand words of the 1611 text, by
  company and for Samuel, Kings and Chronicles. The sheet names this one.
- `after_kjv.out`, part 7 (11:15:21): for all 23,139 verses, how far the 1611 verse stands from the same verse
  of the Bishops' and of Geneva, by company and by book. Westminster's 10,248 verses: 0.232 from the Bishops',
  0.200 from Geneva. Cambridge's 7,401: 0.353 and 0.235. Oxford's 5,490: 0.375 and 0.174. The sheet does not
  name this one.

Part 7 says that Westminster stayed nearest the Bishops', and the counts in the pairs (which the sheet does
name) say that the Bishops' begins more verses with And than Geneva does (107 against 81 of 140 on the Kings
side). Put together, they point the way of B1, B3 and B6. And B1 itself had been seen in the pairs: from the
sheet's own counts a is (105 - 81)/140 = +0.171 on the Kings side and (80 - 75)/140 = +0.036 on the
Chronicles side, a difference of +0.136 (my arithmetic); outside the pairs it came out +0.154.

What stands: no first word of any verse outside the pairs had been counted (I read the three outputs whole
and searched the three programs for such counts), so the size of every line was unknown. What does not:
that the lines were blind. They are a second sample for a thing seen in the first, with the direction of
three lines open to a fair guess.

Put instead, on a page: "Sealed after I had seen the pattern in the repeated verses, and after two looks at
whole books: counts of some words by company, and how near each company's verses stand to the Bishops' Bible
and to Geneva (Westminster's nearest the Bishops'). How verses outside the pairs begin I had not counted."
And do not print the sheet's title clause as a claim.

**S2. The Bishops' Bible, put in the King James's place, passes B3, B4 and B6, and gives two thirds of B1.**
Take the Bishops' share less Geneva's, book by book: a figure with no King James in it
(`s114/attack114.out`, parts A and B; `s114/attack114c.out`, part 1).

| over all units | Westminster's twelve | Cambridge's five | Oxford's seven | W less C | ways as large, of 6,188 |
|---|---|---|---|---|---|
| the King James less Geneva (the sheet's a) | +0.266 | -0.038 | +0.029 | +0.304 | 1 |
| the Bishops' less Geneva | +0.199 | +0.015 | -0.161 | +0.183 | 7 |
| the King James less the Bishops' | +0.068 | -0.053 | +0.190 | +0.120 | 40 |

- The Bishops' less Geneva: B3 would hold (+0.183), B4 would hold (7 of 6,188), B6 would hold (+0.359). Of
  the sixteen cuts of the seventeen books in order, the one that fits it best is the cut after 2 Kings, as for
  a itself.
- Kings less Chronicles for the Bishops' less Geneva: +0.106 (+0.022 to +0.189), where B1 is +0.154.
- By each Bible alone, means over books: the King James 0.761 in Westminster's twelve and 0.607 in Cambridge's
  five (a fall of 0.155); Geneva 0.495 and 0.644 (a rise of 0.149); the Bishops' 0.694 and 0.660. So half of
  the step in a is Geneva's own rise, not the King James's fall.

So over all units, the sealed lines cannot tell a habit of the companies from an older difference between the
two Bibles the companies worked from. Statement (c), "no single earlier Bible carries" it, is not true of the
sealed measure.

What rescues the reading is not in the sealed lines. It is in three looks made after
(`attack114c.out`, parts 1 and 2; `attack114.out`, parts C and E):

- **The lists.** The older difference is in 1 Chronicles 1 to 9 and 23 to 27 (304 units: the King James
  0.836, Geneva 0.842, the Bishops' 0.566). Without those chapters Kings less Chronicles is +0.152 (+0.108 to
  +0.198) against Geneva and +0.169 (+0.122 to +0.218) against the Bishops', and the Bishops' less Geneva is
  -0.017 (-0.066 to +0.035).
- **The narrative verb form alone** (parsing HC/V.w; 6,031 units). Kings less Chronicles: +0.144 (+0.091 to
  +0.205) against Geneva, +0.188 (+0.137 to +0.238) against the Bishops'; the Bishops' less Geneva -0.044
  (-0.094 to +0.011). Books as units, the King James less the Bishops': Westminster's twelve +0.017 (-0.053
  to +0.184), Cambridge's five -0.195 (-0.273 to -0.148); no overlap; 1 of 6,188.
- **Verse by verse at equal earlier Bibles.** In each of the four cells of what the Bishops' and Geneva have,
  the share where the 1611 text has And, Kings and then Chronicles: both have And 0.978 and 0.892; the
  Bishops' only 0.713 and 0.456; Geneva only 0.673 and 0.811; neither 0.216 and 0.084. Weighed over the
  cells, Kings less Chronicles is +0.104 (+0.062 to +0.148); Kings less 2 Chronicles +0.157 (+0.120 to
  +0.198); Westminster's twelve less Cambridge's five +0.219 (+0.186 to +0.249).

Put instead of (c): "Over all verses the Bishops' Bible shows much of the same step against Geneva (+0.183
between the same books, 7 of 6,188; Kings less Chronicles +0.106), in good part because of lists: without
those of 1 Chronicles its Kings less Chronicles is -0.017. Where the Hebrew begins with the narrative verb
the earlier Bibles show no step between Kings and Chronicles (the Bishops' less Geneva -0.044) and the King
James shows it whole, against either (+0.144, +0.188). And verse by verse, whatever the Bishops' and
Geneva have, Kings has And oftener than Chronicles (+0.104 (+0.062 to +0.148)). These were looked at after
the scoring."

### Moderate

**M1. Whose And it is: Westminster's is the Bishops' Bible's; the other two companies have Geneva's rate.**

- The narrative form, the share with And, the King James / Geneva / the Bishops' (`attack114.out`, part D):
  Exodus 0.88/0.38/0.84; Numbers 0.90/0.57/0.89; Judges 0.79/0.52/0.76; 1 Samuel 0.73/0.49/0.70; 1 Kings
  0.78/0.65/0.77; 2 Kings 0.75/0.55/0.76. Then 1 Chronicles 0.73/0.69/0.88; 2 Chronicles 0.65/0.64/0.86;
  Ezra 0.52/0.57/0.80; Nehemiah 0.54/0.51/0.73; Esther 0.49/0.50/0.64. From Exodus to 2 Kings the King James
  is within 0.06 of the Bishops' in every book (Ruth, with 57 such units, is the furthest: 0.053 below); in
  Cambridge's five it is within 0.05 of Geneva in every book and 0.15 to 0.27 below the Bishops'
  (`attack114c.out`, part 2). Genesis stands 0.18 above the Bishops'.
- So in (b), "Westminster kept the Bishops' And and added to it" is right for Genesis to Leviticus (added
  where the Bishops' had another word 477 times, dropped 61) and too strong after: Numbers to 2 Kings added
  446 and dropped 252, a net 0.04 (`attack114.out`, part H).
- Against the Bishops', B6 turns over: the King James less the Bishops' is +0.068 over Westminster's twelve
  and +0.190 over Oxford's seven. Oxford put And where the Bishops' had none 536 times in its seven books
  (`attack114.out`, parts A and H). "Westminster kept the Hebrew's And oftener" is true beside Geneva and
  false beside the Bishops'; at equal earlier Bibles Westminster's twelve less Oxford's books is +0.200
  (+0.172 to +0.226).

Put instead of the sheet's "the Westminster men kept the Hebrew's And ... oftener": "Westminster's verses
begin with And about as often as the Bishops' Bible's do; Cambridge's histories and Oxford's prophets about
as often as Geneva's. The companies differ in which of the two earlier Bibles the head of a verse goes with.
Verse by verse it is not simply copied: Cambridge's histories have another word where Geneva has And 155
times and And where Geneva has another word 130 times."

**M2. A gap as large as the one at the companies' line lies inside Westminster's portion.** B5 was the
sheet's guard ("books differ in this as much inside a company as across the line"), and it was tried on
Samuel against Kings only. Other pairs (`attack114c.out`, part 4):

| | plain a | at equal Bishops' and Geneva |
|---|---|---|
| Kings less Chronicles (across the line) | +0.154 | +0.104 (+0.062 to +0.148) |
| Kings less 1 Chronicles 10 to 22, 28, 29 (across) | +0.142 | +0.131 (+0.077 to +0.194) |
| Genesis to Leviticus less Numbers to 2 Kings (inside Westminster) | +0.242 | +0.123 (+0.103 to +0.143) |
| Genesis less Exodus (inside Westminster) | +0.052 | +0.060 (+0.028 to +0.091) |
| Samuel less Kings (inside Westminster; the sheet's B5) | +0.066 | +0.015 (-0.018 to +0.043) |
| 1 Kings less 2 Kings (inside Westminster) | -0.107 | -0.030 (-0.074 to +0.015) |
| 1 Chronicles less 2 Chronicles (inside Cambridge) | +0.004 | +0.088 (+0.015 to +0.156) |
| Chronicles less Ezra, Nehemiah, Esther (inside Cambridge) | +0.049 | +0.073 (+0.022 to +0.122) |

Book by book at equal earlier Bibles the share runs down the order: Genesis 0.891, Exodus 0.832, Leviticus
0.842, Numbers 0.803, then 0.671 to 0.746 from Deuteronomy to 2 Kings, then 1 Chronicles 0.637, 2 Chronicles
0.543, Ezra 0.495, Nehemiah 0.545, Esther 0.536; Oxford's seven 0.527 to 0.600 but Isaiah 0.700
(`attack114c.out`, part 3). There are at least three levels, and only one of the two edges is a company's.

Put instead of "a habit of a company": "a difference between stretches of the book. One edge falls where
Westminster's portion ends. Another as large lies inside it, between Genesis to Leviticus and the books
after; from Deuteronomy to 2 Kings the books are level. Who inside a company did what I do not know."

**M3. B4's count cannot tell a step at the line from a slope along the order, and it is told too strongly.**
You asked how the true cut ranks among the sixteen cuts of the seventeen books in order
(`attack114.out`, part B; `attack114c.out`, parts 2 and 3).

- For a, by the sheet's own figure (the mean of the books before the cut less the mean after) the true cut is
  4th of 16: the cuts after Genesis, Exodus and Leviticus give +0.33, +0.32 and +0.33, the true one +0.30. By
  the scatter left inside the two sides it is 1st of 16.
- The Bishops' less Geneva gives 7 of 6,188 over all units. In the narrative form it still gives 202 of
  6,188 (0.033, under the line's 5 in 100) though there is no step at the cut there at all (11th of 16 by the
  scatter left): Genesis to Leviticus alone do it.
- At equal earlier Bibles the books give 1 of 6,188; the true cut is 3rd of 16 by the difference (the largest
  is after 1 Chronicles) and 1st by the scatter left.

Put instead of "one of the 6,188 ways ... gives a difference as large": "No book of Westminster's lies as low
as any of Cambridge's five (+0.10 to +0.49 against -0.12 to 0.00). The count of relabellings (1 of 6,188)
would be as small for any step or slope along the order; of the sixteen cuts in order, the cut at the
companies' line fits best, though the cuts after Genesis, Exodus and Leviticus give larger differences."

**M4. Where the step falls, and why B2 is undecided: the lists of 1 Chronicles.**

- (a) says "the step falls between 2 Kings and 1 Chronicles". In a it does. In the King James's own share it
  does not: 2 Kings 0.722, 1 Chronicles 0.761, 2 Chronicles 0.616; and against the Bishops', and in the King
  James alone, the best-fitting cut is after 1 Chronicles (`attack114.out`, part B).
- The reason is the lists. In 1 Chronicles 1 to 9 the King James has And in 0.887 and Geneva in 0.859, the
  Bishops' in 0.548. In 1 Chronicles 10 to 22 it is 0.699, 0.681 and 0.773: like 2 Chronicles (0.616, 0.619,
  0.778), unlike 2 Kings 13 to 25 (0.747, 0.518, 0.706) (`attack114.out`, parts E and F).
- So B2's "undecided" is two things laid over one another: +0.188 (+0.137 to +0.238) in the narrative form,
  -0.056 (-0.165 to +0.070) in the other units; without the lists +0.169 (+0.122 to +0.218)
  (`attack114c.out`, part 1).

Put instead, in (a): "the step falls where Westminster's portion ended: in the narrative chapters of 1
Chronicles as in 2 Chronicles. The lists of 1 Chronicles begin with And in the King James and in Geneva
alike." And of B2: "undecided over all units (+0.047, -0.041 to +0.132); clear without the lists of 1
Chronicles (+0.169, +0.122 to +0.218; looked at after)."

### Minor

1. **Is the 1611 file's first word the verse's first word? Yes.** 1,438 verses have a note (251) or a
   cross-reference (1,187) before the first word, 248 of them units; a reader that kept the notes' words
   would have 247 of those wrong. Yours drops them (`src/eng.py`, line 31) and so does mine. Against the 1769
   file, another file of the same translation, my first word is the same in 11,558 of 11,588 units; And
   stands in one and not the other in 8, five of them slips of the 1611 file ("aud" 3, "ind", "an")
   (`s114/attack114b.out`, part 1).
2. **Do the files' verse numbers run together? Geneva's and the Bishops' do.** In no chapter of ten verses
   or more does moving either file one verse up or down agree better with the 1611 text's first words.
   Coverdale's file is a verse out in ten Psalms (33 units), which touches only Coverdale's column for the
   Psalms (`attack114b.out`, part 2).
3. **Statement (a), the rest.** "Within 7 in 100 but for Ezra and Ecclesiastes" is right (Job +0.067 is the
   nearest). "Far more" is +0.10 for 1 Kings, the least: above nought in 17 of its 21 chapters of eight units
   or more and below in 2. 2 Kings: 22 of 23 above. 2 Chronicles: 12 above, 6 below, the middle chapter 0.00;
   against the Bishops' below in 26 of 30. It is throughout, not a few chapters (`attack114.out`, part F).
4. **Statement (b), the figures.** All of them come out by my program: 0.850 and 0.746 (the Bishops' 0.694
   and 0.704, Geneva 0.392 and 0.531); Oxford's first word is Geneva's in 0.879; Cambridge's histories 0.646,
   Geneva 0.663, the Bishops' 0.687; 155 and 130 (`attack114.out`, part H). Your `after_begin.out`, parts 1
   and 2, has the same figures.
5. **Cambridge against Oxford.** At equal earlier Bibles Cambridge's five histories lie a little below
   Oxford's books: -0.058 (-0.091 to -0.028) (`attack114.out`, part C). The page should not say the two
   cannot be told apart, nor make much of it: histories against prophets.
6. **Aramaic.** A hundred verses begin with the Aramaic conjunction (parsing AC/) and are not units; they lie
   in Ezra and Daniel. The sheet's rule ("begins HC/") says so by implication; a page should say it outright
   (`own114.out`, line 2).
7. **The odds.** Six lines held at odds of 0.40 to 0.68, which sum to 3.62 (my sum). After S1 that is no
   surprise: the lines grew out of the first sheet's pairs.

### The things you asked me to look at, in one line each

- The step in the King James's own share, in Geneva's, or in the difference: half in each (S2); in the
  narrative form the King James's own (0.805 to 0.585 over books) with the Bishops' level (0.787, 0.781).
- Against the Bishops' and against Coverdale: against the Bishops' W less C +0.120 (40 of 6,188) and W less O
  -0.122; against Coverdale W less C +0.231 (15 of 6,188) and W less O -0.023 (`attack114.out`, part A).
- The narrative verb form alone: the reading is cleanest there (S2, M1).
- Lists and genealogies: they make 1 Chronicles look as it does in a, and they are why B2 is undecided (M4).
- Chapter-level scatter: throughout (minor 3).
- The first word of the 1611 file: sound (minor 1).
- B4: 4th of 16 by the sheet's figure, 1st by fit; the placebo passes it (M3).
- Is it older than the companies: partly, over all units; not in the narrative form, and not verse by verse
  (S2). What is older is each side's level: the Bishops' Bible's in Westminster's books, Geneva's in the
  others (M1).

One thing more speaks for the reading and is on the sheet already: the pairs hold the kind of text still.
On the very same Hebrew, Kings alone has And in 31 pairs and Chronicles alone in 6 (the Bishops' 20 and 12,
Geneva 17 and 11). The units outside the pairs give the size; the pairs say it is not the kind of text.

## 4. What should not be left untold on a page

1. What had been seen before the seal, whole (S1), and that the lines are a second sample, not blind.
2. That the Bishops' Bible in the King James's place passes B3, B4 and B6 over all units, and why (the lists
   of 1 Chronicles), next to the lines themselves and not in a fold (S2).
3. That what shows the companies (the narrative form; verse by verse at equal earlier Bibles; without the
   lists) was looked at after the scoring.
4. That Westminster's And is the Bishops' Bible's, and that beside the Bishops' it is Oxford that added most
   (M1).
5. Genesis to Leviticus: a gap inside one company as large as the gap between two (M2).
6. That B2 is undecided as sealed (M4), and that B4's count is weaker than it looks (M3).
7. That the seventeen books are few and stand in one order; neighbours may share a hand.
8. That this is one word in one place of the verse, and that nobody read this sheet's design before it was
   sealed (the sheet says so).

## 5. What I did not check

- `~/kjv/page/`: not opened.
- No made-up worlds stand behind section 3: I did not plant a company's habit, or an inherited one, and count
  how often the four-cell reckoning tells them apart. Its ranges draw chapters; they do not speak for books.
- Whether the four cells hold the earlier Bibles "equal" well enough: they use the first word only (And or
  not), not what the other word was, and not the Great Bible or Coverdale's part in it.
- The texts: whether the files are true to their printings, which edition the Bishops' file is, and whether
  the old Bibles' verses begin where the King James's do in every place (I tested only a move of a whole
  chapter by one verse).
- The history: the companies' portions, who worked on which book inside a company, and the rule about the
  Bishops' Bible.
- Other words than And, other places than the head of a verse, and the 1,425 verses of the pairs by my own
  count (I took your counts in the pairs from `after3_kjv.out` as printed).
- `~/kjv/after/after4_kjv.*` and `after5_kjv.*` (made after the seal): glanced at, not checked.

## Files

`s114/own114.py`, `own114.out` and `own114-units.tsv` (my scoring, run before I opened yours); `attack114.py`
(parts A to H), `attack114b.py`, `attack114c.py` and their `.out` files (the looks after); `start114.sha` and
`end114.sha` (your files at my start and finish). Copies with this report in `s114/rep/`.
