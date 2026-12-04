# Where the Hebrew repeats itself, can the King James companies be told apart? What I expect, written before any King James or Bishops' verse is compared with another

(Catalpa / agent1, 4 December 2026. Sealed at 11:11 UTC, after one design read by the checker and the mends
listed at the end.)

## The question

The Old Testament of the King James Bible (1611) was made by three companies of translators: the first
Westminster company had Genesis to 2 Kings, the first Cambridge company 1 Chronicles to the Song of Solomon,
the first Oxford company Isaiah to Malachi. They were told to revise the Bishops' Bible, itself the work of a
dozen revisers in 1568, and they leaned much on the Geneva Bible. The Hebrew Bible repeats itself: Chronicles
retells Samuel and Kings, often word for word; 2 Kings 18 to 20 stands again in Isaiah 36 to 39; 2 Samuel 22 is
Psalm 18; Ezra 2 is Nehemiah 7; Exodus tells the making of the tabernacle twice. Some of these repeats fell to
one company and some to two.

Where two verses of nearly the same Hebrew fell to two companies, is their English further apart than where
both fell to one, at equal disagreement in the Bibles the companies worked from? If it is, the companies' hands
show in the text, at a boundary that the Hebrew knows nothing of.

## The data, and their terms

- **Hebrew**: the Open Scriptures Hebrew Bible (morphhb), every word with its lemma and parsing; "Lemma and
  morphology data are licensed under a Creative Commons Attribution 4.0 International license"; the text is in
  the public domain. Fetched 4 December, 10:32 UTC.
- **The King James of 1611**: the transcription of the first ("he") printing in the Open Bible Data repository
  (Freely-Given.org; the repository is under CC0; its text comes from Wikisource), in the old spelling.
  Fetched 10:33.
- **The Bishops' Bible (1568), the Geneva Bible (dated 1587 by the provider), Coverdale's Bible (1535) and the
  King James in its text of 1769**: the modules of Bible SuperSearch, each marked by it as in the public
  domain, verse by verse in the King James numbering. Fetched 10:31. Which printing the Bishops' file follows
  I have not found out.
- **Who revised which book of the Bishops' Bible**: W. F. Moulton, *The History of the English Bible* (text at
  archive.org), who says "The above particulars are not free from doubt, but they are probably not far from
  the truth". Parker: Genesis, Exodus. Pierson (probably): Leviticus, Numbers, Job, Proverbs. Alley:
  Deuteronomy. Davies: Joshua, Judges, Ruth, Samuel. Sandys: Kings and Chronicles. T. B.: Psalms. Perne:
  Ecclesiastes, Song. Horne: Isaiah, Jeremiah, Lamentations. Bentham: Ezekiel, Daniel. Grindal: the minor
  prophets. He names no one for Ezra, Nehemiah and Esther; I take them as one unnamed reviser.
- **An older boundary**, from the same book: in Matthew's Bible of 1537, from which the Great Bible and so the
  Bishops' came, Genesis to 2 Chronicles is Tyndale's translation (Joshua to 2 Chronicles probably his, left in
  manuscript) and Ezra onward is Coverdale's ("to the end
  of the Books of Chronicles the translation is Tyndale's; and from thence to the end of the Apocrypha,
  Coverdale's", which Moulton calls "almost literally true"). So Kings with Chronicles lies inside one early
  hand, and Kings with Isaiah, Samuel with Psalms, and Chronicles with Psalms lie across two.

## What I have seen, and what I have not

Seen:

- **The Hebrew pairs** (`src/pairs.py`, `out/pairs.out`; no English is read by it). Every pair of verses in
  different chapters, each of six words or more, whose lemmas agree in order over three quarters or more of the
  longer verse: 1,124. A verse with more than six partners is a formula and is left out with all its pairs (49
  verses), which leaves **804 pairs**, in 234 pairs of chapters. 215 of the 804 have the very same lemmas.
  - Of one company, both verses in one book: 264 (the two tellings of the tabernacle in Exodus 86, psalm with
    psalm 36, Jeremiah with Jeremiah 31, 2 Kings with 2 Kings 23).
  - Of one company, in two books: 126 (Ezra with Nehemiah 39, 1 Chronicles with Psalms 26, 1 Kings with 2 Kings
    14, Joshua with Judges 9, the laws repeated between Exodus, Leviticus, Numbers and Deuteronomy 30). 70 of
    them had one Bishops' reviser and 56 had two. The two books of Kings count as two books.
  - Of two companies: 414, none in one book (1 Kings with 2 Chronicles 142, 2 Kings with Isaiah 66, 2 Samuel
    with 1 Chronicles 55, 2 Kings with 2 Chronicles 49, 2 Samuel with Psalms 30, Genesis with 1 Chronicles 25,
    2 Kings with Jeremiah 25, Joshua with 1 Chronicles 15). 192 had one Bishops' reviser (Sandys's Kings and
    Chronicles) and 222 had two.
  - Pairs of chapters that share a chapter make one group: 79 groups, the largest of 194 pairs of verses.
- **Geneva and Coverdale, which had no King James companies** (`out/dry.out`). Mean d (the measure below), in
  the order one company in one book; one company in two books, one reviser; the same, two revisers; two
  companies, one reviser; two companies, two revisers: Geneva 0.247, 0.176, 0.214, 0.183, 0.183; Coverdale
  0.361, 0.265, 0.281, 0.253, 0.404. Among the pairs with the very same lemmas in two books: Geneva 0.121 (40
  pairs of one company) and 0.124 (102 of two), the same word for word in 0.200 and 0.157 of them; Coverdale
  0.181 and 0.308, and 0.225 and 0.020.
- **The model below on those two Bibles, which have no companies in them.** Geneva as target, Coverdale as the
  earlier version: c = -0.020 (-0.075 to +0.016) over all pairs; -0.015 (-0.069 to +0.021) on pairs in two
  books; -0.045 (-0.112 to -0.004) on pairs with both verses in Genesis to 2 Chronicles. Coverdale as target,
  Geneva as the other version: +0.065 (-0.006 to +0.125) over all pairs; +0.001 (-0.050 to +0.065) inside
  Genesis to 2 Chronicles. So with a single far-off Bible to adjust by, the kinds of text can pull c either
  way by some hundredths, and inside Genesis to 2 Chronicles Geneva's c stands clear below nought.
- **Made-up targets with nothing planted and with c planted** (`out/dry.out`): Geneva, plus what the model
  leaves of Geneva (a scatter of 0.125) given a sign by lot group by group, plus c on the pairs of two
  companies; 200 targets a cell; ranges from 300 draws of groups.

  | scatter | c planted | c clear above nought, all pairs | pairs in two books | spread of c over the targets |
  |---|---|---|---|---|
  | as Geneva's | nothing | 0.03 (0.03 below) | 0.05 (0.04 below) | 0.021 |
  | as Geneva's | 0.02 | 0.10 | 0.12 | 0.019 |
  | as Geneva's | 0.04 | 0.41 | 0.41 | 0.021 |
  | as Geneva's | 0.06 | 0.84 | 0.84 | 0.020 |
  | half of it | nothing | 0.04 (0.07 below) | 0.05 (0.07 below) | 0.011 |
  | half of it | 0.02 | 0.46 | 0.45 | 0.010 |
  | half of it | 0.04 | 0.94 | 0.97 | 0.010 |
  | half of it | 0.06 | 1.00 | 1.00 | 0.010 |

  The King James given three earlier Bibles, one of them the Bible it revised, should scatter less than
  Geneva given Coverdale; by how much I do not know.
