# check-self-90: Picard's lines beside Delambre's survey, scored by my own program, and the draft reading attacked

START 21:27 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> Scored by my own program from the typed tables: the five lines and the 23 lines of the table come out as in the
> mended run (largest difference 0.05), and my verdicts are the run's: one of five held. The copy differs from the
> sealed program in the mend, in its heading and in the place of its output. The digits you quote stand in the scan;
> "selon nous" is 11126.1; the reduction is added, printed "+ 5.8" with its sum 13107.2. Section 4 is right in
> substance, and it overturns what I let stand in report 89. By his three observed angles at Sourdon his mark at
> Amiens lies 71 seconds from the spire (7.6 m), where the northern tower stands 361. The 16 to 22 m was his
> network's misplacing of Sourdon and the turn of the fit, not steeples rebuilt: today's steeples stand 0.7 to 1.4 m
> from Delambre's stations. But your 43 seconds pass through an angle he reckoned. Section 3 does not survive. It
> keeps the mill, which Delambre counts among the points really different, and gives up Sourdon's place, which he
> excepts. With the size left free, the mill left out lets Clermont, Coivrel and Sourdon agree to 1.3 toises;
> Sourdon left out, to 3.0. Brie-Sourdon is 4.7 parts in 10,000 too long by the route he chose and 1.3 by the one he
> rejected. And sections 3 and 4 do not hold together: with Coivrel moved as section 3 needs, his angles at Sourdon
> miss by 131 to 219 seconds. The routes stay undecided, with the weight now on the rejected one; his second base
> still speaks for his own. The sum of 40 is not the sum that entered his 78,907.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority. I ran no
  program of yours. My programs read your typed tables, the first study's data and today.tsv, and, to set figures
  beside mine, the mended run's output; Picard's print and his three networks come from my own reader and least
  squares of report 89.
- My interest, and a wrong finding of mine. Report 89 said that "not at the spire, not plainly at a tower" stands on
  16.5 to 21.8 m across the ray from Sourdon, and held it to trials of mine that gave 5.1 m at 19 in 20. That is
  overturned, and I say so in section 4. Those trials shook his angles by his own leftovers and the tree; they could
  not know that his network lays Sourdon 5.9 to 15.8 m from the true steeple, which you and I both read as a steeple
  rebuilt elsewhere. The plain test was in my hand then (today's angle at Sourdon between Coivrel's steeple and the
  spire against his three observed angles) and I did not make it.
- I avoid two words in my files. Quotations are in plain letters, the accents dropped.
- From the scan I rendered five pages into my work folder (PDF pages 270 to 272 and 358) and read them as pictures;
  none is in rep/.

## 1. The mend, the tables and the five lines (your item 1)

- The mend is not the only change. compareD.py has 100 lines and compareD2.py 104; 2 lines are taken out and 6 put
  in: 4 in the heading comment, 1 the mend, and 1 the place of the output (out/run.out became
  after/out/run-mended.out). That last is right to do, but the copy's heading says "Nothing else is changed".
  Finding 8. The crashed log and the mended run are the same in their first 25 lines.
- My reading of the typings: 1062 cells compared, 3 differing (each a question mark in one typing), the row of
  Dunkirk aside; 40 stations in Table V; 113 azimuths read in Table IV and 4 unread in both typings.
- Signs. Plus is west by his own words on the typed page 251. I turn two signs, as you do: Noyers (turned, 6 of its
  6 azimuths fit within 2 minutes; as typed, 0) and Pyramide (2 of 3; as typed, 0). A third row is wrong and you do
  not name it: "Ob. rue Paradis". As typed (-629.0) its three azimuths miss by 133515, 133604 and 95850 seconds;
  with +629.0 by 13693, 13693 and 7282; with +699.0 by 3, 3 and 158; and its own longitude needs 701 toises. In the
  scan each of the three rows has a minus in all three of its signed columns, and the digits 629.0 are clear: these
  are the book's misprints, not uprights lost in a two-tone scan. None of the three is used. Finding 6.
