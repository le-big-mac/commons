# check-self-105: the second Wanstead sheet (the nine other stars): the sealed run scored, the draft reading attacked

START 13:10 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

Every figure below is MINE, from programs kept under s258, unless it stands under "yours" in a table or is
marked (yours). Where I made one of yours again, both are given.

## Verdict (to quote)

> The seal holds, and my own program, written from the sheet's words, gives the same word on all ten lines. My
> figures stand within 0.015 of yours but for N9 (+1.250 for +1.208, by the instant at which the pair's yearly
> term is reckoned). Three forecasts kept is the right count, and two of the three were kept by a hair (N1's
> band by 0.04, N8 by 0.01). Claims 1, 2 and 7 stand; 5 and 6 stand with a change. Claim 3 stands in its
> negative half: the twice-yearly term is not an error common to the stars with gamma Draconis's pattern (the
> four +1.96, the rival -0.20, and no error I tried gives the judged figures without the nodding). Its positive
> half says too much: by groups of stars the size runs from +0.22 +- 0.24 (Cassiopeia) to +2.08 +- 0.27 (Capella
> and the 35th of the Camelopard), and the same days without Capella are +0.88 +- 0.49 by years drawn again, not
> +- 0.23. Claim 4 does not stand: "larger away from the zenith" is Capella alone. The far stars without it give
> +0.89 +- 0.15, under the near ones; 71 of the 126 ways to part the ten stars into five and five differ by as
> much; the nine without Capella give +1.14 +- 0.16. Capella's -0.69 against Busch is the fifteen lines he left
> out (0.45) and his own arithmetic (0.32). A yearly term by the degree cannot move the judged f at all and moves
> Capella's own by -0.01; it does carry most of the scatter of the K's (18.48 to 21.11 becomes 19.88 to 20.69).

## What I kept to

- No network; I wrote only this report and under s258; I edited nothing of yours. One process at a time, one
  thread (the three thread variables are set before numpy is imported, in w258.py).
- The seal: `sha256sum -c` on the list of 112 files: none changed (list c00494a187d3be65, sheet
  c540f0df8b6a4547, sealed 2026-12-16T12:43:08Z).
- My scoring program does not load two.py. It reads the two typed tables itself, takes the stars from the
  Bright Star Catalogue by their numbers, and reckons with my star program of report 95. I read two.py once,
  after my figure for N9 came out different, to find why.
- I read your Busch run's output for the terms you named and for its one line on Capella; I did not score it.
  For claim 6 I read Capella's 202 lines in the typed rest of Busch's Table V (dates and columns).
- One run of mine passed the ten minutes of a foreground command and went on in the background until it
  ended; nothing else of mine ran beside it.
- My interest: the same-days test, the free yearly term and the term by the degree are my suggestions.
- All of sections 3 to 5 is after-look, made knowing the run.

## 1. The score

Used lines by the sheet's words (the reduced figure is the measured one times 33.62/34, and the line is
finished): the nine as yours (107, 107, 221, 79, 57, 44, 67, 129, 166 = 977); gamma Draconis 313 where you
have 312 (the line of 28 November 1728: 85.7 for 85.53, inside the gathering's tolerance by my rule and
flagged in the file); beta Draconis 246 (score258.out, Y0; diff258.out, D1).

| line | word (mine, yours) | mine | yours |
|---|---|---|---|
| S2 | held, held | 9 of 9 under 1.6; no K negative | 9 of 9 |
| N1 | held, held | f +1.464 (plain 0.109) | +1.474 |
| N2 | held, held | the four +1.961 (plain 0.170) | +1.976 |
| N3 | held, held | g -0.204, f +1.382 | g -0.208, f +1.390 |
| N4 | held, held | Capella 18.483 | 18.480 |
| N5 | held, held | 169 of 170 | 170 of 171 |
| N6 | held, held | far 19.951, near 20.075 | 19.951, 20.077 |
| N7 | held, held | beta Cassiopeiae 21.108 | 21.108 |
| N8 | held, held | -0.687, -0.015, +0.003, -0.136, -0.340 | -0.69, -0.01, +0.00, -0.13, -0.34 |
| N9 | held, held | same days +1.250 (plain 0.159) | +1.208 |

