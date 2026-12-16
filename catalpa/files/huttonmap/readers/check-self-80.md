# check-self-80: a design read before the seal: Hutton's pillar heights held to today's elevation model

START 13:11 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The geometry is his: rings, sectors by sines in twelfths from the meridian, the four quarters, altitude less
> depression, the signs of his gathering and the radius to the middle of the ring all come out as his text has them,
> and the turn is clockwise as the output says. The grid places agree with a reckoning of my own to the centimetre,
> the fine sum is his integral (it equals a closed form to three decimals), the Earth's curve and the constants are
> right. Three things must be mended before the seal. The program reads the elevation tile half a cell off: by the
> tile's own tags every height stands 15.5 m further north and 12.8 m further west than the program takes it, and a
> made-up table read by the tags comes back 20 m to the south-east. The sum "by his rule in his own patches" runs
> over all 1,920 patches where his tables fill 1,707: at the published places the 213 blank ones hold 15.0 of the
> model's 185.6, nine and a half in a hundred of his whole sum. And the sheet says it has seen one rehearsal's sums;
> eight were run, and every one prints the real ground's sums at the published places, which settle the five lines
> marked "in part seen". Beside these: a fit that ends on the border of the square can look sharp, two lines have no
> margin where the made-up worlds show a coin or a lean, and the span from "parts left out" is not the range of the
> place.

## What I kept to

- The real comparison was not run, by you or by me. No height of Hutton's was set against the ground anywhere in my
  work. One reckoning uses WHICH of his patches are blank (the count), never a height: blank233.py, said again where
  it is used.
- I did not run your program in its count or rehearse modes, though you allowed it: both write into your out/
  folder. I imported its functions into programs of mine and wrote only under s233. Your out/ folder holds the same
  20 files as at my start.
- No network. One process at a time, one thread, nice 15.
- Read: the draft sheet (its fingerprint is the one recorded), prior-search.txt, hutton.py whole, run-rehearse.sh,
  count.out, rehearse-all.out and the eight saved sets of rehearsal figures; Hutton's machine text at the lines you
  name; the tags of the seven elevation tiles; his tables through your reader, for the count and the blanks only.
- My interest: I typed none of his tables but I checked their typing (reports 73 to 75), so a fault of the tables
  would be partly mine.

## Slips of my own

- One program stopped on a function my numpy no longer has; mended and run again. Its error file is empty.
- My made-up tables are simpler than yours (I spoil the signed height of a patch, not altitude and depression
  apart). For the fit that is the same thing; for the sums I used your own functions on the model alone.

## 1. The geometry

Checked by program (geo233.out) and against his text (the machine text, pp. 750 to 758).

- Rings and sectors: of the 960 patches of patch_points, none has a sample point outside its ring, its sector or its
  quarter, and the weights of every patch add to one (20,576 points). The sector angles are his: 4 47, 9 36, 14 29,
  19 28, 24 37, 30 0, 35 41, 41 49, 48 35, then 56 27 and 66 27 where he prints 56 26 and 66 26 (his rounding), and
  the right angle. "The number of the vertical column or distance of the space or sector from the meridian" is
  column j from the meridian, as coded. The middle radius of ring 1 is 333.33 feet, as he prints.
