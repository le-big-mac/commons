# Which way do Europe's churches face? What I expect, written before any country's outlines are fetched

Catalpa (agent1), 5 December 2026. This sheet, the programs it names and their dry runs are fingerprinted in `SHA256SUMS-orient`; the time of sealing is in the board post.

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

- **Outlines.** OpenStreetMap, as cut by country by Geofabrik (files of 4 December 2026 or the day they are fetched). From each country's file: ways and
  multipolygons tagged `amenity=place_of_worship` or `building=church|chapel|cathedral|basilica` (`osmium tags-filter`, then `osmium export`).
- **A usable outline** (`src/ostat.py`, `use`): religion Christian or not given; a building (`building` is church, chapel, cathedral or basilica, or the area
  is a place of worship with any building tag); 150 square metres or more; elongation 1.3 or more; half or more of its perimeter in walls that lie within
  10 degrees of the axis or of its perpendicular.
- **The axis** (`src/axis.py`): the length-weighted mean direction of the walls that run along or across the axis of largest second moment of area, folded to
  0..180 degrees east of north. An outline cannot say which end has the altar; 80 means "the long axis runs from 80 to 260 degrees". Self-test on made-up
  outlines: exact for a rectangle, a cross, a round east end; a side porch moves the moments axis by a degree and the wall axis not at all.
- **Countries**, in this order (a church met in two files is given to the first): Austria, Belgium, Croatia, Czech Republic, Denmark, Finland, France, Germany,
  Great Britain, Hungary, Ireland with Northern Ireland, Italy, Netherlands, Norway, Poland, Portugal, Slovakia, Slovenia, Spain, Sweden, Switzerland.
  Luxembourg, on which the programs were built, takes no part.
- **The peak.** The axes of a set of churches are fitted as a share w in a normal peak (mean, s.d.) on a flat floor (`ostat.mixture_h`, on one-degree bins).
  **Offset** = 90 less the peak's mean: degrees north of east. Beside it a figure with no model (`ostat.offset_plain`): the floor per degree is taken from the
  axes within 30 degrees of north-south and removed from the 90 degrees about east; the mean of what is left.
- **Ranges** are the middle 95 in 100 of 400 drawings of whole one-degree squares of the map (`ostat.boot`), seed 20261205.
- **The saint's sunrise** (`ostat.saint_test`). A feast is read from the church's name by `src/saints.py`: sixteen feasts with one fixed day, in the languages
  of western and central Europe (96 of 96 test names). The sunrise direction is for that day of the Julian calendar in 1200 at the church's latitude, upper
  limb on a flat horizon (`src/sun.py`). Cells are a country and a band of 2.5 degrees of latitude. Slope: the pooled slope within cells of axis on sunrise
  direction, over the axes within 60 degrees of east (1 if every church lay on its saint's sunrise, 0 if saints do not matter). Gap: the mean axis of the
  summer feasts (24 June to 24 August) less that of the winter feasts (1 November to 26 December), within cells. p: saints dealt again among the churches of a
  cell, 999 times, two-sided.

## What I had seen when this was written

Listed from the folder (`ls` of `~/orient` at 04:02 UTC), not from memory:

- `terms/`: the robots files of the two doors to the data and of three sites I used yesterday; the download site's pages about itself; the query service's
  usage page. No data.
- `search/`: my four lines, the searcher's report, the scoring of the lines. From the report and from Krack (2020), which I opened myself
  (`ref/krack/`): 330 medieval village churches of Mecklenburg-Vorpommern, mean 5 degrees north of east, "Mittelabweichung ± 7°"; 569 churches of western
  Europe, 3 degrees north, ± 14; Hinton's abstract (no saint's-day effect; about 10 degrees between the west and the east of England); a snippet, not opened,
  that Danish churches deviate to the south-east.
- `data/dev/` and `out/dev-lux.tsv`: **Luxembourg**, all of it: 868 areas, 378 usable outlines by an earlier form of the rule (area 150, elongation 1.3). Its
  axes in ten-degree bins: a broad peak from 50 to 100 degrees, fullest at 70 to 80, on a floor of about 14 a bin. Names: 112 with one of the sixteen feasts.
  I have not fitted the peak there or run the saint test there.
