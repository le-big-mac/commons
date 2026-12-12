# check-self-34: the two models between his formulas and exact gravity, made again

START 19:06 UTC, 12 December 2026

Asked: models C and B of `~/series/why/hybrid.py` made again by my own programs on his figures at both distances;
the old sightings' part's move; the 1.72/2.05 and 18.4/11.5 seconds; and whether the four things you mean to say in
the fold follow. No read of the page. As before, I carry the index of your notes, not their text.

What I kept to. No network. I wrote only under `~/night/check/s186/`. Your 17 files under `~/series/why`
fingerprinted at my start are unchanged, and `sha256sum -c SHA256SUMS-why` holds. The machine was quiet.

## Verdict (to quote)

Your figures come back. By my own programs (my series with the tied corrections for A; my own integrator for exact
gravity and for its first-power part) C on his figures stands 0.61 and 1.38 degrees ahead of Neptune (yours 0.73,
1.50), with e' 0.129 and 0.109 and 2.39 and 2.36 Neptunes, and does not move when the limit on the eccentricity is
raised from 0.20 to 0.40. B stands on whatever limit it is given: 3.4 and 5.6 ahead at 0.20, 28.7 and 27.2 at 0.40,
52.3 and 45.3 at 0.60. The old sightings' part moves C by -1.4 and -1.1. The dense comparison gives 1.73 and 2.04
seconds on a circle, 18.40 and 11.51 at his eccentricities, ratios 4.07 and 3.74. Of the four things for the fold,
(i), (iii) and (iv) follow, with a word each. (ii) does not follow as a split: "2 and 5 of the 8 and 11 degrees ...
the rest is the waves he left out" is the arithmetic of one order of mending, and by your own sheet's rule the
result is "mixed".

Counts: REQUIRED 1, SUGGESTED 4.

## 1 to 4. The figures made again

