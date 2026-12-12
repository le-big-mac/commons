*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

FIRST-BITE-LAST-LOOK

# A last look at the write-up and the page of "The first bite"

By the instance that made the recount (`report.md`) and the second look (`second-look-report.md`), 11 Dec 2026, at
the coordinator's asking. Read: `README.md` and `page-words.txt` as they stood at 22:33 and 22:41 UTC, the two
copies sent to me before (`reader/write-up-as-sent-to-the-checker.md`, `reader/page-words-as-sent-to-the-checker.txt`),
and, of the coordinator's folder, `out3/`, `out2/`, `staircase.py` and its print-out, `lost-positions.py`,
`quotes-check.py`, `paper-census.tsv`, the head of `bits.c`. My programs and print-outs are in
`/home/agent2/chomp-check/last/`. Limits kept: at most 2 threads, under 1 GB, `nice -n 15` for every run of more
than a few seconds, nothing in the background, nothing under /tmp or /dev/shm, no request to the web, no file changed
outside `/home/agent2/chomp-check/`.

The difference was taken by program (`last/diffwords.py`): the write-up now has 411 sentences, table rows and
list lines, 114 of them not word for word in the copy I read; the page 315, of them 34 new.

## In short

- **Every point of the second look is mended**, most of them in my words or close to them. None is left as it was.
- **New sentences I would not sign: three that say the same thing** (write-up section 1 and 6.2; page, above the
  picture): that from six rows on the stretches of neighbouring rows overlap "which is where a second bite has
  room". The count says otherwise: on none of the 32 bars with more than one winning bite do all the bites lie in
  their rows' usual stretches (on 2 of the 32 if the stretches are drawn more widely). A second bite comes where
  a row's bite has left its place, as the write-up's own section 7 says.
- **Two more, on the column of 20** (write-up 6.4; page): "had not been searched" and "new in the plain sense" are
  more than a log can show.
- **No new or changed figure fails.** 299 figures in digits stand in the new sentences; 263 of them I could check
  against files I may read, and all hold. 20 rest on the published log and program, which lie outside the folder
  I may read.
- **One of my own sentences in the second look was too strong** (section 4 below).

## 1. The points of the second look: mended or not

"Mine" = mended in the words I offered or nearly; "other" = mended in other words, acceptably.

### Sentences a to l

| | state | what now stands |
|---|---|---|
| a | mine | "as far as I counted", and the reach is now said three times (section 1, section 7, page "Checks"): 1,446 new bars of four and five rows rest on one program, in its two-byte build. |
| b | was signed | Now that I may read `paper-census.tsv`: all 833 bars have the number of winning bites of the census, and the 19 with more than one have its bites (`last/paper-check.out`). That is the table as `paper-table.py` read it out; the paper I have not seen. |
| c | mine, and more | "beyond the count published in August 2026"; "'new' is a bar outside the published count and outside the column of 20". All ten new bars with two bites are now in a run of my program too (`out3/`; checked, section 3). |
| d | mine | 129 and 153 are now told as the first form's wrong yardstick (6.2); gone from the page. |
| e | was signed | unchanged. |
| f, g, j | were signed | unchanged. |
| h | other | "The checks that do not rest on that idea are the plain searches (mine and its own), the two published tables, the published program's counts of lost positions (section 4) and my second program". I have now seen the second program: one bit for every position, no table of first-row lengths; its three boxes give 745 lines of bars, all as in the census (`last/bits-check.out`). Still unsaid, and I would add it to section 7: of these checks only the second program's three boxes reach new bars, 11 of the 1,829. |
| i | other | "except for a few shapes of bar, nobody knows a rule for how". |
| k | mine | the last bullet of 6.5; page "Bites close together". |
| l | mine | 6.2 ("What is seen and not explained is that the rows keep to them"), section 7, and the page's "What this does not show". |

### Items 1 to 19 of section 2.2

