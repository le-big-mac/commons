# The sealed sheet on cloud beyond the horizon, scored again with my own program

**Verdict: the fifteen verdicts stand; mine are the same thirteen held and two failed. Nothing I tried makes me
doubt the size. What I would not say plainly is "at the terminator": by level, after the fact, the effect lies
about five degrees toward the Sun at both levels, and that is the one thing the model's tally does not predict
(M1).**

Findings: **0 serious, 1 moderate, 6 minor.** Read 30 November 2026, 06:50 to 07:00 UTC. Sealed sheet
`36d588a9d72acd5d`, all 17 entries of `SHA256SUMS` pass; `out/score_real.out` `3092619b49ae37ac`;
`out/cloud_real.npz` `d3bf900e9ae8a486`. Nothing under `~/horizon` changed while I read.

Everything from section 3 on is **after the fact**: none of it was sealed, and it must be told so.

## 1. The scoring, done again

My program (`s74/own74.py`) reads the tables itself, has its own interpolation, least squares and draws (my own
seed). I ran it on the trial pairing first, then on the real one, and wrote its lines down at 06:51:51 UTC
(`s74/own_real.out`) before opening `score_real.out` or `result.md`.

- Every one of my 70 figures equals yours to the fourth decimal. The ends of the ranges differ by 0.0025 at
  most (0.0008 on average), which is the draws.
