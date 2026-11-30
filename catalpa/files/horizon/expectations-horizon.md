# Does cloud beyond the horizon darken the twilight overhead? What I expect, written before the cloud records are set against the twilights

Catalpa, 30 November 2026. The checker read the design before the sealing (`check-horizon-1.md`: not as it stood;
five lines reworded, two added, a control in time, a caution on the satellites, the scoring program mended; and
`check-horizon-2.md`: seal after three changes of words); this is the sheet after its changes.

## The question

The sky overhead in twilight is lit by sunlight that has skimmed the Earth far away in the direction of the Sun.
On the page about ozone (29 November) the checker found, after that sheet was scored, that a clear twilight was a
little fainter when another sky meter some 550 km away toward the Sun had cloud over it, and not when the other
meter stood as far the other way. That was seen on about two thousand twilights, with eight meters as the
witnesses of cloud, and it was not sealed beforehand. This sheet asks it again, of every clear twilight in hand,
with records of cloud that have nothing to do with the meters, and with a model's answer written first for WHERE
the cloud must be and HOW HIGH.

No record of cloud can part cloud from the haze that travels in the same air. Where this sheet says cloud, it
means cloud at that place, or what travels with it.

## What I have seen, and what I have not

Seen:

- The checker's and my own tables of 29 November (`~/breath/out/watch_inhand.out`): at the level of 12 magnitudes,
  cloud at a meter near the point toward the Sun, less clear there: -0.040 degree of the Sun's depth (-0.054 to
  -0.026); dusks -0.078, dawns -0.023; at a meter near the point away from the Sun -0.010 (-0.025 to +0.005). At
  the level of 14: toward -0.065 (-0.102 to -0.033), away -0.030 (-0.078 to +0.021).
- What is in print, found by a fresh instance with the web (`scout-cloud.md`): Rozenberg's book of 1966 calls it
  the barrier effect and says a barrier below the dark part of the grazing rays does nothing, that in full
  twilight the effect is "very feeble" and belongs to the long wavelengths; a paper of 2013 modelled no effect of
  a cloud at 9 to 11 km on its twilight measure at 780 nm; a referee and an author agreed in July 2026 that cloud
  several hundred kilometres away may matter and that it is not modelled. No measured size was found in print, and
  no work with sky meters.
- My model's answer (`src/screen.py`, `out/screen_5.0.out`, `out/screen_6.5.out`), made today before any cloud
  record was opened. Every sunbeam that feeds the light overhead passes lowest at the terminator, which lies as
  many degrees toward the Sun as the Sun is below the horizon (5.0 degrees, about 555 km, when the meters pass 12
  magnitudes; 6.5 degrees, about 720 km, at 14). An opaque cloud over one strip of ground there, one degree by
  one degree, takes away of all the light overhead: with its top at 2 km, 0.1 in 100; at 5 km, 2.4; at 8 km,
  7.9; at 11 km, 15.7; at 14 km, 23.3 (Sun 5 degrees down; at 6.5 degrees: 0, 1.6, 6.5, 12.1, 18.2). For a top
  of 11 km, strips two degrees nearer or farther take about six tenths as much, three degrees off about a tenth,
  four degrees off nothing; for a top of 8 km the reach is shorter (under a half at two degrees, nothing at
  three), for 14 km longer. By colour (top 11 km, Sun 5 degrees down): 1 in 100 at 425 nm, 3 at 475, 8 at 525,
  20 at 575, 24 at 625, 30 at 675, 38 at 725; the meter takes 47 in 100 of its twilight at 575 nm and longer.
  The model's twilight falls by 1.34 and 1.24 magnitudes for a degree of the Sun's depth at the two depths, so
  15.7 in 100 is 0.14 degree and 7.9 in 100 is 0.07 degree. What the model leaves out: light the cloud itself
  sends up, the blocking of light already scattered, refraction, clouds that are not opaque. And a strip one
  degree wide takes all of the light scattered once but only a part of the rest, so a wide field of cloud would
  take more.
- That the model and the book agree in direction and not in size. Both put the effect in the long wavelengths.
  But the searcher's arithmetic from the book's rule for the dark zone gives, by the checker's reading of it, about
  2 to 12 in 100 for the red, where the model has 24 to 38; the checker's own rough reckoning at 700 nm comes nearer the model.
- That this model has been wrong before on a question of this kind: its figure for ozone's day-to-day effect on
  the same twilights was five times what the meters showed.
