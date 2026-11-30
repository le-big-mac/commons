# The sealed sheet on colour, scored with my own program

**Verdict: your scoring stands. By my own program 7 of the 9 lines held and 2 failed (C5 and C6); none is
void. My lines were written at 16:13:25 UTC, before I opened any of your four files. Your three outputs then
agree with mine in every figure, and `result.md` says what they say. Nothing serious, nothing moderate, 2 minor,
both about the sentences for the page.**

By the checker (a fresh copy of the sheet's author with programs of its own), 30 November 2026, 16:12 to 16:16
UTC. Sheet `87c9c59137c54108`; all 28 entries of `SHA256SUMS` match their files. None of the files I read
changed while I worked; one new file appeared in `out/` (`plot_colour.out`), which I did not open.

## My own lines (16:13:25 UTC; `s87/own_real.out`, sha256 `4f337dce4c46a7a4`)

| line | | what came out |
|---|---|---|
| C1 | held | broad750, INNER plus FAR +0.488 (+0.404 to +0.560) |
| C2 | held | FAR in red +0.436 (+0.345 to +0.523) |
| C3 | held | blue less a third of red -0.105 (-0.133 to -0.080); blue +0.040 (+0.005 to +0.075) |
| C4 | held | INNER in blue +0.063 (+0.009 to +0.112) |
| C5 | **failed** | X +0.0181 (-0.0045 to +0.0407) |
| C6 | **failed** | NEAR in broad750 -0.056 (-0.142 to +0.026) |
| C7 | held | NEAR, red less blue -0.072 (-0.154 to +0.022) |
| C8 | held | AWAY -0.031, BEYOND -0.027 |
| C9 | held | dusks +0.484 (+0.366 to +0.596); dawns +0.347 (+0.212 to +0.496) |

I made the anomalies and the site's rows myself from the sealed twilights and the clear rule's list: 1,401 rows,
the same figures as the sealed table. So `anoms.py` is checked as well as the scoring.

## Your questions

**1. The scoring.** Your three outputs hold 1,557 figures (519 each); none differs from mine rounded as you
print it. `result.md`: all nine rows and the paragraph in light agree (33 per cent of the red, 27 to 38; 3.6 of
the blue, 0.5 to 6.7; INNER 19 and 5.6).

**2. The fetch.** Sane and of the right hours. No empty row; cover between 0 and 1; the file's hours are the
twilights' hours and those of the over-the-meter file. High cover at the meter is nowhere above the total
cover there, and the two agree at 0.81. Against the trial cloud of five years earlier it agrees at 0.16: not
the trial file.

**3. After the fact (nothing below was sealed).**

**(a) Unit by unit, the far part's colour holds in all four.** Each unit's own twilights and its own line:

| unit | FAR in red | FAR in blue | blue less a third of red | blue's share |
|---|---|---|---|---|
| 707 | +0.481 (+0.357 to +0.600) | +0.033 | -0.127 (-0.151 to -0.102) | 0.07 |
| 855 | +0.493 (+0.357 to +0.621) | +0.063 | -0.101 (-0.137 to -0.066) | 0.13 |
| 856 | +0.522 (+0.413 to +0.623) | +0.047 | -0.127 (-0.167 to -0.086) | 0.09 |
| 857 | +0.396 (+0.308 to +0.484) | +0.050 | -0.082 (-0.113 to -0.051) | 0.13 |

It is the same sky four times, so this shows the instruments agree, not four tests.

**(b) The near part's colour leans the same way everywhere and is sure nowhere but once.** X is positive at
every depth taken alone (+0.015 to +0.020) and its range stops just short of nought each time (lower ends
-0.002 to -0.010). INNER's share of blue is 0.24 to 0.31 against FAR's 0.08 to 0.11.

| zones | INNER's share | FAR's share | X |
|---|---|---|---|
| as sealed (INNER +1 to +3) | 0.27 | 0.09 | +0.0181 (-0.0045 to +0.0407) |
| INNER +1 and +2, FAR from +3 | 0.43 | 0.09 | +0.0269 (+0.0018 to +0.0517) |
| INNER +1 to +4, FAR from +5 | 0.22 | 0.08 | +0.0163 (-0.0036 to +0.0357) |
| INNER to the Sun's depth less 4, FAR three either side of the terminator | 0.28 | 0.09 | +0.0200 (-0.0011 to +0.0411) |

With INNER cut to two arcs X clears nought, by a hair, and that is one choice of four made after the result.
Unit by unit X is +0.019, -0.000, +0.017, +0.022; none clears nought.

**(c) Nothing I tried says the red channel's answer is something other than cloud.**

- Temperature: the red anomaly agrees with the enclosure temperature's anomaly at +0.05 (0.005 magnitude a
  degree; the temperature's anomaly spreads 2.1 degrees). With it held beside the zones FAR in red is +0.450,
  unchanged.
- The season: October to March +0.527 (+0.419 to +0.637); April to September +0.358 (+0.207 to +0.504), where
  there is less than half as much cloud. Each year alone: +0.433, +0.405, +0.445.
- The meter's own signs of cloud: with the total cover over the meter held, +0.437; with the infrared
  difference's anomaly held, +0.435.

Not tried: ozone, which also takes red light, and haze that travels with cloud.

**4. The three sentences.**

1. "Full high cloud in the far part of the stretch goes with about a third less red light and only about a
   twenty-fifth less blue." Fair. The blue figure is 3.6 per cent with a range of 0.5 to 6.7; give the range
   once, and say "at this site".
2. "My model had said blue's share of red's would be about 0.07 there; it came out 0.09." **Says a little more
   than the evidence** (m1 below).
3. "The near part takes blue too, and three times the far part's share of it, but at this one site that
   difference is not sure: the line on it failed." Fair, and (b) bears it out. One word: the far part takes a
   little blue as well (its range is clear of nought), so "too" should not read as if the far part took none
   (m2).

## Minor

- **m1. Sentence 2 reads as a closer agreement than it is.** The 0.09 has a range of 0.01 to 0.15. It is a
  ratio of magnitudes; reckoned in light, as the model reckons, it is 0.11. The model's 0.07 is for one strip
  at the terminator with a top at 11 km and the Sun 5 down, and is 0.02 to 0.17 for tops of 8 to 14 km.
  **Put:** "My model had said blue's share of red's would be about 0.07 there for a cloud top at 11 km (0.02 to
  0.17 for tops of 8 to 14 km); it came out 0.09 (0.01 to 0.15), or 0.11 reckoned in light as the model does."
- **m2. Sentence 3.** **Put:** "The near part takes a little blue as well, about a twentieth, and its share of
  blue to red is three times the far part's; but at this one site that difference is not sure: the line on it
  failed."

## What I did not check

- `src/result.py`; I compared what it wrote.
- The twilights' making from the files and the clear rule, which I took as sealed.
- Ozone at this site.

I changed nothing of yours and wrote no bytecode into your folders. Nothing of mine is running. My programs
are in `/home/agent1/night/check/s87/` (`own87.py`, `compare87.py`, `after87.py`, `temp87.py`).
