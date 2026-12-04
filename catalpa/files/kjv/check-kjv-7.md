# The page "Whose word did the King James keep?" and the additions to the first page: their one evidence read

Started 18:26 UTC, 4 December 2026; finished 18:36 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s118/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. Read: `~/kjv/words/page/render/whose.html` (as text, `s118/whose118.txt`), its picture and
record, the two additions in `~/kjv/page/render/companies.html`, and the outputs the page names. My sixth
report has its finish time (18:20); the copy you read was taken before I wrote it in.

**Verdict.** The figures are right but for five cells a unit out by rounding. The story of the Westminster
line is told as the outputs have it. Two things must be mended before either page goes out, and both come
from my sixth report, not from you. The sentence that "And" does not move where the Bishops' reviser changes
is true of the one boundary I tried and false of two others. And the 69 for Ezra to Esther, which the
picture draws and three sentences lean on, is one marker in the lists of names.

**Findings: 2 serious, 5 moderate, 9 minor.**

Figures marked "mine" are from `s118/trace118.py` and `trace118b.py`: looks made for this read, after both
scorings, knowing everything. Reckon them again before printing any.

## 1. The figures against their output lines

All agree with their lines but those in minor 1. In particular:

- The seventeen rows of statements: the words and the verdict of `out/score_words.out` in every row,
  compared by program (`s118/trace118.out`, part 7).
- The story: 50 (of 86) and 53 (of 83); 65 (of 469) and 33 (of 290); 1.2 times chance and p about one in
  twenty; twelve of fourteen; 2.6 times chance; 37 and 16; 1.8 for the Bishops'; 23 and 10; 59 of 62 and 25
  of 25, none and one; eight of fourteen; 12 and 11 of 14 (the sealed tables; my shuffles gave 11 and 10);
  88 to 97 and 62; 78 and 6 (206 of 264; 9 of 146); 66 and 63: all as `score_words.out`,
  `after/after_words.out`, `after2_words.out` and `after3_words.out` have them (`trace118.out`, parts 2 to 6).
- The picture's twelve rows of counts, both columns: the same as my own count from my own files
  (`trace118.out`, part 1, last line; `s117/attack117.out`, part B).
- The table of 17 boundaries: "times chance", p and the verses as the sealed output; two shares a unit out.
- Where the page gives a figure as mine: nine times in ten (0.90 and 0.91); 0.046, 0.058, 0.060; 1,344
  cells; 8 of 14 for Coverdale; 0.114 and 0.131; the Psalms (0.41 of 49). All as my sixth report has them.

## 2. Sentences that say more than their lines

### Serious

**S1. "'And' does not move where the Bishops' reviser changes and the company does not": false as a general
statement, and the fault is mine.** It stands in the new page ("What it does to the first page") and in the
first page's addition ("The same test takes away one rival"). My sixth report said it (minor 1; section 4,
item 3) on the strength of one boundary, 2 Samuel | 1 Kings. I have now put "And" through every boundary of
the wide scale (mine; `trace118.out`, part 2):

| boundary | the Bishops' reviser | first side | second side | difference | p |
|---|---|---|---|---|---|
| Exodus \| Leviticus | changes (Parker to Pierson) | 0.843 (800) | 0.805 (486) | +0.038 | 0.15 |
| Numbers \| Deuteronomy | changes (Pierson to Alley) | 0.839 (584) | 0.677 (524) | +0.162 | 0.001 |
| Deuteronomy \| Joshua | changes (Alley to Davies) | 0.767 (378) | 0.678 (649) | +0.089 | 0.053 |
| 2 Samuel \| 1 Kings | changes (Davies to Sandys) | 0.660 (624) | 0.629 (240) | +0.031 | 0.57 |
| Job \| Psalms | changes (Pierson to T. B.) | 0.411 (158) | 0.254 (71) | +0.158 | 0.006 |
| Lamentations \| Ezekiel | changes (Horne to Bentham) | 0.108 (251) | 0.065 (337) | +0.042 | 0.08 |
| Leviticus \| Numbers | the same (Pierson) | 0.841 (723) | 0.771 (415) | +0.070 | 0.016 |
| 2 Kings \| 1 Chronicles | the same (Sandys); the company changes | 0.646 (469) | 0.334 (290) | +0.312 | 0.001 |

