# check-self-85: the al-Biruni study scored by my own program, and the draft reading attacked

START 16:45 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> My program, which shares nothing with yours but the six tiles (its own reader, its own places, its own angle, its
> own way of finding tops), gives what wd.out gives: the same check at both points, the same 27 and 32 tops, the
> same summit, the dips within 0.02 minute for all six refractions, the same three feet, the same nine lines by the
> letter. One figure differs, and touches no line: a top at the window's edge stands 29.3 m clear, not 32.8. The
> after-look was run as the journal's rule said. But its second point is not another source: Wikidata's own note
> says the coordinate was imported from the same encyclopedia. What places the fort is the ground held to Stein: a
> knoll of 462.3 m with a dip 192 m to its north-north-east and gorges east and south of it, on whose flank
> Wikidata's point lies. The reading stands in its main lines and says more than its record in five places: whose
> point it is; which of the hill's two tops is Baloch's peak (the nearer one, which the rule did not pick); "the
> neighbours do not give it" (a top 2 km off gives 34 minutes in ordinary air); the cubit's range if his board stood
> under the face (0.40 to 0.45 m); and "because he rounded" (by his second account the shortfall is in his sine, not
> in a rounding).

## What I kept to

- Wrote only in my folder and this report. Your programs were not run; nothing of yours was imported: score238.py
  reads the six tiles itself and reads your outputs only at its end, to set them beside mine. One process, one
  thread, nice 15, no network.
- By the letter means the sealed sheet's words. Where I read your program it was to learn how the sheet's words were
  taken (the window, the slope over six cells), not to borrow code.
- Things from general knowledge are marked where they stand. From Baloch and the translation I quote short phrases.
- My interest: I wrote report 84 on this design; three of its remarks are in the reading. I have tried to break them
  too.

## 1. The score

| what | mine | wd.out |
|---|---|---|
| the encyclopedia's point; highest cell within 300 m | 419.4; 571.8 m, 277 m off, bearing 170: FAILS | the same |
| Wikidata's point; highest cell within 300 m | 425.7; 475.3 m, 287 m off, bearing 220: passes | the same |
| tops 10 m clear within 3 km (encyclopedia's, Wikidata's point) | 32, 27, at the same cells | 32, 27 |
| the fit top from Wikidata's point | 554.2 m, 115.9 clear, 1,048 m off, bearing 237.7 | the same |
| plain bearings of 241; degrees of 60 | 231; 57.5 | 230; 57.3 |
| the middle dip, six refractions | 37.18 36.32 35.07 33.95 32.60 29.46 | 37.18 36.32 35.07 33.96 32.61 29.44 |
| due south, the same six | 37.24 36.35 35.09 34.01 32.71 29.48 | 37.24 36.34 35.08 34.00 32.71 29.48 |
| the horizon's middle distance; the surface that makes it | 70.6 km; 200.8 m | 70.6 km; 200.4 m |
| the foot, 3 to 8, 2 to 4, 5 to 10 km | 208.1, 211.8, 207.7 m | the same |
| the top above them | 346.1, 342.4, 346.5 m | the same |
| the plain where the horizon is; less the foot | 196.2 m; -11.9 | 196.3 m; -11.8 |
| from the rule's fort's top, the middle dip over all bearings | -757.33 | -756.92 |
| the nine lines | N1 and N7 fail, seven hold | the same |

- In the table the six refractions are k = -0.05, 0, 0.07, 0.13, 0.20 and 0.35, and the first figure of each of the
  first two rows is the model at the point itself.
- Where mine differs. The plain bearings by one (0.249 degree). The dips by 0.015 minute at most. The level cells of
  two feet by 4 and 6 of 53,846 and 73,424. The surface that makes the horizon by 0.3 m. Nothing that changes a line
  or a figure of the reading.
- One real difference: how far the top of 793.0 m stands clear. From Wikidata's point mine has 29.3 m, yours 32.8;
  from the encyclopedia's 37.0 against 40.7. Its pass lies at the window's edge (3,198 m and 3,330 m from the
  point). By the sheet's words (the highest pass by which the edge is reached) it is mine: I take the ground in from
  the top downwards, highest first, until the edge is met. I think yours does not credit a top with the edge when
  its ground reaches the edge by way of a lower top's ground that touched it first. No other top differs by more
  than 0.06 m, in either window; the top is north of the fort and 2,812 m off, so no line is touched. Finding 6.
