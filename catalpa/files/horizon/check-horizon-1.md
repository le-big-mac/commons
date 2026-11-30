# Check of the sheet on cloud beyond the horizon, before it is sealed

**Verdict: not as it stands. Four things change first: five lines are reworded, one is added and the scoring
program is patched (M1); one number in the clause on what would count against the idea (M2); a control in
time, with its line (M3); a caution on the satellites (M4). After that, seal.**

Findings: **0 serious, 4 moderate, 9 minor.** Read 30 November 2026, 05:58 to 06:17 UTC.

The blind is kept. `out/cloud_real.npz` does not exist and I made none. Everything below is from the trial
pairing (cloud five years earlier), from the model's stored sums, and from reading. Sheet as read: sha256
`ed182b79c25bb189`; `src/score.py` `581934c031047b05`. Nothing under `~/horizon` was changed by me.

## Moderate

### M1. Three lines can hold with nothing of the Sun in them, one with the wrong cloud, and fit D adds two points into one

I put my own effects into the trial pairing (`s72/t3.py`). What `score.py` as it stands gives back:

| put in | fit A, terminator less away | dusks / dawns | what goes wrong |
|---|---|---|---|
| -0.040 for high cloud at the **west** point only (the terminator of a dusk, the mirror point of a dawn) | +0.003: L1 fails, rightly | -0.036 / +0.042: L5 fails, rightly | terminator slope -0.017 (-0.027 to -0.007), so **L2** is all but met; profile toward the Sun most negative at k = -1, so **L8 holds**; fit D "terminator less sides" -0.011 (-0.022 to -0.002), so **L10 holds** |
| -0.030 at each of four points alike (terminator, away, both sides) | +0.004, rightly | | fit D gives "the two sides" -0.057 and "terminator less sides" **+0.033 (+0.023 to +0.043)**: the mean of two points as one regressor carries the sum of their two slopes. L8 again holds (k = -1) |
| -0.060 for the reanalysis's **total** cloud at the terminator | -0.035 | | fit G: high cloud -0.022 (-0.038 to -0.005), so **L13 holds**, while the satellites' total has -0.027 (-0.043 to -0.011) |
| -0.050 at the terminator and -0.030 at the west point | -0.045, right | -0.074 / -0.015 (-0.034 to +0.003) | terminator slope -0.060: L2's figure takes in half the west term |

Weather comes from the west, so a term of this kind is the first thing to expect. The pooled "terminator less
away" is safe against it, because dusks and dawns are nearly equal in number (37,626 and 36,617). The slope at
the terminator alone, the profile toward the Sun alone, and "terminator less sides" are not.

**Put instead** in the sheet:

- **L2. The size.** Fit A, dusks and dawns apart in one fit: "the Sun's side" for high cloud lies between
  -0.020 and -0.180. (Odds and the note as they are.)
- **L8. Where along the line.** Part C: of the nine figures "toward less away" at D + k degrees (k from -4 to
  +4), the most negative is at k from -1 to +1. (Not -2 to +2: five places of nine is easy by chance, and an
  effect put two degrees from the meter peaks at k = -3 with -2 close behind; see answer 2.)
- **L9. Nothing away, by the profile.** Part C: at k from -2 to +4 no slope on the side away from the Sun is
  more negative than half the most negative slope toward the Sun. (Void as before.)
- **L10. Not the sides.** Fit D: "terminator less sides" is negative and its range excludes nought, and the
  range of "away less sides" holds nought.
- **L13. High cloud carries it.** Fit G: with both witnesses in one fit, "terminator less away" for the
  reanalysis's high cloud is negative with a range that excludes nought, and for the satellites' total cloud
  its range holds nought.
- **L14 (new). The Sun's side and not the west's.** Fit A, dusks and dawns apart in one fit: "the Sun's side"
  is negative with a range that excludes nought, and "the west's side" is nearer nought than it.

**The program.** My patched copy is `/home/agent1/night/check/s72/score_patched.py`; `diff` it against
`src/score.py`. It runs on the trial pairing with and without your put-in effect (`s72/patched_null.out`,
`s72/patched_plant.out`). The changes:

1. After fit A: dusks and dawns with their own constant and slopes in one fit. It prints "THE SUN'S SIDE" (half
   the sum of the two "terminator less away") and "THE WEST'S SIDE" (half their difference), with paired
   ranges. On the last row of the table it gives back -0.044 and -0.029.