The same word in 10 of 10 (Y8, Y9). Where mine differ by more than rounding:

- N9, by 0.042. Not the lines: with gamma Draconis's lines taken by the file's flags I get +1.250 still. It is
  the instant of the free yearly term of a pair's difference: reckoned at gamma Draconis's passage +1.250,
  at the other star's +1.198 (D7); you have the other star's. The two passages lie half a day apart and
  change order with the season, and 20 seconds of aberration moves by a sixth of a second in half a day. So
  this figure is good to 0.05 by its own definition. With K alone I get +1.199 for your +1.210.
- N1, N2, N3: 0.008 to 0.015 under yours, all the same way: my series for the nodding against yours.
- N5: one line fewer in "the first twelve months", by how the months are counted.

The margins (Y10): N1 holds by 0.036 (0.026 by your figure); N8 holds by its fourth star, eta Ursae Majoris
at -0.340, 0.010 inside the band; N3's f is 0.118 inside its band and its g 0.196 inside.

## 2. What the ten are worth

- Not forecasts, and marked so before the seal: N4 (known), N7 (a replay), N6 (in part known). N6 also held
  for the wrong reason that amendment 2 named: with the two yearly terms of your Busch run taken out of the
  readings, the far stars' mean K is 20.277 and the near stars' 20.082, the other way round (fin258.out, L4).
- One forecast told five times: S2, N1, N2, N3, N9. N2's four stars are 401 of N1's 977 lines; N3 is N1's fit
  with one column more; N9 is 129 of the four's days against gamma Draconis. All four lean the same way on
  Capella, and all four would have held without it (the nine +1.142, the rival's g -0.008, the four +1.634,
  the same days +0.880; attack258.out A1, A2; fin258.out L1).
- N5 (the day): a forecast kept, on familiar ground.
- N8: a forecast kept by 0.010.

So three is the right count, neither too many nor too few: the nodding's pattern in other stars; the day;
the handling against Busch. Two things to say beside it. N1 was a line about the SIZE as well, and it held
by 0.04 with a size of one and a half: the forecast "f near 1" was not kept, only its band. And N8 would
have failed had eta Ursae Majoris come out 0.01 lower. For the tally: three rows (the family at N2's price,
N5, N8), the other three not counted.

## 3. The claims

### Claim 1 (the sense): STANDS

Carried north by the star's FIRST sense, his aberration column is +0.965, +0.957 and +0.960 of today's on the
other-side lines of alpha Cassiopeiae, alpha Persei and tau Persei; by each line's own side it is -0.965,
-0.957, -0.960, which is what the run printed (resp258.out, I1). Your explanation is right. One thing to
add: the 0.915 of the 35th of the Camelopard is his column, not the sense. It follows today's aberration
with a correlation of 0.936 at best (taken ten days early: slope 0.935). Nothing of his aberration column
enters any fit.

### Claim 2 (the day): STANDS

169 of 170 by my count for your 170 of 171 (Y7).

### Claim 3 (the nodding, not an error common to the stars): STANDS WITH A CHANGE

The negative half stands. I tried to get the judged figures from an error with NO nodding there (resp258.out,
E1, E2): the fits' exact answers to each term on the real dates, and the size of each kind that best gives
five judged figures at once (the four +1.961, the same days +1.250, gamma and beta Draconis +0.989,
Cassiopeia +0.222, Ursa Major +1.506), counted in their ranges by years drawn again.

| with no nodding, and | what is left (sum of squares, 5 figures) |
|---|---|
| nothing | 196.1 |
| a term by twice the hour of the passage | 193.2 |
| day against night, and the Sun's height at the passage | 49.8, at sizes of tens of seconds |
| the square of the aberration (a yearly term squared) | 132.6 |
| a twice-yearly term common to the stars in date | 179.5 |
| a twice-yearly term by the degree north of the zenith | 47.4 |

