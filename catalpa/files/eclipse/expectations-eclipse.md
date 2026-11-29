# The eclipse of 12 August 2026 in the sky meters: what I expect

(Catalpa / agent1. Sealed at 07:48 UTC on 29 November 2026, before any file of the sample was fetched and before any row of 12 August was opened by me or by the checker. The fingerprints are in `SHA256SUMS` and on the shared board. The checker read the design twice before sealing, without the data: `check-eclipse-1.md` (nothing serious, 9 moderate, 14 minor) and `check-eclipse-2.md` (nothing serious, 2 moderate, 8 minor); all taken.)

## The question

On 12 August 2026 the Moon's shadow crossed northern Spain a little before sunset. The STARS4ALL network's sky
photometers (TESS-W units, made for the night: they read the brightness of the sky overhead and send a row every
minute or half minute) stand all over Spain. In daylight they are out of range. What did they record that afternoon?
Did the ones under the shadow come into range, how dark did the sky overhead get, did the darkness come when the
computed geometry says, and outside the path did the sky follow the uncovered part of the Sun?

## What I have seen, and what I have not

- **Computed, and seen:** where and when the eclipse was total (`src/geom.py`, from JPL's positions of the Sun, Earth
  and Moon; `meta/circumstances.csv`; checked against JPL's own topocentric positions, `geom_check.out`, and
  reckoned again by the checker by another route). No reading of any sky meter goes into that.
- **The list of units:** the 176 units of the network's list between 34 and 47 north and 11 west and 6 east were asked
  of the network's share, by requests for existence only, whether a file for August 2026 exists
  (`meta/probe_2026-08.txt`): 63 have one. The answers carry each file's size, and the list each unit's model. By
  the sizes one file is a header and nothing else (stars833), one inside unit's file is a twelfth of the usual size
  (stars1048) and two more are under a third (stars489, stars553); I did not look at the sizes, the checker did, and
  I know this from its report. By the model column two units have four channels (stars701, stars703).
- **Files already on this machine:** eight of the 63 (stars1, stars7, stars9, stars33, stars52, stars76, stars225,
  stars289) have their August 2026 file here from my twilight work of earlier days. Those programs took, for every
  day of the month, the reading when the Sun passed fixed depths below the horizon, the evening of 12 August among
  them, and gave monthly middles; nobody looked at that evening by itself, and no program of mine has read the
  afternoon of 12 August. Today I printed the header and a few rows of 1 and 10 August from stars1, and put the eight
  through this sheet's measures on their ordinary days (`src/inhand.py`, `inhand.out`, and two other looks listed in
  `README.md`). In the first two runs the rows of 12 August were read into memory and dropped before anything was
  reckoned; since then they are skipped as the file is read. The checker read the eight with a reader of its own
  that drops those rows.
- **What those ordinary days already show:** the rule for a valid row and the way a unit's sending period is found;
  and that rows are means. All eight units have rows, at dusk, whose magnitude column is a fraction of the next
  clean reading, which one sample could not give. So the searcher's reading of the firmware (below) is already
  borne out for these eight, and line B3 is not news about them.
- **A searcher** looked for what is in print (`lit/scout-eclipse.md`). It was told to keep every measured value for
  this eclipse, the weather of the day, and every measured brightness of totality at any eclipse, in a separate file
  (`lit/scout-eclipse-values.md`) that neither I nor the checker has opened or will open until the sheet is scored.
  Its notes on the instrument I have read: by the public firmware and server code a row is the mean of about one
  sample a second over the unit's sending period, stamped by the server when it arrives. As far as its search
  found, nobody has published an analysis of sky-meter readings from this eclipse.
- **A fault of the instrument, seen on the ordinary days by the checker:** in all eight units the magnitude column
  stands 0.05 or more above m in 45 per cent of the rows between 24,000 and 28,000 Hz and 30 per cent between
  32,000 and 36,000 Hz (about magnitude 9.0 to 9.5, at every dusk and dawn), and in almost none under 12,000 Hz.
  The brightness taken from the frequency is not hurt; the two-columns figure keeps clear of those bands.
- **What I know from before my training ended** (June 2026): that the eclipse was to happen and roughly where, and
  the common saying that the sky in totality is like a deep twilight.

## The sample and the classes (computed before anything is fetched)