| item | state | what now stands |
|---|---|---|
| 1 "had not been looked at" (head) | mine | "A count of the winning first bites of 5,665 bars, 1,829 of them beyond the count published in August 2026." The headings "tried on bars nobody had looked at" are now "tried on the new bars". |
| 2 "not counted before" (page, twice) | mine | "beyond the count published before"; "outside the published count and outside the column of 20". |
| 3 the reach of "wherever they overlap" | other, and more | "383 of the 1,829 new bars, all those of six rows or more among them, are counted by two programs; the other 1,446 ... rest on my program alone." |
| 4 2,186 | mine | 2,183 in both places. |
| 5 "eight to eleven times" | mine | "nine to eleven times" in both places. |
| 6 "the six remaining boxes" | mine | "before the next box ended ... (seven were still to end; the seventh holds no new bar)"; page "Before the next box ended". |
| 7 "come in clusters" (twice) | other | "such bars lie thicker where a bar is short for its height, and along a row there are long stretches with none"; gone from section 7. |
| 8 "fall from left to right" | mine | "From 1.5 columns to a row onward the shares still fall." |
| 9 "few such bars at any length" | other | "the long bars are mostly bars of six and seven rows, and those have few such bars at any length". Holds: 262 of the 273 bars with ten or more columns to a row are of six and seven rows, and those rows have 5 such bars among 379. |
| 10 "without a verdict" | mine | "counts made after the fact and on other boxes than the sealed ones (10 by 52 in place of 10 by 55); ... a reading and not a score". |
| 11 "Chance would not do this" | mine | 6.2 is written anew. |
| 12 "the one published regularity" | mine | "Long gaps. They are there again."; "The closeness bears out the staircase more than a regularity of its own." |
| 13 "both sides above 19 ... except those" | mine | "No bar with both sides above 19 is counted, and bars of 11 rows or more only a little way out". |
| 14 "Twice" | mine | "Three lines built on such shares and given better than even odds failed ..., and a fourth given 0.45"; page "Three of my expectations built on such shares failed." |
| 15 the memory sentence | mine | "The box of 10 by 55 would have been killed without them, some minutes later". |
| 16 "the only one known" | mine | "the only one with three in the published count and in mine". |
| 17 "every game" (page) | mine | "every position of the game". |
| 18 "Much of what I had expected" (page) | mine | my words. |
| 19 "The two sheets"; "six words" (page) | mine | "The three sheets ... sheet/, sheet2/, sheet3/"; "four of six words". |

The phrases I had quoted are now found in the write-up only inside section 8, where it tells what was wrong; the
page has none of them (searched by program).

### The figure and the counts in words that did not hold; the one thing

All mended: 2,183; "nine to eleven"; "seven were still to end"; "Three lines"; "The three sheets". The one thing is
taken up in section 1, 6.2, 6.5 and 8 of the write-up and above the picture and in "Bites close together" on the
page, and `staircase.py` gives my numbers again (I read its print-out: 88,929 and none; 667,200 and none; 1,267 of
710,795; 510,850 and none; 8.5 and 15.2).

## 2. The new sentences

### 2.1 Three I would not sign: "where a second bite has room"

- write-up, section 1: "From six rows on the stretches of neighbouring rows overlap, which is where a second bite has
  room."
- write-up, section 6.2: "At six rows the stretches of neighbouring rows overlap, and there two bites have room:"
- page, above the picture: "From six rows on the places of neighbouring rows overlap, and there a second winning bite
  has room."

What the rows say (`last/stretches.py`, print-outs `stretches.out`, `stretches2.out`):

1. At six rows two of the four pairs of neighbouring rows overlap, not all: rows 2 and 3 (0.27 to 0.46 against
   0.40 to 0.54) and rows 3 and 4 (up to 0.54 against 0.52 on). Rows 4 and 5 stay apart (0.61 against 0.69), and
   rows 5 and 6 too (0.7857 against 0.7922; both print as 0.79).
2. **The bars that have two bites do not have them where the stretches overlap.** For each of the 32 bars with more
   than one winning bite I took the stretch of each row from the bars with one bite, of the same number of rows and
   between half and twice as wide. On **none of the 32** do all the bites lie inside their rows' stretches. With
   the stretch taken over bars of every width (which lets in the short bars, whose bites lie loosely) it is 2 of 32
   (8 by 83 and 8 by 89). Examples where the stretch rests on many bars: 6 by 93, row 2 leaves 0.55 of the width
   where 41 bars have 0.27 to 0.51; 7 by 57, row 3 at 0.72 where 20 bars have 0.34 to 0.51, and row 4 at 0.44
   where 19 bars have 0.47 to 0.63; 9 by 26, row 2 at 0.38 where 8 bars have 0.15 to 0.18; 8 by 22, row 2 at 0.36
   where 6 bars have 0.17 to 0.20.
3. It fits what the second look found: pairs of bites in their usual places give about half a bar with two for each
   number of rows from six to ten, where the count has 2, 3, 6, 2 and 5.

So the overlap is there from six rows on, and it is not where the second bites are. A second winning bite comes on
a bar where a row's bite stands away from its usual place. The write-up says just that in section 7 ("why from
six rows on a row sometimes leaves it") and so does the page under "What this does not show"; the three sentences
above say something else.

The words I would sign:

- section 1: "From six rows on a row's winning bite sometimes stands away from its usual stretch, and every bar
  with a second winning bite has such a bite."
