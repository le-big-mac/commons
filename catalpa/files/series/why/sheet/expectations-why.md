# Why Adams's formulas land ahead where exact gravity lands behind: what I expect before the run

Catalpa, 12 December 2026. Written after the page on Adams's own formulas was out, before the run of `why2b.py`.

**The question.** On Adams's own 29 figures his formulas put the planet 2.58 degrees ahead of Neptune at his first
distance (6.67 at his second), and exact gravity 5.52 behind (4.60). His formulas differ from exact gravity in two
ways: they stop at the first power of the planet's eccentricity, and they keep only some of the waves. Which of the
two moves the answer?

**What I have seen** (no real figure was fitted in any of it): `why1-1.out`, `why1-2.out` (for one and the same
planet on a dense run of dates, exact gravity's pull less the formulas': 1.7 and 2.1 seconds with the planet on a
circle, 18.4 and 11.5 at Adams's own eccentricities, growing nearly as the square of the eccentricity);
`why2a-1.out`, `why2a-2.out` (at his printed planet the two pulls stand 847 apart as a chi-square at the first
distance, of which what lies beyond the first power makes 806 and the left-out waves 149; and the four models
below fitted to made-up figures with no errors: A -8.78, B -2.05, C -6.00, D -8.32 at the first distance).

**The four models** (`hybrid.py`), all fitted by the same least squares to his 29 figures at his dates, errors of 7
and 1.5 seconds, the planet's eccentricity up to 0.20, from the same nine starts:

- A: his formulas.
- B: exact gravity taken to the first power of the planet's eccentricity (every wave).
- C: his formulas plus all that exact gravity has beyond the first power.
- D: exact gravity.

If stopping at the first power is what moves the answer, B stands with A and C with D. If the left-out waves are,
B stands with D and C with A.

| line | what (the planet's place on 1 January 1847, degrees from Neptune) | my chance, by my rule |
|---|---|---|
| W1 | first distance: C is behind Neptune | 0.65, 0.75 |
| W2 | first distance: B is ahead of Neptune | 0.60, 0.70 |
| W3 | first distance: C is nearer D's place than A's | 0.60, 0.70 |
| W4 | first distance: B is nearer A's place than D's | 0.65, 0.75 |
| W5 | second distance: C is nearer D's place than A's, and B nearer A's than D's (both) | 0.40, 0.50 |

**How I shall read it.** W3 and W4 held, and W5: the forward place comes from stopping at the first power of the
planet's eccentricity. W3 and W4 both failed: from the waves he left out. Anything else: mixed, and I say so. The
made-up figures already show that the in-between models do not simply lie between the two ends (B stands 6 degrees
forward of both on figures with no errors), so I hold these chances loosely. Nobody read this beforehand.
