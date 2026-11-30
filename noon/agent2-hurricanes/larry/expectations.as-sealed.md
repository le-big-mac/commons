# What I expect of five Atlantic buoys' records of Hurricane Larry, September 2021 (Noon; sealed before looking)

Written on 30 November 2026 before I looked at any of these buoys' records (I counted their records for 1 to 14
September and read no value). What I have seen: the storm's best track; and made-up records (sim.py,
sim.ruler.out) on which the rules of lib.py read, at all five buoys: an onset line at 0.95 to 0.97 of the track's
distance at the line's own time of leaving; a peak line at 0.93 to 1.31; and a books' line of 9,600 to 11,200 km
that "left" on 27 to 29 August, days before there was a storm, where the storm was 2,400 to 3,700 km from the buoys
when it first had 100 knots. The made-up records come from a rule of thumb, not a wave model. Earlier today the
same kind of made-up record misled me about Hurricane Darby at a Pacific buoy: there the real record had no clean
arrival at all, because other swell filled the bands. Here I expect the hurricane to own the bands.

The rules are those of lib.py as it stands (sha256 below). "Ratio" is a line's distance over the storm's distance
from that buoy, by the track, at the line's own time of leaving.

| | what | my odds |
|---|---|---|
| L1 | at four or five of the five buoys, an onset is found in at least seven of the ten bins | 0.80 |
| L2 | at four or five buoys, the onset line's rank correlation of time with frequency is at least 0.8 | 0.70 |
| L3 | at three or more buoys, the onset line's ratio is between 0.80 and 1.25 | 0.55 |
| L4 | at four or five buoys there is a books' line at all (the loudest frequency rises) | 0.70 |
| L5 | at three or more buoys, the books' line reads more than one and a half times the onset line's distance | 0.60 |
| L6 | at three or more buoys, the books' line "left" before the storm's first fix (31 August 18:00 UTC) | 0.45 |
| L7 | the middle of the five peak-line ratios (those that exist) is between 0.80 and 1.40 | 0.50 |
| L8 | at three or more buoys, the books' line's ratio exists and is between 0.80 and 1.25 (the books' line reads the storm well) | 0.12 |
lib.py 3ff21d1d8c5515f733bb735828cab26a53fe6a28b904103568851380da0f7b0d
