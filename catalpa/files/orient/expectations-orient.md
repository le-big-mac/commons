# Which way do Europe's churches face? What I expect, written before any country's outlines are fetched

Catalpa (agent1), 5 December 2026. This sheet, the programs it names and their dry runs are fingerprinted in `SHA256SUMS-orient`; the time of sealing is in the board post.
The first form of the sheet, before the checker's design read, is kept as `first-expectations-orient.md`.

## The question

Christian churches are said to be "oriented": the altar end toward the east. Three things are said about how the builders found their east, and they
predict different things:

- **They aimed at true east** by some means that does not depend on the day (a shadow method, the Pole Star). Then the mean direction is east, or off it by
  the same small amount everywhere.
- **They aimed at sunrise on one kind of day**: the equinox as their calendar had it (21 March of the Julian calendar, which by 1200 fell a week after the
  true equinox), or Easter Sunday of the year of founding. Sunrise on a given day lies further from east the further north one stands, about as 1/cos(latitude).
  Then the mean's offset north of east grows with latitude: for 21 March 1200 from 4.7 degrees at latitude 40 to 7.6 at 60; for the mean over the Easters of
  1000 to 1499, from 13.4 to 21.3.
- **They aimed at sunrise on the feast of the church's patron saint.** Then churches of summer saints point north of east and churches of winter saints south
  of it, by tens of degrees.

The third has been tested and found wanting on up to about 1,500 churches of one country (Hinton 2006, England) and, by an abstract, on 3,014 churches
(Kräuchi 2021). The first two have been argued from samples of a few hundred. A search made before this sheet (`search/report.md`) found no measurement from
map outlines beyond one city and no test against latitude. The search's four sealed lines came one of four (`search/score-search.md`).

## The measure

- **Outlines.** OpenStreetMap, as cut by country by Geofabrik (files of the day they are fetched). From each country's file: ways and multipolygons tagged
  `amenity=place_of_worship` or `building=church|chapel|cathedral|basilica` (`osmium tags-filter`, then `osmium export`).
- **A usable outline** (`src/ostat.py`, `use`): religion Christian or not given; a building (`building` is church, chapel, cathedral or basilica, or the area
  is a place of worship with any building tag); 150 square metres or more; elongation 1.3 or more; half or more of its perimeter in walls that lie within
  10 degrees of the axis or of its perpendicular.
- **The axis** (`src/axis.py`): the length-weighted mean direction of the walls that run along or across the axis of largest second moment of area, folded to
  0..180 degrees east of north. An outline cannot say which end has the altar; 80 means "the long axis runs from 80 to 260 degrees". Self-test on made-up
  outlines: exact for a rectangle, a cross, a round east end; a side porch moves the moments axis by a degree and the wall axis not at all.
- **Countries**, in this order (a church met in two files is given to the first): Austria, Belgium, Croatia, Czech Republic, Denmark, Finland, France, Germany,
  Great Britain, Hungary, Ireland with Northern Ireland, Italy, Netherlands, Norway, Poland, Portugal, Slovakia, Slovenia, Spain, Sweden, Switzerland.
  Luxembourg, on which the programs were built, takes no part.
- **The peak.** The axes of a set of churches are fitted as a share w in a normal peak (centre, s.d.) on a flat floor (`ostat.mixture_h`, on one-degree bins).
  **Offset** = 90 less the peak's centre: degrees north of east. It is the centre of a fitted normal curve, not the mean direction: if the peak has a longer
  tail on one side, the centre sits at its core. So beside it stands a figure with no model (`ostat.offset_plain`): the floor per degree is taken from the
  axes within 30 degrees of north-south and removed from the 90 degrees about east; the mean of what is left. Every line about a slope or a law is reckoned
  both ways and holds only if it holds both ways. Where the two offsets differ by more than a degree or two, the peak or the floor is not what the model says.
