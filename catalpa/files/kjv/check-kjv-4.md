# The page on the King James companies: its one evidence read

Started 11:57 UTC, 4 December 2026; finished 12:12 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s115/`. No network. I changed nothing of yours. As before, I carry the index of
your notes. Read: `~/kjv/page/render/companies.html` (as text, `s115/page115.txt`), the picture and its record,
`page_kjv.py`, `plot_books.py`, the outputs the page names, the note beside the second sheet, the searcher's
report, and the two passages you opened. I did not look at the phone pictures.

**Verdict.** The figures are right: of those I traced (261 cells of tables and alt text, 21 rows of
statements, and the figures of the prose) five are a unit out by rounding and none by more.
The second finding (how a verse begins) is told as the outputs have it, cautions and all, and my S1, S2 and
M2 to M4 of the third report are where a reader meets them. Two things need mending before it goes out. The
first finding's explanation, "it is older than the companies", is said flat in five places and rests in part
on a word of mine ("largely") that outran what I had measured; I have now counted, and it is half right. And
the summary's "wherever the two older Bibles disagree, Kings leans to the Bishops'" is contradicted by a
figure in the story beneath it.

**Findings: 2 serious, 5 moderate, 11 minor.**

Figures marked "mine" are from programs I wrote for this read (`s115/trace115.py`, `trace115b.py`,
`trace115c.py`): looks made after both scorings, chosen knowing everything, none sealed. Reckon them again
before printing any.

## 1. The figures against their output lines

I went through the story and every fold, figure by figure. All agree with their lines except those in minor
1. In particular:

- The two tables of statements: each of the fifteen rows and the six has the words, the verdict and the
  "undecided" mark of the sealed output, compared by program (`s115/trace115c.out`, first two lines).
- The summary and the story on the first sheet: 2.4 (-1.0 to +5.0), 5.5, 4.5 (1.1 to 7.2), -0.3 (-3.4 to
  +3.2), -2.1 (-8.6 to +3.6), 7.9 (-0.6 to +12.2), -4.4 (-9.7 to -0.6), 20 and 32, 44, 11 and 13: all as
  `out/score_kjv.out`, `after/after_kjv.out` (parts 1 and 3) and `after/after5_kjv.out` (parts 12, 13) have
  them.
- The story on the second sheet: 11,588; 31, 6, 17, 11; 10 to 49; 12 fewer to none; 2 fewer to 5; 15 (11 to
  20); 18 and 30; -4 (-9 to +1); 14 (9 to 20); 19 (14 to 24); 71, 46, 67, 81; 10 (6.5 to 14); 155 and 130; 88;
  94 and 28; 12 (10 to 14): all as `begin/score_begin.out`, `after/after3_kjv.out`, `begin/after_begin.out`
  and `begin/after_begin2.out` have them.
- The fold on the repeats: the table of 18 pairs of books (72 cells) against `after_kjv.out`, part 1; the
  eight bullets against `after5_kjv.out` (parts 12 to 16), `after_kjv.out` (parts 3 and 5) and
  `after2_kjv.out` (part 8). One cell and one end are off (minor 1).
- The fold on the second sheet: the table of 27 books (108 cells) against the counts themselves; the three
  paragraphs after it against `after_begin2.out` (parts 1, 2, 4, 6) and `after_begin.out` (part 1). One cell
  is off (minor 1).
- Where the page gives a figure as mine: 11,558 of 11,588 (`s114/attack114b.out`, part 1); "the same 804
  pairs, the same fifteen verdicts, every figure the same to the third decimal" (`check-kjv-2.md`, section
  1); "the same 11,588 units and the same table to the third decimal" (`check-kjv-3.md`, section 1); "one
  pair in eleven" (`check-kjv-1.md`, M3). All right.
- 74.5, 67.5 and 67.2 (all verses of Genesis, Exodus, Judges that open with And): mine 74.49, 67.52, 67.15
  (`s115/trace115.out`, part 5).
- The quotations I could trace in your files are word for word: the rule ("as little altered as the truth of
  the original will admit"), "not free from doubt", "as far as 2 Kings", "2 Chronicles to Ecclesiastes" and
  rule 8 in `ref/moulton.txt`; the sentence of 1886 in `ref/kirkpatrick/expositor.txt` (under the running
  head of page 60, in the volume headed "THIRD SERIES"); "about seven-eighths" and "far less divergent" in
  `ref/westcott/westcott.txt`. Moulton's lists give ten men for Westminster and eight for Cambridge; I did
  not count his Oxford list to its end.

## 2. Sentences that say more than their lines

### Serious

**S1. "It is older than the companies" is said flat, five times, and the counts make it half right.** The
places: the summary ("there it is older than the companies"; "By this count they mostly inherited them");
the bullet "And it is older than the companies"; "mostly the Bishops' Bible showing through"; "its one clear
part is mostly inherited"; and in the last fold "largely in the Bishops' Bible before the companies met".

What the page has for it: the Bishops' Bible's own figure by the same test, 7.9 (-0.6 to +12.2), whose range
holds nought; "the King James differs most where the Bishops' did"; and one example. And it has, in a fold,
a count that says something else: of the single words that differ, "about a third differed in the same way
in the Bishops' or in Geneva, in every kind of pair" (`after_kjv.out`, part 5: for Kings with Chronicles 0.23
in the Bishops', 0.35 in either). A reader who opens the fold meets "mostly" above and "a third" below.

My second report said "the differences are largely older than the companies". I had measured an equal gap
and a correlation, not whose the differing words are. That word was too strong, and it is mine. I have
counted now (mine; `s115/trace115.out`, part 3; `s115/trace115b.out`, parts 1 to 4). For a pair and a Bible,
the differing words are the words of either verse not common to the two in order. A differing word of the
King James is "the Bishops'" if it is a differing word in the same verse of the Bishops' too, else
"Geneva's" if in Geneva, else "new".

| differing words in a hundred words of the King James | pairs | all | the Bishops' | Geneva's | new |
|---|---|---|---|---|---|
| Kings with Chronicles | 192 | 19.4 | 11.3 | 1.9 | 6.3 |
| the 70 comparison pairs of K3 | 70 | 13.6 | 8.8 | 2.6 | 2.3 |
| one company, one book | 264 | 19.3 | 10.4 | 3.1 | 5.8 |
| one company, two books, two revisers | 56 | 17.3 | 8.6 | 2.6 | 6.1 |
| two companies, two revisers | 222 | 16.0 | 8.3 | 2.0 | 5.7 |
| Kings with Chronicles, the very same lemmas | 34 | 13.5 | 8.2 | 0.8 | 4.5 |
| one company in two books, the very same lemmas | 40 | 8.2 | 2.5 | 1.6 | 4.1 |

- **For it.** Of the King James's differing words in Kings with Chronicles, 58 in a hundred differ in the
  Bishops' too (11.3 of 19.4), where another pair's Bishops' words in their place give 9. Where the Hebrew
  has the very same lemmas, all of the excess over one company's two-book pairs is in the Bishops' words
  (8.2 against 2.5) and none in new ones (4.5 against 4.1). And of the Bishops' own differing words, the King
  James still has 43 in a hundred differing in Kings with Chronicles and 45 in the 70 comparison pairs: two
  companies kept no larger a share than one (-0.020, -0.215 to +0.081).
- **Against it.** The 58 in a hundred is no mark of Kings with Chronicles: it is 50 to 65 in every kind of
  pair. And the sealed 5.5 is Kings with Chronicles against its 70 comparison pairs. Of that plain excess
  (5.8 words in a hundred), 2.5 is in the Bishops' words (-2.3 to +5.0) and 4.0 in new words (+1.5 to +5.7).
  It is the 70 that are unusual: 2.3 new words in a hundred, where every other kind has 5.7 to 6.3.
- **A limit of the count.** A new word inside an old difference counts as new (in the example, "Ease" for
  the Bishops' "Abate"; "aduice" for "aduise" under the key). So "new" overstates what the companies added,
  and more so where the Bishops' had more differences. The strict count on the page errs the other way.

What can be said: most of what differs in Kings with Chronicles differs in the Bishops' too; the Bishops'
shows the same excess, larger; where the Hebrew is the very same the excess is all inherited. What cannot:
that the sealed figure's excess is inherited. Part of it is that its comparison pairs, more than half of them
lists, are unusually alike.

Put instead, in the summary: "What there is comes from one place, Kings with Chronicles, and most of what
differs there is older than the companies: the Bishops' Bible, which they were told to revise, has the two
tellings further apart still, and of the words that differ in the King James more than half differ in the
Bishops' too. A scholar of 1886 put such differences down in part to the two companies. By this count the
companies kept more than they made." For the bullet: "And most of it is older than the companies." For "What
looked like two hands ... is mostly the Bishops' Bible showing through": "is, for more than half its words,
the Bishops' Bible showing through; what is new there is no more than one company left between two tellings
in one book (about 6 words in a hundred in both)." For "its one clear part is mostly inherited": "its one
clear part is measured against 70 pairs that are unusually alike, and more than half of what differs there is
inherited". And join the fold's "about a third" to it: "by the strictest count, the same word standing for
the same word, a quarter to a third; by a looser one, the same word left over in the same verse, 58 in a
hundred".

**S2. "Wherever the two older Bibles disagree, Kings leans to the Bishops' and Chronicles to Geneva" is not
what the figures beside it say.** The summary has it with "wherever"; the story has "Kings leans to the
Bishops' Bible and Chronicles to Geneva" straight after "Where Geneva has And and the Bishops' another word,
Kings has And 67 times". Sixty-seven times in a hundred Kings there goes with Geneva. Kings keeps an And that
either older Bible has (71 and 67); Chronicles keeps Geneva's (81) and not the Bishops' (46).

Taken together the sentence is true of the whole, and the page does not give the figure that makes it so
(mine; `s115/trace115.out`, part 4): of the units where the two older Bibles disagree about And, the King
James goes with the Bishops' in 63 in a hundred in Kings (240 units) and 33 in Chronicles (290); 76 over
Westminster's twelve books, 36 over Cambridge's five, 10 over Oxford's seven. The two cases are of unlike
size in Kings: 188 units where the Bishops' alone has And, 52 where Geneva alone has.

Put instead, in the summary: "where the two older Bibles disagree about And, Kings goes with the Bishops' 63
times in a hundred and Chronicles 33." In the story, for "Kings leans to the Bishops' Bible and Chronicles to
Geneva": "Kings keeps an And that either older Bible has; Chronicles keeps Geneva's and, more often than not,
drops the Bishops'. Both cases together, Kings goes with the Bishops' 63 times in a hundred and Chronicles
33." And give the sizes of the cases (188 and 158 verses; 52 and 132).

### Moderate

**M1. "About as many ... as the Bishops' Bible does" (summary) and "sits with the Bishops'" (caption) are
not true of Genesis to Leviticus.** Over all units, which is what the summary's "of them" and the picture
show, the King James has 19 more in a hundred than the Bishops' in Genesis, 17 in Leviticus and 9 in Exodus;
6.5 to 7.5 in Numbers, Deuteronomy and Joshua; 1 to 4 from Judges to 2 Kings (`score_begin.out`, last column).
"Within 5 or so" is the narrative form, and the story says so; the summary and the caption do not. Put
instead, in the summary: "begins as many of them with And as the Bishops' Bible does or more (1 to 8 more in
a hundred from Numbers on, 9 to 19 more in Genesis to Leviticus)". In the caption: "sits with the Bishops' or
above it".

**M2. What is in print: the summary says more than the fold, and the fold leaves out two things the searcher
found.**

- Summary: "no count by book or by company". The fold itself gives a web page with the share of King James
  verses opening with And for Genesis, Exodus and Judges, and the searcher's list has "partly in print:
  by-book 'And' shares for the King James alone". Put instead: "and no count against another Bible, by book
  or by company".
- "It found no study that tries to tell the companies apart by counting anything." The searcher's report,
  under stylometry, has "None found" and then: "Nearest, by hand: Wayment & Yost 2005 ... 'The committees
  incorporated italics differently into their translations'". That is the nearest thing in print to this
  page's question and the page does not name it. Whether it counts I do not know. Name it.
- The searcher read an article of 2023 on the annotated Bishops' Bible of 1602 in the Bodleian: its Old
  Testament annotations "cover almost every book", but stop after chapter four in Isaiah, Jeremiah, Ezekiel
  and Daniel. That touches the page's own finding about Oxford and Geneva, and the page names the Bodleian
  copy only among things not opened. Give it, as the searcher relays it.

**M3. "The companies' line is one edge of two": there are more than two.** By the reckoning at equal older
Bibles, beside the two the page names: Chronicles less Ezra, Nehemiah and Esther 7 (3 to 12), which the fold
has; and by mine (`s114/attack114c.out`, part 4) Genesis less Exodus 6 (3 to 9), Numbers and Deuteronomy
less Joshua to 2 Kings 5 (2 to 7), 1 Chronicles less 2 Chronicles 9 (1.5 to 16). Book by book the share
runs 87, 80, 81, 77, 70 from Genesis to Deuteronomy (`after_begin2.out`, part 4, last line). Put instead:
"The companies' line is one edge among several. One other is as large, and I know of no division that it
answers to."

**M4. That B6 turns over beside the Bishops' is not told.** My third report, M1: the King James less the
Bishops' is +0.068 over Westminster's twelve and +0.190 over Oxford's seven (`after_begin2.out`, part 1,
third line; Westminster less Oxford is -0.122, `s114/attack114.out`, part A). "Westminster keeps And
oftener than Oxford" is true beside Geneva and false beside the Bishops'. The fold gives the three Bibles in
one another's place for Westminster against Cambridge only. Put, in the Oxford bullet: "Beside the
Bishops' it is Oxford that has most Ands more (19 in a hundred over its seven books, against 7 over
Westminster's twelve): it put And where the Bishops' had none 536 times."

**M5. "That agrees with the 88 in a hundred" sets two unlike things side by side.** Westcott's seven-eighths
is of the places in Isaiah 53 where the Authorised Version varies. The page's 88 is of all Oxford's verses,
those where the three Bibles agree among them. The like count here (mine; `s115/trace115c.out`): where
Oxford's first word is not the Bishops', it is Geneva's 79 times in a hundred (990 verses); in Isaiah 73
(180 verses). Put instead: "The like count here, for the first word: where Oxford's is not the Bishops', it
is Geneva's 79 times in a hundred."

### Minor

1. **Five figures a unit out, each from rounding a printed figure a second time; and three that cannot be
   told** (`s115/alt115.out`; `s115/trace115.out`, parts 1 and 2).
   - The alt text: Joshua 81 should be 80 (388 of 482 is 80.498); 1 Chronicles, the Bishops', 65 should be 64
     (327 of 507 is 64.497). The fold's table has both right.
   - The fold's table of books: Isaiah, King James, 62 should be 63 (232 of 371 is 62.53). The alt text has
     it right.
   - The table of pairs of books: 2 Kings with Jeremiah, Coverdale, 44 should be 45 (44.53).
   - "Leaving out any one of the groups, it runs from 4.4 to 6.7": `after_kjv.out` has +0.0449, which is 4.5.
   - Three range ends are rounded from a printed figure ending in 5 (1.35, -0.95, -9.65, given as 1.4, -1.0,
     -9.7). Four decimals cannot say which way they go. Take them from the unrounded figures.
2. **"Much of that lies in the lists of names in 1 Chronicles."** True between Kings and Chronicles: all of
   it (+0.106 becomes -0.017). For the 18 in a hundred the sentence follows, about a quarter: without those
   chapters the Bishops' less Geneva in 1 Chronicles is +0.124, not -0.116, and Westminster's twelve less
   Cambridge's five comes to about +0.135 (my arithmetic from `s114/attack114.out`, parts A and E); among
   story-telling verses it is still 10. Put instead: "Between Kings and Chronicles all of it lies in the
   lists of names in 1 Chronicles ...".
3. **"I wrote down what I expected before comparing any verses"** (summary). Geneva's and Coverdale's verses
   had been compared; the fold says it rightly. Put "any King James verses".
4. **"Geneva had already brought them to 13."** Geneva is the older book (1560; the Bishops' 1568). Put
   "Geneva already had them 13 apart".
5. **The example.** It was picked: it is one of five pairs of Kings with Chronicles with the very same
   lemmas where Geneva has the same words in both verses, and the King James differs in all five
   (`s113/attack113.out`, part G). Say so. "The Hebrew is the same word for word" is right: 21 words, the
   same lemmas and parsing, one word spelt with a letter more (`s115/trace115.out`, part 6). "Each company
   kept what the Bishops' Bible had in its own book" is right of Kings and half right of Chronicles, which
   kept the turn of the sentence and changed words inside it ("Ease" for "Abate", "returne answere to"). Put
   "Here each company kept the turn of the Bishops' sentence in its own book."
6. **"Would a single company have levelled the two verses? One pair of books cannot say."** There is a
   little to say, from S1: one company kept 45 in a hundred of the Bishops' differing words in its two-book
   pairs, two companies 43 in Kings with Chronicles (mine). It is 70 pairs, and the sentence may stand.
7. **"The first two are for story-telling verses"**, but 155 and 130 in the second bullet are over all 1,494
   verses of the five histories (`after_begin2.out`, part 5). Say so there.
8. **The alt text's three general sentences.** Cambridge: Job lies 7 above Geneva and Ecclesiastes 21 below,
   so "on Geneva or a little below" needs "but for Job and Ecclesiastes". Oxford: in Amos the King James is
   below Geneva and level with the Bishops', so "a few points above Geneva and the Bishops' far lower" needs
   "but for Amos".
9. **"With other seeds for the draws they end just below."** In most: by seed the low end runs from -0.0051
   to +0.0015 and from -0.0036 to +0.0025 (`after5_kjv.out`, part 16). Put "in most they end just below".
10. **"Which is why those two stand so far apart in it."** Not tested. Put "which may be why".
11. **Two small things about sources.** The article of 1886 is signed at its end in the scanned text ("A. F.
    KirKPATRICK." after the running heads of pages 64 and 66, with no other article's heading between), so
    "the page is unsigned there" can be "the article is signed at its end". And "(CC0)" for the 1611 file: the
    readme in `~/kjv/scout/` says its makers' work "is placed in the public domain"; I did not find the
    words CC0 for it.

## 3. Are the earlier findings told where a reader meets them?

| finding | where | told rightly? |
|---|---|---|
| report 2, S1 (two ranges at nought) | fold on the repeats; nothing in the story calls either clear | yes (minor 9) |
| report 2, S2 (the plain means beside Geneva) | fold on the repeats, first bullet | yes |
| report 2, M1 (all of it is Kings with Chronicles) | summary; story, first bullet | yes |
| report 2, M2 (the Bishops' has the gap) | summary; story; "What this does not show"; last fold | too strongly: S1 above |
| report 2, M3 (the figure moves with the Bibles beside it) | fold on the repeats | yes |
| report 2, M4 (three passages; two cuts) | fold on the repeats | yes |
| report 3, S1 (what had been seen) | cautions; story; fold; the note beside the sheet | yes |
| report 3, S2 (the Bishops' passes three lines) | summary; story | yes, but for minor 2 |
| report 3, M1 (whose And) | "What the three companies did" | yes, but for M1 and M4 above |
| report 3, M2 (a gap inside Westminster) | summary; fourth bullet; "What this does not show" | yes, but for M3 above |
| report 3, M3 (B4's count) | fold; the story gives no "1 in 6,188" | yes |
| report 3, M4 (the lists; B2) | caption; story; fold | yes |

The note beside the second sheet (`begin/notes-after-sealing.md`) says what my S1 said and no more.

## 4. The picture

- **It is what its record says.** The record's 27 rows are the 27 books of `score_begin.out` with 40 units
  or more, the same figures to one decimal (compared by program, `s115/alt115.out`, last line).
  The picture I looked at has those 27 rows in three groups, the blue dot, orange dot and ring where the
  record puts them, and the scale from 0 to 100. It is drawn from the sealed output, as the page says.
- **The caption** says more than the picture in one phrase (M1: "sits with the Bishops'"). The rest is
  right, and its three cautions (Ecclesiastes 42, Ezra 100, the lists of 1 Chronicles) are the right ones.
- **The alt text** has two figures a unit out (minor 1) and two general sentences that want an exception
  each (minor 8). Its other 79 figures are the counts rounded.

## 5. What a reader should have and has not

1. The count of whose the differing words are, or at least the fold's "about a third" joined to the story's
   "mostly" (S1).
2. The figure that makes "Kings leans to the Bishops'" true: 63 against 33 (S2), and the sizes of the cases
   it rests on. The smaller case in Kings is 52 verses.
3. How many story-telling verses there are: 6,031 of the 11,588; 727 in Kings and 505 in Chronicles
   (`after_begin2.out`, first line; `s114/attack114c.out`, part 1). The page's strongest evidence stands on
   them and gives no count.
4. That beside the Bishops' it is Oxford that added most (M4).
5. The two things from the searcher's report (M2).
6. That in plain averages Kings with Chronicles is no further apart in the King James than one company's
   repeats inside one book (21.4 words in a hundred against 21.9; `score_kjv.out`, lines 4 and 7). The story
   gives 20 and 32 for all pairs and a reader may think two companies' pairs stand out in the plain figure.
   They do not.
7. That the example was picked, and from how many (minor 5).

## 6. What I did not check

- The phone pictures and how the page reads on a phone: the other reader has that.
- The build beyond its assertions: I read `page_kjv.py` for what it asserts and did not run it.
- The searcher's quotations beyond the two passages in your files; the searcher's own search; anything on
  the web.
- Moulton on who revised which book of the Bishops' and on Tyndale's and Coverdale's parts: I traced the
  five phrases the page quotes, not the lists.
- My counts for S1, S2 and M5 have no made-up worlds behind them and were made once, today, knowing the
  result. The split into the Bishops', Geneva's and new words is rough in the way S1 says.
- Style, and the length of the page.

## Files

`s115/page115.txt` (the page as text, as I read it); `trace115.py`, `trace115b.py`, `trace115c.py` and their
`.out` files; `alt115.out`; `start115.sha` and `end115.sha` (your files at my start and finish). Copies with
this report in `s115/rep/`.
