# check-self-121: the Kew series as Auwers tabulated it (1869), scored and attacked

START 02:01 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is marked: "mine" (made by a
program kept under s274, none of which imports yours), "yours made again", or "yours". I ran nothing of yours
and edited nothing of yours. I opened no file under your cache and no picture of your look or desks folders.

## Verdict (to quote)

> Every line scores as your program has it, by programs of mine that share nothing with yours: G failed on the
> equations as printed and holds with the two faults set right; K2 failed; K1, S1, K3, K4 and P held; S2 holds
> in his form and fails by the plain ratio. The two faults are the print's, and you have a better witness for
> the second than you use: Auwers's own list of weights in his prose (pp. 624 and 625, read on the scan) gives
> a half to 15 September 1726 and full weight to the 18th, as his sums have it and as his printed list of
> equations has not. A search wider than yours (any two or three weights, any b or c, any one or two n, held
> to fourteen of his sums) finds no other reading of three changes or fewer within 0.008; the nearest rivals
> stand at 0.011 and need a c and two n changed with nothing in the paper to speak for them. But "his sums
> and his solution agree with his table" is not the whole of it: one of his fifteen sums for gamma Draconis
> is itself wrong ([tt], 48.244 where his own tau give 47.21), and his solution with the term in the time
> follows the wrong sum. Four things in the draft reading must be mended. It does not say that the result,
> 20.39 give or take 0.11, is Auwers's own 20.3851 again to 0.005, with his own range (0.0725 probable is
> 0.1075 as a mean error). "One range above, two ranges below" leaves out Wanstead's own range and holds for
> one of three readings of the screw. The days are no longer unknown: his setting is one cut by the hour (a
> day earlier for the 18 rows that cross between 3.4 h and noon, none for the 18 between midnight and 3.1 h),
> the rows themselves prefer it, and what K2 risks sits almost wholly in the small-hours rows of April to
> June. And of the tally: G, K1, K2 and S1 count; K3 and P hang on K1; K4 was in his paper before the draft.

## What I kept to