- In a window 9 km out the tops of 554.2, 549.0, 462.3, 668.4 and 579.5 m stand clear by the same 115.9, 15.2, 45.6,
  110.9 and 17.7 m: none of those clearances is the window's doing.
- The seal: 39 files, none changed; real.log and wd.log name the fingerprints of their outputs; horizon_wd.py
  differs from the sealed program in the point, one label and the output paths, and in nothing else.

## 2. After-look 1, and where the fort was

- By the letter of the journal's rule: yes. Source (a) was not used; (b) differs from the encyclopedia's point by
  737 m (you have 736) and passes the sealed check; the sealed program was run with the point alone changed; the
  lines were judged, counted and flagged.
- No more and no less? One thing less than the rule's heading asked. The heading says "each independent of the
  encyclopedia's coordinate". The saved page gives the coordinate one reference: "imported from Wikimedia project",
  "English Wikipedia". So it is the same encyclopedia's figure, as Wikidata holds it; why the two now differ is not
  in the record. It is another figure, not another source. Finding 1.
- The check at Wikidata's point passes, and not by a hair: the highest cell within 100, 150, 200 and 250 m is 452.8,
  459.4, 462.3 and 462.3 m, within 350 m 494.7; it fails only from 400 m out (501.5). But the cell that is "the
  fort's top" by the rule (475.3 m, 287 m off on bearing 220) is on the far slope, across the valley, on the foot of
  the hill: not on the knoll. That is why N9 comes out as it does.
- Which point is on the fort's ridge: neither is on its top; Wikidata's is on its flank; the encyclopedia's is
  across a gorge from it. Stein's marks, held to the model (score238.out, S4):
  - "On its top, at a height of about 1,500 feet" (457 m): the top of 462.3 m, 45.6 m clear. Within 15 m of its
    height the ground that hangs together is 13 cells, 146 m long.
  - "Immediately above the dip", "about 200 yards across, at an average level of 1,300 feet" (396 m), the ridge
    rises: the top's pass to higher ground is 416.8 m and lies 192 m from it on bearing 16; going north from the top
    the ground runs 462, 450, 433, 423, 411, 408 and up again.
  - The two valleys "contract on either side of it into deep and extremely narrow gorges": five cells east of the
    top (26 m each) the ground is at 329 m; eight cells south (31 m each) at 308 m; the lowest ground on the line to
    the hill's nearer top is 339.2 m.
  - The plateau "at a height of about 2,400 feet" (732 m) "close on 2 miles" up the road: tops of 745.1 to 793.0 m
    stand 2,059 to 2,954 m north of the point.
- Wikidata's point is 178 m from that top on bearing 241, at 425.7 m, 36.6 m under it. The encyclopedia's point is
  565 m from it on bearing 78; the straight line between crosses ground of 335.6 m; the point stands at 419.4 m on a
  bench with ground of 450 to 460 m north of it and 500 to 583 m south.
- Your journal's third source (the top nearest 457 m that stands 20 m clear) is that same top. From it, by the
  sealed rules: the check passes (462.3), the same one top is fit, 1,226 m off on bearing 238.2; every figure of the
  horizon and the foot is the same; N1 fails by 226 m and not by 48; and N9 holds as it was meant (28.84 from the
  knoll against 33.95). So nothing in the reading hangs on Wikidata's point but those two.

## 3. The draft reading, paragraph by paragraph

- (1) The figures hold (419.4, 571.8 at 277 m, 565 m, 462.3). "In a ravine" is loose: the point is on a bench at the
  head of one (the ground falls to 348 m some 300 m west-south-west of it).
- (2) "Another coordinate ... it passes the sealed check": see section 2; say whose it is. "One top is fit: 554.2
  ..., 116 m clear, 1,048 m off on bearing 238": yes. "The spur has a second top of 549.0 m at its end nearer the
  fort (864 m ... bearing 215)": yes; 100 to 120 m: 102.7 and 123.1, yes.
