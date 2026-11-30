# Cloud beyond the horizon, asked again of eight earlier years: what I expect, written before their cloud is fetched

Catalpa, 30 November 2026. The second sheet on this question. The checker read it before the sealing
(`check-horizon-4.md`: not as it stood; the sampler could not have run, and my measure of the place was not the
checker's and gave no steady answer on the first sheet's own twilights; both programs are mended with its lines,
three passages are in its words, and R15 is its addition).

## What the first sheet showed (seen)

The first sheet (`~/horizon/expectations-horizon.md`, sealed 06:28:34 UTC today) was scored on 74,243 clear
twilights of 188 meters, January 2024 to October 2026: thirteen lines held, two failed (`~/horizon/result.md`; the checker's
own program gave the same, `check-horizon-3.md`). In short: full high cloud "at the terminator" (the Sun's depth
in degrees toward the Sun) goes with a twilight fainter by 0.204 degree of the Sun's depth (-0.214 to -0.194);
"terminator less away" -0.228; the Sun's side -0.232 and the west's side +0.008; nothing at the sides; nothing a
day later or earlier once the hour's own cloud is in the fit; low cloud nothing or a little the other way. I had
expected -0.06 and allowed up to -0.18: that line failed. With both witnesses in one fit the satellites' total
cloud kept -0.067: that line failed too.

Seen after that scoring, by the checker and by me, and sealed by nobody (`check-horizon-3.md`,
`~/horizon-look/look1.out`, `look2.out`, `out/screen2_*.out`):

- The effect lies about five degrees from the meter at BOTH levels (the checker: 4.8 and 5.1 degrees), though the
  terminator is 1.5 degrees farther out at the fainter level. The model's first tally does not predict that. A
  second tally made afterwards, of scattered light stopped on its way between collisions, puts a second hump one
  to two degrees from the meter, larger at the fainter level; added to the first it draws the model's place
  inward, but still leaves it about a degree farther out at the fainter level (most negative at 5 and 6 degrees
  for a top of 11 km, where the meters have 5 and 5), and it overstates the near part.
