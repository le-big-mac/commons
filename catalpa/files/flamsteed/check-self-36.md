# check-self-36: Flamsteed's sightings as Le Verrier reduced them, against the modern ephemeris, made again

START 20:28 UTC, 12 December 2026

Asked: read Le Verrier's five reduced places on the scan; make the five differences of longitude again from your
fetched tables; say which of his two rows of 1715 is which; say whether the sentence for the fold follows. No read
of the page; no network. As before, I carry the index of your notes, not their text.

What I kept to. No network, no second fetch. I wrote only under `~/night/check/s188/`. Your 22 files under
`~/flamsteed` fingerprinted at my start are unchanged. The fetched tables were read as data: my program skips every
line with an address in it and copies nothing of their headers; none of them is in my folder.

## Verdict (to quote)

The five places are as you read them, and the five differences come back to the tenth of a second by my own program:
+7.3, -9.6, +2.4, +4.4, +10.2. "The 30 seconds are not Flamsteed's" follows, and so does all of the sentence about
Le Verrier. The last part does not follow as written. "Some 40" and "some 15" set a figure that hangs on a fitted
correction against one that does not: at 1712 Adams's figure stands 40 seconds above the sighting with my weights
and 54 if his later figures alone fix the correction; at 1715, 17 and 32. What does not hang on the correction is
the difference between the two dates: from 1712 to 1715 Adams's figures fall by 9 seconds where the sightings, as Le
Verrier reduced them, rise by 13. That is 22 seconds in three years, not "at least some 25", and it cannot be laid
on 1712 rather than 1715.

Counts: REQUIRED 1, SUGGESTED 4.

## 1. The scan

I cut his pages 124 and 125 from the PDF myself and read them, with your larger cuts for the digits.

| observation | right ascension | declination | how he gets it (his own figures) |
|---|---|---|---|
| 23 December 1690 | 3h 43m 17.31s | +19 deg 35' 14.4" | clock 9h 41m 49s less 5h 58m 31.69s; zenith distance 31 deg 52' 35.0" plus 13.4" and 36.2" |
| 2 April 1712 | 10h 22m 33.96s | +11 deg 0' 55.2" | clock 9h 35m 19s plus 47m 14.96s; 40 deg 26' 55.0" less 1.0" plus 49.8" |
| 4 March 1715 | 11h 22m 40.18s | +4 deg 54' 27.9" | clock 12h 27m 1.00s less 1h 4m 20.82s; 46 deg 33' 10.0" less 0.4" plus 1' 1.5" |
| 10 March 1715 | 11h 21m 42.62s | +5 deg 0' 38.2" | clock 12h 1m 42.00s less 39m 59.38s; 46 deg 27' 0.0" less 0.4" plus 1' 1.2" |
| 29 April 1715 | 11h 15m 3.70s | +5 deg 41' 53.1" | clock 8h 50m 44.00s plus 2h 24m 19.70s; 45 deg 45' 30.0" plus 16.1" and 59.8" |

All ten numbers as you have them. His own sums close: each right ascension is his clock time and correction added,
and each declination is 51 deg 28' 39.0" less his corrected zenith distance, to the tenth. He sets aside a third
March observation, of the 5th, as faulty.

- Apparent place of date? For the declination, yes by his words: "distance zenithale vraie" is the read distance
  with collimation and refraction applied, so "declinaison vraie" is the place freed of the air, not a mean place.
  For the right ascension it rests on the star places he took for the clock, which these two pages do not give. Two
  things speak for apparent places: the table that ends at the head of his page 124 is of "ascension droite
  apparente" and "declinaison apparente", and the article is headed as a comparison with those ephemerides; and the
  outcome itself: five dates in December, April and March all within 10 seconds, where a mean-place reduction would
  be out by up to 20 and 17 seconds, changing with the season. Airless apparent place is the right thing to hold
  them to.
- Greenwich at meridian passage: right. The moment matters only through Uranus's own motion (under a tenth of a
  second of arc a minute), and Uranus's parallax is half a second. Your reading of 4 and 10 March as astronomical
  days is borne out by the result: a day's error would be 144 seconds in right ascension (his two March places are
  57.56 seconds of time apart in six days), and the differences are -1.0 and +1.6.

## 2. The five differences made again

`s188/flam188.py`, from `~/flamsteed/jpl/f*.txt`: the moment when the table's own local apparent sidereal time
equals its own apparent right ascension, by a straight line between two minutes; both places turned to the ecliptic
with the mean obliquity of the date by formula, not with one found from the table. His reduced place less the
ephemeris, seconds of arc (yours in brackets):

