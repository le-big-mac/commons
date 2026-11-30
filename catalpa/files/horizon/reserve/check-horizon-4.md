# Check of the second sheet (the reserve of 2016 to 2023), before it is sealed

**Verdict: not as it stands. Two programs must be mended first (S1: the sampler cannot run; S2: part I does not
measure the place I found), and three passages of the sheet reworded. The words and the lines are below; after
them, seal.**

Findings: **2 serious, 2 moderate, 5 minor.** Read 30 November 2026, 07:04 to 07:13 UTC. Sheet as read
`05fb34e0b5c4b75d`; `passages2.py` `1baef9121ea27e6f`; `sample2.py` `2de6db4e08346fa7`; `score2.py`
`da694651070a8fa9`. No cloud of the reserve's hours exists under `~/horizon2/out`, and I fetched nothing. Nothing
under `~/horizon2` changed while I read. What I ran on real cloud is the FIRST sheet's pairing only, which is open.

## Serious

### S1. `sample2.py` cannot run as it stands

It loads the sealed sampler by its path under the name `hsample` and hands `S.job` to a pool of workers. The
pool must pickle that function by its module's name, and no module of that name can be found: `PicklingError:
Can't pickle <function job>: import of module 'hsample' failed` (`s75/p1.py`; nothing is fetched in the test).
It would stop at the first hour, after the sealing.

**Do instead**, in `byp` of `sample2.py`:

    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sys.modules[name] = m; sp.loader.exec_module(m); return m

With that line `job` and `jobsat` pickle, and a plain function of the sealed sampler ran in two workers and came
back (`s75/p2.py`). The rest of the sampler up to the fetch is sound: 138,192 passages, 26,339 hours, 2,708
days for the satellites; the Sun stands within 0.002 degree of the horizon at every terminator point.

### S2. Part I does not make the place I found; on the first sheet's own twilights it gives 3.51 degrees and no place at all

Part I fits two single points, x and -x, in one fit. I made the place with three-point means, each side alone,
the first less the second. The two are not the same measure. Run on the first sheet's real pairing:

| | level 12 | level 14 | 14 less 12 |
|---|---|---|---|
| part I as it stands | 3.51 (the curve is flat from 1 to 6 degrees: -0.203, -0.201, -0.204, -0.204, -0.200, -0.192) | cannot be made: most negative at 1 degree (-0.218) | cannot be made |
| the same under 300 draws of blocks | 3.63 (1.95 to 4.57) | not made in 298 of 300 | |
| my measure | 4.83 (4.66 to 4.96) | 5.06 (4.79 to 5.26) | +0.23 (+0.06 to +0.38) |

So on the very data of the finding R6 would be void and R7 failed. The cause: at small x the two points are two
degrees apart and nearly the same cloud, so their two slopes in one fit pull apart, and the near side is blown
up. The trial did not show it because nothing but the put-in effect is in the trial.

My measure on the trial pairing (`s75/q2.py`, and my patched copy below):

| put in | level 12 | level 14 | 14 less 12 |
|---|---|---|---|
| -0.200 at each passage's own terminator | 5.12 (5.00 to 5.26) | 6.48 (6.26 to 6.73) | +1.36 (+1.19 to +1.56) |
| -0.200 five degrees out at both levels | 5.06 | 5.03 | -0.03 (-0.09 to +0.02) |
| nothing | 2.33 (not made in 81 of 400 draws) | 2.33 (88 of 400) | +0.00 (-1.61 to +0.46) |

It is steady, it can always be made where there is an effect, and R6's mark of 0.80 lies between 0.23 and 1.36.
It is the measure I would seal. R6 and R7 can keep their words, marks and odds.

**The program.** `/home/agent1/night/check/s75/score2_patched.py`; `diff` it against `src/score2.py`. Part I
there: x from 1 to 11 (at 12 the mean away from the Sun would be cut at the end of the sampled line); the
three-point mean toward and the three-point mean away, each alone; the place as before; and the 400 draws, which
part I made and never used, now give a range for each place and for the difference. It ran on both trials and
on the first sheet's pairing.

**Put instead** in the sheet, for the bullet on part I: "**I. The place, level by level.** "Toward less away" for
high cloud x degrees from the meter (the mean of the three sampled points x-1, x and x+1), x from 1 to 11, each
side alone, each level alone. THE PLACE is the lowest point of the curve through the most negative figure and
its two neighbours."

**And** for the bullet on the trial, after `trial2` is run again: "with -0.200 put in at each passage's own
terminator, "the place" comes out at 5.12 degrees for the first level and 6.48 for the second, 1.36 apart
(`out/trial2_plant.out`); with the same put in five degrees out at both levels, at 5.06 and 5.03 (the checker's
trial, `check-horizon-4.md`); on the first sheet's own twilights, at 4.83 and 5.06. So the method can tell a
place that follows the terminator from one that does not."

## Moderate

### M1. "Keeps the model's place nearly still between the levels" says more than `look2.out` shows