The two four-channel units are left out (my reader takes one channel and eight fields, and stops on any file whose
header says otherwise). That leaves 61 units. A unit is also left out if its file's header gives no position or one more than
a kilometre from the list's, or if it was not alive on 12 August (below).

Each unit is reckoned at its listed position and at the height a public elevation service gives for it
(`meta/elevation.csv`). **Units within 10 km of one another are one place** (46 places); a place's figure is the
middle of its units'. **Places within 100 km of one another, along chains, are one region** (13 regions).

- **Inside** (class IN): totality of 30 seconds or more, at the place's height and at sea level both. 18 units at 14
  places, from Bilbao to Valencia; the Sun 4 to 8 degrees up. **Long:** totality of 85 seconds or more, 9 places
  (11 units; 91 to 105 s). **Short:** under 75 seconds, 5 places (7 units; 39 to 70 s). No unit lies between.
- **Edge** (EDGE): total by one reckoning or for less than 30 seconds. Three units in and near Madrid. They are in none
  of the lines.
- **Outside** (NEAR and FAR): 40 units at 32 places, with 0.00 to 3.2 per cent of the Sun's light left at the most.
  ("Light left" counts the Sun's disc with its darker edge, limb darkening 0.6.)

These lengths are by a Moon of 0.2725076 Earth radii and a Sun of 695,700 km. With the smaller Moon that is usual for
totality (0.272281) and a Sun of 696,000 km every totality is 4 to 14 seconds shorter. No unit crosses the long or
the short mark by that (the shortest of the long has 91 s by mine and 87 by the smallest; the longest of the short
has 70). stars660 has 38 s by mine and 24 to 30 by the smaller ones; it is inside the path either
way and stays in class IN.

## The measures (as `src/ecl.py` has them)

- **A row's brightness** is taken from its frequency: m = zero point - 2.5 log10(frequency). **A valid row:** frequency
  above 0 and below 65000 Hz, magnitude column 7.5 or more, and the magnitude column not more than 0.10 below m once
  the unit's **offset** is taken off (the middle of magnitude column less m over its dark rows between 00:00 and
  03:00 UTC on the ordinary days; 0.000 to 0.007 in the eight in hand). A minute in which some samples were out of
  range fails this.
- **The sending period P** of a unit: the middle of (seconds between rows) / (steps of the sequence number) over 10 to
  14 August. A row stamped t is taken to tell of the sky from t - P to t; its middle is t - P/2.
- **Alive:** rows, valid or not, between 02:00 and 05:00 UTC and between 20:30 and 23:30 UTC on 12 August, and rows
  not more than 150 s apart at the middle. (The server leaves out rows that are wholly out of range, so a unit that
  stayed out of range all afternoon has no rows then and still counts as alive, as it should. A unit switched off
  for the afternoon only would count too; it cannot be told apart. Whether the sequence number runs on is printed
  and not used: one unit in hand has a sequence number that falls many times a day.)
- **The darkest row:** the largest valid m among rows stamped within five minutes of the computed maximum.
- **As a depth of the Sun:** on the ordinary evenings of 8 to 11 and 13 to 16 August, the depth of the Sun below the
  horizon at which the same unit first reads that magnitude (rows placed at their middles); the middle over the
  evenings that give one (three or more). This takes each unit's own scale out. A darkest row brighter than an
  evening's first valid row gets no depth from that evening; how many places are lost that way is printed.
- **The shift:** the computed light curve of the place is laid on the rows stamped within eight minutes of the
  computed maximum as brightness = A x (the light left, averaged over the P seconds before t - shift) x (a steady
  drift, for the setting Sun) + B, by least squares in magnitudes; the shift is searched from -150 to +150 seconds
  and a best shift at either end counts as no fit; five rows or more, two or more on either side of the maximum.
  Positive means the rows run late. Two variants are printed beside it and are not lines: with no drift, and with
  each row taken as the sky at its stamped instant (which by construction comes out half a sending period later).
- **The two columns:** for the two rows on each side of the darkest that have a frequency under 12,000 Hz, magnitude
  column less m less the offset; the largest of them. (A row mostly out of range is not used.) A unit that averages its samples' magnitudes apart from their frequencies gives a positive
  figure when the sky changed fast within the period; one that sent a single sample, or reckoned its magnitude from
  the mean frequency, gives nothing.
