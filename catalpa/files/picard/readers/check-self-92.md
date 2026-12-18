# check-self-92: the third look at Picard (the survey of 1740), scored by my own program; the draft reading attacked

START 03:03 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> Scored by my own program from data/c1744: with the angles the run uses, my network of the survey of 1740 is the
> run's to 0.00 toises in every line; T1 fails as you say (6.5 toises where 0 to 6 was asked; 7.5 by the two printed
> sides); the lines of items 1 and 5 and the fits of item 3 come out as the run's. The figures the reading stands on
> are in the scan as typed, and the rule for an unread fraction is harmless (an eighth of a toise on one line). The
> reading stands in its main sentence: at the triangle Clermont-mill-Coivrel the truth lies between his two routes.
> Three mends. (1) What the draft would say as its own was reckoned in 1718: Cassini de Thury writes (second part,
> p. 291, read in the scan) that Paris-Amiens is 92 toises under Picard and 51 under what "mon pere ... avoit
> deduite d'une des suites des Triangles de M. Picard, qui lui avoit paru preferable". So the 41 or 42 toises of the
> old books are Picard's own rejected route as the elder Cassini reckoned it, not an outside measure, and the page's
> sentence on them must change. (2) The sizes: the book says which is which. Its first part is reckoned on the base
> at Paris; a second base near Amiens gives Sourdon-Villersbretonneux 1.59 toises more, and the second part's list
> is at that base's size. Both are theirs. And Delambre is tied to Picard by his own side (0.998910), not by the
> dig: then he puts the chosen route -3.9 and the rejected +4.0, where the draft has -5.0 and +2.9. (3) The second
> base is given more than its due: it reaches the chain through three small triangles to a tree, where one minute of
> arc is 1 to 2 parts in 10,000, so it does not contradict the surveys. Coivrel's steeple is safer than the draft
> says: by Delambre's own bearings against the angles of 1740 it stood within 0.7 toise.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority. I ran no
  program of yours. My program reads data/c1744 with a reader of its own and solves their angles with a least
  squares of its own; Picard's networks and Delambre's tables are those of my reports 89 and 90; out/run.out is read
  at the end to set its figures beside mine.
- My interest. Report 90 struck "he chose the right route" and put "the weight on the rejected one", calling the
  cancellation at Sourdon "the less plain of two readings". The third look bears the cancellation out: the rejected
  route comes right at Sourdon because it is short before Coivrel and his chain is long after it. I was right that
  the mill was the fault in the second run's lines and wrong about where the weight lay.
- I avoid two words in my files; "[man]" stands for one of them in a quotation. Quotations are in plain letters.
- Pictures of scan pages are in my work folder only (six pages of the book of 1744); what I read in them is in
  out/scan245.out.

## 1. The run made again (your item 1)

- My reader: 12 pages, 82 triangles (59 in the second part's list, 23 in the first part's two series), 14 rows of
  the first part's tables; 79 triangles with three readable angles, 78 adding to 180 degrees within a minute, as the
  run has. (My pairing of printed sides by their names finds 44 pairs and 40 agreeing where the run has 47 and 44;
  the misses are the same lines, the starred 9713 among them.)
- Their network. With the 51 angles the run uses, mine is the run's to 0.00 toises in every line it takes from its
  network (leftovers 6.9 seconds root mean square). With the two triangles at Arvillers added (57 angles, 16
  stations, 6.8 seconds) the lines differ by 0.63 toises at most and Clermont-Sourdon is 18877.83 either way.
- T1: 18877.83 less 18871.3 is +6.53 toises: FAILS (asked 0 to 6), as in the run. By the two printed sides 11432.67
  and 10328.25 and the angle at Noyers: 18878.81, +7.51.
- Item 5, against Cassini's dig: the route he chose -2.2, -2.7, -0.9, -8.1, -5.0 by the survey of 1740 and -3.6,
  -5.5, -5.9, -10.3, -8.4 by Delambre with the mill put back; the route he rejected +5.8, +5.2, +7.0, -0.1, +3.0 and
  +4.3, +2.4, +2.0, -2.4, -0.5: the run's figures.
- Item 3: 1740 laid on Delambre's four with the size free fits to 3.3 toises with his signal and 1.1 with the mill;
  his signal left out lies 9.6 toises off toward 115 degrees; Coivrel left out 1.1 toises off; Picard laid on 1740
  without Sourdon fits to 0.6 toises and his Sourdon lies 7.0 toises off toward 139 degrees. All as the run.

## 2. The typing held to the scan (your item 2)

Read by me in pictures of the scan (out/scan245.out):

- Clermont-mill: 11669 1/3 and 11670 1/2 on p. 142, 11669 1/2 on p. 143: as typed.
- Mill-Coivrel 11175, no fraction: as typed. Clermont-Coivrel 11175 and a fraction whose lower figure I cannot tell
  either (a half is likeliest): the rule's 0.375 is within an eighth of a toise of a half, 0.1 part in 10,000.
