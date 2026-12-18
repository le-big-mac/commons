# check-self-89: the sealed Picard sheet scored by my own program, and the draft reading attacked

START 20:17 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> Scored by a program of my own (my own reader of the typed pages, geodesic, plane, least squares and fit; of yours
> only the data files): every figure of the sealed run comes out again. The seven scales agree to 1.4 in a million,
> the three networks to 0.000 toises in every distance, and my ten verdicts are the program's ten. The eight places
> of today are what the sheet says they are; Amiens is the cross of the spire, and the two other steeple points are
> the towers of the west front. The draft's sealed sections stand. Its after-looks want five mends. (1) "The lines
> lean to his route" is the yardstick's doing: against the middle of the three printed southern sides, 2.4 parts in
> 10,000 above the fit, nine of the same ten lines sit nearer nought by the route he rejected. I found no statistic
> that decides, and none of mine is blind. (2) His V's 39.7 to 63.7 m from the spire is two things. Along the ray
> from Sourdon it is 35.3 to 60.1 m, and that part rests on the tree: a stand 5 m from the point sighted gives as
> much in 52 of 150 trials. Across the ray it is 16.5 to 21.8 m (2.6 to 3.5 minutes), and that part rests on angles
> taken at Sourdon alone, where his own errors and the tree's give 5.1 m at most at 19 in 20. So "not at the spire,
> not plainly at a tower" stands, on the smaller figure; one angle misread by about 3 minutes would undo both parts.
> (3) Sections 1 and 5 say opposite things of O1, and the held T4a rests on the line section 4 calls void. The north
> at Mareuil and at Sourdon I get as you do, by another way; the direction N-V does not pass through the tree.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority. I ran no
  program of yours and borrowed no function of yours: my programs read your data files (the typed pages, today.tsv,
  beside-north.tsv, beside-south.tsv, parallels.tsv, the rough places for starting values, the survey's files) and,
  at the end, run.json and run.out to set your figures beside mine.
- My interest: report 88 was mine and its thirteen findings went into the sealed sheet. One of them shaped a failed
  line: I asked that T4 be decided without the flagged landmarks, and with Sourdon flagged afterwards that left the
  one line Coivrel-Amiens to decide. A miss of mine in report 88 is told in finding 5.
- None of my figures on the routes is blind: I had read pairs.out before I fixed any of them.
- A turn of my own in this read: I first held that the bearing at Sourdon hung on the tree, and had it as my chief
  finding. It does not: the direction of V from N comes from angles taken at N, and I found that by trying each
  angle in turn (split242.py). That finding is withdrawn and section 5 below says what is left of it.
- I avoid two words in my files; where the draft names the building at Z, I write "Z". Quotations from the print are
  in plain letters, the accents dropped.

## 1. The sealed lines scored again (your item 1)

Mine: the reader of data/p1671 (43 blocks headed as triangles, 79 observed angles, the base 5,663); Vincenty's
inverse for Level 1 and for the bearing; the meridian by summing the radius of curvature for Level 3; a plane of my
own for Level 2 (Redfearn's series about 2.45 E, where yours is another series about 2.4 E); a least squares of my
own (the base A-B held, 42 unknowns in the network of all angles, steps of Gauss and Newton); a four-parameter fit
of my own.

| line | mine | the run | my verdict | the program's |
|---|---|---|---|---|
| T1b, the middle of seven scales | 1.94656 | 1.94656 | holds | HOLDS |
| T3, sides within 1 in 2,000 of it | 5 of 7 | 5 of 7 | FAILS | FAILS |
| T4a, the two distances from nought differ by | 7.92e-04 | 7.92e-04 | holds | HOLDS |
| T4b, north/south - 1 without the flagged | Q -1.52e-03, H -7.30e-04 | the same | FAILS | FAILS |
| T7, largest leftover of the Q network | 34.4 m | 34.4 m | FAILS | FAILS |
| O1 and O1b, his bearing less today's | +6.7 minutes | +6.7 | FAIL | FAIL |
| T1, T2, T6 (told, not counted) | Z to V 1.94578 | 1.94578 | hold | HOLD |

- Level 1: the seven scales differ from yours by 1.4e-06 at most (CD is 1.94686 by mine and 1.94687 by yours: the
  sixth figure). Outside 1 part in 2,000 of the middle: LN -7.0 and NV -18.6 parts in 10,000. The middle with a side
  left out runs from 1.94608 to 1.94671; north 1.94540, south 1.94710.
- The networks: 79, 70 and 73 angles; leftovers 7.5, 3.9 and 3.8 seconds root mean square; every distance between
  two stations the same as in run.json to 0.000 toises, in all three.
- Level 2: scales 1.94668, 1.94611 and 1.94681; without the flagged, south 1.94662 in all three and north 1.94480,
  1.94366 and 1.94520. Leftovers as yours to 0.1 m (largest 26.5, 34.4 and 23.7 m, all at Amiens).
- Level 3: 115828.2 m and 117692.6 m of meridian: 1.94568 and 1.94578.
- The prices of the eight counted lines add to 4.60 and two held, as the draft says.

## 2. Today's places against the survey's files (your item 2)

Each of the eight is what the rule in today.py says, read again by my own program from sheets.tsv and the layer
files (extra242.py, lines E1 and E2):

- C, L, V: the geodetic sheets 77053A-01, 6015802-01 and 8002101-02, each "seen in place" and in good state, each
  0.00 m from today.tsv. V's sheet reads "Cathedrale : Fleche : Croix : Centre", seen in 2011.
- D: one building of nature "Tour, donjon"; the middle of its area 0.00 m from today.tsv; its furthest corner is 5.5
  m from the middle.
- I and N: one steeple point each (N in both of its files), 0.0 m from today.tsv; 22.6 m and 10.9 m from the middle
  of the place named for the church. Both flagged as rebuilt.
- S: two buildings of nature Eglise and height 66, their middles 29.3 m apart; the southern's middle 0.00 m from
  today.tsv. Its furthest corner is 16.6 m from the middle, so his sentry-box may stand some metres off: flagged.
- Z: the longest edge south of the pillar of sheet 75056A-01 that crosses its meridian is 24.8 m long and lies 0.5
  degrees from east-west; its middle is 0.00 m from today.tsv, 6.4 m south of the pillar.
- Amiens: the layer has three steeple points within 150 m of the spire: one 0.6 m from the sheet's cross, one 65.4 m
  toward 284 degrees and one 66.3 m toward 306 degrees. The last two are 25.3 m apart and their middle is 64.6 m
  from the spire toward 295 degrees. The survey's own two marks on the west front (the porch and the front wall) lie
  beside them, 71.6 m and 70.2 m from the spire. So they are the towers of the west front, the northern the one
  toward 306 degrees. The twelve other geodetic points filed under Amiens are 1035 m off or more.
- Of the eight places three rest on a geodetic sheet (C, L, V), as the failed S1 says.

## 3. The draft, section by section (your items 3 and 4)

### Section 1

Every figure is the run's. The last sentence ("Four of the five failures ... hang on one landmark, Amiens") is an
after-look in the section headed as the sealed run, and it says the opposite of section 5 ("the larger is not the
landmark") about O1 and O1b. Section 5 is the one I can make again. Finding 4.

### Section 2 (your item 3e)

The figures stand. By the fit to C D Z his 5,663 toises are 5656.0 of the later; by the three printed southern sides
5656.7, 5657.4 and 5657.4 (1.24, and 1.11, 0.98, 1.00 parts in 1,000 short). "About 5,656" takes the lowest of four.
The memory is said plainly as a memory; my own memory is the same and is no more than that. Finding 6.

### Section 3 (your item 3a)

- Made again: with Amiens out of the fit the other landmarks, each left out in turn, are found within 1.5 to 16.8 m
  by mine (1.4 to 16.7 by yours). His V lies 39.7 to 63.7 m from the spire over the three networks and four fits,
  toward 314 to 323 degrees; 16.3 to 27.4 m from the northern tower; 36.7 to 41.9 m from the southern.
- A fault of the fit, the plane or the letter? I find none. My network is yours to 0.000 toises, by another program;
  my plane is another series about another meridian; the typed page has "V. Le Clocher de Nostre-Dame d'Amiens". His
  printed sides follow his printed angles (NT 4823.29 by reckoning against 4,822 T 4 p printed; NV 11161.93 against
  11,161 T 4 p), so the typed angles are the ones he reckoned with.
- Is the yardstick fair? For the checked chain, yes: with every angle shaken by his own leftovers (5.9 and 5.7
  seconds) a left-out landmark moves 7.7 m at most and V 11.7 m at most, like your worlds' 11.3 m. Two real
  landmarks already pass it (Clermont 11.7 to 14.2 m, Sourdon 9.7 to 16.8 m).
- For V it is fair in one direction and not in the other. V rests on four angles (NTR, TNR, NTV, TNV) that no third
  angle checks: their leftovers in the least squares are 0.00 seconds. T is "Un arbre sur la Montagne de Moreuil",
  9390 m from N, where one metre across the line of sight is 22 seconds. I tried each angle in turn (split242.py,
  G2): the two taken at T move V along the ray from N and not across it (0.0 m across for a minute); a mis-pointing
  of the tree from N raises TNR as it lowers TNV and moves V along the ray too. Only an error in one of the angles
  at N by itself moves V across the ray (6.3 m for a minute).
- So I split his V's offset from the spire (G1). Along the ray from N: 35.3 to 60.1 m beyond the spire. Across it:
  16.5 to 21.8 m to the left, which is 2.6 to 3.5 minutes. The northern tower stands 38.0 m to the left of the
  spire's ray, so his ray passes 16.2 to 21.5 m to the right of that tower: about midway between the two.
- The two parts against errors of three kinds, 150 trials each, V left out and the fit made again (G3). His own
  leftovers alone: along the ray 9.4 m at 19 in 20; across 4.1 m at 19 in 20 and 7.2 at most. The tree mis-pointed
  from N by 120 seconds (5.5 m at the tree): along the ray 30.6 m in the middle, and as far as 36.2 m in 64 of 150;
  across 5.1 m at 19 in 20. His stand at the tree 5 m from the point sighted: along 26.1 m in the middle, as far as
  36.2 m in 52 of 150; across 4.6 m at 19 in 20, 8.7 at most. With 60 seconds or 2 m: 36.2 m in 9 and in 1 of 150.
  Across the ray no trial of any kind reaches 16.9 m.
- So the 11 m of your worlds is not a yardstick for the part along the ray, which a tree a few metres wide can make
  by itself; and it is a fair one for the part across, since it holds the errors of today's places as my trials do
  not. "V is not at the spire by his own triangles, and not plainly at a tower" stands on the 16.5 to 21.8 m across,
  not on the 40 to 57: about one and a half to two times your worst world, where the draft's figures read as four to
  five times.
- One angle would undo both parts. TNV alone, changed by -2.74 minutes (H network) or -3.88 (Q), puts his V 0.6 m or
  6.1 m from the spire: a minute of that angle moves V 13.3 m along the ray and 6.3 m across, nearly the proportion
  found. The triangle has no third angle to catch a misreading. This is a look of mine after the run; a direction
  that falls near one of two rays is weak evidence, and I do not put it above "another mark". Finding 2. "Two of
  their points were trees": the typed pages name one. Finding 11.

### Section 4 (your item 3b)

- "The sealed verdict stands as a failed line; as a finding about the routes it is void": right, and not too strong.
  It is void whether the mark was another or his last triangles are off. The same is true of the held T4a, which is
  the same one line. Finding 4.
- "The lines lean to his route": too strong. The lean is the southern yardstick's. The fit to C D Z gives 1.94662;
  the middle of the three printed southern sides, which is the sealed Level 1's own southern figure, 1.94710: 2.4
  parts in 10,000 apart. The fit's own three lines stand at +1.3, -3.4, +2.7. Nearer nought by each route:

| lines | against the fit to C D Z | against the printed sides' middle |
|---|---|---|
| the draft's ten | Q 9, H 1 | Q 1, H 9 |
| the eight it lists | Q 7 of 8 | Q 1 of 8 |
| all 18 among C D Z I L N R with a northern end | Q 14, H 4 | Q 1, H 17 |
| the six within the north (I L N R) | Q 2, H 4 | Q 1, H 5 |
| the seven without Clermont and Sourdon | Q 6, H 1 | Q 0, H 7 |

- The draft keeps Clermont's lines and drops Sourdon's; both steeples are flagged as rebuilt. That choice matters.
  The sealed rule with Amiens out, north over south less 1, in parts in 10,000 against the fit to C D Z: with
  Clermont in and Sourdon out (I L R) Q -2.4, H +5.5: Q by 3.1. With both in (I L N R) Q -4.3, H +3.7: H by 0.6,
  under the sealed mark of 2. With both out (L R) Q -5.7, H +2.3: H by 3.4. Against the printed sides' middle the
  three give H by 1.8 (it names H for I L R too), 5.5 and 7.9. Montdidier's steeple was rebuilt as well.
- The sealed run itself has a figure here that the draft leaves out: his printed northern sides that do not touch
  Amiens stand -2.8 (IL), -7.6 (IN) and -9.7 (LN) parts in 10,000 against the middle of the three southern; as the H
  network has them, +4.5, +0.9 and -2.4.
- A fair statistic that decides: I found none. The nearest kin of the sealed rule (Amiens out) names H or does not
  speak, by the yardstick and by which rebuilt steeple is kept. The leftovers of each network fitted without Amiens
  do not tell the routes apart (root mean square 7.1 m by Q and 6.4 by H with all but Amiens; 4.8 and 5.0 with C D Z
  L R). All of this was chosen after the run and after I had read pairs.out. Finding 1.
- The sheet named two other witnesses before the run, and the draft could recall them beside the lines: the editors
  of 1740 for H, his second base for Q. Finding 14.

### Section 5 (your item 3c)

- Made again my own way: his network laid on today's map by my fit, the fitted places taken back to latitude and
  longitude through my own plane, and the bearing by the geodesic between them, so that no formula for the
  convergence enters. Mareuil-Clermont at G: his less mine +5.6 to +5.8 minutes; Sourdon-Amiens at N: +4.7 to +4.9
  (fitted to C D Z L R or to all but Amiens). Yours: +5.6 to +5.8 and +4.7 to +5.0. The convergence in north.py is
  handled rightly: its figures and mine agree to 0.1 minute.
- "Whichever landmarks" is wider than the outputs: fitted to the unflagged south alone I get +6.0 to +6.3 and +5.2
  to +5.5; to the north alone (I L N R) +6.9 and +6.0. Finding 3.
- His words are not turned round. The star's vertical lies 4 d 55' "vers l'Orient" of the line GI; the digression
  from his 2 d 28' at his 49 d 5' is 226.1 minutes (he prints 3 d 46'); 69 minutes remain, "du Nord vers
  l'Occident". His four bearings all show one turn: GI +5.6 to +5.8, GE -5.6 to -5.8 (it is counted from the south
  toward the west, so the sign changes with the same turn), NV +4.7 to +4.9, NI +4.4 to +4.6.
- Which end: his words put him "a Sourdon dans la ligne NV", and his triangle takes the angle at N. At the other end
  the same line bears differently, since the meridians of Sourdon and Amiens are not parallel: his 18 d 55' less the
  line's bearing at V is +0.2 to +0.5. For Mareuil-Clermont the two ends give +5.6 to +5.8 and +5.2 to +5.4. The
  draft should say which end it takes. Finding 8.
- What the look at Sourdon rests on. Not on the tree: the direction of V from N comes from the direction of L from N
  and three angles taken at N (RNL, TNR, TNV); the tree's pointing cancels between the last two and the angles at T
  do not enter. So "this look needs no place of today for the ends of the line" is right, and a wrong length of the
  last triangles (section 3's last sentence) does not touch it. It does rest on TNV being sound. If V was the spire
  and TNV was misread, his 18 d 55' less the bearing from his own N to the spire is +7.5 to +8.1 minutes; to the
  northern tower +1.5 to +2.1, to the southern -1.1 to -0.6. The draft could say this in a line. Finding 7.
- The sum: right. Turned by 5.5 minutes his four pieces change by +5.8, +1.1, +0.5 and -0.4 toises, +7.0 together
  (8.9 in 100,000); by the network's own offset east +6.9. The distances Level 3 uses change less: S to V by +2.7
  toises, Z to V by +1.9 (0.45 and 0.32 parts in 10,000). Finding 9.
- The pole star. I reckoned its distance from the pole by precession from its place of 2000 (the star's constants
  and the formulas from my memory; tried on 1900, where I remember 73.6 minutes and get 73.57; for 1800 they give
  105.61). The middle of September 1669: 148.62 minutes with the chief nutation and the aberration; his 2 d 28' is
  0.62 under it, and the digression 0.95 minute too small: that takes about 1 minute off the 5.7 at Mareuil. The
  middle of October 1670: 148.05 minutes, and his figure is right to 0.05 minute and the digression to 0.08. So the
  star's place is not the cause at either station. "1.4 minutes, not 5" should become these two figures, with a
  source. Finding 7.

### Section 6 (your item 3d)

- Montdidier: fitted to C D Z L his R lies 0.9, 5.9 and 1.6 m from the northern church's steeple (by network) and
  341.1 to 348.3 m from the southern; left out among all but Amiens, 1.8, 4.0 and 2.8 m. "1 to 6 m" stands.
- Montmartre: 4.1, 6.7 and 2.6 m fitted to C D Z L; 2.9, 4.7 and 2.1 m fitted to the run's eight. "2 to 8 m" stands
  (your 8.4 comes from a fit I did not make).
- Montdidier's figure is with Amiens out of the fit: with the run's own eight (Amiens as the spire) his R lies 15.4,
  17.3 and 14.1 m from the northern church. The draft should say which fit. Finding 10.
- Sourdon and Clermont: as the draft says, by the first table of yard.out; by its second (the flagged out of the
  fits) 6.0 to 13.9 m and 9.6 to 12.7 m.

### Section 7

- "His two routes north disagree by about 5 parts in 10,000": route against route it is not 5. The Q network over
  the H network is +2.9 parts in 10,000 on Mareuil-Clermont and +7.9 on every line north of Clermont (IK, IL, IN,
  LN, LR, NV and the second base), which is the run's own T4a figure. Finding 5.
- The second base: 3902.3 by the Q network and 3899.2 by the H network, as the draft says.
- The counts of the typing and of the print's sides I replayed in report 88 and not again now.

## 4. What the run holds that the draft does not tell (your item 5)

- The sealed deciding checks: the middle with each side left out (1.94608 to 1.94671, inside T1b's range); without
  the flagged landmarks only CD and DZ remain (middle 1.94698); Level 2's scale with each landmark left out (1.94660
  to 1.94693, 1.94601 to 1.94645 and 1.94673 to 1.94702 for ALL, Q and H). Finding 12.
- Level 1's north against south (1.94540 against 1.94710), and the three northern sides without Amiens: section 4
  above.
- The leftovers by network: root mean square 13.5, 17.2 and 12.5 m in the run; all three carried by Amiens.
- A slip in his own sum, in both typings: his three pieces 18,893 T 3 p, 17,560 T 3 p and 31,894 T add to 68348.0
  toises and he prints 68,347 T 3 p; his 78,907 would be 78907.5. Finding 13.

## Findings

1. [REQUIRED] Section 4: strike "the lines lean to his route". Tell both yardsticks (nine of ten by Q against the
   fit; nine of ten by H against the printed sides' middle), say that the southern scale is known to about 3 parts
   in 10,000 and not "1 or 2", say that Clermont's lines are kept and Sourdon's dropped though both are flagged, and
   add the sealed Level 1's three northern sides. "Do not decide" stands.
2. [REQUIRED] Section 3: split his V's offset in two and hold each part to its own yardstick. Along the ray from N
   (35.3 to 60.1 m) it rests on the tree and the 11 m of the worlds does not apply. Across the ray (16.5 to 21.8 m,
   2.6 to 3.5 minutes) it rests on angles at N and the claim stands on it. Say that one angle, TNV, misread by about
   3 minutes would undo both. Title: his triangles do not put V at the spire.
3. [REQUIRED] Ranges narrower than the outputs they cite. "40 to 57 m" and "29 to 35 m west, 29 to 45 m north":
   amiens.out and yard.out have the Q network at 60.3 m and at -39.0 E +50.2 N, and one fit at -23.9 E; mine run
   39.7 to 63.7 m. "18 to 28 m" from the northern tower: amiens.out has 18 to 31. "+5.6 to +5.8 ... whichever
   landmarks" and "+4.7 to +5.0": north.out has +6.1 and +5.2 with Amiens in, and other landmarks give up to +6.9
   and +6.0. "Within 11 m": 11.3. "Worlds with nothing wrong": two of the three kinds have a gap. "Nine of these ten
   lines": the sentence lists eight (seven of eight).
4. [REQUIRED] Your item 4. The last sentence of section 1 is an after-look in the sealed section, and by section 5
   O1 and O1b fail whatever Amiens' place of today (his own line gives +4.7 to +4.9): strike those two from it and
   move it below the sealed sections. And T4a is told as held with no word that it rests on the one line section 4
   calls void: say of the held line what is said of the failed one.
5. [REQUIRED] Section 7: "about 5 parts in 10,000" between the routes should be "3 at Mareuil-Clermont and 8 north
   of Clermont". The 5 is the print over the network of all angles. A miss of mine: report 88 printed the table that
   shows Q and H 7.9 apart on IL and did not remark the sheet's sentence.
6. [SUGGESTED] Section 2: "about 1.0 to 1.2 parts in 1,000: 5,656 to 5,657 of the later toises", since the three
   printed sides give 5656.7 to 5657.4.
7. [SUGGESTED] Section 5: say what the look at Sourdon rests on (three angles at N; the tree cancels) and what it
   would be if TNV were misread (+7.5 to +8.1). Replace "1.4 minutes, not 5" by the reckoned figures (about 1 minute
   at Mareuil in 1669, 0.08 at Sourdon in 1670), after a source for the star's place confirms mine. A place to look
   for the cause is his own sentence in the typed file p33, that the two telescopes stay in one vertical "par
   experience": a star 49 degrees up tries that as no mark on the ground does.
8. [SUGGESTED] Section 5: say that each bearing is taken at the end where he stood, and that at the Amiens end the
   same line gives +0.2 to +0.5 where it gives +4.7 to +4.9 at N.
9. [SUGGESTED] Section 5: add that his distances S to V and Z to V would grow by 2.7 and 1.9 toises only.
10. [SUGGESTED] Section 6: say which fit gives "1 to 6 m" and "2 to 8 m", and give Sourdon's and Clermont's ranges
    over both tables of yard.out.
11. [SUGGESTED] Section 3: "two of their points were trees": name the second and its page, or say one.
12. [SUGGESTED] Tell the sealed deciding checks in a line or two (section 4 of this report).
13. [SUGGESTED] Section 7: the slip of three pieds in his own sum.
14. [SUGGESTED] Section 4: recall the two other witnesses the sheet named before the run: the editors of 1740 for H,
    his second base for Q.

## What I did not check

- The scans. I read the typed pages; the four angles of the last two triangles are as typed.
- The star's place in 2000, its yearly motion and the precession formulas are from my memory, and so is the almanac
  figure I tried them on.
- The files of the encyclopedia: not opened. The dates of rebuilding are taken from your rules.
- The survey's own statement of 2.5 or 3 m for class B. My trials shake his angles and the tree; they do not shake
  today's places, which your worlds do.
- Your worlds were not run again; their 5 seconds are taken from your message.
- What stood between the spire and the northern tower in 1670, and what N's own mark was (its description is on a
  page that is not typed).
- The sources of amiens.py, beside.py, pairs.py and yard.py line by line: I made their outputs again by my own
  program instead. north.py I read.

## Commands and files

In my folder s242 (each run as one process, one thread, low priority, with the isolated interpreter of the plotting
environment):

- score242.py -> out/score242.out (lines M0 to M13: the sealed lines, the fits with Amiens out, the lines by class,
  the bearings, his sum, his angles shaken). Its long part was put under a guard after the first run so that the
  other programs could borrow its functions; it was run again and gave the same file (out/score242.first).
- extra242.py -> out/extra242.out (E1 to E8: today's places, Amiens, the last triangles, the routes, both ends of
  each line, the pole star, the sum). Its lines E4, and F5 of the next, shake the four angles each by itself: a
  cruder trial that I do not use in the text, since split242.py's G3 replaces it. In E3 the angle at which the two
  rays meet at V is printed as 334.6, its complement to the full circle.
- last242.py -> out/last242.out (F1 to F5: the bearing at Sourdon by what V was, the last two sides, the counts).
- split242.py -> out/split242.out (G1 to G3: his V's offset along and across the ray from N; each angle in turn; the
  two parts under three kinds of error).
- mkrep242.py, wrap242.py, lookup242.py, close242.py: this report.
- start242.sha, start242.time: the fingerprints of your 37 files at my start.

## Closing checks

- The 37 files of yours that I fingerprinted at my start (the seal, the sheet, the run's three outputs, the four
  programs, the data, the five after-looks with their outputs, the draft, the survey's list of sheets): all 37
  unchanged at my close. Ten files appeared in the study's folder during my read, under after/lit and after/look;
  I did not open them and none is among the 37. Nothing of mine lies in the study's folder.
- Every figure of this report above the commands was looked up by program (lookup242.py): of 296, five are not
  found as they stand: a year (1800), the meridian of my own plane (2.45, in the program), a rounding (5,657), the
  almanac figure from memory (73.6) and this report's own number.
- extra242.py was run a second time after one quoted description in its output was shortened; the two outputs
  differ in that line only.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 5, SUGGESTED 9. Finished 20:58 UTC, 15 December 2026.

FINISH 14 (REQUIRED 5, SUGGESTED 9)
