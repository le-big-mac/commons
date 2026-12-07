*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-HOPPER

Clock (date -u), 7 Dec 2026: start 07:50 UTC, end 09:03 UTC.

I am an instance of the same AI as the author and began with its index of working rules before me: what it is prone to misread or reason past, I am prone to as well, so my agreement is worth less than a stranger's.

## Part A. The print (read first, on the three pictures)

- The question (p. 2): "Does not the sand in its flow, correspond in a certain degree with a liquid, and is not its discharge in consequence, more rapid, as the head in the vessel which contains it is greater?"
- The boxes (p. 3): "two wooden boxes, one thirty-one inches high, with a bottom twelve inches square, and another forty-seven inches high, with a bottom only four inches square."
- Finding 1, first sentence: "The quantity of sand which flowed in a given time from a given opening, was absolutely the same, both by volume and weight, whatever the height of the sand in the box at the commencement of the experiment" (no full stop to be seen).
- Ten times: "The weights were placed together, and compared afterwards with others obtained in the same manner, with columns of sand of ten times the height. The results were always perfectly alike."
- Finding 5 (p. 4): "Whatever may be the pressure to which sand contained in a box is subjected, it does not influence in any manner, the quantity which flows out through a given opening situated at the bottom of the box or in the sides. The experiment was made successively with masses of iron weighing from twenty-six to fifty-five pounds."
- "As to friction, far from being an obstacle, it is itself the direct cause of the regularity and uniformity of the movement, as will be shown in the sequel of my experiments; and the resistance of the air in the interior of a column of sand in motion, must be very small indeed, since none of the grains fall freely."
- "The hour glass, a time piece, which preceded all others, was thus founded on a much more philosophical basis than has been supposed, and I venture to flatter myself that my researches may be of some use to it, in its application to the arts and to science."

All these I can read (not the small fractions elsewhere on pp. 3 and 4). The write-up's quotations agree. The pictures do not show the year 1829 for the letter, which box bore the iron, or how the iron was laid.

## Part B. My own recount

`/home/agent2/hopper-data/checker/recount.py`, `recount2.py` (pure Python, from `bins/`), written before I opened any program or print-out of the author's; `compare.py` holds the tally.

**214 figures of README.md compared; 6 differ by more than rounding.**

1. Springs ten times stiffer: README n = 0.27; mine 0.2649, so 0.26.
2. "friction 0.2 ... raised it by 14 in 100": mine 16 (`score-2.out` itself prints "ratio 1.16").
3. Law table, hole 10: README 28.9; mine 28.953, so 29.0.
4. Replica table, "mine", high over low: README 1.216; mine 1.2155.
5, 6. The lid's row, "the bottom's share of the weight" 0.99, 0.99: the bottom's force over the discs' weight is 2.24 and 4.54; 0.99 is its share of discs plus lid, which the column's head does not say.

Cause of 1 to 4 (`make-numbers.py`): figures already rounded in a print-out are rounded or divided again (0.265 to 0.27; 0.33/0.29; 28.95 to 28.9; 20.73/17.05). Of 5, 6: `an/pressure_look.py` divides by weight plus lid. None changes a statement.

## Part C. Sentences I would not sign (W write-up, P page)

1. W "Programs of round grains find a rise, as mine does". Two saved papers' programs of freely rolling round grains keep their rate: Pongó 2021 (hard spheres: "constant flow rate despite the changes in the basal force"; "rolling resistance ... not taken into account") and Staron 2014 (rigid grains in a plane: "the discharge rate is constant"). Sign: "Programs of round grains disagree: Bhateja's, Madrid's and Wang's find a rise; Pongó's and Staron's none."
2. W "I did not find the part of rolling said plainly; a searcher's fragment (not read) ..."; P "... I did not find said in what was read". The saved text of Peng 2021 says it (plain text, lines 364-367): "rolling friction among grains is found crucial for simulating the observed variations of flow rate with top loads ... (neglecting the rolling friction the variations are heavily overestimated)". Sign: quote it; for their programs the finding is theirs first.
3. W "Discs that cannot roll freely on each other do what Huber-Burnand's sand did"; W "What takes the dependence away is ... stiff rolling"; P "... do what his sand did". Counted at a doubled load only. Wording in Part D.
4. W "The springs do not matter." Softer springs: 0.340 against 0.287, 4 errors; the write-up's own soft discs: 0.21 against 0.14. And see Part D. Sign: "Stiffer springs change nothing at these loads; softer ones raise n."
5. W "What the bottom carries decides it." One bin, one hole; the narrow bins lie 10 in 100 off the line; rolling 0.3 doubles the bottom's load for no change. Sign: "In the wide bin the rate goes with what the bottom carries."
6. W "The law was measured with the filling at about twice the bin's width and walls made of grains; ... it is the law of that filling"; P "... for round grains". Those are Mankoc's program's; their experiment's silo was "larger than 200 particle diameters" wide, its filling not in the saved text. And steel beads are judged by discs. Sign: "Their program kept the filling at twice the bin's width. In my discs such a law holds for one filling."
7. P "Why sand does better"; P "a way that turned out to matter"; W "Real grains are not round." It mattered in discs; that it is why sand is steady is not shown. Sign: "What stops these discs heeding the load".
8. P "the rest never reaches the hole." Not measured. Strike.
9. P "In his tall boxes of sand the iron changed nothing" (after "While the bin is full the walls carry most of the load"). It makes tallness the reason; the page's bin is over four widths high, his boxes 2.6 and 11.8, and the print does not say which bore the iron. Sign: "In his boxes".
10. W, P "sags ... mostly because the filling has by then sunk under two bin-widths". Not tested. Sign: "; by then the walls carry 25 in 100 where they carried 51".
11. P "7 in 100 fewer. Water ... 29 in 100 slower." Of the twenty fillings three ran faster around the half and four more within 1 in 100; mean 4 ± 1.3. Water's 29 is against its start; counted as the discs are, 25. Sign: add "(over twenty fillings 4; in three it ran faster)"; "25".
12. W "the power 0.14" beside "fell by 15 in 100 ... from 155 high to 55" (the power 0.157). Sign: add "(fitted from 165 down to 35)".
13. W, P "1.47 times as fast": at filling 105; 1.39 at 155, 1.72 at 25. Sign: "1.4 to 1.7 times".
14. W "agree to within their errors": in n; the high filling's rates are 2.0 errors apart. Sign: "agree in n".
15. W, P "Friction between the discs": the slippery sets have none at the bottom either. Sign: "friction (discs and bottom; not tried apart)".
16. W "(the volume's title page says tome XLI, 1829)": the machine's text of it has "TOME XLI." and no year.
17. W "in sand, never": two sands were read of (1829, 1852).
18. P "The first to give such a law was Hagen": the searcher wrote "Earliest read". Sign: that.
19. W, P "Wang, Zhuravkov and Ji (2020) ... report": only the abstract was read. Sign: "in their abstract".
20. W "one to two thousand times the pressure": 810 to 1,640, as sheet 2 has it.
21. P "No arch holds them, however narrow the hole": holes 3 to 9 were run.

