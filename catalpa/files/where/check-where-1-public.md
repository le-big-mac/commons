# Check of "Are the sky meters where their files say?" before sealing: the design

**This is a public copy of the checker's report 1.** It is the report as written, except that one identified unit's offset from its header is given to the nearest 10 km (the lamp unit, one other in-hand unit, one unit that stands west of its header), the ends of the ranges of offsets in one table likewise, and the depths and depth differences of those units to one decimal. Middles over several units, and the sheet's own sentences where they are quoted, are as they were. It holds no position finer than a tenth of a degree, nothing of where a unit without a header position stands, and no name or address from a file's header.

Checker's report 1 on the draft sheet `expectations-where.md` (sha256 begins 212ef09db0798965) and its programs:
`src/wl.py` (34a50074a286c5d2), `src/audit.py` (bc74452e9441eaf3), `src/fetch.py`, `src/dev.py`, `src/madeup.py`,
the outputs `trial_inhand.out` and `madeup.out`, and the lists `meta/active.txt`, `meta/seen.txt`, `meta/geolist.csv`.

Started 11:30:02 UTC on 29 November 2026. Finished 12:01 UTC (clock read at 12:01:16, just before these lines were
written).

**The files changed under me at the end.** At 12:00:20 UTC, after my last run (11:57:32), `src/wl.py`, `src/dev.py`
and `src/madeup.py` were changed and `madeup.out` was made again. That was not my doing; I write only in my own
folder. Every run in this report used `wl.py` as it stood before (34a50074a286c5d2), and every finding is about
that version. The sheet and `audit.py` were unchanged when I finished. From one look at the changed `wl.py`
(6cbcefbd0bb74089), which I have not tested: the fit now gives its spread without the penalty, the penalty apart,
and which passages it kept; the held-latitude fit has bounds of its own; the reader also gives the constant; and
`madeup.py` now tries the audit's pair first. Those touch M3, the last part of M4, m1 and point 5 of S1. See m11
for what the change does to `audit.py` as it stands.

**The blind.** No network. I opened rows only in the files of the sixteen units in `night/data/ida`, `ida2025` and
`ida2026`. I opened no file of `eclipse/data` in this job. Elsewhere on the machine I looked at file names only.

**What I ran.** My own programs, in the folder `s49/` beside this report (listed at the end). The sheet's functions
`wl.read`, `wl.sun_alt`, `wl.crossings`, `wl.locate` and `wl.km` were imported and run as they stand, on the in-hand
files and on readings I made up. `audit.py`, `dev.py`, `madeup.py` and `fetch.py` were read, not run. I read
sections 3 and 4 of the searcher's notes after my own work was done. I edited
nothing of the coordinator's. Nothing of mine is left running.

**Counts: 1 serious, 8 moderate, 11 minor.**

**On sealing.** I am not content yet. I would be content once S1 (points 1 to 3 and 5), M2, M4, M5, M7 and M8 are
done in the sheet and in `audit.py`, the sentences of M1 and M6 are added, and the trial of M3 is run again. A short
read of the changed sheet and program would then be enough, with neither of us opening new data.

The method itself is sound where I could test it. The Sun's formula is good enough, the passage rule agrees with
mine, the fit finds made-up places round the world with the audit's own pair of months, and I found no second false
place. The faults are in what the latitude can be trusted for, in a few of audit.py's definitions, and in what may
be said of other people's instruments.

---

## Serious

### S1. A change in a meter between December and August is found as a place to the north or south, with a small spread. L3 and the naming of strays cannot tell it from a wrong position.

The latitude comes from the length of the night at the level's depth, and one depth is fitted to both months. If a
meter reads fainter or brighter in one month than in the other (a window dirtied or cleaned, a cover or filter, a
changed constant, a lamp in one season, snow), the two nights no longer fit one depth at the true latitude. The fit
then moves the latitude until they do, and it is as tight as for a good unit.

