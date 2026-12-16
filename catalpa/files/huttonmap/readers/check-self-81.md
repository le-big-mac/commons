# check-self-81: the sealed Hutton-pillars sheet scored by my own program; the draft reading attacked

START 14:07 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> My own program (my own reader of his tables, my own reading of the tile by its tags, my own patches, fit and sums)
> gives the sealed result: the southern station 8 m and the northern 20 m from the published places, his meridian
> +0.3 and +0.4 degrees, 1,336 m between the parallels, a middle difference of 31.9 feet, eight lines of eleven. The
> 8 m and 20 m are sound as a finding that his plan and the published places agree, to the 16 to 40 m by which the
> fit moves when parts are left out; the published places fit his tables as well as the best places do, to one part
> in a hundred of the misfit. The 32 feet are his and not the model's: two samplings differ by a foot, the 90 m
> model by two, and a table true to ten feet read 20 m off would still show 40 to 70 in a hundred within ten feet
> where his shows 17. The hundreds of feet in the outermost rings of the southern station are his far southern
> ground and not a fault of the fit: where the model has the high ridge his figures agree with it within a tenth;
> due south and south-east he has rising ground where the ground falls. But "his sum is short" needs taking apart:
> of the 7 in 100 in his own patches three quarters lie in the two rings nearest the stations and a third in that
> far ground, and the firmest part of the 13 is the 213 patches he left blank. And "5.53 against 5.51" says nothing:
> rock, stars and sum together allow 4.9 to 6.2.

## The seal

`sha256sum -c` on the sealed list at my start: 60 of 60 OK. Sealed 14:03:33 UTC by sheet/SEALED-AT.

## What I kept to

- No network; I wrote only under s234 and this report; I edited nothing under the study's folder or the tables'
  folder, and ran none of your programs.
- My count (score234.py) shares no code with yours. It was fingerprinted at 14:10:23 UTC (part1_234.sha), before I
  opened out/real.out, out/real.json, your reading-draft.md or anything under after/. I had read the sealed sheet
  first.
- One process at a time, one thread, nice 15.
- Read after my count: reading-draft.md, out/real.out, after/where.out. Not read: after/where.py, src/hutton.py as
  mended, the thirteen rehearsals.
- My interest: check-self-80 was mine; the tile's reading and the like-with-like sum of this run are my findings, so
  an agreement of my count with yours on those is partly my own echo. The fit and the patches I wrote afresh.

## Slips of my own

- My reader of the tiles has a line left from a first attempt that the next line overrides; it changes nothing, and
  stands in the fingerprinted file as it ran.
- My sharpness at the southern station is 1.42 where yours is 1.43: I take the far places on coarse samples and the
  fitted place on fine ones.

## Part 1. My own count

| figure                                     | yours            | mine             |
|--------------------------------------------|------------------|------------------|
| altitudes, depressions, patches filled     | 529, 1227, 1707  | 529, 1227, 1707  |
| his sum by his rule                        | 158.036          | 158.036          |
| southern station from the published place  | -6 E, -6 N: 8 m  | -6 E, -6 N: 8 m  |
| northern station                           | +20 E, -2 N: 20 m| +20 E, -2 N: 20 m|
| turn, south and north                      | +0.3, +0.4       | +0.3, +0.4       |
| fitted level less the model's ground       | -4, -4 m         | -3.9, -4.2 m     |
| misfit at the fitted place (feet)          | 72.4, 55.3       | 72.4, 55.3       |
| sharpness                                  | 1.43, 1.65       | 1.42, 1.65       |
| middle difference (feet)                   | 35, 29; all 32   | 35.2, 28.8; 31.9 |
| within ten feet; within five               | 298; 159         | 298; 159         |
| correlation                                | 0.956, 0.984     | 0.9563, 0.9845   |
| his rise for a foot of the model's         | 0.99, 0.97       | 0.990, 0.970     |
| outer rings over inner                     | 73 and 45 over 23 to 25 | 3.13, 1.77 |
| north between the fitted places            | 1,336 m          | 1,336 m          |
| the model by his rule in his patches       | 169.324          | 169.324          |
| the blank patches                          | 15.101           | 15.101           |
| fine steps to his rings; to 50 km          | 179.335; 181.384 | 179.335; 181.384 |
| the Earth's density                        | 5.53             | 5.53             |

The lines by the sheet's words: P1, P1b, P2, P3, P4, F1, A1 and A4 held; A1b, A2 and A3 failed. Eight of eleven, as
yours. Both fits lie more than 800 m inside the border with the turn far from its limit: found, by the sheet's rule.

## Part 2. The claims

H1. The places.

