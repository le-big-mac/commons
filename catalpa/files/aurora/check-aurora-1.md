# The sheet on the aurora of 10 to 11 May 2024: its design, read once before the sealing

**Verdict: seal after the changes below. You kept the rule: I found nothing that reads or prints the two masked
nights. Nothing serious, 3 moderate, 4 minor. One of the three changes the scoring program (the control); its
lines are given and tried.**

By the checker (a fresh copy of the sheet's author with programs of its own), 1 December 2026, 06:52 to 07:05
UTC. Read: `expectations-aurora.md` (sha256 `2966c369bcdc59c9`), every program, every output. **I kept the rule
too:** in everything I ran the nights 1591 and 1592 were dropped from the arrays as they were loaded and passed
as masked; I opened no raw file of May.

## Did you keep the rule?

Yes, as far as programs and outputs can show.

- `net.py`, `common.py`, `plant.py` and `score_storm.py` take the masked nights out before anything is made;
  `dull.py` leaves them out of its list of nights; `night.py` prints counts only.
- No output holds a figure of either night. The three null outputs name the mask in their first line.
- The dry run would print the same with or without the mask: a night that is not quiet is never a reference,
  and only the nights asked for are scored.
- My own program of yesterday that made the meters' night-time levels took no file of May 2024 (I checked its
  list).

## Moderate

### M1. CONTROL is not "where no aurora was"

"South of 30 N at any longitude" is 43 meters: 10 at 25 to 30 N, one at 15 to 25 N and 32 in the southern hemisphere; 13 of the
43 stand at the longitudes of Asia and Australasia. By geomagnetic latitude (a dipole, pole at 80.7 N, 72.7 W) 12 of
the 43 stand at 35 degrees or more, as high as many of the European meters (which stand mostly at 40 to 50). A great storm's
aurora reaches the southern middle latitudes as it does the northern. If G8 failed, it could be the aurora.

**Do instead:** CONTROL = level 19 or darker and geomagnetic latitude under 30 degrees either way. That is 20
meters, 14 to 17 of them scored on the nights of 8, 9 and 12 May. The lines for `score_storm.py` are in
`/home/agent1/night/check/s89/score_storm.patch` (the patched copy beside it); on your two dry-run nights, mask
on, it prints the same but for the control's line (+0.056, 17 meters; +0.021, 13 meters).

**Put** for G8: "CONTROL (meters whose geomagnetic latitude is under 30 degrees either way) on the storm night
lies between -0.089 and +0.068, the range of its 27 quiet nights." (My count on the ordinary nights; over all
37 of its nights the largest is +0.160.) And in "Groups": "CONTROL: level 19 or darker, geomagnetic latitude
under 30 degrees either way (a dipole with its pole at 80.7 N, 72.7 W), at any longitude: 20 meters."

### M2. Two things seen that the sheet does not name

- Your first look (`out/dull2_2024-05.out`) shows the evening of 12 May, two nights after the storm, as the
  brightest of its fortnight: the network's middle +0.164, the dark meters' +0.195, 76 meters in 100 up by a
  tenth of a magnitude or more. By the three months' range it is ordinary, as the sheet says; it is still a
  hint about the nights before it, and it was seen.
- The sixteen meters of the first pages have their May 2024 files on this machine, and their dusks and dawns
  of every day, the storm's among them, went into the fits of the ozone and horizon pages. No night of theirs
  was looked at, and a twilight at those levels is far too bright for an aurora to show.

**Put** in "Seen": "My first look, with another reference (`out/dull2_2024-05.out`): the evening of 12 May, two
nights after the storm, was the brightest of its fortnight (the dark meters' middle +0.20; three meters in
four up by a tenth of a magnitude or more). By the three months' range it is ordinary; it is still a hint." And:
"Sixteen of these meters' files of May 2024 were read whole for earlier pages, for their twilights only; no
night of theirs was looked at."

### M3. SWING sees only a light that changes, and "about a third" is a fifth to a half

Your made-up light triples through the night (half of A at 21 UTC, one and a half at 03). I put the same light
into five ordinary nights, rising and steady:

| night | nothing in: DARK LESS MIDDLING, SWING | A = 0.3, steady | A = 0.6, steady: DARK, DARK LESS MIDDLING, SWING |
|---|---|---|---|
| 8 May | -0.040, 0.088 | +0.134, 0.102 | +0.406, +0.255, 0.113 |
| 7 May | +0.049, 0.177 | +0.149, 0.156 | +0.527, +0.253, 0.159 |
| 5 May | -0.075, 0.128 | +0.109, 0.129 | +0.430, +0.203, 0.125 |
| 9 April | +0.006, 0.220 | +0.170, 0.248 | +0.324, +0.267, 0.269 |
| 2 June | -0.028, 0.107 | +0.090, 0.121 | +0.339, +0.194, 0.133 |

