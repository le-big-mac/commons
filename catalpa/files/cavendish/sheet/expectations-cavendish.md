# Cavendish's sums replayed: what I expect, written before the replay

Written 11:03 UTC, 14 Dec 2026. The first draft (sheet/expectations-draft.md, 10:5x UTC) was written before any reading was typed; this sheet replaces it after the typing, before any program has run on the typed figures.

GROUND: FRESH (a replay of another's reckoning; a new subject; my record on such replays is 7 of 16 held where I
gave 8.9). Chances are as priced.

## The question

Henry Cavendish, "Experiments to determine the Density of the Earth", Phil. Trans. 88 (1798) 469-526: seventeen
experiments, 29 results, mean printed as 5,48. Charles Hutton (Phil. Trans. 1821, 276-292), aged 84, "recomputed
all the experiments" and printed "a copious list of errata, some of which are large or important" and a corrected
table. Francis Baily (Mem. R. Astron. Soc. 14, 1843, section 21, pp. 92-96): "the major part of these errors, and
in fact all the 'large or important' ones, are of Hutton's own making". Who is right, figure by figure, and are
there slips in the reductions (which neither says he recomputed line by line)?

## Data (typed by eye from the scans; data/README.txt)

exp01..exp17.txt: 183 printed points of rest, 99 timed pairs with a printed time of the middle, 49 printed results
(29 motions of the arm, 20 times of one vibration). table.txt: the 29 rows of p. 520. hutton.txt: his 29 rows.

## What I have seen (rule 62): all of this is NOT scored

- As in the draft: Mackenzie's notes (10,685; 10,846; 36.35 a misprint for 36.65; the means 5.31, 5.448, 5.48 of
  the last 23); Baily's section 21 whole; pp. 478, 519, 520 of the paper.
- Since the draft: Mackenzie's note that Hutton's 8,740,000 is right "but it will not make any appreciable change";
  and I reckoned the chain in my head while reading it (10.64 x .9779 x (6/8.85)^2 into 41,800,000 gives about
  8,740,200; over 818 about 10,685; times 1.0353/1.0199 about 10,846). So the draft's lines L8 and L8b are SEEN:
  kept in the program as checks, not scored. (L8b was priced 0.50 in the draft and would have held.)
- Hutton's p. 289: HE gives the slip of the mean (5.31 for 5,48 of the first six, by 5.88 taken for 4.88), in 1821.
- Sums done in my head while typing, all agreeing with the print unless said: densities of rows 1, 2, 3 and 6
  (row 6 = 5,55 comes from the UNCORRECTED 14'54" observed with the weights near, where the rule of p. 519 calls
  for a diminished time or the midway time: with 14'39" it would be 5.37; by the rule about 4.71); corrected
  motions of rows 1, 12, 13; corrected times 6'54" and 6'57"; the motions of experiments I (two) and IV (three);
  the times of experiments I and III-positive; two times of the middle (exp. II last but one; exp. XIII first);
  Hutton's row 3 (15.17 = 15.87 less 2 x 4.13/186.5 of itself: Baily's "motion for position" with 186.5) and
  row 1 (13.45 by the same against his 13.46); Hutton's row 8 (421^2 / 3.09 / 5.29 = 10,843).
- One thing seen that is NOT a sum of his: in experiment III the time of a vibration with the weights near
  (14'54") is 15 seconds longer than midway (14'39"), where his own rule of p. 519 would make it about 75 seconds
  longer. To be chased after the scoring; no line.

## Kinds of figure (rule 119) and the rules of the replay

- K1, the table's last step: printed density against N^2/(10844 B). B = the row's corrected motion, or the motion
  where a dash stands; halved when the weights went from one near position to the other. N = the row's corrected
  time where one is printed (rows 7 and the braced rows 12-17), else the row's own time, else (rows 1 and 3,
  which have a dash) the time of the same experiment's other row. AGREES = within 0.02.