- Coivrel-Sourdon 10672 1/2, Clermont-Noyers 11432 2/3, Noyers-Sourdon 10328 1/4 on p. 146: as typed.
- First part, p. 42: 11431,31, 10327,20, 11126,57 and 10028,50; p. 48: 11429,60, 10325,74, 10027,99: as typed.
- The starred figure is printed 9713 and a fraction; the triangle's own angles want about 9065. Rightly not judged.
- So the rule for an unread fraction is harmless here: it touches one line the reading uses, by 0.125 toise at most.
- By the way: on p. 143 the triangle with the mill of Rivecourt has "Saint Christophe 88 10 40" and adds to 179 d
  50'; it is not used.

## 3. Coivrel's steeple (your item 3)

- "To a toise or two" is safe, and the fit is the weaker way to it. In made-up trials of the same four points
  (extra245.py, X2), with each point 1.0 toise off, Coivrel left out is found 1.0 toise off in the middle and under
  2.0 at 19 in 20; with a steeple truly moved 6 toises it is found 6.0 off in the middle and never under 1.1 in 4000
  trials. So a fit of four points with the size free can say that one of them is not 6 toises off, if the others are
  good to a toise; it cannot say more than "within about 2".
- The direct test says more (X1). By Delambre's Table IV alone against the observed angles of 1740:
  - the triangle Coivrel-Sourdon-Arvillers: at Coivrel -5 seconds, at Sourdon +8, at Arvillers +3;
  - at Sourdon between Villers-Bretonneux and Coivrel: -3 (two angles of 1740, by Lihons);
  - at Clermont between Coivrel and Saint-Christophe: +25 observed, +6 corrected.
- Six toises across those lines would be 116, 108 and 111 seconds. The rays reach Coivrel from 147, 197 and 27
  degrees. Taken together they put the steeple of 1740 0.7 toise from Delambre's.
- So his "six toises" of 1821 is against his own Table IV as well as against these fits, and the reading may say
  "within a toise". It hangs on the steeples of Arvillers and Villers-Bretonneux being the same in both surveys; the
  two agree with each other. Finding 4.
- One thing the same angles show: Noyers is not the same point in the two surveys (the angles at and to Noyers
  differ by -99, +110 and -96 seconds). No line through Noyers should be set beside Delambre's. Finding 7.

## 4. The sizes (your item 4)

- "By every yardstick the truth lies between his two routes at the triangle": borne out. But two things in the way
  it is told want mending. Finding 2.
- Which size is theirs: the first part's pages say. The first series is reckoned "sur la base de Brie a Montlhery
  ... de 13108,32 toises" (p. 42). The next section verifies Sourdon-Villersbretonneux "par la mesure actuelle d'une
  base aux environs d'Amiens". By the second series that line is "plus petite de 1,59 toises qu'elle ne resulte du
  calcul fait sur la base mesuree" (p. 48), that is 10029.58 by the northern base; the second part's list has
  10029.50. The list stands +1.19, +1.02 and +1.00 parts in 10,000 over the first series on three lines: it is the
  first series' shape at the size of the base near Amiens. They themselves add 5,70 toises to the arc, which is 0.50
  of the whole misfit: the half.
- So "the size of its first part" and "the list" are their two measured bases, 1.1 parts apart (1.6 by the second
  series), and the triangle lies between the two, nearer the northern. Neither is "the long end". Taking the first
  part's size alone is not a fair reduction; giving both, as the range of 1740, is.
- The tie. For the survey of 1740 Cassini's dig is the right tie: it was made with their rods. For Delambre it is
  not. On the one line both have from Picard's own base, Brie-Montlhery, 1740 has 13108.32 and Delambre 13107.2:
  0.85 part more in 1740. Near Amiens their base gives Sourdon-Amiens 1.25 to 1.50 parts over his. Today's survey
  puts their toise at 1.94882 m at Paris and 1.94886 m near Amiens (1.1 and 0.9 parts under 1.949036). So the toises
  of 1740 are about a part shorter than Delambre's, or their lines a part long: either way Picard's toise against
  Delambre's is 0.998910 (his side over Picard's), not 0.999019.
- With each survey tied its own way the triangle's mean is: the route he chose -1.9 (1740 at its northern base),
  -3.0 and -4.1 (at its Paris base, first and second series), -3.9 (Delambre); the route he rejected +6.0, +4.9,
  +3.8, +4.0; all his angles +4.0, +2.9, +1.8, +2.0. So the chosen route is too long by 2 to 4 and the rejected too
  short by 4 to 6. The draft's -5.0 and +2.9 for Delambre are with the dig.
- T1 hangs on the same choice: 18877.83 is at the list's size; at the first series' size the same line is about 2
  toises less and the forecast would hold. It fails as worded. Finding 6.

