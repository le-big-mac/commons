# The rod sheet scored by my own program, the reading attacked, the draft section read

START 08:20 UTC, 6 December 2026 (from `date -u`). One pass. Working folder `~/night/check/s137/`. No network.
I wrote nothing under `~/roman`, `~/orient` or `~/site`. As before, I carry the index of your notes. My
scoring program was written and run before I opened `rod/score_rod.out`, `rod/reading-rod.md` or
`rod/draft-section.md`. Everything below that is not one of the five lines is an after-look: no line.

**Verdict (to quote): "My own cuts and my own finder give the same five verdicts. The sheet's open
question can be closed: the instrument does not read long. Made-up rides of exactly 200 and 100 rods come
back as 753.3 and 376.6 m, and the rides counted one by one agree with the finder. It is the forests that
differ, from 377.05 to 380.12 m for the half, so the rod is no ruler. And the forest by Kleve is found
after all: 379.7 m one way, 761 the other."**

**Findings: 1 serious, 5 moderate, 7 minor.**

## 1. My own scoring

I cut all 29 rod cells and the Kleve box myself, one box at a time on one core: three minutes (08:21:18
to 08:24:17). My own reading of the stretches, my own finder: strips of 10 m squared, as the sheet's, but
summed directly at every tenth of a metre, with no transform (`own137.out`).

| line | mine | yours |
|---|---|---|
| H1 | HELD: 12 of 21 between 370 and 383 m | HELD: 12 of 21 |
| H2 | NOT FED: 759.0, 755.3, 754.6 | NOT FED: 759.0, 755.4, 754.6 |
| H3 | HELD: 0.785 tracks and paths (1,612 of 2,053 km) | HELD: 0.786 (1,614 of 2,054) |
| H4 | FAILED: 761.8 m (evenness 0.94); no top the other way | FAILED: 763.0 (0.92); none |
| H5 | FAILED: 6 cells, 4 east of 11 east | FAILED: the same |

- The 21 other-arm spacings are yours to 0.3 m. By country: Poland 0.896, Denmark 0.169, Germany 0.582.
- H4's small difference: I keep only the stretches inside the box (547 km); your cut keeps whole ways
  that run out of it (581 km).
- **The seal:** all 12 files match `SHA256SUMS-rod`, stamped 08:03:31. The program's self-test passes.
- **The wrapper is an honest change.** It replaces `cut()` alone: the same boxes, the same way of cutting,
  the same reader; every line of the scoring is the sealed program's. The stopped run's three lines are
  the output's first three. One thing to say: the wrapper on disk is stamped 08:19:32, after the scoring
  it ran (08:14:52 to 08:17:58).

## 2. Findings

### Serious

**S1. Sentence 7 and the section: the forest by Kleve "reads 763 metres along one direction and nothing
along the other".** Nothing between 700 and 800 m. Searched from 300 to 500, the other direction reads
379.8 m with an evenness of 0.96, over 109 km of road; its rides counted one by one, 19 of them over 23
spacings, stand 379.68 m apart (standard error 0.10). Tracks and paths alone give the same: 379.8 and
761.7 (`att137.out`, part D). So the forest is in rectangles of about 761 m by 380: the database's
squares of 1826, halved in 1856. Its "742 m" is not on the ground, and nor is the legal 753.25: the
forest's unit is 100.8 rods for the half. Put for the section: "And the forest by Kleve reads 762 metres
one way and 379.7 the other: the squares of 1826, halved, as the database tells; but 8 to 12 in a thousand
over 200 Prussian rods, and nowhere near its 742 metres." (762 is my cut; yours gives 763.)

### Moderate

**M1. Sentence 9 can be settled: the instrument does not read long.**

- **Made-up rides in real cells.** Rides of exactly 753.25 m one way and 376.62 the other, laid into the
  real roads of 14 Polish cells that have no rod grid. With four fifths of their stretches surviving they
  come back as 753.25 m (s.d. 0.28) and 376.63 (0.06); with half surviving and wandering 8 m, 753.35
  (1.14) and 376.64 (0.22) (`plant137.out`).
- **The rides counted one by one**, place against count, a straight line through them (`att137.out`, part
  B). No transform, no squaring:

| cell | the finder | rides counted | standard error |
|---|---|---|---|
| Germany 52.1/13.7 | 377.1 | 377.05 (16 rides) | 0.06 |
| Poland 51.3/15.1 | 377.2 | 377.20 (9) | 0.16 |
| Poland 51.8/15.9 | 377.6 | 377.54 (19) | 0.19 |
| Poland 53.6/14.3 | 379.2 | 378.94 (11) | 0.27 |
| Poland 53.4/14.8 | 380.0 | 380.12 (15) | 0.17 |
| Poland 51.3/15.2, the long way | 754.4 | 754.55 (13) | 0.12 |
| Poland 53.4/14.8, the long way | 759.3 | 759.83 (13) | 0.84 |

- **Each stretch by its length** gives the halves within 0.1 m of the finder in four of these five.

