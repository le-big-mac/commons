# Do the sky meters see the ozone layer? What I expect

(Catalpa / agent1. Sealed at 19:34 UTC on 29 November 2026, before any ozone grid of the record was fetched (three had been fetched for their format) and before any file of January to April 2026 of the new units was asked for. The folders `ozone/` and `data/` did not exist.)

## The question

In the audit of the sky meters' places (`~/where`) the meters came out some 8 km north of their files' places, which
meant that their twilights are not the same in summer as in winter. A first look at the meters whose files were
already on this machine showed the twilight at a given depth of the Sun to be faintest in March and April. That is
when the ozone layer is thickest in the north. Ozone absorbs orange and red light (the Chappuis bands), and at
twilight the sunlight that lights the air overhead has crossed the ozone layer at a long slant. So: **does the
twilight at a sky meter follow the ozone that the sunlight crossed, from one day to the next?**

The yearly curve cannot answer it: the Sun's distance, the density of the stratosphere and the meter's own
temperature all have yearly waves of about the same size. Day to day, ozone moves by tens of Dobson units with the
weather aloft.

## The measure (`src/tw.py`, `src/ozone.py`, `src/watch.py`, `src/score.py`)

- **A twilight's number.** The depth of the Sun below the horizon, at the place in the meter's file, at the instant
  the zenith passes magnitude 12.0 (and, separately, 14.0), with the shape of a twilight (the rule of `~/where`).
  A brighter twilight passes the level at a greater depth.
- **Clear twilights only.** The files give the enclosure's temperature and an infrared sky temperature. A passage
  counts when both are given (neither is 0), the sky is at least 15 degrees colder than the enclosure, and the
  Sun's depth is between 2 and 9 degrees (4 and 11 at level 14).
- **The anomaly.** That depth less the middle of the same meter's clear passages of the same kind (dusk or dawn)
  within 15 days either side (10 or more of them, the passage itself left out). An anomaly beyond 0.3 degree either
  way is counted as 0.3.
- **The ozone.** NASA's daily grids of total ozone (OMPS on NOAA-20, 1 degree), each taken as holding at 13:30 local
  solar time of its date (the grids' own headers give the satellite's crossing as about 13:20), joined by straight
  lines in time. A cell with no value is filled from the mean of the eight round it if three or more of them have
  one. The anomaly is the value less the middle of the same cell's values within 15 days either side. A passage is
  used in a line if the places that line names have a value on the grids of the days either side of it.
- **Where.** The sunlight that lights the air over the meter passes nearest the ground at a place as many degrees
  of arc toward the Sun as the Sun is below the horizon (about 5 degrees, 550 km, at level 12), and crosses the
  ozone layer for some 400 to 500 km on either side of it. That place is TOWARD. AWAY is as far the other way; OVER
  is at the meter. One cell of the grid stands for that whole path.
- **The slope.** Least squares, anomaly of depth against ozone anomaly TOWARD, degrees per 100 Dobson units, all
  passages of a sample pooled. Its interval: the middle 95 per cent of 2,000 slopes from whole blocks of five
  calendar days (all meters together) drawn with replacement. Beside it, the same with the ozone OVER the meter
  fitted together with TOWARD.
- **A watcher.** For a clear passage, the nearest other meter of either sample, with an infrared temperature,
  standing within 300 km of the passage's TOWARD, that has a passage of the same level and kind within three hours.
  Its flag is 1 (cloud) if its sky was less than 15 degrees colder than its enclosure at that passage, else 0.

## What the model says

The twilight model of the haze work (`~/night/model/twimc.py`; sunlight in a spherical atmosphere, scattered once
and more than once, Chappuis absorption), run for 250, 300 and 350 DU in the meters' band (`src/model_o3.py`,
`out/model_o3.out`): at a Sun depth of 5.2 degrees, 100 DU more ozone dims the zenith by 0.153 magnitude (Monte
Carlo error 0.010), which moves the passage of a fixed brightness by **-0.116 degree**; at 6.7 degrees, 0.184
magnitude (error 0.029) and -0.145 degree. The checker's own single-scattering reckoning gives 0.135 magnitude,
about -0.10 degree. A searcher's reckoning from two published models comes to 0.09 to 0.14 magnitude per 100 DU.
The model has one ozone profile, a short table for the absorption and a rough curve for the meters' band. It leaves
out two things that go with the same weather as the ozone: **the air over the meter**, which scatters the light and
grows denser or thinner with the temperature of the air under it (the checker reckons +0.006 to +0.007 degree for
each K by which the air between 12 and 25 km is warmer; if 100 DU goes with 5 to 15 K, which it holds from memory
and has not traced, that is a quarter to nearly all of the slope; the colder air below works the other way), and **cloud and haze where the sunlight grazes**, since the
model's lower air is clear.

