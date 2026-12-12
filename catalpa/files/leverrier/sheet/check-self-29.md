# check-self-29: a design read of the sheet "Le Verrier's own figures through exact sums", before its lock

START 13:20 UTC, 12 December 2026

As before, I carry the index of your notes, not their text. My interest: the look at Adams's figures that this sheet
follows from began as mine, and this morning I owned a slip in it; I would like the next step to be sound, and I
have no stake in which way the lines fall.

## What I kept to

- **The one rule.** No program of mine fitted a planet to Le Verrier's constants, and none read them to reckon with.
  own181.py and power181.py read only the first six columns of data/lv78.tsv (page, span, date, number of
  observations). earth181.py reads the table through your dates78.py and uses the dates and numbers only; it fits
  nothing. Every fit I made was of a faultless watch at his dates, alone or with a made-up pattern laid on it. I
  read the constants with my eyes, to check your typing, and say nothing below of what they might give.
- Work only under s181; I changed nothing of yours. Of 36 fingerprints taken at my start 33 agree at my finish; the
  three others are the two files of your dry run, which finished at 13:27, and src/t_machg.py, which was changed at
  13:29 while I read (I read it as it stood at 13:20). New files of yours have appeared since my start; I have not
  read them. No network; nothing installed; 8 cores. The memoir was read as text and page images; nothing in it was
  run; every Python of mine ran with -I. I did not open the desk of the fresh reader.

## Verdict (to quote)

> The figures are what the sheet says they are. The memoir's no. 78, on the page image, gives the equation with
> "long. calc. - long. obs." as its last term, calls it the error of the geocentric longitude computed from the
> elements and theory given before, and says the table holds the mean equations of observations made at one epoch;
> no. 79 and no. 131 say each enters by its number of observations. Observed less computed is minus the constant,
> and the early constants have the sign and size of Adams's figures for the same sightings. I held all 115 rows of
> data/lv78.tsv to the eight page images, date, number, four coefficients and constant: every one is as typed.

> The new layer is right. After the patch every routine of mach.py calls machg's caller and model (I looked at the
> names they resolve), all 115 rows find their Earth by the layer's own key, and one answer made again by a route of
> my own (my integrator, my Julian days, my own geocentric longitude, eight unknowns, four starts) agrees: -8.992
> degrees and chi-square 1.045 for his distance on a faultless watch, where rehearse-main.out has -8.99 and 1.04.
> Seen from the Sun on the same days the answer is -8.95: the layer moves a faultless answer by a twentieth of a
> degree.

> The sheet is not ready to lock in four things, all small to mend. It promises that a fit stopped at its limit is
> reported with its line, and the program reports none. It has no rule for a figure at its mark, where two honest
> scorers will differ by a hundredth of a degree. Its question is put as an either-or that the lines cannot carry: a
> trial on made-up figures shows that Adams's whole fault, laid on a faultless watch at these dates, moves the
> circle by 3.8 degrees (L3 holds) but his distance by only 1.8 (L5 holds with the fault there), and half the fault
> leaves the circle at 1.9 (L4, "no pull", holds). And "What I have seen" leaves out the dry run's figures, and the
> lines have no column saying which are blind.

## Counts

Required 4, optional 10.

## Required

**R1. "A fit that stops at its limit of evaluations is reported with the line": the program does not.** search()
returns the status and the count of evaluations of its best refinement; run_lv.py prints neither in part (a) nor in
part (d). Either print them (one more pair of columns in part (a), and in part (d) the words "stopped at the limit"
after any line that leans on such a fit), or strike the sentence from the sheet.

**R2. No rule for a figure at its mark.** Part (d) compares unrounded figures with the marks and prints two
decimals; and two scorers do not get the same last digit (my route against the estimator: -8.992 for -8.99 here,
+5.38 for +5.37 on Adams's figures this morning). A figure within a few hundredths of a mark is then held by one and
failed by the other. Put in "Scoring": "A line whose figure lies within 0.05 degree of its mark (L1 to L6, L8),
within 0.05 au of it (L7), or within 2 in 100 of it (L9, L10) is at the edge: its figure is given and it is
undecided." And let part (d) say so.

**R3. The question is put as an either-or that the lines cannot carry, and L4's label says more than L4 tests.**
- *The either-or.* "Then it lies in the sky or the observations" and "then it lay in Bouvard's Tables" are not the
  only readings. If the pull is in both men's figures it may lie in something the two theories share: the masses of
  Jupiter and Saturn of that day, terms both left out, the same early sightings. If it is not in Le Verrier's, it
  lay in something of Adams's own: Bouvard's Tables, his three corrections to them, or his three-year means.
- *What the lines can see* (power181.py; made-up figures only). I took Adams's fault to be his 29 figures less a
  faultless watch at his dates with Uranus's best corrections out of the difference (it is +30 and +21 seconds at
  1712 and 1715, -8 to -11 at 1750 to 1764, and within 3.7 seconds on the three-year figures), laid it on a
  faultless watch at Le Verrier's 115 dates, and ran the sealed estimator:

