# Design read of the King James sheet (can the companies be told apart where the Hebrew repeats?), before sealing

Started 10:42 UTC, 4 December 2026; finished 10:53 UTC (both from `date -u`). One read.
Working folder `~/night/check/s112/`. No network. I changed nothing of yours. As before, I carry the index of
your notes.

**The hard rule, as I kept it.** I did not run `score_kjv.py sealed`. No program of mine reads a King James
verse or a Bishops' verse; of the King James file I counted the references of its verses and nothing else. The
Hebrew, Geneva and Coverdale I used freely.

**Would I seal it? Not yet: after three mends.** The pairs are sound and the program reckons the thirteen lines
as worded. But the ranges are too narrow by a wide margin, "two companies" is always "two books", and the
placebo guards the wrong side and is nearly given. All three can be mended from the Hebrew, Geneva and
Coverdale alone.

**Findings: 1 serious, 3 moderate, 6 minor.**

## 1. Findings

### Serious

**S1. Pairs of chapters drawn again give ranges that are much too narrow.** A parallel passage runs over
several pairs of chapters, and what the model leaves over hangs together across them.

- Of the 213 pairs of chapters, 161 share a chapter with another. They fall into 80 groups; the largest has 50
  pairs of chapters and 145 pairs of verses (Kings with Chronicles, Kings and Isaiah)
  (`s112/heb112.out`, part 3).
- In Geneva given Coverdale, what is left over of two pairs of verses agrees at +0.26 inside one pair of
  chapters and at +0.09 across two pairs of chapters of one group (`s112/eng112.out`, part 5).
- I made up targets with nothing planted: Geneva, plus what Coverdale leaves of Geneva given a sign by lot
  group by group, so that the scatter is the real one and hangs together as the real does. With pairs of
  chapters drawn again, c stood clear of nought one way or the other in 19 targets of 100 for K1 and 36 of 100
  for K3, where 5 is asked. With the 80 groups drawn again it was 7 and 10 (part 6).
- Geneva's own c, by your recipe -0.048 (-0.085 to -0.007), is -0.048 (-0.095 to +0.008) by groups.

Do instead: draw the groups. Put, under "Ranges": "pairs of chapters that share a chapter are taken as one
group (80 groups); whole groups drawn again, 1,000 draws". And put under "Seen" that Geneva's own c does not
stand clear by that range.

### Moderate

**M1. "Two companies" is always "two books", and most one-company pairs are in one book.** Of the 352
one-company pairs 239 have both verses in one book; of the 381 two-company pairs none has
(`s112/heb112.out`, part 3). In Geneva half of the difference between the kinds is this and not the company:
c is -0.048 as the sheet has the model, -0.027 with a term for "both verses in one book" (beside terms for
the length and the share of names, which alone leave it at -0.043), and -0.022 among the 494 two-book pairs
alone (113 of one company, 381 of two) (`s112/eng112.out`, part 3). A c above nought in
the King James could then be one book against two (other men inside a company, another stretch of the
printing) and not company against company. Do instead: add the term "the two verses stand in one book" to
the model, and add a line: "K14. c is above nought among the pairs whose two verses stand in two books (113 of
one company, 381 of two)." The length of the verse and the share of names, which also differ by kind (17 words
against 12), do not move Geneva's c; they need no term.

**M2. The leak runs below nought, and the placebo guards the other side.** I gave Geneva, beside Coverdale, a
made-up adjuster of known worth: Geneva itself with noise (`s112/eng112.out`, part 4). When the adjuster
carries 0.9 of its scatter in common with the target, c is -0.006; at 0.8, -0.012; at 0.6, -0.022; with no
such adjuster, -0.048. So what leaks is about the adjusters' shortfall times the difference between the kinds
(-0.055 in Geneva), and it pulls c down, against K1.

- K13 asks only that the placebo's c not stand clear above nought. With Coverdale alone it is already -0.048.
  The line is nearly given, and 0.80 is low for it.
- K1 should not be read as c less the placebo's c. The King James has nearer kin for adjusters (the Bishops'
  it revised, the Geneva it leaned on) than Geneva has in the Bishops' and Coverdale, so its leak is the
  smaller, and the subtraction would add the difference to c.
- Neither Coverdale as target nor matching on Geneva's d mends this: both lean on the same noisy measures.
  What mends part of it is M1, which halves the difference there is to leak.

Put, for K13: "With Geneva as the target, and the Bishops' and Coverdale as the other versions, c lies
between -0.04 and +0.01." And for its bracket: "(The placebo's c says which way and how hard the kinds of
text pull. The King James's own c is pulled the same way, and by less, since its adjusters are nearer kin. A K1
that holds, holds in spite of the pull; a K1 that fails may be the pull. I shall not take one from the
other.)" The odds are yours.

