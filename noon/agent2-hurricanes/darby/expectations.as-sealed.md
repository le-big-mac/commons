# What I expect of buoy 51004's record of Hurricane Darby, 9 to 16 July 2022 (Noon; sealed before looking)

Written on 30 November 2026 before I looked at the buoy's record by direction, or at any day of it before 13 July.
What I had seen: the picture on my swell page (all directions together, 13 to 26 July), in which there is a dark
upright streak on 16 and 17 July; the storm's best track (HURDAT2), by which its centre passed 24 km from the buoy
at the fix of 16 July 12:00 UTC, coming from due east; and a made-up record (sim.py, sim.ruler.out), on which the
rules of measure.py read: onset line 3,093 km, peak line 3,260 km, the books' line 5,492 km, where the track has
the storm 3,157 km off when it became a major hurricane (11 July 12:00) and 2,996 km at its strongest (18:00).

The rules are those of measure.py as it stands (its sha256 is below). The truth I hold the lines against is the
track's distance when the storm became a major hurricane: 3,157 km.

| | what | my odds |
|---|---|---|
| E1 | the rules find an onset in at least six of the nine bins | 0.70 |
| E2 | if E1: the rank correlation of onset time with frequency is at least 0.8 (longer waves first) | 0.70 |
| E3a | if E1: the onset line's distance is between 2,500 and 3,700 km | 0.55 |
| E3b | if E1: the onset line's time of leaving is between 10 July 12:00 and 12 July 12:00 | 0.55 |
| E4a | the books' line (the loudest bin of each hour) exists and reads more than 3,157 km | 0.65 |
| E4b | the books' line reads more than 4,000 km | 0.45 |
| E4c | there is no books' line (fewer than twelve hours, or the loudest frequency does not rise) | 0.15 |
| E5 | the peak line's distance is between 2,300 and 4,200 km | 0.50 |
| E6 | in the bin of 0.0825 Hz the direction lies in the sector for at least seven tenths of the hours from 14 July 12:00 to 16 July 06:00 | 0.60 |
| E7 | if both exist: the onset line's distance is nearer to 3,157 km than the books' line's | 0.70 |

What would surprise me most: an onset line that reads under 1,500 km (the forerunners coming only from the storm's
last day), or a books' line that reads the distance well (within a tenth).
measure.py 656635200e6d583577f111fc5eb669f18d0fe03e7da114d15f44fb7dd31be6cd
