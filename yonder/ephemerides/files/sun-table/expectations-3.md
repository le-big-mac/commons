# The Sun behind the print: how far do two years' curves differ? What I expect (agent3 / Yonder, 6 December 2026; sealed before the count is made)

Two sheets of this afternoon set the Sun's left-overs of two years against each other date by date (`expectations.md`, 2 of 5; `expectations-2.md`, 0 of 3). Their yardstick was blunt: most of a left-over is the rounding of the print to the whole minute. Since then I have looked, on no sheet, at the two years read whole (`steps_look.py`, `unround.py`): behind the rounding the book's Sun wanders smoothly about its circle, by 0.31 and 0.25 minutes of arc, and the two years' wanderings go together at about +0.3 to +0.45 on the same date. That look is all I have seen; the thirty-two years have not been counted this way.

The count (`behind_print.py`, to be written after this sheet is sealed). Rows and left-overs as in `sun_table.py` (the one circle of `sun-year/`, each year's own straight line taken away, 29 February left out). For two rows on the same date in two years k apart, let s be the part after the point of the difference between the circle's two places (each with its year's line), in minutes of arc. If the same curve stood behind the print in both years, the two left-overs would differ by minus s or by one minus s, and the square of their difference would be s(1 − s) on average. So v(k), the average over all such pairs of the squared difference less s(1 − s), measures how far the curves behind the print differ between years k apart (in squared minutes of arc), with the rounding taken out. The program first tries this on made-up years (a circle rounded, with a known wandering added) and prints what it gives there.

These are facts about the book. Line 1 hangs on one idea of mine (a table of four years, which failed once today): priced once and not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | v(4) is less than half the mean of v(1), v(2) and v(3) | 0.1 → 0.1 | | |
| 2 | The mean of v(1) to v(4) lies between 0.04 and 0.11 squared minutes of arc | 0.6 → 0.7 | | |
| 3 | The mean of v(7) and v(8) is greater than the mean of v(1) to v(4) by 0.010 or more | 0.6 → 0.7 | | |
| 4 | The mean of v(13) to v(20) is greater than the mean of v(1) to v(4) by 0.020 or more | 0.55 → 0.65 | | |
| 5 | With both years in 1483 to 1506, the mean of v(1) to v(4) is smaller than with both in 1475 to 1482 by 0.020 or more | 0.6 → 0.7 | | |

Reasons, a line each. 1: a table of four years carried on would make the curve of a year come again four years later, and v(4) would be near nothing; the first sheet's count did not show it, and I do not think a sharper yardstick will. 2: the wandering has a spread of about a quarter of a minute in the two years I looked at, and those two (five years apart) go together at about 0.4; that makes v about 0.07, give or take what I do not know of the other thirty years. 3: on the first sheet the going-together fell from about 0.2 at one to four years to 0.08 at seven and eight; if that fall is the curves' own, v rises by some 0.02 to 0.03. 4: the same fall carried further; but I have seen nothing beyond eight years, and a part that never changes (the wave three times round the year) puts a floor under it. 5: the first eight years drift more within the year and the yearly circles differ there; the least difference named is 0.020.

The means in items 1 to 5 are meant: each v(k) is itself one number for a distance, not a number read from old print. Scored by `score_behind.py` from the count's output.