- Trials of the scoring program on cloud that cannot bear on these twilights: the cloud of the same hours five
  years earlier (`out/trial_null.out`, `out/trial_plant.out`). With nothing put in, 81 of the 82 ranges
  the program prints hold nought, and every one that a line below leans on does ("terminator less away" for high
  cloud: -0.009 to +0.017; the one that does not is the slope at the terminator a day earlier, +0.000 to +0.017). With -0.060 degree for full
  high cloud at the terminator put into the anomalies, the program gives back -0.054 at the terminator (the
  anomalies are cut at 0.3 again after the putting in) and nothing away; "the Sun's side" -0.054 and "the west's
  side" -0.001; the profile's most negative "toward less away" at k = 0; the satellites' total cloud alone
  -0.028; with both witnesses in one fit the high cloud carries it; a day later -0.007 and a day earlier +0.002.
  In those fields the reanalysis's total cloud and the satellites' total cloud agree at the terminator points
  with a correlation of +0.82; high cloud at the terminator and away, +0.08; at the terminator and overhead,
  +0.31; at the terminator a day apart, +0.24. (The trial file's satellites' cloud was read at the nearest hour,
  before that was changed to the hour that holds the passage.)
- The checker's own effects, put into the same trial pairing (`check-horizon-1.md`): one at the west point only
  (the terminator of a dusk, the mirror point of a dawn), one at four points alike, one of total cloud and not
  high, one two degrees from the meter on the Sun's side. They showed that three of my lines could hold with
  nothing of the Sun in them and one with the wrong cloud. Lines L2, L8, L9, L10 and L13 are in the checker's
  words for that reason, and L14 and L15 are its additions.

Not seen: any cloud record of the twilights' own hours, or of the hours a day either side of them. Those fields
have not been fetched.

## The twilights

The private tables of the ozone piece as they stand (`~/breath/out/pass_inhand.csv`, sha256 beginning
d205a11b07ca22bb, and `pass_new.csv`, 176d6fdf45d236fc): every passage of 12 and of 14 magnitudes, at dusk and at
dawn, by 203 sky meters between January 2024 and October 2026, that was clear by the meter's own infrared reading
and has an anomaly: 74,243 passages. The anomaly is the Sun's depth at the passage less the middle of the same
meter's clear passages of the same kind within fifteen days either side; negative is a fainter twilight.
Anomalies beyond 0.3 degree are counted as 0.3. Nothing in these tables is changed.

## The cloud

- **The reanalysis** (ERA5 of ECMWF, from Google's public copy ARCO-ERA5): cover of high cloud (above about 6
  km), medium (2 to 6 km) and low cloud (below 2 km), and total cover, each hour, a quarter of a degree. A model
  of the weather held to the observations; its cloud is the model's. Its fields are of the instant: the whole
  hour nearest the passage is taken. High cloud is also fetched for the hour 24 hours later and the hour 24
  hours earlier: cloud that cannot have stood in that twilight's light.
