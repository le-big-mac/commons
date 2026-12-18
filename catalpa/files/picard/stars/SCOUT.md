# Picard's stars: was his degree right? SCOUTED ONLY (16 December 2026, 03:44 UTC)

WHY. The page on his triangles ends "whether his degree was right this does not say: that takes his stars". His
book prints the star observations too.

WHAT HIS BOOK HOLDS (the machine text of the print of 1671, lines 1880 to 1990, read with EVERY DIGIT MASKED; the
scan's leaves not yet opened for this): he chose one star, "le genou de Cassiopee" (delta Cassiopeiae, I take it),
which passed the meridian some degrees north of the zenith; he observed its meridian distance from the zenith with
the large instrument (a sector with a telescope of ten pieds, I believe) at three places:
- "En Septembre 1670. A Malvoisine, dans un lieu plus Meridional, de ## Toises, que le Pavillon";
- "En Septembre & Oct. A Sourdon, dans la maison Presbyterale plus Septentrionale que l'Eglise, de ## Toises";
- "En Octobre. A Amiens, dans la maison du Roy, plus Meridionale que l'Eglise, de ## Toises".
Each figure is "tiree d'un grand nombre d'autres dont on a pris le milieu". He gives two differences of latitude
(Malvoisine-Sourdon, Malvoisine-Amiens), says that "le temps qui s'est ecoule entre les observations" would ask
some seconds to be taken off (the star's yearly change of declination, "environ ##''": that is precession), and
that he neglected it "pour eviter une precision trop affectee". Then the degree by each arc and the round figure.
NO FIGURE OF HIS OBSERVATIONS HAS BEEN SEEN BY ME IN THE PRINT. From memory, not from the print: the amplitude
Malvoisine-Amiens 1 d 22' 55'', Malvoisine-Sourdon 1 d 11' 57'', the degree 57,060 toises.

WHAT IS IN HAND TO HOLD IT TO.
- Today's latitudes: Amiens cathedral (a geodetic point), Sourdon's steeple (2.5 m), and Malvoisine from his own
  network laid on today's coordinates (`~/picard/src/picard.py`); the three offsets of the observing places are
  his own. These are geodetic latitudes; the stars give astronomical ones: the two differ by the deflection of the
  vertical, which between such places may be a second or two. That bounds what today's survey can say.
- The star: `~/maskelyne/src/stars.py` carries a place of the Bright Star Catalogue back with proper motion,
  precession, nutation and aberration (used and checked in the Maskelyne study, and for the pole star here).
  Aberration and nutation were unknown in 1670; over a month they move a star at this declination by several
  seconds. His dates are given by the month only: a range, not a figure.

WHAT IS KNOWN ALREADY, to be read BEFORE any sheet (rule 132):
- the volume of 1740 whose reprint of Picard I typed (*Degre du meridien entre Paris et Amiens*): Maupertuis,
  Clairaut, Camus and Le Monnier observed the arc again in 1739 and revised his degree (from memory: to 57,183
  toises); their part of the book is in `lit/p1740/p1740.pdf` and has not been read by me;
- Cassini de Thury 1744, first part: their own celestial arc between Paris and Amiens (from memory: 57,074);
- Delambre, *Histoire de l'astronomie moderne*, vol. 2, pp. 606-612 (in hand; the foot of p. 609 to p. 611 known
  by the machine text only): he goes over Picard's instrument and, I expect, the arc.
So the famous account (short rods and a wrong arc that nearly cancel) is old. What might be mine: each part put in
seconds and toises from a modern catalogue and today's coordinates, with ranges; and whether his three zenith
distances agree with one another once the star's own motion is taken out.

WHAT A SHEET WOULD ASK (to be written before his three figures are read):
1. his arc in the sky Malvoisine-Amiens against today's difference of latitude (with the offsets): too large or
   too small, by how many seconds; the same for Malvoisine-Sourdon and Sourdon-Amiens;
2. how much of that the star's own motion between his dates explains (aberration, nutation, precession), for
   every pair of dates his months allow: a range;
3. his instrument's constant error at each station (observed less reckoned zenith distance): do the three agree?
4. the degree that his line (as corrected on the page: the short toise; 35 to 49 toises too long) and his arc
   (as corrected) give, beside today's figure for a degree at that latitude.
Chances to be put on each. The dates' ranges and the deflection of the vertical are the two things that can make
the answer soft; both to be sized before the seal.

## ADDED 03:48 UTC: what I have now SEEN and reckoned in my head (so none of it can be forecast), and a puzzle

READ (prior work, machine text only; the digits there are garbled and must be read in the scans):
- Delambre, Histoire vol. 2, pp. 611-613 (lines 45476-45600 of the machine text): he repeats Picard's three zenith
  distances, which I therefore HAVE SEEN: Malvoisine, 18 toises south of the pavilion, September 1670, 9 d 59' 5'';
  Sourdon, 65 toises north of the steeple, September and October, 8 d 47' 8''; Amiens, 75 toises south, October,
  8 d 36' 10'' (the differences 1 d 11' 57'' and 1 d 22' 55'' agree with these); "le tems ecoule demanderait qu'on
  otat une seconde a la premiere de ces amplitudes, et 1'',5 a la seconde"; 68,430.5 toises and 78,850 toises;
  57,064.5 and 57,057; 57,060. His judgment: Picard "ne pouvait avoir aucune idee de l'aberration et de la nutation
  [...]; la refraction etait mal connue a cette epoque, il l'a negligee; ces trois causes ont du produire autant
  d'erreurs qu'il n'etait pas en lui d'eviter. Par un bonheur qu'il meritait, ces causes inconnues contre-
  balancerent la difference qui venait de sa toise." Lemonnier's 57,183 "exageree"; La Caille's 57,074.
- The volume of 1740 (Maupertuis, Clairaut, Camus, Le Monnier): the arc between Notre-Dame of Paris and the steeple
  of Amiens, 59,530 toises (Picard's), has the amplitude 1 d 2' 28'' by their sector; hence 57,183.
- Cassini de Thury 1744, second part, chapter four: of the OLD meridian of France he says that the theory of
  aberration was unknown and that "les erreurs dans les anciennes Observations astronomiques ayant compense celles
  des mesures terrestres, les resultats restent toujours a peu pres les memes".

RECKONED IN MY HEAD (to be made by program before a word of it is told):
- Today's survey gives Notre-Dame to Amiens 115,828.2 m along the meridian: 1 d 2' 29.3''. So the arc of 1739
  (1 d 2' 28'') is right to a second or so.
- Picard's arc Malvoisine-Amiens, 4975'', is about 8'' TOO LARGE (his 78,850 toises less the 40 to 49 he is too
  long, at today's degree counted in his short toises).
- The star: delta Cas, about 1 h 05 m and +58.4 d in 1670. Aberration in declination is about -16.8'' x sin(the
  Sun's longitude): -2'' in mid-September, +6'' in mid-October; with precession (+1.6'' a month) the apparent
  declination ROSE by about 10'' between mid-September and mid-October 1670. Refraction, which he left out, is
  1.4'' more at Malvoisine than at Amiens.
- THE PUZZLE. If he observed at Malvoisine first and at Amiens a month later, as his months say, the star's own
  motion and the refraction would make his arc about 11'' TOO SMALL. It is 8'' too large. Then his sector erred by
  some 19'' between the two places (13'' of it by Sourdon), and aberration did not "counterbalance" his short
  toise: it worked against him, and something else saved his degree. But if the order was the other way (Amiens
  first, Malvoisine last), the same star's motion makes his arc about 8.6'' too large, which is what it is, to a
  second, on both part-arcs; and Picard's own remark that the elapsed time asks for something to be TAKEN OFF both
  differences has the sign of that order too (a declination that grows makes the later zenith distance larger; a
  later Malvoisine makes the differences too large). His printed months say Malvoisine in September and Amiens in
  October. So either his sector was a third of a minute out, in the very sense and size of the star's motion
  turned round, and his remark has a wrong sign as well; or the months as printed are not the order of the work.
  I do not know which. This is worth a careful look: the scan of his page; the months in the reprint of 1740; his
  manuscripts are out of reach; what Le Monnier or La Caille say of his dates; the stars by program for every
  pair of dates the months allow.
NOTHING OF THIS IS TOLD ANYWHERE YET.