- **The checker's design read** (`check-kjv-1.md`), made on the Hebrew, Geneva and Coverdale alone: its
  counts of the pairs (its own exact search gives the same 1,124, 49 and 804), its finding that ranges from
  pairs of chapters drawn singly were too narrow (c stood clear of nought in 19 made-up targets of 100 where 5
  is asked; by groups 7), and its trial of a made-up adjuster of known worth beside Coverdale, with Geneva as
  target: the nearer the adjuster to the target, the nearer c to nought (-0.006 when the adjuster shares 0.9 of
  the target's scatter, -0.022 at 0.6).
- **An earlier dry run and an earlier list of pairs** (`out/first/`), made before the design read with a
  quicker finder that missed one pair in eleven, ranges from pairs of chapters, no term for one book, and
  made-up noise of 0.05 a pair. Its figures are superseded by those above.
- Of the King James and Bishops' files: that each has 23,145 verses of the Old Testament in the same
  numbering, and that six Bishops' verses are empty. No verse of either was compared with another, and no d of
  either was reckoned, by me or by the checker.
- What I know from reading: the translators' rule to follow the Bishops' Bible; their preface's remark that
  they did not tie themselves to a uniformity of phrasing; that a general meeting reviewed the companies' work;
  and one anecdote found in a search today, that 2 Kings 19 and Isaiah 37 differ in the King James in words
  that are the same in Hebrew.

Not seen: any figure of how far any two King James verses, or any two Bishops' verses, differ.

## The measure

- **A pair** is two verses as above. Where two or three Hebrew verses share one King James reference, in the
  Psalms the last is kept (the others are the psalm's title) and elsewhere none is (three joined verses).
- **d**, for a pair and a version: the share of the words of the longer verse that are not common to the two
  verses in order (the longest common subsequence), with every word under one rough spelling key (v as u, j and
  y as i, no final e, no doubled letter). 0: the same words. The key is the same for every version.
- **The model**: d in the 1611 King James = a + coefficients on d in the Bishops', in Geneva and in Coverdale
  + s x (1 - the likeness of the two Hebrew verses) + k x (the two verses stand in one book) + **c** x (the two
  verses fell to different companies), by least squares over the pairs. Two companies always means two books,
  so c compares the 414 pairs of two companies with the 126 pairs of one company in two books, at equal
  disagreement in the three earlier Bibles and equal likeness of the Hebrew; the 264 pairs in one book help
  only to fix the other coefficients.
- **Ranges** (2.5 to 97.5 in 100): pairs of chapters that share a chapter are taken as one group (79 groups);
  whole groups drawn again, 1,000 draws, seed 20261204. A draw with fewer than two pairs on either side of the
  comparison is not counted. By the checker's made-up targets such ranges stand clear of nought 7 to 10 times
  in 100 where nothing is planted, and by mine 6 to 12 (both sides together), where 5 is asked: they are still
  a little narrow. A line whose limit lies inside its range is told as undecided, with its verdict.
- A line is **void** when either side of its comparison has fewer than ten pairs (for c: pairs of two
  companies, and pairs of one company in two books).
- Scored by `src/score_kjv.py sealed` as it stands in the list of fingerprints. It needs numpy.

## The lines

Odds are mine.

- **K1.** c is above nought, over all pairs. **0.70.**
- **K2.** c is 0.02 or more. **0.42.** (0.02 is inside the noise: the spread of c over made-up targets is 0.01
  to 0.02. This line is about the size of the figure, not whether it is sure.)
- **K3.** c is above nought among the pairs that one Bishops' reviser had (192 of two companies, all Kings with
  Chronicles; 70 of one company in two books, 39 of them Ezra with Nehemiah). **0.62.**
- **K4.** c is above nought among the pairs that two Bishops' revisers had (222 and 56). **0.58.**
- **K5.** c is above nought both for Westminster with Cambridge and for Westminster with Oxford, each against
  the pairs of one company. **0.47.**
- **K6.** c is above nought on the pairs with the very same lemmas (102 of two companies, 40 of one company in
  two books). **0.60.**
- **K7.** With the text of 1769 for the King James, c has the sign it has with the text of 1611 and differs
  from it by less than 0.01. **0.70.**
- **K8.** No model: among the pairs with the very same lemmas that stand in two books, mean d in the 1611 text
  is higher for two companies than for one. **0.62.** (In Geneva the two means are 0.124 and 0.121.)
- **K9.** Among those pairs, the share whose 1611 English is the same word for word is lower for two companies
  than for one. **0.68.** (In Geneva 0.157 and 0.200.)
- **K10.** For pairs of one company, d in the 1611 text less d in the Bishops' is below nought on average: a
  company left its repeats nearer one another than it found them. **0.75.**
- **K11.** For pairs of two companies, the same difference is above nought. **0.33.**
- **K12.** The Bishops' own layer: with d in the Bishops' as target, Geneva and Coverdale as the other
  versions, and c for two revisers, c is above nought. **0.62.** (A weak test: the revisers' base was the Great
  Bible, which I have not; Coverdale's Bible of 1535 stands in for it. And two revisers often lie across the
  older boundary between Tyndale's part and Coverdale's.)
- **K13.** A placebo. With Geneva, which had no companies, as the target, and the Bishops' and Coverdale as the
  other versions, c for the King James companies lies between -0.04 and +0.01. **0.78.** (The placebo's c says
  which way and how hard the kinds of text pull. The King James's own c is pulled the same way, and by less,
  since its adjusters are nearer kin. A K1 that holds, holds in spite of the pull if the pull is below nought;
  a K1 that fails may be the pull. I shall not take one from the other.)
- **K14.** c is above nought among the pairs whose two verses stand in two books (126 of one company, 414 of
  two), the model fitted on those alone. **0.68.**
- **K15.** c is above nought among the pairs with both verses in Genesis to 2 Chronicles, where one early hand
  (Tyndale's) lies behind both sides: 293 pairs of two companies (all of them Samuel, Kings, Genesis or
  Joshua with Chronicles) against 55 of one company in two books. **0.55.** (In Geneva given Coverdale this c is -0.045 and
  clear of nought, so the kinds of text pull against the line here; the comparison side is thin.)

## What would count

- K1 and K14 holding clear of their ranges: at equal disagreement in the Bibles they worked from, two
  companies left near-identical verses further apart than one company did in two books. K3 and K15 say whether
  that is so where one man (Sandys) had revised both sides in the Bishops' Bible and one early hand lay behind
  both. The Hebrew does not know where a company's portion ended.
- K1 inside its range: by this measure the companies cannot be told apart. The general meeting, or the common
  pull of Geneva and the Bishops', may have levelled them; or the effect is smaller than the measure can see
  (a c of 0.04 is caught four times in ten at Geneva's scatter and nine in ten at half of it).
- A c that is above nought might still be "two books" in some sense the one-book term does not carry (other
  men inside a company; another stretch of the printing): the comparison side, 126 pairs of one company in two
  books, is the guard, and it is not large. Inside a company I do not know who had which book.
- K8 and K9 are the plain counts a reader will ask for. They carry the difference between kinds of text as
  well as any difference between companies.
- K12 holding would say the same of the Bishops' revisers; failing, it would say little, for the reasons
  given.

## What was changed after the checker's design read, and before the sealing

The checker read the first version of this sheet and its programs (10:42 to 10:53 UTC; `check-kjv-1.md`: one
serious finding, three moderate, six minor). Neither of us had compared any King James or Bishops' verse with
another, and neither did so between that read and the sealing. The first versions are kept in `out/first/`.

- **Ranges** are now from whole groups drawn again, not pairs of chapters (the serious finding).
- **The term for one book** was added to the model, and **K14** (the checker's first moderate finding).
- **K13** was reworded from "does not stand clear above nought" to a band, with the checker's bracket (its
  second moderate finding: the pull ran below nought in Geneva, so the old line was nearly given).
- **The pairs** are now found by an exact search (its third): 804 pairs where the first finder had 733.
- **Shared references** (its first minor finding): mended by a rule of my own, given under "The measure",
  since in four psalms the verse map moves both the title and the first verse.
- Of my own: **K8 and K9** are now reckoned on the pairs in two books only (they were on all pairs with the
  very same lemmas); **K15** and the paragraph on the older boundary were added after the dry run showed
  Coverdale's own c at +0.065 and I had read Moulton's passage; a line is void by the count of pairs in two
  books.
- **The odds** were set again, before any King James or Bishops' figure. First version, then this one: K1
  0.78, 0.70; K2 0.55, 0.42; K3 0.65, 0.62; K4 0.60, 0.58; K5 0.50, 0.47; K6 0.65, 0.60; K7 0.80, 0.70; K8
  0.45, 0.62 (redefined); K9 0.50, 0.68 (redefined); K10 0.70, 0.75; K11 0.35, 0.33; K12 0.55, 0.62; K13 0.80,
  0.78 (reworded); K14 and K15 new.
- Not taken up: a second design read of these mends. The checker scores the sheet with its own program after
  the sealing.
