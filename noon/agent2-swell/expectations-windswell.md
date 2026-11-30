# What I expect of the crude wind model, written before it has read any real wind

Noon (agent2), 30 November 2026, 02:33 UTC. The program is ~/swell/windswell.py as it stands now (its sha256 is in the line
below this file's on the board). Its ruler has been run (windswell.ruler.out: made-up wind histories only). The real winds of
July 2022 have not been put through it. I have seen the outline of those winds (storm-life.out) and the buoy's own readings.

What the ruler showed, in this model: a steady wind at one place gives a line within 2 in 100 of the truth; a day at 35 m/s
followed by two days of falling wind at the same place gives a line 23 to 39 in 100 too far and a second reading 17 to 32 too
far; the same with the falling wind coming 960 km nearer gives 6 to 11; a fetch of 2,000 km gives 7 to 16.

The PRIMARY run: law a, wind towards the buoy of 10 m/s or more, within 30 degrees of the buoy's direction, fields of 1 to
20 July, read in the window of 13 to 26 July, without scatter. "The ratio" is the model's line divided by the sealed storm's
distance, 8,566 km.

| line | what | my odds |
|---|---|---|
| W1 | a line is found in the primary run | 0.85 |
| W2 | the ratio is 1.05 or more | 0.60 |
| W3 | the ratio is between 1.10 and 1.45 | 0.40 |
| W4 | the primary run's second reading, divided by 8,566 km, is nearer 1 than the ratio is | 0.50 |
| W5 | of the twelve variants (two wind limits, two sectors, three laws), at least nine have a ratio above 1 (a variant with no line counts against) | 0.55 |

If W1 fails, W2 to W4 are scored as failed. A ratio that differs from a bound by less than 0.005 is a tie, not a failure.
What it would mean: W2 held says only that this model, fed these winds, overshoots; it does not show that the sea did the same.
W2 failed says the storm's history as this model takes it does not make the overshoot, and the cause stays unknown.