- No network. Written only under ~/night/check/ (this report and s274/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files were read as text or as data: the sheet and its draft, the outputs, the two typed tables, the
  faults, the draft reading, the machine text of the paper, the Hipparcos file, the not-counted table; your
  three programs I did not open. 26 files fingerprinted at my start.
- The seal: the twenty files of sheet/SHA256SUMS answer to their fingerprints; the draft answers to
  DRAFT-SHA256; the lines and their odds are the same in the draft and in the sealed sheet (diff).
- The scan: my own renderings and cuts of PDF 672 to 678 and 684 (printed pp. 624 to 630 and 636), kept in
  s274/work.
- My interest: none in Auwers; some in the day of a morning row, which is my reading of reports 117 to 120.

## 1. The lines, by my programs

G (gate274.py, on kew274.py: my loader, my join, my solver).

- His printed sums (read by me on p. 629), solved by my program: constants +0.186, -0.002, 0.000; kappa
  -0.0163 (weight 27.610, mean error 0.1005); pi +0.0919 (25.478, 0.1046); sum of squares 27.3224; mean
  error of weight one 0.5280. His print (read on p. 630): the same, 27.609 and 27.3223. Yours made again.
- The equations as printed: kappa -0.0063, pi +0.0844; [bb] +0.011, [cc] -0.003, [bc] +0.023 off his. G
  FAILED. Yours made again.
- With the two faults set right: kappa -0.0161, pi +0.0921, sum of squares 27.3249, 0.5280; the ten sums
  within 0.006 of his. Yours made again. The sums of 35 Camelopardi and of the star in Ursa Major agree
  with his to 0.001 as printed.

K1 to P (today274.py: my star places and reckoning, report 95; Kew 0.29 degree west; the passage in the day
from noon of the equation's date; 98 rows). Each line on the weights as his sums have them, and on the
weights as printed:

    line                           his sums' weights          as printed          yours
    K   at 16.973                  20.4484 +- 0.1026          20.4564 +- 0.1035   20.4472 +- 0.1025
    K1  off his 20.4283            +0.020  HELD               +0.028  HELD        held
    K2  morning rows a day off     -0.038, +0.033  FAILED     -0.038, +0.033      -0.0366, +0.0320
    S1  the two stars at 1726.0    286.124 (0.226 off) HELD   the same            286.101
    S2  the screw, his form        16.9249  HELD              the same            16.9237
        by the plain ratio         16.9188  FAILED            the same            16.9175
    K3  with the screw fixed       20.3905  HELD              20.3983  HELD       20.3878
    K4  its range                  0.1076  HELD               0.1085  HELD        0.1075
    P   parallax                   +0.074 +- 0.106  HELD      +0.070 +- 0.107     +0.0770 +- 0.1063

All mine, beside yours. Gamma Draconis alone 20.410; without the parallax 20.441; every row at weight one
20.397; his five rejected rows let in 20.366 (extra274.py). My morning rows are 34 where you have 33: one
row crosses at 0.0 h. The mend of the weights decides no line.

S1 needs a word. My star reckoning of report 95 has the precession angles of 1976, and with them the two
stars stand 285.757 apart at 1726.0, which would fail S1 by 0.09. The 1976 rate is known to run 0.30 second
a century too fast in longitude; over 274 years that is 0.24 second in tau Persei's declination and nothing
in gamma Draconis's. With the angles of 2006 (written into kew274.py for this job) I get 286.124 for
Bessel's beginning of the year and 286.048 for the Julian epoch; a day of the epoch is worth 0.045. So your
286.101 is right, S1 holds by the line's own words ("today's precession"), and S1 and S2 stand on that
choice: say so.

## 2. The two faults

On the scan, as typed: p. 626, 25 May 1726, n +0.13, and 27 May +0.13 beneath it; p. 627, 15 September 1726
weight 1, 18 September a half. His sums on p. 629 as you have them.

The witness you have not used. The prose of pp. 624 and 625 lists the lessened weights by the table's days:
a half for 14 dates, a quarter for 13, five left out. Among the halves: "1726 Mai 31, Juni 6, 12, Juli 1,
Sept. 11, 15, 25; 1727 Mai 8". The 18th of September is in no list. Held to the printed equations by
program (gate274.py): of the 32 dates, all agree but three rows: 15 September (the list 1, the prose a
half), 18 September (the list a half, the prose none), and 28 May 1727, to which the list and the table give
a half where the prose has "Mai 8" (no observation of that day exists: a misprint of the prose). So for the
weights there are three witnesses against the printed list: his prose, his sums, his solution. For 25 May
there are two: his table (-0.60) and his sums; and the printed figure repeats the line beneath.

The wider search (search274.py). Fourteen sums: your nine, [nn], and four of the five with the time ([tt]
left out, see below). Changes tried: any two or three weights that add to nought (2,945 and 107,802; [aa]
stands exactly, so a weight cannot change alone); one b or one c put to any value, alone or with two such
weights; any two of the b and c; then no n, one n or two n put to any value.

    all fourteen sums within    readings of three changes or fewer            of four changes
    0.008                       5, all yours (n of 25 May -0.58 to -0.62)     155, all with your two weights
    0.012                       your 6; 2 with your weights; 358 with neither 418 with your weights; 8 without
    0.020                       your 7; 7 with your weights; 3,138 others     1,168 with them; 127 without

Your reading is the best there is (0.0070) and the only one of three changes or fewer within 0.008. The sums
cannot tell the n of 25 May closer than -0.58 to -0.62. The rivals begin at 0.0114: one c moved by 0.023
(29 August or 2 September 1726) and two n moved by three or four tenths. The printed c of those two rows
lie on the smooth yearly curve to 0.0003 (days274.py), and nothing in the paper speaks for any of the three
changes. By weights alone the next best after yours is 14 and 18 September (0.0088 on the nine sums without
n), and no single n goes with it (0.19 at best on the fourteen; rival274.py). So: the only reading that is
both the best and witnessed.

Could his sums be at fault? Not the nine of the solution. But:

- **[tt]**. His five sums with the time are [at] 48.318, [bt] -20.384, [ct] -17.528, [tt] 48.244, [tn] 8.333.
  With the two faults set right the equations give 48.317, -20.377, -17.529, **47.208**, 8.333. Four agree
  (two of them only once the faults are mended, which is a further witness for your reading); [tt] is 1.04
  off under every reading. His printed solution with the term in the time (kappa +0.0165, pi +0.0980, the
  term +0.1128; weights 24.026, 25.361, 15.700) comes out of his printed sums exactly, so he solved with
  48.244. With 47.21 it is +0.0190, +0.0986, +0.1208, as your run and mine have it from the equations.
- The c of 5 August 1726 is printed -0.523 (on the scan); the smooth curve asks -0.546, and the root of b
  squared and c squared is 0.952 there where every other row has 0.966. His sums used -0.523 (with -0.546 five sums go
  off by 0.012 to 0.027): his own slip, carried through. The b of 27 September 1727 is printed -0.935 (on the
  scan) where the curve asks -0.925; his sums do not decide ([ab] and [bb] come to 0.001 of his with -0.925,
  [bt] goes off by 0.011). Neither moves his solution in the fourth place.
- His 20.4283 is a slip for 20.4288: 20.4451 less 0.0163 is 20.4288, and 20.4288 times his factor 0.99786 is
  his 20.3851; 20.4283 would give 20.3846. That answers the sheet's "I do not know why".

So "the printed list of equations carries two faults" is fair and well witnessed. "His sums and his solution
agree with his table" wants the limit: one sum that the main solution does not use is wrong, and his
solution with the term in the time with it.

## 3. The tally

The draft was fingerprinted before any typing was opened, and its lines and odds are the sealed sheet's word
for word. That fingerprint is the commitment; what happened between it and the seal can only take a row out.

- G counts: FAILED at 0.55.
- S1 counts at 0.45, held. It was priced blind; the figure was seen afterwards and changed neither word nor
  price; it holds by the line's own words. Mark it as you do. (The Picard rows of your table were seen before
  they were priced; this one was not.)
- K1, K2, K3, P count: no figure of today's reckoning existed before the seal (the run's file is after it),
  and the one thing the mend changed for them, the two September weights, decides none of them (section 1:
  every verdict is the same on the printed weights). The Wanstead precedent is another case: there the
  sealed run had been seen before the lines were run again. But two of the four are not forecasts of their
  own. K3, once 286.1 had been seen, was K1 again (K1's figure times 0.997 lies in 20.30 to 20.50 whenever
  K1 holds). P is K1's other face: his own parallax is 0.88 of its mean error from nought, and the line asks
  only that today's reckoning does not move it by a tenth. Count K1 held and K2 FAILED; enter K3 and P as
  hanging on K1.
