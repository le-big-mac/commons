# Design read of the follow-up Folio sheet (which other spellings go with the two hands), before sealing

Started 05:01 UTC, 4 December 2026; finished 05:24 UTC (both from `date -u`). One read.
Working folder `~/night/check/s109/`. No network. I changed nothing of yours. As before, I carry the index of
your notes.

**The hard rule, as I kept it.** I did not run `score_more.py` on `~/folio/out`. Of the 96 pairs I counted no
spelling by place. For my made-up books I took where each pair's tokens stand, both forms booked together, from
your made-up book `fake/copy`; each pair's whole-book share from `candidates.tsv` and totals your dry run
prints; and Hinman's three words by half from the real table, which you allow. Every spelling of the pairs in
my books is made up.

**Would I seal it? After four mends, yes.** The program reckons what the sheet says, to the last figure. Beta
has no bias, the swapping counts false clears rightly, and "twice the mean" is a fair bar. But one form stands
in three pairs and the program gives it to one; R13 is passed by every book in which nothing is there; three
pairs are kin of words already known; and "Not seen" is not quite true of the dry runs.

**Findings: 0 serious, 4 moderate, 8 minor.**

## 1. The measure

**The program is the sheet.** I wrote x, d, the weights, the slope with its intercept, the ranges, the pooled
class slope, the swapping and the one-play gatherings again from the sheet's words (`s109/more109.py`) and ran
it on your made-up book `men`. All 97 pair lines agree with `dry-men.out` (tokens, gatherings, beta, range,
star), all ten class lines, the swapping (mean 7.0, most 23, four lots with 16 or more), and the one-play line
(43; 15 of 16) (`s109/own-men.out`). To agree I had to book a shared form as your program does (M1).

**No bias when a pair takes no notice.** A slope of noise on a noisy x is still nought on average, and the
three words and the pair are different tokens. In 150 made-up books each of three sorts (each token by itself;
each play with its own preference; stints that run through the book and know nothing of x) the clear pairs
fall above and below nought about equally (`s109/sim109.out`, part 1, "R12": 0.39 to 0.49 of books have more
above, ties counting against). When a pair does go with the hands, x's own noise takes about 4 in 100 off the
slope (0.96 for a true 1.00; part 2).

**The swapping gives the right count, a little on the safe side.** In those books 5.7 to 5.9 pairs of 86 stood
clear, and the swapping said 6.3 to 6.4. Swapping the sign of x is the right thing to swap. It runs on 300
draws a lot where the scoring uses 1,000, which is why it reads a little high; say so in the sheet (minor 3).

## 2. Findings

### Moderate

**M1. One form stands in three pairs, and the program gives all its tokens to the last.** "beene" is in
been/beene, bene/beene and beene/bin. `folio.py` keys its table by form, so the later pair overwrites the
earlier: been/beene and bene/beene are counted with no second form at all (your dry run prints them "62 0" and
"72 0"). They come out too thin, by luck; and they sit in the pooled classes e2 and ee as dead weight with d
of nought. Do instead: strike been/beene and bene/beene (they are one word in four spellings with bin, and
beene/bin has it), and say 94 pairs. Or, if you keep them, book a shared form to every pair that has it; then
the dry runs must be run again.

**M2. R13 is passed when nothing is there.** In all three sorts of made-up book every pair that stood clear
kept its sign on the one-play gatherings, and R13 held in 99 to 100 books in 100 (`s109/sim109.out`, part 1).
It is built in: the 43 one-play gatherings hold 14 of the 20 divided gatherings and two thirds of the spread
of x, so a slope that stands clear on all 71 has that sign on the 43 nearly always. The slopes on the 28
two-play gatherings agree in sign with those on the 43 almost as surely (0.90 of clear pairs), so that will
not serve either. What does tell (`s109/r13.out`): of the pairs that stand clear on all 71, how many also stand
clear on the 43 alone. Where nothing goes with the hands it is 35 in 100 of them, and half or more in 26 books
in 100. Where fifteen pairs go with the hands it is 67 to 71 in 100, and half or more in 94 to 100 books in
100. Put, for R13: "Of the pairs that stand clear on all 71 gatherings, half or more also stand clear, with the
same sign, on the 43 that lie wholly in one play (where the copy cannot change in the middle)." And for the
last item of "What would count": "R13 failing: much of what moves with the three words does so only in
gatherings where one play ends and another begins; that part may be the copy's."