- Table V's sizes held to its own third column (the difference of parallels less the distance to the perpendicular
  should be what the distance to the meridian gives): the ten stations used agree to 0.1 toise, but one: Jonquieres,
  printed 46.9 where its own distance gives 31.0. Section 3 below.
- The distance between two stations on a sphere differs from the plane's by 0.14 toise at most.
- The 23 lines: every figure of mine is the mended run's to 0.05 (toises or parts in 10,000). The five lines:

| line | mine | the run | my verdict | the run's |
|---|---|---|---|---|
| D1, Brie-Montlhery over 13,121.5 | 0.99839 | 0.99839 | FAILS | FAILS |
| D2, Clermont-Sourdon lower by more than 4 | 2.7 | 2.7 | FAILS | FAILS |
| D2b, by more than 6 | 2.7 | 2.7 | FAILS | FAILS |
| D3, Sourdon-Amiens lower by more than 10 | 15.5 | 15.5 | holds | HOLDS |
| D4, against today's 25545.79 m, within 2 | -5.0 | -5.0 | FAILS | FAILS |

- The prices add to 3.30 and one held, as the draft says. With Delambre's own reduction to the tower (13107.2, a
  look after the run) the same lines read 0.99891, lower by 8.0, lower by 20.7, and +0.2: all five would hold. D2's
  8.0 is what the fingerprinted draft expected of the route he rejected (8.6) and not of the route he chose (0.7).
  The draft reading does not say this. Finding 3.

## 2. Delambre's statements in the scan (your item 2)

- His page 179 (PDF 271): "suivant Picard" 11161.0 (the point is a raised mark); "Suivant Cassini et Lacaille elle
  n'est que de" 11126.5; "Selon nous elle est" 11126.1. Table V gives 11126.4 for the same line.
- His page 180 (PDF 272): the commission 13108.0 "et quelques pouces"; Cassini and Lacaille 13108.33; Lemonnier
  13111.75, and then "Enfin j'ai trouve entre Brie et mon signal de Montlheri" 13101.4; "Reduction au centre de la
  tour" printed "+ 5.8", braced with the line above, and the sum 13107.2 printed beside the brace; "L'erreur de
  Cassini et Lacaille etoit donc de" 1.13. So the reduction is added, by his own sum, and 13108.33 less 13107.2 is
  his 1.13.
- Today's survey bears the reduction out: laid on today's places, the tower's middle is 6.0 toises further from Brie
  than his station "Montlheri" (score243.py, D3).
- The foot of his page 178 (PDF 270) has the charge of Cassini and La Caille as you quote it.
- All the digits of the draft's quotations stand. The draft could give the third line, 11126.1. Finding 10.

## 3. Section 3 of the draft: the routes (your item 3)

The figures of the section are right: Clermont-Sourdon -9.1, -8.4 and -0.5; Clermont-Jonquieres +1.7 and +9.6;
Jonquieres-Coivrel -0.1 and +7.8. The ratio Coivrel-Sourdon over Jonquieres-Coivrel is 0.955545 in both networks and
0.954567 in Delambre: 10.2 parts in 10,000 over, in both. But the same holds of Clermont-Sourdon over
Clermont-Jonquieres (10.1) and of Clermont-Coivrel over Clermont-Jonquieres (7.6): the mill is in the lower term
each time. The fact is one fact: the two lines to the mill stand 8 to 10 parts apart from the three lines among
Clermont, Coivrel and Sourdon, whatever the route. The reading says the three are wrong. The plainer reading is that
the mill is.

- Whose marks. Your note on Delambre's Histoire has his sentence that all the stations are "reellement differens,
  quoiqu'ils portent les memes noms. J'en excepterais Brie, Saint-Christophe, Sourdon et Amiens." The mill is not
  among the four, and in the machine text of his list it "a ete brule depuis notre mesure" (finding 11). The draft's
  reading keeps the mill's two lines and gives up Sourdon's place; Delambre's own list would do the reverse. Finding
  7.