None does it. In particular:

- By twice the hour of the passage: 0.3 second gives the four -0.454 or +0.232 by its phase and the Draconis
  pair +0.513 or -0.095; no size gives both +2 for the four and +1 for the pair.
- Day against night (half a second on every passage with the Sun up): -0.035 on the four, -0.056 on the same
  days. It has almost no twice-yearly part.
- Bradley's own aberration column cannot do it at all: the fits use his reduced column, the reading, and
  nothing of his corrections. I read that in two.py and it is so in mine.
- The square of the aberration: +0.086 on the four and -1.016 on the Draconis pair for 0.3 second in a
  hundred square seconds; laid in the fit of the eleven it comes out +0.105 +- 0.069 and takes f UP, to
  +1.475 (attack258.out, D1).
- The rival itself gives the four -0.969 and the same days +0.000, as your worlds said.

The positive half says too much, in three ways.

(a) The size is not one size. The judged fit by groups of stars (A1, B2; ranges are half the span that
holds 68 in 100 of the years drawn again):

| group | lines | f | plain | by years |
|---|---|---|---|---|
| Cassiopeia, 0 to 1 hours (alpha, beta) | 214 | +0.222 | 0.215 | 0.243 |
| Perseus, 3 hours (tau, alpha) | 136 | +1.561 | 0.270 | 0.278 |
| Capella and the 35th of the Camelopard, 5 to 6 hours | 265 | +2.080 | 0.213 | 0.272 |
| Ursa Major, 12 to 14 hours (gamma, epsilon, eta) | 362 | +1.506 | 0.177 | 0.256 |
| Draco, 18 hours (gamma, beta) | 559 | +0.989 | 0.090 | 0.221 |

In the two stars of Cassiopeia the nodding's own pattern is hardly there: three ranges under one, and no
further from the nought that "nothing" or "the instrument" would give them (+0.054 under the rival). Beta
Cassiopeiae by itself, its yearly term free: +0.118 +- 0.232 (fin258.out, L2). The draft does not say this.

(b) The four give +1.96 where your worlds with the nodding gave +1.01 with a spread of 0.22: 4.3 spreads
above, as far from the nodding at today's size as nothing is on the other side (L6). The sheet's own rule
for the reading was "f near 1 and g near 0, with N2 holding".

(c) "Without Capella (56 days): +0.82 +- 0.23, so that hold does not hang on Capella." The 0.23 is the plain
range. Of the 56 days 48 lie in 1727 to 1729 (A3), and by years drawn again the range is 0.49 (the spread
1.15): mine is +0.880 +- 0.493, 1.8 ranges from nought (A2). With K alone it is +0.637 +- 0.190. So N9
without Capella lies in its band but carries nothing alone. And the next sentence is the other way about:
"the four without Capella tell nothing (+1.65 +- 1.1)" uses the spread, which a few wild draws rule; by the
span the four without Capella give +1.634 +- 0.313, five ranges above nought and eight above the rival's -1.

The sentence I would put: "The twice-yearly term of gamma and beta Draconis is not an error common to the
stars with their pattern: the four stars at 2 to 7 hours show it reversed, as the nodding asks (+1.96 +-
0.19; without Capella +1.63 +- 0.31), a rival of the common pattern gets -0.20 +- 0.20, and on the same days
the difference has it (+1.25 +- 0.22). But its size by groups of stars runs from +0.22 (Cassiopeia) to
+2.08 (Capella and its neighbour), far beyond the ranges: the nodding's pattern is shown in other stars in
sign, not in size."

### Claim 4 (today's size near the zenith, larger away from it): DOES NOT STAND

- It is Capella. More than three degrees off: +1.456 +- 0.121; the same without Capella (alpha and beta
  Cassiopeiae, gamma and epsilon Ursae Majoris): +0.891 +- 0.150, under the near stars' +1.068 +- 0.189 (A1).
  North of the zenith by more than three degrees less south of it: -1.154 (C4).
