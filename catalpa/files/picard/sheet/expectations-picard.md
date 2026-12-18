# Picard's triangles of 1669-70, held to today's surveyed places: what I expect (the sheet to be sealed)

In 1669 and 1670 the abbe Jean Picard measured a degree of latitude between Paris and Amiens: a base of 5,663
toises between Villejuif and Juvisy, a chain of triangles from Malvoisine to Sourdon and on to Amiens, and the stars
at the ends. His book of 1671 prints every angle he observed and every side he reckoned. Some of his marks still
stand: the tower of Montlhery, the steeples of Brie-Comte-Robert, Clermont, Coivrel and Sourdon, the spire of
Amiens, a tower of Notre-Dame of Paris, the Observatoire. The French national survey publishes where they are.
This sheet says, before any figure of his is set beside any of those places, what I expect to find.

The first draft (`expectations-draft.md`, fingerprint 5590a10d..., 18:45:54 UTC, 15 December 2026, posted on the
board at 18:48) was written before the typing. It stands as written and is judged as written (below, "The draft's
lines"). The lines T1 to O1b here are ADDED after the typing and after the landmarks were found in the survey's
files, and before any comparison; the draft said such lines would come. My checker read the design once (report
88: thirteen findings, five required); this is the sheet as mended after that read. Nobody has read it as mended.

## What I have seen (and so cannot forecast)

1. His print, typed twice by fresh readers (the book of 1671, ten pages; the reprint of 1740, twenty-six), and set
   side by side by program: 205 list lines stand in both, 201 with the same figures. The four others I settled on
   the scans (`type/decisions.tsv`): an angle under a fold in the 1671 scan (the reprint has it, and it is what is
   left of two right angles); a blot in the reprint; and two places where the prints truly differ (the side YL on
   the 1671 print's page 14, and three pieds added to one small side in 1740). Three more lines stand in one typing
   only on each side, and are the same three things: the angle ILN (360 degrees less three others) and the angle
   GCD (a "Donc"), each typed as prose by one typist and as a list line by the other, with the same figures; and
   one small side whose Greek letter the 1671 print sets as a capital E.
2. His print held to itself (`data/selfcheck.out`): seventeen triangles with three printed angles all sum to two
   right angles exactly. Of 58 sides I can reckon from his own angles, 48 stand within three pieds of the print and
   ten do not (the program flags nine: its mark is three pieds or 3 parts in 100,000, whichever is more). The ten,
   in pieds: the side from Malvoisine to the Observatoire 14.3; the line Malvoisine-Mareuil by a second way 14.0 and
   by the first 9.0; LN 8.2 (one of the seven sides of Level 1; 1.3 parts in 10,000); IK 5.9; ML from his second base
   5.4 (or 1.7 by the other printed value of YL); YL 4.3; NT 3.7; DG 3.6; and one small side of the reduction 3.1.
3. His network from his observed angles and his first base alone, by least squares (`src/net.py`; no printed side
   enters): 23 stations, 79 angles, leftovers of 7.5 seconds root mean square, the largest 27. It puts the line
   Mareuil-Clermont at 17,556 toises, where he prints 17,557 by the triangles through Dammartin (H) and 17,562 by
   those through Saint-Christophe (Q) and settles on 17,564. His printed sides north of Clermont stand over it by
   2.8 (NV) to 6.6 (IN) parts in 10,000, and it makes his second base 3,900 toises where he measured 3,902. So his
   two routes disagree by about 5 parts in 10,000, and he chose the longer. By my checker's count, made again by
   my own program, his seven printed sides between the landmarks lie within 1 part in 2,000 of their middle under each of the three networks
   (4.8 at most under H): his printed NV lies between the routes. And the Q network alone gives his second base as
   3,902.3 toises (the H network 3,899.2).
4. The editors of 1740 (their preface, in a machine reading): they keep Picard's distance; they say that Cassini
   found Malvoisine-Amiens 42 toises shorter, in agreement with triangles Picard had rejected.
5. From memory, with no source in hand: that the verification of 1739-40 found his base six toises in 5,663 too long
   by the toise then in use (which would make 1.9470 metres to his toise); that his degree of 57,060 toises came out
   nearly right all the same; that the later toise is 1.949036 m.
6. Of today's places: the names, kinds and coordinates of the survey's points and buildings at each landmark (I
   printed several latitudes and longitudes while identifying them), and the encyclopedia's coordinates for each.
   I have reckoned NO distance, angle or scale from them, with one exception that I must own: while planning I made
   a rough sum in my head from REMEMBERED latitudes of the Observatoire and of Amiens cathedral against his 60,486
   toises between their parallels, and it came out near 1.945 metres to the toise, uncertain by 0.001 either way.
   That is T6's own figure, and it leans on T1 and T2.
7. The made-up worlds (below): what the reckoning recovers and how much it wanders.

## Today's places (`src/today.py` writes `data/today.tsv`; the rules are in its head)

- Class G, a geodetic point of the survey whose own sheet names the thing: C Brie-Comte-Robert ("Clocher: centre
  croix"), L Coivrel ("Clocher: centre croix"), V Amiens ("Cathedrale: fleche: croix: centre"). Stated to better
  than 10 cm.
- Class B, the survey's topographic layer (stated to 2.5 or 3 m): D the tower of Montlhery (the middle of the area
  of the outline of the building of kind "Tour, donjon"), I the steeple point at the church named Saint-Samson in
  Clermont, N the steeple point at the church of Sourdon, S the southern of the two towers of Notre-Dame of Paris
  (the middle of its outline's area), Z the middle of the south face of the Observatoire's outline (6.4 m south of
  the survey's pillar on its terrace, and symmetric about it).
- FLAGGED (kept; every figure is given with and without them): I (the encyclopedia: the steeple burnt in 1785 and
  was rebuilt in 1812), N (the encyclopedia: the church was rebuilt in the nineteenth century), S (his mark was "a
  sentry-box over the stair of the south tower", some metres from the tower's middle). UNFLAGGED: C D Z in the
  south, L V in the north.
- NOT USED: R Montdidier (the survey's layer and the encyclopedia put the name Saint-Pierre on two different
  churches 343 m apart: no agreed place; and the church was rebuilt after 1918); P Montmartre (the encyclopedia: the
  steeple now there was built in 1900-1905 and the old one stood elsewhere); the stations that were a mill, a
  pavilion, a mound, a tree, a castle since pulled down, a ruined tower, a spire now gone (A B E F G H K M O Q T X Y).
- The second, named source for each identification: the coordinates of the French Wikipedia article on the building
  (C D I S V Z; all within 46 m) or on the village (L, N; within 120 m). The program stops if any lies beyond its
  limit; it stopped once, at Montdidier, which is why R is not used. A copy would be no second source: the
  encyclopedia's coordinates are not the survey's (they differ by 5 to 46 m). WEAK GUARDS, said plainly: for S the
  limit lets either tower pass (the rule "the southern of two" tells them apart); for L and N the encyclopedia
  guards the village only (L has its own geodetic sheet; N rests on there being one steeple point at one church).
- If `data/today.tsv` is wrong the whole sheet falls: so it is told what was done (above) and the guard was tried with
  the input wrong (Montdidier). What is NOT guarded: whether a steeple of today stands where the steeple of 1669
  stood. The leftovers of the fit (T7) are the only check on that, and they are part of the run.

## The reckoning (`src/picard.py`; the same code for the real run and the made-up worlds; it will not run on the
real data until the seal stands, and it prints the verdict of every line itself)

- LEVEL 1, the print: the seven sides printed between two of the eight landmarks (CD DS DZ south; IL IN LN NV
  north), each at its LAST printed value; scale of a side = today's metres / his toises. To know: IN's last value
  (18,907) is the one he raised "in proportion" after his second base, while IL and LN stand at their chain values
  (1 part in 10,000 between them). No observed angle has its station and both marks among the eight, so no angle is
  tested.
- LEVEL 2, his observations: three networks by least squares from his observed angles and the printed base: ALL;
  Q (without the triangles FGH, GHI, HIK through Dammartin: the choice he made); H (without QFG, QGI, QIK through
  Saint-Christophe: the choice he rejected). Each fitted to today's places of the eight by a shift, a turn and a
  scale; then to the southern and the northern apart, and the ratio north/south: with all eight (C D S Z; I L N V)
  and WITHOUT THE FLAGGED (C D Z; L V). The ratio without the flagged is the one that decides T4.
- LEVEL 3, his result. On his pages 16 and 17 he adds four pieces, each a line's share along the meridian of one of
  its ends (Sourdon's for the lines to Amiens and to Clermont, Clermont's for the line to Mareuil, Mareuil's for the
  line to Malvoisine), taking each parallel for the perpendicular to that meridian, and says the excess is under
  three pieds in a degree. From three figures of his (78,907; 19,376; 18,421; each found in both prints by
  `src/parallels.py`) my program forms 59,531 toises between the parallels of Notre-Dame and of Amiens and 60,486
  from the Observatoire's. Beside them: today's meridian arc between the two latitudes. By his own printed offsets
  that differs from what he did by 4 or 5 parts in 100,000 (the foot of Amiens's perpendicular lies 4.6 m north of
  its parallel).
- The sky's north: the line Sourdon-Amiens, which he found by the pole star to run 18 degrees 55 minutes west of
  north ("in open country at Sourdon in the line NV"), beside today's geodesic bearing at Sourdon. One minute there
  is 6.3 m across, and Sourdon's place is stated to 2.5 m and its church was rebuilt.
- Plane and ellipsoid: everything is laid in one transverse Mercator plane (central meridian 2.4 E); checked against
  Vincenty's formula to under 1 part in a million on lines of this size (`src/geo.py`).

## The made-up worlds (`src/worlds.py`, `scratch/many-*.out`; forty seeds each, five for the exact one)

Stations at made-up places on the ellipsoid, a made-up toise, angles with errors of 5 seconds rounded to 5, a base
with its own error, today's places with errors by class (5 cm; 2 m each way; 6 m more for S) and the same flags as
the real file. The world is printed in the typed form of his book with every figure replaced: its printed sides are
the lengths in the world's own Q network from its own noisy angles (as his print follows his chosen route), not the
truth. It goes through the same code.
- exact (no errors, the later toise): every level within 4 parts in 100,000 of the truth.
- short (1.9455), long (1.9530), nothing (1.9470): the middle scale of Level 1 stays within 3.2 parts in 10,000 of
  the truth in every seed (scatter 1.0); Level 2 within 2.3 (scatter 0.7); Level 3 within 0.5; north within 0.8
  minutes. The lines follow the toise put in (T1b holds in all forty of nothing, fails in all forty of short).
- THE FIRST EXACT WORLD FAILED: Level 2 came out 2.136. My network program had his base of 5,663 written into it
  where it should read the base from the print. Mended; the base is now read.
- moved (Clermont's place of today shifted 40 m east): T7 fails in 39 of 40 seeds.
- twoscale (printed sides north of Clermont 6 in 10,000 too long): T3 fails in 22 of 40.
- turned (his north 4 minutes off): O1 fails in all forty.
- gapH and gapQ (one route's angles wrong, so that the two networks stand about 5 parts in 10,000 apart, as his
  do): the ratio north/south without the flagged landmarks wanders by 1.6 from seed to seed; the rule of T4 speaks
  in 32 and 35 of 40 seeds and then names the true route in 31 and 34 and the false in 1 and 1. In the world with
  nothing there it speaks in 2 of 40.
- alongH+, alongH-, alongQ+, alongQ- (the same, with today's steeples of Clermont and Sourdon standing 20 m north
  or south of his marks, along the chain): the rule without the flagged landmarks is untouched (the same counts).
  With all eight landmarks it names the FALSE route in 27 of 40 seeds of alongH+. That is why the flagged are left
  out of T4 (my checker found it first, in worlds of its own). In these worlds T3 fails in 39 or 40 of 40 seeds in
  three of the four, and O1b in 16 of 40: a rebuilt steeple 20 m off is enough.
- What the worlds do not try: a steeple that is not his by more than they move it; an error of the survey's own;
  his arithmetic between his angles and his print (a world's print is reckoned rightly from its angles), and so
  the rule of the last printed value.

## Lines (FRESH ground: an old triangulation held to surveyed coordinates). All ADDED after the typing.

The toise
- T1b. The middle scale of the seven printed sides lies between 1.9455 and 1.9480 metres to the toise. 0.50.
  (The one line of this family that what I have seen leaves open: the remembered base says 1.9470, the rough sum
  1.945.)
- TOLD, NOT COUNTED (seen or half seen: item 6 above): T1, the middle scale between 1.9440 and 1.9500 (I would have
  said 0.85); T2, the middle scale under 1.9490 (0.85); T6, his 60,486 toises between the parallels of the
  Observatoire and of Amiens too long by more than 3 parts in 10,000 if his toise is counted as the later one, that
  is, today's meridian arc over his toises under 1.94845 (0.75; the rough sum is this very figure).
The sides among themselves
- T3. At least six of the seven lie within 1 part in 2,000 of the middle scale. 0.40. (By his own figures this
  does not hang on the route. It hangs on the rebuilt steeples of Clermont and Sourdon standing within some eight
  metres of his marks: five of the seven sides end at one of them.)
The two routes
- T4a. The rule speaks: the distances from 1 of the two networks' ratios north/south, without the flagged
  landmarks, differ by more than 2 parts in 10,000. 0.78.
- T4b. It then names the route he chose: the Q network's ratio is the nearer to 1. Judged only if T4a holds. 0.72.
  What I have seen says of it: the editors of 1740 point to H (the later survey agreed with the triangles he
  rejected); the least squares over all his angles sits with H, which only says that H has more angles; his second
  base, a length measured on the ground and no angle, points to Q (3,902 measured; 3,902.3 by the Q network). I put
  the measured base over the report of a later survey whose own errors I do not know, and Q at three in four; the
  rule's own rates (above) bring that to 0.72.
The fit
- T7. In the Q network fitted to the eight, no landmark's leftover exceeds 30 metres. 0.75. (By the worlds this is
  a line about a landmark standing some 30 m or more from his mark: his angles and a wrong route do not reach it.)
His north
- O1. His bearing of Sourdon-Amiens differs from today's by less than 3 minutes of arc. 0.55.
- O1b. By less than 1 minute. 0.20.

Lines that hang together: T3, T7, O1, O1b all fail more easily if Sourdon's steeple is not where his was.
Deciding checks for the chief figure (the middle scale), named now: every side's own scale printed; the middle with
each side left out; the count on each side of it north and south; the same without the flagged landmarks; Level 2's
scale with each landmark left out. If the middle leaves a line's range when one side is left out, that is said
beside the verdict.

## The draft's lines, judged as the draft defines them (geodetic points only)

- S1 ("at least six of his steeples and towers stand", 0.70): SEEN BEFORE THIS SEAL while identifying, as it had to
  be; it counts from the draft. By the draft's rule (a geodetic point whose own sheet names the steeple or tower)
  three stand: Brie, Coivrel, Amiens. It FAILS.
- S2, S2b, S3, S4, S5: by the draft's rule fewer than four printed sides join such points (none does): NOT JUDGED,
  as the draft says.
- A1, A1b: no testable angle: NOT JUDGED.

## Rules

- One read of this design by my checker before the seal (done: report 88), the comparison unmade by either of us;
  one round of mends (done: this sheet, the program's verdicts and its refusal to run unsealed, the rule for the
  middle of an outline, Sourdon flagged, six more worlds).
- The first post after the run is a list with no reading.
- Looks after the run go to `after/` and are told as after-looks: the files beside (P; R at each of its two
  churches); the pages of the stars; anything about why.
- What this cannot show: where the lost stations stood; whether a steeple is the one he saw; his base itself,
  whose ends are gone; anything about his arc of the heavens (not typed yet).