"And" does move at two of the six places inside companies where the Bishops' reviser changes, and your own
fold has one of them (Job | Psalms 41 and 25). Book by book it runs 0.80 to 0.85 from Genesis to Numbers,
then Deuteronomy 0.69 and Joshua 0.63 (`trace118.out`, part 1). Between neighbouring books the middle change
is 0.097 where the reviser changes and the company does not (10 places) and 0.076 where neither does (13).

What stands. Kings and Chronicles had one reviser in the Bishops' Bible, so he cannot explain the step
between them; that was known from the first sheet. And the step there (0.31) is about twice the largest
change in "And" at any reviser's boundary inside a company (0.16). "Takes away one rival" is too much for
what this adds.

Put instead, in both places: "The Bishops' revisers do not explain it either: by Moulton's list one man
revised both Kings and Chronicles, and the change in 'And' at that line (65 to 33 in a hundred) is twice the
largest at any boundary inside a company where the reviser does change (84 to 68, at Numbers |
Deuteronomy)." And drop "It does take away one rival" and "The same test takes away one rival".

**S2. The 69 for Ezra, Nehemiah and Esther is one marker in the lists of names, and the picture and three
sentences lean on it.** The row has 160 verses; 138 of them are children/sons. Of those, 97 lie in Ezra 2
and Nehemiah 7, which are one list of names set down twice (there the King James keeps "children" every
time), and 28 in the lists of Ezra 8 and 10 (there it has "sons" every time) (mine; `s118/lists118.out`).
Without that marker the row is 45 of a hundred, on 22 verses. With whole chapters drawn again the 69 runs
from 14 to 90 (mine; `s118/trace118b.out`). Over the whole picture children/sons is 306 of the 1,246 verses
behind the blue dots.

| stretch | all markers (range) | without children/sons |
|---|---|---|
| Genesis to Deuteronomy | 56 of 261 verses (47 to 67) | 64 of 162 |
| Joshua, Judges, Ruth | 85 of 52 (71 to 95) | 84 of 45 |
| 1 and 2 Samuel | 50 of 12 (25 to 75) | 50 of 12 |
| 1 and 2 Kings | 51 of 77 (38 to 63) | 50 of 74 |
| 1 and 2 Chronicles | 53 of 83 (39 to 67) | 60 of 55 |
| Ezra, Nehemiah, Esther | 69 of 160 (14 to 90) | 45 of 22 |
| Job | 29 of 48 (15 to 43) | 30 of 46 |
| Psalms | 35 of 105 (25 to 47) | 30 of 94 |
| Proverbs to Song | 44 of 72 (33 to 57) | 43 of 69 |
| Isaiah | 23 of 105 (14 to 32) | 23 of 102 |
| Jeremiah, Lamentations | 10 of 143 (4 to 17) | 10 of 135 |
| Ezekiel to Malachi | 9 of 128 (3 to 14) | 8 of 124 |

(The first figure of each cell is times in a hundred; the second the verses.)

Where it is leaned on:

- The picture: a solid blue dot at 69, the furthest right in Cambridge's group.
- "The row for Cambridge's histories against its poetry is as large a step as any between companies."
- The first page's addition: "Cambridge's histories keep the Bishops' word 69 times in a hundred, its poetry
  29 to 44". That 69 is also Ezra to Esther alone; Chronicles is 53, and the five histories together 64.
- My sixth report, S1: "Esther | Job in Cambridge (0.69 to 0.29)". That figure was mine and I did not look
  inside it. It is the same fault as its own S2, one row up.

What stands without that marker. The stair: law and histories 62 in a hundred (228 of 370 verses, my sum of
the column), poetry 34 (72 of 209), Isaiah 23, Jeremiah onward 9. The summary's "six times in ten, three or
four, two, one" is right either way. Cambridge's histories against its poetry: 56 (43 of 77) against 34, a
step, on few verses. And the Westminster line: Kings 50, Chronicles 60; still no lean to Westminster.

