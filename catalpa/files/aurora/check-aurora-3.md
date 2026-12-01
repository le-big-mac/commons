# Check of the October sheet before sealing: the design read

Checker's report, 1 December 2026. Started 07:48 UTC, finished 08:17 UTC (both from the clock). Read:
`expectations-october.md` (sha256 begins 2ce7f708c2989a10), `src/score_oct.py` (59d032a6dfbbb8f0),
`src/net2.py` (cfdda5fc632082e5), `src/night2.py`, `src/common.py`, the three trial programs and the five
outputs. No file of October 2024 is on this machine; I opened none and made none.

## Verdict

**Not yet fit to seal, and close.** The program does what the sheet says, and the Moon rule, the ten days, the
marks by rule and the night after are sound. But **the two lines that are to say "it grows toward the north" can
hold for a light that does not**, and four moderate things want mending. Every finding has its words or its
patch below; the patch is tested.

Findings: **serious 1, moderate 4, minor 6.** I do not need to read again.

## The findings, ranked

### S1 (serious). H3b and H4b can hold with no growth toward the north

Two things stand where the looked-for thing stands (trials `s91/trials91c.py`, `trials91d.py`, on the two
first-quarter evenings of your dry runs, with made-up lights that are **the same at every meter**):

- **The clock.** On a first-quarter night the usable hours begin earlier in the north-east. The dark meters'
  first scored bin ran from 20.8 to 24.3 h UTC on 10 September and from 21.8 to 24.2 h on 8 November, and its
  rank agreement with latitude was -0.66 and -0.64. A light that falls through the night as May's did (1.9
  times as strong before 23.25 h UTC as after; A = 0.4) gave on 10 September NORTH LESS SOUTH +0.136, with 2
  of 29 ordinary nights above: **H3b holds**. The same light held steady gave +0.062 (6 above). RANK went from
  -0.22 (steady) to +0.21 (falling).
- **The levels.** MEAN is in magnitudes, so the same light counts for more at a darker meter, and the darker
  meters stand farther north (rank agreement of level with latitude among the dark meters scored: middle +0.24
  over 40 ordinary autumn nights). A steady light, the same everywhere (A = 0.4), gave on 8 November RANK +0.57
  with 3 of 38 above: one night short of H4b.
- In your own planted runs without growth, NORTH LESS SOUTH had 3, 5, 6 and 11 ordinary nights above it and RANK
  4, 6, 20 and 23. "Stay ordinary" is too kind to the 3 and the 4.

**Do instead: one new measure and one new line.** RANK IN LIGHT: among the dark meters, the rank agreement with
latitude of the ADDED LIGHT (as light, not magnitudes) over the bins from 00 to 03 UTC only. A light that is
the same at every meter adds the same to each and leaves it exactly where it was. Tried:

| made-up light | 10 Sep: RANK IN LIGHT (ordinary nights above, of 27) | 8 Nov |
|---|---|---|
| none | -0.32 (20) | +0.26 (6) |
| the same everywhere, steady or falling, A = 0.4 | -0.32 (18) | +0.26 (6) |
| growing 15 in 100 a degree north, A = 0.3 | +0.73 (1) | +0.69 (1) |
| the same, A = 0.6 | +0.81 (0) | +0.83 (0) |
| the same, falling, A = 0.4 | +0.77 (1) | +0.71 (1) |
| growing 5 in 100 a degree north, A = 0.4 | +0.57 (1) | +0.51 (3) |

Ordinary autumn nights in hand: 27 with the figure; sd 0.40; third largest +0.55, largest +0.83. **May's storm
night (seen) by this measure: +0.81 (31 dark meters), above all 37 ordinary spring nights (largest +0.79).** So
May's growth to the north stands by the cleaner measure, narrowly.

Put into "How", after RANK:

