# check-self-84: a design read before the seal: al-Biruni's mountain at Nandana held to an elevation model

START 15:57 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The reckoning of the angle is right. On made-up ground of my own (a level shoulder near the eye, a sharp ridge 12
> km off, a hill peeping over the plain at 98 km, a low hill, a valley across the horizon's own distance) your
> program and a program of mine that shares nothing with it but the ground agree to 0.006 minute on every far
> horizon when they look at the same places (the ridge apart, which yours steps over), and both give the closed form
> to 0.001. The tiles are read as their own tags lay them. What is not yet fit for the seal is in the rules that
> pick and in what the lines are said to be. The summit rule takes a knob higher up the spur for the mountain and
> nothing guards it; it takes the fort's own shoulder when the mountain stands just outside the kilometre and then
> says there is no mountain; a table-topped summit hides its own plain; the foot is whichever window is chosen (25 m
> apart on a made-up fan); a step of 60 m passes over a sharp crest; and the model is a surface model, whose trees
> and roofs lifted a made-up horizon by 0.4 minute and its "ground" by 9 m. Of the nine lines, N4 to N7 are nested
> windows on one height that you have been told, and N9 is N1 again. And the product in "his arithmetic made again"
> is the print's, which has dropped a place: the multiplication gives 39,121;18,27,23,42.

## What I kept to

- The hard rule. I read no height of the real ground within 60 km of the place and print none from N32E073 or
  N32E072: those two tiles were opened for their tags only. Your Tiles class was made by me only with made-up
  heights put into its arrays, and once with three far tiles alone (N31E073, N31E074, N32E074; the nearest cells
  80.7, 107.9 and 71.5 km from the place) to try the reader on real cells; of those I print differences, counts and
  the spread of N31E074, no place's height.
- Your program was not run in any mode. I imported it as a module (no cache file written) and called its functions
  from programs of mine; study() printed into a text of mine. Nothing is written outside my folder and this report.
  One process, one thread, nice 15, no network.
- Three things below are from general knowledge and not from the model or your files, and are marked so where they
  stand: the fall of the Punjab plain, the rock hills that stand in it to the south-south-west, and a customary
  length of the cubit.
- From Baloch's paper and the translation I quote short phrases only.
- My interest: none in the answer; I have not seen it either.

## 1. The geometry

- Read: the places on the ellipsoid, the angle of each place above the level of the eye (the ellipsoid's normal at
  the eye), refraction added as k d / 2R with R the radius of curvature along the bearing. Right as written.
- Made again by me (mine237.py): places along the geodesic by Vincenty's formulas every 10 m, each place's east,
  north and up from the eye, the same refraction rule; and beside it the same refraction another way (nothing added
  to the angles, the globe's radius made larger by 1/(1-k)).
- A level globe with a cone: closed form, yours and mine agree to 0.001 minute on five bearings and three
  refractions (e.g. due south, k = 0.13: 33.346, 33.346, 33.346; the radius along the bearing 6354.1 km south,
  6384.4 east).
- My made-up ground (W1), yours against mine at YOUR places: where both see a horizon over 30 km off (137 bearings)
  the largest difference is 0.005 minute with k = 0.13 and 0.006 with k = 0; the shoulder 0.000; the valley 0.001;
  the low hill 0.001; the peeping hill 0.005. Due south, the larger-radius reckoning gives 36.683 and 34.046 where
  yours has 36.685 and 34.046.
- Yours against mine at the geodesic's places: the middle difference is 0.0010 minute over 721 bearings. The few
  large ones are three things, of which one is yours and matters (the step, below), one is yours and does not (the
  bearing), and one is mine (the walls of my made-up shoulder at its two edge bearings).
- The bearing. Your places are laid on a sphere of the mean radius, so a ray called 150 or 210 lies 0.119 degree off
  that bearing on the ellipsoid, one called 225 lies 0.137 off (240 m sideways at 100 km), and due south the places
  are 245 m short at 100 km. The angle is still right, being reckoned from the place itself; the distances printed
  are true. No line is touched: the sixty degrees are widened by 0.119 degree at each end. Finding 14.
- The step. No: 60 m beyond 5 km is fine on open ground (above: 0.001) and not fine for a crest. My ridge 12 km off
  stands 0.94 minute over the plain's horizon. On the ground as a function yours calls the horizon far in 40 of its
  41 bearings, mine in 1; your dip there is 0.93 minute too large. Through your tiles (the crest blunted by the
  cells) yours calls it far in 41 of 41, mine in 31, and in those 10 bearings your dip is 0.39 minute too large in
  the middle, 0.67 at most. Near the eye the 30 m step costs something too: through the tiles the shoulder's lip is
  seen 0.7 minute lower by you than by a step of 10 m (0.7257, the middle of 65 bearings). The sheet says a third
  thing ("by 1 in 100 of the distance beyond 3 km"); the program steps 30 m to 5 km and 60 m beyond. Finding 5.
- The geoid's slope, by reasoning (arith237.py, A15; made-up rock, nothing of the place). If the geoid sloped evenly
  against the ellipsoid from the eye to the horizon, the tilt of the level at the eye and the lowering of the far
  ground would cancel exactly. What is left out is the slope at the eye less the mean slope along the ray, and that
  is the pull of the range the eye stands on. For a tableland 300 m thick reaching 120 km north it is 8.3 seconds of
  arc; with a range 300 m higher and 15 km broad on its edge 13.4; for a range alone 10.9; with the eye 3 km in from
  the edge 4.1. So: 0.07 to 0.22 minute, the true dip the smaller, and less where the rock floats on a lighter root.
  Safe for windows four minutes wide; it is 0.9 in 100 of the radius at 0.15 minute, and should be said with its
  sign. Finding 10.
- Taking heights above the geoid for heights above the ellipsoid shifts everything together and changes nothing that
  can be seen.

## 2. The tile reader

- The tags, read by me for all six tiles (tags237.py): 3600 by 3600 cells, tie point (0, 0) at the tile's west
  longitude and its north latitude, raster type 2 (pixel is point), scale 1/3600 each way, 32-bit floats. So the
  middle of cell (i, j) lies at latitude north - i/3600 and longitude west + j/3600, the last row one cell above the
  whole degree. Tiles.height lays the cells so. Your three assertions say the same.
- On made-up cells (2,000 middles) and on the real far tile N31E074 (5,000 middles) the reader returns the cell
  itself, and half way between four cells their mean, to the last figure (largest difference 0.000000 m).
- The real far seams are whole: the root mean square step across the seam of latitude 32 is 0.652 m where the rows
  either side step 0.581 and 0.578 and two rows apart 0.828; across the seam of longitude 74 it is 0.603 against
  0.605 and 0.626. So the tiles abut by one cell with no row doubled or lost, as the tags say. N31E074 decodes to
  sensible ground (181 to 262 m).
- The edge. In the last cell before a whole degree (31 m south of a tile's last row, east of its last column) the
  reader holds the last row and does not run a line to the next tile's first row: on the far real seam that differs
  by 0.326 m in the root mean square and 4.30 m at most. Every southern ray crosses latitude 32 once, 80.7 km out or
  further, over a strip half a step wide: harmless. A place at a whole degree of latitude exactly is read from the
  tile above (one cell north), or is not-a-number if that tile is not loaded, where the comment says the opposite; a
  computed place does not fall there. Finding 15.
- The summit finder's window (3.3 km about the point, tops within 3 km, each higher than all within 150 m) is laid
  rightly. One fault: "higher than all" is strict, so two equal cells at a top make no summit. On your own first
  world with the top cell's neighbour made equal: no summit, N1 fails, nothing judged. Finding 2.
- foot(): the square holds the whole sector for all three windows; the slope is taken over six cells each way. It
  has no least share of level cells (section 3).

## 3. The rules that pick

- THE SUMMIT. His words fit any top west of the fort; Baloch's fit one thing: "one high peak of the tail end of the
  spur", "close by on the right" as one looks south through the pass, with a "wall-like face", parted from the ridge
  by "a narrow deep gorge". The rule (highest top between 300 m and 1.0 km, bearing 225 to 315) knows nothing of the
  tail or of the gorge.
- A made-up spur (rules237.py): the fort's ridge, a gorge, a peak 453 m west standing 47 m clear, and behind it the
  spur climbing north-west with a step in it, a knob 937 m from the fort that stands only 9 m clear. Your rule takes
  the knob (551.9 m) and not the peak (541.3 m). N1 and N2 hold either way; with the knob N3 fails (the plain is
  seen in 34.6 of the 60 degrees) and N7 fails (341.9 m above the foot); on the same ground without the step the
  peak is taken and all nine hold. Nothing on the sheet would tell the two apart. Finding 1.
- A made-up long ridge: the fort's ridge 770 m long with a shoulder 387 m from the point on bearing 305, the
  mountain 1,161 m off on bearing 263. THE SUMMIT is the fort's own shoulder (448.9 m), N1 fails and nothing is
  judged; the mountain (539.4 m) is printed beside, "within 1.5 km". The sheet would then say "no such mountain" of
  a mountain that is there. Baloch has the fort's ridge long ("two high shoulders ... extending south-east and
  north-west") and the Ghaznavid quarter running north-west "to the tail end of the ridge", so this is the ground to
  expect. Finding 2.
- If the peak is within 300 m of the encyclopedia's point the check on the fort's point fails (ground over 500 m)
  and nothing is judged: a guard, and the right one; my made-up case of it behaved so.
- A table top. The mountain level for 300 m with its highest cell on the north rim: no plain bearing, N3, N4, N5, N8
  and N9 fail, for a reason a man mends by walking to the south rim. In W1 the same thing by a shoulder 1.5 m under
  the top and 425 m long: the dip there 25.52 where the plain's is 34.02. A rule is needed for it before the run.
  Finding 3.
- The plain-horizon rule. A hill called a plain: yes. My low hill (top 250 m, 80 km off) is called plain in all its
  17 bearings and the dip there is 31.71 to 33.80 against 34.03. A plain called a hill: only if the ground at the
  horizon is over 260 m or something nearer than 30 km stands in the way; the peeping hill of 500 m was rightly
  called no plain. The middle over the bearings carries a few such bearings; the guard against many is N8, which is
  itself not clean (section 4). By general knowledge, not from the model: bare rock hills stand in that plain to the
  south-south-west some 100 km off; one there shows over the horizon if it is more than 53 to 83 m high (A13).
  Expect a few degrees of them near 210.
- The foot. On a made-up fan (the ground at the range's foot falling 0.6 in 100 for 6 km) the three windows give
  242.9, 227.6 and 217.8 m, the mountain 302.4, 317.8 and 327.6 m above them, and N7 fails, holds, holds. A river
  bed 6 m deep across the sector moves the foot by 0.9 m: no matter. Where the plain starts further off (9 km of
  broken ground at 300 to 360 m) the foot is taken from 3,404 level cells of 53,848, the valley floors, and N6, N7
  and N8 fail for that. Finding 4.
- What "the foot" is, by his own text. On the page before, he measures a mountain's perpendicular with a square
  board of one cubit set on "the plane of the horizon" at one place. In the second account, as Baloch renders it,
  the height was taken "from two positions" and averaged; and Baloch reads it as the "(peak to bottom)" height of
  the wall-like face. None says where the board stood. So "the plain 3 to 8 km south" is the sheet's choice, and the
  sheet should say so. Finding 4.

## 4. The lines

| line | what it turns on | seen? |
|---|---|---|
| N1 | the pick, and 547 against 457 | half seen: both heights told (90 m apart) |
| N2 | 547 | half seen |
| N3 | open plain in 40 of 60 degrees; distance | the first unseen; the distance follows from the height |
| N4 | the height above the plain, k = 0 | half seen: 336 m gives 35.44 |
| N5 | the same, k = 0.13 | half seen: 336 m gives 33.05 |
| N6 | the height above the foot | half seen: 547 less 211, and 265 |
| N7 | the same, narrower | half seen |
| N8 | the plain's fall, and the bumps | unseen |
| N9 | the top over the fort's top | half seen: it is N1 |

- Forecasts on unseen ground are three: where the top is (the pick), whether the south is open plain (N3's first
  half), and how the plain lies (N8 and the foot). The sheet says N3, N4, N5 and N8 "rest on nothing I have seen".
  N4 and N5 rest on the height: on a level globe a top 336 m above the plain gives 35.44 and 33.05 minutes, both
  inside (A10). Finding 7.
- Nested. Turned into the top's height above a level plain the windows are N4 291 to 387 m, N5 315 to 399 m, N6 300
  to 360 m, N7 308.2 to 340.7 m; with the plain falling 0.2 m a km N4 is 279 to 373 and N5 301 to 384 (A8, A11). If
  N7 holds, N6 and N4 hold, and N5 too unless the top is under 315 m over a level plain. They are one forecast in
  four grades and should be counted and priced as one. Finding 7.
- N9 is N1. With k = 0.13 the dip is 1.7990 minute times the root of the height; from the fort's top (246 m over the
  plain) three minutes more needs the top 55 m above the fort's. N1 asks 50. N9 can fail apart from N1 only when the
  summit's view is shut, and then N3 fails with it (the table top). In your ridge world N9 "held" (21.27 against
  10.87) with both horizons the ridge: not what the line means. Finding 7.
- N3's second half cannot fail apart from the height: 300 to 360 m put the level horizon at 66 to 73 km. And on
  rough ground the distance wanders (61.4 to 78.7 km in my rough world) with no meaning. Finding 12.
- N8. Two things. The "ground at the horizon" is the top of whatever bump makes the horizon, the foot is a middle of
  level cells: unlike with unlike (9 m in my rough world). And by general knowledge, not from the model: that plain
  falls to the south-west by something like 0.2 m in a kilometre, which over 66 km is 13 m (0.69 minute of dip),
  with the fan under the range on top of it. So the line sits on its own edge, and the bumps push it the other way.
  Finding 6; and I would price it under a half. Finding 13.
- Unable to hold: none that I can see. Unable to fail: N9 given N1; N3's distance given N6.
- N7's yardstick. A dip to the south measures the radius of curvature along the meridian, 6,354 km; held to that the
  window is 307.4 to 339.8 m, 0.9 m from the sheet's. So it does not matter which, but the sheet should say what N7
  is: a line about the cubit (the mountain within 5 in 100 of 324.47 m), not a trial of his method. The trial of the
  method is the line your program prints beside ("what his method gives with the model's own figures"), which leaves
  the eye's 1.6 m out of the height (6326 where the level globe has 6354) and which through air of coefficient k
  returns the radius over (1 - k): 7303 km at 0.13. Finding 11.
- The 321 1/2 m is not a height of the mountain: it is his 652;3,18 cubits at a cubit of 0.4931 m (by general
  knowledge, from memory: a customary length given for the cubit of al-Ma'mun's surveyors is very near that). So N6
  has two told heights, 336 and 265, and they disagree by 71 m. Finding 16.

## 5. His arithmetic and the quotation

- The product. 652;3,18 times 59;59,49 is 39,121;18,27,23,42 exactly. The print (leaf 102, read by me) and the sheet
  have 39,121;18,27,42: a place has dropped out. His quotient belongs to the exact product: divided by 0;0,11 the
  exact product gives 12,803,337;2,9 and the printed one 12,803,337;3,49. So the slip is the print's or a copyist's,
  not his; and the sheet's "made again by me" gives the print's figure. Finding 8.
- The rest holds to the last place: twice 22/7 of 12,803,337;2,9 is 80,478,118;30,39; over 360, 223,550;19,45; over
  4,000, 55;53,15.
- "The defect of the cosine of 34 minutes is 0;0,10,34": yes (the cosine 59;59,49,26). "4 in 100 smaller than exact
  trigonometry": 3.96.
- The quotation against the leaf: word for word, with "0;34 degrees" for the print's degree sign and one sentence
  left out at the dots. His last words are "not far from Habash's version"; the sheet has "the figure of the caliph
  al-Ma'mun's surveyors", which is what Habash's version is a version of (56 miles, by Baloch), but they are not his
  words. Finding 17.
- In Baloch (opened by you, not on the sheet): the second account has the dip "a little less than 1/3 and 1/4
  degree", taken as 34 minutes; the height from two positions, averaged; another radius, 12,851,369;50,42 cubits.
  Finding 17.

## 6. What the sheet says it cannot show

- The air. For a horizon the dip hangs on the air at two places only, the eye and the grazing ground: its square is
  twice (the height over the radius, less the difference of refractivity between them). That is firmer than a
  coefficient for a ray that is said to graze "where refraction is least like the standard". With made-up but
  ordinary states of the air (A14): the standard fall gives k = 0.148; well stirred air 0.128; the ground air 5 K
  hotter than that 0.050, 10 K hotter -0.026; the same temperature at both 0.201; a clear dawn with the ground air 5
  K colder than the eye's 0.293, 10 K colder 0.376. From 336 m that is a dip from 35.90 down to 28.00 minutes.
- So "0.07 to 0.20" is a fair range for the middle of an ordinary day and should be called that. I would want said:
  that k = 0 is not "none" but about what a hot afternoon gives; that a cold clear morning gives 0.3 and more, which
  the sheet does not print (29.79 minutes at 0.293); and that his 34 can therefore be had from any top between 300
  and 400 m by some air (k = -0.03 at 300 m, 0.23 at 400 m). Finding 9.
- Missing, that a reader would take the lines to show: that the model is of the SURFACE (tree tops, roofs, banks),
  and what the highest-angle rule does with that; that the summit is the rule's pick and the foot the sheet's
  choice; which way he looked (his "south" in the first account; in Baloch's rendering of the second the dip is
  taken from "the East-West line", with a note that the direction is otherwise); where the board stood; the geoid's
  slope. Finding 18.

## 7. The worlds

- They do what the sheet says of them: I read all seven outputs against it (1.38 minute more due south in the tilted
  world, 1.32 in the middle; 24.9 m; the tile worlds the same but for the fort's point and the tiles' ends).
- Passing for the wrong reason: N9 in the ridge world (above). N3's distance in the high world holds at 82.4 km only
  because the window ends at 85. N8 holds in every level world by construction and is tried by one tilt only.
- Not tried by any world, and each changed a line when I tried it: two candidates for the summit; a summit outside
  the kilometre; equal cells; a table top; a sloping foot; a foot with few level cells; a rough plain; a crest
  between 5 and 30 km. The fort check failing and N1 failing by height (a mountain 25 m over the fort) I tried too:
  both end as the sheet says, not judged. Finding 19.
- A rough plain (W3, through your tiles): every cell beyond 3 km moved by up to 1.5 m: the dip 0.06 minute less
  (33.28 for 33.34). With 2 cells in 100 lifted 12 m besides: the dip 33.34 becomes 32.93 with k = 0.13 (35.74
  becomes 35.32 with none), the horizon's ground 214.0 m in the middle where the plain is 205.0. By A13 a bump of
  8.5 m anywhere from 60 to 80 km equals the horizon.

## Findings

1. [REQUIRED] THE SUMMIT can be a step in the spur above the peak (made-up: the knob taken, N3 and N7 flipped, N1
   and N2 blind to it). Put a guard from Baloch's words into the rule before the run: a top counts only if it stands
   clear by so much (I would say 30 m) before any higher ground; and print the lowest ground on the line from the
   fort's top to the pick (the gorge).
2. [REQUIRED] N1 can fail for the rule's reason and be read as "no mountain": the fort's own shoulder taken when the
   mountain is 1,161 m off; no summit at all when two top cells are equal. Say before the run what is done when the
   pick stands less than 50 m over the fort and a higher top stands beside it within 1.5 km; make "higher than all"
   hold for the first of equals.
3. [REQUIRED] A summit that hides its own plain (a table top, a level shoulder): say before the run what is done,
   e.g. the eye moved to the highest cell from which no ground within a kilometre makes the southern horizon;
   otherwise N3 to N5, N8 and N9 fail for it.
4. [REQUIRED] The foot: say from his text how the perpendicular was taken and that the window is the sheet's choice;
   give the spread of the three windows in the first post; ask a least share of level cells (I would say half)
   before a window counts.
5. [REQUIRED] The step: 60 m passes over a crest between 5 km and the horizon (0.4 to 0.9 minute, and the bearing
   called plain); 30 m near the eye costs 0.7 minute on a near lip. Step 10 m for the first kilometre and 30 m or
   less to the end; and make the sheet say what the program does.
6. [REQUIRED] The surface model: say that the model is of the surface and that the horizon is its highest bump
   (made-up: 0.41 minute and 9 m). For N8 take the plain at the horizon as the foot is taken, the middle of the
   level cells in a band about the horizon's distance.
7. [REQUIRED] Say which lines are half seen (N1, N2, N4 to N7, N9, and N3's distance) and count N4 to N7 as one
   forecast and N9 with N1. The sentence that N4 and N5 "rest on nothing I have seen" should go.
8. [REQUIRED] The product is 39,121;18,27,23,42; the print's 39,121;18,27,42 has lost a place. Mend the sheet's
   sentence and say whose slip it is not.
9. [SUGGESTED] The air: call 0.07 to 0.20 the middle of an ordinary day; print k = -0.05 and 0.35 beside; say that
   the dip hangs on the air at the eye and at the grazing ground.
10. [SUGGESTED] The geoid's slope left out: 0.07 to 0.22 minute by reasoning, the true dip the smaller. Say it on
    the sheet.
11. [SUGGESTED] N7: say it is a line about the cubit; 6,354 or 6,371 moves its window by 0.9 m. Put the eye's 1.6 m
    into "what his method gives" and hold that to 6,354 over (1 - k).
12. [SUGGESTED] N3: drop the distance or say it follows from the height; say that a bearing is called plain by its
    horizon at k = 0.13, and that N4's dip is taken over bearings so called.
13. [SUGGESTED] N8's chance: under a half, for the plain's own fall.
14. [SUGGESTED] The bearings are 0.12 to 0.14 degree off at 150, 210 and 225 (places laid on a sphere). No line is
    touched; say it, or lay the places on the geodesic.
15. [SUGGESTED] The reader's comment on whole degrees is wrong for latitude, and the last cell before a seam is
    held, not interpolated. Harmless; mend the comment.
16. [SUGGESTED] The 321 1/2 m is his own figure at a cubit of 0.4931 m: take it out of the heights told for N6.
17. [SUGGESTED] Quote "not far from Habash's version" as printed and say what that is; add the second account's
    figures from Baloch to what has been seen.
18. [SUGGESTED] Add to what the sheet cannot show: the surface model, the pick, the foot, the way he looked, where
    the board stood, the geoid.
19. [SUGGESTED] Before the seal, four more worlds, each a minute to run: a spur with two tops, a fan, a table top, a
    rough plain. Say that N9 held in the ridge world for a reason it does not mean.
20. [SUGGESTED] The sheet says it was mended "after my checker's read of the design"; it was written before this
    read. True after this round; until then it says more than is so.

## What I did not check

- The real ground, by the rule. So nothing here says how any line will come out, and my made-up cases are chosen to
  break rules, not to be likely.
- The two general-knowledge figures (the plain's fall, the hills to the south-south-west) and the customary cubit:
  from memory, unchecked.
- The board and the time of posting of the first draft: I checked only that the draft's file carries the fingerprint
  the sheet gives and is older than the tiles.
- The works you could not open, and Baloch's paper beyond the parts on the site, the height and the second account.
- Refraction by a traced ray through layered air; my figures for the air are from the two-place rule and made-up
  temperatures.
- The count mode's figures and the json files of the worlds.

## Commands and files

- Pure python at nice 15: arith237.py (his arithmetic, the windows as heights, the dip, the air, the geoid's slope).
  With PIL: tags237.py (the six tiles' tags; no cell loaded). With numpy and your module imported, one thread:
  mine237.py (my horizon against yours on my ground, as a function and through your tiles; the reader on made-up
  cells and seams; the rough plain), rules237.py (your study() on nine made-up grounds about the fort), seam237.py
  and seam237b.py (the reader on three real far tiles; differences only). Pure python again: extra237.py (small sums
  behind rounded figures of this report). Then lookup237.py, mkrep237.py, wrap237.py, close237.py.
- In out/: arith237.out, tags237.out, mine237.out, rules237.out, seam237.out, seam237b.out, extra237.out,
  lookup237.out. All error files are empty.
- mine237.out keeps two lines of the larger-radius reckoning on bearings 205 and 190 that are not like with like (my
  geodesic against your places at a hill's flank; your step at the ridge): read the due-south line.

## Closing checks

- Your 20 files fingerprinted at my start (the two sheets, the search record, the program, the seven worlds'
  outputs, the leaf's picture, the two texts, the six tiles): all 20 unchanged at my close. No file under the
  study's folder changed or appeared during my read, and no cache file of mine lies in it.
- Every figure of this report above the commands was looked up by program (lookup237.py): of 225, 14 are not found
  as they stand: eight are pieces of sexagesimal figures that stand whole in arith237.out, two are counts printed
  with a comma (2,000 and 5,000), one is the sheet's 6,371, two are figures of programs (3.3 km in yours, 425 m in
  mine) and one is this report's own number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty. Nothing of the real ground near the place is in out/ or
  rep/: the only real heights there are the spread of the far tile N31E074 and differences across two far seams.

Counts: REQUIRED 8, SUGGESTED 12. Finished 16:26 UTC, 15 December 2026.

FINISH 20 (REQUIRED 8, SUGGESTED 12)