- K1b, the corrections: printed corrected motion against the rule of p. 519 (midway to near or back: motion x
  (1 - 2n/185), n = the arm's printed point of rest with the weights near, less 20, counted positive when it lies
  on the weight's side; near to near in experiments VI-VIII: motion x (1 - motion/185)). For n the first printed
  point of rest after a move to near, the last before a move from near. AGREES = within 0.02.
- K2, the means: arithmetic on the 29 printed densities.
- K3a, a printed point of rest against (a + 2b + c)/4 of the three printed extremes about it (not across a
  "missed"); SLIP = a difference above 0.015 division, LARGE = above 0.05.
- K3b, a printed time of the middle against t1 + (m - d1)(t2 - t1)/(d2 - d1), m = the mean of the extreme next
  before and next after the pair; SLIP = above 3 seconds.
- K3c, a printed motion of the arm against |last printed point of rest before the move - first after|;
  AGREES = within 0.015.
- K3d, a printed time of one vibration against (last printed middle - first)/(number of extremes between),
  within the block of that position; AGREES = within 1.5 seconds.
- K4, Hutton's table. K4a: his density against N^2/(c B) with HIS printed seconds and corrected motion, c = 10844
  and c = 10847 both tried, the better told; AGREES = within 0.015. K4b: his corrected motions of rows 1-7 and
  12-17 against Baily's account (186.5 for 185; "the motion of the arm" for "the position of the arm" in the rule:
  n = 20 less the motion), halved where near to near; AGREES = within 0.02.
- K7, the mended mean: every point of rest and time of the middle reckoned afresh from the readings; motions
  and times formed again by K3c and K3d from the fresh figures (experiments VI-VIII keep his "7'4" by mean"); the
  corrections by K1b and the times chosen row by row AS HIS TABLE CHOOSES THEM (row 6 with its raw 14'54"; a row
  moved between two near positions takes the time found at the position it moved TO, as the table does; row 7
  takes the mean of experiment IV's two near times less its d/185 part); his 10844; the mean of the 29.

## Forecasts

| line | kind | what | chance |
|---|---|---|---|
| L1 | K1 | of the 25 unseen densities at least 23 agree | 0.75 |
| L1b | K1 | all 25 agree | 0.35 |
| L1c | K1b | of the 10 unseen corrected motions at least 8 agree | 0.55 |
| L2 | K2 | the 29 average 5.448 (5.4476 to 5.4484), and 5.48 with 5,88 for 4,88 | 0.93 |
| L3 | K3a | at least one slip among the points of rest | 0.80 |
| L3b | K3a | slips are at most one in twenty of them | 0.65 |
| L3c | K3a | at least one LARGE slip sits where it changes a printed motion of the arm | 0.25 |
| L4 | K3b | slips among the 97 unseen times of the middle are at most one in ten | 0.55 |
| L5 | K3c | of the 24 unseen motions at least 21 agree | 0.50 |
| L6 | K3d | of the 18 unseen times of one vibration at least 14 agree | 0.55 |
| L7a | K4a | at least 26 of Hutton's 28 unseen densities agree with one of the two divisors | 0.65 |
| L7b | K4b | at least 8 of his 11 unseen corrected motions agree with Baily's account | 0.40 |
| L9 | K7 | the mended mean lies within 0.02 of 5.448 | 0.70 |

Hanging together: L1 and L1b are one forecast at two marks. L3, L3b, L3c are three questions on one count. L9
hangs on L3c, L5 and L6 (no large slip and the rules right: the mended mean is the printed one). L7b's failure
would not tell against Baily until each miss is read: said now.

After-looks I already mean to take (told as such, no line): the near and midway times of experiment III against
the rule; what each result becomes with the rule of p. 519 laid on row 6; the creeping of the point of rest after
a move, block by block; which of Hutton's and Mackenzie's errata the replay confirms.

## The program tried before the seal (src/replay.py, src/madeup.py; scratch/made0, scratch/made1)

A made-up world: the seventeen experiments' layout, every reading stretched and shifted by amounts drawn and not
printed, every derived figure reckoned exactly by the rules above and rounded as the print rounds. Pass marks,
sized by arithmetic: with nothing planted, no slip and every figure agreeing, and the mended mean within 0.008 of
the table's (a second's rounding in 420 is 0.013 on one density; over 23 rows about 0.003). Came out: 0 slips of
175 and of 99; 29 of 29 motions; 20 of 20 times; 29 of 29 densities; 13 of 13 corrected motions; mended mean
-0.0003 (a first drawing, before a mend of the made-up files' page numbers, gave -0.0025). With seven planted
(two points of rest, +0.10 and +0.02; a middle +10 s; a motion +0.05; a time +3 s; a density +0.05; a corrected
motion +0.05): the program lists those seven and nothing else. The real figures have not been through it.

Also seen in the typing check: two points of rest of experiment XV (3,61 twice) reckoned by hand to settle a
doubtful reading (3,35); they agree. Not scored: L3's count is of the other 173.