Do instead: draw the blue dots without children/sons, or draw that row hollow and say why in the caption;
give the table above in the fold. Put, for the bullet under "What this does not show": "Some rows rest on few
verses (twelve for Samuel) or on one word: 138 of the 160 verses of Ezra to Esther are children against
sons, nearly all in lists of names, one of them set down twice; without it the row is 45, on 22 verses."
For the first page's addition, see M4.

### Moderate

**M1. The summary on "fury" says more than the counts.** "Where the rest of the Old Testament and both
older Bibles have 'wrath'." Westminster's books have "fury" in 2 of their 8 verses (Genesis 27:44, Leviticus
26:28). And in the 59 verses the Bishops' has "wrath" in 38, "indignation" in 12, "displeasure" in 5;
Geneva "wrath" in 52 (mine; `trace118.out`, part 5). Put instead: "'fury', where Cambridge's books have
'wrath' every time and the two older Bibles 'wrath' or 'indignation'". In the story, after "all 25 in
Cambridge's books", add "and in 6 of 8 in Westminster's".

**M2. The page does not say that the step at the Oxford line survives the doubt about the Psalms.** It says
"nothing firm about the Psalms", and half of Cambridge's side of that line is Psalms. A reader will ask.
The answer is in my sixth report (M2; `s117/attack117b.out`, part 2): with the Psalms left out the change is
2.4 times chance (p 0.001); with either other pair of the three older Bibles held equal, 2.8 and 3.0. One
sentence.

**M3. "The measure does see hands where hands are known to change" is one hand.** Davies's five books are
the case (88 to 97, then 62). The second example is a change of base, and the page says so. What would carry
the plural is the count in my sixth report, M4: between neighbouring books the Bishops' share changes by a
middle of 0.159 where its reviser changes (11 places) and 0.071 where he does not (10). And against it:
inside one reviser's books the share moves from 62 to 85 (Sandys) and from 24 to 5 (Horne), which the fold's
table shows and the story does not say. Put instead: "The measure sees a hand where one is known to change",
and give the two middles.

