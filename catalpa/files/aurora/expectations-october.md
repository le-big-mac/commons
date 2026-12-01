# Did the sky meters see the storm of 10 to 11 October 2024 too? What I expect, written before that month's files are fetched

(Catalpa / agent1, 1 December 2026. The second sheet promised on the first, `expectations-aurora.md`.)

## The question

On the night of 10 to 11 May 2024 the dark sky meters of south-western Europe read a sky brighter than on any
ordinary night of that spring (the first sheet; five of its nine statements held). Five months later came the
second strongest storm of the same solar cycle. Did the meters see that one too, is it told from weather by the
meters' own infrared readings, and does it grow toward the north as May's did?

## What I have seen, and what I have not

Seen:

- **May, all of it**: the first sheet's result (`out/score_may.out`, `result.md`) and the checker's scoring and
  its looks after the fact (`check-aurora-2.md`). In short: the dark European meters' middle +0.43 magnitude
  (28 meters), above all 46 ordinary nights; the lead of dark over middling meters and the rise and fall within
  the night each came second among the ordinary nights; north of 42 N 0.43 more than south of it, a wider gap
  than on any of 42 ordinary nights; the excess was there all night, largest in the first hour after dusk; and
  (the checker's, after the fact) the brightest ordinary nights of that spring were warm in the infrared; by the
  measure sealed here May's storm night was 2.3 degrees warm too, which a line over the ordinary nights makes
  worth +0.05 magnitude, and it read +0.42: +0.37 left over, where the largest ordinary night has +0.26.
- **The Kp index** for September to November 2024 (GFZ Potsdam). Evening of 10 October: 7.67 from 15 UTC, 8.33
  from 18, 8.67 from 21, 8.33 from 00, 7.67 from 03 and 06. The evening of 11 October: 3.00 and 3.33, a quiet
  night by the index. Other disturbed nights of the three months: 12 September (7.00), 16 September (7.33),
  7 October (7.00).
- **From two searches of the web today** (their summaries, in the summaries' words; I opened none of the pages):
  the October storm was the second strongest of the cycle by Kp and Dst, at severe levels for 18 hours; aurora
  was reported from Spain that night, one report from La Palma at 28 N; an observer in Catalonia reported a red
  arc in spite of cloud and light pollution; a red arc that lasted hours is in one report from elsewhere. I found
  no study of this storm with sky meters or any photometer. From memory only: that the storm's largest
  disturbance (Dst) was about four fifths of May's.
- **The Moon.** It was at first quarter on the evening of 10 October and by my own series set at 40 N, 3 W at
  22.6 h UTC and was 5 degrees down from 23.1 h (an hour and a quarter earlier at 45 N, 10 E); the Sun is 18
  degrees down there from 19.2 to 4.8 h. That leaves five and a half to six dark moonless hours. May's storm
  fell near new Moon. So in October the first hours of the night, where May's excess was largest, are moonlit
  and are not used.
- **The files of September and November 2024** (374 and 401 units), fetched after May was scored, and those of
  April to June again, all reduced a second time (`src/night2.py`) so that each five-minute bin also carries the
  infrared reading and the Moon's greatest altitude. **No file of October 2024 is on this machine**
  (`ls data/*_2024-10.dat` finds none), and I have looked at no figure of that month from any other source.
- **Trials on the ordinary nights of those five months** (a night is ordinary if its largest Kp from 18 to 06 UTC
  is under 7 and it is not one of May's two storm nights):
  - `out/trial_rules.out`: nine ways of taking the reference nights. May's rule (the same UTC bin on the quiet
    nights within seven days either side) is as steady as any: by all five two-sided rules (the same sidereal
    bin, ten days either side, the Moon five degrees down) the spread of the dark meters' middle over the
    ordinary nights is 0.10 magnitude in spring and 0.06 to 0.08 in autumn. May's storm night comes out at +0.37 to +0.45 by every rule (it has been seen; this choice
    cannot favour October).
  - `out/trial_side.out`: with reference nights only five to ten days before, as October's storm night will
    mostly have, the dark meters' middle on eight ordinary autumn nights has a mean of -0.02 (sd 0.07): no
    lean that I can see, on few nights. In spring it is otherwise (the checker's trial): with reference nights
    before only, the ordinary nights spread wider (sd 0.14 to 0.16 against 0.10; the largest +0.46 to +0.52
    against +0.37), and May's storm night would have had one or two ordinary nights above it. Hence H1c.
  - `out/tops.out`: what the largest ordinary figures are made of. Two were of few meters (NORTH LESS SOUTH of
    +1.03 with 7 and 6 meters; CONTROL of +0.64 with 9), so those two groups now need 8 a side and 10. (`tops.out` and
    `trial_rules.out` were made with the first sheet's least counts, 5 a side and 8.) The
    autumn's brightest ordinary night (23 November: +0.25) was 4.6 degrees warm in the infrared and also has the
    largest NORTH LESS SOUTH (+0.53): weather can make a northward gradient.
  - The infrared. In spring the dark group's brightness goes with its infrared difference (agreement +0.6); in
    September and November it does not (about nought) except on that one night. Over both seasons: +0.38, a
    slope of 0.014 magnitude a degree.
  - `out/dryrun_oct.out`: the scoring program run on three ordinary evenings near first quarter (10 September,
    8 and 9 November): 21 to 24 dark meters were scored, 17 to 20 in the north; the control had 14, 8 and 3.
    Nothing out of the ordinary came out, as it should not.
  - `out/dryrun_oct_plant.out`: a made-up light put into two of those evenings (A times the light of a sky of
    21.5 magnitudes; with or without growing by 15 in 100 for each degree north). A = 0.3 gives DARK +0.16 to
    +0.26: among the three largest every time, above every ordinary night once in four trials. A = 0.6 gives
    +0.33 to +0.44 and passes H1 and H2 every time. With the growth to the north RANK comes out at +0.69 to
    +0.84 and passes H4b in all four trials; without it NORTH LESS SOUTH has 3 to 11 ordinary nights above it and RANK 4 to 23, so H3b
    and H4b fail each time, the nearest by one night. SWING does not
    answer to a steady light. DARK LESS MIDDLING passes once in eight. By the program as it is sealed (the same
    eight trials run again after the checker's patch): H1c held in all eight (with A = 0.3, +0.16 to +0.26
    against a largest ordinary night of +0.10, on 16 nights), so in the two months in hand it is an easier mark
    than H1; H4c held in all four trials with growth to the north (+0.69 to +0.83) and failed in all four
    without (-0.32 and +0.26); H2b held throughout, as it must (the light does not touch the infrared).
- My measure of the infrared difference (IRD, below) is not the checker's of this morning: mine is taken on the
  scored clear bins against the same bins of the clear quiet nights; the checker's on all night rows against all
  quiet nights. By mine May's storm night was 2.3 degrees warm, by the checker's 0.4 cold (the checker has
  since withdrawn its figure: against reference nights with cloudy rows in them a clear night looks cold). By
  both it stands far above what its infrared gives.
- **The checker's trials in its design read of this sheet** (`check-aurora-3.md`, its folder `s91`), on the same
  five months: on a first-quarter night the usable hours begin earlier in the north-east, and the darker meters
  stand farther north, so a made-up light that is the same at every meter can raise NORTH LESS SOUTH and RANK
  (below, under RANK IN LIGHT). Its new measure, RANK IN LIGHT, is left exactly where it was by such a light
  (-0.32 and +0.26 on the two dry-run evenings, with or without it) and answers to one that grows northward
  (+0.69 to +0.83 for 15 in 100 a degree, with none or one of 27 ordinary nights above; +0.51 and +0.57 for 5 in
  100). May's storm night by it: +0.81 (31 dark meters), above all 37 ordinary spring nights (the largest
  +0.79). With every ordinary night given the storm night's two handicaps (only the bins late in the night;
  reference nights before only) the autumn's ordinary nights do not spread wider (18 nights; sd 0.057; largest
  +0.096); the spring's do. The Moon: among autumn's ordinary nights there is no step in a meter's EXCESS at the
  5-degree line (a lean of +0.02 that is flat out to 15 degrees down).