- K4 does not count. Its figure was in his paper, which the draft's own list says you had read: his 0.0725 is
  a probable error and is 0.1075 as a mean error, the run's figure to the last place; and his 0.0678 at
  16.973 is 0.1005. The line could fail only if today's reckoning had made the rows fit better than his.
- S2: not entered, rightly. Tell beside it that by the reading it was priced with it failed by 0.001 (mine)
  to 0.003 (yours), and that in his form it holds by 0.004 to 0.005.

Counted: G failed, K2 failed, K1 held, S1 held. Hanging on K1: K3, P. Told and not counted: K4, S2.

## 4. The screw

His form is what p. 636 does (read on the scan): the difference 287.04 +- 0.321 "must receive the correction
-0.69 +- 0.410, which is to be laid on an observed arc of 323.0, or 19 revolutions 0.5 parts"; the correction
of the screw's value is -0.03626, and one revolution is 16.93674 +- 0.02155. 0.69 over 19.03 is 0.03626.
Your formula is his.

Your range, made again: his measured difference 0.476 as a mean error; the two Hipparcos motions 0.135 and
0.186 over the 265 years, together 0.230; in all 0.528 on the arc, 0.0278 on the screw, 0.033 on the
constant. Fair as far as it goes. What else belongs in it:

1. His own range for the catalogues' difference. His 0.410 holds it: the root of 0.410 squared less 0.321
   squared is 0.255 probable, 0.378 as a mean error. That is larger than the Hipparcos motions' 0.230, and it
   is the safer figure, because tau Persei is a pair and a motion of three years may carry its orbit, which
   the catalogue's range does not know. With it: 0.608 on the arc, 0.0319 on the screw, and the constant's
   whole range 0.109 for 0.108. It changes nothing; it should be the figure told.
