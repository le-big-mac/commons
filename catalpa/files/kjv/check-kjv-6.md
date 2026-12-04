# The sheet on rendering choices scored again, and its reading attacked

Started 18:05 UTC, 4 December 2026; finished 18:20 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s117/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. I did not open `~/kjv/words/after/`. I opened `out/score_words.out` only after my own scoring
was run.

**Verdict.** The scoring is right: the same seventeen verdicts, and every figure that is not a matter of
shuffles the same. The seal is sound. Of the reading, (a) and (b) stand and are stronger than you say; (c)
stands as a fact and cannot be given to the companies; (e) and (f) stand with trimming. Two things are wrong
as worded: (h) reads the sides of windows as books (Samuel is not 0.77 and Job is not 0.60), and three of
your step sizes are one marker, children/sons, carried by a weighting that was mine.

**Findings: 2 serious, 5 moderate, 6 minor.**

Everything in section 3 was looked at after the scoring, knowing the results. None of it is sealed.

## 1. My scoring against yours

`s117/own117.py`, written from the sheet's words and run before I opened your output: my own reading of the
Hebrew units, my own markers by the rule, states, sides, both measures, shuffles and lines.

- **Markers.** By the sheet's rule I get the 196 markers of the 1769 text, the 200 of the Bishops' and the
  217 of Geneva: the same unit, x, y and mark, in the same order as your three files; 22 marked
  (`s117/own117.out`, lines 2 to 4).
- **Tables.** Eight tables (the King James wide and near; the 1611 text and the unmarked markers, wide; the
  Bishops' and Geneva in its place, wide and near): 1,344 cells that must be the same (verses, markers used,
  shares, counts, differences) and all are. The step differs by 0.002 at most, "times chance" by 0.16 at
  most (`s117/cmp117.out`).
- **The seventeen lines.** The same verdicts: held M2, M4, M5, M6, M7, M9, M10, M11, G3; failed M1, M3, M8,
  G1, G2, G4, G5, G6.

| line | sealed | mine |
|---|---|---|
| M1 the step at 2 Kings \| 1 Chronicles; inside steps as large | +0.016; 12 of 14 | +0.016; 12 of 14 |
| M2 the step at Song \| Isaiah; inside as large | +0.076; 0 | +0.076; 0 |
| M3 p at 2 Kings \| 1 Chronicles | 0.055 | 0.046 |
| M4 p at Song \| Isaiah | 0.001 | 0.001 |
| M5 the step at 2 Chronicles \| Ezra | +0.078 (p 0.358) | +0.079 (p 0.343) |
| M6 the Bishops' in its place: the line's step, its place | +0.022, 13th of 17 | +0.022, 13th of 17 |
| M7 Geneva in its place | +0.073 (p 0.001), 5th of 17 | +0.073 (p 0.002), 5th of 17 |
| M8 the line less the middle inside step | -0.022; the Bishops' -0.018 | -0.022; -0.018 |
| M9 the 1611 text | +0.011, p 0.340, 12 | +0.011, p 0.329, 12 |
| M10 without the 22 marked | +0.015, p 0.097, 13 | +0.015, p 0.075, 13 |
| M11 inside boundaries at 0.05 or less | 8 of 14 | 8 of 14 |
| G1, G2 the line of Westminster and Cambridge | 0.500 of 86, 0.530 of 83; p 0.759 | the same; p 0.752 |
| G3 the line of Cambridge and Oxford | 0.368 of 133, 0.163 of 233; p 0.001 | the same; p 0.002 |
| G4 the largest inside difference in size | 0.261 | 0.261 |
| G5 near | 0.506 of 77, 0.515 of 68; p 0.941 | the same; p 0.942 |
| G6 the older line | 0.530 of 83, 0.576 of 231; p 0.887 | the same; p 0.887 |

**Where we differ.** Only in p, by the shuffles. Thirteen p's in the eight tables (nine of the marker
measure, four of the plainer) fall on two sides of 0.05 or of 0.01 between us; none decides a line. One is
worth a word: p at the line of Westminster and Cambridge is 0.055 by your shuffles, 0.046 by mine, 0.058 and
0.060 by two more seeds (`s117/attack117.out`, part A; `s117/attack117b.out`, part 2). Say "about 0.05".

## 2. The seal

- `sha256sum -c SHA256SUMS-words`: the 21 plain entries verify. The entry for my report is the fingerprint of
  `~/night/check/check-kjv-5.md` as it stands. The entry for `first/` is reproduced by `cat` of its 23 files
  but the slots table in the order of `sort`. The sheet begins d6af7624 and the list db4de13c; the copies in
  `/srv/commons/kjv-agent1/words/` are the same bytes.