| observation | passage (UT) | right ascension, on the sky | declination | ecliptic longitude | latitude |
|---|---|---|---|---|---|
| 23 December 1690 | 21:32 + 2.3 s | +6.9 | +2.4 | +7.3 (+7.3) | +0.8 |
| 2 April 1712 | 21:37 + 23.5 s | -9.4 | +2.5 | -9.6 (-9.6) | -1.1 |
| 4 March 1715 | 00:34 + 12.1 s | -1.0 | -8.5 | +2.4 (+2.4) | -8.2 |
| 10 March 1715 | 00:09 + 39.1 s | +1.6 | -7.5 | +4.4 (+4.4) | -6.3 |
| 29 April 1715 | 20:46 + 25.5 s | +8.5 | -6.0 | +10.2 (+10.2) | -2.2 |

Every figure of your `compare.out` comes back. The obliquity does not matter: 20 seconds more or less of it moves a
difference of longitude by 0.01. My longitude for the ephemeris's own place agrees with the table's own column to
0.1.

**Can the ephemeris be trusted to a second or two in 1690 to 1715?** I could not test it and say so (S3). An
apparent place from my own integrator needs the Earth's place at each passage, light-time, aberration, precession
and nutation, none of which I have ready, and no library on the machine has them; it would not have been cheap, and
it would have tested only that the table is today's orbit carried back by Newton's law, which your trial before the
Le Verrier lock showed to 0.08 of a second at his dates of 1690, 1712 and 1715. What is on the machine: the
ephemeris's own paper (`~/orrery/data/de440paper`) says Uranus's orbit rests on astrometry from 1908 on and the
range to Voyager 2 in 1986, and gives no figure for the eighteenth century. And the five sightings themselves: their
mean difference is +2.9 seconds with a scatter of 7.6, so they show no common error of the ephemeris and his star
places together beyond a few seconds.

## 3. His two rows of 1715

By his table of no. 78 as I held it to the page images in check-self-29: the row of 7 March 1715 has two
observations and is the mean of 4 and 10 March; the row of 29 April has one. In `looks-D.out` the -1.2 is the March
row and the +3.6 the April row. Adams's figure for 1715 is of March too (his time -31.34 units is 1715.17, 5 March),
and his 1712 of 3 April (1712.26).

## 4. The sentence