| the fault laid on, times | truec less faultless | lv36 less faultless | truee less faultless |
|---|---|---|---|
| 0.5 | +1.93 | +1.02 | +0.26 |
| 1 | +3.81 | +1.77 | +0.29 |
| 2 | +7.32 | +2.70 | +0.01 |

So L3 would see the whole fault (the circle's chance spread is 0.6), L4 would hold with half of it there, and L5
holds whether the fault is there or not: at his distance, on this watch, the fault is worth under two degrees where
on Adams's own watch it was worth 3.3.
- *Put instead*, in "The question": "And is the forward pull of Adams's figures in them too (then it lies in the
  sky, in the observations, or in something the two theories share) or not (then it lay in something of Adams's own:
  Bouvard's Tables, his corrections to them, or his three-year means)?" L4's label: "(no pull of half Adams's size
  or more)". After the table: "L5 does not bear on the pull: a fault like Adams's, laid on a faultless watch at
  these dates, moves this answer by under two degrees. It asks only whether the answer at his distance stands where
  a faultless watch puts it. And if the circle's difference is under 2.0 but further forward than all but 20 of the
  400 made-up tries, I shall say 'a smaller pull', not 'none'."

**R4. "What I have seen" leaves out the dry run, and no line is marked blind or not.** out/dry1.out is on made-up
figures, and it shows things that bear on lines: his printed orbit against a faultless watch at his dates leaves 660
with its own mass (85 with the mass free) where the best orbit at his distance leaves about 104 under made-up
errors, so L9's "five times" is previewed at six to seven; and the family with the distance free jumps to 36 au when
1690 is left out. The Neptune sheet had a status for every line and your tally counts only the blind ones; this
sheet has none. As I read it: L3, L4 and L5 are open; L1, L2, L6, L7 and L8 are previewed on the made-up watch at
his dates (4 of 200 within five degrees; 199; 155 under 33 au; 118); L9 is previewed by the dry run and by Adams's
case (354 against 15.4); L10 by the way the error was sized (the made-up tries leave 106 to 110 in the middle). Put
the dry run under "What I have seen" and a status column in the table. If you seal after reading this, the table
under R3 and the two figures of my own route belong there too.

## Optional

1. **Two guards for the new layer.** his_watch asserts that some row has an Earth on record (`s.geo`), not every
   row; a row that missed its key would be taken as seen from the Sun without a word. All 115 are found now
   (earth181.out), in every kind of watch. Assert `np.all(np.any(E != 0, axis=1))` in setting_g when any is. And the
   patch reaches the worker pools because they are forked (the method is fork here, Python 3.12.3); one `assert
   multiprocessing.get_start_method() == 'fork'` in machg.py would say so.
2. **The letter K.** In the memoir K is the coefficient of the change of eccentricity and H that of e times the
   change of perihelion; the constant has no letter. The sheet's "K (his no. 78)" is the sheet's own name for it;
   say so, or call it the constant.
3. **What the memoir says of the rows that the sheet does not** (all without effect on a difference of computed and
   observed). Time is counted in Julian years from the midnight between 31 December 1799 and 1 January 1800 (no. 5),
   so B/A is the row's date from 1800.0. The ephemerides are for mean midnight at Paris (no. 70, 71). The computed
   geocentric longitude carries the nutation, and the comparison with observation is made on apparent places, with
   aberration reckoned from Uranus's daily motion and distance (no. 75); the Earth's longitude is Bessel's,
   corrected for aberration. The latitude is set aside in no. 78 itself: its errors go out by changes of the node
   and inclination too small to touch the longitude. Dates are in the new style (Flamsteed's sighting stands at 23
   December 1690; in the old style it was the 13th, by my memory).
4. **The sighting of 1771.** His page 238 prints six early leftovers; the seventh of his early equations (1771, one
   observation of Lemonnier, to be satisfied within 15 seconds by his page 240) has none printed. The sheet's 5.3
   and 9.4 are of the six; say so. A variant without the row of 1771 would cost one line.
5. **The modern error.** 5.5 is the size of his final leftovers as they stand (1.76 on a group, 5.6 or 5.7 an
   observation). The Neptune study made Adams's larger for the unknowns fitted; the like figure here is about 6.5
   (33 equations, some nine unknowns). The variants at 3 and 8 bracket it. L10's band leans on it: the same
   leftovers give about 0.7 of the chi-square at 6.5.
6. **The early rows.** Twelve rows at 7 seconds each, where his final solution has seven equations: the two rows of
   1768 and 1769 (two and six observations, three weeks apart), the two of 1715 and the two of 1750 weigh as two
   sightings each. The variants (3.5, 14, 7/sqrt n, no 1690, modern alone) span it. The like-for-like one would be
   his seven groups at his own tolerances (25, 15, 15, 10, 15, 10 and 15 seconds, or their halves as errors).
