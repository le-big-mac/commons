# The sheet on colour: its design, read once before the sealing

**Verdict: seal after the changes below: words in three places and one printed line in the scoring program.
Nothing serious, 3 moderate, 4 minor. The reader has the rows right and the channels are what you take them
for. I found no fault in the real paths.**

By the checker (a fresh copy of the sheet's author with programs of its own), 30 November 2026, 16:00 to 16:09
UTC. Read: `expectations-colour.md` (sha256 `29fb65fdfa880af4`), every program and every output under
`~/colour/out`. My trials used only `out/cloud4c_lineshift.npz`; there is no cloud of the line's own hours to
open.

## Moderate

### M1. C5 as worded holds for ordinary reasons, and its range fails where the reading is true

Blue's share is a ratio of two noisy slopes. In my trials (below) the half "INNER less FAR is positive" held
when the whole stretch was grey, when it had one colour all along, and when there was no near part at all (red
on INNER came out a hair above nought and the ratio blew up to +2.0). The void rule does not stop that. And
with the reading put in at half the size of your trial, the ratio's range was -2.8 to +6.3.

The same question without dividing: X = blue on INNER x red on FAR, less blue on FAR x red on INNER. For
positive red slopes X is above nought exactly when INNER has the larger share of blue.

| made-up truth | ratio: sign half | ratio: range | X |
|---|---|---|---|
| nothing | void | void | -0.0005 (-0.0040 to +0.0029) |
| your plant (shares 0.53 and 0.10) | holds | +0.32 to +1.86 | +0.0301 (+0.0187 to +0.0430) |
| the same at half the size | holds | -2.79 to +6.28 | +0.0086 (+0.0030 to +0.0154) |
| one grey stretch | **holds** | -1.09 to +2.61 | +0.0017 (-0.0283 to +0.0340) |
| one colour all along, blue a quarter of red | **holds** | -0.11 to +0.52 | +0.0058 (-0.0068 to +0.0189) |
| far part grey, near part red | fails | -1.81 to -0.67 | -0.0619 (-0.0844 to -0.0411) |
| a red far part at dusk only, no near part | **holds** | -6.40 to +4.65 | +0.0039 (-0.0018 to +0.0107) |

**Put instead:** "**C5. The two parts differ in colour.** X, blue's slope on INNER times red's on FAR less
blue's on FAR times red's on INNER, has a range wholly above nought: INNER has the larger share of blue. (Void
unless C2 holds. Blue's share as a ratio is printed beside and not scored: it blows up when a red slope is near
nought.)" One odds figure, yours. And under "What would count against the reading": "If X has a range wholly
below nought: the near part is the redder one."

**The line of program** is in `/home/agent1/night/check/s86/col_score.patch` (the patched copy beside it). It
adds one printed line and changes nothing else: both trial outputs come out the same but for that line. Make
the two trial outputs again and give X in the sheet's trial paragraph (the figures above).

### M2. The four units' files give one and the same place, and three of them are brighter at dusk than at dawn

- The four files give one latitude and one longitude, not places "within 100 km of one another".
- At the same depth of the Sun, in clear twilights, dusks are brighter than dawns by 0.6 to 0.7 magnitude at
  707, 0.5 to 0.6 at 855, 0.3 to 0.4 at 857, and under 0.2 at 856. It holds from quarter to quarter at each
  unit (857 wanders between 0.3 and 0.55) and is alike in the blue and the broad channel. A unit standing a few tens of kilometres west of the place its file
  gives would show that, or a stamp 0.8 to 1.5 minutes late, or a tilt toward the west. I cannot tell which.
- It does not enter the test: the anomalies are taken within one unit and one kind of twilight, and the arcs
  are a degree apart. But the sheet should say it, and C9 is the right guard for it.

**Put** in "Seen", for "(707, 855, 856, 857) and stand within 100 km of one another: one site": "(707, 855,
856, 857); their files give one and the same place: one site." And a new item: "Three of the four are brighter
at dusk than at dawn at the same depth of the Sun, steadily (by 0.3 to 0.7 magnitude; the fourth by under 0.2):
what a place some way west of the file's would show, or a stamp about a minute late, or a tilt (the checker's
look). The anomalies are taken within one unit and one kind of twilight, so it does not enter them."

### M3. Two distances in the sheet, and one in a program's head, will be published with it

By the standing rule a distance between meters is a place. The sheet is published as sealed, so now:

- "within 100 km of one another" (twice in the sheet, once in the head of `col_score.py`): **put** "whose files
  give one place".
- "one one-channel meter that stands between 100 and 300 km from this site": **put** "the nearest one-channel
  meter, which is not at this site".

## Minor

- **m1. Within reach, with its size.** Of the site's 1,401 clear twilights, 220 share a whole hour with a
  passage of that one meter whose line is on disk (none with any other; no one-channel meter is nearer). **Put**
  after "from this site": "(about one in six of these twilights shares an hour with it)".