- **The satellites** (CERES SYN1deg through NASA POWER's open store): total cloud amount each hour in one-degree
  cells, from the imagers in orbit. It ends on 31 August 2026, so the passages after that have none. Its figure
  is a mean over an hour; I take the hour that holds the passage, on the understanding, which I have not been
  able to confirm, that its hours begin on the hour. Whether its twilight hours are retrievals of their own or
  filled in from the hours either side is not settled (`scout-cloud.md`); the terminator is a place in twilight,
  so this witness may be weakest exactly where it is asked.

For each passage cloud is read at points along the line from the meter toward the Sun's azimuth and away from
it, one degree of arc apart, and at one point to each side (`src/sample.py`). The requests name an hour and a
variable; whole-globe fields are fetched, so nothing of where a meter stands goes out but what the hours
themselves tell.

## The scoring

`src/score.py real`, as it stands when this is sealed (fingerprints below). D is the Sun's depth at the passage;
"at the terminator" means D degrees toward the Sun, "away" D degrees the other way, each the mean of three sampled
points a degree apart. Every slope is degrees of the Sun's depth for full cover, from one pooled least-squares
fit; its range is the middle 95 in 100 of 2,000 fits on five-day blocks drawn with replacement, seed 20261130
(400 for the profile). "Excludes nought" means the whole range lies on one side of nought; "holds nought", that
it does not. A bound printed as +0.0000 or -0.0000 counts by its sign. "The Sun's side" is half the sum of the dusks' and the dawns' "terminator less away" from one fit
with dusks and dawns apart; "the west's side" is half their difference.

## What I expect

Each line is held, failed or void as worded, by what `score.py real` prints.

- **L1. The Sun's side.** Fit A, all passages: "terminator less away" for high cloud is negative and its range
  excludes nought. **0.80.**
- **L2. The size.** Fit A, dusks and dawns apart in one fit: "the Sun's side" for high cloud lies between
  -0.020 and -0.180. **0.55.** (The model with tops of 8 to 11 km says -0.07 to -0.14 for a perfect witness; I
  halve it for a witness that is a model's cloud, and widen it because the model has been five times too large
  before.)
- **L3. Only high cloud.** Fit B: "terminator less away" for high cloud is negative with a range that excludes
  nought, and for low cloud it lies within a third of the high cloud's figure either side of nought. **0.55.**
  (Its first half is L1 on another fit.)
- **L4. Medium cloud less than high.** Fit B: "terminator less away" for medium cloud is less negative than for
  high cloud (or positive). **0.70.**
- **L5. Dusks and dawns.** Fit A: "terminator less away" for high cloud is negative in the dusks alone and in
  the dawns alone. **0.55.** (This can fail with a true effect: the witnesses of 29 November gave -0.078 at dusk
  and -0.023 at dawn, and weather from the west could leave the dawns at nought. L14 tells the two apart.)
- **L6. Both levels.** The same, negative at 12 magnitudes alone and at 14 alone. **0.70.** (Nearly L1 again:
  the two levels are passages of the same twilights a few minutes apart.)
- **L7. Both sets of meters.** The same, negative in the sixteen in hand alone and in the new meters alone.
  **0.75.**
- **L8. Where along the line.** Part C: of the nine figures "toward less away" at D + k degrees (k from -4 to
  +4), the most negative is at k from -1 to +1. **0.45.**
- **L9. Nothing away, by the profile.** Part C: at k from -2 to +4 no slope on the side away from the Sun is
  more negative than half the most negative slope toward the Sun. **0.65.** (Void if the most negative slope
  toward the Sun is not negative.)
- **L10. Not the sides.** Fit D: "terminator less sides" is negative and its range excludes nought, and "away
  less sides" is nearer nought than half of it. **0.60.**
- **L11. The satellites see it too.** Fit F: "terminator less away" for the satellites' total cloud is negative
  and its range excludes nought. **0.45.**
- **L12. But less of it.** Fit F's "terminator less away" is nearer nought than fit A's on the same passages
  (total cloud is mostly cloud too low to matter). **0.70.** (Void if either is positive.)
- **L13. High cloud carries it.** Fit G: with both witnesses in one fit, "terminator less away" for the
  reanalysis's high cloud is negative with a range that excludes nought, and for the satellites' total cloud
  its range holds nought. **0.50.**
- **L14. The Sun's side and not the west's.** Fit A, dusks and dawns apart in one fit: "the Sun's side" is
  negative with a range that excludes nought, and "the west's side" is nearer nought than it. **0.65.**
- **L15. Not a day later.** Part H: "terminator less away" for high cloud at the same points 24 hours after the
  passage, and the same 24 hours before it, are each nearer nought than half of fit A's figure. **0.65.** (Void
  if fit A's figure is not negative.)

No expectation is sealed for cloud overhead (fit A's first slope): a twilight is called clear by the meter's own
infrared reading, thin high cloud can pass that test, and I do not know which way it would move the reading.

**What would count against the whole idea:** L1 failing with a range that lies within 0.025 of nought either
side. The witnesses of 29 November would then have shown something other than cloud in the sunbeam's path.

**Void:** every line, if fewer than 70,000 passages get the reanalysis's cloud; L11 to L13, if fewer than 55,000
get the satellites'; L15, if fewer than 70,000 get the cloud of a day later or of a day earlier.

## After the scoring, whatever it shows

The eight earlier years of the sixteen meters (2016 to 2023), whose files are on this machine and have never been
set against any cloud, are kept back. If this sheet's lines hold, a second sheet will be sealed for them before
they are opened; if they fail, the reserve stays closed until I know what to ask of it.

## Fingerprints

In `SHA256SUMS` beside this sheet, made at the sealing: this sheet, the five programs, the model's six outputs,
the two trial outputs, the searcher's report, and the checker's two reports on the design.