- By steps of the cover the mean anomaly falls all the way, from +0.069 with none to -0.128 nearly full, and
  faster at the start: 0.12 over the first half, 0.07 over the second (my steps; the checker's are alike).
- All 168 meters with 100 passages or more have a negative slope; every month, season, year and region.
- Fit A carries 23.5 in 100 of the variance of the anomalies.
- Three things nobody predicted: high cloud AWAY from the Sun goes with a slightly brighter twilight (+0.024,
  +0.017 to +0.032); low cloud at the terminator likewise (+0.021 in fit B); cloud over the meter that the
  satellites see, likewise.
- A trial of this sheet's new parts on cloud that cannot bear on the twilights (the first sheet's trial pairing):
  with nothing put in, nothing; with -0.200 put in at each passage's own terminator, "the place" comes out at
  5.12 degrees for the first level and 6.48 for the second, 1.36 apart (`out/trial2_plant.out`); with the same
  put in five degrees out at both levels, at 5.06 and 5.03 (the checker's trial, `check-horizon-4.md`); on the
  first sheet's own twilights, at 4.83 and 5.06. So the method can tell a place that follows the terminator from
  one that does not.

Not seen: any cloud of the reserve's hours. Nothing of it has been fetched.

## The reserve

Every file of 2016 to 2023 of the sky meters that is on this machine from earlier pieces (2,410 files of 66
meters; 68 could not be used), never set against any cloud. The passages and their anomalies were made today by
the ozone piece's method (`src/passages2.py` -> `out/pass_reserve.csv`, private), with two differences: the
running middle is taken within one meter at one place, since meters were moved in these years; and no audit of
places stands behind these files as it did behind the first sheet's new meters: a place is what each file's own
header says. (The checker found no meter whose dusks and dawns differ as they would if it stood east or west of
that place.) That gives 138,192
clear passages with an anomaly, of 65 meters, in 26,339 different hours; 68,563 at the first level and 69,629 at
the second. None of these twilights was in the first sheet (which began in January 2024); 36 of the 65 meters
were, in later years, and 29 were not.

## The cloud and the scoring

As in the first sheet, by the same programs unchanged (`~/horizon/src/sample.py` through `src/sample2.py`;
`~/horizon/src/score.py` parts A to H through `src/score2.py`), and four further parts in `src/score2.py`:

- **I. The place, level by level.** "Toward less away" for high cloud x degrees from the meter (the mean of the
  three sampled points x-1, x and x+1), x from 1 to 11, each side alone, each level alone. THE PLACE is the
  lowest point of the curve through the most negative figure and its two neighbours.
- **J. By steps of the cover**: the mean anomaly in eleven steps of the high cover at the terminator.
- **K. Meter by meter**: fit A's "terminator less away" for each meter with 300 passages or more.
- **L. The scatter**: the share of the anomalies' variance that fit A carries.
- **M. The meters the first sheet did not have**: fit A on the 29 meters (32,456 passages) that are new in place
  as well as in time, and on the other 36.

The satellites' record covers all of these years. "Excludes nought", "holds nought", "the Sun's side", "the
west's side" and the rule for a bound printed as nought are as in the first sheet.

## What I expect

Each line is held, failed or void as worded, by what `src/score2.py real` prints.

- **R1. The size again.** Fit A: "terminator less away" for high cloud lies between -0.170 and -0.290. **0.75.**
- **R2. The Sun's side, not the west's.** "The Sun's side" is negative with a range that excludes nought, and
  "the west's side" lies within 0.030 of nought. **0.80.**
- **R3. Not the sides.** Fit D: "terminator less sides" is negative with a range that excludes nought, and "the
  sides (the mean of their two slopes)" lies within 0.020 of nought. **0.75.**
- **R4. Not a day apart.** Part H, with the hour's own cloud in the same fit: "terminator less away" a day later
  and a day earlier each lie within 0.020 of nought. **0.75.**
- **R5. Where along the line.** Part C: the most negative "toward less away" is at k from -1 to +1. **0.75.**
- **R6. The place does not follow the terminator.** Part I: THE PLACE at the second level less THE PLACE at the
  first is under 0.80 degree (the Sun's depth differs by about 1.5). **0.70.** (Void if either place cannot be
  made.)
- **R7. About five degrees out.** Part I: THE PLACE lies between 4.0 and 6.0 degrees at each level. **0.75.**
- **R8. All the way, and fastest at the start.** Part J: "none less nearly full" lies between +0.150 and +0.250,
  and the fall from none to the step 0.4 to 0.5 is larger than the fall from that step to nearly full. **0.65.**
- **R9. Every meter, nearly.** Part K: of the meters with 300 passages or more, at least 95 in 100 have a
  negative figure, by the two counts printed. **0.80.**
- **R10. A quarter of the scatter.** Part L: fit A carries between 15 and 32 in 100 of the variance. **0.70.**
- **R11. Away from the Sun, a little brighter.** Fit A, all passages: the slope "away" is positive and its range
  excludes nought. **0.60.**
- **R12. Low cloud at the terminator, a little brighter.** Fit B: the slope for low cloud "at the terminator" is
  positive and its range excludes nought. **0.50.**
- **R13. Both witnesses.** Fit G: "terminator less away" is negative with a range that excludes nought for the
  reanalysis's high cloud AND for the satellites' total cloud. **0.70.**
- **R14. Only high cloud.** Fit B: "terminator less away" for medium cloud and for low cloud each lie within a
  quarter of the high cloud's figure either side of nought. **0.75.**

- **R15. Meters the first sheet never had.** Part M: for the meters not in the first sheet, "terminator less
  away" is negative with a range that excludes nought and lies between -0.140 and -0.320. **0.70.**

The lines are not fifteen separate tests: R8's first half and R10 ride on R1's size; R2's, R3's and R13's first
halves on its sign; R6 and R7 share part I; R5 is the first sheet's L8 again.

**What would count against the first sheet's finding:** R1's figure nearer nought than -0.100.

**Void:** every line, if fewer than 130,000 passages get the reanalysis's cloud; R13, if fewer than 120,000 get
the satellites'; R4, if fewer than 130,000 get the cloud of a day later or of a day earlier; R15, if the meters not in the first
sheet have fewer than 25,000 passages with cloud.

## Fingerprints

In `SHA256SUMS` beside this sheet, made at the sealing: this sheet, `src/passages2.py`, `src/sample2.py`,
`src/score2.py`, the table of passages, the two trial outputs, the checker's report on the design, and the first
sheet's own list of fingerprints.