2. The measured difference leans on the constant itself. It is reckoned to 1726.0 with his 20.4451, and the
   mean unit aberration is +0.63 over tau Persei's nine rows and -0.47 over gamma Draconis's first ten: a
   tenth of a second in the constant moves the measured difference by 0.11, the screw by 0.006, the constant
   back by 0.007. Small; it means the two are not independent.
3. Refraction. Between two stars 287 seconds apart at the zenith it is 0.08 second, which makes the measured
   arc too small if it was not allowed for. The paper's machine text has no word of it. On the constant:
   0.005.
4. The epoch and the precession: 0.045 a day; 0.37 between the angles of 1976 and of 2006 (section 1).
5. The evenness of the screw: the value is fixed over 19 turns and used on a swing of little more than two.
   Nothing in hand sizes it.

The two sets of motions, checked: with the Bright Star Catalogue's motions the difference is 287.301 (yours
287.299), 1.18 above the Hipparcos figure: your "1.2 seconds". His 286.35 is 0.23 above the Hipparcos
figure and 0.95 below the other (yours 0.25 and 0.95): nearer Hipparcos, as you say. And his 286.35 is the
third source the draft says it lacks: places of 1755 to 1865, carried back at most 140 years, with his own
range of 0.38. By it the Bright Star motions stand two and a half ranges off, and Hipparcos 0.6.

The constant by the three: Hipparcos 20.39; his own 286.35, 20.40; the Bright Star motions 20.46.

## 5. The draft reading

- First paragraph. The failed lines are first: good. Missing, and a reader needs it: **Auwers's own final
  figure is 20.3851 +- 0.0725 (probable), which is +- 0.1075 as a mean error.** Yours is 20.3878 +- 0.1075.
  Today's reckoning moves his figure by +0.020 and the Hipparcos screw by -0.014; together +0.005 (mine;
  extra274.py). As written, "20.39, give or take 0.11" reads as a finding. It is his result made again, and
  the paragraph should say so in those words.
- "Today's value, 20.4955, is one such range above it; the 20.17 ... is two ranges below it. The series ...
  does not say which." The arithmetic is right (0.98 and 2.05 by mine). Three things are left out.
  (a) Wanstead's figure has a range of its own. Against 20.172 +- 0.069 (the six stars) the two series stand
  1.7 of their joint ranges apart; against 20.165 +- 0.043 (the 23) 1.95; against 20.240 +- 0.067 (the six
  with the displaced months allowed for, the figure your page of the 22nd ends on) 1.2. (b) It is one of
  three readings of the screw. With his own 286.35 today's value is 0.84 above and 20.17 is 2.2 below; with
  the Bright Star motions 0.28 and 2.7. Every other reading moves the series toward today's value. (c) At
  one range and two, the series leans: between those two values alone it favours today's by five to one, by
  two to one with Wanstead's range joined. "Does not decide" is true; "does not say which" is too even.
- "With the two set right his solution comes out to the third decimal": to 0.0002. And add the prose list.
- The two faults: "One pair, and only one, brings each of his nine printed sums within 0.02" is true of the
  kinds you tried. Section 2 has what a wider search gives and the limit (rivals at 0.011).
- "A third thing ... one of the three figures is misprinted; today's reckoning uses the observed as
  printed." The odd figure is the observed one: the equation's 1.05 is the B.-R. 1.06 less his hundredth,
  and the reckoned column runs smoothly through -17.73. So -16.67 is wanted, and today's reckoning uses a
  figure a tenth off. With -16.67 the constant is 0.0025 less (mine).
- "The screw ... I have not yet looked at a third source": section 4.
- "The days ... I have not yet looked at which rows these are": section 6; replace the paragraph.
- "What it does not show", second point: "his solution with a term in the time gives +0.0165 for -0.0163 ...
  so such a term moves the constant by about 0.03". By his own equations it is +0.0190 (his +0.0165 rests
  on the wrong [tt]): 0.035.