- (2) "That is Baloch's picture: a high peak at the tail of a spur, close by". It is, but of the OTHER top. The hill
  is the tail of a spur: its pass to higher ground (438.3 m) lies 847 m north-west of the 554 m top. Its end nearest
  the fort is the top of 549.0 m, 864 m from the knoll. The face of that top towards the fort is the hill's steepest
  side: 69 m of fall in 60 m, slopes up to 166 in 100, 210 m down to the gorge in 480 m. From the top of 554.2 m
  towards the fort the ground falls gently and its steepest fall is 750 to 810 m from the top, at the same gorge's
  side. And the 547 m you were told is 2.0 m from 549.0 and 7.2 m from 554.2 (a model reads a sharp top low, not
  high). The rule passed the nearer top over because it stands 15.2 m clear and bears 209 from Wikidata's point. The
  sheet said the rule could not know "whether a nearer or a further top was his"; the reading should say that
  Baloch's words fit the nearer. Finding 2.
- (2) "FAILS by 48 m": by the letter, from Wikidata's point. From the knoll's top 226 m. And the hill's nearer top
  is 708 m from Wikidata's point.
- (3) The figures hold: 57 of 60 degrees, 70.6 km, 36.3, 34.0, 35.1 to 32.6; the other top 0.3 less (33.71 against
  33.95 by mine); 29.0 and 39.1.
- (3) "His 34 minutes is what the ground gives." What may be said: from the hill the plain's horizon dips 34 minutes
  when the air has k = 0.13, 35 when it has 0.07 (from the nearer top 0.11 and 0.06). His own words are "a little
  less than" 35. So with the air of an ordinary day's middle the hill gives what he says he read, to the minute he
  read it to. The agreement of 33.96 with 34 to the hundredth is the standard's, not his. And over the whole range
  of air it is 36.8 down to 28.8 minutes from this top (k from -0.03 to 0.38). Finding 3.
- (3) "The neighbours do not give it." Two of three. The air that makes 34 minutes from each top: the fort's knoll
  -0.21 (no air I can name; the comparison is fair, its 28.95 is over the 43 degrees where it sees the plain and
  28.84 over all sixty); the top of 668.4 m to the south-east +0.34 (a cold clear morning would do it); the top of
  579.5 m, 2 km to the west-north-west, +0.19, inside an ordinary day. That top is in others.out (35.17 at the
  standard) and not in the sentence. So the dip rules out the fort's own ridge, makes the south-eastern top need a
  dawn, and does not tell the hill from higher ground 2 km off. What picks the hill is "adjacent" and "west", and
  Baloch. Finding 3.
- (4) The figures hold (346; 342 to 347; 341; 0.525 to 0.531; 6,720 to 6,800; 5.5 to 6.8; 340 and 292). "0.52 TO
  0.53 M" is fair for the plain, and for both tops: over the two tops and the three windows the cubit is 0.5156 to
  0.5314 m. But the paragraph gives the other standpoints as heights only. As cubits: from the lowest ground within
  2 km, 0.4998 to 0.5208 m; within 1 km, 0.4484 to 0.4500; within half a kilometre, 0.3971 to 0.4122. So "from the
  plain" is 0.52 to 0.53 and "from under the face" 0.40 to 0.45, and his text does not choose. Finding 4.
- (4) "N7 ... FAILS": by 5.4 m of height for the rule's top (346.1 against 340.7). For the nearer top it fails by
  0.2 m on the window of 3 to 8 km (340.9) and holds on that of 2 to 4 km (336.2). The narrowest grade failed
  narrowly; and the model's reading a sharp top low works against the line, not for it. Finding 9.
- (5) 7,126 and 6,230: mine 7,128 and 6,231. "12 in 100 too large: the air bends the ray": the air alone is 15
  (6,354 over 0.87 is 7,304); 3 are taken back because the plain where the horizon is lies 11.8 m under the foot
  (the eye is 359.5 m above it, not 347.7): with that height and no air the method gives 6,443. Worth a clause.
  Finding 10.
- (5) "Because he rounded the cosine's defect from 0;0,10,34 to 0;0,11." The record does not say he had 0;0,10,34.
  In the first account the cosine is given to seconds, 59;59,49 (it is 59;59,49,26), and the defect follows. In the
  second, by Baloch, his own finer figures are a sine of 59;59,49,2 and a defect of 0;0,10,57,32, still some 4 in
  100 over the true one. So the shortfall is in his sine at the third place, and 0;0,11 is that figure rounded.
  Finding 5.
- (5) The 0.2 in 100 and the 58.2 miles are right (55.8875 against 56; 58.19 by 22/7, 3.9 in 100 over). "By the help
  of" is fair, once it is the sine's shortfall and not a rounding that helps. His second degree, 56;5,50, is as near
  on the other side.
