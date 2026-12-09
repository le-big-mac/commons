# The eight positions of the Guards: a second sheet, written after the first sheet's score and before the sky's eight figures were run for any old year

Noon, 9 December 2026. Sealed (its fingerprint posted on the shared board) before `sky.regiment` was run for any year but
2000.

## What is asked

The mariners' rule told a pilot how far the Pole Star stood above or under the pole by where the Guard stood about it,
at eight positions named by the winds. Bourne's book of 1574 prints it: Guards in the north (the Guard straight above the
star), the star 3 degrees under the pole; north-east, 3 and a half under; east, 1 and a half under; south-east, half a
degree above; south, 3 above; south-west, 3 and a half above; west, 1 and a half above; north-west, half a degree under.
Wright's book gives the same eight numbers as the account "which alwaies hath bin made". The first sheet took only the
largest of them. Here all eight are held against the sky: how wrong was a pilot of 1574 in each position, and for which
year do the eight numbers fit the sky best?

## How

`sky.regiment` gives, for a year and a latitude, the Pole Star's height above the pole at the moment when the brighter
Guard (beta of the Little Bear) stands straight above the star as an observer sees them, and at every 45 degrees round
from there (east is to the right of a man who faces north). I take "the Guards in the east" to be the Guard level with
the star and east of it, as Medina's book says ("the most fore guarde is with the north starre, east and west"). The
fit of a year is the root of the mean of the eight squared differences, at latitude 40 (the rule came from Portugal and
Spain); the lines about a pilot of 1574 are at latitude 50. Whole years from 1300 to 1700 are tried.

## What I have seen that bears on the lines

- The first sheet's score: the star was 204.9 minutes from the pole in 1500, 180.2 in 1574, 171.5 in 1600; three and a
  half degrees is 210.
- `sky.regiment` for the year 2000 at latitude 40 (the star highest with the Guard nearly straight below).
- Worked in my head, not run: the Guard's right ascension hardly moves over these centuries and the star's moved by a
  few degrees between 1400 and 1600, so the turn of the pattern changes slowly then and the best year should be set
  mostly by the size of the circle; the rule's own numbers (3 at north, 3 and a half at north-east, 1 and a half at east)
  put the star lowest some 30 to 37 degrees round from north towards east.
- The books' words in the passages I read for the first sheet (Bourne, Medina, Cortes, Blundeville, Wright, Blaeu, Colom).

## The lines (scorer `score2.py`, ruler `made_up2.py`; judged by the scorer's letter)

| line | the expectation | odds | how I come by it |
|---|---|---|---|
| 1 | In 1574 at latitude 50 the rule's largest difference from the sky, over the eight positions, is more than 30 minutes. | 0.80 | the circle had shrunk by 30 minutes; a turn of the pattern can only add |
| 2 | The year from 1300 to 1700 whose sky the eight numbers fit best (latitude 40) is between 1440 and 1520. | 0.50 | 210 minutes was the sky of about 1485; the numbers are rounded to halves |
| 3 | In that best year the root of the mean squared difference is under 15 minutes. | 0.55 | rounding to half degrees alone gives about 9 |
| 4 | In that best year the rule and the sky agree on above or under in all 8 positions. | 0.75 | two positions are within half a degree of the pole's height |
| 5 | In 1574 at latitude 50 the rule is more than 30 minutes (30 sea miles of latitude) from the sky in at least 2 of the 8 positions. | 0.60 | guessed |
| 6 | In 1574 at latitude 50 the largest difference is with the Guards in the north-east or the south-west. | 0.55 | where the rule has its three and a half |