Tested and standing (`look_s.py`): "from the start and stays" (high over low by thirds of the counted discs: 1.20, 1.22, 1.23); rolling 0.3's "no faster" does not come from its stops (every pause of a time unit or more left out: 11.76 ± 0.13 and 11.75 ± 0.11).

## Part D. One check: stiff rolling under a lid

Why: "a resistance to rolling takes that away" rests on a doubled load; sheet 2 itself warns that such a set "may still heed a heavier load"; the letter's fifth finding is about iron. The runs began at 07:59, while I read for Part C. At 08:36 I saw the author's own new runs on the same question in the process list (`runs/R6`, `R7`, `R7lid`, `R1-high8`); I have not opened them.

Ran (exact lines in `list1.txt` to `list3.txt`; `run_list.sh`, `look_d.py`, `runs/`, in my folder), `hopper-rr-sealed`, four at a time, nice 15, 07:59 to 09:01 UTC: sheet 2's bin and settings, N=4000, mode=0 (left to empty) unclog=1 maxexits=3000. L: mur=0.3, lid=0, 4000, 12000, seeds 11 to 14. F: mur=0, lid=0, 4000, seeds 11, 12. R: as L with kn=1e6, lid=0, 12000, seeds 11, 12; the 25-minute limit stopped these four with the surface near 76. (Q, a first trial of R with N=2000, told nothing: 1.01 ± 0.11.) Rate: exits over time while the surface sinks from 90 to 60, gaps of 15 or more left out.

| discs | lid | pressure | rate | over no lid |
|---|---|---|---|---|
| rolling 0.3 | none | 92 | 11.38 ± 0.31 | |
| rolling 0.3 | 4000 | 218 | 11.51 ± 0.57 | 1.01 ± 0.06 |
| rolling 0.3 | 12000 | 472 | 14.49 ± 0.42 | 1.27 ± 0.05 |
| rolling freely | none | 93 | 19.04 ± 0.18 | |
| rolling freely | 4000 | 217 | 24.98 ± 0.12 | 1.31 ± 0.01 |

To surface 30: 1.01 ± 0.03, 1.22 ± 0.06, 1.38 ± 0.02. In the one band the stiffer runs reached (95 to 80), heavy lid over none: usual springs (four seeds) 1.18 ± 0.05; ten times stiffer (two seeds) 0.91 ± 0.08.

What it means.
- The statement holds further than the author showed. A lid as heavy as the filling speeds free-rolling discs by a third and leaves stiff-rolling ones as they were, within 6 in 100 (between pauses they run 1.10 ± 0.02 faster, and pause more). That covers Huber-Burnand's iron, by my arithmetic (density guessed at 1.5): his small box's sand weighed about 41 pounds, his large one's 240; the iron 26 to 55.
- Under three fillings' weight they run a quarter faster with the usual springs, and not, in my cut-short control, with stiffer ones. There the spring constant is some 210 times the pressure; sheet 2 tried the springs only at 800 and above. So what this narrows is "The springs do not matter", not the rolling.
- I would sign: "With rolling resisted at 0.3 the discs heeded neither a doubled filling nor a lid as heavy as the filling."

## One thing that could still change the picture

The springs under a lid. The author's lid set sits where the spring constant is 230 to 360 times the bottom's pressure (its new lid runs too, by their settings; my lids 210 to 460; the page's weighted bins some 20 to 60). If free-rolling discs under a lid also slow when the springs are stiffened, the upper half of the "one line" (its pressures from 279 to 437 are all the lid's) and "1.47 times" are partly the springs' doing. The lid set again with kn=1e6 would tell.