- Confirmed: 8 m and 20 m; the spans 40 m and 16 m; sharpness 1.43 (mine 1.42) and 1.65.
- What the 8 m and 20 m are worth, in figures (boot234.out, attack234.out):
  - The size of his errors does not blur the place. Tables made of the model's heights at the fitted places plus his
    own leftovers shuffled within each ring were found again, ten for each station, within 3 m in the middle and 8
    and 12 m at the most.
  - It is the lie of his errors on the ground that moves it: 40 m at the southern station and 16 m at the northern
    when parts are left out.
  - The published places fit his tables as well as the fitted ones: the misfit is 72.8 feet at the published
    southern place against 72.4 at the best, and 55.8 against 55.3. His heights cannot tell the one place from the
    other.
  - So the result is: his plan and the page agree on where the stations stood to within what the fit can tell, some
    20 to 40 m. That is two sources vouching for each other, unless the page's places were themselves taken from his
    plan or from Maskelyne's figures; your record says you do not know how they were measured.
- Could the fit have been drawn to the published places? I find no way. They are not on the search's lattice (the
  nearest node of the first search is 26 m from the southern); the made-up worlds put places 150 to 600 m away and
  found them there; the nothing-there worlds ended a kilometre and more off.
- What H1 leaves out: the sheet's own note that these lines can hold by the hill's bulk alone, and that the test of
  his detail was A1 and A2. A2 failed at the southern station (0.956 where 0.97 was the mark). And the sharpness of
  1.43 is, by the sheet's own worlds, that of tables with errors of 100 feet in every height.

H2. The meridian and the scale.

- "True north to half a degree": the fit gives +0.3 and +0.4; with parts left out the turn runs from -0.0 to +1.1 at
  the southern station and -0.0 to +1.0 at the northern, and the sheet's own world turned the meridian by 1.3 to 1.9
  degrees for a tilt of the plan. "Within about a degree" is what the output carries.
- "His plan's scale is right to half a part in a hundred": 1,336 against 1,330.3 is 0.4 in 100, but each fitted
  place moves north or south by up to 32 m and 8 m with parts left out: two or three in a hundred of 1,330. The two
  figures agree; the fit cannot show half a part. And it is the scale between the two stations only: the far south
  of the plan does not lie on the ground (below).
- Not said: east and west the fitted northern station is 86 m east of the southern; the published places have it 59
  m east.

H3. His "within ten feet".

- Confirmed: 298 and 159 of 1,707; the middle 31.9; inner rings 23.5 and 25.3; outer 73.4 and 44.8; the two
  outermost rings of the southern station 317 and 437.