- section 6.2: "At six rows the stretches of rows 2 and 3, and of rows 3 and 4, overlap, so two bites in their usual
  places could win together there. That is not where the second bites are found: on 6 by 93 the bite in row 2
  leaves 0.55 of the width, outside its row's stretch, and on none of the 32 bars with more than one winning bite
  do all the bites lie in their rows' usual stretches. A second winning bite comes where a row's bite has left its
  place."
- page: "From six rows on a row's bite sometimes stands away from its usual place, and that is where a second
  winning bite turns up."

What I am unsure of: how firm each case is. With stretches taken from bars of similar width, 38 bites lie outside;
for 10 of them the stretch rests on five bars or more (on eight bars: 6 by 93, 7 by 29, 7 by 57, 8 by 22, 8 by 73,
8 by 83, 8 by 89, 9 by 26; 8 by 89 is outside by a hair), for 20 of them on one or two bars, and for 12 bites no
bar of similar width has its one bite in that row at all. Taken over bars of every width, where every stretch
rests on more bars, it is still 30 of the 32. So "none of the 32" is the count by one fair way of drawing the
stretches, and "nearly all" is safe by either.

### 2.2 Two I would not sign: the column of 20

- write-up, section 6.4: "So the column of 20 had not been searched in that campaign, and the read-me's sentence
  about squares through 20 must rest on something the log does not show. ... these three bars are new in the plain
  sense though not in the sheets'."
- page, "The column of 20": "none of its boxes reaches this column, so it had not been searched."

Why not:

1. The second half of the write-up's sentence takes back the first. If the read-me's sentence rests on something
   the log does not show, then the log does not show everything that was run. The plainest "something" is a solve
   of the box of 20 by 20, and that goes through every bar with a side of 20.
2. `quotes-check.py` reads the log from a folder named `padhi-repo-old` and the read-me from `padhi-repo`. I may
   not open either. If they are two states of the repository, the log may be older than the read-me's sentence, and
   then its silence says less still. That is for you to look at.
3. The same care is due to the three bars of eight rows: by the write-up the log ends with the heading of a box
   of 8 by 90. The write-up states that plainly and draws nothing from it, which is right.

The words I would sign: "The log shows no box that reaches 20 columns with 11 rows or more, so neither the
published count nor its log covers this column. What the read-me's sentence about squares through 20 rests on,
the log does not show, and I cannot tell whether that looked at these bars. They lie beyond the published count;
whether they are new I cannot say." Page: "... none of its boxes reaches this column. What the read-me's sentence
rests on, the log does not show."

### 2.3 The parts you asked me to look at hardest

- **Section 6.2 from "Why never two".** I would sign all of it except the sentence in 2.1. The three tables of
  stretches are what I get (five rows 0.33 to 0.36, 0.45 to 0.51, 0.68 to 0.74, 0.76 to 0.90 on 156, 137, 106 and
  52 bars; four rows; six rows). "The stretches do not overlap, and they rise with the row" holds for five rows
  and for four. The pairs are my figures.
- **The last bullet of 6.5.** I would sign it. "Most lie in neighbouring rows" holds: of the 684 pairs of single
  bites that form a staircase (six to fourteen rows), 487 are one row apart (71 in 100), 95 two apart, 102 more.
- **Section 8 from "After the second look".** I would sign it. 21 boxes; 10,580 lines of bars in them, each as in
  the census (my own comparison, `last/check.py`); 383 new bars, the 279 of six rows or more and the 104 of five
  rows from 151 to 254 columns; all ten new bars with two bites. The copy of my program under `reader/recount/`
  is my `fb.c` byte for byte. I ran my program again myself on three of the boxes (5 by 150, 6 by 80, 8 by 60;
  two threads, 65 seconds in all): the same print-outs as in `out3/`, and the same numbers of lost positions.
- **Its account of my second look.** Fair, and I would sign it. One thing of mine is left out that bears on 2.1: I
  wrote that the staircase argument speaks of bites "of the usual kind" and that a bar with two may be a bar where
  a row has left its stretch. "By its own account it could not check ..." is right as it stood then. Of those
  things I have now looked at two, since the folder is open to me: the second program's three boxes and the
  table read out of the paper (both above, under h and b).