**M3. Three pairs are kin of words already known, and one of them is kin of the three words.**

- does/do's is do/doe in a token of its own: "does" is doe with an s, "do's" is do with one. Whole book: does
  148, do's 155, doe's 13. It is as much a check of the instrument as here's/heere's, and better filled.
- he's/hee's and she's/shee's are he/hee and she/shee in a token of their own. They stand in the class "ee
  against ea or ie", which they are not.
- wee'l/wee'le is not kin: both forms have wee, and what changes is the final e.

It matters for the counts: if the swapping reads as in my books, R2's bar will be about 13 pairs, and three kin
that follow their words could carry it. Do instead: put does/do's with the kin of the three words, and
he's/hee's and she's/shee's in a second kin list; report them as checks and leave them out of R2, R3, R11 and
R12, as the program already leaves out here's/heere's.

**M4. "Not seen" is not quite true of the dry runs.** `fake.py` makes up the spelling of the first sheet's
fifteen words only. Of the 96 pairs, twelve are made up in your made-up books and 84 keep their real
spellings in their real places. So `dry-men.out` and `dry-copy.out` reckoned the real d of those 84 pairs by
half, and print their slopes on a made-up x with ranges. Those prints say how widely each pair's d scatters
and nothing of how it goes with the real halves; the rule is kept in substance. But the sheet should say it.
Put, under "Seen", after the dry runs: "The made-up books keep the real spellings of 84 of the pairs, so the
dry runs reckoned their real change from half to half and printed its slope on a made-up x. Those prints tell
how much each pair scatters, and nothing of the real hands." And for "Not seen": "any count by place of any of
the 96 pairs set beside the real halves, but the twelve prints named above".

### Minor

1. **R12's gloss, "the longer speller".** The second form is not always the longer: bin, farwell, dye, do's,
   prythee, show. Put "the doe-goe-here hand has more of the forms I call marked".
2. **R11** counts "both forms 100 times or more" in the regular gatherings (23 such pairs in the dry run). Say
   "in the regular gatherings".
3. **The swapping** is 100 lots of 300 draws. The sheet names 1,000 draws for ranges and no figure here.
4. **"Wholly in one play" (43).** Z and hh are wholly in one play but for a blank page that the files give to
   the next play. Harmless, and on the safe side; say "43 by the files".
5. **The slopes are mostly the histories'.** Of the 20 gatherings where x is 0.5 or more, 13 are histories, and
   the histories hold 56 in 100 of the spread of x. A pair that is common in the histories and rare elsewhere
   is judged almost wholly there. Print beside each clear pair its slope on the histories alone, and tell the
   reader.
6. **Pairs that are two words in part.** deare/deere (the beast is among the deere), son/sonne (the sun is
   often sonne), madam/madame (the French scenes). I would keep them: they add scatter, not a lean.
7. **R9 and R10 predict "not clear"** for a pooled class. That holds too when pairs inside the class pull
   opposite ways. Print, beside each pooled slope, how many of the class's pairs stand clear and with which
   sign, so that "not clear" is not read as "none".
8. **"Beta +1: wholly with the hand."** The hands' own x is about 0.9 at most, and x's noise takes 4 in 100
   off, so a pair wholly with a hand comes out a little over 1. Say "about +1".

## 3. What else could make d go with x