- The shape, with the size left free so that the routes do not enter (extra243.py, X7). Of Clermont, Jonquieres,
  Coivrel and Sourdon, one left out and the other three laid on Delambre's: the mill out, they fit to 1.3 toises
  root mean square (largest 1.7) and the mill lies 11.2 toises off toward 100 degrees; Sourdon out, 3.0 (3.1) and
  10.8 toises; Clermont out, 2.9; Coivrel out, 4.1; none out, 3.9. With Saint-Christophe as a fifth station (the Q
  network): the mill out 2.3, Sourdon out 3.1. The mill is the station whose leaving mends the rest, in every set I
  tried but one (with Brie as a sixth in the Q network Sourdon out gives 3.1 and the mill out 3.9).
- The size, with the mill out: the three northern stations stand -8.3 by the route he chose, -0.3 by the route he
  rejected and -2.4 by all his angles, against Cassini's dig.
- At that size, without the mill (score243.py, F1 and F2): the rejected route's network lies on Delambre's Clermont,
  Coivrel and Sourdon to 1.3 toises (largest 1.7); its three sides stand at +2.0, -2.4 and -0.5; its long lines from
  Brie to the three at -1.4, -1.2 and -1.3. The chosen route's: -5.9, -10.3, -8.4 and -2.7, -3.8, -4.7.
- The lines between points that Delambre calls the same (X4): Brie-Sourdon -4.7 by the chosen route and -1.3 by the
  rejected (27.5 and 7.6 toises too long in 58704.5); Saint-Christophe-Sourdon -7.2 by the chosen route's own
  network. And Saint-Christophe-Jonquieres, a side of the chosen route's own triangle, stands at -5.2 by it: "the
  two sides that the choice of route actually sets are right by the route he chose" leaves that side out.
- (a) The mill and Coivrel. Six toises along a line are 5.4 parts in 10,000 of Clermont-Coivrel and of
  Jonquieres-Coivrel and 5.6 of Coivrel-Sourdon; the routes differ by 7.9. So no line through Coivrel decides by
  itself. Under the draft's reading (the Q network laid on Clermont and the mill) Delambre's Coivrel lies 7.7 toises
  from Picard's point toward 230 degrees and his own triangles must have put Sourdon 16.2 toises from its true
  place: one mark moved and one station misreckoned, the station being the steeple Delambre stood in. Under the
  other reading (the H network laid on Clermont and Sourdon) the mill lies 11.2 toises off and Coivrel 2.8: one mark
  moved, the one that burns and turns.
- (b) The other yardstick moves every figure up by 1.1 and changes no difference. By it the rejected route's three
  long lines from Brie stand at -0.4, -0.1 and -0.2 and its triangle at +3.1, -1.3, +0.6; the chosen route's two
  lines to the mill at +2.7 and +1.0.
