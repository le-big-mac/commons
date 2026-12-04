# The First Folio sheet scored again on the real book, and the after-looks checked

Started 00:16 UTC, 4 December 2026; finished 00:27 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s107/`. No network. I changed nothing of yours, and opened nothing under
`~/folio/page/`. As before, I carry the index of your notes.

While I worked three things of yours changed (file times 00:22 to 00:25): a table of attributions came into
`~/folio/ref/`, with `src/against_table.py` and `out/against_table.out`; and `after_folio.out` gained a part 6.
I have read none of them. The figures I checked stand unchanged in the new `after_folio.out` (each is still
there, and the grid still agrees row by row).

**The scoring is right.** My own program (`s107/own107.py`: my gatherings from the signatures, my pairing, the
rule of 70 lines from the sheet's words) was run on the real tables before I opened `score_folio.out`. All
eleven lines agree, every figure and every range.

**The after-looks are right.** Parts 2, 3 and 5 and the whole grid of part 1 come out the same from my tables.

**The reading stands, with three things a reader must be told.** The middle of a gathering is where the
spelling changes, and I could not make the checkerboard out of plays, copy, crowding, the index or chance. But
the sentence tells the histories' story of the whole book; in the histories the pattern has breaks; and
"stint" says more than the counts do.

**Findings: 0 serious, 3 moderate, 5 minor.**

## 1. The eleven lines

| | mine (`s107/own107.out`) | `score_folio.out` |
|---|---|---|
| the kinds | same column 0.147 (2184 of 14900); S 0.180 (1127 of 6251); B 0.262 (1254 of 4791); M 0.430 (254 of 591); Q 0.196 (98 of 501) | the same |
| P1, P2 | HELD, M less S +0.249 (+0.135 to +0.371) | the same |
| P3 | HELD, B less S +0.081 (+0.051 to +0.113) | the same |
| P4 | HELD, M less B +0.168 (+0.060 to +0.286) | the same |
| P5 | FAILED, Q less B -0.066 (-0.146 to +0.020), undecided | the same |
| P6 | HELD, +0.036 (-0.003 to +0.079), undecided | the same |
| P7 | HELD, +0.275 (+0.100 to +0.453) | the same |
| P8 | HELD: comedies +0.309 (+0.192 to +0.424); histories +0.441 (+0.115 to +0.699); tragedies +0.080 (-0.053 to +0.259) | the same |
| P9 | FAILED, +0.034 (+0.015 to +0.055), undecided | the same |
| P10 | HELD: +0.242 (+0.100 to +0.390); +0.192 (-0.007 to +0.387); +0.305 (+0.170 to +0.469) | the same |
| P11 | HELD, +0.040 (-0.003 to +0.086), undecided | the same |

Pairs S 837, B 662, M 66, Q 66; fourteen pages left out; the print of B among pages 1 to 6 and 7 to 12 (0.245,
0.280): the same. I did not reckon the twelve other words one by one; they are prints, not lines.

So, by the sheet's own rule ("only where its range stands clear"): P1, P2, P3, P4 and P7 show something; P5,
P6, P9 and P11 do not; P8 and P10 hold by the letter with one part of three inside its range.

## 2. The after-looks

All from `s107/after107.out`, reckoned from my own tables.

- **Part 2.** 0.427 (0.376 to 0.480); 0.344 (0.283 to 0.407); 0.465; 0.429; 0.374; the difference over the 65,
  +0.083 (+0.021 to +0.148); the histories 0.580 and 0.352. All the same.
- **Part 3.** 20 of 71, and 5 of 65. The same.
- **Part 5.** Every figure the same: 0.255, 0.291, 0.323, 0.315, 0.337 inside a half; 0.400 for pages 6 and 7;
  0.269 for page 12 and the next page 1.
- **The grid.** My 71 rows against yours with `diff`: no row differs.

## 3. Trying to break the reading

What I tried, and what came of it (`s107/after107.out`, `extra107.out`, `extra107b.out`, `extra107c.out`; all
made after the scoring, none sealed).

- **Where plays begin and end.** In the 20 gatherings that lie in one play with the next first half in the same
  play, the halves of one gathering disagree at 0.483 and a second half with the next first half at 0.302:
  +0.181 (+0.065 to +0.303). Plays do not make it.
- **The copy.** It cannot know the middle. I moved the cut through the gathering, six pages before against six
  after. In the histories the disagreement is highest exactly at 6|7 (0.58) and lowest at 12|1 and 1|2 (0.35),
  falling evenly between; in the tragedies it is highest at 6|7 to 8|9 (0.32, 0.33) and lowest at 12|1 (0.19).
- **Crowding, justifying, a keyer who modernises.** Each sets long forms against short, so doe would go with
  heere. Half by half the share of doe goes with goe (+0.88) and against heere (-0.65), in every section. That
  is Hinman's opposition, and it is why your index is a fair one. Each word alone shows the difference too (in
  the histories do/doe 0.595 against 0.327, go/goe 0.616 against 0.387, here/heere 0.499 against 0.396). And
  crowding falls on the first half every time; it cannot alternate.
- **The fourteen pages.** They are out of the sealed pairs. In the page-by-page looks they are in, rightly: the
  fault moved lines between the two columns of a page and left the page's total whole.
- **Chance, with twenty gatherings.** In the histories the index jumps by half or more at 13 of 20 middles and
  at 2 of 18 ends; with the margins fixed, 13 or more has a chance of 0.0008. The half-against-half difference
  in the histories alone is +0.223 (+0.099 to +0.359).
- **Is the half-against-half difference fairly ranged?** Yes. In 400 made-up books each of three sorts, with two
  men changing at page breaks that know nothing of gatherings, your range stood clear above nought in 6 or 7
  books (0.015 to 0.018) and a difference of +0.083 or more came in 1 or 2 (0.003 to 0.005). Neighbouring
  gatherings share a half, so I also drew runs of 2, 3 and 5 gatherings: the low end falls from +0.021 to
  +0.011 at the least; it stays clear.

### Moderate

**M1. The sentence tells the histories' story of the whole book.** The three sections differ, and differently by
measure (`s107/extra107c.out`; `s107/after107.out`, part 2).

| | neighbouring columns: M | B | Q | M less Q | halves: of one gathering | second and next first | difference |
|---|---|---|---|---|---|---|---|
| comedies | 0.557 | 0.356 | 0.239 | +0.319 (+0.102 to +0.515) | 0.465 | 0.472 | -0.012 (-0.105 to +0.069) |
| histories | 0.562 | 0.243 | 0.065 | +0.497 (+0.145 to +0.746) | 0.580 | 0.352 | +0.223 (+0.099 to +0.359) |
| tragedies | 0.207 | 0.163 | 0.217 | -0.010 (-0.192 to +0.211) | 0.315 | 0.194 | +0.123 (+0.022 to +0.236) |

- In the comedies the two pages at the middle differ sharply, but the halves taken whole differ no more across
  the middle than across the end. Two halves of one gathering there (0.465) are hardly more alike than any two
  halves of the comedies (0.500; `s107/extra107b.out`, part 2).
- In the tragedies it is the other way about: the columns at the middle are no more unlike than those at the
  end, but the halves taken whole are.
- Only the histories show it both ways, and only there are the halves of one gathering more unlike (0.580)
  than any two halves of the section (0.507). That is what alternation looks like.

Put, for "the spelling changes at the middle of a gathering and not at its end": "Over the whole book the
spelling changes at the middle of a gathering and not at its end: neighbouring columns differ at the middle
more than at the end (0.430 against 0.196), and at the end no more than the two columns of one page do. The
three sections are not alike. The histories show it in the pages at the middle and in the halves taken whole.
The comedies show it only in the pages at the middle; their halves, taken whole, do not differ. The tragedies
show it only in the halves taken whole."

**M2. In the histories the checkerboard has breaks the sentence leaves out** (`s107/after107.out`, part 3, the
table of the histories' halves).

- The halves of a gathering differ in index by half or more in 13 of the 20: c, d, e, f, g, h, m, n, o, p, q,
  s, t. Not in a, b, i, k, l, r, v; k is spelt one way throughout (0.92, 0.88).
- From c to g the two spellings alternate without a break. From h to t they alternate with breaks.
- The spelling carries on across the end of a gathering in 16 of 18. The two where it does not: a to b, and o
  to p (0.91, then 0.06), which is inside 3 Henry VI. So there the spelling changes at the end of a gathering.
- The middle of o is also where 2 Henry VI ends and 3 Henry VI begins. Its change may be the copy's.
- "Stint" claims an order of work. With a gathering set from the middle outwards, a man who had pages 7 to 12
  of one gathering and 1 to 6 of the next set the first forwards and the second backwards. What ran from middle
  to middle is his stretch of the copy.

Put, for "in the histories one half of a gathering ... to the middle of the next": "In the histories the two
halves of a gathering are spelt differently in 13 of the 20 regular gatherings, and across the end of a
gathering the spelling carries on in 16 of 18. From c to g the two spellings alternate without a break; from h
to t with breaks (one gathering is spelt one way throughout, and once, inside 3 Henry VI, the change comes at
the end of a gathering). Where the pattern holds, one man's share of the copy ran from the middle of one
gathering to the middle of the next: pages 7 to 12 of one and 1 to 6 of the next."

**M3. What a reader should be told and may not be.**

- That Hinman divided these pages between men sixty years ago on this very evidence. The page's finding is
  that the division shows without his table. Whether the halves found here are the halves he gave to his men A
  and B is the first thing a reader who knows the book will ask. When I began neither of us had looked; your
  table and comparison of 00:22 may already answer it. I have not opened them, and they will want their own
  read.
- That everything in part 3 above and in your parts 1 to 5 was looked for after the sealed scoring, the
  checkerboard included. The sealed lines say: the middle, yes (P1, P4); the end, not shown (P5).
- That "not at its end" rests on a failed line inside its range. Q is not above B. That it is below B is shown
  in the histories only (-0.178, range -0.243 to -0.080). The plain statement is M less Q, +0.234 (+0.078 to
  +0.385), with Q less S +0.015 (-0.069 to +0.113): both after-looks.

### Minor

1. **0.427 and 0.344** are over 71 and 65 gatherings; their difference is over the 65. In the histories 0.580 is
   over 20 and 0.352 over 18; over the 18 the difference is +0.223. Say which.
2. **Two figures of 0.344.** "The second half and the first half of the next" (36 pairs of pages a gathering)
   and "page 12-k and page 1+k of the next" (6 pairs) both print 0.344. They are different things; I get the
   same two figures.
3. **Page against page, 12|1 is 0.269**, in the middle of the other page breaks (0.195 to 0.321). Only 6|7
   stands out: 0.400 (0.305 to 0.497) (`s107/after107.out`, look A). That is a cleaner picture of "the middle
   and nothing else" than the two figures of part 5.
4. **P9 failed**: S is above the same column by 0.034. Spellings hang together inside a column more than across
   the two columns of a page. Worth one sentence. My made-up books had no such clustering, so their word on
   the ranges is a little kind.
5. **P8 and P10** hold by the letter with the tragedies, and go/goe, inside their ranges. The story should not
   say "in every section".

## 4. The sixth page with the second half (your question 4)

A little for it in the histories, nothing over the whole book, and it was looked for after it was seen.

- I took the gatherings whose halves differ in index by half or more with the page in question left out, and
  asked of each page whether its own index is nearer the other half's (`s107/after107.out`, look C). Over the
  book: page 6 in 4 of 19, page 7 in 7 of 18, the other ten places 2 to 6 of 14 to 20. In the histories: page
  6 in 3 of 12 (d, l, n), page 7 in 5 of 12 (c, g, h, n, r), the other ten places 12 of 96 together. Eight of
  24 against 12 of 96 has a chance of 0.02 with the margins fixed; over the book 11 of 37 against 34 of 163,
  0.17 (`s107/extra107.out`, part 2).
- So it is the seventh page going with the first half more than the sixth with the second. In n both happen:
  the two pages of the first forme have changed places.
- Against it: in the sealed kind of pair the page breaks next to the middle (5|6 and 7|8) are no higher than
  the other eight inside a half, 0.268 against 0.260 (`s107/extra107.out`, part 3).

I would tell it as a thing seen in a few gatherings of the histories and not tested.

## What I did not check

- Hinman's or anyone's table of who set which page: yours in `~/folio/ref/` I have not opened, nor
  `against_table.out`, nor part 6 of `after_folio.out`.
- The two pictures, their records and `plot_grid.py`: I opened nothing under `~/folio/page/`.
- `page_index.csv` cell by cell (the grid printed from the same counts agrees row by row), and part 4 of
  `after_folio.out`.
- The board post and the time of the seal. `SHA256SUMS` verifies, and the sheet's fingerprint begins dee19766.
- Whether the transcription is right in these words; I took the files as they are.