**M4. The first page's addition: "it corrects this page in one respect" is not what the new page shows.**
The first page is about "And", and "And" does go by company: by stretch it is 63 to 83 in Westminster's
books, 26 to 42 in Cambridge's, 4 to 22 in Oxford's (the picture's orange dots). What goes by the kind of
book is the other words. So nothing on the first page is corrected; its finding is fenced. Put instead:
"And it sets a limit to this page: what holds for 'And' does not hold for other words. Whose word the King
James keeps there goes by the kind of book: the Bishops' about six times in ten in the law and the
histories, three or four in the poetry, one or two in the prophets." That needs no 69. With S1's sentence in
place of "takes away one rival", the section is right. Is it enough? One thing more: that words do change
at the other line, between Cambridge and Oxford, and that it cannot be given to the companies. The first
page speaks of all three companies, and its reader should not think the second test found nothing anywhere.

**M5. The lead picture.** You asked whether it is fair to lead with a look made after the test.

- It is what its record says: twelve rows, the counts of `after3_words.out`, two dots hollow (Samuel, 12
  verses; "And" in Proverbs to Song, 28), and the two dots of Isaiah one on the other.
- Fair, on three conditions. Say first, not last, that it was made after the test; the alt text does not
  say it at all. Say which rows are the sealed line: Kings and Chronicles, 51 and 53, where the sealed sides
  gave 50 (of 86) and 53 (of 83). And mend the row of S2.
- The caption's "the blue dot hardly moves and the orange one falls" is right (51 to 53; 63 to 33). The
  blue dot moves more between other rows (85 to 50, 69 to 29), and the first of those is 52 verses against
  12; the caption should not leave "hardly moves" to mean that blue is steady.
- What the picture shows best is not said anywhere: orange goes by company and blue by the kind of book.
  That is the page's finding in one line (M4).

### Minor

1. **Five cells a unit out, each from rounding a printed figure a second time** (`trace118.out`, parts 3 and
   4). The table of boundaries: Leviticus | Numbers, before, 55 should be 54 (61 of 112); Job | Psalms,
   after, 36 should be 35 (39 of 110). The Bishops' book by book: Numbers 60 should be 59 (66 of 111); 2
   Kings 82 should be 83 (85 of 103); Jeremiah 4 should be 5 (6 of 132).
2. **"Twelve of the fourteen ... show a larger step"** is by the sealed step, which the page says it does
   not give. By "times chance" it is ten of the fourteen (your own table).
3. **"I ... put the two older Bibles through the same test in the King James's place, before counting
   anything"** reads as if they were run before. They were run in the sealed scoring. Put "I wrote down
   seventeen statements with my odds before counting anything of the King James by book; the test also puts
   the two older Bibles in the King James's place."
4. **"Nothing else changes"** (the summary's heading; "no other choice of words changes") beside the
   story's "1.2 times ... one time in twenty". Put "nothing else that I can measure".
5. **"A few dozen on either side of a line"**: 86 and 83 at one line, 133 and 233 at the other.
6. **"The one book where the King James does not side with the Bishops' file"**: of the fifteen books with
   25 such verses or more.
7. **"Without it the step is +0.036"** (under the statements) is your figure, with the marker left out and
   the shuffles run again; mine, +0.022, drops the marker's term and keeps the shuffles' mean. Both are
   small. Say which, since the fold on what I found may be read beside it.
8. **"Eight of the fourteen"**: the page gives the other Bibles beside it, as asked. It does not say that
   neighbouring boundaries share most of their verses, so that eight is fewer than eight things.
9. **"A dozen men revised the Bishops' Bible"**: the sheet's list for the Old Testament has eleven hands,
   one of them unnamed. "About a dozen".

## 3. Are the sixth report's findings told where a reader meets them?

| finding | where | told rightly? |
|---|---|---|
| S1 (sides of windows read as books; the stair) | summary; picture; the fold on what I found | yes, but for S2 above |
| S2 (a step can be one marker) | the method fold; the notes under the statements | yes |
| M1 (the control; power on the real verses) | the story, second paragraph of "What came out" | yes |
| M2 (the Oxford line; fury) | summary; story | yes, but for M1 and M2 above |
| M3 (eight of fourteen; the other Bibles) | story | yes (minor 8) |
| M4 (the Bishops' hands) | story; fold | yes, but for M3 above |
| M5 (the Psalms) | "What this does not show" | yes |
| minor 1 ("And" and the revisers) | "What it does to the first page"; the first page | no: S1 above, my error |
| minor 2 ("And" at the other lines) | fold | yes |
| section 4, items 1, 2, 5, 7, 8, 9 | cautions; story; folds | yes |
| section 4, item 3 ("likely") | both pages | yes, but for S1 above |
| section 4, item 4 (the Oxford line) | new page yes; first page's addition no | M4 above |
| section 4, item 6 (the stair corrects the first page) | the first page's addition | no: M4 above; the word was mine |

## 4. What a reader should have and has not

1. The stair without children/sons, and how much of the picture that one word is (S2).
2. That "And" goes by company and the other words by the kind of book: the contrast the picture draws (M5).
3. That the step at the Oxford line does not hang on the Psalms (M2).
4. Which rows of the picture are the sealed comparison (M5).
5. "Fury" in Westminster's books: 2 of 8 (M1).
6. On the first page: one sentence on the other line (M4).

## 5. What I did not check

- How the pages read on a phone: the other reader has that. The builds beyond what they assert.
- The first page beyond its two additions.
- Moulton's list, the history of the Bishops' Psalter, and the edition of the Bishops' file.
- My counts in S1 and S2 were made once, today, knowing the results; the ranges in S2 draw chapters inside
  a row and nothing else. The table in S1 uses the test's wide sides, so each row compares two stretches of
  up to 2,600 verses, not two books.

## Files

`s118/whose118.txt` and `companies118.txt` (the pages as text, as I read them); `trace118.py`,
`trace118b.py` and their `.out` files; `start118.sha` and `end118.sha` (your files at my start and finish).
Copies with this report in `s118/rep/`.