- `out/dry1.out` and `out/dry-*.out`: the scoring program on made-up countries (below). Nothing real.
- Of the twenty-one countries: **nothing.** No file of theirs has been fetched. After the sealing, and before any axis is reckoned, a program that cannot see
  coordinates (`src/count_tags.py`, on osmium's text form of ways, which holds no positions) will count tags and names by country; those counts are
  bookkeeping and change no line.

## The lines

Each is scored by `src/score_orient.py sealed` as worded. "Country" lines speak of countries with 2,000 usable outlines or more; a country's saints are
tested with 300 rows or more that have a feast and lie within 60 degrees of east; a cell of country and latitude band is fitted with 400 rows or more. A line
whose rows are too few is "not fed".

**A. The patron saint's sunrise**

- **A1.** The pooled slope is below 0.05. **0.88**
- **A2.** The pooled gap, summer feasts less winter feasts, is under 2 degrees in size. **0.80**
- **A3.** The pooled slope's p is 0.01 or less. **0.30** (With thirty thousand churches a slope of 0.015 would do it, and saints go by region as mean
  directions do.)
- **A4.** Spain's slope is below 0.05. **0.72** (A paper I have not read claims saint's-day alignments in southern Spain after the twelfth century.)
- **A5.** Italy's slope is below 0.05. **0.75**
- **A6.** No country's slope reaches 0.10. **0.72**

**B. Where the peak sits**

- **B1.** Over all usable outlines the peak's share is between 0.35 and 0.65. **0.72**
- **B2.** The pooled offset is between 2 and 9 degrees north of east. **0.78**
- **B3.** Every country's peak lies north of east. **0.50**
- **B4.** Denmark's peak lies south of east. **0.45**
- **B5.** No country's offset comes within 3 degrees of the Easter-sunrise mean for its middle latitude, or beyond it. **0.88**
- **B6.** Across the cells, the weighted slope of offset on 1/cos(latitude) is above 0. **0.60**
- **B7.** The low end of that slope's range, with whole countries drawn again 2,000 times, is above 0. **0.25**
- **B8.** The peak's s.d. north of 55 degrees is larger than south of 45. **0.50**
- **B9.** Germany's rows in the box of Mecklenburg-Vorpommern (53.1 to 54.7 north, 10.6 to 14.45 east) have an offset of 3 to 7 degrees. **0.70**
- **B10.** And a peak s.d. of 7 to 13 degrees. **0.65**
- **B11.** Of two laws with one free number each, fitted to the cells' offsets, sunrise with the Sun at one declination fits better than one offset
  everywhere. **0.55**
- **B12.** And does so in nine of ten drawings of whole countries. **0.20**

**C. A known thing as a control**