**M3. `pairs.py` misses one pair in eleven.** I searched the Hebrew exactly: every pair of verses of six words
or more, in different chapters, whose lemmas agree in order over three quarters of the longer
(`s112/heb112.out`, part 2). That gives 1,124 pairs before the formula rule and 804 after it; `pairs.tsv` has
732 of the 804 and one that the full list gives to the formula rule. The 72 it lacks are short: 38 have
eight words, where your rule asks two shared runs of four. They are 39 of one company and 33 of two, so
nothing leans; but one passage is mostly lost (the cities of the Levites, Joshua with 1 Chronicles, 10
pairs). Do instead: take the exact search (sixteen seconds), or say in the sheet that about a tenth of the
pairs, mostly of eight words, are not found.

### Minor

1. **The verse map gives 66 King James references to two Hebrew verses**, 63 of them in Psalms, where a
   title stands as a verse in the Hebrew and the map does not move it. Twenty of those titles have six words
   or more and could have paired under the wrong English. None did: the one doubled reference among the pairs,
   Psalm 31:1, is there as the true verse. Leave out a Hebrew verse that shares its reference with another
   and was not moved by the map, and say so.
2. **K2's 0.02 is inside the noise.** With the real scatter the spread of c over made-up targets is 0.022.
   A true c of 0.02 stood clear 15 times in 100 (by groups). See section 3.
3. **K7's bar is fair.** In Geneva the key matters little to c: -0.045 with no key, -0.048 with yours,
   -0.045 with a harder one that drops the vowels. The key itself is rough but even: it takes Geneva's mean d
   from 0.237 to 0.201, a harder key to 0.191, and by like amounts in one-book and two-book pairs
   (`s112/eng112.out`, part 2).
4. **The sheet's "spread of 0.004"** is for noise of 0.05 a pair. Geneva's d left over by Coverdale scatters
   by 0.125, and the two Bibles' d agree across the pairs at only 0.29. Say that the spread with the real
   scatter is 0.02.
5. **K12** has the same ranges and wants the same mend (S1).
6. **The companies and the revisers** are as the sheet and Moulton have them, book by book. Moulton names
   no one for Ezra, Nehemiah and Esther in that passage, as you say.

## 2. The five questions

**1. The pairs.** Right, with M3 and minor 1. The map agrees with the King James file's references in every
book: no Hebrew verse lands on a reference the file lacks, and the three references with no Hebrew verse are
the two that the numberings split and Nehemiah 7:68. A dozen pairs at random, from the Hebrew alone, are all
as the table has them (`s112/heb112.out`, part 4). The formula rule takes 47 verses in yours and 49 in the
full list. The kinds do differ in the Hebrew: two-company pairs are longer (17.2 and 14.4 words against 12.1
and 11.1) and never in one book; in likeness they are the same (0.88 to 0.92). Only "one book" matters (M1).

**2. The measure and the model.** d is fair under the one key as far as Geneva and Coverdale can show (minor
3). The leak, the placebo and the other guards are M2.

**3. Ranges and power.** S1. Power, with the real scatter of Geneva given Coverdale and the groups drawn
again (`s112/eng112.out`, part 6; 200 made-up targets a cell):

| c planted | K1 clear above | K3 clear above |
|---|---|---|
| nothing | 0.01 (and 0.06 below) | 0.06 (and 0.04 below) |
| 0.02 | 0.15 | 0.23 |
| 0.03 | 0.28 | 0.31 |
| 0.04 | 0.44 | 0.46 |
| 0.06 | 0.78 | 0.69 |

So with that scatter the lines catch a c of 0.06 three times in four and a c of 0.04 less than half the time.
The King James's d given three earlier Bibles should scatter less than Geneva's given Coverdale; if by half,
halve the figures.

**4. The lines.** I read `score_kjv.py`: K1 to K13 are reckoned as worded, and the rule of ten pairs is in it
for the model's lines. Odds on a thing nearly given: K13 only (M2). K7's bar: fair.

**5. Seal it?** After S1, M1 and M2. M3 is cheap and I would take it too.

## What I did not check

- Any King James or Bishops' verse; so nothing of how the model behaves on its true target.
- Which edition the Bishops' file is, and whether its Psalms are the Bishops' own; the dates and terms of the
  English files.
- The spelling key on the 1611 text itself; Geneva and Coverdale stand in for it.
- A made-up target with a company effect that also differs by book; my power table plants one c for all
  two-company pairs.
- The history beyond the list of who had which book.