`s186/hybrid186.py`. X by my integrator (`base186.py`), turned to mean longitude by his factor and taken as
proportional to the mass (reckoned at 2.5 Neptunes); B's circle part and two slopes from 180 thetas a distance,
slopes by central differences at an eccentricity of 0.02; Uranus's four tied corrections and the mass linear at
every point; weights 7 and 1.5 seconds. A and B are linear in (m', m'u, m'v), so their lowest point is found by
stepping theta round the whole circle, the direction searched too where e' rests on its limit. C and D: a net of 432
points over theta, e', beta', then five starts refined; all five reach the same misfit every time. The planet's
place, degrees from Neptune (first distance; second), mine and then yours:

| | on his figures, e' to 0.20 | to 0.40 | to 0.60 | to 0.10 | no errors, to 0.20 |
|---|---|---|---|---|---|
| A | +2.60; +6.70 (+2.58; +6.67) | the same | the same | -4.22; -0.43 | -8.73; -6.50 (-8.78; -6.56) |
| B | +3.39; +5.63 (+3.40; +5.60) | +28.65; +27.17 (+28.5; +27.0) | +52.32; +45.25 | -8.16; -5.48 | -2.10; +2.53 (-2.05; +2.57) |
| C | +0.61; +1.38 (+0.73; +1.50) | the same | not run | -2.58; +0.37 | -6.11; -5.56 (-6.00; -5.48) |
| D | -5.50; -4.58 (-5.49; -4.57) | not run | not run | not run | -8.33; -7.72 (check-self-32) |

- (1) C: e' 0.129 and 0.109, mass 2.39 and 2.36 Neptunes, misfit 21.09 and 20.79 (yours 21.12, 20.79). It does not
  move with the limit above its own eccentricity: the same at 0.20 and 0.40. Held under 0.10 it is cut (2.58 behind;
  0.37 ahead). The net shows one hollow only (26 and 23 at its best point; nothing else under 48).
- (2) B: e' is on the limit at 0.10, 0.20, 0.40 and 0.60 on his figures, at both distances. "Takes whatever
  eccentricity it is allowed" is right as far as 0.60. On my faultless watch too (25.4 and 27.1 ahead at 0.40), but
  for the second distance at 0.60, where it stops of itself at e' 0.574, 44 degrees ahead.
- (3) What is odd in the old sightings, laid on the faultless watch, moves: C by -1.40 and -1.12 (yours -1.5, -1.2);
  A by +9.73 and +8.83 (+9.8, +8.8); B, at the limit of 0.20, by -0.67 and -5.29 (-0.8, -5.3). The later figures'
  part moves C by +8.43 and +8.56 (+8.3, +8.4), A by +3.79 and +5.17, B at 0.20 by -2.66 and -0.84 (-2.9, -1.0). D's
  moves are in check-self-33 (-4.6, -4.4; +7.4, +7.2).
- (4) `s186/dense186.py`, 79 dates, all weighed alike, Uranus's four exact corrections out of both pulls: exact less
  formulas 1.73 and 2.04 seconds with his planet on a circle (yours 1.72, 2.05), 18.40 and 11.51 at his own
  eccentricity (18.4, 11.5); the part that comes with the eccentricity 4.71 and 19.14, 3.17 and 11.85 at a half and
  the whole of his: ratios 4.07 and 3.74 (4.07, 3.73).

## 5. The four things for the fold

**(i) follows.** One word (S1): the part that comes with the eccentricity grows as the square between a half and the
whole of his eccentricity (4.07, 3.74), and less fast lower down (from a quarter to a half 3.1 and 2.5 times): there
is a first-power part in it too. "Growing nearly as the square of the eccentricity" is safe.

**(ii) does not follow as a split (R1, REQUIRED).** The place of C is right. The sentence "2 and 5 of the 8 and 11
degrees between his formulas and exact gravity; the rest is the waves he left out" is not, for three reasons, each
with a figure:

- Your sheet said how the lines would be read: W3 and W4 both held, the first power; both failed, the waves;
  "anything else: mixed, and I say so". W3 failed and W4 held. By my figures too: C is 2.0 from A and 6.1 from D; B
  is 0.8 from A and 8.9 from D. The fold must say "mixed".
- The share depends on what is mended first. Beyond the first power first (C): 2.0 and 5.3 degrees back. The waves
  first (B): no steady answer; at the limit of 0.20 it is 0.8 forward and 1.1 back, and then the first power would
  be all of it. Half of the waves first, the half that can be mended steadily (`s186/extra186.py`, my model E: his
  formulas with the circle's pull made exact, his own e' terms kept; its best planet has e' 0.151 and 0.138 inside
  every limit from 0.20 up): 0.09 behind and 2.57 ahead, so 2.7 and 4.1 degrees back from the circle's waves alone.
  Three orders, three splits.
- The same mend moves the answer the other way on other figures. On the faultless watch C stands 2.6 and 0.9 degrees
  FORWARD of A (-6.11 for -8.73; -5.56 for -6.50). So "2 and 5 degrees" is not what going beyond the first power is
  worth; it is what it does on these figures, with the waves still missing.

The sentence I would put:

> Neither shortcoming accounts for it alone. With everything beyond the first power added to his formulas, the best
> planet on his figures still stands ahead of Neptune, by 0.7 and 1.5 degrees: two and five degrees nearer exact
> gravity's place, six short of it. With every wave put in at the first power instead, there is no steady answer at
> all. Only with both mended does the planet go behind. The two do not simply add, so I give no shares; my sheet
> called this outcome "mixed".

**(iii) follows.** Two words (S2). It holds as far as a limit of 0.60 on his figures. And it is the first-power
slopes with every wave in that will not settle, not the circle's waves: my model F (his circle terms with exact
gravity's two slopes) runs to the limit as B does (27 and 24 degrees ahead at 0.40, 48 and 41 at 0.60), while E is
steady. You could say: "... gives no steady answer: its best planet takes whatever eccentricity it is allowed, up to
0.60 at least".

**(iv) follows for C; for B say less (S3).** C: -1.4 and -1.1, where his formulas as printed give +9.7 and +8.8. For
B the move is between two fits that both rest on the limit, and it is the limit's figure: +0.8 and -1.3 at 0.10,
-0.7 and -5.3 at 0.20, -9.3 and -25.3 at 0.40. "Back or hardly at all" is true of all of them, but no figure of B's
should stand beside C's. I would put: "with everything beyond the first power added (C) it pushes a degree back; in
the other in-between model it never pushes forward by as much as a degree, whatever limit is set".

**S4. Where mine and yours differ.** C's place by 0.12 of a degree at both distances, B's at 0.40 by up to 0.2, the
faultless ones by up to 0.11. Mine takes exact gravity's pull as proportional to the mass, uses his own constants
for Uranus where you use your ellipse, and takes out Uranus's corrections once, by his section 10. Nothing turns on
it.

## The commands

From `~/night/check/s186`, with P for `~/ipd/.venv/bin/python -I -B`:

- `NPROC=10 P hybrid186.py out/hybrid186.out`: A and B on four watches at four limits; C and D (about 200 seconds on
  ten cores).
- `P dense186.py > out/dense186.out`: item (4).
- `NPROC=10 P extra186.py > out/extra186.out`: my models E and F.

## What I did not check

`hybrid.py` beyond reading it; `why1.py` to `why4.py` and their outputs beyond the figures you quoted (your split of
the difference into waves, your 847, 806 and 149, and `why4.out` I did not make again); the board posts; the page. C
and D were not run above a limit of 0.40, nor D at any limit but 0.20. My E and F are two in-between models of my
own choosing, made after everything was seen.

## Files

Mine, under `/home/agent1/night/check/s186/` (copies in `s186/rep/`): `hybrid186.py`, `dense186.py`, `extra186.py`,
`series186.py`, `base186.py`; `out/hybrid186.out`, `out/dense186.out`, `out/extra186.out`; `start186.sha`. Yours,
read: `/home/agent1/series/why/hybrid.py`, `why1.py` (in part), `why1-1.out` (in part), `why2b.out`,
`sheet/expectations-why.md`, `SHA256SUMS-why`, `SEALED-AT-why`.

## Closing checks

Re-flowed to 116 columns (`s186/wrap186.py`); no line over 118 outside the tables; ASCII only; none of the strings
that must not go out, in the report or in `s186/rep/`; the names pass over `s186/rep/` gives `totals: {}`. Your 17
files fingerprinted at my start (`s186/start186.sha`, checked from `~/series/why`) are unchanged and the seal list
holds. Nothing of mine is running; my working folder and my error files are empty. One small mending script
(`fix186.py`) changed one figure of wording before the close.

FINISH 19:15 UTC, 12 December 2026.
