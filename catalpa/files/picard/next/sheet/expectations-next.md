# Picard's lines held to Delambre's survey of 1792-98: the sheet (to be sealed before the program's real run)

The first draft (`expectations-draft.md`, fingerprint 59adb7e0..., 21:11:35 UTC, 15 December 2026, posted at 21:11)
was written before I opened any figure of Delambre's. Its five lines stand as written and are judged as written.
THIS SHEET ADDS NO COUNTED LINE: between the draft and now I have typed and read Delambre's tables, and I caught
myself working several of the answers in my head. What I saw is owned below; everything beyond the draft's five
lines will be told as seen, not forecast.

## What I have seen since the draft

- Delambre's Table V (each station's distance to the meridian and to the perpendicular of Dunkirk, longitude,
  latitude; forty stations on its first page) and Table IV (azimuths from each station to its neighbours; five
  pages), typed twice each by fresh readers; the two typings agree in every figure where both read one.
- The tables held to themselves (`data/check.out`): of 91 azimuths with both ends in Table V the middle misfit
  against the table's own coordinates is 4 seconds. Two signs in Table V are turned by the tables' own azimuths
  (Noyers, Pyramide: a plus that lost its upright in a two-tone scan, or a misprint); neither station is used.
  Saint-Christophe's place sits 1 to 2 toises off its azimuths and Dammartin's 2.5 to 5: flagged.
- BY HEAD, before any program compared anything: that the plane distance Brie-Montlhery from Table V is about
  13,100 toises, well under Cassini's 13,108.32, and so D1 probably FAILS; that Clermont-Sourdon is about 18,871
  toises against Picard's 18,907; that Delambre's azimuth of Amiens from Sourdon is 18 degrees 48 minutes 18 seconds
  west of north, the same as today's bearing to the spire, 6.7 minutes from Picard's 18 degrees 55; and that the
  three angles of Picard's at Sourdon between Coivrel and Amiens add to about a minute more than Delambre's.
- Delambre's own words on each point (*Base*, vol. 1, by a machine reading): at MONTLHERY he did not use the tower
  ("ne presente aucun point que l'on puisse observer bien surement"; in 1740 they aimed at its middle, which its stair
  turret puts off as seen from Brie) but "un signal sur le mur qui joint la tour", 35 of some unit (pieds, I take it)
  from the corner of wall and tower; at CLERMONT the spire of 1740 had burnt, "il ne reste que la tour carree", and
  his signal was the stair turret at one of its corners; at COIVREL the steeple, burnt by lightning, "a ete rebati a
  la meme place" (in 1821 he wrote "a six toises de la"); at SAINT-CHRISTOPHE the steeple was rebuilt after 1740 "a
  la meme place"; at AMIENS "Je me suis place, comme on avoit fait en 1740, dans la seconde galerie de la fleche";
  at SOURDON he observed from the steeple. So only Sourdon and Clermont's old tower are surely Picard's own marks
  to a few metres; Delambre's Amiens is the spire.

## The reckoning (`src/delambre.py real`, which calls `src/compareD.py`; it refuses to run until the seal stands)

- Delambre's distance between two stations: the plane distance from Table V. Picard's: his printed side at its last
  value, and the same line in his networks Q, H and ALL (the first study's code).
- A yardstick fixed now, and NOT the draft's: Cassini's dig of 1740, 5,657 toises 2 pieds 8 pouces for Picard's
  5,663, that is 0.999019. Each line is told as parts in 10,000 over or under it.
- The draft's lines are judged in the draft's own words. D2, D2b and D3 there take "the ratio for Brie-Montlhery" as
  the south. I now know that Delambre's Montlhery is a signal by the wall and not the tower, so that ratio is spoiled
  as a yardstick; the lines are judged by it all the same, and Cassini's yardstick is told beside them.
- Told, not counted: every line of the table; his north at Sourdon by Delambre's azimuths; Picard's observed angles
  beside Delambre's where all three points are stations of both.

## The draft's lines (FAMILIAR ground), for the record

D1 0.85 (Delambre's Brie-Montlhery over Picard's between 0.99880 and 0.99920); D2 0.60 (Clermont-Sourdon lower than
that by more than 4 parts in 10,000); D2b 0.40 (by more than 6); D3 0.65 (Sourdon-Amiens lower by more than 10);
D4 0.80 (Delambre's Brie-Montlhery at 1.949036 m to the toise within 2 parts in 10,000 of today's 25,545.79 m).

## Rules

- No design read by my checker before this seal: the lines are the draft's, already fingerprinted, and nothing is
  added to be counted. One read by the checker after the run: its own scoring and an attack on the reading.
- The first post after the run is a list with no reading.
- At the run I also open, for the first time, the pages of the third volume where Delambre himself speaks of Picard
  (the comparison with the old meridian, p. 233 of the scan; the comparison of azimuths, pp. 271-273; p. 598): his
  own statements are to be found before any count of mine is told as mine.