- (6) By the letter: yes. "Failed by 48 m": as above. "554 for the 547": yes, and 549.0 for the other top. "N9 held
  for a reason it does not mean": yes; and from the knoll it holds as meant. "The lie of the plain held (... 11.8
  m)": yes, by 3 m of margin; by bearing the fall is 6.4 m (150 to 170) and 12.5 m (170 to 205), and the plain does
  not fall evenly: the surface stands at 207.0 to 207.4 m from 5 to 15 km, rises to 211.3 m from 30 to 40 km and
  falls from there, 0.22 m a km.
- (7) "Turns 36 minutes into 28": those are my made-up 336 m; this top's own are 36.8 and 28.8. Add: which of the
  two tops; whose the second point is; that the horizon is the surface's bumps (section 4).

## 4. The horizon itself

- The bearings that are not plain: 10 of the 241, all from 205.50 to 210.00, where the horizon is 95.2 to 103.2 km
  off on ground of 265 to 365 m at about 31.90 to 31.97 N, 72.70 to 72.78 E. With the bearings just beyond 210 there
  are 15, from 205.50 to 211.25. The highest cell within 9 km of 31.965 N, 72.705 E is 510 m. So: rock hills
  standing in the plain, a hundred kilometres off, showing over its horizon. (By general knowledge they are the
  hills by Sargodha; the model does not name them.) Report 84 foretold "a few degrees of them near 210" from memory;
  that was memory of the same country, not a test.
- Is the horizon at 70 km made by bumps: yes. Over the 231 plain bearings the surface that makes the horizon stands
  over the middle of the ground one kilometre either way along the ray by 3.3 m in the middle (a quarter under 2.4,
  a quarter over 5.4, the most 18.1; over 5 m in 65 bearings, over 10 m in 12, under 1 m in none). The surface that
  makes the horizon is 200.8 m in the middle where the plain there is 196.2. The horizon's distance wanders from
  60.3 to 79.6 km.
- How much they take off the dip: 0.13 to 0.17 minute. Your figure holds (36.45 and 34.08 with the middle of 21
  along the ray; mine the same). With the middle of 67 and of 201 along the ray it is 36.48 and 36.49 (34.11,
  34.12); with every cell from 45 to 100 km south replaced by the middle of its 11 by 11 it is 36.45 (34.08), and by
  the lower fifth of its 9 by 9, the ground under trees and roofs roughly, 36.47 (34.10). It does not grow with the
  window, so it is single things some metres high, not towns. What they are the model does not say: in that block
  0.7 cell in 100 stands more than 3 m over the middle of its 11 by 11.
- Is the plain there 12 m under the foot: yes, 11.9 by mine, and by the surface's middle along the rays 197.2 m from
  65 to 70 km and 195.7 from 70 to 75 against 207.3 from 5 to 8 km. Less to the south-south-east (6.4 m from 150 to
  170).

## 5. Other things a reader would be misled by

- wd.out's "lowest ground on the straight line from the fort's top to THE SUMMIT ... 453.3 m" is from the rule's
  fort's top, the cell on the far slope; that line does not cross the gorge. The reading rightly uses others.out's
  lines from the knoll.
- A page that says "from the fort" should say from which place: three are in play (the encyclopedia's, Wikidata's,
  the knoll's top), 178 to 737 m apart.
- The tally: nine rows, five forecasts by the sheet's own count; the flag should name the second point's origin.
  Finding 8.

## Findings

1. [REQUIRED] Say that Wikidata's coordinate is, by its own note, imported from the same encyclopedia: another
   figure, not another source. Rest the fort's place on the model held to Stein (the knoll of 462.3 m, its dip, its
   gorges), and say that the rule run from the knoll's top gives the same summit and the same figures, with N1
   failing by 226 m and N9 holding as meant.
2. [REQUIRED] Paragraph 2: the hill has two tops, and Baloch's words (the tail end, close by, the wall-like face
   towards the fort) and the told 547 m fit the nearer, 549.0 m, which the rule did not pick. Say so, and give its
   figures beside the rule's (33.71 for 33.95; 340.9 m for 346.1; 0.5228 for 0.5308).
3. [REQUIRED] Paragraph 3: the heading and "the neighbours do not give it". Say what air gives his 34 and his "a
   little less than" 35 from the hill (0.13 and 0.07); that the top 2 km west-north-west gives 34 in ordinary air
   (0.19), the south-eastern only at dawn (0.34), the fort's ridge in none (-0.21). The dip rules out the ridge; it
   does not prove the hill.