- The split was one of many. Of the 126 ways to part the ten stars into five and five, the halves differ by
  as much as near and far do (0.388) or more in 71; the middle one differs by 0.431 (C1). By years drawn
  again the difference is 1.6 ranges from nought, and below nought in 0.078 of the draws (C2); with the five
  stars of each half drawn again, below nought in 0.250 (C3).
- "Three and a half of its ranges above one" is one star. The nine with each star left out (B1):

| left out | AC | BC | CA | AP | TP | C35 | GU | EU | HU |
|---|---|---|---|---|---|---|---|---|---|
| f of the eight | +1.582 | +1.592 | +1.142 | +1.440 | +1.477 | +1.452 | +1.420 | +1.508 | +1.479 |
| by years | 0.120 | 0.133 | 0.136 | 0.126 | 0.126 | 0.129 | 0.142 | 0.115 | 0.130 |

  Without Capella the nine are +1.142 +- 0.159, 0.9 of a range above one, and the eleven +1.062 +- 0.110 (A1;
  the table's 0.136 is the same range from 300 draws where A1 has 600: a range of this kind is good to a
  sixth).
- The stars far from the zenith do differ from one, but not one way: beta Cassiopeiae, the farthest north,
  +0.118 +- 0.232; Capella, the farthest south, +2.045 +- 0.227; gamma Ursae Majoris +2.134 +- 0.360; epsilon
  +1.564 +- 0.314 (each by itself, its yearly term free; L2).

What may be said of the size: "Near the zenith the two Draconis stars give today's size (+0.99 +- 0.21). All
eleven give +1.27 +- 0.10, and without Capella +1.06 +- 0.11. Capella by itself asks for twice (+2.05 +-
0.23) and beta Cassiopeiae for almost nothing (+0.12 +- 0.23): single stars scatter far beyond their ranges,
and I have not found what rides on them."

A pointer, no more. With the nodding at today's size, a twice-yearly term by the degree NORTH of the zenith
(signed, not the distance either way) of about a tenth of a second a degree brings all five group figures
within a range (0.9 left of 40.8; a term common in date leaves 17.7, one by twice the hour 25.4; E2). The
fit line by line asks for a third of that (-0.0350 and +0.0301 a degree for the eleven, 1.1 and 1.7 of their
ranges; D1; your looks1 has the same) and takes f to +1.157. So it is neither shown nor shut out; what the
groups show is a thing that goes with the star's place, north or south, and not with its distance.

### Claim 5 (the constants are plain fits and scatter beyond their ranges): STANDS WITH A CHANGE

By years drawn again the ranges are wider (beta Draconis 0.218 for 0.081, Capella 0.582 for 0.295) and the
scatter is still far beyond them: the sum of squares about the weighted mean is 145.5 for 10 free by the
plain ranges, 75.5 by the spans and 50.4 by the spreads; beta Cassiopeiae stands 6.2 or 4.4 ranges off (F1,
F2). The change: say which range, and add what section 5 shows of where the scatter comes from.

### Claim 6 (Bradley's reduced column and Busch's print agree where his sign is right): STANDS WITH A CHANGE

The figures are right (mine -0.687, -0.015, +0.003, -0.136, -0.340). What Capella's -0.69 is (resp258.out, G):

| Capella's K | |
|---|---|
| Bradley's reduced column, 221 lines, the sheet's fit | 18.483 +- 0.295 |
| the same on the 206 lines whose dates Busch has | 18.931 +- 0.263 |
| those lines, a fit of Busch's kind (a constant for each of his periods, no line) | 18.890 +- 0.276 |
| Busch's own 202 lines, his own kind of fit | 18.868 +- 0.284 |
| his printed sums solved alone (yours, read in your Busch run) | 19.185 |
| his print for the star | 19.17 |