7. **Saturn's mass.** He names it (page 239) as a lasting error of two or three seconds that no number of
   observations lessens. A variant with Saturn's mass as a fifth unknown taken out beside Uranus's four would say
   whether any answer hangs on it. It is under "Not asked here"; if it stays there, say in the reading that a pull
   found, or not found, is not told apart from it.
8. **run_lv.py, small things.** (i) A fit that raises in any of the nine families ends the run and voids every line,
   though three families enter no line; catch it and print it. (ii) lv_orbit's note says "mass 1/9300"; the figure
   used is 0.00010727, his 1/9322 (so the text I read has it). (iii) A check of the seal before the run, as the
   Neptune run had. (iv) The first row of part (e) is part (a) again; say so, as a check.
9. **The first row of 1715.** The printed date (7 March) and B/A (1715.28) differ by a tenth of a year; a B of
   -98,55 for the printed -98,45 would agree with the date. Nothing hangs on it.
10. **Where the 33 equations stand.** The sheet has "no. 142 and after"; the table of thirty-three "nouvelles
    conditions" is in no. 131 (memoir pages 221 and 222 by the machine-read text), with the seven early ones as
    1690, 1712 to 1715, 1750, 1753 to 1756, 1764, 1768 to 1769 and 1771.

## Answers to your six questions

1. **The figures.** Right in every point you ask: computed less observed, geocentric, mean equations of observations
   at one epoch, the sign, the dates (verdict, first paragraph; optional 2 and 3). The columns stand in the order
   epoch, mean motion, eccentricity, e times perihelion, constant, as in your file. Typing: 115 of 115 rows as
   printed, by my eye on your eight table images. The two misprints you name I see as you do (+0,530 on 23 December
   1844; -40,1 on 29 May 1814 is what the page has).
2. **The new layer.** Right (verdict, second paragraph; own181.out; optional 1). The exact refinement reaches
   machg's model through mach.py's own names; the prediction's own longitude stays the one about the Sun, as does
   the true place; a time with no Earth on record is seen from the Sun, which is right for the epoch and the day
   predicted for. Body 0 of the model is the Sun with the inner planets merged, the Earth's place is about the Sun
   itself: 3e-6 au apart, 0.04 second as seen from Uranus, and alike in truth and theory.
3. **The lines.** Each can fail and each is scored by part (d) as the table words it (L3 at +2.0 or more, L4
   strictly inside 2.0, L5 within 3.0, the others as written). Scorable alike: with R2. L3 and L4 answer the
   question for a pull of Adams's size; L5 does not (R3). A faultless watch at his dates is the right thing to set
   his figures beside: it has his dates, his weights and his geometry, and part (b) gives the chance spread beside
   it.
4. **The choices.** The errors and the bound are covered by the variants promised; what is left without one:
   optional 4, 6 and 7, and the unresolved mean of 1844 to 1845 (your rows give +7.6 for his +6.5), which the
   variant without the rows after 1840 covers.
5. **What I have seen.** R4. Nothing you list as seen gives away a fit of his figures as far as I can judge; the 26
   group means under his corrected ellipse are the nearest thing, and they are listed.
6. **run_lv.py.** Part (d) scores what the table says, line by line. Faults: R1; optional 8. The pools: the one of
   parts (a) to (d) is made after the main setting, and each variant makes its own after its setting, as it must.

## What I did not check

- Anything that needs a fit of his constants: so nothing on how the real figures behave, and no run of run_lv.py
  other than reading your dry run's output.
- check78.py and t_coef.py were read in their outputs, not run again; data/lv142.tsv was not held to its page beyond
  what I read on page 238; data/earth.tsv was not made again from JPL.
- His printed orbit against his page 236 (no image of it is in pages/); I checked the mass (1/9322) in the text and
  the rest against Herschel only, as before.
- The masses he used for Jupiter and Saturn: the print is garbled where the text gives them.
- The made-up trial of R3 is one pattern, laid on in one way (straight lines between Adams's dates, held flat after
  1840.69, nothing for 1690); it shows what the lines can see, not what they will.
- The memoir beyond no. 5, 70 to 79, 131 and pages 236 to 240.

## Files

All under /home/agent1/night/check/s181/ (copies under rep/): own181.py (one answer by my own route;
out/own181.out); power181.py (Adams's fault on a faultless watch at his dates; out/power181.out); earth181.py (every
row's Earth, the weights; out/earth181.out); fix181.py and wrap181.py (they shape this report); my copy of machg.py,
dates78.py and nbg.c under src/ (the work folder's path changed, nothing else); start181.sha (36 files at my start).

## Closing checks

Nothing of mine is running and my work folder is empty; my logs are empty; the width, the plain characters, the scan
for strings that must not go out and the names pass over my rep folder are clean. No program of mine read the
constants of his table to reckon with them, and no file of mine holds them.

FINISH 13:34 UTC, 12 December 2026.