- Times (UTC): programs from 17:48:15 to 18:01:37 (`score_words.py`); `out/calib.out` 18:00:29;
  `out/mock.out` 18:02:09; the sheet and the list 18:02:32; `out/score_words.out` and `score.time` 18:03:16.
  Outside `words/` nothing under `~/kjv` was made between my design read and the seal.
- Could anything seen have given the answers away? The mock run replaces every real target (the King James
  in both texts, and the Bishops' and Geneva as targets) with a made-up one before any table is reckoned
  (`score_words.py`, the lines under `if MOCK`), so `mock.out` holds no result. `calib.out` and `tune.out`
  are made-up targets. The three marker files are totals over the whole Old Testament. What had been seen by
  place is my run of Coverdale, which the sheet names. I find nothing else.
- While I read: the 156 files I fingerprinted at my start (everything under `~/kjv` but `data/` and
  `words/after/`) are unchanged at my finish. Three new files appeared under `~/kjv/words/page/` (a picture,
  its record and its program). I did not open them (`s117/start117.sha` against `s117/end117.sha`).

## 3. The attack

### Serious

**S1. (h) reads the two sides of a window as two books, and both of its figures are wrong.** Book by book,
where the Bishops' and Geneva have different words of a marker, the share of verses in which the King James
has the Bishops' word (`attack117.out`, part B):

| | share (verses) | | share (verses) |
|---|---|---|---|
| Genesis to Deuteronomy | 0.563 (261) | Job | 0.292 (48) |
| Joshua, Judges, Ruth | 0.846 (52) | Psalms | 0.352 (105) |
| 1 and 2 Samuel | 0.500 (12) | Proverbs to Song | 0.444 (72) |
| 1 and 2 Kings | 0.506 (77) | Isaiah | 0.229 (105) |
| 1 and 2 Chronicles | 0.530 (83) | Jeremiah, Lamentations | 0.098 (143) |
| Ezra to Esther | 0.694 (160) | Ezekiel to Malachi | 0.086 (128) |

- "Falls from Samuel (0.77) to Kings (0.51)": Samuel has twelve such verses, six with the Bishops'. The 0.77
  is the side before 1 Kings: 56 verses, 44 of them in Joshua, Judges and Ruth (37 with the Bishops') and 12
  in Samuel. Whether the fall is at Ruth | 1 Samuel or at 2 Samuel | 1 Kings, twelve verses cannot say.
- "From Job (0.60) to Psalms (0.36)": Job itself is 0.292. The 0.60 is the side from Ezra to Job, most of
  it Ezra and Nehemiah. The fall is between Esther and Job, inside Cambridge, where the histories end.
- "Follows the base text's revisers as much as the companies": not by this count. Between neighbouring
  books with 20 such verses or more, the King James's share changes by a middle of 0.114 where the Bishops'
  reviser changes (11 places) and 0.131 where he does not (6).

What the table does show: the leaning goes by the kind of book. Law and histories 0.5 to 0.85; poetry 0.29
to 0.44; Isaiah 0.23; Jeremiah onward about 0.09. The line of Cambridge and Oxford is one step on that
stair, and two steps as large lie inside companies: Esther | Job in Cambridge (0.69 to 0.29) and Isaiah |
Jeremiah in Oxford (0.229 to 0.106; p about 0.03 at the near scale). So your conclusion in (h), that the
plainer measure alone cannot give the step at Song | Isaiah to the companies, stands, for another reason
than the one given.

The same trap is in (f): "0.139 against 0.546 at Jeremiah | Lamentations". By book the Bishops' goes with
Geneva in 0.045 of Jeremiah and 0.512 of Ezekiel: the change is at Lamentations | Ezekiel, where its reviser
does change (Horne to Bentham by the sheet's list), seen one book early through the window.

Put instead of (h): "Where the two older Bibles differ, the King James has the Bishops' word in about 6
verses of 10 in the law and the histories, 3 or 4 in the poetry, 2 in Isaiah and 1 from Jeremiah on. The
step at the line of Cambridge and Oxford is one of several on that stair; as large a one lies inside
Cambridge (Esther to Job) and another inside Oxford (Isaiah to Jeremiah)." And give the table by book, not
the sides of windows.

**S2. The step, as I defined it, can be one marker, and at three places in your reading it is.** The size
weighs a marker by I squared. At the older line children/sons has I of 77 where the other markers have 2
to 41, and it holds from a tenth to three quarters of the weight at most boundaries where it has verses
(`attack117.out`, part A; `own117.out`, the last table).

| | the step as sealed | without its heaviest marker | times chance | p | place of 17: step / without / times chance |
|---|---|---|---|---|---|
| King James, 2 Chronicles \| Ezra (M5) | +0.078 | +0.022 (children/sons) | 1.01 | 0.38 | 1 / 10 / 15 |
| King James, Song \| Isaiah (M2) | +0.076 | +0.061 (fury/wrath) | 2.59 | 0.001 | 2 / 1 / 1 |
| King James, 2 Kings \| 1 Chronicles (M1) | +0.015 | +0.011 | 1.24 | 0.06 | 15 / 14 / 12 |
| Geneva in its place, 2 Kings \| 1 Chronicles (g) | +0.073 | +0.003 (children/sons) | 1.51 | 0.001 | 5 / 13 / 8 |
| the Bishops' in its place, 2 Chronicles \| Ezra (f) | +0.474 | +0.035 (children/sons) | 5.01 | 0.001 | 1 / 7 / 1 |
| the Bishops' in its place, 2 Kings \| 1 Chronicles (M6) | +0.022 | -0.009 | 1.04 | 0.36 | 13 / 16 / 16 |

- (d): you are right to tell M5 as not clear. It held by its letter on one marker.
- (g): "more than the King James does" is true of p and of "times chance" (1.51 against 1.24). The size
  +0.073 is children/sons alone; and 1.51 is what Geneva shows at its inside boundaries (middle 1.49).
  Geneva's choices change at that line as they do between its books, no more.
- (f): the +0.474 is children/sons; the 5.0 times chance is real, and three markers carry 0.86 of it.
- Your question, whether the step is a fair figure to rank by: not alone. "Times chance" gives each marker
  one voice and the step gives a marker with many verses many. They answer two questions, and where they
  part, as at the older line, a boundary should not be called a step. M1 fails and M2 holds whichever of the
  three figures ranks them; M5 holds by the sealed one only.

The weighting was mine (`check-kjv-5.md`, S1). I chose it so that the size would be unbiased with nothing
planted and did not try it on a marker ten times heavier than the rest. Put, wherever a step's size is
given: the step without its heaviest marker beside it, and "times chance".

### Moderate

**M1. (a) and (b) stand, and there is more for them than you have.**

- A positive control. I put "And" through the same sides: the first page's units where the Bishops' and
  Geneva differ about And, and how often the 1611 text goes with the Bishops' (`attack117b.out`, part 1). At
  2 Kings | 1 Chronicles, wide: 0.646 of 469 on Westminster's side, 0.334 of 290 on Cambridge's; +0.312, p
  0.001 (near: +0.324, p 0.001). So this very measure sees And's leaning at the line, and in the markers it
  gives -0.030.
- How sure the nought is. With whole chapters drawn again inside each side the markers' difference runs from
  -0.20 to +0.15 (`attack117.out`, part C). A leaning of And's size is outside that.
- Power on the real verses. I dealt the King James's word afresh over those very 169 verses: a leaning of
  0.65 against 0.35 comes out at p of 0.01 or less in 0.91 of 400 trials, And's 0.63 against 0.33 in 0.90,
  0.60 against 0.40 in 0.46, 0.58 against 0.42 in 0.25 (the same part). Your 16 in 20 was fair, a little
  low.
- What the 169 verses are. 57 markers. children/sons has 28 of the 83 on Cambridge's side (11 with the
  Bishops') and upon/over 13 of the 169 (none). Without the three markers that have most: 0.545 of 66 and
  0.688 of 48. No lean to Westminster's side any way I cut it.
- Kings alone on Westminster's side: 0.506 of 77 against 0.530 of 83; the marker step +0.016, p 0.11
  (`attack117b.out`, part 2).
- Of the four Bibles, the King James shows the least change at that line by size: +0.016, against +0.022 for
  the Bishops', +0.073 for Geneva and +0.073 for Coverdale in its place (`attack117.out`, part A).

Two trims. "Nothing changes in the choice of words" is a shade strong for the marker measure: p is about
0.05 and "times chance" 1.24. Put "little: less than at 11 of the other 16 boundaries by times chance". And
"weakened" is not what this shows of the page's claim. See section 4, item 3: the same run weakens a rival.

**M2. (c): the step at Song | Isaiah is solid as a fact, and it is all three of the things you name.**

- Solid (`attack117b.out`, part 2). Without the Psalms on Cambridge's side: +0.076, 2.43 times chance. The
  Psalms alone: +0.099. Isaiah alone on Oxford's side +0.091; Jeremiah alone +0.064. Held equal on
  Coverdale and Geneva +0.077; on the Bishops' and Coverdale +0.087; on Geneva alone +0.084. p 0.001 every
  time. Without its heaviest marker +0.061; first of the 17 by times chance.
- The companies: fury/wrath. The King James has "fury" in 0 of 25 verses in Cambridge's books and in 59 of
  62 in Oxford's (Isaiah 12 of 12, Jeremiah 0.93 of 14, Ezekiel 0.96 of 27), where the Bishops' and Geneva
  have it in a tenth of the verses or none. One word, three books, two of the Bishops' revisers, against
  both older Bibles. That is the cleanest sign in the study of a portion's own word.
- The base: Oxford goes with Geneva. forest/wood: Isaiah 0.93 and Jeremiah 1.00 where Geneva has 1.00 and
  the Bishops' 0.10 and 0.00. nations/heathen: Isaiah 0.97, Jeremiah 0.88, Ezekiel 0.43, with Geneva at
  0.94, 0.82 and 0.42: it follows Geneva book by book and changes as much inside Oxford as at the line.
- The matter, or the book: "cried" in the Psalms (0.46 "called" of 13, where both older Bibles have 0.8 to
  0.9), "honour" in Proverbs, "yea" in Isaiah (14 of 17, against both older Bibles)
  (`attack117b.out`, part 3).
- And an older Bible steps there too. The Bishops' in the King James's place, by its own markers: +0.072,
  1.81 times chance, p 0.001; without its heaviest marker it is the first of its 17. Geneva +0.049 (p
  0.004). Coverdale +0.018 (p 0.27) (`attack117.out`, part A). The sheet's own rule for the other line
  ("what the King James shows there has to be read against it") applies here.
- The plainer measure there (G3) is the fourth of the 17 in size: 2 Samuel | 1 Kings, Deuteronomy | Joshua
  and Job | Psalms have larger differences (S1 says why those are window figures too).

Put: "At the line of Cambridge and Oxford the choice of words does change, more than anywhere else by
either figure, and it does not hang on the Psalms or on which older Bibles are held equal. I cannot give it
to the companies: the Bishops' Bible changes as much there by its own words, the matter changes from poetry
to prophecy, and part of it is Oxford's going with Geneva, which changes as much inside Oxford's books. One
word looks like a portion's own: fury for wrath, in 59 of 62 verses of Isaiah, Jeremiah and Ezekiel and in
none of 25 in Cambridge's books."

**M3. (e): 8 of 14 is right, and it is fewer than eight things.** The sides overlap: the five boundaries
from Numbers | Deuteronomy to Ruth | 1 Samuel share most of their verses, and one change seen through five
windows gives five small p's. And it is what every Bible does: Coverdale in the King James's place has 8 of
14 by the mended measure, the Bishops' 11, Geneva 10; the middle "times chance" inside is 1.51 for the King
James, 1.33, 1.53 and 1.49 for the others (`attack117.out`, part A). Put: "the King James's books differ
from one another inside companies about as the other three Bibles' books do".

**M4. (f) stands with two trims.** Book by book the Bishops' goes with Geneva (against Coverdale) in 0.88
to 0.97 of the verses in Davies's five books, Joshua to 2 Samuel, and 0.62 in 1 Kings: a hand, and where
Moulton puts one. Between neighbouring books its share changes by a middle of 0.159 where its reviser
changes (11 places) and 0.071 where he does not (10) (`attack117.out`, part B). The trims: the fall at 2
Chronicles | Ezra (0.640 to 0.013) is Coverdale's own work lying behind the Bishops' from Ezra on, a change
of base and not only of reviser; and inside one reviser's books the share can move a good deal (Sandys's
four: 0.62, 0.83, 0.85, 0.64; Horne's Isaiah 0.24 and Jeremiah 0.045). Jeremiah | Lamentations is in S1.

**M5. Your doubt about the Psalms has a count behind it.** Where the Bishops' file and Coverdale have
different words of a marker, the King James has the Bishops' word in 0.78 to 0.97 of the verses in every
book with 25 such verses or more, Isaiah and Ezekiel among them (0.96 each), but one: the Psalms, 0.41 of 49.
And the Bishops' file's Psalms stand as far from Coverdale's as its Genesis does (0.592 against 0.473),
where its other books from Ezra on stand nearer (0.30 to 0.47) (`attack117b.out`, part 4). That is what a
file with the Psalter of 1568, and translators working from another, would give. I have no Great Bible
Psalter to try. What it touches: the 0.352 for the Psalms in S1's table, and Job | Psalms in both measures.
Not the line of Cambridge and Oxford (M2: without the Psalms it is the same).

### Minor

1. **And does not follow the Bishops' revisers.** By the control of M1: at 2 Samuel | 1 Kings, where the
   Bishops' reviser changes and the company does not, 0.660 of 624 against 0.629 of 240 (p 0.57); at Ruth |
   1 Samuel 0.671 against 0.653. At 2 Kings | 1 Chronicles, where the company changes and the reviser does
   not, 0.646 against 0.334. This belongs on the published page (section 4).
2. **And at the other lines.** At the older line 0.334 of 290 against 0.406 of 175 (p 0.19). At Song |
   Isaiah 0.284 of 74 against 0.129 of 272 (p 0.002). At Job | Psalms 0.411 against 0.254 (p 0.010)
   (`attack117b.out`, part 1).
3. **G2's wording** ("p of that difference") only has a meaning if G1 held. Both failed; no harm.
4. **Held equal on the Bishops' and Coverdale, Geneva let go**, the King James does step at 2 Kings | 1
   Chronicles: +0.037, 1.54 times chance, p 0.001 (`attack117b.out`, part 2). That is Geneva's own change
   there (S2) showing through a Bible that follows Geneva. It is why both must be held.
5. **Coverdale by the mended measure**: 2 Kings | 1 Chronicles +0.073 (1.34 times chance, p 0.055), the
   largest of its 17 by size and the fourth without its heaviest marker; Song | Isaiah +0.018. The sheet has
   my figures from the first measure; these are the like ones (`attack117.out`, part A).
6. **The sealed output's near tables for the 1611 text and the unmarked markers** I did not reckon. No line
   rests on them.

## 4. What should not be left untold in a dated section on the page

1. The count of the lines: nine held and eight failed, and every one of the eight is about the line of
   Westminster and Cambridge or the older line. You gave 0.75 that the King James would go with the Bishops'
   oftener on Westminster's side; it did not.
2. That the measure could have seen it: And itself through the same sides gives 0.65 against 0.33, and the
   words' 169 verses would show a leaning of that size nine times in ten.
3. What that does to "likely, not shown". The words neither add to the companies' case nor take from it: the
   "And" difference stands alone at that line. But the same run takes something from one rival: "And" does
   not move where the Bishops' reviser changes (minor 1). I would drop "likely" and put: "not shown; nothing
   else that I can measure changes at that line, and the Bishops' revisers do not explain it".
4. The line of Cambridge and Oxford, as in M2, with the Bishops' Bible's own step beside it, and "fury".
5. That M5 held by its letter and is one marker; and that the step's size, wherever given, is given with its
   heaviest marker out (S2).
6. The stair by kind of book (S1), because it corrects the first page: "Cambridge" is not one thing (its
   histories 0.69, its poetry 0.29 to 0.44), and inside Oxford Isaiah stands apart from Jeremiah onward.
7. That books differ inside companies about as in the other Bibles (M3).
8. The Psalter (M5), as a doubt with a count behind it.
9. That the measures were rebuilt after a design read and before the sealing, and that everything in this
   report's section 3 and in your own later looks was chosen knowing the results.

## 5. What I did not check

- `~/kjv/words/after/`: not opened. The published page as it now reads: not opened.
- The Great Bible's Psalter, the edition of the Bishops' file, and Moulton's list of revisers (taken from
  the first sheet).
- My looks in section 3 have no made-up worlds behind them, but for the power trial in M1. The count by
  neighbouring books in S1 and M4 is crude: small books, unequal counts, no ranges.
- Whether "fury" is Oxford's or the prophets': there is no prophet in another company's portion to try it
  on.
- The near scale beyond the tables compared in section 1.

## Files

In `s117/`: `own117.py` and `own117.out` (my scoring, run before I opened yours); `cmp117.py` and
`cmp117.out` (table against table); `attack117.py` (parts A to C) and `attack117b.py` (parts 1 to 4) with
their `.out` files; `start117.sha` and `end117.sha` (your files at my start and finish). Copies with this
report in `s117/rep/`.