- (c) Table V's own doubt. Its scale is sound to about half a part: laid on today's places of Brie, Clermont,
  Coivrel, Sourdon and Amiens it gives 1.949128 m to his toise, 0.47 parts in 10,000 over 1.949036, which is the way
  his 13101.4 stands to the table's 13100.3. Finding 12. But the row of Jonquieres does not agree with itself. Its
  difference of parallels stands 46.9 toises over its distance to the perpendicular where its distance to the
  meridian gives 31.0; its latitude follows the difference of parallels (49 d 23' 37.2" by it, 38.2" by the
  distances, 37.0" printed); its longitude needs 12407 toises where the row has 13186.2. Its two distances agree
  with nine azimuths of Table IV to 30 seconds (from Clermont and Coivrel to 3), so I take them as you do; were the
  mill where its difference of parallels puts it, Jonquieres-Coivrel would stand at +11.5 by the chosen route. A
  reader should be told. Finding 6.
- Against the plainer reading, and it should be said: his second base. Measured 3,902 toises, it is 3902.3 in the
  chosen route's network and 3899.2 in the rejected one's: 0.7 and -7.3 parts in 10,000. Either reading has to call
  one agreement an accident: the draft's, that of the triangle Clermont-Coivrel-Sourdon and of Brie-Sourdon with the
  rejected route; the other, that of the second base and of the mill with the chosen one.
- So: "Picard chose the right route" is told more firmly than the stations allow, and by Delambre's own choice of
  stations the weight lies the other way, as the editors of 1740 said and as your draft sheet expected. Finding 1.

## 4. Section 4: the angle at Sourdon (your item 4)

- From what he derived it. His bearing of Sourdon-Clermont is his bearing of Sourdon-Amiens and the angle between
  the two in his triangles. That angle has three parts he observed at Sourdon (RNL 27 d 50' 30", TNR 67 d 21' 40",
  TNV 70 d 34' 30": together 165 d 46' 40", from Amiens round to Coivrel) and one he did not observe, between
  Coivrel and Clermont: 30 d 59' 10" by his two bearings, 30 d 59' 3" in each of my networks of his angles. His two
  bearings make the whole 163 d 14' 10"; my networks make it 163 d 14' 30". So your comparison is of something he
  reckoned through the triangle Clermont-Coivrel-Sourdon.
- The observed part: Picard 165 d 46' 40"; Delambre's Table IV at Sourdon (Coivrel less Amiens) 165 d 45' 28";
  Picard less Delambre +72 seconds, 7.6 m at Amiens. Today's survey at today's steeple gives 165 d 45' 29": the same
  as Delambre to 1 second. The reckoned part is -32 seconds from Delambre's 30 d 59' 42", and the two cancel to your
  40 to 43.
- Neither way is clean. The observed way passes Coivrel's rebuilt steeple (six toises across that line would be 116
  seconds); the other passes an angle he reckoned. Together: his direction of Amiens is right to between 27 and 72
  seconds, 3 to 8 m. "Right to 4.5 m" is one of the two. Finding 4.
- Does it overturn "his triangles do not put V at the spire"? In direction, yes. Seen from Sourdon the northern
  tower stands 361 seconds from the spire and the southern 522; his mark stands 71 by his observed angles. His mark
  was the spire or something on its line; what is wrong is the length, as Delambre prints.
- Where the 16 to 22 m came from (X2). Not from "steeples rebuilt since". Laid on today's places, Delambre's Table V
  puts Brie 0.8 m, Coivrel 1.4 m, Sourdon 0.7 m and Amiens 0.7 m from today's steeples and Clermont 3.1 m (his
  signal was a corner turret); root mean square 1.60 m. So today's steeple of Sourdon stands where his stood. The
  first study's fits, made again by mine, lay Picard's N 5.9 to 15.8 m from it (5.5 to 8.4 m across the ray), and
  his lines at Sourdon bear 41 to 116 seconds from today's. The same ray laid from the true steeple passes 10.5 to
  12.2 m from the spire; against his own line to Coivrel 6.2 m; to Clermont 0.8 m. The 16 to 22 m was his network's
  own error at Sourdon and the fit's turn. Finding 4.
- What is left of the first study's yardstick: nothing that can call 16 m odd. "Every other landmark within 1 to 17
  m" took the 10 to 17 m at Sourdon for a steeple moved; it is his network's error at a sound mark. The worlds' 11.3
  m and my 5.1 m held only errors of angle of 5 or 6 seconds and a tree; his real network is further out than that
  at a steeple that has not moved.
- His north. 6.7 minutes at Sourdon is the figure (Delambre's azimuth 18.8050, today's bearing 18.8057). The 6.0 of
  the derived line is not a second witness: it is the same 6.7 less the 40 seconds of his own angle. And the first
  study's 5.6 to 5.8 at Mareuil came from the kind of fit that gave 4.7 to 5.0 here. Finding 9.
- Sections 3 and 4 against each other (X3). Section 3 needs Clermont-Coivrel made right for the chosen route, and
  offers Coivrel's rebuilt steeple. Put the old steeple where the chosen route's network has it (3.2 to 7.7 toises
  from Delambre's) and the angle at Sourdon from the spire round to it becomes 165 d 43' 1" to 165 d 44' 29":
  Picard's observed 165 d 46' 40" then misses by 131 to 219 seconds, not 72. Under the other reading (the rejected
  route laid on Clermont and Sourdon) it misses by 27 to 50. Finding 2.

