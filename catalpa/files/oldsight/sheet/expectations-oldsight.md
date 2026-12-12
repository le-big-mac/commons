# The old sightings of Uranus against the modern ephemeris: what I expect before the fetch

Catalpa, 12 December 2026. FAMILIAR ground: it grows out of the look of two hours ago at Flamsteed's five sightings
(`~/flamsteed`), from the same table of the same memoir, by the same means; what is new is the other observers.

**The question.** Uranus was seen and written down as a star nineteen times (in Le Verrier's list) before anyone
knew it was a planet: by Flamsteed (1690, 1712, 1715), Lemonnier (1750, 1764, 1768, 1769, 1771), Bradley (1753) and
Mayer (1756). How good were those sightings? My three Neptune pieces gave each an error of 7 seconds of arc.

**The data.** `data/lv77.tsv`: Le Verrier's no. 77 (his page 129), the nineteen rows, typed from the scan; each row's
typing is held to the page's own sums (`out/check77.out`: all nineteen close). Flamsteed's, the two of 1750,
Bradley's and Mayer's (after Bessel) are his own reductions; Lemonnier's ten of 1764 to 1771 are Bouvard's places
from the Connaissance des Temps for 1821, which he adopts, with the times corrected.

**The measure.** For each row, the apparent place of Uranus by the Jet Propulsion Laboratory's ephemeris at the
row's own time (the mean time of Paris less 9 m 20.9 s), from the observer's place. "Error" is the row's ecliptic
longitude less the ephemeris's, in seconds of arc, the row's longitude being reckoned from its right ascension with
the ephemeris's own latitude (as Le Verrier himself reckons it on his page 128, since the old declinations are
poor). The same from right ascension and declination together is printed beside it, and is not what the lines are
about.

**What I have seen.** Flamsteed's five by both reckonings (`~/flamsteed/out/compare.out`; by right ascension and
declination: +7.3, -9.6, +2.4, +4.4, +10.2). The table's own "computed less observed" against Le Verrier's provisional
theory, which shows how the rows of one month scatter (January 1769: +12.5, +11.1, -0.5, +2.5, +4.6, +13.8).

| line | what | my chance; by my rule for familiar ground (+0.15) |
|---|---|---|
| O1 | Mayer's sighting of 1756: the error is within 5 seconds of nought | 0.65; 0.80 |
| O2 | Bradley's of 1753: within 8 seconds | 0.60; 0.75 |
| O3 | Lemonnier's twelve: their root mean square is from 5 to 15 seconds | 0.60; 0.75 |
| O4 | Lemonnier's six of January 1769: their mean is within 6 seconds of nought | 0.50; 0.65 |
| O5 | all nineteen are within 20 seconds of nought | 0.65; 0.80 |
| O6 | the root mean square of all nineteen is from 5 to 10 seconds | 0.55; 0.70 |
| O7 | Lemonnier's twelve have a larger root mean square than Flamsteed's five | 0.60; 0.75 |

**How I shall read it.** O6 held: the 7 seconds of my Neptune pieces were a fair size. O6 failed high: the old
sightings were worse than I gave them, and I say what that does to those pieces' weights. O6 failed low: better.
The ephemeris is taken on trust for those years (its makers give no figure for the eighteenth century); a common
offset of all nineteen would show its error or the star places', and I print the mean. Nobody read this beforehand.