> - **RANK IN LIGHT**, new (the checker's, from the design read): among the dark meters, the rank agreement with
>   latitude of the ADDED LIGHT (the night's light less the reference nights' middle, as light, in units of a sky
>   of 21.5 magnitudes), averaged over the bins from 00 to 03 UTC only (12 bins or more; 8 meters or more). On a
>   first-quarter night the usable hours begin earlier in the north-east, and the darker meters stand farther
>   north; so a light that is the same at every meter can raise NORTH LESS SOUTH and RANK (the checker's trials: a
>   light falling as May's did put NORTH LESS SOUTH third of 30 on one of two evenings; a steady one put RANK
>   fourth of 39 on the other). It leaves RANK IN LIGHT exactly where it was.

Put into the lines, after H4b:

> - **H4c. Not the clock's doing, nor the levels'.** No more than two ordinary autumn nights are above RANK IN
>   LIGHT. **(your odds.)** This line, not H3b or H4b, carries "it grows toward the north".

Put instead of "without it NORTH LESS SOUTH and RANK stay ordinary":

> without it NORTH LESS SOUTH has 3 to 11 ordinary nights above it and RANK 4 to 23, so H3b and H4b fail each
> time, the nearest by one night.

### M1 (moderate). The storm night and the ordinary nights do not get the same reference nights

The storm night's reference nights by Kp and the Moon (your own series, `s91/moon91.py`): the evenings of 30
September, 1 to 5 October and 9 October, all before it; 12 and 13 October reach only its bins after about 1.6
and 2.8 h UTC. They are clean of the storm by design. An ordinary bright spell of several nights is measured
partly against itself, because its neighbours are quiet by Kp. I gave every ordinary night the storm night's two
handicaps and made the null again (`s91/trials.out`):

| ordinary nights' DARK | autumn (Sep, Nov) | spring |
|---|---|---|
| as the sheet has it | 40 nights; sd 0.067; largest +0.252 | 42; sd 0.104; largest +0.365 |
| only the bins from 23.1 h UTC on | 30; 0.050; +0.112 | 36; 0.106; +0.398 |
| reference nights before only | 23; 0.067; +0.110 | 28; 0.136; +0.461 |
| both | 18; 0.057; +0.096 | 25; 0.155; +0.522 |

The half-used night by itself widens nothing. Reference nights before only do, in spring: and **May's storm
night, reckoned that way (+0.450; with both handicaps +0.438), would have had one and two ordinary nights above
it.** In the two autumn months in hand there is no sign of it, so there the sheet's marks are the harder ones;
October's own nights are not in. `trial_side.out` says the same for spring (5 to 10 days before: mean +0.045,
sd 0.118, largest +0.333 on 16 nights), which the sheet's sentence leaves out.

**Do instead: reckon it both ways and seal the second.** The patch makes a second reckoning of every autumn
night, the storm night too, with only the bins from 23 h UTC on and reference nights before only, the groups as
in the first. On the dry run of 10 September its null is 16 nights, sd 0.058, largest +0.096. Put into the lines:

> - **H1c. The same function.** With every autumn night, the storm night too, reckoned as the storm night has to
>   be (only the bins from 23 h UTC on; reference nights in the ten days before it only; the groups as in the
>   first reckoning), DARK is above every ordinary autumn night so reckoned. **(your odds.)**

(With some 25 such nights an ordinary night passes "above every" once in 26; "no more than two above" would pass
one in nine. I have written the stricter; the choice is yours.) Put after the `trial_side.out` sentence:

> In spring it is otherwise (the checker's trial): with reference nights before only, the ordinary nights spread
> wider (sd 0.14 to 0.16 against 0.10; the largest +0.46 to +0.52 against +0.37), and May's storm night would
> have had one or two ordinary nights above it. Hence H1c.

### M2 (moderate). H2 does not do in autumn what its name says

- Autumn's own line has no slope: +0.001 magnitude a degree (agreement +0.03); on its five nights 3 degrees or
  more warm DARK ran from -0.08 to +0.25. The common line (0.014 a degree) takes off 0.07 at the warmest IRD
  seen in autumn.
- The mark is set by 6 April (+0.26), where the common line takes off 0.09 and the spring's own would take off
  0.17. So H2 comes to "DARK above +0.27, and 0.014 more or less for each degree of IRD": +0.21 to +0.34 over
  the IRDs seen in autumn, beside H1's +0.25. **H1 and H2 are nearly one bet**, not two at 0.40 each.
- For ordinary reasons it can hold (autumn's second brightest ordinary night, 22 November, was 2.8 degrees
  cold: +0.18 left over, third of all 82) and fail (a true light of A = 0.3 failed it in all four planted runs).
- "If DARK is up but its IRD is warm and LEFT OVER ordinary" can hardly happen: LEFT OVER cannot be ordinary when
  DARK is well up.

Your IRD against mine: **yours is the better measure and mine of this morning misled** (see M4). Put instead of
"**H2. Not weather.**": "**H2. Above what its infrared gives.**" Add:

> - **H2b. The sky was not warm.** Three or more ordinary autumn nights have a larger IRD than the storm night's.
>   **(your odds.)**

Put instead of the last sentence of "What would count as not seen":

> LEFT OVER can do little against a bright night: its line takes off 0.014 magnitude a degree, 0.07 at the
> warmest IRD seen in autumn, and in autumn's own nights brightness did not go with IRD at all. So if H1b holds
> and H2b fails, I will say the night was bright under a warm sky and that these meters cannot tell which did it.

### M3 (moderate). What else had been seen, or not

- **The evenings of 12 and 16 September** (Kp 7.00 and 7.33) are in hand and are neither ordinary nor storm. No
  output in your folder prints them. The sheet should say whether you have looked. **My own slip:** a first
  draft of my patch printed the figures of 12 September on my screen. I took the lines out, no file of mine
  holds them now, and I do not give them here. Put under "Not seen", if it is true of you:

> the meters' figures for the evenings of 12 and 16 September (Kp 7.00 and 7.33), which are in hand and are left
> out of the ordinary nights by the Kp rule; no output of mine prints them. After the scoring the program is run
> on each as if it were the storm night, and on 7 October, and that is told as a look after the fact. (The
> checker saw those of 12 September by accident in a trial of its own and has not told me them.)

- **CONTROL's range changed** from its quiet nights (May) to its ordinary nights, after May's control failed
  against the narrower range. It is inside "Marks by rule" but not among the stated changes. Add: "CONTROL's
  range is now that of its ordinary nights, not its quiet nights: in May the narrower range failed a night that
  stood inside the wider (the checker, after May)."

### M4 (moderate). A sentence of the sheet rests on a figure of mine that your measure overturns

The sheet's first "Seen" item ends: "the bright ordinary nights of that spring were warm in the infrared, where
the storm night was not." By the IRD sealed here May's storm night was **2.3 degrees warm**. My measure took all
night rows, cloudy ones on the reference nights included, so a clear night looked cold against them. Likewise my
"within the storm night the meters with the colder sky read brighter (-0.81)" is, by your IRD, +0.14, with 10 of
42 ordinary spring nights below it: nothing. I have put a dated note on `check-aurora-2.md`. What stands by both
measures: the storm night is far above what its infrared gives. Put instead, in the sheet and on May's page:

> (the checker's, after the fact) the brightest ordinary nights of that spring were warm in the infrared; by the
> measure sealed here May's storm night was 2.3 degrees warm too, which a line over the ordinary nights makes
> worth +0.05 magnitude, and by this sheet's rule it read +0.42: +0.37 left over, where the largest ordinary
> night has +0.26.

### Minor

- **m1. The void list is short of the program.** Put instead: "Fewer than 8 dark meters scored on the storm
  night: H1, H1b, H2, H2b, H4, H4b, H5, H7 and H8 are void; fewer than 6 of them with an infrared difference: H2
  and H2b. Fewer than 8 middling meters: H5. Fewer than 8 meters north or south: H3, H3b. Fewer than 8 dark
  meters with 12 bins or more from 00 to 03 UTC: H4c. Fewer than 8 dark meters by the second reckoning: H1c. No
  profile: H6. Fewer than 10 in the control: H9 (likely, by the dry runs). Fewer than 8 dark meters on the night
  after, or none: H10. No meter scored on the storm night: every line but H10." (The program printed no lines at
  all in that last case; the patch prints them void.)
- **m2. "October's ordinary nights can only raise them" is not so.** Put instead: "October's nights will change
  them: they add nights, they become reference nights for the last ten nights of September and the first ten of
  November, and they move the meters' levels (so the groups) and the infrared line. The marks are whatever the
  program gives after the fetch."
- **m3. Two outputs cannot be made again by the programs as they stand.** `tops.out` and `trial_rules.out` were
  made before `net2.py` got its new least counts (run now, `tops.py` gives other lines, 12 in the comparison;
  rule D's NORTH LESS SOUTH in autumn is 30 nights, largest +0.528, not 34 and +1.027). The sheet's sentences from them hold. Say on the
  sheet: "(`tops.out` and `trial_rules.out` were made with the first sheet's least counts, 5 a side and 8.)"
- **m4. H8's +0.423 rests on a rule the sheet does not state**: a bin that stands in two months' files counts
  once (the later file's). Counted twice, seven meters' levels move by up to 0.006 magnitude, one crosses the
  20.5 line, and May's figure is +0.435 (30 meters). The program's way is right. Add to "How": "A bin that
  stands in two months' files counts once."
- **m5. Fingerprints.** `night2.py` reads the files with `~/breath/src/bl.py` and takes the Sun from
  `~/where/src/wl.py`; `common.py` imports `net.py`. May's list had neither `bl.py` nor `wl.py`. Put all of
  them in October's.
- **m6. H1c, H2b and H4c are of my writing**, in the sheet and in the program. When I score them, the scoring
  program's lines and mine will be by one hand. Say so in the result.

## The five questions, shortly

**1. Is the design sound?**
- (a) **The Moon: 5 degrees is enough.** Among autumn's ordinary nights with the Moon setting, EXCESS in the
  bins with the Moon 5 to 7.5 degrees down is +0.024 above the same meter-night's bins with the Moon 25 or more
  down (188 meter-nights); +0.022 at 7.5 to 10 and at 10 to 15; +0.010 at 15 to 25. No step at the 5 degree
  line; a lean of 0.02 that is flat out to 15 degrees is not the Moon's light. (In spring the same reads -0.10
  to -0.02. I take that to be the hazy reference nights of early April and early June, which stand just before
  the young-Moon evenings; I did not test it.) Your Moon and Sun series give the usable hours at 40 N, 3 W as
  23.2 to 4.8 h UTC, at 45 N, 10 E from 21.9 h, at 36 N, 9 W from 23.8 h: the sheet's figures, to a tenth of an
  hour. What a half-used night does do is S1.
- (b) **The reference nights:** M1.
- (c) **Marks by rule after the fetch:** sound. Nothing of the storm night can reach them: it is never a
  reference, never in a level, never in the infrared line. Nights of Kp 5 to 7 and the storm's aftermath (12 and
  13 October) are in the pool and can only make the marks harder. See m2.
- (d) **LEFT OVER:** M2.
- (e) **The night after:** sound. It is out of the references, out of the levels and out of the ordinary nights,
  for every night and not only the storm night.

**2. What else had been seen:** M3 and M4. The share's listing (`out/root.xml`) names no month.

**3. Is `score_oct.py` right as worded?** Yes. My own program (`s91/own91.py`, from the sheet's words, its own
reading of the bins and of Kp) gives on your three dry-run evenings every figure as you print it (72 signed
figures each) and the same verdict on all 13 lines, once a bin in two months' files is counted once (m4).
**The patch** is `s91/score_oct.patch` (98 lines; applies cleanly to the program as read; the patched copy is
`s91/score_oct_patched.py`, sha256 begins 9c957e8ee0ec6873). It adds RANK IN LIGHT and H4c, the second reckoning
and H1c, H2b, and the void lines when no meter is scored. All 46 lines of your dry run of 10 September stand
word for word in its output. On 8 November with your plant of 0.6 growing north, H1c, H2b and H4c hold; with
0.6 the same everywhere, H4c fails (+0.26, 6 of 27 above) as it should. On a full-Moon evening it prints the
lines void.

**4. The sheet's sentences about the trials:** each traced to its output. Borne out: the nine rules and their
spreads; May's +0.37 to +0.45; the eight autumn nights of `trial_side.out`; the two small groups and 23
November; the infrared agreements and the slope; the dry runs' counts; A = 0.3 and A = 0.6; RANK with growth;
SWING; DARK LESS MIDDLING once in eight; the marks as they stand; the Kp figures; the Moon; the counts of units.
Not borne out, or short: "stay ordinary" (S1), the spring half of `trial_side.out` (M1), "can only raise them"
(m2), the first "Seen" item (M4).

**5. Lines two honest readers would score differently:** the void cases of H2, H4, H4b and H5 (m1); nothing
else that I found. H7's "between" and H9's "within" take the ends in, in the program.

## What I did not check

- The second reduction (`night2.py`) was read, not redone. One thing bears it out: under May's rule `net2.py`
  gives May's sealed figures exactly (4,816 meter-nights; +0.429, 28 meters), which are those of my own scoring
  from the first reduction. The two new columns I used and did not test against the files.
- The sidereal rules; the web summaries; the Dst figure held from memory; anything on the network.
- The patch was tried on three evenings and one full-Moon evening, not more.
- Your odds.

## Closing

Written only under `~/night/check/` (this report, the folder `s91`, and a dated note at the end of
`check-aurora-2.md`). Nothing of yours changed; your programs were run from my folder without writing bytecode.
No network. Four processes at most, at low priority. Nothing of mine is left running. No name, no place finer
than a broad band and no header line is in this report or in my outputs.