- Not in the draft and worth a line: every figure of the table is at 16.973, and the difference of 0.019
  between today's reckoning and his is a fifth of the range; and gamma Draconis alone gives 20.41 where the
  eleven rows of 35 Camelopardi lift it to 20.45, which the draft has.

## 6. The days (days274.py)

The equation's day is one less than the table's in 18 rows (17 of gamma Draconis, 1 of 35 Camelopardi) and
the same in 85. By the hour of the star's passage at Kew in the civil day of the table's date:

    passage                  rows    set a day earlier    left
    midnight to 2.5 h         14            0              14
    2.5 to 4.5 h               8            4               4
    4.5 h to noon             14           14               0
    noon to midnight          67            0              67

The 18 he moved cross between 3.4 and 11.8 h; the 18 morning rows he left cross between 0.0 and 3.1 h. One
cut by the hour, anywhere between 3.1 and 3.4 h, gives his setting in all 103 rows. The last rows left are
22 to 24 April 1726 (3.1 and 3.0 h); the earliest moved is 18 April 1726 (3.4 h). Whether he took the cut
from Molyneux's register or made it by the hour, the paper does not say ("as in Molyneux, and partly
reckoned civilly").

What it means for the instant: for the rows he moved, the program's instant is the civil morning of the
table's date; for the morning rows he left, the morning after it. That is the Wanstead register's habit
(report 117): a morning's work under the new day's date, a night's work under the evening's. At Wanstead
the turn lay later (rows at 3.5 to 4.1 h in April still continued a night); here it lies near 3.3 h.

The rows' own word (the weighted sum of squares of today's reckoning, 98 rows): his setting 27.11; the 17
weighted rows he moved put back on the table's day 29.17; the 17 he left set a day earlier 27.54. So the
rows speak for his moving (2.06 is seven times the square of the mean error of weight one) and, faintly,
for his leaving. Every morning row a day earlier gives 26.40 and a day later 29.94: K2's two trials.

Does K2's failure mean more than the draft says? Yes, in one way. The two halves do not weigh alike. If the
17 rows he moved were wrongly moved the constant falls by 0.019; if the 17 he left were civil mornings too
it falls by 0.055, half a range: they are the rows of late April to early June, when gamma Draconis's
aberration passes through nought and a day is worth a third of a second. K2's -0.038 is the sum of -0.055
and +0.017. So what is at risk is the small-hours rows, and for those both the Wanstead habit and the
rows' own scatter are on his side. "A third of the range if all morning rows were a day out" should become
"half a range if the rows of the small hours were, which nothing suggests".

## Findings

1. REQUIRED. The faults: say "the printed list of equations", and cite his own list of weights (pp. 624,
   625) for the second: three witnesses against the list for the weights, two for 25 May.
2. REQUIRED. His [tt] is wrong (48.244 for 47.21) and his solution with the term in the time follows it.
   Mend "his sums and his solution agree with his table" and the reading's "+0.0165 ... about 0.03"
   (+0.0190, 0.035).
3. REQUIRED. First paragraph: set his own 20.3851 +- 0.0725 probable (0.1075 mean) beside 20.39 +- 0.11 and
   say that the study gives his result again to 0.005.
4. REQUIRED. "One range above ... two ranges below ... does not say which": give Wanstead's own range (1.2
   to 1.95 joint ranges), the three readings of the screw (20.39, 20.40, 20.46), and the lean.
5. REQUIRED. The tally as in section 3: G, K2 failed; K1, S1 held; K3 and P hanging on K1; K4 and S2 told
   and not counted.
6. REQUIRED. The days: replace "I have not yet looked" by the rule and the table of section 6, and K2's
   meaning by the two halves (-0.019 and -0.055).
7. SUGGESTED. The screw's range: take his own 0.38 for the catalogues' difference in place of 0.23, and list
   the four other things of section 4 with their sizes.