## 5. His own error after Coivrel (your item 5)

- "The same by either route": true by construction. His Q network over his H network is +7.94 parts in 10,000 on
  each of the five northern lines, so any difference between two of them is the same in both. It is worth one
  clause, as a fact of his triangles; it is not a second witness. Finding 5.
- The step: 6.1 parts in 10,000 by 1740 and 5.3 by Delambre, 6.6 and 5.7 toises on 10,672. Made again.
- The place is not shown; only that the step is too long. What his print adds: Sourdon is reached from Coivrel
  through the tree M. Triangle XI gives L-M from K-L; triangle XII gives L-N from L-M by two angles, one at the tree
  (60 d 38') and one at Sourdon to the tree (29 d 28' 20"). His second base holds L-M. So by his own figures the
  step falls in triangle XII, if the base is believed. One minute at Sourdon changes L-N by 5.1 parts and one minute
  at the tree by 1.6: the step is 62 to 71 seconds at Sourdon or 194 to 224 at the tree. The tree stood 12268 toises
  from Sourdon, where a metre across is 9 seconds.
- Which of his observed angles there disagree with the later bearings: none can be tried. His observed angles
  between Coivrel and Sourdon are IKL, LKM, KML, LMN and MNL; all but the first have the tree in them, and he took
  none at Coivrel. What can be tried is what he concluded: his angle at Coivrel between Clermont and Sourdon, 119 d
  32' 40", is +23 seconds from Delambre's Table IV and +9 from the observed angles of 1740.

## 6. Items 6 and 7 and the sentence for the page (your item 6)

- It stands where report 90 struck: the new sentence does not say that he chose the right route, and the figures
  bear "between" by both surveys. With the ties of section 4 one could say a little more than "not sharp enough to
  say nearer which": the chosen route is the nearer by 1740 at two of its three sizes (1.9 against 6.0, 3.0 against
  4.9; at the second series' size 4.1 against 3.8), and Delambre has them level (3.9 against 4.0). Finding 8.
- The second base is given a little more than its due. The draft sets the surveys' 2 to 5 parts against the base's
  own length ("0.8 to 2 toises out") and cannot say whether the measure could be so far out. It need not be. The
  base reaches the chain at the side L-M through three small triangles of two angles each, with the tree M at a
  corner 4187 toises from the base, where a metre across is 25 seconds. One minute in each of his five angles there
  changes M-L by +0.3, +1.2, +1.1, +1.9 and +1.0 parts in 10,000. So the base says the chosen route is right at L-M
  to 0.7 part with a doubt of 2 or 3, and that does not contradict surveys that say -1.9 to -4.1. It still speaks
  against the rejected route (-7.3). Finding 3.
- "Had he taken the rejected route his sum would have been 28 toises shorter": the arithmetic is right (my own: his
  Q network 78906.6, his H network 78878.2, 28.4 less, with Sourdon-Amiens held to his 18 d 55'). As a sentence
  about him it breaks your rule; as arithmetic on his print it can be said: "by the triangles he rejected his sum
  comes to 28 toises less". But see section 7: that reckoning was made in 1718.

## 7. Whose findings (your item 7)

- Cassini de Thury, second part, p. 291, chapter four, "Comparaison de la nouvelle Meridienne avec l'ancienne" (PDF
  page 305, read by me in the scan): Paris to Amiens "plus petite de 92 toises, que M. Picard ne l'avoit determinee,
  & plus courte de 51 toises, que mon pere ne l'avoit deduite d'une des suites des Triangles de M. Picard, qui lui
  avoit paru preferable a celle que cet [man] avoit adoptee."
- So, by the son's word, the elder Cassini's figure of 1718 was Picard's own other series of triangles. Three things
  follow. The reckoning "his sum by the route he rejected" is not new: it was made in 1718 and came to 41 toises
  less (92 less 51; 42 by the first part's 96 less 54), where the least squares of his rejected route's angles gives
  28.4. I have not found how the elder Cassini reckoned, and cannot account for the 13 toises between. The "42
  toises" that the editors of 1740 report, and that the page tells as what "the old books knew" of his excess, are
  then not a later measure of his line at all. And the editors' remark that Cassini's measure "s'accorde avec
  quelques triangles que M. Picard avoit rejettes" says the same thing. Finding 1.
- Where he sets his figures beside Picard's, as far as a search of the machine text for the name shows (a search is
  not a reading): the Discours preliminaire (the base five to six toises too long; p. 24); the first part, pp. 37
  and 38 (the dig; Brie-Montlhery), about p. 40 (the mill of Villejuif; the second base) and p. 51 (the 96 and 54;
  Sourdon-Amiens thirty toises too long); the second part, p. 291. I found no table of his northern sides beside
  Picard's.
- Not claimed as yours and in the old books: nothing else that I can find. That the truth lies between the two
  routes at the mill, I did not find in the pages I saw.

## Findings

1. [REQUIRED] The sum by the rejected route was reckoned in 1718, by Cassini de Thury's own word (second part, p.
   291). Give it to him in the reading; tell your 28.4 beside his 41 or 42 and say the difference is not accounted
   for; drop "had he taken ... would have". And mend the page: "in 1718 it already stood 42 toises under Picard" and
   "Cassini had said 42" tell as a later measure what was Picard's own rejected triangles.
2. [REQUIRED] The sizes. Tell what the first part's pages say: two measured bases, the list at the northern one's
   size, the first part at the Paris one's, 1.1 to 1.6 parts apart, and their own half-way correction. Tie Delambre
   by his own side (0.998910): -3.9 and +4.0 for -5.0 and +2.9. The ranges become 2 to 4 too long and 4 to 6 too
   short.
3. [REQUIRED] The second base: say that it bears on the route only through three small triangles to a tree, where a
   minute of arc is 1 to 2 parts in 10,000, so that it and the later surveys do not contradict each other; it still
   speaks against the rejected route.
4. [SUGGESTED] Coivrel: give the direct test (Delambre's Table IV against the angles of 1740: -5, +8, +3 seconds in
   the triangle with Sourdon and Arvillers; 0.7 toise by three rays) in place of, or beside, the fit.
5. [SUGGESTED] "The same by either route": say that it is so by construction. And say of the place only what is
   shown: the step is too long; by his print it falls in triangle XII if his base is believed; 62 to 71 seconds at
   Sourdon would make it; no observed angle of his there can be tried.
6. [SUGGESTED] T1: say that it fails at the list's size and would hold at the first series' size, as a look after.
7. [SUGGESTED] Under "Open, and against me": Noyers is not the same point in the two surveys.
8. [SUGGESTED] "Nearer which": with each survey tied its own way the chosen route is the nearer by 1740 and level by
   Delambre; say so if you wish, with the sizes beside it.
9. [SUGGESTED] For the record of the typing: the starred 9713 is printed so; "88 10 40" on p. 143 does not close its
   triangle.

## What I did not check

- The typing as a whole: I read in the scan the figures named in section 2 and no others. The first part's angles
  (f055, f061) are taken as typed.
- How the elder Cassini reckoned in 1718; his book is not among your files.
- Chapter four of the second part beyond its first paragraph in the scan; the rest by the machine text only.
- Whether the mill of 1740 is Picard's mill; whether Arvillers' and Villers-Bretonneux's steeples are the same in
  1740 and in 1792, beyond their agreeing with each other.
- Your programs line by line (third.py, scale.py, mill.py, routes_sum.py): I made their figures again instead.

## Commands and files

In my folder s245 (each run as one process, one thread, low priority, with the isolated interpreter of the plotting
environment):

- score245.py -> out/score245.out (P the reader, the print held to itself, their network; T1; L the lines; F the
  fits; G Coivrel by angles; S the sizes; H his triangle XII, his second base, his sum by each route). It borrows my
  score243.py and score242.py.
- extra245.py -> out/extra245.out (X1 Coivrel by Table IV alone; X2 what a fit of four can say; X3 his concluded
  angle at Coivrel; X4 the tie of his second base; X5 the triangle by each yardstick tied its own way).
- scan245.py -> out/scan245.out: a record of what I read in the pictures of the scan.
- mkrep245.py, wrap245.py, lookup245.py, close245.py: this report.
- start245.sha, start245.time: the fingerprints of your 59 files at my start.
- Read beside them, as data: the machine text and six pages of the scan of the book of 1744; your SEEN.md, the
  sheet, the run and its after-look.

## Closing checks

- The 59 files of yours that I fingerprinted at my start (the sheet's five files, SEEN.md, the two programs, the
  data and its two outputs, the twelve data pages, the typed pages with their comparison and decisions, the run's
  two outputs, the after-look and its output, the draft reading, and the two replays of the second run with their
  outputs): all 59 unchanged at my close. Nothing under the third look's folder changed or appeared during my
  read. Thirteen files changed or appeared elsewhere under your folders (the page's pictures and their program,
  notes and cuts of the first two studies); I opened none of them. Nothing of mine lies in your folders.
- Every figure of this report above the commands was looked up by program (lookup245.py): of 214, ten are not
  found as they stand: eight figures written with the print's comma (they are in out/scan245.out) and the two
  values of the fraction rule (0.375 in your program, and 0.125, its distance from a half).
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty; the pictures of scan pages and the book's machine text
  as I laid it out are in work/ only.

Counts: REQUIRED 3, SUGGESTED 6. Finished 03:19 UTC, 16 December 2026.

FINISH 9 (REQUIRED 3, SUGGESTED 6)