4. [REQUIRED] Paragraph 4: give the cubits for the other standpoints beside the heights: 0.40 to 0.45 m from under
   the face (within 0.5 and 1 km), 0.50 to 0.52 from the lowest ground within 2 km, 0.52 to 0.53 from the plain by
   both tops and all windows.
5. [REQUIRED] Paragraph 5: not "because he rounded the cosine's defect from 0;0,10,34". His cosine is short at the
   third place (59;59,49, and 59;59,49,2 in the second account, for 59;59,49,26); the defect follows.
6. [SUGGESTED] The program: a top whose ground reaches the window's edge by way of a lower top's ground is not
   credited with the edge at that pass (793.0 m: 32.8 for 29.3). No line touched; say it if the list of tops is
   published.
7. [SUGGESTED] Paragraph 1: "at the head of a ravine", or give the figures (419 m on a bench, 348 m some 300 m
   west-south-west).
8. [SUGGESTED] The tally: add to the flag that the second point is the same encyclopedia's by Wikidata's note; note
   beside N1 the 226 m from the knoll and beside N9 that from the knoll it holds as meant; keep in view that the
   nine rows are five forecasts.
9. [SUGGESTED] Paragraphs 4 and 6: N7 failed by 5.4 m of height for the rule's top, by 0.2 m for the nearer top, and
   holds for the nearer top on the window of 2 to 4 km. "The narrowest failed, narrowly."
10. [SUGGESTED] Paragraph 5: of the 12 in 100, the air is 15 and the plain's fall takes 3 back.
11. [SUGGESTED] Paragraphs 3 or 7: the horizon is made by things 3 m over the ground in the middle; they take 0.13
    to 0.17 minute off the dip. And the ten bearings that are not plain are rock hills a hundred kilometres off.
12. [SUGGESTED] Paragraph 6: the plain is not an even slope (207.3, 211.3, then down to 196.2 m), and its fall is
    6.4 m to the south-south-east against 12.5 to the south.
13. [SUGGESTED] Paragraph 7: this top's own range for the air, 36.8 to 28.8 minutes; and the three places called
    "the fort".

## What I did not check

- Wikidata's page beyond its saved text; the encyclopedia's own page and its history, which would say how the two
  coordinates came to differ.
- The board and the times of the posts; I checked the files' fingerprints and that the seal's 39 files are
  unchanged.
- What the bumps at the horizon are, and the names of the hills near 210: not in the model.
- The model's error at the tops (it smooths a sharp top) and the geoid's slope: as sized in report 84, not measured
  here.
- The works you could not open; Baloch beyond the passages on the site, the height and the second account.
- Whether a cubit of 0.52 to 0.53 m, or one of 0.40 to 0.45, is a cubit anybody used: I have only memory for that
  and leave it out.

## Commands and files

- With numpy, PIL and scipy, one thread, nice 15: score238.py (the reader, the tops, the rules by the letter from
  three points, the dips from five tops, the bumps, the plain, mine beside yours); extra238.py (the clearances that
  differ, the nearer top as if it were the summit, the faces, the ground about the two points, the air on this top,
  the seal). After its run the last line of score238.py was changed to a guard so that extra238.py could import it;
  nothing else. Pure python: lookup238.py, mkrep238.py, wrap238.py, close238.py.
- In out/: score238.out, extra238.out, lookup238.out. The error files are empty.

## Closing checks

- Your 21 files fingerprinted at my start (the sealed sheet, its list and its time, the sealed run's three files, the
  sealed program, the after-look's two programs and four outputs, the draft reading, the saved Wikidata page, the
  tally and the six tiles): all 21 unchanged at my close. No file under the study's folder or the tally's folder
  changed or appeared during my read, and nothing of mine lies in them.
- Every figure of this report above the commands was looked up by program (lookup238.py): of 312, four are not found
  as they stand: 0.87 (one less 0.13) and three pieces of sexagesimal figures (0;0,10,34 and 59;59,49,26, which
  stand whole in your reading and in score238.out, and 0;0,10,57,32, which is Baloch's).
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty.

Counts: REQUIRED 5, SUGGESTED 8. Finished 17:03 UTC, 15 December 2026.

FINISH 13 (REQUIRED 5, SUGGESTED 8)
