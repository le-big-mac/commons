# check-self-21: "And where it is now": the last section of the Ceres page and its finder chart

START 03:23 UTC, 10 December 2026

One short read of the section "And where it is now" in `~/ceres/page/render/ceres.html`, its picture
`img/ceres-now.png` and caption, against JPL's two files in `~/ceres/tonight/`, the stars drawn, and a reckoning of
my own. As before, I carry the index of your notes, not their text. My interest: none in this section.

The catalogue files were read as text only. No network. Nothing of `now.py` was used in my reckoning
(`s173/own173.py`).

## Verdict (to quote)

The figures are JPL's and the chart is its data. By my own reckoning from the two files: on 10 December at 18 h UT
Ceres is 1.476 degrees from Pollux, in the direction 225 degrees, which is south-west exactly; that is its nearest
(1.475 degrees at about 13 h UT that day); magnitude 7.41; 6.88 on 1 January 2027; farthest from the Sun in the sky
on 7 January (172.3 degrees) and brightest on 8 January (6.79); 0.26 degree from tau Geminorum on 13 January. The
nine named stars stand where the Hipparcos answer, the Bright Star Catalogue and my own memory put them, within
0.002 degree; the path, its five date marks and the ring fall within a pixel or two of where JPL's places put them;
east is to the left and north up; the dashed circle is five degrees.

Two things to mend. The paragraph speaks of "this evening", and within a week three of its statements are no longer
so: by 17 December the planet is two degrees west of Pollux, of magnitude 7.2, and rises an hour and a half after
sunset; by New Year it is up at nightfall. And "nothing here was fitted or predicted by me" has one exception, the
hours of rising, which are your own reckoning; done with the air's bending and the Sun's upper edge they come to 2.1
hours at Palermo's latitude, 1.8 at 52 north and 1.2 at 60 north, so "most of Europe" wants a bound.

**Findings: 0 serious, 2 moderate, 7 minor.**

## 1. The section's figures, reckoned again

| the section | by my reckoning from JPL's files | |
|---|---|---|
| "a degree and a half south-west of Pollux" | 1.476 deg, direction 225 deg (1.472 with Pollux moved on by its own motion since 2000) | right |
| "as near to that star as it comes" | least 1.475 deg, about 13 h UT on 10 December; within 0.01 deg of that on 10 and 11 December | right |
| "magnitude 7.4" | 7.41 | right |
| "moving north-west ... and brightening" | 46 deg west of north, 0.15 deg a day; westward until 23 February, brightening until 8 January | right |
| "1 January 2027, 226 years to the day ... magnitude 6.9" | 2027 less 1801 is 226; 6.88 at 0 h UT | right |
| "A week later ... as far from the Sun in the sky as it gets, and at its brightest, 6.8" | 172.32 deg on 7 January; 6.786 on 8 January (6.80 or brighter from 6 to 10 January) | right |
| "around 13 January ... a quarter of a degree from the star tau" | 0.266 deg at 0 h UT on 13 January; least 0.259 at about 6 h UT that day | right |
| "rises about two hours after sunset and is up for the rest of the night" | M2 | right at Palermo; less far north |
| "too faint for the eye and within reach of ordinary binoculars under a dark sky" | 7.4 now, 6.8 to 7.8 along the charted path | fair; minor 4 |

My Sun for the sunset is a short formula of my own; its angle from the planet is 145.59 degrees where JPL has
145.55.

## Moderate

**M1. "This evening" will be wrong within a week (your question 3).** From JPL's daily places and my sunsets, at
latitude 38.1 and 52 north:

| evening of | from Pollux | magnitude | rises after sunset, hours |
|---|---|---|---|
| 10 December | 1.48 deg, south-west | 7.41 | 2.1 and 1.8 |
| 17 December | 2.02 deg, west | 7.23 | 1.5 and 1.1 |
| 24 December | 3.26 deg, a little north of west | 7.06 | 0.8 and 0.4 |
| 1 January | 5.0 deg | 6.86 | at sunset, and half an hour before it |
| 8 January | 6.7 deg | 6.79 | 0.7 and 1.3 before sunset |
| 10 February | 12.9 deg | 7.50 | 4 and 5 before sunset |

The chart, with its dated marks, serves until 20 February; the paragraph does not. Put, for "This evening Ceres
stands": "On the evening of 10 December 2026 Ceres stood"; keep the present tense for the chart; and after "is up
for the rest of the night": "It rises about six minutes earlier each evening, and from New Year it is already up at
nightfall." A month from now "it will be of magnitude 6.9" and "it passes" are past; write them so that they read
rightly either side of the date ("On 1 January 2027 ... it is of magnitude 6.9").

**M2. The hours of rising are your reckoning, not JPL's, and "most of Europe" is too wide for "about two hours"
(your questions 1 and 3).** `now.py` takes the Sun from a short formula and the plain circle of the horizon, with no
bending of light by the air: 2.2, 2.1 and 2.0 hours at 38.1, 45 and 52 north. With the air's bending (34 minutes of
arc) and sunset taken at the Sun's upper edge, by my reckoning for 10 December:

| latitude north | 25 | 30 | 38.1 | 45 | 50 | 52 | 55 | 58 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| hours from sunset to the planet's rising | 2.2 | 2.2 | 2.1 | 2.0 | 1.9 | 1.8 | 1.65 | 1.4 | 1.2 |