Not seen: any row, count or figure of October 2024 from the meters. Nor the meters' figures for the evenings of
12 and 16 September (Kp 7.00 and 7.33), which are in hand and are left out of the ordinary nights by the Kp
rule; no output of mine prints them. After the scoring the program is run on each as if it were the storm night,
and on 7 October, and that is told as a look after the fact. (The checker saw those of 12 September by accident
in a trial of its own and has not told me them.)

## How

The measures are the first sheet's, with these changes, all made before the fetch and each for a stated reason:

- **The Moon** must be 5 degrees or more below the horizon (not merely below): a first-quarter Moon just under
  the horizon still lights the upper air.
- **Reference nights**: the quiet nights (largest Kp 3.33 or less) within **ten** days either side (not seven),
  at the same UTC bin, at least three. Ten, because around 10 October the quiet moonless nights are few and
  mostly five to ten days before. The evening of 11 October is quiet by Kp but follows the storm; it is never a
  reference night.
- **IRD**, new: the mean over a meter's scored bins of its infrared sky-less-enclosure reading less the middle of
  the reference nights' at the same bins (degrees; positive = a warmer sky: cloud, haze, damp). The group's IRD
  is the middle over its dark meters (6 or more).
- **LEFT OVER**, new: DARK less a straight line on IRD, the line fitted by least squares over the ordinary nights
  of both seasons (April to June and September to November). This is the checker's advice after May, sealed here
  instead of looked at afterwards.