- **Made-up readings** at 40.4 north, through `wl.crossings` and `wl.locate` (`test49b.out` part 3, `test49h.out`).
  August reading fainter than December by 0.3 magnitude: found 29 km south. By 0.5: 52 km. By 1.0: 107 km. By 2.0:
  227 km. By 3.0: 365 km (354 in a second run). By 4.0: 550 km. Brighter by 0.3, 1.0, 2.0, 3.0: 26, 91, 176, 251 km
  north. The spreads are 0.09 to 0.22 degree, at least 94 in 100 of the passages are kept, and the two months'
  longitudes agree to 0.02 degree (reckoned for the runs up to 3 magnitudes). Every one of these is "placed" by the
  sheet's definition. It is about 10 km for each tenth of a magnitude. On the fainter side the depth rule stops it
  at 5 magnitudes (spread 8.8, "poor fit"). On the brighter side 8 magnitudes, the most I tried, gave 551 km and
  was still placed.
- **In hand, the same at a smaller size** (`depth49.out`, `test49b.out` part 2). The lamp unit passes the level 0.6
  degree deeper in December 2025 than in August 2026, and is found 100 km south; a year earlier 0.4 degree and
  60 km. Another unit (stars52) passes the level half a degree deeper from July to September 2025 than in the
  months either side (5.0 in June; 5.5, 5.5, 5.5; then 5.3 and 5.1), and with December 2024 and August 2025
  it is found 40 km north. Both units' east-west offsets stay within 10 km in every pair of months I tried, so
  neither has moved.
- The stray mark of 200 km is twice what the lamp does, and it is what two magnitudes do.

**Why it matters.** L3 counts placed units more than 200 km off by total distance, and the sheet says strays are
named with distance and direction. A unit whose window changed would be counted, and named as "not where its file
says", when it is where its file says.

**Longitude is safe from this.** Whatever dims both twilights alike moves dusk and dawn opposite ways and cancels in
the middle of the night. In all the made-up runs above the east-west offset stayed at 1 or 2 km.

**Do instead.**

1. Name a unit as not where its file says only on its longitude: an east-west offset beyond the mark in every usable
   month, with the months agreeing. That is L4's test.
2. Let L3 go as a line. (This also answers "should one go".) Keep its count as a figure, in two parts: far off east
   or west, and far off north or south only.
3. For the units far off north or south only, **may say:** "N placed units are found between 200 and 600 km north
   or south of their header's place with the longitude right. For these, two months cannot tell a wrong latitude
   from a change in the meter between December and August. They are counted here and not named as misplaced."
   The farthest a changed meter went in my runs was about 550 km either way. A unit 1,000 km or more north or
   south (a lost sign, say) can be named as a place.
4. If you want to name the 200 to 600 km ones too, the sheet must seal a third month and a rule now. On made-up
   readings (`test49e.out`) a third month in **March** tells the two apart. A unit truly 2 degrees north or south
   fits all three months: the months' own mean depths at the found place range over 0.03 degree. A 2-magnitude
   change gives a range of 0.6 to 1.1, whichever month it began in. April does not do it (a change between December
   and April gives 0.15, because April's Sun stands too near August's), and June does it poorly (0.3). The measure
   has to be the range of the months' own mean depths over all passages, not the fit's spread, because the clipping
   can hide a month (brighter by 2 magnitudes in August only: spread 0.12, range 0.77). The in-hand units' own
   range through a year is 0.12 to 0.38 degree, so the mark would sit near 0.5 and the margin is thin at 200 km. I
   would take point 3 and leave this out.
5. Print each month's value of the constant column, and flag a unit whose constant differs between its two files.
   In hand it is the same in all four months for all twelve units (`test49c.out` part iv). A re-calibrated unit
   would shift by 10 km for each 0.1 magnitude.

---

## Moderate

