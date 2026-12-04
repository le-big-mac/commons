# Design read of the First Folio sheet, before sealing

Started 23:40 UTC, 3 December 2026; finished 23:57 UTC (both from `date -u`). One read.
Working folder `~/night/check/s106/`. No network. I changed nothing of yours.

**The hard rule, as I kept it.** I did not run `score_folio.py` on `~/folio/out`. No program of mine reads the
text field of the real `lines.tsv`: those that open it split off fields 1 to 5 and stop. Where the words stand
(not how they are spelt) I took from your made-up book `fake/copy`. Of the TEI files I read tags, and one header.
As before, I carry the index of your notes.

**Would I seal it? After four mends, yes.** The gatherings are right. The program reckons the ten lines as the
sheet words them. The ranges are fair. But only one of the ten lines (P4) speaks to the halves of a gathering,
"What would count" leans on one that does not (P5), the made-up book with two men is not what the sheet says it
is, and the void rule sits on a number that is already known.

**Findings: 0 serious, 4 moderate, 6 minor.**

## 1. The gatherings: right

Checked three ways (`s106/struct106.out`).

- **By the signatures.** Of the 216 "signatures" in `pages.tsv` one is a stray dash (Titus, image 656). The other
  215 all stand on a first, third or fifth page of a gathering of `quires()` (a seventh too in the histories'
  gg): 213 on the very page their leaf number names, and two second leaves that the files number 3. The letters
  agree but for misprints of the book or the files (Aa3 for a3, l3 for m3, x for xx and the like). My own
  reckoning, a gathering beginning at every bare signature, gives your 77 starts but for two that carry none: A
  (image 21) and the first leaves of Troilus (589).
- **By the collation.** The files' own header prints Hinman's formula: A to 2B in sixes, 2C in two leaves; a to
  g in sixes, gg in eight, h to v in sixes, x in four; two single leaves, two gatherings in sixes signed with
  paragraph marks and a single leaf; aa to ff in sixes, gg in two, Gg and hh in sixes, kk to bbb in sixes. That
  is your list: Cc 4 pages, gg 16, x 8, Troilus 4 and 2, gg 4, and 71 in sixes. It is also what I know of the
  book: Romeo ends on the first page of Gg and Timon begins on its second, which is where the files put them
  (images 695 and 696).
- **By the pages.** Each play's pages run on to the next play's first image with no gap but two blank pages (324,
  618). The five image numbers that are slips are slips: in each the printed page number agrees with your rule
  (the list of them in the same output; 105 + 87 - 85 = 107 for the first, and so on).

The middle is between the sixth and seventh pages: leaves 1 to 3 are pages 1 to 6, as the signatures on pages 1,
3 and 5 show. Those two pages are the two pages of one forme (the inner forme of the innermost sheet, the first
set). They are the only neighbouring pages in a gathering that share a forme. That matters below. The six
irregular gatherings are rightly set apart. 68 of the 71 middles lie inside one play; the other three (O, o, cc)
fall between two plays (`s106/cols106.out`, part 5).

## 2. The measure against the lines

**The program does what the sheet says.** I wrote the ten lines again from the sheet's wording, with my own
gatherings and my own pairing (`s106/own106.py`), and ran it on your three made-up books. The ten verdict lines
come out the same as your `score.out`, word for word and range for range (`s106/own-copy.out`, `own-men.out`,
`own-page.out`). Pairs: S 851, B 684, M 68, Q 67.