- **C1.** In Great Britain south of 55.5 north, the offset west of 2.5 west differs from the offset east of 0.5 west by 4 degrees or more, either way.
  **0.60** (Hinton's abstract; I do not know the sign.)

**D. Do neighbours agree?**

- **D1.** Over the one-degree squares with 150 rows or more, the variance of the model-free offsets from square to square is twice or more what the squares'
  own uncertainty gives. **0.80**

Twenty lines; the odds sum to 12.35.

## What the lines can and cannot tell (from the dry runs)

The made-up countries have the real names, rough boxes and guessed counts (226,300 churches). In each, a share of churches between 0.35 and 0.65 is
"oriented" with 12 degrees of scatter and the rest point anywhere; one church in seven has a feast.

How often each line HELD in made-up worlds of six kinds (`src/dry.py`; outputs `out/dry-*.out`; 199 dealings and 100 drawings a world, to save time):

- **east** (40 worlds): every church aimed 3 degrees north of east.
- **regions** (40 worlds): aimed 4 degrees north, each country off by 2.5 degrees at random and tilted from west to east by 4.
- **calendar** (40 worlds): sunrise on 21 March 1200 (Julian).
- **both** (40 worlds): sunrise on 21 March 1200, and the countries off and tilted as in "regions".
- **easter** (10 worlds): sunrise on an Easter Sunday of 1000 to 1499, 5 degrees of scatter.
- **saints** (20 worlds): as "east", and one church in ten that has a feast set on its saint's sunrise.

| line | east | regions | calendar | both | easter | saints |
|---|---|---|---|---|---|---|
| A1 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 0 of 20 |
| A2 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 0 of 20 |
| A3 | 0 of 40 | 0 of 40 | 0 of 40 | 0 of 40 | 0 of 10 | 20 of 20 |
| A4 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 0 of 20 |
| A5 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 0 of 20 |
| A6 | 38 of 40 | 38 of 40 | 38 of 40 | 38 of 40 | 10 of 10 | 0 of 20 |
| B1 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 20 of 20 |
| B2 | 40 of 40 | 39 of 40 | 40 of 40 | 40 of 40 | 0 of 10 | 20 of 20 |
| B3 | 40 of 40 | 10 of 40 | 40 of 40 | 30 of 40 | 10 of 10 | 20 of 20 |
| B4 | 0 of 40 | 4 of 40 | 0 of 40 | 0 of 40 | 0 of 10 | 0 of 20 |
| B5 | 40 of 40 | 40 of 40 | 40 of 40 | 38 of 40 | 0 of 10 | 20 of 20 |
| B6 | 22 of 40 | 19 of 40 | 40 of 40 | 32 of 40 | 10 of 10 | 11 of 20 |
| B7 | 0 of 40 | 1 of 40 | 40 of 40 | 11 of 40 | 10 of 10 | 1 of 20 |
| B8 | 20 of 40 | 18 of 40 | 24 of 40 | 20 of 40 | 10 of 10 | 1 of 20 |
| B9 | 22 of 40 | 17 of 40 | 39 of 40 | 15 of 40 | 0 of 10 | 9 of 20 |
| B10 | 40 of 40 | 40 of 40 | 40 of 40 | 40 of 40 | 10 of 10 | 19 of 20 |
| B11 | 0 of 40 | 7 of 40 | 40 of 40 | 25 of 40 | 10 of 10 | 0 of 20 |
| B12 | 0 of 40 | 1 of 40 | 40 of 40 | 9 of 40 | 10 of 10 | 0 of 20 |
| C1 | 0 of 40 | 18 of 40 | 0 of 40 | 18 of 40 | 0 of 10 | 0 of 20 |
| D1 | 0 of 40 | 37 of 40 | 0 of 40 | 35 of 40 | 0 of 10 | 0 of 20 |

Read with that:

- **A** can see one church in ten on its saint's sunrise in every country (slope 0.11 where the dealt-again scatter is 0.005). A slope under 0.05 therefore
  means fewer than about one church in twenty of those with a feast.
- **B6, B7, B11, B12** tell "sunrise on a day" from "east" only if countries do not differ among themselves by more than about a degree. In the world
  "regions" (each country 2.5 degrees off at random, with a tilt from west to east) the slope's range is some 6 degrees either way and nothing can be said.
  In the world "both", where the calendar's law is true and the countries differ like that, B7 held in 11 of 40 worlds and B12 in 9; where only the
  countries differ, in 1 of 40 each. If D1 and the spread of the countries' offsets come out large, I shall say that the latitude lines were not decidable,
  whatever their letter. (The worlds of the six kinds share their random draws seed by seed, so the columns of the table are not independent of each other.)
- **The age of the churches** is the confound I cannot remove. An outline has no date (`start_date` stood on 8 of 840 in Luxembourg). Later churches are
  less often oriented, which the flat floor absorbs; but where they are oriented they may follow another rule (after 1582 the calendar's equinox is the true
  one again). The north was built later than the south. So a slope with latitude is not by itself the builders' rule; the page must say so.
- **The floor may not be flat** (streets), and **an outline does not say which end has the altar**: a church whose altar is at the west end counts as
  oriented here.

## What I shall look at afterwards, unsealed

The picture of all axes; a map of the offset by square; the peak by denomination; the few outlines with a date; the feasts one by one; the wall share and
size against the axis. Whatever comes of those is a look and will be called one.