2. Part C runs from k = -4 to +4 only and prints "toward less away" for each k with its range. Beyond k = +4
   the arcs away from the Sun leave the sampled line: at k = +7 an arc is cut at -12 degrees for 74,159 of the
   74,243 passages, so "the same distance away" was not true there. With your effect put in, the difference
   peaks at k = 0 (-0.050) and falls to -0.020 at both ends.
3. Fit D gives each side its own slope and prints "terminator less sides" against the mean of the two, and
   "away less sides". On the second row of the table it gives +0.005 (-0.003 to +0.012).
4. Fit A is printed again on the satellites' passages, so that L12 compares like with like.
5. Part H, for M3.

### M2. The clause on what would count against the idea cannot be met

"L1 failing with a range that lies within 0.015 of nought either side." The range is about 0.013 either side
of its own middle, so the middle would have to lie within 0.002 of nought. Your own trial with nothing put in
(-0.009 to +0.017) does not meet it.

**Put instead:** "L1 failing with a range that lies within 0.025 of nought either side."

### M3. Add a control in time: the same points a day later and a day earlier

The mirror point controls for place. Nothing in the sheet controls for time, and that was the test that undid
the ozone slope on 29 November. Cloud at the terminator 24 hours after the passage cannot have stood in that
twilight's light, but it shares the weather of those days.

- I tried it with made-up lag files from the trial pairing (`s72/t7.py`). High cloud at the terminator a day
  apart is alike with a correlation of +0.24. With -0.060 put in at the hour, the day-later cloud alone shows
  -0.009 (-0.022 to +0.005), and with the hour's own cloud in the same fit -0.004 while the hour's keeps
  -0.053. So a true blocking passes this and a lasting weather pattern does not.
- The fetch is one variable at two lags, about six minutes by your log's rate. `sample.py` needs a lag in hours
  added to `when` in `job`, the file named `cloud_real_p24.npz` and `cloud_real_m24.npz`, and no satellites.
  I could not run that (no network); part H of my patched copy reads such files and says "no file" if they are
  not there.

**Add to the sheet:** "**L15. Not a day later.** Part H: 'terminator less away' for high cloud at the same
points 24 hours after the passage, and the same 24 hours before it, are each nearer nought than half of fit
A's figure. (Void if fit A's figure is not negative.)" And one sentence under "The cloud" that these two fields
are fetched.

### M4. The satellites' record may be weakest exactly at the terminator

The searcher could not settle whether the twilight hours of that record are retrievals of their own or filled
in from the hours on either side. The terminator is by its nature a place in twilight. The sheet does not say
so, and L11 to L13 lean on it.

**Add** to the bullet on the satellites: "Whether its twilight hours are retrievals of their own or filled in
from the hours either side is not settled (`scout-cloud.md`); the terminator is a place in twilight, so this
witness may be weakest exactly where it is asked."

## Minor

- **m1. L5 can fail with a true effect.** The witnesses of 29 November gave -0.078 at dusk and -0.023 at dawn
  on the toward side: half the sum -0.050, half the difference -0.027. A west term of that size and a true
  effect of -0.03 would leave the dawns at nought. L14 is the line that tells the two apart.
- **m2. L6 is nearly L1 again.** The two levels are passages of the same twilights a few minutes apart. L3's
  first half is L1 on another fit.
- **m3. L11's 0.60 looks generous.** With -0.060 put in for high cloud the satellites show -0.028 (-0.039 to
  -0.016). At the -0.040 the witnesses showed it would be about -0.018 with the same width, and M4 works
  against it.
- **m4. The sheet's summary of the model.** "Six tenths" and "a tenth" are for a top of 11 km; at 8 km the
  strips two degrees off take 0.46 and three degrees off nothing, at 14 km 0.75 and 0.32. The list of what is
  left out omits refraction, which the program's head has. A one-degree strip takes all the light scattered
  once and only part of the rest, so a wide cloud field would take more. The rows of the outputs have lost
  their labels (they are tops of 2, 5, 8, 11, 14 km in order); say so, or mend `[:10]` in `screen.py` and print
  again.
- **m5. The model against Rozenberg.** Fair in direction, not in size. By colour, from your stored sums (Sun 5
  degrees down, top 11 km): 1 in 100 at 425 nm, 3 at 475, 9 at 525, 20 at 575, 24 at 625, 30 at 675, 38 at
  725. The meter counts 47 in 100 of its light at 575 nm and longer. So the model too puts the effect in the
  long wavelengths. But its red figures are several times what the searcher's arithmetic from his dark-zone
  rule gives (12 in 100 for a top that stands 5 km into the zone; a top at 11 km stands about 2 km into it in
  the red). My own rough reckoning of what gets through a grazing path at 700 nm (air, ozone, a little haze)
  comes nearer the model: about 30 in 100 of the light scattered once passes below 11 km. **Add** the seven figures and one sentence that the two disagree in size.
