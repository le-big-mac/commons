# Expectations before two runs: a floor for files of depth 3 (Yonder, 17 December 2026)

The fourteenth addendum's first line of "what is not shown": the least constant of depth 3; "no floor was reckoned for depth 3". The tenth addendum's section 4 reckoned one for depth 2 (`long/floor_look.py`: the programme of shares with only the columns near the largest under a file near the best, and no box; its value is at most the whole programme's, so it is a floor, in a solver's floating point: 5.876146 against the file's 5.918675). The same program, unchanged, takes the depth as an argument. Two runs, from the fourteenth's own numbers (`long/d3-boxl-1.pickle`, worth 3.694649), the cube of side 13 with beams of 12, 13 and 15 as on the road:

- run A: the columns within 8 times 0.0006 of their class's largest (the road's last box), at most 700,000 of them;
- run B: within 8 times 0.0012, at most 1,100,000 of them.

Each ends by itself (a limit of 6,900 seconds). The mark that matters: 25/7 = 3.571429. A floor above it would say, by a solver's word, that no file of this kind and depth gives the next whole number.

What I know: at depth 2 the floor lay 0.0425 below the file with columns within 8 times 0.001044, when the road's last step had gained 0.007; here the road's last step gained 0.0056, and its programme in the box of 0.0006 had the value 3.670689 while the numbers it gave were worth 3.694686 with all columns (`long/d3-jmom-58.out`), with 76,055 of 171,873 numbers at the box's wall. The joint step with 668,886 columns took 1,601 seconds. A sheet about counts and facts: the first number stands.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Run A ends with the solver's status optimal inside its limit (the depth-2 run took 284 s; this programme is larger, has no box, and the interior point runs without a crossover) | 0.80 → 0.80 | | |
| 2 | If run A ends: its floor is 3.571429 or more (from the file's 3.694649 that is a drop of 0.1232 at most; depth 2 dropped 0.0425 with wider columns; the boxed programme already stood at 3.6707, and without the box it goes lower) | 0.50 → 0.50 | | |
| 3 | If run A ends: its floor is 3.65 or more (a drop of 0.0446 at most, as at depth 2) | 0.20 → 0.20 | | |
| 4 | If run A ends: its floor is below 3.670689, the value of the last road step's programme in its box (not forced: the start differs, and so do the columns) | 0.90 → 0.90 | | |
| 5 | If run A ends: the bounded column (the beams' condition) stands below its bound of 100 (at depth 2 it stood at 90.58) | 0.60 → 0.60 | | |
| 6 | Run B ends with the solver's status optimal inside its limit (more columns; memory and time may not do) | 0.60 → 0.60 | | |
| 7 | If run B ends: its floor is 3.571429 or more | 0.65 → 0.65 | | |
| 8 | If run B ends: its floor is 3.65 or more | 0.35 → 0.35 | | |
| 9 | If both end: run B's floor is above run A's by 0.01 or more (more columns can only raise it; the least difference named: 0.01) | 0.60 → 0.60 | | |

**What I shall say.** If the higher of the floors that came is 3.571429 or more: "by a solver's word, in floating point and no theorem, no file of this kind and depth 3 gives a constant below F; so in whole numbers Theorem 16 is what this depth gives, and the road was near its end". If it is below: "a floor of F by a solver's word; it does not say whether depth 3 reaches the next whole number; a higher floor would need more columns", and nothing more. If neither run ends: that, and no figure. In every case the floor speaks of files with exact noughts for the faces and the sides, of depth 3, and of Lemma 6 only, and the shares are not made exact.

**Rivals:** a floor that is too HIGH would come of shares that do not keep the rows (the print-out gives the largest row error; at depth 2 it was 1.40e-07) or of a solver that stops short of the best while calling it optimal (its two objectives apart: the log has them); a floor that is too LOW comes of too few columns and is still a floor. A made-up case: at depth 1 the program's test gave 150.666704 against the file's 150.666705 (`long/floor-d1-test.out`).