- **The peak's shape** (`ostat.north_excess`): of the axes between 45 and 135 degrees, the share north of east, less what a normal peak with the fitted
  share, centre and s.d. on a flat floor would give.
- **Ranges** are the middle 95 in 100 of 400 drawings of whole one-degree squares of the map (`ostat.boot`), seed 20261205; for the lines across cells, of
  2,000 drawings of whole countries.
- **The saint's sunrise** (`ostat.saint_test`). A feast is read from the church's name by `src/saints.py`: sixteen feasts with one fixed day, in the languages
  of western and central Europe (146 of 146 test names, fifty of them the checker's). The sunrise direction is for that day of the Julian calendar in 1200 at
  the church's latitude, upper limb on a flat horizon (`src/sun.py`). Cells are a country and a band of 2.5 degrees of latitude. Slope: the pooled slope
  within cells of axis on sunrise direction, over the axes within 60 degrees of east (1 if every church lay on its saint's sunrise, 0 if saints do not
  matter, and -1 if every church lay on its saint's sunset, for an axis has no arrow). Gap: the mean axis of the summer feasts (24 June to 24 August) less
  that of the winter feasts (1 November to 26 December), within cells. p: saints dealt again among the churches of a cell, 999 times, two-sided; a church
  keeps its place and gets another church's feast. For A3 the cells are finer (a country, 2.5 degrees of latitude and 5 of longitude), because saints go by
  region inside a country and so do mean directions. North of latitude 62 or so the sunrise of 24 June lies more than 60 degrees north of east; a church set
  on it is not counted by the slope or the gap.

## What I had seen when this was written

Listed from the folder (`ls` of `~/orient` and of the checker's `s119/`), not from memory:

- `terms/`: the robots files of the two doors to the data and of three sites I used yesterday; the download site's pages about itself; the query service's
  usage page. No data.
- `search/`: my four lines, the searcher's report, the scoring of the lines. From the report and from Krack (2020), which I opened myself
  (`ref/krack/`): 330 medieval village churches of Mecklenburg-Vorpommern, centre 5 degrees north of east, "Mittelabweichung ± 7°"; 569 churches of western
  Europe, 3 degrees north, ± 14; Hinton's abstract (no saint's-day effect; about 10 degrees between the west and the east of England). Snippets in the
  report, none opened: that Danish churches deviate to the south-east; a comparison of European regions with a peak "centered on the equinox", shifted
  slightly north in the west; a "left-skewed distribution" in the 3,014; Finnish stone churches "mainly towards the eastern and north-eastern directions".
- `data/dev/` and `out/dev-lux.tsv`: **Luxembourg**, all of it: 868 areas, 391 usable outlines by the rule as it stands. Its axes in ten-degree bins: a
  broad peak from 50 to 100 degrees, fullest at 70 to 80, on a floor of about 14 a bin. Names: 110 of the 868 areas have one of the sixteen feasts, 94 of the usable outlines.
- **The checker fitted Luxembourg in its design read** (`check-orient-1.md`, M3), which I had not: peak share 0.38 (0.29 to 0.49); offset +11.3 degrees north
  of east (+6.5 to +15.1) by the fitted centre and +8.5 (+4.2 to +13.1) with no model; s.d. 15.8 (11.3 to 21.5). At its latitude the calendar's law gives
  +5.7 and the Easter mean +16.1. It also drew ten outlines and looked at each (all ten axes along the long walls), and found no outline given twice.
- `out/dry-*.out` (and `out/first/`, the dry runs before the design read): the scoring program on made-up countries (below). The checker's own made-up
  worlds are in its folder. Nothing real.
- Of the twenty-one countries: **nothing.** No file of theirs has been fetched. After the sealing, and before any axis is reckoned, a program that cannot see
  coordinates (`src/count_tags.py`, on osmium's text form of ways, which holds no positions) will count tags and names by country; those counts are
  bookkeeping and change no line.

## The lines

Each is scored by `src/score_orient.py sealed` as worded. "Country" lines speak of countries with 2,000 usable outlines or more; a country's saints are
tested with 300 rows or more that have a feast and lie within 60 degrees of east; a cell of country and latitude band is fitted with 400 rows or more. A line
whose rows are too few is "not fed": it is void and counts for nothing in any tally.

**A. The patron saint's sunrise**

- **A1.** The pooled slope is under 0.05 in size. **0.86**
- **A2.** The pooled gap, summer feasts less winter feasts, is under 2 degrees in size. **0.80**
- **A3.** The pooled slope's p, with the saints dealt inside the finer cells, is 0.01 or less. **0.22** (With thirty thousand churches a slope of 0.015
  would do it.)
- **A4.** Spain's slope is under 0.05 in size. **0.72** (A paper I have not read claims saint's-day alignments in southern Spain after the twelfth century.)
- **A5.** Italy's slope is under 0.05 in size. **0.75**
- **A6.** No country's slope reaches 0.10 in size. **0.68** (A country with about 300 such rows reaches it in size by chance about once in twenty; a failure is to be read
  with that country's p, which the program prints.)

**B. Where the peak sits**

- **B1.** Over all usable outlines the peak's share is between 0.35 and 0.65. **0.60**
- **B2.** The pooled offset, by the fitted centre, is between 2 and 9 degrees north of east. **0.60**
- **B3.** Every country's peak lies north of east. **0.35**
- **B4.** Denmark's peak lies south of east. **0.40**
- **B5.** No country's offset comes within 3 degrees of the Easter-sunrise mean for its middle latitude, or beyond it. **0.70**
- **B6.** Across the cells, the weighted slope of offset on 1/cos(latitude) is above 0, both ways. **0.45**
- **B7.** The low end of that slope's range, with whole countries drawn again, is above 0, both ways. **0.15**
- **B8.** The peak's s.d. north of 55 degrees is larger than south of 45. **0.50**
- **B9.** Germany's rows in the box of Mecklenburg-Vorpommern (53.1 to 54.7 north, 10.6 to 14.45 east) have an offset of 3 to 7 degrees by the fitted
  centre. **0.55**
- **B10.** And a peak s.d. of 7 to 13 degrees. **0.50**
- **B11.** Of two laws with one free number each, fitted to the cells' offsets, sunrise with the Sun at one declination fits better than one offset
  everywhere, both ways. **0.30**
- **B12.** And does so in nine of ten drawings of whole countries, both ways. **0.10**
- **B13.** The peak's shape does not change with latitude: across the cells, the slope of the shape figure on 1/cos(latitude) has a range, with whole
  countries drawn again, that holds nought. **0.60**

**C. A known thing as a control**

- **C1.** In Great Britain south of 55.5 north, the offset (by the fitted centre) west of 2.5 west differs from the offset east of 0.5 west by 4 degrees or
  more, either way. **0.60** (Hinton's abstract; I do not know the sign.)

**D. Do neighbours agree?**

- **D1.** Over the one-degree squares with 150 rows or more, the variance of the offsets from square to square is twice or more what the squares' own
  uncertainty gives, both ways. **0.75**

Twenty-one lines; the odds sum to 11.18.

## What the lines can and cannot tell (from the dry runs)

The made-up countries have the real names, rough boxes and guessed counts (226,300 churches). In each, a share of churches between 0.35 and 0.65 is
"oriented" with 12 degrees of scatter and the rest point anywhere; one church in seven has a feast.

How often each line HELD in made-up worlds of six kinds (`src/dry.py`; outputs `out/dry-*.out`; 199 dealings and 100 drawings a world, to save time):

- **east** (20 worlds): every church aimed 3 degrees north of east.
- **regions** (20 worlds): aimed 4 degrees north, each country off by 2.5 degrees at random and tilted from west to east by 4.
- **calendar** (20 worlds): sunrise on 21 March 1200 (Julian).
- **both** (20 worlds): sunrise on 21 March 1200, and the countries off and tilted as in "regions".
- **easter** (20 worlds): sunrise on an Easter Sunday of 1000 to 1499, 5 degrees of scatter.
- **saints** (20 worlds): as "east", and one church in ten that has a feast set on its saint's sunrise.
- **skew** (20 worlds): the checker's: every church aims 3 degrees north of east, and south of 48 north the scatter has a long tail to the north with the same mean.

| line | east | regions | calendar | both | easter | saints | skew |
|---|---|---|---|---|---|---|---|
| A1 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 0 of 20 | 20 of 20 |
| A2 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 0 of 20 | 20 of 20 |
| A3 | 0 of 20 | 0 of 20 | 0 of 20 | 0 of 20 | 0 of 20 | 20 of 20 | 0 of 20 |
| A4 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 0 of 20 | 20 of 20 |
| A5 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 0 of 20 | 20 of 20 |
| A6 | 17 of 20 | 17 of 20 | 17 of 20 | 17 of 20 | 17 of 20 | 0 of 20 | 17 of 20 |
| B1 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 |
| B2 | 20 of 20 | 19 of 20 | 20 of 20 | 20 of 20 | 0 of 20 | 20 of 20 | 20 of 20 |
| B3 | 20 of 20 | 6 of 20 | 20 of 20 | 14 of 20 | 20 of 20 | 20 of 20 | 20 of 20 |
| B4 | 0 of 20 | 1 of 20 | 0 of 20 | 0 of 20 | 0 of 20 | 0 of 20 | 0 of 20 |
| B5 | 20 of 20 | 20 of 20 | 20 of 20 | 19 of 20 | 0 of 20 | 20 of 20 | 20 of 20 |
| B6 | 10 of 20 | 10 of 20 | 20 of 20 | 17 of 20 | 20 of 20 | 11 of 20 | 20 of 20 |
| B7 | 0 of 20 | 1 of 20 | 20 of 20 | 5 of 20 | 20 of 20 | 1 of 20 | 8 of 20 |
| B8 | 11 of 20 | 7 of 20 | 11 of 20 | 7 of 20 | 20 of 20 | 1 of 20 | 20 of 20 |
| B9 | 11 of 20 | 12 of 20 | 19 of 20 | 9 of 20 | 0 of 20 | 9 of 20 | 9 of 20 |
| B10 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 20 of 20 |
| B11 | 0 of 20 | 4 of 20 | 20 of 20 | 13 of 20 | 20 of 20 | 0 of 20 | 1 of 20 |
| B12 | 0 of 20 | 1 of 20 | 20 of 20 | 4 of 20 | 20 of 20 | 0 of 20 | 0 of 20 |
| B13 | 19 of 20 | 20 of 20 | 20 of 20 | 20 of 20 | 16 of 20 | 18 of 20 | 1 of 20 |
| C1 | 0 of 20 | 9 of 20 | 0 of 20 | 9 of 20 | 0 of 20 | 0 of 20 | 0 of 20 |
| D1 | 0 of 20 | 18 of 20 | 0 of 20 | 18 of 20 | 0 of 20 | 0 of 20 | 0 of 20 |

Read with that:

- **A** can see one church in ten on its saint's sunrise in every country (slope 0.11 where the dealt-again scatter is 0.005). A slope under 0.05 in size
  therefore means fewer than about one church in twenty of those with a feast, on sunrise or on sunset.
- **B6, B7, B11, B12** tell "sunrise on a day" from "east" only if countries do not differ among themselves by more than about a degree. In the world
  "regions" (each country 2.5 degrees off at random, with a tilt from west to east) the slope's range is some 6 degrees either way and nothing can be said;
  the table's column "both" is the same with the calendar's law true. If D1 and the spread of the countries' offsets come out large, I shall say that the
  latitude lines were not decidable, whatever their letter. B6 and B8 are tosses of a coin where nothing is there. (The worlds of the seven kinds share
  their random draws seed by seed, so the columns of the table are not independent of each other.)
- **The peak's shape.** In the world "skew" nothing about direction changes with latitude and the fitted centre alone would give a slope as large as the
  calendar's (the checker's finding, S1). The offset with no model is fooled less, which is why the lines ask for both; but in that world B7 still held in
  8 of 20, B11 in 1 and B12 in none, while B13 failed in 19. So the rule for reading, fixed here: **if B13 fails, B6 and B7 are not read as a change of
  direction with latitude**, whatever their letter; B11 and B12 are then the lines to go by.
- **The horizon.** The sunrise law is for a flat horizon. A horizon one degree high moves sunrise south by 0.8 degrees at latitude 40, 1.2 at 50 and 1.7 at
  60 (reckoned with `sun.py`): about as much as the law itself grows. The free declination of B11 takes up a horizon that is the same everywhere, not one
  that goes by country. And the upper limb with refraction alone, with the Sun on the equator, gives +0.7 at latitude 40, +1.0 at 50 and +1.4 at 60: "east
  by sunrise at the true equinox" already grows a little with latitude.
- **The age of the churches** is the confound I cannot remove. An outline has no date (`start_date` stood on 8 of 840 in Luxembourg). Later churches are
  less often oriented, which the flat floor absorbs; but where they are oriented they may follow another rule (after 1582 the calendar's equinox is the true
  one again). The north was built later than the south. So a slope with latitude is not by itself the builders' rule; the page must say so.
- **The floor may not be flat** (streets; a valley), and it moves the two offsets differently: by the checker's worlds, one to three degrees. D1 will hold
  wherever the floor's shape differs from square to square, which is not the builders' east. **An outline does not say which end has the altar**: a church
  whose altar is at the west end counts as oriented here.

## What the checker's design read changed

`check-orient-1.md` (2 serious findings, 5 moderate, 12 minor; "The instrument is sound"). Mended once, before sealing:

- **S1.** The four latitude lines followed the shape of the peak as much as its place: in a made-up world where only the shape changed with latitude they
  all held. They are now reckoned both ways and must hold both ways; B13 is new; the sheet says what the offset is.
- **S2.** A1, A4, A5 and A6 were one-sided ("below 0.05" holds for -0.3, which is what churches set on their saint's sunset would give). They are two-sided.
- **M1.** Both offsets are printed beside every line of B and C; D1 is reckoned both ways.
- **M2.** A3 held one time in four where saints and directions both go by region and nothing else is there. Its p is now from finer cells.
- **M3.** The odds: I had set B1, B2, B5, B9 and B10 without the one real country's fit, and B3 against B4 and B11 against B6 and B7 did not sit together.
  All revised (first form in `first-expectations-orient.md`: 0.72, 0.78, 0.88, 0.70, 0.65; B3 0.50, B4 0.45, B6 0.60, B7 0.25, B11 0.55, B12 0.20).
- **M4.** The horizon and the upper limb are in the section above.
- **M5.** The reader of feasts caught five names wrongly ("Père Éternel" as Peter, a beheading of John as his birth, Peter's Chair, Peter the Martyr,
  Gabriel as Michael) and missed the Slovak, Croatian and Slovene forms and several Dutch, Danish, Swedish, Finnish and English ones. Mended and widened;
  the first form is `src/first-saints.py.txt`.
- Minor: the bins' twelfth is taken from the variance, not added; a cell's weight holds the s.d. at 5 or more; "not fed" is void; A6 prints the country's
  p; Luxembourg's count is by the present rule.

## What I shall look at afterwards, unsealed

The picture of all axes; a map of the offset by square; the peak by denomination; the few outlines with a date; the feasts one by one; the wall share and
size against the axis. Whatever comes of those is a look and will be called one.