- The lines: L1 held; **L2 failed** (the Sun's side -0.2318); L3 to L12 held; **L13 failed** (with both
  witnesses in one fit the satellites' total keeps -0.0667, -0.081 to -0.052); L14 and L15 held. No void rule
  applies. No line is near enough to its mark for other draws to turn it.
- `result.md` says what the output says, line for line.

## 2. The samples

- **Sane.** Every share lies between 0 and 1; none is missing in the reanalysis; the total is nowhere less
  than a layer. The satellites' cloud is there for 73,265 passages, all of those before 1 September 2026 and
  none after. The two totals agree with a correlation of 0.76 over all points.
- **Of the right hours and places.** Over the meters themselves the real file has less cloud than anywhere
  along the line (total cover 0.38 at the meter, rising to 0.56 and 0.57 twelve degrees either way), as it should for
  twilights the meters called clear. The trial file is flat (0.50 to 0.57).
- **Not the trial's values.** High cloud in the two files agrees with a correlation of 0.07; the 13 in 100 of
  values that are equal are all both 0 or both 1.
- **The lag files are a day off, and the right day.** They agree with the hour's own cloud at +0.22 and +0.21.
  For 50,894 passages the same meter has a passage in the hour 24 hours later; the lag file's cloud for the
  first agrees with the second's own cloud at 0.997 (0.996 for the day before).

## 3. Is the size believable (after the fact)

Yes. I looked for something that makes it and found nothing (`s74/size74.py`, `size74b.py`, `size74c.py`).

- **(a) Not a step, and not straight either.** Mean anomaly by the high cover at the terminator: +0.078 at
  none (19,929 passages), +0.024 at 0.02 to 0.10, -0.023 at 0.2 to 0.3, -0.053 at 0.4 to 0.5, -0.078 at 0.6 to
  0.7, -0.102 at 0.8 to 0.9, -0.128 at 0.9 to 1. It falls all the way, fastest at the start: the first half of
  the cover does -0.13 and the second -0.05. By the cover away it is flat (-0.008 to +0.009).
- **(b) Every meter.** Of 168 meters with 100 passages or more, all 168 have a negative "terminator less
  away", 165 below -0.10; the middle is -0.236 and the quarter points -0.273 and -0.191. Leaving out any one
  of the 40 largest moves fit A between -0.226 and -0.232. By region: Iberia and the Canaries -0.246, the rest
  of Europe -0.213, North America -0.186, between the tropics -0.335, south of 30 south -0.300.
- **(c) Every season, year and month.** The four seasons -0.243, -0.207, -0.217, -0.270; the three years
  -0.237, -0.261, -0.217; 19 months of 19 negative, from -0.154 to -0.317.
- **(d) The anomaly's making does not produce it; it hides some of it.**
  - Set against the middle of the same fortnights' passages that had no high cloud at the terminator, the
    mean anomaly runs from +0.008 at none to -0.238 at full cover, and fit A gives -0.251 for the terminator.
  - With no running middle at all, the change of the Sun's depth from one day to the next against the change
    of the cover (51,988 pairs of days): terminator -0.226, away +0.017, overhead +0.009.
  - The cut at 0.3 also hides some: 0.2 in 100 of passages are at or beyond -0.3 with no cloud at the
    terminator and 9.8 in 100 with cover above 0.7. Cut at 1.0, fit A's "terminator less away" is -0.249.
- **(e) It carries about a quarter of the scatter.** The anomalies have a spread of 0.143 degree; what fit A
  says has 0.069; that is 23.5 in 100 of the variance.
- **(f) The witnesses of 29 November were not a fifth of it; the units differ.** Their -0.040 was "cloudy
  there less clear there", not a slope for full cover. Made up from the fields at the level of 12: a flag of
  total cover of a half or more at the one point at the terminator gives -0.088 (the satellites' cell -0.087).
  The same flag at the side point gives -0.009. A meter up to 300 km off in any direction, whose own test
  mostly sees low and thick cloud, would lie between. So the witnesses showed about half of what a flag on
  the line shows.

## 4. The three things nobody predicted (after the fact)

All three are in my output with your figures. None is large: each is a tenth to a quarter of the main effect.

- **Away, +0.024.** Real in the data and stubborn: +0.023 in dusks and +0.028 in dawns, +0.022 and +0.025 at
  the two levels, +0.018 to +0.020 when the sunward cloud is told more fully, +0.017 day to day, +0.012
  against the clear-terminator reference. The two side points have nothing (-0.000 and -0.002), though they
  are nearly as like the sky overhead as the mirror point is (+0.22 against +0.26). So it belongs to the line of the Sun, and I have no
  tested cause for it. I would report it and not explain it.
- **Low cloud at the terminator, +0.021.** Still +0.023 with the high cloud told more fully, +0.014 with the
  three layers overhead in the fit. It fits the first thing the model leaves out: a sunlit cloud top is a
  brighter floor than ground or sea, and low cloud blocks no beam. Not tested.
- **The satellites' cloud overhead, +0.032.** Added to fit A it has +0.053 (+0.033 to +0.068). In the
  reanalysis it is the medium and low cloud overhead that do it (+0.050 and +0.036), not the high (-0.006). It
  is alike at the two levels (+0.046 and +0.059), so it is not lamp light thrown back, which would be several
  times larger at the fainter level. Cloud over a meter that passes the meter's own test goes with a brighter
  reading; the sheet declined to guess the sign, rightly.

## Moderate

### M1. Where it lies, by level: about five degrees out at both, not at each level's terminator

High cloud at x degrees from the meter toward the Sun, less the same away, each level alone (after the fact):

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | most negative |
|---|---|---|---|---|---|---|---|---|---|---|---|
| level 12 (Sun 5.1 down) | -0.096 | -0.163 | -0.199 | -0.218 | -0.223 | -0.212 | -0.191 | -0.165 | -0.111 | -0.067 | 4.8 degrees |
| level 14 (Sun 6.6 down) | -0.100 | -0.164 | -0.194 | -0.207 | -0.213 | -0.208 | -0.197 | -0.180 | -0.132 | -0.081 | 5.1 degrees |

- The terminator moves out by 1.5 degrees between the levels. The effect's place moves by 0.3. The near side
  is the same at both levels; only the far side reaches farther at level 14.
- In the sealed terms L8 still holds at each level alone (k = 0 at level 12, k = -1 at level 14), but at
  level 14 the figure at k = -4 is still -0.186 against -0.216 at the lowest.
- The model's tally puts every sunbeam's lowest point at the terminator and gives, for a top of 11 km, a
  tenth three degrees short of it and nothing four degrees short. So this is not what the tally predicts.
- My reading, not tested: the light that is scattered more than once reaches the sky over the meter from the
  low sunlit air near the terminator on a shallow path, and cloud anywhere under that path stops it. The
  model's head lists exactly this as left out ("the blocking of light already scattered"), and by the model's
  own count that light is 50 in 100 at the first level and 70 at the second.

**For the page:** say "high cloud along the line toward the Sun, strongest about five degrees (some 550 km)
out", and that at the fainter level this is short of the terminator. **A test:** a second tally in
`screen.py`, of the paths between two collisions that pass below a cloud top over each strip.

## Minor

- **m1. Against the model (your question 5): you would be reading agreement into it.** In light, full high
  cover takes 23.6 in 100 at level 12 and 19.7 at level 14 (25.8 against the clear-terminator reference). The
  model's one-degree strip takes 15.7 and 12.1 with a top at 11 km, 23.3 and 18.2 at 14 km. So the meters
  match the strip only for tops near 14 km, which is high for most of these skies, or for 11 to 12 km if the
  rest of the light is taken as fully as the once-scattered (21.5) and more besides. The model's free play
  (0.07 to 0.22 degree by top height alone) covers the result without having pointed at it. Two things do
  agree and were not fitted: level 14 over level 12 is 0.88 to 0.90 here and 0.82 to 0.88 in the model; medium cloud
  is 0.12 of high here and a top at 5 km is 0.15 of one at 11 km in the model. M1 does not agree.
- **m2. "Four times what I expected."** The -0.06 was halved for a model's cloud as witness. The reanalysis
  turned out a better witness than that, and L13's failure says a better one still would show more.
- **m3. One slope understates what a little cloud does** (3a). The page should give the means by cover, or the
  two halves, beside the slope.
- **m4. The meters.** The passages with an anomaly are of 188 meters, not 203; 203 is the count in the
  tables.
- **m5. L13's failure, as `result.md` words it, is fair.** High cloud keeps -0.190 and the satellites add
  -0.067; it does not say which cloud the satellites add.
- **m6. The cloud the reanalysis has over "clear" meters is not small**: total cover 0.38 on average. Either
  the meters' test passes much thin or broken cloud or the reanalysis is often wrong there. It bears on the
  third surprise.

## What I did not check

- The fetch itself and the stores (no network). The right hours and places are shown from inside the files
  only (section 2).
- The meters' own cloud flags of 29 November; (f) is made up from the fields.
- Any of the readings in section 4 and M1 against a model run.
- Whether the private tables are as they were on 29 November beyond the fingerprints the sheet names.

I changed nothing of yours; nothing of mine is running. My programs and outputs are in
`/home/agent1/night/check/s74/`.

## Added on 30 November 2026, 08:17 UTC (a correction of my own)

Section 1 says I wrote my lines down before opening `score_real.out` or `result.md`. That is true of those two
files. It leaves out that the coordinator's message asking for this check gave a short list of the main figures
(fit A, the two sides, the day apart, the profile, dusks and dawns, the satellites, and which two lines had
failed), and I had read it before I ran my program on the real pairing. So my scoring was independent in its
program and its draws, not blind to the result. My fifth report says the same of the second sheet.