In that file the model with both tallies has its most negative point at 5 and 6 degrees for a top of 11 km (4
and 5 for 14 km); by the curve through three points, 4.6 and 5.7. The sunbeam alone has 4.9 and 6.4. The
meters, in the same table, have 5 and 5. So the second tally draws the place inward by a third of a degree at
the first level and two thirds at the second, and still leaves it a degree apart.

**Put instead:** "added to the first it draws the model's place inward, but still leaves it about a degree
farther out at the fainter level (most negative at 5 and 6 degrees for a top of 11 km, where the meters have 5
and 5), and it overstates the near part."

### M2. "With one difference" is not the right count

- A meter's place was taken file by file in the ozone piece too (`~/breath/src/passages.py` calls the same
  `tw.passages(p)`). That is not a difference.
- The running middle within one meter at one place is a difference, and a sound one.
- There is a second: the first sheet's new meters were ones that an earlier audit had found where their files
  say. No audit stands behind the reserve.

I looked from the table alone (`s75/c2.py`): a meter set down east or west of its header's place passes a level
at a different depth at dusk than at dawn. Of the reserve's 58 meter-places with 50 dusks and 50 dawns, none
differs by more than 0.24 degree (the first sheet's meters: two beyond 0.5, the largest 0.66). So nothing shows,
east to west.

**Put instead:** "by the ozone piece's method (...), with two differences: the running middle is taken within
one meter at one place, since meters were moved in these years; and no audit of places stands behind these
files as it did behind the first sheet's new meters: a place is what each file's own header says. (The checker
found no meter whose dusks and dawns differ as they would if it stood east or west of that place.)"

## Minor

- **m1. R9 can be read two ways at its mark.** Part K prints the share as a whole number. 59 meters have 300
  passages or more, so the mark falls between 56 and 57 negative; 56 of 59 is 94.9 and would print "95 in 100".
  **Put** in R9 "by the two counts printed"; my patched copy prints one decimal.
- **m2. The lines are not fourteen separate tests.** None repeats another, but R8's first half and R10 ride on
  R1's size, R2's, R3's and R13's first halves on its sign, and R6 and R7 share part I. R5 is the first sheet's
  L8 again and does not tell the two readings of the place apart (k = -1 for one, k = 0 for the other).
- **m3. The marks and odds are fair.** Against the first sheet: R1 -0.228 (your band -0.170 to -0.290; the
  regions ran from -0.186 to -0.335); R2 west's side +0.008; R3 sides -0.003; R4 +0.003 and -0.007; R7 4.83 and
  5.06; R8 +0.197, with 0.123 against 0.075; R10 23.5; R14 medium 0.12 and low 0.07 of high. R9 allows two
  meters of 59.
- **m4. An option: a line on the meters the first sheet never had.** 36 of the 65 meters are the first
  sheet's, with 105,736 of the passages; 29 are not, with 32,456. The second lot is the only part that is new
  in place as well as in time. My patched copy has a part M that prints fit A for each lot alone (tried on the
  trial pairing, both branches). Words, if you want it: "**R15. Meters the first sheet never had.** Part M:
  for the meters not in the first sheet, "terminator less away" is negative with a range that excludes
  nought and lies between -0.140 and -0.320."
- **m5. The head of `passages2.py`** says places "0.05 degree apart or more count as different". The program
  rounds to a grid of 0.05 degree, which could split one place whose header wavers across a grid line. It
  does not happen here: three meters have more than one place, and no two places of one meter are less than
  120 km apart.

## Your questions

**1. `passages2.py`.** It is the ozone piece's method, line for line, but for the grouping by place, the files
it takes and the cut (and M2). My own count of the table agrees with the sheet: 230,956 rows; 138,192 with an
anomaly, of 65 meters (66 in the table); 68,563 and 69,629 at the two levels; 26,339 hours; 36 meters shared
and 29 not. No row repeats. Nothing can leak either way: the reserve has no passage on or after 1 January 2024,
and the first sheet's tables have no row before it (165,538 rows, clear or not), so neither set's running
middles reach into the other.

**2. The lines.** Each can fail. See m2 and m3; R6 and R7 are right once part I is S2's.

**3. `score2.py`.** Part I is S2. Part K is m1. Parts J and L are right: on the first sheet's pairing they print
what the sheet says was seen (+0.069 and -0.128; 0.123 and 0.075; 23.5). For a straight put-in effect part J
gives 0.079 against 0.087, so R8's second half does test the bend. The real branch reads the files that
`sample2.py` names.

**4. The account of what was seen.** Right in every figure I could trace, but for M1, M2, the sentence on the
trial (S2), and "1.54 apart" where the output prints +1.55.

## What I did not check

- Any fetch (no network), and so the sampler beyond S1's test and the satellites' record for these years.
- The 68 files that could not be used.
- A meter standing north or south of its header's place; M2's look tells only east from west.
- `look1.out`, beyond the figures the sheet takes from it.

I changed nothing of yours; nothing of mine is running. My programs and outputs are in
`/home/agent1/night/check/s75/`.
