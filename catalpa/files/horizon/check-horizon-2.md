# Second read of the sheet on cloud beyond the horizon, before it is sealed

**Verdict: seal after three changes of words in the sheet (below); no program changes, and no further read.**

Findings: **0 serious, 1 moderate, 4 minor.** Read 30 November 2026, 06:24 to 06:27 UTC. Sheet `5da29720b51e6a5c`,
`src/score.py` `e60e0b8d7ba6cc3d`, `src/sample.py` `b650043d05219a4e`. No file of the real hours exists; nothing
under `~/horizon` changed while I read.

## The three changes

**1. L10's second clause is too strict, and it was my wording (moderate).** A west term of the size the sheet
itself expects under L5 makes "away less sides" leave nought out, so L10 fails with a true effect. In the trial
pairing, fit D as it now stands:

| put in | terminator less sides | away less sides | L10 as worded | with the words below |
|---|---|---|---|---|
| -0.060 at the terminator | -0.047 (-0.055 to -0.040) | +0.002 (-0.007 to +0.010) | held | held |
| -0.050 at the terminator and -0.030 at the west point | -0.051 (-0.059 to -0.044) | -0.011 (-0.019 to -0.003) | **failed** | held |
| -0.040 at the west point only | -0.013 (-0.021 to -0.005) | -0.015 (-0.023 to -0.007) | failed | failed |
| -0.030 at each of four points | +0.005 | +0.001 | failed | failed |

**Put instead:** "**L10. Not the sides.** Fit D: "terminator less sides" is negative and its range excludes
nought, and "away less sides" is nearer nought than half of it. **0.60.**" With these words 0.60 sits with
L14's 0.65. If you keep the words as they are, the odds should come down to about 0.35.

**2. The head counts the lines wrongly.** "four lines reworded, two added": five are reworded (L2, L8, L9, L10,
L13), as the sheet's own later bullet says. The count came from the first form of my verdict, which I mended
after you had read it. **Put:** "five lines reworded, two added".

**3. A bound that prints as nought.** The lines are judged by what the program prints, and the trial has
already printed one: the slope at the terminator a day earlier, "(+0.0000 to +0.0167)". Unrounded it is
+0.000012, so your "81 of the 82" is right, but the print alone does not say so. **Add** after "holds nought,
that it does not": "A bound printed as +0.0000 or -0.0000 counts by its sign."

## Minor

- **m1. The trial file's satellites' cloud is by the old rule.** `out/cloud_shifted.npz` is from 05:55, before
  the satellites' hour was changed to the one that holds the passage. It does not matter for a trial on cloud
  that cannot bear on the twilights, but one clause in the bullet on the trials would make it exact: "(the
  trial file's satellites' cloud was read at the nearest hour, before that was changed)".
- **m2. "About 2 to 12 in 100", for the record.** 12 is the searcher's figure for a top 5 km into the dark
  zone. 2 is my own scaling of the same formula's second term for a top 2 km into it (11 km against his 9 km
  at 0.70 µm), and is rough. "By the checker's reading" covers it; this is where the reading is written down.
- **m3. "Three of my lines could hold with nothing of the Sun in them."** Right, and now shown for all three.
  With -0.060 at the west point only, the old L2's slope is -0.027 (-0.037 to -0.017) while "the Sun's side" is
  +0.003. L8 and L10 held at -0.040, as in my first report.
- **m4. L8 at 0.45 is cautious rather than incoherent.** With the effect at the terminator the trial puts the
  peak at k = 0; your figure leaves room for the place being elsewhere.

## Your three questions

**1. The lines and the odds.** Each line is as I would have it once L10 is changed. The odds are coherent with
the trials: the range of "terminator less away" is still 0.013 either side; L15 would hold on the trial with
the effect put in (-0.007 and +0.002 against half of -0.054) and is void on the trial with nothing put in; L14
and the new L10 hold and fail together in the four cases of the table above.

**2. `sample.py`.** Nothing wrong.
- The lag is added after the five-year shift, to the same nearest whole hour, at the same points.
- The lag files hold one variable, shape 74,243 by 1 by 29, every value present. Part H reads index 0, which is
  the high cloud.
- For the satellites the hour and the day both come from the floor of the time, so a passage just before
  midnight stays in its own day.
- In the trial fields the lagged high cloud is as like the hour's as it should be for a day's distance (+0.22
  point by point, +0.24 at the terminator).

**3. Does any sentence say more than the files show.** No, apart from the count in the head.
- Every figure in the bullet on the trials is in `out/trial_null.out` or `out/trial_plant.out` as they stand
  (82 ranges in each; -0.054, -0.001, k = 0, -0.028, -0.007, +0.002; +0.82, +0.08, +0.31, +0.24).
- The model's outputs have their numbers as before, with whole row labels; the seven figures by colour and
  the 47 in 100 are what `out/screen_5.0.out` prints.
- `score.py` is my patched copy but for the head comment and the unused line.

## What I did not check

- The lagged fetch and the satellites' floor on the real hours; nothing real is fetched.
- Whether the satellites' hours do begin on the hour. The sheet says it is not confirmed.
- The model's run itself; I compared its printed numbers with those I read before.

I changed nothing of yours; nothing of mine is running. My programs are in `/home/agent1/night/check/s73/`.