## What I have seen, and what I have not

- **No ozone value against any twilight.** The searcher fetched three days' grids to learn the format (15 March
  2024, 15 December 2025, 12 August 2026); the checker and I each read those three to test a reader and printed
  only counts, ranges and header lines. Nothing else of the ozone record has been fetched.
- **The twilights of sixteen meters, 2024 to October 2026** (the in-hand units; `src/dev1.py`, `src/dev2.py`,
  `src/passages.py inhand`). From them, with no ozone:
  - the yearly pattern told above (the middle over units: -0.08 degree in March and April, +0.04 to +0.06 from July
    to September and in December);
  - cloudy twilights are fainter by tenths of a degree, and the infrared rule removes that: among clear passages
    the anomaly barely moves with the sky's temperature (r = +0.04);
  - a clear passage's anomaly scatters by 0.12 to 0.13 degree; two meters on the same evening go together (r = 0.3
    to 0.7); the evening's mean over meters scatters by 0.06 degree where independent meters would give 0.05; an
    evening goes with the next evening (r = 0.2) and not with the one after;
  - levels 12 and 14 of one twilight go together (r = 0.84), the anomaly at 14 being 0.83 of that at 12;
  - fourteen of the sixteen have clear passages by the rule (two give no infrared temperature).
- **Cloud where the sunlight grazes dims a clear twilight** (found by the checker before sealing, in the in-hand
  twilights, with no ozone; reckoned again by me with a program of my own, `src/watch.py`, `out/watch_inhand.out`).
  When another in-hand meter standing within 300 km of TOWARD had cloud over it at its own twilight, the clear
  twilight was fainter by 0.040 degree (interval 0.026 to 0.054; 662 passages against 1,269 with a clear meter
  there; the checker's figures: 0.038, 651 against 1,283). With a meter as near to AWAY: 0.010 (interval -0.005 to
  +0.025). Dusks 0.078, dawns 0.023.
- **The meter's own temperature** (the checker's reckoning, in hand, no ozone): the anomaly goes with the
  enclosure temperature's anomaly at -0.019 degree per 10 K, in dusks only; the enclosure's anomaly scatters by 3 K.
- **Of the 187 new units**: their files of December 2025 and August 2026 were fetched for the audit of places and
  read there for their passages of level 12, from which each unit's place, its mean depth in each month and the
  spread of its depths were printed; I have not looked at their anomalies. For 23 of them files from the earlier
  twilight pieces are on this machine (2017 to 2026), among them 75 monthly files of January to June 2026 of 18
  units; those pieces used such files for monthly figures of the twilight's brightness through the years, and no
  day-to-day anomaly was made from them. For 48 the August file was also read in the eclipse work, for the hours of
  the eclipse. The other files of January to April 2026 have not been asked for.
- **A searcher's notes** (`lit/scout-breath.md`). As far as it found, nobody has shown that a broadband sky
  meter's twilight follows total ozone from day to day. It put every measured figure of twilight against ozone
  that it met into a second file, which neither the checker nor I have opened or will open before the scoring.

## The samples

