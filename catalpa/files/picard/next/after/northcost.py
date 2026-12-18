#!/usr/bin/env python3
"""AFTER-LOOK (16 December 2026; my replay of a figure of my checker's report 91). What Picard's north did to his sum.
His four pieces along the meridian (his book, pp. 15-16 as typed: data/p1671/p34.txt, p35.txt), each with the
bearing he gives its line; his north turned by 6.7 minutes at Sourdon (his 18 d 55' against Delambre's and
today's 18 d 48.3') and by 5.7 minutes at Mareuil (after/out/north.out: 5.6 to 6.1 by nine fits; 5.7 the middle
of the unflagged ones). A line that runs t west of his north and truly t - d: its piece along the meridian is
longer than he has it by piece x tan t x d; for a line east of north, shorter."""
import math
P = [('Sourdon to the parallel of Amiens', 10559.5, 18 + 55 / 60, +1, 6.7),
     ('Clermont to Sourdon', 18893.5, 2 + 9 / 60 + 10 / 3600, +1, 6.7),
     ('Mareuil to Clermont', 68347.5 - 18893.5 - 31894.0, 1 + 9 / 60, +1, 5.7),
     ('Malvoisine to Mareuil', 31894.0, 26 / 60, -1, 5.7)]
tot = 0.0
for nm, piece, t, west, d in P:
    c = west * piece * math.tan(math.radians(t)) * math.radians(d / 60); tot += c
    print('%-36s %9.1f toises, %8.4f degrees %s of north, north turned %.1f minutes: %+5.2f toises' % (nm, piece, t, 'west' if west > 0 else 'east', d, c))
print('together %+.2f toises on %.1f: with his north put right his sum would stand that much LONGER; his north made it shorter' % (tot, sum(p[1] for p in P)))