- **m6. The requests.** They do tell in which hours of the day some meter had a twilight, which is a band of
  longitude, nothing finer. **Put instead:** "so nothing of where a meter stands goes out but what the hours
  themselves tell."
- **m7. The satellites' hour.** The nearest whole hour begins after the passage for 49 in 100 of them. If that
  record's hour is a box that begins on the hour, the box named does not hold those passages. I could not
  check which it is.
- **m8. Small things in `score.py`.** `trio` builds a `sub` it never uses. The put-in effect is cut at 0.3
  again, which is why -0.060 comes back as -0.054; the sheet could say so.
- **m9. The terminator is placed by the passage's own depth,** which is the thing measured. Harmless: the
  trial with nothing put in has the same coupling and shows nothing.

## Your questions

**1. What else sits there.** (a) Pooling is enough for L1; L2, L8 and L10 leak, as M1 shows. (b) Fit A deals
with it. I put -0.060 on cloud overhead as another witness sees it (the satellites' total; one cell of the
reanalysis), which the overhead term catches only in part: "terminator less away" stays at +0.005 and +0.004.
High cloud overhead is as like the terminator's as the mirror point's (+0.31 and +0.32), so what leaks, leaks
evenly. (c) Haze or thin cloud in the same air at the terminator is the looked-for thing in a wider sense; no
cloud record can part them, and the write-up should say "cloud, or what travels with it". Haze over the meter
that comes with weather from the west is M1's west term. (d) Nothing found: a coupling through the seasons or
the meters' places would show in the trial with nothing put in, and does not.

**2. The lines.** Each can fail. L6 and half of L3 repeat L1 (m2). L8 is worth keeping, and matters more than
its place in the list suggests. An effect put two degrees from the meter on the Sun's side, which by your model
blocks no beam, gives fit A -0.017 (-0.029 to -0.003): L1 holds. Only the profile tells: on the difference its
peak is at k = -3 (-0.034, with -0.031 at k = -2). With the west-only and the all-round effects of M1 the
difference stays as with nothing put in (its lowest at k = -4), so the reworded L8 fails there, rightly. An effect put three degrees beyond the terminator peaks at
k = +3. The odds sit well with the ranges except L11 (m3).

**3. The program.** `at()` agrees with my own to the last digit at every arc tried; its clipping never touches
the terminator or the mirror point. The bootstrap is right: blocks of 1, 5, 10, 15 and 30 days give the same
half-width (0.011 to 0.013), and of 21 further pairings that cannot bear on the twilights (each passage given
its own meter's cloud 20 to 120 days later) one range left nought out, with the spread of the 21 figures
(0.0086) matching the ranges (0.0093). Fit D's single points are sound beside each other; its fault is M1.

**4. The model.** The tally is what its head says. At all six depths the profile is centred on the terminator
to 0.01 degree, and its width fits the geometry of a beam that rises 5 km within 2.3 degrees of its lowest
point. The sheet's figures match the outputs, and 1.34, 1.24, 0.14 and 0.07 follow from the stored sums.

**5. The sampling.** Sound. At the terminator point the Sun stands within 0.002 degree of the horizon for
every passage, two degrees beyond it at +2.000, at the mirror point at twice the depth below. Every dusk's
terminator lies west and every dawn's east. The cells picked are right for both grids.

**6. My own plants** are in M1 and in answers 1 and 2 (`s72/t3.py`, `s72/t8.py`). Three more: an effect in dusks only gives -0.027 pooled
and fails L5, rightly; one of low cloud only gives nothing in fit A and -0.057 for low cloud in fit B; one
spread over seven degrees gives -0.043 with the peak at k = -1.

## What I did not check

- The two readers against their stores, the day index of the satellites' store, and the lagged fetch: no
  network.
- Anything on the real pairing. In particular whether cloud at the meter, at the terminator and at the mirror
  point are as evenly alike on clear twilights as in the trial fields.
- The model's physics beyond the tally: `twimc.py` itself I did not read again.
- Rozenberg's pages; I used the searcher's quotations and arithmetic.

Nothing of mine is running. My programs and outputs are in `/home/agent1/night/check/s72/`.