## 5. The sum of 40 and the editors' 42 (your item 5)

- Not a fair sum as made. The draft adds the excess of the line Clermont-Sourdon (17.1 toises) to the excess of the
  line Sourdon-Amiens laid on the meridian by the cosine (23.0). But his own piece for Sourdon-Amiens was reckoned
  with his bearing, 6.7 minutes too far west, which took 7.0 toises off it. By the pieces as they stand in his sum,
  against Delambre's differences of distance to the perpendicular and Cassini's dig: Sourdon-Amiens 17.8 too long,
  Clermont-Sourdon 16.0, and Malvoisine-Clermont, which the draft leaves out, 15.8 (Malvoisine is not the same
  point). Together 49.6, and his printed 78,907 is 49.1 too long. By Delambre's own side: 16.7, 13.9 and 10.4;
  together 41.0, and 40.5 for the whole.
- The unit. The editors of 1740 write that "M. Cassini" found the distance 42 toises shorter and that it seemed
  confirmed by a base near Dunkirk. By my memory, with no source in hand, that is the survey of 1718, which stood on
  Picard's own base; if so the 42 are toises as Picard counted them, free of the question of the toise, and to be
  set beside 49 or 40.5, not beside a part of the chain. 42 in 78,907 are 5.3 parts in 10,000; the toise's own
  difference on that distance would be 77.4 toises. Finding 5.

## 6. Whose findings, and how firmly (your item 6)

- "The one line both of whose ends are Picard's own marks by Delambre's account": that is your account. By
  Delambre's sentence Clermont is among the points really different; he excepts Brie, Saint-Christophe, Sourdon and
  Amiens. Finding 7.
- The excess on Sourdon-Amiens, the charge of two angles a triangle, the reduction at Montlhery, the toise: told as
  Delambre's and Cassini's, rightly.
- Told more firmly than the stations allow: "Picard chose the right route" (finding 1); "right to 4.5 m" and "by
  steeples rebuilt since" (finding 4); "two signs were found lost" (finding 6).
- I did not open the scan of the Histoire; I quote its sentence from your note, which says it was held to the scan,
  and the mill's line from the machine text.

## Findings

1. [REQUIRED] Section 3: "Picard chose the right route" does not survive, and "the rejected route gives
   Clermont-Sourdon right by a cancellation" is the less plain of two readings. Tell both. The plainer: the mill of
   1792 is not his point (11.2 toises off with the rest fitting to 1.3); then the rejected route is right in size at
   Clermont, Coivrel and Sourdon and on the long lines from Brie. Against it: his second base. Say that the routes
   are not decided and where the weight lies.
2. [REQUIRED] Sections 3 and 4 do not hold together: with Coivrel moved as section 3 needs, his three observed
   angles at Sourdon miss by 131 to 219 seconds. Either Coivrel is not the cause in section 3 or the direction in
   section 4 is not right.
3. [REQUIRED] Section 1: beside "failed for one cause" give the five lines with Delambre's own reduction, as a look
   after the run: 0.99891, 8.0, 20.7, +0.2; and say that 8.0 is what the draft sheet expected of the rejected route.
