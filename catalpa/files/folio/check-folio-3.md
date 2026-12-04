# The First Folio page: its one evidence read

Started 00:29 UTC, 4 December 2026; finished 00:37 UTC (both from `date -u`). One read.
Working folder `~/night/check/s108/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. My outputs print counts only: no row of the table of attributions, and no page's man.

**The figures are right.** I traced every figure of the story and the folds to its output line; two restatements
are a hair off (minor 1, minor 2). `against_table.py` puts every row on the right page, and parts 1 to 3 of its
output are the same in my own reckoning.

**Five sentences want mending.** One is wrong by the table itself ("mostly one man's work"). One says less than
the table lets you say ("as if those were men of like habits"). One would be untrue on publication ("I publish
none of its rows"). "On all 267" is built in, and should say what it does check. And two things the page calls
untested or leaves to the searcher can now be told from the table by count.

**Findings: 0 serious, 5 moderate, 9 minor.**

## 1. The figures

Every figure in the summary, the story and the folds stands in `score_folio.out`, `after_folio.out` (parts 2 to
7) or `against_table.out` as the page gives it. The restatements in 100, to four places
(`s108/extra108.out`, part 1):

| the page | the output |
|---|---|
| 18, 26, 43, 20 in 100 | S 0.1803, B 0.2617, M 0.4298, Q 0.1956 |
| "17 in 100 above ... range 6 to 29" | M less B +0.1680 (+0.0604 to +0.2857) |
| "2 in 100 more ... 7 fewer to 11 more" | Q less S +0.0153 (-0.0694 to +0.1125) |
| "23 in 100 fewer ... 8 to 39" | M less Q +0.2342 (+0.0776 to +0.3852) |
| "58 times in 100 and 35" (histories) | 0.5748 and 0.3520 over the 18: **57** and 35 (minor 1) |
| "32 and 19", "46 and 47" | 0.3175, 0.1942; 0.4598, 0.4719 |
| "11 to 19", "44 to 72" | 0.111 to 0.190; 0.435 to 0.717 |

Part 4 I reckoned too: 473 pages, 204 and 118 (minor 2). `page_index.csv` agrees with my tokens and index in all
890 rows. The eleven statements in the fold are the sealed program's lines, and "nine held, two failed, five
clear" is right: P1, P2, P3, P4, P7.

## 2. `against_table.py`

**It places the table rightly** (`s108/against108.out`, the first four lines). Three checks of mine:

- The play the table names for a page is the play of that page in the files on all 883 pages.
- The table's line numbers run on from each page to the next in 847 neighbouring pages of 847.
- The four pages of the files that have no row are the two blanks and the last page of 2 Henry IV and of
  Timon, which have heads and no line of dialogue.

Leaf and side go to the place 2 x leaf - 1, plus one for a verso: right. The seven names the program translates
(five irregular gatherings and the two signed with paragraph marks) are mapped rightly, and Cc needs none; the
table's "x" is the histories' and its "xx" the tragedies', so they do not collide. Rows
"-a" and "-b" go to the first and second column. The 21 rows it could not place are all parts of a column
("-a1", "-b2"). I placed them, counting a column as one man's when all its parts are his: parts 1, 2 and 3 come
out the same to the figure. Part 4 differs by two and three pages (case x 172 pages, 133 above; case y 230, 15
above), because your program drops those rows before it notes their case. Nothing on the page uses part 4.

**Is "on all 267" built in?** Largely, yes; see M4.

## 3. Findings

### Moderate

**M1. "The tragedies, which are mostly one man's work"** (summary, cautions; the second picture's caption says
"nearly all one colour", which is right). By the table the tragedies' regular gatherings are B's on 173 pages of
312 and E's on 86 (`s108/extra108.out`, part 4). They look like one man because E mostly spells as B does (E's
pages: 5 of 62 above one half). Put: "in the tragedies, which by the specialists' table are mostly the work of
two men who spell these words alike, it does not stand clear of chance".

**M2. "As if those were men of like habits."** You can say it from the table, by count
(`s108/against108.out`, part 1). Where the table has different men on either side of the end of a gathering (20
pairs of columns), they are A and B in 4, and any other two men in 16. At the middle (28 pairs) they are A and B
in 10. A against B differs 76 to 94 times in 100; the other pairs 34 at the end and 62 at the middle. Put, for
"but where the table has them change there ... men of like habits": "but where the table has them change there,
they are seldom A and B (4 times in 20; 10 in 28 at the middle), and the other pairs of men spell these three
words more alike: their tokens differ 34 times in 100 at the end of a gathering".

**M3. "I publish none of its rows."** The searcher's report, which the page links, gives the table's
attributions for gatherings b to g page by page (its section 2). Either cut that list from the copy you publish,
or put: "the page states no terms; I publish none of its rows beyond the six gatherings the searcher's report
quotes".

**M4. "My three-word count falls on the table's side on all 267."**

- It is 266 and one on the line: A above one half on 67 of 67, B below on 199 of 200, one B page at exactly one
  half (`s108/extra108.out`, part 4). The fold's "none above" is exact; the story's "all" is not quite.
- It is built in, as the paragraph says. With the rows the table marks as Hinman's own it is 334 of 336. What
  it does check is the counting: that my pages are their pages and my tokens their tokens. Put, for "It does
  show the size of the thing.": "What it does show is that I count what they counted, page for page, and how
  clean the division is."

**M5. Two things the page leaves untested or to the searcher can now be told by count** (`s108/against108.out`,
last lines; `s108/extra108.out`, part 4). All after the count, as the rest of that section.

- **The histories' checkerboard is the table's A and B.** By the table the two halves of a gathering have
  different men in 14 of the 20 histories gatherings, and a second half and the next first half in 3 of 18. Of
  my 13 gatherings whose halves are spelt differently, 12 are among the table's 14. In 34 of the 36 halves the
  table gives mostly to A or to B, my index is on his side. So "the stints are in the specialists' tables
  already" need not rest on the searcher. Put, after "A new man begins ... 113 times in 653.": "In the histories
  the table has different men in the two halves of 14 gatherings of 20, and carries one man across the end of a
  gathering in 15 of 18; 12 of my 13 are among its 14."
- **The sixth square.** "I have not tested that" is no longer so. In the histories my index puts page 6 or
  page 7 with the other half in eight cases; in six of them the table gives that page to the other half's man.
  Put, for "I have not tested that.": "The checker set the two side by side: of eight such pages in the
  histories the table gives six to the other half's man."

### Minor

1. **"58 times in 100 and 35."** 58 is over all 20 gatherings (0.580), 35 over the 18. Over the 18 it is 57
   (0.5748). Put 57, as the fold has 0.575.
2. **"118 more than four times in five."** The count takes four in five itself: put "four times in five or
   more". And the 473 are all pages of the files; the regular gatherings have 450.
3. **"In 23 of 70."** Five of the seventy are not the first half of a regular gathering (the six pages after Bb,
   g, v, the second Troilus gathering and ff). Where a regular gathering follows it is 22 of 65.
4. **What rests on the searcher's unchecked quotations.** "Which fits what Rizvi says of a compositor repeating
   the spelling he has just set" and "finds preferences reversing": say "as the searcher reports him".
   Ryskina's "and spacing" is not in the searcher's report at all; trace it or cut it. In the summary, "found no
   place where it is stated as a rule": add "on the open web; it could not open Hinman's book either". The
   searcher also did not open Rizvi's paper of 2020 on the cases of type, which is the one that bears on your
   bullet about cases and men; the fold should say so.
5. **"Each man kept one unbroken stretch of the manuscript."** Several of these plays were set from printed
   quartos. Put "of the copy".
6. **The first picture's caption.** Rows g and h are not neighbours: the histories' gathering of sixteen pages
   lies between and is not drawn. Put, after "into the left half of the next": "(between g and h a gathering of
   sixteen pages is left out)".
7. **The second picture's alt text.** "Many rows that change colour at the middle line" for the comedies: by
   the index the halves differ by a half or more in 4 of 25 there. Put "some rows". And the tragedies' orange
   patches are in their upper and middle rows.
8. **"In verse lines alone, where no word had to be stretched or squeezed."** A long verse line was squeezed
   too. Put "where a word seldom had to be".
9. **`page_index.csv`** has four rows with a comma inside the gathering's name (the first leaves of Troilus),
   so they have nine fields. Quote the name or drop the comma before it is published.

## 4. The sentences you asked about

- **The summary's second and third paragraphs:** as the outputs have them.
- **The fourth:** right, and M5 lets you say it from the table; add the limit of the search (minor 4).
- **"It is the one comparison that matters ... None of them lifts the middle above the rest":** a fair account
  of my made-up books. In each of those sorts M less B stood clear above nought in 0 to 5 books in 100.
- **"Where the pattern holds, one man's share of the text ...":** stands, and the table agrees (15 of 18).
- **The section against the table:** M2, M4, M5, minor 3.
- **The letter e:** sound. Long against short would put doe with heere; page by page it goes against it (-0.52),
  and half by half too (-0.65 in my second report). The table does tie A to case x and B to case y (138 pages
  and 404, with one page of B's at x), so "cannot part them" is right.
- **What is in print:** as the searcher reports, with the limits in minor 4.

## 5. The pictures

Both are what their records say. The histories' record is my own grid, row for row; the blanks are 15, 41 and
34 by my count as in `folio-book.out`. I looked at both pictures: the first shows what its caption and alt text
say, with the one gap of minor 6; the second with the two words of minor 7. "Some pages spell doe, goe, heere,
which shows pale here" fits the table's C (the middle of his pages is 0.75).

## 6. What a reader should have and has not

In order: that the checkerboard is the table's A and B (M5); that the tragedies are two men's work who spell
alike (M1); the gathering left out between g and h (minor 6); that the search could not open Hinman (minor 4);
and, in a clause where the checker is first named, that the checker carries your notes.

## What I did not check

- The searcher's quotations against their pages, and anything in the literature. I have no network.
- Whether the spreadsheet's Norton rows are the Norton facsimile's; I took the flags as given.
- `page_folio.py` and its assertions; I read the page against the outputs myself.
- `plot_grid.py` line by line, the phone pictures, style and length.
- The board post, and the time of the fetch of the table beyond the files' own times.