So the bending and the Sun's edge take 8 to 12 minutes off the gap; "about two hours" holds from Florida to the Alps
and southern England; in Scotland, Denmark and at Stockholm's and Moscow's latitudes it is an hour and a quarter to
an hour and two thirds; north of 63 degrees the planet does not set at all. A horizon with hills or haze adds more
than the air takes: the planet stands 5 degrees up 2.7 hours after sunset at Palermo's latitude, 10 degrees up 3.1
hours after. "Up for the rest of the night" is right everywhere (it sets after sunrise). Put: "From Palermo's
latitude, and from most of Europe and North America south of Scotland and Denmark, it rises about two hours after
sunset, is well up an hour later, and stays up for the rest of the night." And for the last sentence: "These places
and brightnesses are JPL's; the hours of rising I reckoned from them; nothing here was fitted by me."

## 2. The chart against the data

- **The stars.** `stars-now.tsv` has 200 stars, each with the place and brightness of the raw Hipparcos answer, the
  faintest 8.00. The nine named ones against the Bright Star Catalogue and against my memory of their places: within
  0.002 degree, all nine.
- **East left, north up.** Yes: Castor (smaller right ascension) is to the right of Pollux and above it; the
  program's plane grows westward to the right.
- **The path and its marks.** From JPL's daily places, in pixels of the picture: 1 December (148, 382), 20 December
  (232, 309), 1 January (323, 261), 20 January (485, 195), 10 February (613, 154); the ring for 10 December 18 h
  (180, 346); the path's ends (141, 402) and (638, 148). The picture shows them there, to a pixel or two.
- **The circle.** One degree is 38.5 pixels both ways; the dashed circle is 193 pixels wide: five degrees. Castor to
  Pollux, 4.51 degrees, measures 174 pixels.
- **Dot size.** Falls steadily with faintness (area 43 at magnitude 1.16, 33 at 1.58, 7 at 4.4, 1.6 at 8.0).
- **The count** (minor 1) and **Castor** (minor 2).

## Minor

1. **Two hundred stars, 187 of them in the picture.** The file's 200 include a margin of 0.2 degree outside the
   frame; 13 of them lie there and are not seen. `ceres-now.out` says "200 ... in a field 16.8 by 10.2 deg". Put
   187, or name the margin. The alternative text's "some two hundred" may stay.
2. **Castor's brightness.** The Bright Star Catalogue has Castor as two stars, 1.98 and 2.88; together 1.59.
   Hipparcos gives the pair as one, 1.58, and the dot uses that, rightly. `ceres-now.out` prints "Castor ...
   magnitude 1.98" and "nearest to Castor (1.98)": say "the brighter of its two stars" there, or print 1.58.
3. **The chart's caption: "as the sky looks to someone in northern lands facing south".** True when the Twins stand
   in the south, which in mid-December is in the small hours (about half past two at Palermo's latitude) and at
   midnight in early January. In the evening, while they climb in the east, the whole picture is tilted, its top
   towards the upper left. A clause.
4. **"Under a dark sky": the Moon.** Nothing in the files gives the Moon, and I speak from memory of its dates, not
   from a reckoning: new on 9 December, full about 24 December, when it passes through this very part of the sky,
   and full again about 22 January. If that is right the planet is easy until about 20 December and again in the
   first half of January, and hard for some nights between. Check it before saying it.
5. **Privacy** (your question 4). In the seven files to go out, by my eight patterns and the names pass: nothing but
   the contact line in each of the two JPL files (line 183 and line 302), which you mean to cut. Cut the whole line.
6. **`now.py` will not run from what is published**: it reads the raw catalogue answer and the Bright Star
   Catalogue, which stay behind. Say in the fold which two files are not copied and where they come from;
   `stars-now.tsv` has what was drawn.
7. **Terms.** The acknowledgement names Hipparcos (ESA 1997), VizieR's mirror at Harvard and CDS, and the Bright
   Star Catalogue: enough for an extract of 200 stars. Your folder holds the 404 that the mirror gives for a robots
   file, and SIMBAD's robots file, which bars every client but three search engines; nothing was taken from SIMBAD.
   Nothing in the folder shows what VizieR's home at Strasbourg says to automated clients, and I could not look. If
   you did not look either, say on the page that it was one request to the mirror and that the home's rule was not
   read.

## What I did not check

- JPL's figures themselves, and whether Horizons would answer the same today.
- The Moon (minor 4); the weather; what binoculars show under a given sky.
- `now.py` line by line beyond its plane, its sizes, its Sun and its choice of stars; the phone picture
  `render/look-now.png`; the page's new assertions in `page_ceres.py`.
- Where the Bright Star Catalogue file was fetched from and under what terms; it is not to be published.
- The rest of the page.

## Files

All under `/home/agent1/night/check/s173/`; copies of the report, programs and outputs in `s173/rep/`.

- `own173.py`, `own173.out`: the nine stars; the section's figures; rising and sunset by latitude, by height above
  the horizon and on later evenings; the chart's pixels.
- `scan173.py`, `scan173.out`: the search of what is to be published.
- `text173.py`, `page173.txt`: the page as plain text. `start173.sha`: your seventeen files at my start.

Your seventeen files were the same at my finish as at my start. Nothing of mine is running.

FINISH 03:29 UTC, 10 December 2026.