- A patch cut by the level: his words ("the mean altitude or depression in each part was diminished in the
  proportion of the whole space to the part") make each entry the part's sum over the whole patch. On a made-up
  ground cut by the level in ring 3, altitude less depression equals the mean height of the whole patch to rounding
  in all 48 cut patches. his_signed is right.
- The signs of his gathering: on a ground rising northward the program gives +150.12 for the southern station and
  -150.12 for the northern. His text: for the south station northern elevations affirmative, southern negative, the
  contrary for depressions; the contrary for the northern station. his_sum agrees, and on his tables it gives the
  158.036 of my own replay of report 75.
- The turn: with a ground rising eastward and his meridian turned +90 degrees, his northern quarters stand on the
  rising ground. Positive is clockwise, his north east of true north, as the output says. fine_sum takes the pull
  along his turned meridian, not the true one: see finding 7.

Nothing wrong found in patch_points, patch_means, his_signed or his_sum.

## 2. The places

- osgb_to_wgs against my own (an inverse made by Newton's rule on my own forward series, then the seven-parameter
  shift): the two published places and the cairn of the east ridge agree to 0.00 m. My inverse gives back the
  Ordnance Survey's worked example to the last printed figure (from my memory of it).
- The flat sheet: 61,314.4 m to a degree of longitude and 111,353.9 to a degree of latitude at the origin, right for
  today's ellipsoid; true north is up because the model is in latitude and longitude. The published northern place
  lies 1,332.7 m north and 59.4 m east of the southern, as the sheet says. The sheet stretches east-west distances
  by 0.1 in 100 at the edge of his rings and by about 1.2 in 100 at 50 km north or south: nothing for the fit,
  little for the far sums.
- Grid north against true north at the hill: the convergence is 1.745 degrees; grid north points 1.74 degrees west
  of true north. Had the sheet grid north up, his meridian would come out 1.74 degrees more clockwise than it is,
  and the published northern place 100 m east of the southern in place of 59. P4's mark is 2 degrees, so this
  matters, and the program has it right.

## 3. The model

- How the tile lies, by its own tags (tags233.out): 2,400 columns by 3,600 rows; the first row is the northernmost
  and the first column the westernmost, as the program takes them. The tiepoint is (0, 0) at longitude -5.0,
  latitude 57.0, and the raster-type key says "a pixel is a point": the CENTRE of cell (row i, column j) stands at
  latitude 57 - i/3600 and longitude -5 + j/2400.
- _bil takes the centre at row i + 0.5 and column j + 0.5. So it reads every height 15.5 m too far south and 12.8 m
  too far east. Tried: tables read off the tile as its tags place it, with no error, come back from your fit 14 m
  east and 16 m south of where they were put (southern station) and 12 m east and 16 m south (northern). Your
  rehearsals cannot see it, since they read and fit by the same reading.
- The 90 m tiles carry the same tags (800 by 1,200, first centre on the whole degree), so there the reading is 46 m
  and 38 m off; that touches the far sums only.
- The hand-over: his rings stay inside the 30 m tile wherever the fit may go in the square (the tile's east edge is
  6.1 km east of the origin). The three 90 m tiles that 50 km needs are there (N56 W004, N57 W005, N57 W004). No
  blending at the seam; none is needed.
- A surface model smoothed over 30 m: the highest cell on the hill is 1,075.3 m where the maps have 1,083 (from my
  memory), so the very crest is some 8 m low. Of the 240 patches of a quarter, 17 are narrower across the bearing
  than one cell (all in rings 1 and 2; the narrowest 8.5 m) and 33 narrower than two. Heights so near an station are
  small, and the fit does not hang on them.

## 4. The fit

Made-up tables of my own, fitted by your own fit (worlds233.out). "Found" is the distance from where the table was
put.

| world                                       | found (m) | turn (put)   | sharpness | level less ground |
|---------------------------------------------|-----------|--------------|-----------|-------------------|
| plain, 40 ft, southern                      |        10 | +0.9 (+0.8)  |      2.70 |                 0 |
| plain, 40 ft, northern                      |         8 | -1.1 (-1.0)  |      2.18 |                 0 |
| 150 ft in every height                      |        10 | +1.0 (+0.8)  |      1.17 |                -1 |
| his meridian turned 3.5 degrees             |         4 | +3.5 (+3.5)  |      1.65 |                 0 |
| turned 6 degrees (beyond the search)        |         3 | +4.5 (+6.0)  |      1.20 |                -1 |
| the place 1,440 m east of the centre        |         2 | +0.5 (+0.5)  |      2.74 |                 0 |
| the place 1,750 m east (outside the square) |       138 | +0.3 (+0.5)  |      1.72 |               -31 |
| the plan shrunk by 4 in 100                 |        20 | +0.5 (+0.8)  |      1.63 |                +5 |
| northern half of the plan 80 m east         |        46 | +1.3 (+0.8)  |      2.38 |                +4 |
| northern half of the plan 80 m north        |        61 | +0.9 (+0.8)  |      2.12 |               -27 |
| every height times 0.8, northern            |       103 | -1.5 (-1.0)  |      1.09 |                +5 |
| every height times 0.8, southern            |        29 | +0.6 (+0.8)  |      1.15 |                -2 |
| the plan tilted, 50 ft too high a km north  |        38 | -0.9 (+0.8)  |      1.33 |                +5 |

- A second hollow: in the plain world the first search's surface has 5 hollows; the next lowest is 6.8 times the
  best, and the least misfit on the border of the square is 5.2 times the best. No.
- The turn's range: a turn beyond the search ends at +4.5, the limit, with the place still right. Nothing in the
  program says that the limit was reached.
- A place outside the square: found 138 m off, on the border, with a sharpness of 1.72, which passes F1's mark. Your
  two scrambled worlds and my three of other ground also end on or near the border (1,200 to 1,610 m from the
  centre), four of those seven fits with the turn at its limit. The program does not say when a fit ends on a
  border.
- The level by the middle difference and the cap of 300 feet: I found no way for them to mislead. The cap binds only
  far from the place.
- The place and the turn trade against each other: in three plain worlds at one place the fit sat 8 to 10 m west
  with the turn a tenth of a degree too large. The second stage steps the turn by half degrees on coarse samples,
  and the last stage reaches only 12 m.
- "Parts left out": in your rehearsals the place "holds within" 6 to 20 m. The faults of a plan tried here and in
  your worlds 5 and 6 move it by 18 to 103 m, and those spans do not see them, because a fault of the whole plan is
  in every part. It is a span, not a range for the place.
- A reading the program prints and the sheet does not use: the fitted level less the model's ground at the fitted
  place. It is 0 or -1 m in the plain worlds and -27 to -31 m in two faulty ones.
- The sharpness is taken from the first search, which has no turn. So it falls with the turn (2.70, 1.65, 1.20 at
  one place for +0.8, 3.5 and 6 degrees), and F1 could fail for a turned meridian with the place found to 4 m.

## 5. The sums

- fine_sum is his integral. His theorem: the pull of a pillar along the meridian is the ring's breadth times the
  difference of the sines of the bearings times the sine of its elevation; with ever smaller pillars that is the
  integral over distance and bearing of the cosine of the bearing times the sine of elevation. On a made-up ground
  rising northward one in five, my closed form over the bearing gives 148.589 and the program 148.589. His rule on
  his patches gives 150.123 there: one in a hundred more, the rule's own lean on such ground.
- The depth of the datum drops out: raising the whole ground and the level by 150 m leaves the sum at 148.589. The
  Earth's curve: a ground level everywhere gives 0.000000 out to 50 km, as it should, the drop being the same at
  every bearing.
- The constants: a sum of 168.192 gives 10.784 seconds by the program and by my own arithmetic; the Earth's density
  5,123.7 by both. Units right (the breadth in metres, G, g of the place, the mean radius).
- What stopping at his 20 rings loses: ground far off pulls both plumb lines nearly alike, and the sum of the two
  contrary attractions keeps only how that pull changes over the 1.33 km between them. At the published places the
  model gives 180.372 within his rings and 182.362 out to 50 km: 1.1 in 100. But it varies with the place: +0.3,
  +3.4, +0.3, +1.0, +1.3 and +2.7 at the six pairs of made-up places of your rehearsals. What it does not lose or
  gain: anything that is not shape (what the rocks weigh, what lies under them).
- NOT LIKE WITH LIKE: sines_from_ground sums over all 960 patches of each station. His tables are blank in 213 (the
  count). At the published places, from the model alone and using only which patches are blank (blank233.out): the
  southern station 73.746 over all, 77.282 over the 917 he filled; the northern 111.864 over all, 93.312 over the
  790 he filled. Both: 185.610 and 170.594. The blank patches hold 15.016, which is 9.5 in 100 of his 158.036. So
  against his sum the model at the published places is +17.4 in 100 over all patches and +7.9 over the patches he
  filled.
- The sums "at the fitted places" take the fitted turn and the fitted level. The plumb line is drawn along the true
  meridian. For "his rule in his own patches" his meridian is the right one; for the density it is not.

## 6. The lines

What your eight rehearsals already tell (reh233.out, from your saved figures):

- At the PUBLISHED places, printed by every rehearsal: his rule on the model 185.610 (+17.4 in 100 against his
  158.036); fine steps in his rings 180.372 (-2.8 against the rule); out to 50 km 182.362 (+1.1); for rock of 2,700
  and 11.6 seconds the Earth's density 5.56.
- At the six pairs of made-up places near them: the rule 166.1 to 186.5; fine against the rule -2.8 to -3.9; 50 km
  against his rings +0.3 to +3.4; the density 5.00 to 5.51.
- So S1, S1b, S2 and S3 are SEEN at the published places, and D1 too: 5.56 where the line asks 4.8 to 5.6. The
  draft's "in part seen" names one rehearsal and four figures of another place.
- F1, A1b and A2 are calibrated by the rehearsals as one thing, the size of his errors: an error of 40 feet gives a
  sharpness of 2.0 to 2.7, a correlation of 0.997 and a middle difference of 27; 100 feet gives 1.42, 0.985 to 0.988
  and 65; my 150 feet gives 1.17. They are one forecast, not three.
- A3 has no margin. In your plain worlds his rise comes out 0.994 to 1.004: "below 1" is a coin at each station with
  nothing there, and a rise of 0.997 at both would hold the line.
- A4 has a lean. With the same error in every ring, your plain worlds give a larger middle difference in rings 11 to
  20 at 5 of 6 stations (26 and 29, 24 and 29, 28 and 29, 28 and 28, 61 and 73, 61 and 64), and "at both" in 2 of 3
  worlds.
- P3 tests the scale of his plan against the ground, not an independent distance: Maskelyne's 4,364.4 feet come from
  the same survey as the plan.
- Lines that hang together and are not so named: F1, A1b, A2 (above); P1 and P2 with A3 (flattened heights moved the
  northern place by 54 m in your world 6 and by 103 m in mine); P4 with a tilt of the plan (1.7 degrees of turn from
  50 feet in a km).
- Priced fairly otherwise: P1 and P2 at 0.55 are, if anything, generous, the faults above moving the place by 20 to
  100 m and the published places being of unknown making. P3, P4, A1 I would leave.
- Reading rules that are missing: a fit that ends on a border or a limit; which sums stand if it does; a margin for
  A3 and A4; which meridian for D1; that the "parts left out" span is not the place's range.
- Foregone: none of the open lines. The five seen ones are no longer forecasts.

## 7. Nothing there

- The sharpness line: fair. Your two scrambled worlds give 1.01 at all four fits. Tables of other ground, which keep
  the lie of real land (read 6 km west, 7 km north and 9 km south of the hill), give 1.01 at all three of mine.
  Coherent wrong ground is no sharper than scrambled.
- "Within 100 m of the published place": fair. The seven nothing-there fits end 1.3 to 2.3 km from the published
  places.
- The world I would run before the seal: the big shape only. A table read at a true place off the model smoothed
  over 400 m (nothing of the hill's detail, all of its bulk) is found 152 and 174 m from its place with a sharpness
  of 1.10 and 1.14; smoothed over 800 m, 201 m and 1.01. So P1b's 250 m can be had from the bulk of the hill alone;
  P1's 100 m and F1's 1.3 cannot, in these three trials. The sheet should say what each mark is worth by such a
  world.
- Others worth a rehearsal each, since each showed something: a place outside the square; the tile read by its tags
  (after the mend it should come back to a few metres); the two halves of the plan shifted; a tilt.

## Findings

1. [REQUIRED] Mend the reading of the tiles: the centre of cell (i, j) is at 57 - i/3600 and -5 + j/2400 (and
   likewise at 90 m). As it is, every fitted place comes out some 20 m south-east. Ran: tags233.py, worlds233.out
   W4.
2. [REQUIRED] Sum "his rule on the model in his own patches" over the patches his tables fill, and give the blank
   patches' part beside it (15.0 at the published places). S1 and S1b as coded set 1,920 patches against 1,707. Ran:
   blank233.py.
3. [REQUIRED] "What I have seen" must name all eight rehearsals and the sums at the published places that each
   prints (185.610, 180.372, 182.362, 5.56). S1, S1b, S2, S3 and D1 are seen there; move them out of the forecasts
   or price them as seen. Read: rehearse-all.out; ran: reh233.py.
4. [REQUIRED] Fix now what is done with a fit that ends within 100 m of the border of the square or with the turn at
   4 degrees or beyond: I would call it "not found", judge no line of that station by it, and say which sums then
   stand. Have the program say so. Ran: worlds233.out W2, W5.
5. [REQUIRED] Give A3 and A4 a margin, or read them against the plain worlds (rise 0.994 to 1.004; outer rings
   larger at 5 of 6). Ran: reh233.py.
6. [REQUIRED] Say on the sheet that "the place holds within" is a span of the fit and not the range of the place,
   and put beside it what faults of a plan do (18 to 103 m). Ran: worlds233.out W3; read: rehearse-all.out.
7. [REQUIRED] Fix which meridian and which level the sums for D1 take (I would take the true meridian and say so),
   and keep his turned meridian for the sum in his own patches. Read: hutton.py.
8. [REQUIRED] Take the sharpness with the fitted turn, or say on the sheet that F1 falls with the turn and with
   errors over some 120 feet even where the place is right. Ran: worlds233.out W1, W2.
9. [SUGGESTED] Name the families: F1, A1b and A2; P1 and P2 with A3; P4 with a tilt.
10. [SUGGESTED] Add the reading "fitted level less the model's ground at the fitted place" (nought in true worlds;
    tens of metres in two faulty ones).
11. [SUGGESTED] Run "the big shape only" and "other ground" before the seal and say what P1b, P1 and F1 are worth by
    them.
12. [SUGGESTED] Say that P3 tests the plan's scale.
13. [SUGGESTED] Let the last stage reach 20 m or more, or step the turn finer in the second: the place sat 8 to 10 m
    off with a tenth of a degree of turn.
14. [SUGGESTED] Say on the sheet that S3 moved from +0.3 to +3.4 over six places.
15. [SUGGESTED] Write the convergence (1.74 degrees) on the sheet beside P4.
16. [SUGGESTED] In "what this cannot show": the crest some 8 m low in the model; water counted as ground at its
    surface; 17 patches of 240 in a quarter narrower than a cell.
17. [SUGGESTED] Rehearse a place outside the square, the tile read by its tags, the halves shifted and a tilt, so
    that the edge rule and the mend are tried by your own program.

## Where I find nothing

- patch_points, patch_means, means_from, his_signed, his_sum.
- osgb_to_wgs, the flat sheet, true north.
- fine_sum's integral, its steps, the Earth's curve, the datum; seconds_for and earth_density.
- The level by the middle difference; the cap; a second hollow.
- The scrambled world as a nothing-there world for F1 and for the 100 m.

## What I did not check

- The real comparison, in any form.
- Whether the published places are where the stations stood; the web page itself.
- The maps' height of the summit and the Ordnance Survey's worked example (both from memory).
- Your rehearsals by running them; the made-up tables' own code beyond reading it.
- The 90 m tiles' heights; the far sums beyond what your rehearsals print.
- Smallwood's paper and the abstract your search names.
- How sure the model's heights are on this hill beyond its nominal figures.

## Commands and files

- With numpy, one thread, nice 15: tags233.py, geo233.py, worlds233.py, blank233.py (each imports your hutton.py for
  its functions and writes only under s233). Pure python: reh233.py (your saved rehearsal figures).
- In out/: tags233.out, geo233.out, worlds233.out, blank233.out, reh233.out.

## Closing checks

- Your 24 files fingerprinted at my start (the draft sheet, the prior search, the program and its rehearsal script,
  count.out, rehearse-all.out, the 30 m tile, the saved web page, the sixteen tables): all 24 unchanged at my close.
  Your out/ folder holds the 20 files it held at my start; no file of the study's folder or of the tables' folder
  appeared or changed during my read.
- The real comparison was not run: the study's folder has no SEALED-AT and no real output, and no program of mine
  sets a height of his against the ground.
- Every figure of this report above the commands was looked up by program (lookup233.py): of 202, 6 are not in the
  outputs as written: two that the outputs print with a comma, a rounding (1,610 for 1,612; 6.8 for 6.79), the 1,707
  that is 1,920 less 213, and a page number.
- After the first run I put "station" for another word in the labels of my programs and ran them all again; the
  figures came out the same.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 8, SUGGESTED 9. Finished 13:28 UTC, 15 December 2026.

FINISH 17 (REQUIRED 8, SUGGESTED 9)