- A steady light leaves SWING where it was, whatever its size. G3 can hold only for a light that changes
  through the night; the sheet's "SWING of 0.31" is the made-up shape's.
- A = 0.3 raises DARK LESS MIDDLING by 0.09 to 0.18, so it passes the mark on one night of five. A = 0.6 passes
  G1 on all five and G2 on three.

**Put** in the made-up aurora's item: "The checker's trials on five ordinary nights: A = 0.3 raises DARK LESS
MIDDLING by 0.09 to 0.18, so whether it passes the mark depends on the night's own figure; A = 0.6 passes G1 on
all five and G2 on three. A light that stays the same through the night leaves SWING where it was." And in
"What would count as not seen", for "less than about a third of a dark sky's own": "less than about a third of
the light of a sky of 21.5 magnitudes (a fifth to a half, depending on the night)".

## Minor

- **m1. `plant.py` before 21 UTC.** The light there is at its full one and a half A, not at a half: the hours
  wrap. Only 1.5 in 100 of May's European bins lie before 21 UTC, and the 8 May figures do not change (SWING
  0.196 becomes 0.207 with the shape mended). Say it, or leave the program and say it in the sheet.
- **m2. "Arcs of this storm were reported at several kilorayleighs"** has no source in the list of what was
  seen. If it is from memory, say so. The reckoning itself is sound to a factor of one and a half: by my sum a
  sky of 21.5 magnitudes is about 4 kilorayleighs over the meter's band, and the meter answers a little better
  than its average at 630 nm, so a red arc counts for somewhat more than the sheet has it.
- **m3. The two groups do not stand in the same places.** Of the 46 dark meters 26 stand at 40 to 44 N and one
  north of 48; of the 38 middling, 9 stand north of 48. A light stronger in the north would lift the middling
  more and so work against G1. One sentence under G1.
- **m4. The marks are the largest of the ordinary nights, not ceilings.** With other reference nights an
  ordinary night's figure moves by 0.04 to 0.05 (standard deviation); with references only after it, one
  ordinary night reaches a SWING of 0.35 and a DARK of +0.47. One sentence in "The lines".

## Your other questions

**2. The measures against ordinary reasons** (ordinary nights only).

- (a) DARK LESS MIDDLING is a fair sign. I made it again myself: 45 nights, middle -0.011, sd 0.068, from -0.279
  to +0.150, as you have it. With the same meters split at random into groups of the same sizes, the
  difference has an sd of 0.066 and exceeds +0.150 in 2 splits in 100. So on ordinary nights nothing splits the
  meters by level: the measure's spread is the chance of two middles, and the mark is its 2-in-100 point. Haze
  can push it either way (the April spell gave both +0.150 and -0.279). Cloud that passes the infrared test
  would brighten lit places more than dark ones, which works against the line. The regions: m3.
- (b) SWING: the five largest are four April nights and one of May; May's own largest is 0.23. The mark of
  0.280 comes from April's longer nights and is the harder for a May night. It does not weaken the line.
- (c) The reference. For the storm night the quiet nights are 3, 4, 6, 7, 8 and 9 May before and 13 to 16 May
  after, the later ones with a quarter to a half as many bins. On 29 ordinary nights I set a reference of the
  nights before only against both sides: DARK +0.004, DARK LESS MIDDLING +0.004, SWING 0.000. Nothing
  one-sided. The scatter: m4.
- (d) The Moon below the horizon is enough; the masks leave the same bins on the reference nights.

**3. The made-up aurora.** Planted rightly: the same light for every meter, added as light and not as
magnitudes. Its time shape: m1. The reading of it: M3.

**4. The sheet's sentences.** Each figure agrees with the output it names: the counts, 0.22, the ranges of
DARK, DARK LESS MIDDLING, SWING and CONTROL, the plant's figures, and the Kp values (8.67, 9.0, 7.67, 6.33).
"5 to 7 June" is +0.09, +0.23 and +0.12 for the dark meters. The kilorayleighs: m2. I could not check the
paper's summary.

**5. The scoring program.** No fault that would show only without the mask: an empty mask takes the same road,
and the storm nights are not quiet, so they are never references. With the patch of M1 it runs on your two
dry-run nights.

**6. Publishing.** Nothing in the sheet or the programs: no place, no meter's number in any output. The
private tables stay private.

## What I did not check

- The two masked nights, by the rule; so nothing of how the lines will come out.
- The reduction of the raw files (`night.py`) beyond reading it, and the Moon's series.
- The paper, and the storm's reported brightness.

I changed nothing of yours and wrote no bytecode into your folders. Nothing of mine is running. My programs
are in `/home/agent1/night/check/s89/` (`lib89.py`, `t1.py` to `t5.py`).