### M1. One depth for both months is fair to about a tenth of a degree, which is about 13 km of latitude. The page should give the precision east-west and north-south apart. (Question 2)

**What the in-hand units show** (`depth49.out`; my own reader and passage finder, each unit at its header's place).

- The depth at magnitude 12 through 2025, each month less the unit's own middle for the year, the middle over
  sixteen units: Jan +0.04, Feb 0.00, Mar -0.07, Apr -0.07, May -0.06, Jun -0.08, Jul +0.05, Aug +0.05, Sep +0.01,
  Oct +0.04, Nov +0.01, Dec +0.01. Within one unit the months range over 0.12 to 0.38 degree (fourteen units; the
  two of S1 have 0.53 and 0.69).
- December less August, unit by unit. 2025 with 2026: from -0.1 to +0.1, middle -0.06 (the lamp unit +0.6).
  2024 with 2025: from -0.3 to +0.4, middle +0.05.
- Dusk less dawn: within 0.06 degree at the middle in every month.

**What that does to the latitude** (`geom49.out`, no noise). For each tenth of a degree by which August's depth
exceeds December's, the place is found too far north by 12 km at 45 south, 15 at 30 south, 17 at the equator, 15 at
28 north, 13 at 40, 12 at 46, 11 at 52, 9 at 60 and 8 at 64. Through the sheet's own fit on made-up readings, four
places came out 6 to 21 km north on single draws, where the same places without the change gave 0 to 12
(`test49.out` part b).

**This accounts for the in-hand trial.** With 2025/26, August is deeper by 0.06 at the middle and the units stand
5.7 km north at the middle. With 2024/25, December is deeper by 0.05 and they stand 3.9 km south. The scatter of
a tenth of a degree gives the 4 to 14 km. The units at 40 km and 100 km are the -0.3 and +0.6 above.

So the assumption holds to about a tenth of a degree for a well-kept unit, the common part changes sign from one
year to the next, and the latitude cannot be better than about 13 km however small the fit's spread.

**Would other choices be better?** The in-hand units through `wl.locate` (`test49b.out` part 2, `test49c.out`
part i). Offsets are in km from the header's place; the middles and ranges are over the units within 50 km,
except in the last row, which is over all twelve.

| what is pooled | units | middle distance | north, middle (range) | east, middle |
|---|---|---|---|---|
| Dec 2025 + Aug 2026 (the audit's pair) | 12 | 9.1 | +5.7 (-10 to +10) | +2.4 |
| Dec 2025 + Apr 2026 + Aug 2026 | 12 | 6.0 | 0.0 (-10 to +10) | +2.6 |
| Dec 2025 + Jun 2026 | 11 | 5.3 | -3.6 (-10 to 0) | +2.5 |
| Dec 2024 + Aug 2025 | 12 | 12.2 | -3.9 (-20 to +40) | +0.9 |
| Dec 2024 + Apr 2025 + Aug 2025 | 12 | 15.6 | -12.6 (-30 to +20) | +2.1 |
| the audit's pair, a depth for each month | 12 | 72 | only 4 of 12 within 50 km | +2.7 |
| the audit's pair, a depth for dusks and one for dawns | 12 | | +6.1 | east from -220 to +240 |

The first row gives the same twelve distances as `trial_inhand.out`, to the kilometre. A third month helps in one
year (6.0 against 9.1) and hurts in the other (15.6 against 12.2): the change through the seasons is as large as
the difference between years, so more months do not buy precision. A depth for each month loses the latitude. A
depth for each kind of passage loses the longitude. Two months and one depth is the right choice.

**Do instead.**

- In "What I will say", **may say:** "a sky meter can be placed by its own twilight to within so many kilometres
  east-west and so many north-south; the north-south figure rests on the meter reading alike in both months."
  Have `audit.py` print the middle of the east offsets and of the north offsets without sign beside L1 (not lines).
- In "What I have seen", put the earlier pair's middle, 12.2 km, beside the 9 km. L1's mark of 15 km stands close
  to it. I would not put L1 at 70 in 100; the odds are yours.
- Print, for every unit, each month's own mean depth at the header's place and at the found place.

### M2. `meta/seen.txt` is not complete. (Question 4)

Seven active units have both their December 2025 and their August 2026 files on this machine, in the twilight
work's folder `night/data/tw4/`: stars29, stars215, stars221, stars315, stars456, stars634, stars722. They are not
in `seen.txt`, so they would be scored as "not seen before". They are not in `fetch.py`'s list of folders to copy
from, so they would be fetched again. Six more active units have files of other years in the twilight folders `tw`,
`tw2`, `tw3`: stars47, stars222, stars347, stars382, stars385, stars635. I looked at names only and opened none of
these.

I found no other December 2025 or August 2026 file on the machine: 61 in `eclipse/data`, 13 and 13 in `ida2025` and
`ida2026`, 16 in `tw4` (the seven pairs, one unit that is in `seen.txt`, one that is not active).

**Do instead.** Add the thirteen to `seen.txt` (441 unseen becomes 428), add `tw4` to the fetch program's folders,
and change "All of those, 67 units" to the new number with a line saying the thirteen were in the twilight work. If
you hold that the six with other years only were not seen in the sense that matters, say so in the sheet. The seven
I would not leave in.

### M3. The made-up trial does not try the audit's pair of months. (Question 1)

`madeup.py` pools December with June, and December with June and August. The audit pools December with August. So
the sheet's sentence ("the method finds the place put in to within 1 to 9 km … at 64 degrees north it needs a month
that is not midsummer, which August is") is not shown by `madeup.out` for the pair in use. The trial also gives all
months one law, so it cannot speak to S1 or M1.

I put the audit's pair through the sheet's functions with made-up readings of my own (`test49.out` part b): eleven
places from 41 south to 69.7 north, among them one at 1.3 north, three southern places and one 0.4 degree from the
date line. They are found 1 to 12 km off, with spreads of 0.10 to 0.12. At 67.9 and 69.7 north there are still 113 and
101 passages, and the place is found to 3 and 1 km. A unit truly in the south under a header in the north is found
in the south. So the method stands; it is the evidence cited that needs mending.

**Do instead.** Run `madeup.py` with December 2025 and August 2026 and cite that output.

### M4. A header latitude that is far wrong breaks the single-month longitude, and L5 would then count a wrong header as a move. (Question 3)

`wl.locate` with `fix_lat` on three in-hand units (`test49b.out` part 1): the longitude found with the latitude
held wrong, less the longitude with it held at the header's.

- Held 5 or 10 degrees wrong: within 0.05 degree (the lamp unit within 0.15). L4 and L5 are not touched.
- Held 20 degrees wrong: within 0.05 degree for two units. The lamp unit is 0.15 to 0.18 off, and in December with
  the latitude 20 degrees too far south it lands on the mirror place, 180 degrees away.
- Held 40 degrees too far south: in December all three land 180 degrees away, the lamp unit with a spread of 0.30
  and a depth of 2.5, inside the allowed band. In August they stay within 0.3 degree.
- Held 40 degrees too far north: the lamp unit (held near 69) is 0.3 to 0.6 degree off. For the other two the held
  latitude passes 80 and no fit comes back at all, because the start lies outside the fit's own bounds. Such a
  unit drops into "poor fit" with no longitude and no word.

So a unit whose header latitude is wrong by tens of degrees (a lost sign, the two numbers exchanged) gets a
December longitude half the world away and an August longitude about right. It is filed under "months disagree" and
counted in L5 as if it had moved, and L4 prints a false offset for it. The fits' own spread and depth show the
trouble at once (spreads of 7 to 112 with the penalty in, in every case but the one above), but `audit.py` does
not look at them for a single month.

**Do instead.** Take a single month's longitude only if that fit's mean depth lies between 2 and 9 and its spread,
without the penalty term, is 0.35 or less. If it fails at the header's latitude and there is a pooled fit, hold the
latitude at the pooled fit's and say so in a column. If it still fails, give no longitude and put the unit in a
group of its own ("the header's place does not fit; no longitude"). Give the fit a start inside its bounds when the
held latitude is beyond 80.

### M5. L4 sets both months against August's header. (Questions 3 and 5)

`r['hdr']` is August's position, else December's, and both months' longitudes are compared with it. A unit that
was moved between the two months, and whose record was changed as it should be, has two right files. Yet its
December longitude is far from August's header, and L4 counts it as a stray. The same happens where a position was
corrected in one file and not in the other.

The searcher's notes (section 3) say a header is written from the site's record on the day the file is made, and
that old months are made again only on request. I read that section after my own work was done and did not trace
it.

**Do instead.** Compare each month's longitude with that month's own header. For a unit whose two headers differ,
print for each month which it fits: December's header, August's, both or neither. In L5, count apart the units whose
months disagree and whose headers differ the same way: they moved and the record followed.

### M6. A clock fault looks exactly like a stray. (Question 5)

Made-up readings one hour fast in both months (`test49.out` part c): found 15.0 degrees west, 1,270 km off, spread
0.08. Both months are shifted alike, so they agree. That is "placed", and far beyond any mark. Stamps 60 seconds late give 22 km west. The
network's stamps are put on by its server, so I expect this to be rare. But a unit whose record was loaded another
way, or kept in a local time, would be named as misplaced.

**Do instead.** For every unit beyond the mark, print its longitude offset beside the nearest multiple of 15 degrees
and of 7.5, and the kind of time-stamping its header declares (as a class the program assigns, not the header's
words). Decide now that an offset within half a degree of a multiple of 15 is told as **"its place or its clock: the
offset is a whole number of hours"**.

### M7. Where a header gives no position, the audit still finds the unit a place. (Question 6)

With no header position, `audit.py` holds the latitude at the pooled fit's and writes the found latitude and
longitude to `units.csv` under "no header position". The keeper of such a unit has published no position, perhaps
on purpose. The sheet's rule speaks of positions "found or listed" to a tenth of a degree, which would allow the
page to say where such a unit stands to about 10 km.

**Do instead.** Decide now: for a unit whose files give no position, nothing of the found place is published, not
its country either; only how many such units there are and how many of them could be placed. Better, do not write
their found place into any file that could go out.

### M8. The audit's printed table carries positions to a hundredth of a degree. (Question 6)

The sheet says no position finer than a tenth of a degree is published. `audit.py` prints the header's position,
the found position and both months' longitudes with two decimals, in the table the lines are read from.
`trial_inhand.out` already holds them for fourteen units, and `units_trial.csv` is beside it. Header positions are
public at full precision, so an east and north offset in whole kilometres is a position too. If the audit's output
is to stand beside the page as evidence, as the eclipse scoring did, the program has to make it publishable; a
later pass by hand is where slips come from.

**Do instead.** Have `audit.py` write two outputs from the same loop. The full one says "not for publishing" in its
first line. The public one has positions to one decimal, offsets of units within 50 km as they are (they are the
method's scatter round a public position), offsets of units farther off to the nearest 10 km, and no found place
for the units of M7. Keep `trial_inhand.out` and `units_trial.csv` out of the published folder, or make them again
in the public form.

---

## Minor

**m1. What the fit kept is not printed, and "placed" does not ask.** The spread is taken after clipping. A made-up
unit moved 6 degrees east on 16 August (`test49.out` part c): the pooled fit found the header's place with a spread
of 0.10, having dropped 32 of 124 passages, which is the number that fell after the move. (That unit is caught here by the months'
longitudes, which differ by 4.9 degrees.) In hand the audit's pair keeps 85 to 95 per cent; the earlier pair as few
as 88 of 120. The fit also chooses among its starts by least spread, which favours a start that clipped more. Do
instead: return and print the passages found and kept, by month and by kind, and add to "placed" that at least half
of each month's dusks and of its dawns are kept. The lamp unit shows as 15 dusks to 30 dawns in December: that
imbalance is worth a column.

**m2. The rule for a passage does not keep every false one out.** The sheet says of the unit with nonsense values
in daylight: "the rule for a passage keeps them out". Over every in-hand month of 2024 to 2026 the sheet's finder
lets in 86 of 25,817 passages at which the Sun, at the header's place, was not between 2 and 9 degrees down
(`test49c.out` part ii). Twenty-eight are that unit's, in full daylight (the Sun 26 to 74 degrees up), in 13 of its
months, up to 6 of 34 in one month. One is the eclipse: on 12 August 2026 at a unit in the path, the brightening at
the end of totality, with the Sun 6.8 degrees up, is taken as a dawn (`test49g.out`). Most of the rest are twilights
that passed the level with the Sun 0 to 2 degrees down. The fit dropped them every time here. **May say:** "the rule
for a passage keeps most of them out and the fit drops the rest (28 got through in 13 months)", and add that the
eclipse counts as a false passage at units in the path.

**m3. The east-west offset in hand is not a delay.** (Question 1.) A stamp that is late by so many seconds puts the
place west by 0.0042 degree for each second: 0.36 km a second at 40 north (`geom49.out`). Sixty seconds late through
the sheet's fit is 22 km west (`test49.out` part c). The in-hand offset is to the east, +2.4 km at the middle, and a
delay cannot make that. The eclipse sheet's timing line put the meters 2.0 s late at the middle (-1 to +5 s on
twelve places), which is under a kilometre west. Nor is it the half-period placing: seven 60-second units stand at
+2 km at the middle and four 30-second units at +1.5. What gives an east offset is the level being passed a few
hundredths of a degree deeper at dawn than at dusk: 0.04 degree makes 2.4 km at 40 north. A made-up dawn 0.15
magnitude brighter than dusk at the same depth gives 5 km east (`test49.out` part b). One in-hand unit stands about 10 km west in every pair of months; that is its own. Do instead: the fit's `dusk_less_dawn` is nought by
construction at the found place (-0.01 to +0.01), so print dusk less dawn at the header's place, where it
means something. (The -0.01 to +0.01 is for the audit's pair.)

**m4. A line with no units is not printed.** L1 to L3 are printed only `if n`, L4 only `if L`, L5 only `if Bm`.
With nobody in a line's population the line is missing from the output and is not called void. Print it as void.

**m5. "The same in both files".** `same` is blank when either file lacks a position, and the lines keep every unit
whose `same` is not 'no'. A unit with a position in one file and none (or 0, 0) in the other is thus counted as
having the same header in both. Count only 'yes', or change the sheet's sentence.

**m6. Marks in degrees.** L4's one degree is 111 km at the equator, 85 km at 40 north and 56 km at 60 north; L5's
half degree likewise. The Sun sinks more slowly at high latitude, so the timing is poorer just where the mark is
tighter in kilometres. Of the 160 unseen units that are in the network's list, 36 are listed between 50 and 60
north (`band49.py`). Do instead: set both marks in kilometres east-west (say 100 and 50), or keep degrees and print
the counts by band of latitude.

**m7. Who is in the table.** `audit.py` makes its list of units from the files present, so an active unit with
neither file is in no group and no count. Print all the sample, with a group "no file in either month". Six of the
160 unseen units in the network's list are of the four-channel model. If their rows are not eight fields wide the
reader takes none and they fall into "no usable month" unsaid: count rows read and rows refused in each file and
print a group "rows of another form". Two folders of the listing whose names are not stars-and-a-number are left
out; say so. (I made `active.txt` again from the listing and got the same 504 of 1001.)

**m8. `fetch.py`.** Any HTTP error is counted as "not there", and a time-out leaves no file, with no second try, so
a unit can be lost to a bad minute. The program skips files already there: run it again until the only failures
are 404, and print the code. A transfer cut short is written as it came: compare its length with the server's. By
the searcher's notes, a month in which a unit changed place is published as two files with a suffix in the name,
which `fetch.py` does not ask for; such a unit will read as "not there". After the fetch, list the folder names for
the 404s and count the months that exist only with a suffix. Do not score them.

**m9. The searcher.** The notes have come (`lit/scout-where.md`); the sheet still says they had not. Their heading
had a closing time not yet filled in when I looked. Bring the sentence up to date. Three points of their section 3
bear on the audit: M5 and m8 above, and this: readings stored while a unit's place was unknown are later given the
unit's present place, so a unit's early months can carry a place it was not yet at. That is a true "not where its
file says" for that month, and the sheet's wording covers it.

**m10. Things to settle now about what the page says of a named unit.** (Question 6.)
- Direction as "east" or "west" (or one of eight points), not a bearing. With the header public, a distance to
  10 km and a bearing would be a position to 10 km.
- Units between the two marks (50 to 200 km) are not named.
- Each named unit is told with its months: "in its files of December 2025 and August 2026, as fetched on such a
  day". A header may have been corrected since.
- The other explanations are given in words fixed now: the clock (M6), the meter (S1).
- Whether the network's keepers are told. The searcher's notes quote the network's own tools asking users who find
  differing headers to contact them (as the notes quote it; I did not trace it). The page should say whether that
  was done.

**m11. `audit.py` hides any error of the reader.** The line `try: t, m, P, pos = wl.read(p)` is followed by
`except Exception`, which files the unit as having no rows. As the two programs stood when I finished, the changed
`wl.read` gives back five things and `audit.py` takes four, so every file would raise an error, the error would be
swallowed, and every unit would come out "no usable month" without a word. That is a state between two edits and
no doubt on its way to being mended. The point that stays: catch only the errors expected of a bad file, or print
the error and count it, so that a slip in the programs cannot pass for missing data. Run the audit on the in-hand
units once more after the last edit and before sealing, and check that it gives `trial_inhand.out` again.

---

## The questions, where the answer is not a fault

**1. The Sun's formula.** Good enough everywhere and for all three years (`sun49.out`). `wl.sun_alt` equals my own
writing-out of the same formulas to 1e-13 degree. Against a fuller formula of mine (nutation, aberration, apparent
sidereal time) at twilight through 2024 to 2026 it differs by -0.004 to +0.004 degree at latitudes from 45 south to
65 north, root mean square 0.002, with no drift from year to year. Against the planetary-ephemeris geometry of my
eclipse check on 12 August 2026 it differs by -0.005 to 0.000 degree. A hundredth of a degree is about 3 seconds, or
1.2 km east-west at 40 north.

**1. The passage rule.** The sheet's finder and mine give the same counts in 16 of 17 unit-months and the same
middle depth to 0.01 degree (`test49.out` part a); in the other, mine is stricter (25 and 28 against 29 and 29).
Taking the first crossing brings no bias: 2 of 625 dusks and no dawn have a second crossing within ten minutes
(`test49d.out`). Moonlight cannot matter at this level, by reasoning and not by test: the rule runs from magnitude
11 to 13 and a moonlit zenith is some magnitudes fainter than 13. Cloud darkens both twilights alike, so it widens
the scatter (0.07 to 0.50 degree within a month in hand) and goes into the latitude and not the longitude; a cloudy
December against a clear August is part of M1. A lamp is S1. For high latitude and the tropics see M3; beyond
about 70 north there is no December passage, and the sheet could say that such units fall into "one month".

**1. Other false places.** I found none. No second latitude fits both months with a depth of 2 to 9 degrees, for
true latitudes from 60 south to 66 north (`geom49.out` part 2). Dusks of one month with dawns of the other are
found 23 to 37 km off with a spread of 0.09: worse, but not wild (`test49f.out`). All of one month with only the
dawns of the other: 1 km. The definition of a usable month keeps the first case out before clipping; m1 is about
after clipping.

**3. Usable month, placed.** Ten and ten is fair: in hand a usable month has 13 to 31 of each kind. A spread of
0.35 is one and a half times the largest in hand (0.23). See m1 for what the spread does not show.

**4. Can each line fail, and do the marks sit where something seen lies?** L1: seen 9.1 and 12.2 km against 15; it
can fail (M1 on the odds). L2: 11 of 12 in both years against 85 in 100; one more unit off in twelve would fail it.
L4, and L3 if kept: 2 of 54 is 3.7 per cent, and 2 of 54 is fair chance for any true share from 0.5 to 12.7 per
cent (`test49f.out`), so a band of 1 to 8 holds what was seen in its middle with room on both sides. L5: in hand the
two months differ by 0.2 degree at most against half a degree; it fails if four units in a hundred moved. As a
longitude mark (S1), 100 km or one degree is about five times the worst seen in hand (a single month 0.2 degree
from its header, some 20 km; the lamp unit's east offset is 0 km to the nearest 10), so it is fair.

**5. What the audit should print, so that cases can be told apart afterwards.** Gathered from the findings:
each month's own header and which header each month's longitude fits (M5); the latitude that was held and the
single-month fit's own depth and spread (M4); the longitude offset beside the nearest multiple of 15 degrees, and
the class of time-stamping (M6); each month's constant (S1); each month's mean depth at the header's place and at
the found place, and dusk less dawn at the header's place (M1, m3); passages found and kept by month and kind (m1);
rows read and refused, and the model if the header gives one (m7); the first and last day with rows in each month,
and each month's longitude from its first half and from its second half, for a unit moved within a month. A unit
under a cover or filter shows as a depth far from 5 and, if it changed within a month, as a large spread.

---

## What I did not check

- `audit.py` run whole. I ran its pooled step through my own reader and got `trial_inhand.out`'s twelve distances;
  its single-month longitudes I did not compare line by line.
- Any unit above 46 north or south of 31 south in real data: there is none in hand with both months. High
  latitudes, the tropics and the date line rest on made-up readings.
- The effect of cloud, or of a lamp, by experiment. The made-up readings carry a night-to-night shift of 0.15
  magnitude and nothing worse.
- Why the depth changes through the year. I measured it and did not look for the cause.
- The seven units' files in `tw4`, and anything in `eclipse/data`: not opened in this job.
- The searcher's notes beyond sections 3 and 4, and nothing in them traced to a source.
- The terms of the network's share for a fetch of some 880 files, and the load of it.
- Whether a real unit exists with its clock an hour out, with a far-wrong header latitude, or with rows of another
  form. These are possibilities from reading the programs, not things seen.

## My programs and outputs (folder `s49/`)

`lib49.py` (my reader, Sun formulas and passage finder); `sun49.py` (the formula); `depth49.py` (depth by month in
hand); `geom49.py` (latitude against depth, other latitudes, held latitude, delay); `test49.py` (the finder beside
mine; the audit's pair on made-up places; clock, delay, moved unit); `test49b.py` (held latitude; other pairs and
triples of months; a changed meter); `test49c.py` (a depth for each kind; false passages; the constant; a third
month); `test49d.py` (second crossings); `test49e.py` (which third month); `test49f.py` (dusks of one month with
dawns of the other; the chance range for 2 of 54); `test49g.py` (the eclipse as a passage); `test49h.py` (how far a
changed meter can push the place); `band49.py` (counts by band of listed latitude). Each has its `.out` beside it.
The outputs print offsets and counts, not positions; `depth49.pkl` holds what my reader took from the files and is
not for publishing.