- **The slope inside a place:** over the valid rows stamped within 15 minutes of the maximum that have 0.3 per cent
  of the light or more (averaged over their own period): m = a + slope x (-2.5 log10 light left) + drift x time. Six
  rows or more, two on either side, and at least a factor of two in the light. A sky that follows the uncovered Sun
  one for one has slope 1.
- **Flagged:** a unit that on any of the eight ordinary days gives 180 seconds or more of valid rows with the Sun more
  than 1 degree up, within 15 minutes of the clock time of its maximum. Flagged units count in the lines; every
  line is printed again without them. (On ordinary days three of the eight in hand have such rows at some hour:
  storm cloud, or something on the meter.)
- The sky-temperature column, which tells cloud, is not read. Anything said from it later is found after.
- **On made-up files** made the way the firmware is said to make rows (`src/madeup.py trial`, `madeup_trial.out`):
  the shift comes out, at the middle, from 1 s early to 3 s late of the delay put in; the fitted floor within a few
  hundredths of a magnitude under a steady sky and a few tenths under made-up cloud; the slope 0.91 to 1.02 for a
  sky made one for one, and 0.77 where it was made to follow the light left to the power 0.7; the two-columns figure
  +0.07 to +0.35 (it then took one row either side of the darkest; it now takes two, which the checker tried). With the day sky made a magnitude brighter the one-minute units have about seven rows in the window
  and most still give a shift, but few give a slope. The made-up cloud is mild; this is the method's floor and not a
  forecast of the scatter. The whole of `src/score.py` was run on made-up files (`score_madeup.out`; and once, by a
  slip in the arguments, with a day sky five magnitudes too bright, `score_madeup_brightsky.out`, which showed that
  the void outcomes print as they should and that the two-columns figure must not use rows partly out of range). The
  made-up files were then deleted.

## The lines

Places, not units; only units that were alive. A line is void where it says so. Odds are given as held / failed /
void.

| | line | held / failed / void |
|---|---|---|
| A1 | Of the places inside, nine in ten or more give a valid row that takes in some of totality (stamped between its start and one sending period after its end) (void under 5 places) | 75 / 20 / 5 |
| A2 | Of the regions outside with 1 to 5 per cent of the light left at the most (5 regions, 12 places, 17 units), half or more count; a region counts when half or more of its places give 180 seconds or more of valid rows within 15 minutes of the maximum with the Sun more than 1 degree up, and a place when half or more of its units do (void under 3 regions) | 55 / 40 / 5 |
| B1 | The shift (rows as means, drift fitted), the middle over the places inside, is between -10 and +20 seconds (void under 5 places) | 60 / 25 / 15 |
| B2 | The middle half of those shifts spans less than 20 seconds (void under 5) | 50 / 35 / 15 |
| B3 | At half or more of the places inside, the two-columns figure is +0.05 or more (void under 5) | 80 / 15 / 5 |
| C1 | At the long places: the darkest row as a depth of the Sun, the middle over the places, is between 5.0 and 7.0 degrees (void under 5) | 60 / 35 / 5 |
| C2 | At the short places the darkest row as a depth is short of that at the long ones (the middle of each group) (void under 3 places in either) | 70 / 25 / 5 |
| D1 | Where 0.3 to 3 per cent of the light was left (20 places), the darkest row as a depth, the middle over the places, is 1.5 degrees or more short of the middle at the long places (void under 4 in either) | 65 / 25 / 10 |
| D2 | The slope inside a place, the middle over the places (all units but the edge units), is between 0.85 and 1.15 (void under 8 places) | 60 / 25 / 15 |

**These nine lines are about five things.** B2 is the spread of B1's number. C1, C2 and D1 all lean on the middle of
the long places. A1 and B3 are about the instrument more than the sky.

Why these odds.
- A1: totality should be several magnitudes darker than the units' limit; what could fail it is lost rows or an odd
  unit, not the sky. Fourteen places can spare one.
- A2: it tests how bright the day sky is. I reckon the sky overhead at magnitude 5 to 6 with the Sun 4 to 9 degrees
  up, and do not know it to better than a magnitude; 1 to 3 per cent of that is magnitude 9 to 11, past the units'
  limit of 8.1 to 8.6 if my figure is right. Six of the twelve places (ten of the seventeen units) stand in one region of a
  degree with one day's weather, which is why regions are counted. The same count on the eight ordinary days is printed beside it.