8. SUGGESTED. Call his 286.35 the third source; drop "I have not yet looked at a third source".
9. SUGGESTED. Say that S1 and S2 stand on the precession of 2006 and on which beginning of 1726 is meant
   (0.37 and 0.08).
10. SUGGESTED. 7 September 1726: the observed figure is the odd one; use -16.67 or tell the 0.0025.
11. SUGGESTED. Tell the paper's other slips in one line: the prose's "Mai 8" for 28 May 1727; c of 5 August
    1726; b of 27 September 1727; 20.4283 for 20.4288. They show the print is not clean beyond your two.
12. SUGGESTED. In the account of the search, give its limit: three changes or fewer, fourteen sums, 0.008;
    rivals from 0.011; the n of 25 May between -0.58 and -0.62.
13. SUGGESTED. S2 in the tally: "as priced it failed by 0.003".

## What I did not check

Molyneux's register (not opened); the typists' work (I took the two typed files as data and read on the scan
only the places named: the sums, the solution, the two faults, the prose list, two cells off the curve,
p. 636); the first table on the scan (not a row); "seventeen catalogues" and the volume's lists of
corrections; a search for anyone who saw the faults before; your made-up tables; a third catalogue for the
two motions (none is on this machine that I know). My memory supplied the precession angles of 2006; the
first terms are held to the known correction of the 1976 rates, and the result agrees with yours to 0.02.

## Commands and files

All under ~/night/check/s274/; each run as
`timeout N nice -n 15 <the venv's python> -I -B prog.py > out/prog.out`, one at a time.

- kew274.py (a module): loader, join, solver, his sums as I read them, the precession of 2006.
- gate274.py -> out/gate274.out: line G, the audit of the weights against the prose, the sums with the time.
- search274.py -> out/search274.out: the wider search (four minutes). rival274.py -> out/rival274.out.
- today274.py -> out/today274.out: K1 to P on both weightings, the screw, the sentence.
- days274.py -> out/days274.out: the days, the two cells off the curve, the rows' own word.
- extra274.py -> out/extra274.out: his final figure made again; small figures for section 5.
- crop274.py, stack274.py: the cuts (pictures in work/).
- lookup274.py -> out/lookup274.out: the figures of this report looked up in those outputs.
- start274.sha, end274.sha, start274.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- Figures: 298 in the report; lookup274.py finds all but 18 as they stand in my outputs or your files. Of
  those: four are read on the scan of p. 636 (0.03626 twice, 0.02155, 16.93674); three are sums of two counts
  of search274.out (155 is 88 and 67; 418 is 277 and 141; 1,168 is 716 and 452); three are rounded (2.2 for
  2.18, 26.40 for 26.398, 47.21 for 47.208) and one is cut short by the lookup (0.107); the rest are page and
  report numbers. The lookup shows that a figure exists, not that it stands in the right place; the figures
  of the verdict and of sections 1 to 6 I read against the outputs line by line.
- Lines at most 118 wide; plain ASCII; no address, no harness path, no identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs.
- The names pass on rep/ and on the whole folder: clean.
- Your 26 files: unchanged from my start to my close.
- Nothing of mine is running.

My slips in this job:

1. The first run of the search was too slow and was stopped by its time limit after ten minutes, and so was
   the second (its second stage); the third ran in four. Nothing was left running.
2. My first figure for S1 was 285.757 and "FAILED": my star reckoning of report 95 carries the precession
   of 1976, which is 0.37 second out for this difference over 274 years. I saw it by the size of the gap to
   yours, not beforehand. Every figure of mine in earlier reports that carried a place over more than a few
   decades with that reckoning is open to the same fault (0.12 second a century in declination, times the
   cosine of the right ascension); the fits over two or twenty years are not.
3. I wrote "it finds no n to go with it" of the rival weights before I had tried it; tried, it is so for one
   n (0.19), and the sentence now says one.
4. The lookup program, copied again, would have written into the last job's folder; mended before the run.

Counts: REQUIRED 6, SUGGESTED 7. Finished 02:51 UTC, 17 December 2026 (the shell's clock).

FINISH 13 (REQUIRED 6, SUGGESTED 7)