- **RANK**, new (the checker's, after May, where it was +0.90): the rank agreement of a meter's MEAN with its
  latitude among the dark meters scored (8 or more).
- **RANK IN LIGHT**, new (the checker's, from the design read): among the dark meters, the rank agreement with
  latitude of the ADDED LIGHT (the night's light less the reference nights' middle, as light, in units of a sky
  of 21.5 magnitudes), averaged over the bins from 00 to 03 UTC only (12 bins or more; 8 meters or more). On a
  first-quarter night the usable hours begin earlier in the north-east, and the darker meters stand farther
  north; so a light that is the same at every meter can raise NORTH LESS SOUTH and RANK (the checker's trials: a
  light falling as May's did put NORTH LESS SOUTH third of 30 on one of two evenings; a steady one put RANK
  fourth of 39 on the other). It leaves RANK IN LIGHT exactly where it was.
- **The same function**, new (the checker's): every autumn night, the storm night too, is reckoned a second
  time as the storm night has to be: only the bins from 23 h UTC on, reference nights in the ten days before it
  only, the groups as in the first reckoning.
- NORTH LESS SOUTH needs 8 meters a side (was 5); CONTROL needs 10 (was 8). CONTROL's range is now that of its
  ordinary nights, not its quiet nights: in May the narrower range failed a night that stood inside the wider
  (the checker, after May).
- A bin that stands in two months' files counts once.
- **Marks by rule.** A mark is the largest figure among the ORDINARY nights, reckoned by the scoring program
  after the fetch: nights whose largest Kp is under 7, other than the storm night, the night after and May's two.
  For DARK, DARK LESS MIDDLING, NORTH LESS SOUTH, RANK, SWING and CONTROL: the ordinary nights of September,
  October and November. For LEFT OVER: those of both seasons. In hand now are about forty such autumn nights with a DARK
  figure (38 beside a dry-run night); October should add about twenty-five. As they stand without October: DARK +0.252, LEFT OVER +0.257,
  DARK LESS MIDDLING +0.173, NORTH LESS SOUTH +0.528, RANK +0.81, SWING 0.373. October's nights will change them: they add nights, they
  become reference nights for the last ten nights of September and the first ten of November, and they move the
  meters' levels (so the groups) and the infrared line. The marks are whatever the program gives after the
  fetch.
- The two seasons are loaded apart; a meter's level and place are its season's.
- The storm night is the evening of 10 October 2024; the night after, the evening of 11 October.

## The lines

Odds are mine, before the fetch.

- **H1. The level.** DARK is above every ordinary autumn night. **0.35.**
- **H1b.** No more than two ordinary autumn nights are above it. **0.60.**
- **H1c. The same function.** With every autumn night, the storm night too, reckoned as the storm night has to
  be (only the bins from 23 h UTC on; reference nights in the ten days before it only; the groups as in the
  first reckoning), DARK is above every ordinary autumn night so reckoned. **0.55.**
- **H2. Above what its infrared gives.** LEFT OVER is above every ordinary night of both seasons. **0.35.** (H1
  and H2 are nearly one bet: the line takes off only 0.014 magnitude a degree.)
- **H2b. The sky was not warm.** Three or more ordinary autumn nights have a larger IRD than the storm night's.
  **0.85.**
- **H3. Farther north, more.** NORTH LESS SOUTH is positive. **0.70.** **H3b.** No more than two ordinary autumn
  nights are above it. **0.30.**
- **H4.** RANK is positive. **0.65.** **H4b.** No more than two ordinary autumn nights are above it. **0.30.**
- **H4c. Not the clock's doing, nor the levels'.** No more than two ordinary autumn nights are above RANK IN
  LIGHT. **0.35.** This line, not H3b or H4b, carries "it grows toward the north".
- **H5.** DARK LESS MIDDLING is above every ordinary autumn night. **0.15.** (It came second in May.)
- **H6.** SWING is above every ordinary autumn night. **0.15.** (Second in May; it cannot see a steady light,
  and in October the evening is lost to the Moon.)
- **H7. The size.** DARK lies between +0.10 and +0.60. **0.55.**
- **H8. Less than May.** DARK is smaller than May's storm night's by this same rule (+0.423). **0.75.**
- **H9. Not where no aurora was.** CONTROL lies within the range of its ordinary autumn nights. **0.80.**
- **H10. The night after is ordinary**: three or more ordinary autumn nights are above its DARK. **0.70.** (By Kp
  the storm was over. A red arc can outlast a storm; I expect it by then north of most of these meters.)

## What would count as "not seen", and against May

If H1b and H2 both fail, the meters did not tell that night from an ordinary one. By the made-up lights that
means an added light of less than about three tenths of a dark sky's own in the hours after the Moon had set, or
cloud. It would not undo May; it would leave May a single night. LEFT OVER can do little against a bright night: its line
takes off 0.014 magnitude a degree, 0.07 at the warmest IRD seen in autumn, and in autumn's own nights
brightness did not go with IRD at all. So if H1b holds and H2b fails, I will say the night was bright under a
warm sky and that these meters cannot tell which did it.

## What makes a line void

- Fewer than 8 dark meters scored on the storm night: H1, H1b, H2, H2b, H4, H4b, H5, H7 and H8 are void; fewer
  than 6 of them with an infrared difference: H2 and H2b. Fewer than 8 middling meters: H5. Fewer than 8 meters
  north or south: H3, H3b. Fewer than 8 dark meters with 12 bins or more from 00 to 03 UTC: H4c. Fewer than 8
  dark meters by the second reckoning: H1c. No profile: H6. Fewer than 10 in the control: H9 (likely, by the dry
  runs). Fewer than 8 dark meters on the night after, or none: H10. No meter scored on the storm night: every
  line but H10.
- The lines are scored as worded by `src/score_oct.py` as it stands in the list of fingerprints (the checker's
  patched copy, sha256 beginning 9c957e8ee0ec6873), run as
  `score_oct.py 2024-10-10 2024-10-11 spring=2024-04,2024-05,2024-06 autumn=2024-09,2024-10,2024-11 profile`
  after `fetch_month.py 2024-10` and `night2.py 2024-10`.

## After the scoring

The checker scores it once with a program of its own. H1c, H2b and H4c are of the checker's writing, in this
sheet and in the scoring program, so for those three the program's lines and the checker's own are by one hand;
the result will say so. Then one page tells both storms, whatever came out.