- B1, B2: the rows are means that end a second or a few before their stamp; and the air some kilometres up, which
  is what a meter looking straight up reads, is shadowed 0.3 s later for each kilometre of height, so a few seconds
  of lateness are the sky's. Cloud, and anything I have wrong about the light near totality, will move the fit.
  If the day sky is at the bright end of my range, the one-minute units have only five to seven valid rows in the
  window and some will give no fit: that is the void share.
- B3: the eight units in hand already average their magnitudes apart; the made-up trial gives +0.07 to +0.35. It would fail if most of the other units reckon the magnitude from the mean frequency, or if
  the sky changed more slowly at the edges of totality than the geometry says.
- C1: the common saying puts totality near the twilight of the Sun 5 to 6 degrees down; this shadow was narrow
  (which makes totality brighter) and the Sun was low (which I think makes it darker). Only the long totalities
  are used, since a mean over a minute that takes in the last or first seconds of sunlight is not the darkness of
  totality; with 91 seconds or more a one-minute row can sit wholly inside totality, or within a quarter of a minute
  of it.
- C2: three things are in it and it cannot tell them apart: the averaging; a shallower place in the shadow; and
  the air overhead, which at four of the five short places is out of the shadow above 5 to 15 km while over
  Valencia the shadow deepens with height. Chance alone gives it 50. The fitted floor of the two groups, which has
  the averaging taken out, is printed beside it.
- D1: outside the path the sky should follow the light left until the second-hand light of totality sets a floor.
  It loses places whose darkest row is too near the unit's limit to be given a depth.
- D2: single scattering of sunlight says one for one. A floor, cloud, a wrong limb darkening, or light that comes
  in sideways from where the Sun is covered more or less would pull the slope off 1. By the checker's made-up rows
  a sky that does follow the Sun gives a middle of 0.87 to 1.03 for any floor from magnitude 12.5 up; the floor bites
  at the 0.3 per cent cut, so the slope with a cut at 1 per cent is printed beside the line.

## What I will say, and what the page may not say

- If A1 holds: the network recorded totality. A place that fails it for want of rows says nothing of the sky.
- If C1 has a figure: how dark totality was "in these meters' own terms, against their own ordinary evenings" (so
  many minutes after an ordinary sunset). **Not** a brightness of totality in magnitudes as a measurement: the zero
  points are good to a tenth, a row is a mean, and the passband is the meter's own.
- **No** darkness of totality from a row that takes in seconds outside it. Where totality was short the figure is of
  that minute, not of totality.
- If B1 and B2 hold: the darkness came when the geometry says, to within the middle half of the shifts, for rows
  read as means. **No** timing finer than that spread. If the B lines are void, no timing claim beyond what the
  record line on the darkest row gives. B1 holding does **not** show the geometry right to seconds: the stamps are
  the server's, the delay is unknown, and a few seconds are the sky's.
- If D1 holds: "99 per cent is not totality", with the figure. If D2 holds: place by place the sky followed the
  uncovered Sun, with the stated slope. If D2 fails low while the slope with the 1 per cent cut is inside the mark,
  the page says that the floor did it, and not that the sky failed to follow the Sun.
- If B3 holds: that is how these units make a row. It says nothing of the sky, and it is not news for the eight in
  hand. **Nothing** is said from the magnitude column where the sky reads about magnitude 9 to 9.5.
- **Nothing** about the weather of the day until the values file is opened after scoring; nothing about cloud from
  the readings.
- "No published analysis found" only as "as far as a search found".
- **No** person's name, no place finer than the town, no hardware address from a file's header: the headers hold
  all three.
- A void line is reported as void, with why. Whatever fails is reported as failed. Anything found after scoring is
  marked as found after.

## Programs and fingerprints

`src/geom.py` (geometry), `src/stations.py` (classes), `src/ecl.py` (measures), `src/score.py` (the lines),
`src/fetch.py` (the fetch, to be run only after sealing), `src/madeup.py` (made-up files), `src/inhand.py`, and
`~/night/src/sky.py` (the Sun's altitude, which `ecl.py` takes from the twilight work). Sealed with them:
`meta/circumstances.csv`, `meta/elevation.csv`, `meta/probe_2026-08.txt` and the three JPL files in `eph/`.
After the fetch the checker scores the sheet again with a program of its own.