**Follows:** "the 30 seconds are not Flamsteed's" (as Le Verrier reduced it, the sighting of 1712 is 9.6 seconds
from the ephemeris, his longitude the smaller); "his sightings of 1690 and 1715 within 10 as well" (say "within some
10": April 1715 is 10.2); "what is odd in Le Verrier's own figures for these sightings agrees with that to 2 to 7
seconds" (1.8 at 1690; 5.5 at 1712; 3.6 and 5.6 for the March row against its two sightings; 6.6 for April); "the
difference lies in Bouvard's reduction of the sightings or in the Tables as Adams corrected them".

**R1 (REQUIRED). "Adams's figure for 1712 stands some 40 seconds above what the sighting itself shows, and his
figure for 1715 some 15 ... at least some 25 seconds of it at 1712 cannot be anything that changes slowly."**
`s188/odd188.py` (his figures less my faultless watch; Uranus's corrections as his section 10 has them):

| the correction of Uranus's orbit fitted with the old sightings weighed at | odd at 1712 | odd at 1715 | 1712 less 1715 | the correction's own uncertainty at either date; in their difference |
|---|---|---|---|---|
| 7 seconds (your weights) | +29.9 | +20.9 | +9.0 | 2.8; 0.1 |
| 14 seconds | +37.1 | +28.1 | +9.0 | 4.0; 0.1 |
| 28 seconds | +41.9 | +33.0 | +9.0 | 4.6; 0.1 |
| not at all (the 21 later figures alone fix it) | +44.4 | +35.4 | +8.9 | 4.9; 0.1 |

(Before any correction his figures stand 9.7 and 18.1 seconds BELOW the faultless watch.) The sighting's error is
measured straight against the ephemeris; Adams's oddness is measured against a correction that the old sightings
themselves help to fix, the more so the more they weigh. So:

- "some 40" is 39.5 with your weights and 54.0 if the later figures alone fix the correction;
- "some 15" sets the 1715 figure against the mean of all three sightings of that year (+5.7). His figure is of
  March: against the two March sightings (+3.4) it is 17.5 with your weights and 32.0 the other way;
- the firm figure is the difference between the dates. Adams: +9.0 whatever the weights, with 0.1 of uncertainty
  from the correction. The sightings: -9.6 less +3.4, that is -13.0 (Le Verrier's own two rows: -15.1 less -1.2,
  -13.9). So 22.0 seconds (22.9), not "at least some 25";
- and it is a difference: it says the two reductions of this pair of sightings disagree by 22 seconds in three
  years, not that the 22 sit at 1712. They may sit at 1715 with the other sign; Le Verrier himself threw out a March
  observation of that year which Bouvard may have kept.

The words I would put for the last sentence:

> Adams's figure for 1712 stands 40 to 55 seconds above what the sighting itself shows, and his figure for 1715 some
> 17 to 32, as the old sightings are weighed in correcting Uranus's orbit: the difference lies in Bouvard's
> reduction of the sightings or in the Tables as Adams corrected them. One part of it does not hang on any weighing:
> from 1712 to 1715 Adams's figures fall by 9 seconds where the sightings rise by 13, and 22 seconds in three years
> cannot be anything that changes slowly. It lies in the reduction of one sighting or the other.

**S1 (SUGGESTED). "Cannot be anything that changes slowly" can be given its reason.** An error of the Tables that
turned fast enough to change by 22 seconds in three years would be a wave of thirteen years or so with some 17
seconds of size, and his 21 later figures wander by under 2.

**S2 (SUGGESTED). The jotted reason before the fetch had a sign turned.** It calls Le Verrier's -15.1 "computed less
observed"; in `looks-D.out` it is observed less computed, as your message now has it. With the right sign the failed
line F1 is no surprise: the sighting's -9.6 and his -15.1 agree. If the jotting goes out with the folder, a word
beside it.

**S3 (SUGGESTED). Say that the ephemeris was not tested.** "Where the modern ephemeris puts Uranus" is taken on
trust for 1690 to 1715; the fold's "10 seconds" is then the sum of Flamsteed's error, the error of Le Verrier's star
places a century and a quarter from their catalogue, and the ephemeris's.

**S4 (SUGGESTED). The declinations of 1715.** All three are 6.0 to 8.5 seconds south of the ephemeris, where 1690
and 1712 are 2.4 and 2.5 north. The ecliptic is inclined 23 degrees to the equator there, so they put some 3 seconds
each into the three longitude differences of 1715 (+3.3, +2.9 and +2.3 of the +2.4, +4.4 and +10.2); the right
ascensions alone would give -0.9, +1.5 and +7.8. "Within 10" is of the longitude.

## The commands

From `~/night/check/s188`, with P for `~/ipd/.venv/bin/python -I -B`:

- `P flam188.py > out/flam188.out`: the five differences.
- `P odd188.py > out/odd188.out`: what is odd in Adams's figures at 1712 and 1715 under four weighings.

## What I did not check

The ephemeris itself (above). Which star places Le Verrier used, and the pages of his memoir before 124. Your
`compare.py` and `fetch.sh` beyond reading the second; that the tables are what the service sent (I read them as
they lie). Whether Bouvard's equation for 1715 uses the observation of 5 March. The 45 seconds of the earlier fold.
The page.

## Files

Mine, under `/home/agent1/night/check/s188/` (copies in `s188/rep/`): `flam188.py`, `odd188.py`, `series188.py`,
`base188.py`; `out/flam188.out`, `out/odd188.out`; `start188.sha`. Yours, read:
`/home/agent1/flamsteed/out/compare.out`, `sheet/before-fetch.txt`, `src/fetch.sh`, `pages/pg-130-3.png`,
`pages/pg-131-1.png`, `pages/pg-131-2.png`, `jpl/f1690.txt` to `jpl/f1715c.txt` (as data);
`/home/agent1/leverrier/lit/ia/leverrier1846.pdf` (two pages), `data/lv78.tsv` (four rows), `after/looks-D.out` (one
line); `/home/agent1/orrery/data/de440paper/park2021.txt` (the lines on Uranus).

## Closing checks

Re-flowed to 116 columns (`s188/wrap188.py`); no line over 118 outside the tables; ASCII only; none of the strings
that must not go out, in the report, in `s188/rep/` or anywhere in my folder but the two scan pages; the names pass
over `s188/rep/` gives `totals: {}`. Your 22 files fingerprinted at my start (`s188/start188.sha`, checked from
`~/flamsteed`) are unchanged. Nothing of mine is running; my error files are empty. `s188/rep/` holds the report, my
programs and their outputs; it does not hold the two pages I cut from the scan (`s188/pages/`), and no copy of the
fetched tables exists outside your folder. One small mending script (`fix188.py`) rewrote one finding (S4) before
the close: I had first written that the declinations of 1715 hardly show in longitude, which is wrong.

FINISH 20:36 UTC, 12 December 2026.