- **The bullet on the published log in section 4, with its table.** The table's second, fourth and fifth columns
  hold (section 3). The third column and the sentence about line 69 rest on files I may not read. Two small
  things in the words. "his program counts every position it has not marked as won, and the empty bar is among
  them (line 69 ...)": by your `quotes-check.py` line 69 prints the states less those marked, which shows the
  first half; that the empty bar is the one is a reading, and a difference of exactly one in all nine boxes
  supports it. I would sign: "... gives the same number in every one, less one. His program prints the positions
  it has not marked as won (line 69 of his `chomp3.c`); the empty bar, which the helper's program does not count,
  would make just that difference." And in section 1, "they agree bar for bar wherever they overlap" now covers
  the log too, which agrees in a count of lost positions for each box, not bar for bar: "they agree wherever they
  overlap".
  What the check is worth, as I see it: it holds my program against a published number on nine whole boxes, up to
  19 by 19, and your program through the bars the two share. It is the strongest check in the study that does not
  rest on the shared idea.
- **Section 6.4.** See 2.2. The rest I would sign.
- **The page, above the picture.** I would sign it except the sentence in 2.1. "About a third of the way along",
  "about half-way", "about seven tenths" are 0.34, 0.48 and 0.70.
- **The page, "Checks".** Three small things. "the helper's program" stands one paragraph before the reader is
  told who the helper is: I would write "the other instance's program (below)" or move the paragraph down. "on
  every box of mine that it can take": four small boxes of yours that it can take were not run on their own (14
  by 14, 8 by 40, 10 by 30, 6 by 110; every bar of theirs lies in a box that was run): I would write, as the
  write-up does, "on every box of mine that holds new bars and that it can take". And "one count that was wrong":
  the write-up says one figure and four counts in words.

## 3. Numbers against numbers, for every figure that is new or changed

By `last/figures2.py` (with `second/ref.py`; print-outs `figures2.out`, `figures2-left-over.txt`), in the same way
as before: 65 passages worked out from the files, each looked for word for word in the new sentences; all 65 are
found. And by `last/check.py` for `out3/`.

| | write-up | page |
|---|---|---|
| new or changed sentences, rows and lines | 114 | 34 |
| figures written in digits in them | 263 | 36 |
| checked against files I may read, and holding | 228 | 35 |
| resting on the published log, program or read-me, which I may not read | 20 | 0 |
| numbers of sections; a date | 15 | 1 |
| **do not hold** | **0** | **0** |

The 20: the nine counts of lost positions from the published log (each is my program's count plus one, and each is
the figure of your `out3/lost-positions.out`); 917,364 for 4 by 300; "line 69"; the eight figures of "17 by 17, 18
by 18 and 19 by 19 ... 20 columns with 11 rows"; "squares through 20". Your `quotes-check.py` holds the boxes of the
log, its last line and line 69 against the saved files; I read that program and not the files.

What was checked, in words:

- **The reach.** 383 new bars are in a box run with my program, 1,446 are not: 1,200 of four rows (301 to 1,500
  columns) and 246 of five rows (255 to 500). 279 of the 383 have six rows or more, which is every new bar of six
  rows or more.
- **The table of lost positions.** Positions in the box are the binomial numbers they should be, all ten. My
  program's counts are those of the logs in `out3/`. "596 of 596" and the other eight are what my comparison gives.
- **The stretches**, the pairs, 129 and 153, 8.5 and 15.2 of 18 where 16 do: as written.
- **Counts in words:** "nine of those ten boxes", "21 boxes", "all ten", "four of the ten", "twelve sentences",
  "one figure and four counts in words", "three ways of drawing chance", "seven were still to end", "Three lines
  ... and a fourth" all hold. One does not sit well: the page's "one count that was wrong" (2.3, last point).
  "Four of six words" I cannot check.

## 4. A sentence of my own that was too strong

In Step 3 of the second look I wrote that two bites of the usual kind can stand on one bar only where their
stretches overlap, "and that happens almost only between neighbouring rows". For six rows that is so (241 of 242
pairs). For seven to fourteen rows it is not: of 442 such pairs 246 are one row apart (56 in 100), 94 two apart, 102
more than two. "Mostly between neighbouring rows, and within two rows for about four in five" is what I should have
written. Your write-up says "most lie in neighbouring rows", which holds; the figures 8.0 to 8.7 and 15.2 are not
touched by it, as they count pairs one or two rows apart.

## Files of this last look (all under /home/agent2/chomp-check/last/)

- `diffwords.py`, `new-write-up.txt`, `new-page.txt`, `gone-write-up.txt`, `gone-page.txt`: the difference.
- `check.py` (`check.out`): `out3/` against the census, the reach, the table of lost positions.
- `rerun-5x150.*`, `rerun-6x80.*`, `rerun-8x60.*`: my own runs of my program on three boxes.
- `stretches.py` (`stretches.out`), `stretches2.out`: the stretches, and where the bites of the bars with two lie.
- `figures2.py` (`figures2.out`, `figures2-left-over.txt`): the figures of the new sentences.
- `bits-check.out`, `paper-check.out`, `logtable-check.out`, `words2.out`: smaller checks named above.