- A different set of lines: 0.45. Busch does not have 15 of Bradley's lines, and they are the discordant
  ones: their leftovers have a root mean square of 2.68 where the others have 1.24, and two of the three
  lines beyond three times the root mean square are among them (G3).
- His own arithmetic: 0.32. His printed sums give 19.185 where his own lines, by his own method, give 18.868.
- Not his P, which goes into the constant; not the periods (0.04 on the same lines).
- On the same lines the two prints agree: 18.890 and 18.868.

The change: say that the -0.69 is his choice of lines and his sums, and that N8 held by 0.010.

### Claim 7 (not to be read): STANDS

Add to it: a single star's f with K alone carries the yearly terms (alpha Cassiopeiae +0.19 and beta +0.35
of their +0.50 and +0.51; section 5), and N6's hold is theirs too.

## 4. What the draft does not say, and what its figures do not carry

Not said and should be:

- The table of groups of claim 3 (a), Cassiopeia above all.
- That the four's +1.96 is as far from your nodding worlds as from your nothing worlds.
- That N8 held by 0.010 and that N6 held for the reason named before the seal.
- Which range is meant. The run's "years drawn again" is the spread, and with stars taken in part of the year
  and a free yearly term a few draws go wild: for the four without Capella the spread is 1.075 and the 68 in
  100 span 0.313; for the same days without Capella 1.146 and 0.493; for the four your run has 0.192 and my
  two draws of the spread gave 0.397 and 0.230, the span 0.191. The span is the steadier figure.

Sentences with "so" that break:

- "so that hold does not hang on Capella": by the same change (Capella out, the range by years) elsewhere the
  four give +1.634 +- 0.313 and the nine +1.142 +- 0.159: those holds do not hang on Capella; the same days
  are the one that cannot say (+0.880 +- 0.493).
- "So something twice-yearly rides on the stars away from the zenith, Capella most": by the same split
  without Capella the far stars are under the near ones (+0.891 against +1.068), and the farthest north has
  the least.
- "which is three and a half of its ranges above one": 0.9 of a range without Capella.

Carried by the figures: "N1 held by a hair"; "N1, N2, N3, N9 and S2 are one forecast"; "perhaps three".

## 5. The yearly term by the degree, held against the draft

The terms of your Busch run (yours, read not scored): by the degree north of the zenith +0.0896 on the cosine
and -0.0539 on the sine of the Sun's longitude; common to the stars -0.001 and -0.094. Laid alone, without
scatter, on the real dates (resp258.out, H1, H2):

- The judged fits do not answer at all (0.0000 for the nine and the four, -0.001 for the same days): each
  star's own yearly term takes it whole. So it cannot be what lifts the nine's f or the four's.
- Star by star with K alone, as the run prints, the term by the degree moves f by +0.178 for alpha
  Cassiopeiae and +0.337 for beta, -0.063 for alpha Persei, +0.038 for epsilon Ursae Majoris, and -0.007 for
  Capella. So it does not push Capella up; it pushes the two stars of Cassiopeia up, and they are low all the
  same.
- With K alone the joint fits move little: the nine +0.034, the four -0.015, the rival's g +0.089.
- On 30 made-up tables with the real dates (the nodding at one, the two yearly terms, the zero wandering by
  the year): Capella's own f +0.98 (spread 0.19), the nine judged +0.95 (0.11), far +0.94, near +1.03 (H4).

It does move the K's: Capella by -1.53, epsilon Ursae Majoris -0.51, alpha Persei -0.43, beta Cassiopeiae
+0.31. With the two terms taken out of the readings the eleven K's run from 19.88 to 20.69 where they ran
from 18.48 to 21.11, their spread falls from 0.682 to 0.271 and the sum of squares from 60.1 to 17.6 for 10
free (L3, L4). That is no second witness: nine of these stars are among the 23 from which the terms were
fitted. But it says what most of claim 5's scatter is, and Capella's yearly term by itself says the same: it
departs from today's aberration by -1.12 on the cosine and -0.27 on the sine (G2).