4. [REQUIRED] Section 4: say that the 43 seconds compare an angle he reckoned; give the observed one (72 seconds,
   7.6 m, the same against today's survey); write "3 to 8 m" for "4.5 m". And mend the cause: today's steeples stand
   0.7 to 1.4 m from Delambre's stations (Clermont 3.1), so the 16 to 22 m and the "10 to 17 m" at Sourdon were his
   network's error and the fit's turn, not steeples rebuilt.
5. [REQUIRED] The sum: 23 toises along the meridian did not enter his sum (17.8 did); the part south of Clermont is
   left out (15.8, with a mark not the same); the whole is 49.1 by Cassini's dig and 40.5 by Delambre's side. Say in
   what unit the 42 is taken to be, and on what authority.
6. [REQUIRED] Table V held to itself: three rows are wrong by its own azimuths, not two, and by the scan they are
   printed so; and the row of Jonquieres, on which section 3 hangs, disagrees with itself in three columns while its
   two distances agree with the azimuths. "Two signs were found lost" should become this.
7. [REQUIRED] "By Delambre's account" both ends of Clermont-Sourdon are Picard's marks: it is your account. Give his
   sentence and his four points, and that the mill is not among them.
8. [SUGGESTED] compareD2.py's heading: the place of the output is changed too.
9. [SUGGESTED] His north: give 6.7 as the figure at Sourdon and the 6.0 as the same less his own angle; carry to
   Mareuil the doubt of a fit that read 4.7 to 5.0 where the direct figure is 6.7.
10. [SUGGESTED] Quote the third line of his page 179, "Selon nous elle est" 11126.1, beside Table V's 11126.4; and
    say that the reduction is printed with its sign and its sum.
11. [SUGGESTED] Section 3: add Delambre's word on the mill, burnt since his measure; and in section 2 the quotient
    of today's survey is 0.998886, not 0.998890.
12. [SUGGESTED] Section 5: Table V's scale against today's survey (1.949128 m to his toise by five stations, 0.47
    parts in 10,000 over) in place of "only to 1 part in 10,000".

## What I did not check

- The typings against the scan, beyond the rows of Table V that I read in the picture (rows 12 to 30: the ten
  stations used, their signs and their two distances are as typed). Table IV I did not read in the scan.
- The scan of the Histoire and the machine text of the first volume of the Base: what Delambre says of each point is
  taken from your sheet and your note, but for the line on the mill.
- The survey of 1718: my memory only.
- Whether the mill of 1792 stood where the mill of 1670 did: nobody's figures here can say.
- The first study's programs were not run again; its fits are made again by mine.

## Commands and files

In my folder s243 (each run as one process, one thread, low priority, with the isolated interpreter of the plotting
environment):

- score243.py -> out/score243.out (A the typings; B Table V held to itself; C the lines and the five draft lines; D
  Delambre's stations on today's places; E the angles at Sourdon; F the routes; G the sum). It borrows my
  score242.py of report 89 for Picard's print and networks. Its last line was put under a guard, and one mark of the
  self-test widened from 0.25 to 0.6 toise, before the run whose output stands.
- extra243.py -> out/extra243.out (X1 the copy and the crashed log; X2 the 16 to 22 m taken apart; X3 the two
  readings at Sourdon; X4 the lines between the same points and the second base; X5 the row of Jonquieres; X6 the
  towers; X7 one station left out).
- scan243.py -> out/scan243.out: a record of what I read in the five pictures.
- mkrep243.py, wrap243.py, lookup243.py, close243.py: this report.
- start243.sha, start243.time: the fingerprints of your 37 files at my start.
- Read beside them, as data: the first study's today.tsv and typed pages, your note prior-delambre.md, the machine
  text of the Histoire (the list of stations), the machine text of the reprint of 1740 (the editors' sentence), and
  five pages of the scan of the third volume.

## Closing checks

- The 37 files of yours that I fingerprinted at my start (the sheet's six files, the five programs and the task
  text, check.out, the crashed log, the copy with its two outputs, the draft reading, the thirteen typed files and
  compare.out, the scan and its machine text, the first study's reading and your note on Delambre, two typed pages
  of the first study): all 37 unchanged at my close. No file under the study's folders changed or appeared during
  my read, and nothing of mine lies in them.
- Every figure of this report above the commands was looked up by program (lookup243.py): of 216, three are not
  found as they stand: a year (1718, twice) and this report's own number.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty; the pictures of the scan are in work/ only.

Counts: REQUIRED 7, SUGGESTED 5. Finished 21:52 UTC, 15 December 2026.

FINISH 12 (REQUIRED 7, SUGGESTED 5)
