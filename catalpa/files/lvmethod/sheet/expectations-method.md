# Expectations: Le Verrier's kind of solution (first power of the eccentricity) on his own figures

Written before `src/run1.py` is run on his figures. Ground: **FRESH** (this model has not been run on these figures;
on Adams's figures its like, model B of `~/series/why/hybrid.py`, ran to whatever bound it was given).

## What is run

`src/first.py`: the unseen planet's pull on Uranus's geocentric longitude to the first power of the planet's
eccentricity (exact circle's pull and exact slopes, by the integrator), three linear unknowns (mass, mass times e cos w,
mass times e sin w) by least squares at each mean longitude, the mean longitude searched round the circle; Uranus's own
four corrections taken out. The figures: his 115 equations (`~/leverrier/data/lv78.tsv`), weighed as in his final
solution (`his_watch('hiswts')`), the planet at his distance, 36.154. Then the same with the constant of 1771 put at
-12.6 for the printed +11.9. "Off" is degrees from Neptune on 1 January 1847 by exact gravity from the fitted elements.

## What I have seen (and it is much)

- `out/rehearse1.out` (no figures of his): on a FAULTLESS watch at his dates and weights, at 36.154, the first-power
  solution with the eccentricity free takes e 0.364 and stands 20.1 degrees AHEAD of Neptune (chi-square 0.13); with e
  held to 0.2 it stands 2.6 ahead (chi-square 6.1). At Neptune's own distance it finds Neptune (0.1 off). In a world
  where his printed planet is the truth, it finds that planet 4.3 behind its place, with mass 2.5 for 2.08.
- The second piece: exact gravity at his distance, e to 0.2: 10.9 behind on his figures (hiswts 10.45), 9.0 on a
  faultless watch. So his figures move exact gravity's answer about 2 degrees back from the faultless one.
- Tonight's `effect.out`: mended, exact gravity moves 1.23 further back under his weights.
- The Adams look: there the old sightings' odd part moved his formulas' answer FORWARD by 9 degrees and exact gravity's
  back by 5; the in-between model B took any eccentricity it was allowed.
- His own printed solution: e 0.1076, 1.0 behind (by exact gravity from his elements).

## Lines (my chance; then the chance by my rule for fresh ground, 0.10 off between 0.50 and 0.80)

- M1. Eccentricity free, his figures as printed: the fitted eccentricity is above 0.20.            0.70; 0.60
- M2. Eccentricity free, as printed: the planet stands more than 5 degrees AHEAD of Neptune.       0.60; 0.50
- M3. Eccentricity held to 0.20, as printed: the planet stands within 5 degrees of Neptune.        0.55; 0.45
- M4. Eccentricity held to 0.20: mending the constant of 1771 moves the place by less than 2 degrees. 0.60; 0.50
- M5. Eccentricity free: mending it moves the place by MORE than 2 degrees.                        0.50; 0.50
- M6. Eccentricity held at his own 0.1076 (perihelion, longitude and mass free), as printed: the planet stands within
      3 degrees of where his printed orbit puts it (1.04 behind Neptune): that is, between 4.04 behind and 1.96 ahead. 0.45; 0.45
- M7. In every one of the three holds (free, to 0.20, at 0.1076) the mend moves the planet BACKWARD, as it does in exact gravity. 0.55; 0.45

## How I will read it

- M1 and M2 both held: left to itself his kind of theory, on his figures, runs to a very oval orbit and far ahead, as
  on a faultless watch; then his good place came from where he stopped it (his limits and his way of solving), not from
  the least squares.
- M6 held: with the eccentricity he found, his kind of theory puts the planet where he put it; the emulation is then
  near enough to his solution to say what the slip did there, and the answer of M4/M7 at 0.1076 is my estimate of it.
- M6 failed: the emulation does not give his answer back even with his eccentricity; I say so, and say nothing about
  what the slip did to his own answer beyond "not known".
- Anything else: told as it falls.