**No bias between the kinds.** For two columns with one preference p the expected share is 2p(1-p) whatever the
counts, and the four kinds are all pairs of columns that follow one another in reading order, so drift cannot
favour one. In 400 made-up books each of three sorts that know nothing of halves the means of M less S, B less
S and M less B are within 0.003 of nought (`s106/sim106.out`, part 1: "copy", "copy drifting", "one man a
gathering"); so is Q less B in the two sorts where the end of a gathering means nothing.

**The ranges are fair, a little narrow.** In those books M less S stood clear of nought one way or the other in 6
to 7 books in 100, M less B in 6 to 8, Q less B in 6 to 7, where 5 would be exact. Booking Q to the earlier
gathering does no harm. The middle rests on 596 pairs of tokens in 60 gatherings; ten gatherings hold 45 in 100
of them, and it varies as 33 equal gatherings would (`s106/sim106.out`, the third line).

## 3. Findings

### Moderate

**M1. Nine of the ten lines do not speak to the halves, and "What would count" leans on one of them.**
From 400 made-up books of each sort (`s106/sim106.out`, parts 1 and 3; the figure in brackets is how often the
range stood clear above nought):

| the book | M less S | B less S | M less B | Q less B |
|---|---|---|---|---|
| two men by halves, a quarter of gatherings | +0.165 (0.93) | 0.000 (0.02) | +0.165 (0.93) | +0.323 (1.00) |
| the same two men keeping their halves | +0.168 (0.95) | 0.000 (0.04) | +0.168 (0.92) | +0.170 (0.91) |
| one man to a gathering, no sharing | 0.000 (0.03) | 0.000 (0.02) | 0.000 (0.03) | +0.326 (1.00) |
| one man to a forme | +0.001 (0.03) | +0.320 (1.00) | -0.319 (0.00) | +0.002 (0.06) |
| each page its own lean | +0.082 (0.77) | +0.083 (1.00) | -0.001 (0.03) | +0.001 (0.03) |
| crowding in pages 1 to 5 only | +0.015 (0.10) | +0.038 (0.90) | -0.023 (0.01) | +0.004 (0.03) |
| the copy alone | +0.001 (0.06) | 0.000 (0.02) | +0.001 (0.05) | 0.000 (0.03) |

- P1 holds clear in three books in four where each page merely leans its own way, and the mean there, +0.082,
  is over P2's limit. P6, P7, P8 and P10 are all M against S too.
- P5 holds always with one man to a gathering and no sharing at all. It is no part of the mark of two men at one
  forme.
- Only P4 (M above B) tells the halves. Nothing that goes page by page moves it; anything that goes by forme or
  by the day makes the middle more alike than other page breaks, not less.

Put, for the first item of "What would count": "P1 and P4 holding clear of their ranges: the two pages at the
middle of a gathering differ in spelling more than neighbouring pages do elsewhere. Those two pages are the two
halves of one forme, the only neighbours that share one. Whatever goes page by page (crowding, a keyer's habits,
men taking pages in turn) raises every page break alike and leaves P4 inside its range; whatever goes by forme
or by the day makes the middle more alike. Two men at one forme is what is left." And a new item: "P5 holding
says something else: that whoever ended a gathering was often not whoever began the next. One man to a
gathering would give it with no sharing." Do also: add a line on the wider words against B, so that P4 does not
stand alone: "P11. For the twelve other words taken together, M is higher than B."

**M2. The made-up book with two men has a quarter of its gatherings divided, not half.** `fake.py` draws a man
for each half of half the gatherings, and half of those draws give the same man twice. Read off the made-up
spellings: the halves have different men in 18 of 71 gatherings (`s106/men106.out`). With men who keep their
spelling nine times in ten a quarter divided gives 0.25 x 0.8 x 0.8 = 0.16; the book's +0.174 is that, within
its draw. And in that book the end of a gathering stands out twice as far as the middle (+0.342), because the
man who ends one is not the man who begins the next in 36 of 65; the sheet does not say so.

Put, under "Seen", for "one in which two men share half of the gatherings by their halves": "one in which two
men, each keeping his spelling nine times in ten, share a quarter of the gatherings by their halves (18 of 71)".
And after "(+0.174, range +0.088 to +0.271)": "and the end of a gathering more still (+0.342), since in that
book a new man begins the next gathering about half the time".

**M3. The void rule sits on a number that is already known, and the program does not hold it.** Which columns
hold a token of the three words is fixed by the book and can be read from any made-up book. Regular gatherings
with a token of the same word on both sides of the middle: 60. With a token of any of the three on both sides:
63 (`s106/mid106.out`). So the rule ("fewer than 60") is either idle or, on one reading, at its very limit; with
the pages of M4 left out the figures are 58 and 61 and it would void every line. `score_folio.py` has no such
test. Do instead: strike the section. Put under "Seen": "From the made-up books, which keep every word in its
place: 60 of the 71 regular gatherings have a token of one and the same word on both sides of their middle; the
middle rests on 596 pairs of tokens, 45 in 100 of them in ten gatherings. No line can be void."

**M4. On thirteen pages the files put lines of the second column in the first.** The files number the column
breaks, and `parse.py` trusts the numbers. On 840 pages they run 1, 2. On your thirteen pages with dialogue
before any break your rule is right: on twelve the lines before the break are 57 to 66, a column's worth, and
the thirteenth is an epilogue's one-column page. But on thirteen other pages of the regular gatherings the
break before the second column is numbered 1 again (3 pages), or is missing (1), or a third break numbered 1
follows the second (9), and one "column" then holds 77 to 130 lines of dialogue while the other has as few as
none (`s106/cb106.out`; `s106/cols106.out`, part 3). They are in Merry Wives (2), Love's Labour's (1), 1 Henry
IV (1), Henry VIII (4), Coriolanus (2) and Titus (3). Two of the 68 middles touch one (gatherings f and t).
This is noise, not a lean toward the middle: it moves lines between the two columns of one page. But it is a
fault of the reading that the sheet does not tell.

Do one of two things, and say which in the sheet. Either leave them and put under "Seen": "On thirteen pages
the files lack a true break before the second column, so one column holds 77 to 130 lines; two of the 68 middles
touch such a page." Or leave such pages out of every pair, by a rule that needs no spelling: "A page on which
the files give one column more than 70 lines of dialogue is left out of every pair." That rule takes fourteen
pages (the thirteen, and one with 71 lines under ordinary breaks) and leaves S 837, B 662, M 66, Q 66
(`s106/men106.out`, part 2); the dry runs are then to be run again. I would leave them out.

### Minor

1. **"216 printed signatures"** is 215 and a stray dash. Two second leaves (qq, tt) read "3" in the files; they
   stand where a 2 should and change nothing.
2. **The made-up book `page` is not crowding as a printing house would have it.** When a gathering is set from
   the middle outwards, the pages that must be made to fit a place already fixed are the first five; pages 6 to
   12 run on. My book of that sort raises B (+0.038, clear nine times in ten), leaves M beside S, and puts M
   below B. So crowding cannot give P4. Say in the sheet that `page` is "each page leaning its own way", and
   that crowding proper would show in the first halves only. A print, not a line, would tell them apart: B for
   page breaks among pages 1 to 6, and B among pages 7 to 12.
3. **P8 and P10** are verdicts over three parts and carry no "undecided" mark. Say that each part's range is
   printed and that the verdict is by the letter.
4. **P8's sections.** Troilus is counted with the tragedies. Say so.
5. **The transcription.** The header says a firm keyed the text and four people proofed it. If keying went page
   by page, a keyer's slips would go by page too. They would have to change a good share of the tokens to reach
   the sizes here (your book `page` shifts a page's preference by a quarter to raise a page break by 0.07), and
   even then they would raise B, M and Q together, as `page` does, never M above B.
6. **The date in the sheet's head** ("4 December, in the small hours") is ahead of the clock as I write. Take
   it from the clock at sealing.

## 4. Power (your question 4)

Two men by halves, the man of each gathering drawn afresh; 400 made-up books for each row (`s106/sim106.out`,
part 2). "Clear" is the whole range above nought.

| a man keeps his spelling | share of gatherings divided | mean M less S | P1 clear | P4 clear | both |
|---|---|---|---|---|---|
| 9 times in 10 | 0.05 | +0.032 | 0.13 | 0.12 | 0.10 |
| | 0.10 | +0.065 | 0.33 | 0.32 | 0.28 |
| | 0.15 | +0.097 | 0.63 | 0.58 | 0.56 |
| | 0.20 | +0.129 | 0.81 | 0.76 | 0.74 |
| | 0.27 (near your book's 0.25) | +0.174 | 0.96 | 0.95 | 0.95 |
| 8 times in 10 | 0.20 | +0.073 | 0.53 | 0.48 | 0.44 |
| | 0.27 | +0.097 | 0.71 | 0.68 | 0.64 |
| | 0.35 | +0.128 | 0.90 | 0.88 | 0.87 |
| 7 times in 10 | 0.35 | +0.057 | 0.48 | 0.46 | 0.41 |
| | 0.50 | +0.080 | 0.76 | 0.73 | 0.70 |
| 9 in 10, but every other token follows the copy | 0.27 | +0.044 | 0.32 | 0.29 | 0.26 |
| | 0.50 | +0.081 | 0.70 | 0.68 | 0.64 |

In short: P1 and P4 both stand clear about four times in five once M less S is about +0.13 (0.74 and 0.87 in
the table), and a little over half the time at about +0.10 (0.56 and 0.64). By the letter (above nought, range
or no range) P1 holds in 81 books in 100 even at a twentieth divided,
against 49 in the books that know nothing; so a bare "held" is worth little. Reckoning the middle against its
own gathering's pages first gives no more power (the last two columns of the output); I do not suggest it.

Put, for the last two sentences of "What would count": "The measure would show sharing by halves in a fifth of
the gatherings three times in four if the men kept their spellings nine times in ten, as in the made-up book,
and in a tenth one time in four. If they kept them eight times in ten it needs a third of the gatherings, and
at seven in ten it would miss a half one time in three. So all five lines inside their ranges would speak
against strong men sharing many gatherings, and against little else."

## 5. The five questions, briefly

1. **The gatherings.** Right, by the signatures, by the collation in the files' header and by the run of the
   pages. The middle is where you put it. The six irregular ones are rightly apart.
2. **The measure.** The program is the sheet. No bias between the kinds. Whole gatherings drawn again is a fair
   range for M and for Q, a little narrow.
3. **False positives.** For M above S: anything that goes by the page. For M above B: I can find nothing but
   two hands on the two pages of the first forme. The parser places the middle rightly everywhere; its one
   fault is M4. The transcription: minor 5. A better rival than `page` is made (minor 2); P4 tells every rival
   from two men by halves (the table under M1).
4. **Power.** Section 4.
5. **The sheet.** Wrong: the made-up book's share (M2); "216" (minor 1). Missing: M3's count, M4's pages, the
   end of a gathering in the made-up book (M2). No line's odds are on a thing the dry runs nearly give; but P1
   and P2 at 0.85 and 0.75 would hold for any page-wise cause. Seal after M1 to M4.

## What I did not check

- The fetch, the terms, and whether the 36 files are whole. The whole-book counts of the real spellings: I did
  not count them; their sums (3,627; 1,719; 2,086) are those of the made-up books.
- `parse.py` line by line against the files: I checked the pages, the columns' line counts, the break tags and
  which elements exist (no regularised reading stands beside the original; corrections and expansions are
  skipped as the sheet says). I did not look at the page images.
- `fake.py`'s books `copy` and `page` beyond their outputs.
- How the real men's stints lie, and how strong their habits were: I know Hinman's outline only. My made-up
  books give every token its own draw; real spellings cluster more, which would widen the real ranges.
- The literature, style, and any reading of the real spellings: not asked.