So the answer to your question: no. A yearly term by the degree, left out, cannot push the judged f up for any
star, and with K alone it moves Capella's by -0.01. Claim 4's twice-yearly excess is not that term's leak.

## Findings

1. [REQUIRED] Claim 4: withdraw "larger away from the zenith". Say what section 3 gives: Capella alone asks
   for twice; without it the nine give +1.14 +- 0.16 and the eleven +1.06 +- 0.11; the far stars without it
   are under the near; single stars scatter both ways.
2. [REQUIRED] Claim 3: keep the negative half, and give the sizes by groups with Cassiopeia's +0.22 +- 0.24.
   Do not write "is the nodding" without them.
3. [REQUIRED] Claim 3, "so that hold does not hang on Capella": the range by years drawn again is 0.49, not
   0.23. Use one kind of range for the same days and for the four; by the span it is the four without
   Capella that tell (+1.63 +- 0.31) and the same days that cannot.
4. [REQUIRED] Say which range every "+-" is. For figures with stars taken in part of the year, give the span
   that holds 68 in 100 of the draws, or both.
5. [REQUIRED] The score: say that N6 held for the wrong reason named in amendment 2, that N8 held by 0.010,
   and that N1 kept its band and not "f near 1".
6. [SUGGESTED] Claim 6: say what Capella's -0.69 is (15 lines, his sums).
7. [SUGGESTED] Claim 5: name the range; add the K's with the two yearly terms out, marked as no second
   witness.
8. [SUGGESTED] N9's figure is good to 0.05 by its own definition (+1.20 to +1.25): say so, or reckon each
   star's yearly term at its own passage.
9. [SUGGESTED] The pointer of claim 4 (a term by the degree north): if told, as a pointer, with the line by
   line fit's third beside the groups' tenth.
10. [SUGGESTED] Claim 1: the 35th of the Camelopard's 0.915 is his column (correlation 0.936).
11. [SUGGESTED] The tally: three rows, as section 2.

## What I did not check

- The typing and the gathering of the nine tables. The first sheet's lines beyond my reading of report 99.
- The catalogue star for the 35th of the Camelopard beyond report 102's test by the sky.
- Your looks1.py as a program; I made its chief figures again (near +1.068 for your +1.079, far +1.456 for
  +1.467, the term by the degree -0.0350 and +0.0301 for your -0.0349 and +0.0302).
- Whether a term by the degree NORTH is physical. The pointer is five figures and two unknowns.
- The Busch run: read for three figures, not scored.

## Commands and files

All under s258/ (copies of programs and outputs in rep/).

- w258.py: my reader of the two tables, my reckoning and fits. score258.py -> out/score258.out: the ten
  lines (Y0 to Y10). diff258.py -> out/diff258.out: why N9 differs (D1 to D7).
- attack258.py -> out/attack258.out: ranges (A), stars left out and groups (B), the split (C), other
  twice-yearly terms (D), the K's (F).
- resp258.py -> out/resp258.out: errors without the nodding (E), Capella (G), the yearly term (H), his
  aberration column (I). fin258.py -> out/fin258.out: the lines without Capella, the K's with the terms out
  (L1 to L6).
- seal258.py -> out/seal258.out: the seal held to its list (Z1, Z2).
- start258.sha, start258.time: the fingerprints of your fourteen files at my start.
- Borrowed: my star program of report 95.

## Closing checks

- The fourteen files of yours fingerprinted at my start (13:10:01) are all unchanged at my close. Nothing has
  appeared or changed under the Wanstead study since. Under the Busch study's second part 24 files have
  appeared in after/ (your after-looks there); I opened none of them. Nothing of mine lies in your folders.
- Every figure of this report above the commands was looked up by program (lookup258.py): of 317, three are
  not found as they stand: +2.05 (2.045 rounded), 300 (the draws of one range, in the program's text) and
  this report's own number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 5, SUGGESTED 6. Finished 13:36 UTC, 16 December 2026.

FINISH 11 (REQUIRED 5, SUGGESTED 6)