- **The copy at a play's end.** It would have to change in step with the sign of x in the few divided
  gatherings that hold two plays (6 of the 20). That is chance alignment, and the swapping already counts it:
  in my books where each play has its own preference the false clears are as few as elsewhere (5.7 of 86). The
  one-play variant is the right guard, once R13 asks what M2 gives it.
- **Verse against prose.** It moves d only if it also moves x, and the three words lean little by kind of
  line. Cheap guard: the clear pairs again on verse lines alone, as a print.
- **Crowding.** A crowding that is the same in every first half is the intercept's. One that varies moves doe
  and goe one way and here the other, so it hardly moves x. And in the histories the two hands take the first
  half in turn, so crowding does not ride on a hand.
- **Pairs that are not one word.** I would strike two (M1) and move three (M3). Of the 37 left out I would
  bring none back.
- **Left out by the rule and worth adding by hand**, on whole-book totals: deuill/diuell (62, 140),
  sirra/sirrah (59, 51), power/powre (284, 43). Yours to choose; heart/hart (899, 73) is two words in part.

## 4. The lines

- **R1.** Tests what it says. The pair has 174 tokens in 26 gatherings, 5 of them divided. If it follows the
  hands at strength 1.0, 0.8 or 0.5 the line holds in 95, 80 or 39 books in 100 (`s109/sim109.out`, the last
  lines). 0.60 is fair.
- **R2.** A fair bar. Books with no hand-linked pair pass it 1 time in 150, 1 in 150 and 6 in 150 (0.007,
  0.007, 0.040), by sort.
- **R3.** No such book reached 20; the most was 18.
- **R4, R5, R6.** As worded. Last night's print put has/ha's far out at the middle, so R4 at 0.60 is cautious,
  not given.
- **R7, R9, R10.** Fair as worded: the pooled ranges are narrow (about 0.05 either way for the big classes in
  the dry run), so "small" and "not clear" are real bets. See minor 7.
- **R8, R11, R12.** As worded, with minors 1 and 2.
- **R13.** Given (M2).

## 5. Power

One pair with both forms equally common, standing where real pairs of about that size stand, the hands as the
real halves' index, x drawn again with its own noise; 300 made-up books a cell; the chance that the pair stands
clear (`s109/sim109.out`, part 2).

| tokens | gatherings with tokens in both halves | strength 0.3 | 0.5 | 0.8 | 1.0 |
|---|---|---|---|---|---|
| about 100 | 12 in the middle; only 5 of 12 such pairs reach 15 and are scored | 0.19 | 0.37 | 0.75 | 0.93 |
| about 300 | 48 | 0.41 | 0.79 | 0.99 | 1.00 |
| about 1,000 | 67 | 0.90 | 1.00 | 1.00 | 1.00 |
| about 3,000 | 71 | 0.99 | 1.00 | 1.00 | 1.00 |

In short: at 300 tokens a habit of half strength is caught four times in five; at 100 tokens most pairs are
too thin to be scored at all, and those that are need a strength near 0.8. A pair with one form much rarer
than the other cannot reach a high beta whatever the hands do; for those the table is too kind in strength and
too hard in noise.

## 6. The five questions, briefly

1. **The measure.** The program is the sheet. No bias. The swapping is right. M1 is its one fault.
2. **What else.** Nothing I can find that the intercept, the swapping and a mended R13 do not meet. The kin
   are M3.
3. **The lines.** R13 is given. R2's bar is fair. The rest test what they say.
4. **Power.** The table.
5. **Seal?** After M1 to M4.

## What I did not check

- Any spelling of the 96 pairs by place in the real book.
- `candidates.py` beyond its output: I compared `candidates.tsv` with the kept and left-out lists (129 made by
  rule; 89 kept, 37 left out, the three words; eight added by hand; none unaccounted).
- Whether each kept pair is one word, beyond my own reading of the list.
- A null with men other than the two hands changing at the middles of gatherings; my three sorts of book do
  not have it.
- The literature and style, not asked.