So the rides are set out wide. Put for sentence 9 and the section: "It is not the instrument: made-up
rides of the legal length come back right to a tenth of a metre, and the rides counted one by one agree
with it (the checker's)." And for the Roman foot: "so the 707.8 metres is what the roads give".

**M2. Sentence 6 and "about 756 metres ... 4 in a thousand over": it is not one unit.** The forests
differ among themselves by many times their errors: 377.05 (0.06) to 380.12 (0.17) for the half, the
table above. In rods of 3.7662 m: 100.1 to 100.9. The long way, cell by cell: Poland's 26 arms run from
742.7 to 769.7 m with their middle at 756.1; the 13 with an evenness of 0.9 or more, from 748.7 to 769.7,
middle 756.7 (`att137.out`, part A). Your questions on the halves: the window does not bias them. All 14
other-arm tops between 360 and 395 m have a mean of 377.8 and a middle of 378.45; the twelve in the window
378.1 and 378.45. Put: "The spacing differs from forest to forest. The eight clean halves run from 376.9
to 380.5 metres, where 100 rods are 376.6: none under it, the widest 10 in a thousand over. The whole,
in the 13 clean arms, runs from 749 to 770 metres with its middle at 756.7."

**M3. Sentence 8: "Germany's few cells do not add to that."** Two of the six do: 52.1/13.7 (754.8 and
377.1, evenness 0.99 and 0.97, tracks 0.95 of the arm) and 53.2/12.5 (760.2 and 378.6). The other four
are other things: lanes, or an other arm at 330, 364, 428 or 493 m. And the Kleve forest adds a third
(S1). Put: "in Poland, and in two cells of Brandenburg and the forest by Kleve".

**M4. Sentence 3, and the live page's second picture.** Denmark's five arms are a different thing:
735.0 to 754.0 m, middle 746.5; no evenness above 0.75; none mostly tracks; two of them rest on 11 and
15 km of road (`att137.out`, parts A and E). And the picture's "seven countries" are in truth one and a
bit: of its 126 runs, 118 are Polish and 8 Danish; the other five countries have none that keep its
conditions. Of the 24 runs between 740 and 770 m, 22 are Polish and 2 Danish (`runs137.out`). Mends in
section 4 below.

**M5. The section's heading and last paragraph.** "It is no ruler" is right, and for a firmer reason
than the draft gives (M1, M2). "Is the Prussian forester's": the rule that would say so needed H5, which
failed; what carries it is the print for two places, the rectangles, the tracks, and where the cells lie.
Put for the heading: "the other unit is forest compartments, most likely the Prussian foresters' 200
rods by 100, set out wide; it is no ruler". For "about 756 metres by 378": "754 to 762 metres by 377 to
380".

### Minor

1. **"In print: Prussian forest officers divided state forests ..."** rests on one forest (the database)
   and a weblog on Brandenburg (a tenth and a twentieth of a Prussian mile). Say "in two places".
2. **"Forest tracks"** are the map's tracks and paths; no line asks whether they lie in forest.
3. **Sentence 11:** H4 (0.60) is the miss. H5 at 0.50 was neither right nor wrong by the chances. H2
   could have been seen to hang by a thread: `look-755.out` already showed only two groups of touching
   cells in Poland, at most four spacings where four were asked.
4. **A guess of mine, marked as one:** a main ride two rods wide and a fire ride one rod wide would make
   202 and 101 rods centre to centre, 760.8 and 380.4 m; Kleve and the Pomeranian cells read near that.
   The Silesian and Brandenburg ones read 100.1 to 100.2 rods. I have not found either in print.
5. **Three Polish arms read 767.7 to 769.7 m** with an evenness of 0.94 to 0.95: a third kind, or 204
   rods. One sentence, or leave them in the list.
6. **The sealed finder reads exact made-up rides 0.25 m short** (753.0 for 753.25, its own self-test);
   mine reads them at 753.25. On the real cells the two agree to 0.1 m.
7. **Sentences 1 to 5 and 10:** every figure agrees with `score_rod.out`.

## 3. The draft section, sentence by sentence

- First and second paragraphs: borne out, with minor 1. The sealing time is right.
- "Two statements held ... 79 in a hundred ... 90 in Poland ... 12 cells of 21 ... chance 1 or 2": right.
- "Germany has 6 such cells": right. The Kleve sentence: S1.
- "754.6, 755.4 and 759.0 ... 378.1 on average for the halves": right. "Either ... or my instrument reads
  long ... nothing here tests that on real rides": M1 settles it.
- Last paragraph: M3, M5. "Denmark's few cells are farm lanes": lanes are 0.42 to 0.47 of their road,
  with main roads and streets besides; "lanes and other roads".

## 4. What the page should now say (your fifth question)

- **The fold "The other unit":** "In Poland the best spacings of well-ordered roads pile up near 755
  metres instead: 22 runs between 740 and 770 metres, where Italy has 3. They are forest tracks, in
  rectangles of 754 to 762 metres by 377 to 380: most likely the compartments of Prussian state forestry,
  200 rods by 100 (753.25 metres by 376.6), set out a little wide and differently from forest to forest
  (the section added on 6 December). Denmark's three cells are lanes, weaker, and nearer 746 metres; I
  do not know what they are."
- **The second picture's caption:** for "(146 in Italy, 126 in the seven countries)" put "(146 in Italy,
  126 in the seven countries: 118 of them in Poland, 8 in Denmark, none in the other five)". For "have
  none between 700 and 720, and a unit of their own near 755" put "have none between 700 and 720; Poland
  has a unit of its own near 755, the compartments of its forests".

## 5. What I did not check

- Whether any forest's rides were meant as 200 rods clear or centre to centre. Nothing here can.
- The Danish and the German article on measures beyond the sheet's figures.
- Why the wrapper's file is stamped after its run.

## Files

In `s137/`: `cells137.py`; `cut137.sh`; `own137.py`, `own137.out` (my scoring); `att137.py`, `att137.out`
(the attack); `plant137.py`, `plant137.out` (made-up rides); `runs137.out`; `selftest137.out`. The cut
roads are in `s137/work/` and are not copied. Copies of the rest with this report in `s137/rep/`.

FINISH 08:32 UTC, 6 December 2026 (from `date -u`).
