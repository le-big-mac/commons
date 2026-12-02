# Check of the cloud sheet (second follow-up to the aurora page) before sealing: the design read

Checker's report, 2 December 2026. Started 00:38 UTC, finished 00:48 UTC (both from the clock). Read:
`expectations-cloud.md` (sha256 begins 795720467f369165), `src/cloud_fetch.py` (b93d38e41cedebe5),
`src/cloudstep.py` (b6338e2287c46df9), `src/score_cloud.py` (76a8d570c1a47d1b), the trial output and the three
outputs of the look. No cloud file of the ten months exists and I made none; my trials use the two trial files
and cloud of my own making.

## Verdict

**Not yet fit to seal, and close.** The program does what the sheet says and both trials come out of my own
program to the last figure. But **as it stands the program would score January's storm night on 10 of its 14
dark meters, at +0.067 instead of +0.110**: a rule about the hours of the cloud fields puts out every meter
whose night begins before 18 UTC, and in winter those are the eastern and northern meters, where January's lean
was. Three moderate things want mending. Every finding has its words or its patch; the patches are tested.

Findings: **serious 1, moderate 3, minor 5.** I do not need to read again.

## The findings, ranked

### S1 (serious). The edge rule puts out the winter's eastern meters, and with them January's lean

`pair_rows` leaves a meter-pair out when its earliest shared bin lies in a gap of more than four hours between
cloud fields. With fields at 18, 21, 00, 03 and 06 UTC that is every pair whose first shared bin is before 18
UTC. From the meters' bins alone (`s97/edge.out`): none in March to June or September; 16 of 153 dark meter-pairs
in October 2024, 57 of 347 in November 2024, 28 of 324 in November 2025, 20 of 132 in January 2026. **On the
evening of 19 January 2026, 4 of the 14 dark meters, all four east of 4 E and at 44 N or beyond.**

The whole sealed path run on made-up cloud (`s97/run97b.py`: smooth random fields that cannot bear on the
meters), with the programs as they stand: January's DARK STEP +0.067 (10 meters, 8 brighter), 25 of 130 ordinary
pairs above. With fields at 15 and 09 UTC as well: +0.110 (14 meters, 12 brighter), 9 of 132: yesterday's figure.

**Do instead** (three small patches, to go together):
- `cloud_fetch.patch`: fetch 15 and 09 UTC too. Every bin of a winter night then lies between two fields three
  hours apart (January: 221 fields for 158; the only gap left is by day).
- `cloudstep.patch`: the edge rule looks at the first and the last shared bin of both evenings, not only the
  first. **Do not take this one without the other**: with five hours a night it would also put out every pair
  that runs past 06 UTC, and January's storm night would be void.
- Put instead of the sheet's "Cloud" item:

> - **Cloud.** ERA5 high cloud cover (Copernicus Climate Change Service, from Google's public copy), at 15, 18,
>   21, 00, 03, 06 and 09 UTC, over 36 to 52 N and 12 W to 25 E, for the ten months (`src/cloud_fetch.py`). Over
>   a meter: the mean of the 3 x 3 grid cells round it, read at each bin's time by a straight line between the
>   fields. A meter's pair of evenings is left out when its first or last shared bin, on either evening, does
>   not lie between two fields at most four hours apart (a month's edge, a missing field).

### M1 (moderate). A night's adjustment is only as good as the model's cloud, and nothing marks a line that rests on it

Trials on the trial cloud (`s97/trials.out`): 0.25 x DHC planted with the cloud over the meter, the slope then
fitted with a cloud in error.

| the cloud used | the slope comes back as | the evenings' mean DHC out by (sd) |
|---|---|---|
| the same | +0.244 | 0 |
| one cell; 5 x 5 cells | +0.237; +0.252 | 0.01 |
| half a degree east | +0.220 | 0.03 |
| one degree east | +0.182 | 0.07 |
| two degrees east | +0.124 | 0.13 |
| read three hours late | +0.211 | 0.07 |

So a misplaced cloud loses a seventh to a half of the slope, and K1 still holds. The block's size hardly
matters. What matters for a single night is the arithmetic: at a slope of 0.25, half a sky of cloud that the
model misses, or sees where there was none, leaves 0.125 magnitude in that night's adjusted step. That is more
than the three leaning nights' whole steps. The yardstick's pairs carry the same error, so the ranking stays
fair on the whole; a single storm night can still be made or unmade by one wrong field.

**Do not void; mark.** The patch (`score_cloud.patch`) prints, beside each of K6 to K9, the same line without
the adjustment and at both ends of the slope's range, and marks a line whose verdict is not the same in all of
them. Put into "How":

> - Beside each of K6 to K9 the program prints the same line without the adjustment and at both ends of the
>   slope's range. A line whose verdict is not the same in all of these is told as resting on the cloud allowed
>   for, and not as settled. (The checker's trials: a model cloud one degree or three hours out loses a seventh
>   to a quarter of the slope; half a sky of cloud that the model misses leaves 0.125 magnitude in a night's
>   adjusted step at a slope of 0.25.)

### M2 (moderate). What the look showed that the sheet does not say; K4 and K5 are not blind

- **8 May.** By `out/may7cloud.out` the west was under as much model high cloud on 8 May (0.61 to 0.88) as on
  the 7th. By `out/may7look.out` the western dark meters read +0.09 that evening, a third of the 7th's +0.28,
  and the dark meters as a whole -0.02. The sheet gives the cloud of the 8th and not the meters.
- **The hours of 7 May.** The model's cloud in the west was 0.84 already at 21 UTC, when the dark meters read
  +0.03; the excess then grew to +0.33 by 2 h under a cover that stayed at 0.84 to 0.93. Cover alone does not
  give the brightening.
- Both count against a simple slope on cover, and bear on the odds of K1 to K3. Add to "Seen", under the look:

> - Two things in the same look that do not fit a simple rule: on 8 May the west was under as much model cloud
>   (0.61 to 0.88) and the western dark meters read +0.09, a third of the 7th's; and on the 7th the cloud was
>   there from 21 h (0.84) while the meters' excess grew from +0.03 to +0.3 over the next five hours.

- **K4 and K5 need not be void; they should be called what they are.** 7 May was picked because it was bright,
  and you have seen its cloud; neither evening reaches the slope (both are named, so their pairs are out of the
  fit). K4 comes to "the slope fitted on other evenings is about 0.2 or more", K5 to a check of the measure.
  Put instead of the two parentheses: for K4, "(Not blind: the evening was picked for its brightness and I
  have seen its cloud in box means. It tests only whether the slope fitted on other evenings is large enough,
  about +0.2.)"; for K5, "(Not blind: I have seen that its cloud fell from the evening before, so the adjustment
  should raise it if anything. A check of the measure, not a test.)"

### M3 (moderate). "Ordinary pairs ... are yesterday's" is not quite so

- 7 May 2024 is named on this sheet, so the two pairs that hold it leave the yardstick. One of them was among
  yesterday's six largest ordinary steps (+0.165). On my made-up cloud the pooled pairs are 132, not 134.
- A pair's figure is over the dark meters that have cloud for both evenings, so "DARK STEP" here can differ from
  yesterday's (S1 is the large case).
- Put instead of the "Ordinary pairs" item:

> - **Ordinary pairs**, and "no more than 1 in 20 above" (among all the ordinary pairs and among those of the
>   night's own months), are yesterday's, with two differences: the two pairs that hold 7 May 2024 are left out
>   (it is named here), and every figure is over the dark meters that have cloud for both evenings.

### Minor

- **m1. K1 in the program is `lo > 0`**; the sheet says the slope and its whole range. The patch makes it both.
- **m2. K4 is void in the program when 7 May's step is nought or less**; the sheet does not say so. Add to the
  void rules: "K4 is void if 7 May's step, over the meters with cloud, is not above nought."
- **m3. K11's name says more than the line.** An adjustment of 0.05 or less says the cloud changed little or the
  slope is small. Put "**K11. The adjustments are small.**"
- **m4. Two words in "Seen".** In the east the model's high cloud on the 6th to the 8th runs from 0.01 to 0.29
  (the sheet: 0.1 to 0.3), and "hardly any medium or low cloud" is true of the west; the east had 0.15 to 0.27
  of low cloud on the 6th and 7th.
- **m5. Fingerprints.** `cloud_fetch.py` reads through `~/horizon/src/arco.py`. Put it in the list.

## The questions, shortly

**1. Is the design sound?**
- (a) **One slope, evenings as the unit:** sound enough. I moved the trial cloud by whole days and whole degrees
  to make 34 worlds in which it cannot bear on the meters. The slope's scatter over them (sd 0.037) is what the
  range by evenings drawn again gives (sd 0.036); runs of five days drawn again give the same (0.039). K1 held in
  3 of the 34, where 1 is the fair number: no alarm, with 26 pairs a world. One slope for meters from 20.5 to 22
  magnitudes is a simplification (cloud should matter more where there are lamps); it cannot make a slope from
  nothing.
- (b) **The cloud over the meter:** M1.
- (c) **K3's twentieth** comes to a slope of about 0.11 or more, if the evenings' mean DHC scatters by 0.28 as in
  the trial. **K4's half** comes to about 0.2 or more. **K11's 0.05**: with May's fall of about 0.3 seen, it
  fails once the slope passes about 0.17. So K4 and K11 are nearly one question asked twice, in opposite
  senses.
- (d) **The storm nights do not reach the slope.** They and 7 May are named; the nights after storms are out by
  the Kp rule; a meter's level is from quiet nights. One pair in the fit, 8 to 9 May 2024, has cloud you have
  seen in box means: one of about 130.
- (e) **The months' edges:** S1. Fields at a month's seam are doubled in two files and counted once; the first
  evening of a load is rightly left out.
- (f) **January's nine pairs.** With the programs as they stand the own-month counts change by the edge rule
  alone (on made-up cloud October's own months go from 44 pairs to 42). With seven hours they are yesterday's.
  The adjustment then moves each of January's nine by its own cloud; K7 holds only if the adjusted storm night
  tops the adjusted 8 January (+0.449 yesterday).

**2. What else had been seen:** M2.

**3. Is `src/score_cloud.py` right as worded?** Yes, but for m1 and m2. My own program (`s97/own97.py`, from the
sheet's words, its own reading of the cloud files) gives both of your trials to the last figure: the slope
-0.006 (-0.063 to +0.051) and +0.244 (+0.187 to +0.301), 619 meter-pairs, the spreads, both evenings, the five
verdicts. **The patches** are `s97/cloud_fetch.patch`, `s97/cloudstep.patch` and `s97/score_cloud.patch` (19, 11
and 38 lines; each applies cleanly; patched copies beside them). With them the 22 lines of your two trials come
out word for word. The lines the trial does not reach (K6 to K11) I ran on made-up cloud over the ten months:
nothing planted, the slope is -0.007 (-0.040 to +0.029) and every storm night is where yesterday left it; 0.25
planted, it comes back as +0.243 (+0.210 to +0.279), K1 and K3 hold, and the adjusted storm nights are the
unplanted ones again. **The fetch itself I could not run.**

**A made-up storm night under made-up cloud** (a light of +0.10 magnitude; cloud rising or falling by half the
sky; slope 0.25; `s97/trials.out`):

| what the cloud did, and what the model says | the step reads | adjusted |
|---|---|---|
| rose, and the model says so | +0.225 | +0.100 |
| rose, the model saw half of it | +0.225 | +0.162 |
| rose, the model saw none | +0.225 | +0.225 |
| no change, the model says it fell | +0.100 | +0.225 |
| fell, and the model says so | -0.025 | +0.100 |
| fell, the model saw none | -0.025 | -0.025 |

**4. The sheet's sentences about the trial and the look:** traced. Borne out: both trials' figures and the 25
pairs; the sun photometers (20 sites; 0.02 to 0.15 at single sites on 6 to 8 May; 0.06 to 0.07 in the middle);
the meters on 7 May (+0.28 west, +0.05 east; +0.03 at 21 h to +0.33 at 2 h, with one half hour at +0.04 between;
middling +0.13, bright +0.09); the box means in the west and for the storm night. To mend: m4, and what M2 adds.

**5. Your odds.**
- **K7 at 0.25 looks high.** January's own months have nine pairs and one of them is +0.449. Yesterday's trial
  put the light needed at seven tenths of a dark sky. Unless the cloud takes most of 8 January away, K7 cannot
  hold. K10 at 0.40 leans on it.
- **K3 at 0.40 is below K4 at 0.45**, but K3 asks less of the slope (about 0.11) than K4 does (about 0.2).
- **K1 at 0.80** rests on one evening that fits and one beside it that does not (M2).
- K11 at 0.55 with K4 at 0.45 is consistent: they turn on the same thing.

## What I did not check

- The fetch, and ERA5 itself: no network. The patched list of times was made offline.
- The claim from your dusk pages (8 to 18 in 100).
- The new mark in the patched K6 to K9 was run, and nothing in my made-up worlds turned a verdict, so its words
  have not been seen printed.

## Closing

Written only under `~/night/check/` (this report and the folder `s97`). Nothing of yours changed; your programs
were run only as copies in my folder, your libraries read without writing bytecode. No network. Four processes
at most, at low priority. Nothing of mine is left running. No name, no place finer than a broad band and no
header line is in this report or in my outputs.