- How much is the model's or the fit's (attack234.out, A1; feet, middle change of a patch's mean):

| cause                                           | southern | northern |
|-------------------------------------------------|----------|----------|
| a coarser or a finer sampling of the patch      | 1.1, 0.3 | 1.2, 0.3 |
| the 90 m model in place of the 30 m             | 2.0      | 2.2      |
| the place 10 m east; 10 m north                 | 2.0; 5.7 | 2.1; 6.0 |
| the place 20 m east; 20 m north                 | 4.0; 11.4| 4.1; 12.0|
| the turn half a degree; one degree              | 4.5; 9.0 | 3.7; 7.4 |

- A made-up table TRUE to ten feet (the model plus an even error within ten feet, rounded to five), read at the very
  place, has 93 to 96 in 100 within ten feet; read 10 m east 84 to 85; 20 m east 71 to 72; 20 m north 40 to 42; 40 m
  east 51 to 52. His has 15 and 20 (21 in the inner rings of both). So no misplacement of the size in play turns
  "within ten feet" into what is seen: the 32 feet are his heights against the ground, some three times his figure,
  with at most a third of it the place's.
- What the bracket should say in place of "a floor of some 10 feet": sampling and smoothing 1 to 2 feet; the model's
  own error I cannot measure here; the place, if 10 to 20 m off northward, 6 to 12.
- What his words claim: the estimation of a pillar's altitude from the lines of his plan, "to within ten feet". That
  is his reading of his plan, not the plan's truth to the ground. The 17 in 100 test plan and reading together.

The outermost rings: his, or a fault of the fit? (outer234.out, vis234.out)

- His. In rings 16 to 20 of the southern station the two northern quarters agree with the model as the inner rings
  do in kind (ring 20 north-west, sectors 1 to 10: his -1,120 to -1,440, the model -1,233 to -1,572). The excess is
  in the two southern quarters: his less the model +343 feet in the mean over 118 patches.
- The geometry and the signs are right there: where the model has the high ridge (rings 19 and 20, sectors 8 and 9
  of the south-west) he has 780, 600, 960 and 800 where the model has 767, 632, 884 and 732. Were his altitudes
  depressions mistyped, those four would be out by 1,200 to 1,800.
- What is wrong is the ground due south and south-east and the sector next the west line: in ring 20 he has +550 to
  +950 in sectors 1 to 6 of the south-west and +450 to +100 in sectors 1 to 7 of the south-east, where the model has
  -223 to +84 and -146 to -472. His ground goes on rising southward ring by ring; the model's rises to rings 17 and
  18 and then falls. 32 of his 77 altitudes there stand where the model's ground is below the level.
- No stretch of the far plan about the station mends it (the best is 1.02), and the best shift lies on the edge of
  what I tried, so I name none.
- An after-look, crude: lines of sight over the model from three points of my choosing (the station, the summit, the
  cairn of the east ridge). Of the 118 far southern patches the middle of 72 can be seen from some point and of 46
  from none; the middle difference is 190 feet in the first and 481 in the second. In the far north 39 and 110; in
  rings 11 to 15 south 82 and 197; in the ten inner rings 20 and 26. So his heights are two to two and a half times
  further out where the ground is hidden from those three points, and the far south stands too high even where it is
  seen. I do not know where his surveyors stood.
- Not blank patches, not the level line: the blanks are left out of every difference, and the level is the fit's
  middle value, which these 118 patches do not move.

H4. Flattened, or too high.

- "Not flattened as a whole": confirmed (0.990 and 0.970; A3 failed).
- "On the whole they stand too high ... the far ground falls away further than his plan has it": the mean of +45 at
  the southern station is made by rings 16 to 20 alone. By your own table the ring means run from -27 to +19 in
  rings 1 to 14 and from +59 to +416 in rings 15 to 20; by mine his altitudes there are +328 in the mean and his
  depressions +144. It is the far south of one station, not a lean of the whole.

H5. His sum.

- Confirmed, figure for figure: 169.324 in his own patches against his 158.036; 15.101 in the blank ones; fine steps
  179.335 and 181.384.
- The 13 in 100 as a ledger (the four parts add to the whole, 23.348): his own patches +11.288; the blank patches
  +15.101; his rule against fine steps -5.090; beyond his rings +2.049.
- Is "his far ground stands too high" the cause of the 7 in 100? A third of it. Ring by ring (attack234.out, A2;
  your where.out has the same): rings 1 and 2 hold +8.21 of the 11.29, rings 3 to 10 -0.59, rings 11 to 20 +3.68,
  nearly all of that the southern station's far south. In ring 1 of the northern station his sum is 10.5 where the
  model's is 14.1.
- Is the near part the fit's? No: the model's sum in his patches moves by under 0.9 if the place is 20 m off any
  way, under 0.2 for half a degree of turn, under 0.35 for 4 m of level; rings 1 and 2 alone by under 0.6. So near
  the stations his ground is flatter than the model's: in ring 1 the model's sum is 15 in 100 over his at the
  southern station and 34 at the northern. Whose that is I cannot tell: it is where the model is weakest (17 patches
  of 240 in a quarter narrower than a cell) and where, by his own rule, a pillar weighs most.
- "Ground beyond his 20 rings adds 1.1 in 100": that is the figure at 50 km. Carried outward the total runs from
  180.5 to 183.6, that is +0.7 to +2.4 in 100, between 6 and 60 km (attack234.out, A3; your output has +2.4 at 10 km
  and +0.7 at 25). One station alone moves by up to 20 and is still moving at 60 km; only the sum of the two is
  steady.
- So the firm part of "short" is the ground he left blank: 15.1, 9.6 in 100 of his sum, 18.5 of it north of the
  northern station.

H6. The density.

- The constants are right (checked in report 80 and again here): 4.81 by his sum, 5.53 by the model to 50 km.
- Your ranges confirmed: rock of 2,600 and 2,800 gives 5.32 and 5.73; 11.1 and 12.2 seconds 5.77 and 5.25. Not in
  the draft: the sum itself is good to some 3 in 100 (the far part, the near rings), which is 5.36 to 5.69; the
  survey's last step by today's ellipsoid makes 11.54 seconds and 5.55.
- "5.53 against 5.51": nothing. Taken together those ranges run from 4.91 to 6.17. What can be said: today's ground
  with a round figure for the rock does not contradict today's density, and his sum makes the Earth lighter than
  today's ground does by 13 in 100 whatever the rock.

H7. Hutton's own figures and his critics.

- "Neither of his sums was the trouble his critics named": I have seen no critic's words in any file of the three
  studies; this needs a source or goes.
- "The short sum is": his 4.5 is 18.3 in 100 under 5.51. His rock at 2.5 against 2.7 is 7.4 in 100 of it and his sum
  12.9; together 19.3. Both, the sum the larger, and the sum's shortness itself in the parts of H5.
- The "5" of 1821 and Playfair's rocks I have not read in his text.

## Part 3. The sealed output: not read, or read otherwise

- The draft says eight of eleven held and does not name the three that failed: A1b (the middle is not over 50 feet),
  A2 (0.956 at the southern station) and A3 (0.990 there).
- "At the published place, no turn, the level alone fitted: misfit 72.8 feet" and 55.8: the output's own answer to
  what the 8 m and 20 m are worth. Not in the draft.
- The parts left out at the southern station: 34 to 40 m WEST with either northern quarter out, the turn then +0.9
  to +1.1. The place and the turn trade against each other there.
- The fitted level is 4 m under the model's ground at both stations. It passes the sheet's 10 m; the same sign and
  size at both is worth a line.
- The fine sums at 10 and 25 km (+2.4 and +0.7) and the single stations' swing: above.
- The first search's best was 76.5 and 57.0, and "more than 300 m away" 103.4 and 91.6: the hollow is one, and
  broad.

## Findings

1. [REQUIRED] H1: tell the 8 m and 20 m as the agreement of his plan with the published places within the fit's own
   span (40 m and 16 m), give the misfit at the published places beside the best (72.8 and 72.4; 55.8 and 55.3), and
   carry the sheet's note that the bulk of the hill can do this and that A2 failed at the southern station. Ran:
   score234.py, attack234.py, boot234.py.
2. [REQUIRED] H2: "within about a degree", not half; and strike "right to half a part in a hundred": the fit moves
   by two or three in a hundred of that distance. Read: real.out.
3. [REQUIRED] H3: put the measured figures in the bracket (1 to 2 feet for sampling and smoothing; 6 to 12 if the
   place is 10 to 20 m off northward) and say that his "ten feet" was of his reading of the plan. Ran: attack234.out
   A1.
4. [REQUIRED] H4: "the far south of the southern station stands some 330 feet too high where he has altitudes", not
   "on the whole". Ran: outer234.py; read: where.out.
5. [REQUIRED] H5: give the ledger (+11.3, +15.1, -5.1, +2.0), say that three quarters of the 11.3 lie in rings 1 and
   2 where the model is weakest and a third in the far south, and give the far part as +0.7 to +2.4. Ran:
   attack234.out A2, A3.
6. [REQUIRED] H6: say that 5.53 beside 5.51 is chance within 4.9 to 6.2; keep "13 in 100 lighter than today's
   ground, whatever the rock". Ran: attack234.out A4.
7. [REQUIRED] H7: source or strike the critics; "the sum and the rock both" (12.9 and 7.4 in 100). Ran:
   attack234.out A4.
8. [REQUIRED] Name the three failed lines and what each means. Read: real.out.
9. [SUGGESTED] The outermost rings: tell them with the four figures that agree at the ridge and the two arcs that do
   not; the sight-line look as an after-look with its three points named.
10. [SUGGESTED] Add that tables with errors of his size, shuffled, are found again within 3 m: the place's span
    comes from where his errors lie.
11. [SUGGESTED] Look for how the page's places were measured before the page says the two sources are independent.
12. [SUGGESTED] The level 4 m low at both stations; the 86 m against 59 east and west.
13. [SUGGESTED] Say that the sharpness of 1.43 is that of a table with errors of 100 feet, by the sheet's worlds.
14. [SUGGESTED] In the inner rings 21 in 100 are within ten feet at both stations: give it beside the 17.

## What I did not check

- The published places, the web page, who measured them.
- The model's own error on this hill; the 90 m tiles beyond their use in the far sums.
- Where his surveyors stood; whether the far south was within his survey.
- Hutton's texts of 1778 and 1821 for H7; any critic.
- Your where.py and the mended program by reading; the thirteen rehearsals.
- The typing of tables 3 and 4 again: I rely on reports 74 and 75.

## Commands and files

- With numpy, one thread, nice 15: score234.py (my count), outer234.py, boot234.py, attack234.py, vis234.py (each
  uses score234.py as a module).
- In out/: score234.out and .json, outer234.out, boot234.out, attack234.out, vis234.out, extra234.out.
- start234.sha (your files at my start), part1_234.sha (my count before yours was opened).

## Closing checks

- Your 28 files fingerprinted at my start (the sealed sheet and its seal, the program, the real output, the draft
  reading and what then lay under after/, the 30 m tile, the sixteen tables): all 28 unchanged at my close. The
  sealed list again at my close: 60 of 60 OK.
- Five files of yours appeared under after/ just after my start and were not opened by me: near.py and near.out
  (14:08), plot_map.py and two files under img/ (14:09).
- My own count and its outputs are unchanged since their fingerprint of 14:10:23.
- Every figure of this report above the commands was looked up by program (lookup234.py): of 234, 7 are not in the
  outputs as written: five roundings of output figures (11.3 twice, 0.35, 1,800, 6.2), the 1,330 that is 1,330.3
  without its tenth, and the number of a report.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 8, SUGGESTED 6. Finished 14:21 UTC, 15 December 2026.

FINISH 14 (REQUIRED 8, SUGGESTED 6)