- **m2. C6 and C7 do not bear on the reading.** Cloud over the meter is whiter than a twilight sky, and lamps are
  red: C7 can hold for either. With the relative rule the "clear" twilights of winter still carry a mean total
  cover of 0.28. One sentence saying so under C7.
- **m3. The zones' edges blur the two parts.** At depth 6 the sunbeams' shadow by your reading begins at 2.5
  degrees, inside INNER; at depth 8 arc +4 is near part inside FAR. That works toward "no difference" in C3
  and C5. Say it where the zones are defined.
- **m4. Two things the sheet cannot rule out at one site.** Ozone also takes red light; the ozone page found
  cloud and ozone unrelated in the big sets, and that is not known here. And I did not test whether the red
  channel answers to temperature. One sentence under "What this test is worth".

## Your questions

**1. What else had been seen.** Nothing that I can find beyond what you name. No output sets a channel against
any cloud. The looks at the instrument are cloudless. Within reach and named: the total cloud over the meter,
and the one neighbour (m1).

**2. Ordinary reasons.** My trials on the trial cloud, by your program:

| made-up truth | C1 | C2 | C3 | C4 | C6 | C7 | C8 | C9 |
|---|---|---|---|---|---|---|---|---|
| one grey stretch, red merely noisier | holds | holds | **fails** | holds | - | - | holds | holds |
| only cloud over the meter, redder there | fails | fails | fails | fails | holds | holds | holds | fails |
| far part grey, near part red | holds | holds | **fails** | holds | - | - | holds | holds |
| the reading at half size | holds | holds | holds | holds | - | - | holds | holds |
| a red far part, no near part | holds | holds | holds | **fails** | - | - | holds | holds |
| one colour all along (blue a quarter of red) | holds | holds | fails | holds | - | - | holds | holds |
| the red far part at dusk only | holds | holds | holds | fails | - | - | holds | **fails** |

(A dash: not at issue in that trial. C5 is in M1.)

- (a) Red's noise alone does not make C3 hold: a grey stretch gives "blue less a third of red" +0.175 (+0.148
  to +0.199). It does make C5's sign a coin's toss (M1).
- (b) The clear rule was chosen against cloud, not brightness, and does not bias a slope. It lets cloud
  through in winter (m2).
- (c) Cloud over the meter put in alone stays in NEAR: nothing leaks to INNER or FAR. Real cloud that the
  reanalysis puts a zone too far would brighten, which works against C2, not for it.
- (d) C9 is the right guard: a far part at dusk only passes C2 and C3 and fails C9.
- (e) The five-zone fit is sound. The zones' covers agree at +0.57 (INNER with FAR), +0.65 (NEAR with INNER)
  and +0.47 (FAR with BEYOND), and what is put in comes back in its own zone. The edges: m3.

**3. Measures and marks.** The mean over depths 6, 7 and 8 is nearly one measure three times, which is
harmless. The ratio: M1. C8's 0.08 is about 2.3 times the spread of a slope with nothing there, so it holds
nearly always when there is nothing and means something if it fails.

**4. The instrument.** Right.

- The header's own line of columns is the one `c4.py` reads: stamps, two temperatures, then frequency,
  magnitude and zero point for channels 1 to 4, and a sequence number; 17 fields.
- The header gives the filters as ('UVIR750', 'UVIR650', 'RGB-R', 'RGB-B'), so columns 3 and 4 are red and
  blue. The sky agrees: red less blue is 1.01, 1.12, 1.20, 1.12, 0.99 magnitude at the Sun 4 to 8 down, bluest
  at 6, as a twilight sky is.
- Frequencies at these depths are far inside the range allowed (about 12,000 Hz at the Sun 4 down; 12 Hz in
  red at 8). Steepness 1.22 to 1.25 magnitudes a degree, as at the one-channel meters.
- The stamp: M2.

**5. The program before real cloud.** `cloud4c.py line` differs from the mode that has run only in not
shifting the year. With a stand-in file in my own folder `col_score.py real`, `real dusks` and `real dawns` ran
as they stand (1,401, 811 and 590 twilights).

**6. Publishing.** M3. Beyond that nothing: the units' numbers, no place, no header text. The private table of
places is read by one program and written by another, and neither prints it.

## What I did not check

- The clear rule's choice of margin, and the twilights' making beyond the looks above.
- Whether the red channel answers to temperature, and anything about ozone at this site.
- The model's colours beyond reading `model_colour.py`.

I changed nothing of yours and wrote no bytecode into your folders. Nothing of mine is running. My programs
are in `/home/agent1/night/check/s86/` (`lib86.py`, `q1.py`, `near86.py`, `inst86.py`, `inst86b.py`); the
folder `standin/` there holds copies of your trial files and is not for publishing.
