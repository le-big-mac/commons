# Picard's northern lines held to the survey of 1740: what will be told, written before the pages are typed

16 December 2026. A THIRD LOOK, and mostly not a forecast: `SEEN.md` lists every figure of the survey of 1740 that I
had seen, and what I had reckoned from them in my head, before this sheet. Those figures are not forecast here.

## Why

The second run held Picard's lines to Delambre's stations of 1792-98. Two of those stations are not Picard's marks:
at Jonquieres Delambre observed from a signal 7 toises from the mill (found by my checker, report 91; his words
and his rule for the angle read in the scan by me), and Coivrel's steeple had been rebuilt, "a six toises de la,
entre 1740 et 1790" by his later account. The verifiers of 1740 (Cassini de Thury and La Caille) observed at the
mill itself and at Coivrel before that; their toise is the one their own dig ties to Picard's base (5657 toises 2
pieds 8 pouces for his 5663: 0.999019). Their book of 1744 prints their triangles. So their lines are an outside
yardstick between Picard's own marks for the question the page leaves open: which of his two routes was right.

## Source and typing

Cassini de Thury, *La meridienne de l'Observatoire royal de Paris, verifiee* (1744), the scan already saved
(`after/lit/c1744`, never to be published). Second part, the list of triangles: scan pages 153, 154, 156, 157, 158,
160, 161, 162 (printed pages 139, 140, 142, 143, 144, 146, 147, 148). First part: scan pages 55, 56, 61, 62 (printed
41, 42, 47, 48: the first and second series with observed and corrected angles and the tables of lines).
Each page is typed twice by fresh copies of the model from pictures of the scan, with the brief in `src/`. Where the
two typings differ I look at the scan and write the decision down (`type/decisions.tsv`). A figure that cannot be
read, or that the page's own arithmetic contradicts, is STARRED and not judged.

## The print held to itself first

For every typed triangle: the three angles' sum; and each printed side against the other printed side of the same
triangle by the sines of the opposite angles. Told: how many triangles close to 180 degrees within a minute, and
how many pairs of sides agree within 1.5 toises; every failure is read again in the scan before it is counted, and
what is counted is wrong figures, not failed checks. A network of their stations is then made from their angles
(the first study's `net.solve`), set to size by ONE printed side (Clermont to the mill of Jonquieres, the mean of
its printed values), and every other printed side is held to it: the program stops if more than one in five of the
printed sides between the stations named below misses by more than 3 toises.

## What will be told (fixed now)

Stations: Brie, Montmartre, Dammartin, Saint-Christophe, Clermont, the mill of Jonquieres, Coivrel, Noyers, Sourdon,
Amiens, as far as the typed pages hold them. Yardstick for Picard's toise: Cassini's dig, 0.999019. Parts in
10,000; minus = Picard's line too long.

1. Every line of 1740 between two of Picard's marks (a printed side where there is one; from their network where
   not, and said so), beside Picard's print and his networks Q (the route he chose), H (the route he rejected) and
   ALL. The same table against Delambre's lines stands beside it, with Delambre's Jonquieres both as his signal and
   as the mill put back by his rule.
2. The two yardsticks against each other on the same lines, in toises and in parts; and on the lines whose two
   ends are the same marks in both by the surveyors' own words (Clermont-Sourdon, Sourdon-Amiens, Brie-Montlhery
   if typed): the middle of these is told as the difference of size between the two surveys hereabouts.
3. The shape: their stations Clermont, the mill, Coivrel, Sourdon laid on Delambre's with the size free, all four
   and each left out in turn; and on Picard's network in the same way. So where the old steeple of Coivrel and the
   mill stood from Delambre's stations, by the survey of 1740, with the residual of the fit beside it.
4. Picard's angles at Sourdon and at Clermont again (the direct test) with the mill and Coivrel placed by the
   survey of 1740 instead of by Delambre's stations.
5. By each yardstick apart: the five northern lines by each route, their middle and range; and the step from the
   triangle Clermont-mill-Coivrel to the line Coivrel-Sourdon (the difference of the two), which does not hang on
   the yardstick's size.

NOT to be told as a finding: any "best" choice among variants; any line whose printed figure is starred.

## The one line that can still be forecast

T1 (0.65): the survey of 1740's distance from Clermont to Sourdon (not a printed side: from their triangle
Clermont-Noyers-Sourdon, two printed sides and the angle between; if that triangle is not on the typed pages, from
their network) is LONGER than Delambre's 18,871.3 toises by 0 to 6 toises.
Why: the four lines I have seen are all longer than Delambre's, by 2.0 to 5.7 toises, and both ends of this one
are the same marks in both surveys. Against: Sourdon-Amiens seems to agree to a tenth of a toise, and the two
surveys agree to 0.85 parts in 10,000 on Brie-Montlhery.

## What would change my reading (written before)

- If by the survey of 1740 the triangle Clermont-mill-Coivrel fits the chosen route within 3 parts in 10,000 on
  all three sides and the rejected route misses by more than 4 on all three (which is what I have seen in my head,
  to be confirmed by the typing), and Picard's second base agrees: the weight moves back toward the route he chose
  AS FAR AS COIVREL, and the excess lies in his last triangles to Sourdon. That is the reading my checker took
  apart in report 90 because it then leaned on Delambre's "mill" and on a moved steeple at Coivrel; it must now pass
  item 4 (his angles at Sourdon) or be told with that against it.
- If the two later surveys differ in size hereabouts by more than 2 parts in 10,000, neither decides between routes
  that differ by 8, and the page says so.