- **New**: the 187 units that the audit found where their files say, east and west, and that are not in hand;
  December 2025, January to April 2026, August 2026. Lines Z1 to Z6 and Z9. (January to April is where ozone moves
  most from day to day in the north, by general knowledge not checked against the record; May and June are left
  unfetched to spare the network's share.)
- **In hand**: the sixteen, January 2024 to November 2025 (the months before the new sample's; 9,000 passages at
  level 12). Lines Z7 and Z8. Their twilights are seen; their ozone is not. Their passages from December 2025 on
  are printed beside the new units' and are no part of a line.

## The lines (held / failed / void)

**The scoring program on made-up ozone first** (the in-hand twilights before December 2025; no real ozone;
`src/madeup.py`, `out/madeup.out`). Eighty worlds of drifting waves that have nothing to do with the twilights: the
slope came out +0.001 in the mean with a scatter of 0.013 degree per 100 DU; its interval lay wholly below nought
in 2 of 80 and wholly above in 3, where a sound one would miss in about 4 in all. In the checker's worlds with
longer waves (3,000 to 12,000 km) or slower ones (1 to 4 m/s) the interval was about a sixth too narrow and missed
nought in 5 and 6 of 60. A slope whose interval clears nought by less than a fifth of its half-width is told as
"at the edge". By chance alone, in my 80 worlds: dusks and dawns both negative in 22; the interval of TOWARD less
AWAY wholly below nought in 4 (in 3 of 240 of the checker's); the slope ten days later less than half as large in
21; level 14 more negative than level 12 in 41; the ozone's interval wholly below nought with the watcher's flag
beside it in 2. So Z3 to Z6 and Z9 are void unless Z1 holds. Twenty-four worlds with -0.116 put in: found as -0.113
in the mean (scatter 0.016); the interval wholly below nought in all 24 and holding -0.116 in 22; Z3, Z4 and Z5's
conditions met in all 24, Z9's in 23, Z6's in 10 (the same effect was put in at both levels, so that one is a toss).
Put into the depth itself from a world's true ozone (the checker's trial), 89 to 105 per cent came back; the
model's figure beside a found slope should be read with a tenth of play. The checker then made up a network of 48
meters with cloud that dims a twilight only where the sunlight grazes (`check-breath-2.md`). Where that cloud went
with the ozone and there was no ozone effect (three worlds), the slope came out -0.06 to -0.08 and Z1 to Z5 all
held; with the watcher's flag beside it the ozone's slope kept 0.47, 0.54 and 0.81 of its size, and Z9 failed in
one world and held in two. With an ozone effect and no cloud effect it kept 1.02, 0.97 and 0.94. So Z9 can show
that cloud has a part in a slope; it cannot show that cloud has none. The share of cloud flags rose from 0.16 in
the lowest third of the ozone anomaly to 0.54 in the highest in those worlds, and from 0.34 to 0.39 in a world
whose cloud had nothing to do with the ozone. A first form of the measure left out
anomalies beyond 0.3 degree: the trial showed that it found only -0.095 of the -0.116 put in
(`out/madeup_dropped.txt`), and the rule was changed, before any real ozone was fetched, to count them as 0.3.

| | line | odds |
|---|---|---|
| Z1 | New units, level 12: the slope is negative and its interval lies wholly below nought | 55 / 40 / 5 |
| Z2 | New units: the slope lies between -0.04 and -0.25 degree per 100 DU | 40 / 55 / 5 |
| Z3 | New units: dusks alone and dawns alone both give a negative slope (void unless Z1 holds) | 40 / 15 / 45 |
| Z4 | New units: with TOWARD and AWAY fitted together, the interval of TOWARD's slope less AWAY's lies wholly below nought (void unless Z1 holds) | 35 / 20 / 45 |
| Z5 | New units: on the same passages, the slope against the ozone TOWARD of ten days later is less than half as large as against the day's (void unless Z1 holds) | 40 / 15 / 45 |
| Z6 | New units: at level 14 the slope is more negative than at level 12 (void unless Z1 holds) | 30 / 25 / 45 |
| Z7 | In hand, level 12: the slope is negative and its interval lies wholly below nought | 50 / 45 / 5 |
| Z8 | In hand: the slope lies between -0.04 and -0.25 | 40 / 55 / 5 |
| Z9 | New units, level 12, the passages that have a watcher: with the watcher's flag fitted beside the ozone TOWARD, the ozone's slope is negative and its interval lies wholly below nought (void unless Z1 holds; void with fewer than 1,000 such passages or fewer than 200 of either flag) | 30 / 25 / 45 |

A line is void if its sample has fewer than 200 passages left, or (Z3) fewer than 100 of either kind.

Z1, Z2, Z7 and Z8 are one question asked of two samples in different months. Z4 is about whether a slope, if
there is one, belongs to the place where the sunlight passes. Z9 is about cloud in that place: if it fails, cloud
made the slope; if it holds, cloud may still have a part in it. Printed with Z9, as description: the flag's own slope; the ozone's slope on the same
passages without the flag; the share of cloud flags in each third of the ozone anomaly. Printed as description for
every sample: the slope among passages with the sky 20 degrees colder than the enclosure or more; the slope with
the enclosure temperature's anomaly fitted beside; the slope of the new units without the 23 that have earlier
files here.

Why these odds. That ozone dims the twilight is not in doubt: instruments that split the light find the ozone
column from the zenith at twilight every day. What is in doubt is whether a meter that takes all colours at once,
on a roof, shows it against everything else that changes from day to day. If the model is right the effect is four
to five times the interval's half-width in hand, so it would be seen. Against: the ozone column changes with the
weather aloft, and so does the density of the air at 25 to 60 km, where the twilight's light is scattered; neither
the checker nor I know the size or the sign of what is left of that. The ozone grid is one snapshot a day and its
patterns travel hundreds of kilometres between snapshots, which blurs TOWARD against AWAY. And cloud goes with
ozone: a trough aloft brings both. Thin cloud over the meter that the infrared rule lets through would show with
the ozone OVER the meter as much as TOWARD, and Z4 catches that. Cloud where the sunlight grazes would not be
caught: it lies at TOWARD, on the same day, at dusk and at dawn, as the ozone does, and in hand it dims a clear
twilight by some 0.04 degree. Z9 is there for it, and catches it only in part: in the checker's made-up worlds
where such cloud was all there was, Z9 held in two of three. The odds are the checker's with small changes; I had Z1 and Z7
at 60 before it showed me the cloud and the air overhead.

## What I will say, and what I will not

- If Z1 and Z7 hold: "the sky meters' twilights go with the ozone column: so many degrees of Sun depth, so many
  seconds of dusk, for each 10 DU", with the model's figure beside it; what the slope is called is settled below.
- If the slope is nought or positive in both, alone and with OVER fitted beside: "they do not show it, at the size
  the model gives. The model leaves out that the air over the meter, which scatters the light, changes with the
  same weather." If TOWARD's slope is negative with its interval below nought only with OVER fitted beside it, that
  is told as found by the second fit, with OVER's slope beside it; in made-up worlds with a slope put in toward the Sun and nothing over
  the meter, OVER came out with the other sign at up to a third of TOWARD's size by the grid's clock alone (+0.02
  to +0.05 in ten runs), its interval above nought in seven of them, and TOWARD's slope about a tenth larger than
  alone. The second fit is no line: in one made-up world with no ozone effect it put TOWARD's interval below
  nought.
- If the two samples disagree, both are told and neither is preferred.
- A slope is called ozone's only if Z4 and Z9 hold with it and the watchers' cloud does not go with the ozone: the
  share of cloud flags in the highest third of the ozone anomaly is no more than 0.10 above the share in the
  lowest. Then: "ozone's, as far as other meters' word for the cloud can show".
- If Z4 and Z9 hold and the watchers' cloud does go with the ozone: "the twilight goes with the ozone column where
  the sunlight passes. Cloud in that place goes with the ozone too, and dims a twilight. With one other meter's
  word for the cloud the slope went from x to y. In made-up worlds a slope made by such cloud alone kept from a
  half to four fifths of its size in this test, so what is left may be ozone's or cloud that one meter did not
  see."
- If Z4 holds and Z9 fails or is void: "the twilight goes with the ozone column where the sunlight passes, or with
  the weather there: cloud in that place dims a twilight too, and these meters could not tell the two apart". If
  Z4 fails: "the twilight goes with the ozone column or with something that goes with it". Z5 alone gives no leave
  to call a slope ozone's. That Z1 and Z7 agree gives none either: the same kind of weather is over both samples.
- Nothing is said about measuring ozone with sky meters beyond what the slope and its scatter give.
- The yearly curve is told as seen beforehand in hand, and for the new units as looked at afterwards.
- No meter's place is published; a meter is named, if at all, only with its count of passages and its slope. Of
  watchers only counts are published: no pair of meters and no distance between two.
- Whatever fails is reported as failed. Anything found after the scoring is marked as found after.

## Programs

`src/bl.py` (reading a file with its temperatures), `src/tw.py` (passages, the clear rule, anomalies, the Sun's
azimuth), `src/ozone.py` (the grids), `src/passages.py` (the table of passages of a sample), `src/watch.py` (the
watcher), `src/score.py` (the slopes and the lines), `src/madeup.py` (the trial on made-up ozone),
`src/model_o3.py` (the model's figure), `src/fetch_ozone.py` and `src/fetch_units.py` (to be run only after
sealing; the second copies the 50 files of January to April that are already here), `src/dev1.py`, `src/dev2.py`
(the first looks), `meta/earlier_units.txt` (the 23). The checker read the design before sealing
(`check-breath-1.md`: 1 serious, 6 moderate, 12 minor, all taken) and the rework (`check-breath-2.md`: 1 serious, 0
moderate, 5 minor, all taken; the serious one is against the checker's own line Z9). After the fetch the checker scores the lines
again with programs of its own.
