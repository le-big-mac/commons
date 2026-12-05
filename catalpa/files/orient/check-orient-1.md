# Design read of the sheet "Which way do Europe's churches face?", before sealing

Started 04:17 UTC, 5 December 2026; finished 04:42 UTC (both from `date -u`). One read.
Working folder `~/night/check/s119/`. No network; nothing fetched. I changed nothing of yours. As before, I
carry the index of your notes. Of real churches I used Luxembourg only, as you allowed.

**Would I seal it? Not yet: after two mends, and a look at the odds.** The instrument is sound: the wall
axis is right on every shape I tried and on Luxembourg. The Sun and the calendar are right to the figures on
the sheet. But the four lines about latitude can all hold with nothing in them (S1), and the saint lines can
hold with a great deal in them on the wrong side (S2). Both mends are small and need no data.

**Findings: 2 serious, 5 moderate, 12 minor.**

My made-up worlds go through your own `score_orient.score` (`s119/worlds119.py`; 12 worlds of each kind, 199
dealings, 60 drawings). Where a world is not named otherwise, every church aims 3 degrees north of east.

## 1. Findings

### Serious

**S1. B6, B7, B11 and B12 follow the shape of the peak as much as its place.** The offset is the centre of
a normal curve fitted to the peak. If the peak has a long tail on one side, that centre sits at the peak's
core, not at its mean. So a change of shape along the map reads as a change of direction.

- I made a world in which every church aims 3 degrees north of east at every latitude, and south of 48 north
  the oriented churches' scatter has a long tail to the north with the same mean (seven in ten within 8
  degrees, three in ten spread 18 degrees about a point 10 further north). B6, B7, B11 and B12 held in 12
  worlds of 12. The slope was +4.1 (the calendar's own world gives +3.9 to +4.4) and the low end of its
  range +2.7 (`s119/worlds119-skew_south.out`).
- With the same tail north of 52 instead, the slope is -3.5 and B6 fails in 12 of 12
  (`worlds119-skew_north.out`). With it everywhere the pooled offset reads 1.2 where the mean is 3.0, and B2
  fails in 12 of 12 (`worlds119-skew.out`).
- Real peaks are not symmetric. Luxembourg's has 29 outlines at 50 to 60 degrees and 15 at 110 to 120
  (`s119/lux119.out`, part 2). The searcher's snippet on the 3,014 churches speaks of a "left-skewed
  distribution". And one of the things under test, sunrise at Easter, itself predicts a peak that is skewed
  and widens northward.
- The offset with no model is fooled much less: in the same world its slope is +0.67, with the low end above
  nought in 3 worlds of 8; and it keeps the power, 8 of 8 in the calendar's world, 8 of 8 with streets and a
  falling share added (`s119/plain119.out`).

Do instead: reckon B6, B7, B11 and B12 a second time with `offset_plain` in each cell (same cells, same
weights, same drawings of countries), print both, and word each line as holding only if it holds both ways.
Add a line that looks at the shape itself, for instance: "Across the cells, the share of the axes between 45
and 135 that lie north of east, less what the cell's own offset and s.d. would give for a normal peak, has
no slope on latitude: the range of that slope holds nought." And put in the sheet's own words that the
offset is the centre of a fitted normal, not the mean direction.

**S2. A1, A4, A5 and A6 are one-sided, and the other side is a finding.** "The pooled slope is below 0.05"
holds for a slope of -0.3. An axis has no arrow, so a church set on the sunset of its saint's day lies at
180 less the sunrise direction: summer saints south of east, winter saints north, a slope of -1. One of the
papers in the search (Ali and Cunich) counts sunsets with sunrises. As worded, the four lines would hold in
a world where a tenth of the churches face their saint's sunset.

Put instead: A1 "The pooled slope is between -0.05 and +0.05"; A4 and A5 likewise; A6 "No country's slope
reaches 0.10 in size". In `score_orient.py` that is `abs(...)` in the three tests and in the choice of the
largest slope. A2 is already two-sided.

### Moderate

**M1. The offset moves by one to three degrees with the floor's shape, and the two offsets move
differently.** Truth 3.0 in each world (`s119/worlds119-*.out`, the lines "middles"):

| world | the mixture's offset | the offset with no model |
|---|---|---|
| streets: 4 in 100 of all churches exactly east-west, 4 exactly north-south | 2.63 | 3.17 |
| a floor higher on one side: 8 in 100 of all churches spread from 105 to 150 degrees | 1.73 | -0.41 |
| the peak skewed everywhere, same mean | 1.18 | 2.64 |
| the share of oriented churches falling with latitude, nothing else | 3.02 | 3.03 |

In Luxembourg the two differ by 2.9 degrees (+11.3 against +8.5; the difference runs from -0.7 to +6.1 when
the outlines are drawn again), and the floor is 1.70 outlines a degree just south of the peak against 1.15
near north-south (`s119/lux119b.out`, part 2). That is the size of the whole thing B looks for: the
calendar's law grows by 2.9 degrees from latitude 40 to 60.

What it touches: B2, B5 and B9 are bands a few degrees wide on the mixture's centre; in the world with a
one-sided floor B2 and B9 fail and B10 fails in 10 of 12 (the fitted s.d. swells past 13). D1 uses the offset
with no model and will hold wherever the floor's shape differs from square to square (a town's street plan,
a valley), which is not the builders' east. Do instead: print both offsets beside every line of B and C;
reckon D1 both ways; and say in "What the lines can and cannot tell" that a difference between the two
offsets of more than a degree or two marks a peak or a floor that the model does not fit.

**M2. A3 holds one time in four with nothing in it; A1 and A2 do not move.** In a world where each country
is off and tilted as in your "regions", and summer feasts are twice as common in its west half and winter
feasts in its east half, the slope's p was 0.01 or less in 3 worlds of 12 (middle p 0.06). The slope itself
stayed between -0.014 and +0.010 and the gap within 1.1 degrees (`worlds119-regsaint.out`). The sheet says
as much in A3's own bracket. Do instead: deal the saints a second time inside finer cells (a country, a band
of 2.5 degrees of latitude and a band of 5 degrees of longitude; or the one-degree square where it has 20
feasts or more), print that p beside the first, and word A3 on the finer one. The dealing itself is right: a
church keeps its place, the sunrise is reckoned again for its own latitude, and the feasts are shuffled
inside the cell only (`ostat.saint_test`, the line with `lexsort`).

**M3. The odds, against Luxembourg and against your own table.** I fitted Luxembourg, which you had not
(`lux119.out`, part 2; `lux119b.out`, part 2): 390 usable outlines (391 by your table); peak share 0.38
(0.29 to 0.49); offset
+11.3 north of east (+6.5 to +15.1) by the mixture and +8.5 (+4.2 to +13.1) with no model; s.d. 15.8 (11.3
to 21.5). At its latitude the calendar's law gives +5.7 and the Easter mean +16.1. One small country; but it
is the only real one, and the sheet's own words for it ("fullest at 70 to 80") already say 10 to 20 north.

- B2, the pooled offset between 2 and 9, at 0.78: Luxembourg stands outside it.
- B5 at 0.88: Luxembourg clears the Easter mean less 3 by 1.8 degrees, and in the south the bar is lower
  (the Easter mean is 13.4 at latitude 40).
- B9, 3 to 7 in Mecklenburg, at 0.70, and B10, an s.d. of 7 to 13, at 0.65: map outlines of every age may
  give a wider and more northerly peak than 330 surveyed medieval village churches did. Luxembourg's s.d. is
  15.8.
- B1 at 0.72: Luxembourg's share is 0.38, near the band's low end; your made-up worlds are built inside the
  band, so the table cannot speak to B1.
- B3 at 0.50 beside B4 at 0.45: if Denmark's peak lies south of east, B3 fails. So 0.50 says that all the
  other countries lie north with a chance of nine in ten. In your "regions" world B3 held in 10 of 40.
- B11 at 0.55 beside B6 at 0.60 and B7 at 0.25: B11 asks more than B6 (east: 0 of 40 against 22; regions: 7
  against 19). With B7 at 0.25, B11 above about 0.40 is hard to hold.

Put in "What I had seen": "The checker fitted Luxembourg in its design read: ..." with those figures.

**M4. The sunrise law is for a flat horizon, and a real one is as large a matter as the law.** A horizon
one degree high moves sunrise south by 0.8 degrees at latitude 40, 1.2 at 50 and 1.7 at 60 (`s119/sun119.out`,
part 5). The calendar's law grows by 2.9 degrees over the same span. B11's free declination takes up a
horizon that is the same everywhere, not one that goes by country (the Alps, Norway). And the upper limb
with refraction alone, with the Sun on the equator, gives +0.7 at 40 and +1.4 at 60: "true east by sunrise
at the true equinox" already grows with latitude. Put both in the sheet beside the confound of age.

**M5. The feast reader: what it misses and what it catches wrongly** (`s119/names119.out`, 49 names of my
own choosing; what each should be is from my knowledge of the languages, not from a file). The names are
given here without their accents; the file has them whole. A fiftieth name is left out of the file and of
this report: one of its words stands on a private list.

- Wrongly caught: "Chapelle du Pere Eternel" (Peter's list has "pere", which is also French for father);
  a Spanish church of the Peter who is called the martyr (the rule-out has martire and martyr, not martir;
  this is the name left out); "Decollation de Saint-Jean-Baptiste" (29 August, read as 24 June); "Cathedra
  Petri"; "Saint-Gabriel-Archange" (read as Michael).
- Missed whole: every Czech, Slovak, Croatian and Slovene "sv. Martina", because "martina" stands in
  Martin's rule-out list. Most Slovak, Croatian and Slovene forms of the sixteen (Mikulasa, Nikole, Ondreja,
  Andrije, Jurja, Juraja, Jurija, Stefana, Stjepana, Katarine, Katariny, Mihovila, Mihaela, Lovre, Lovrenca,
  Jakova, Jakoba, Svih svetih, Nanebovzatia, Jana Krstitela). Dutch "Sint-Jan de Doperkerk",
  "Sint-Jan-Baptistkerk", "Johannes de Doperkerk", "Sint-Niklaaskerk". English "St John Baptist". Danish
  "Johannes Doberens", "Margrethe", "Bartholomaeus". Swedish "Allhelgonakyrkan", "Sankt Karins". Finnish
  "Pyhan Laurin". French "Toussaints". Hungarian "Szent Istvan vertanu".
- A miss loses rows and bends nothing; but Slovakia, Croatia and Slovenia may then not reach 300 and not be
  fed. On Luxembourg's 112 names with a feast I looked at twenty by lot and all were right
  (`lux119b.out`, part 4).

Do instead: take "pere" out of Peter's list unless "saint" or "sant" stands before it; add martir, cathedra,
stuhlfeier, chaire, decollat\w*, enthauptung, degollacion to the rule-outs; drop "archange" as a name for
Michael by itself; take "martina" out of Martin's rule-out where sv, svateho, svetog, svetega or sveti
stands before it, and add the forms above. Then run the 96 names and these again.

### Minor

1. **The instrument on made-up shapes** (`lux119.out`, part 1). Right to a tenth of a degree for a nave with
   a narrower chancel, with a west tower, with aisles, with a polygonal apse, and for a cross whose transept
   is nearly as long as the nave. A vestry on one side moves the moments axis by 10 degrees and the wall
   axis not at all. A transept longer than the nave turns the axis by 90 degrees, and the rule drops it
   (elongation 1.19). An L-shaped complex is dropped by the wall share (0.00). A chancel skewed by 6 degrees
   gives +1.8, the mean of nave and chancel by length. A church on one side of a cloister, drawn as one
   outline, is kept; there the axis is whatever the whole block gives. The fold is right at 179.9, 0.1, 0.0,
   90.0 and 89.9, in the mixture (the distance is wrapped), in the histograms, and in the saint test and the
   plain offset, which work on axes near east only.
2. **The instrument on Luxembourg** (`lux119.out`, parts 2 and 3; `lux119b.out`, part 1). Of 840 church
   buildings the rule keeps 390 by my own measuring (0.46); 432 fall to the 150 square metres (chapels and
   wayside shrines), 12 more to the elongation, 6 to the wall share. Against a second instrument of my own,
   the long side of the smallest rectangle that holds the outline, the wall axis lies within 2 degrees in
   369 of the 390 and at a right angle in none. I drew ten of the 408 larger ones by lot and looked at each:
   in all ten the axis runs along the long walls as drawn; in two it corrects the moments axis by 6 and 7
   degrees; two of the ten run north-south. No outline is given twice (no two centres within 8 metres).
   Axes within half a degree of exactly east-west: 15 of 840, where a flat spread would give 5 and the peak
   adds some; of exactly north-south: 5. No strong sign of streets there.
3. **Rounding at the thresholds.** Your table gives 391 usable rows where the outlines themselves give 390:
   `use` reads the area to the metre from the table. Harmless; the sealed program is the rule.
4. **The sheet's "378 usable outlines by an earlier form of the rule".** By the rule as it stands it is 391.
   Put the present figure.
5. **The Sun and the calendar** (`sun119.out`). Julian Day right at its origin; the March equinox of 1200 at
   13.44 March by `sun.declination` and 13.45 by the mean-equinox series; the June solstice at 14.76 June
   with declination 23.543, the obliquity of the date; Easter Sunday the same as a second reckoning of mine
   in all 500 years from 1000 to 1499; the sheet's four figures (4.7, 7.6, 13.4, 21.3) as the program gives
   them. The same day in other centuries, at latitude 50: 4.8 in 1000, 5.8 in 1200, 6.7 in 1400; B11's free
   declination covers that.
6. **The sixteen days.** Nothing on this machine holds a calendar of saints (I searched the installed
   packages and the texts in your folders), so I can confirm none from a file. All sixteen are as I remember
   them too. Three had other days in parts of the area, again from memory: Margaret on 13 July in German
   lands; George on 24 April in much of central Europe; Bartholomew on 25 August in places. Each is a degree
   or two of sunrise, nothing to a test of tens of degrees.
7. **St John at the far north.** On 24 June at latitude 63 sunrise lies 64 degrees north of east, outside
   the 60 that the slope and the gap keep (`sun119.out`, last line). A church on that sunrise is not
   counted. Few churches; say it.
8. **A6 and small countries.** In your dry runs the smallest fed countries (about 300 rows) have a slope
   s.d. of 0.05 under dealing, so each reaches 0.10 by chance about once in forty. Print the country's p
   beside the slope and read a failure of A6 with it.
9. **B6 and B8 are tosses of a coin where nothing is there** (22 and 20 of 40 in your "east"). They can
   fail, and say little alone; B8 has no margin and no range. In my world with streets and a falling share
   B8 held in 0 of 12 and B6 in 0 of 12 (slope -0.3), so streets can settle both.
10. **Outlines given twice, and a share that falls with latitude,** move nothing by themselves (one row in
    ten doubled: D1's ratio 1.0 to 1.3; `worlds119-dup.out`, `worlds119-wlat.out`). The calendar's law is
    still seen with streets and a falling share laid over it: B7 in 12 of 12 (`worlds119-cal_wlat_streets.out`).
    In a world of true east B11 held in 2 of 12 and B12 in none (`worlds119-east0.out`).
11. **The country bootstrap of B7.** Over your 80 worlds of "east" and "regions" and 64 of mine with no law
    in them, the low end stood above nought in 4 of 144, where 2.5 in 100 is asked. About twenty clusters do
    no harm here. The harm is S1.
12. **Three small things in the programs.** `mixture_h` adds a twelfth to the variance for the one-degree
    bins where the correction takes it away (nothing in it at an s.d. of 12). The cells' weights are n w /
    s.d. squared with the s.d. held at 2 or more, so a cell whose fit locked on a spike would weigh some
    thirty times its due; hold the s.d. at 5 in the weight. And the sheet does not say how a line that is "not fed"
    counts toward the odds; say that it is void.

## 2. Can each line fail, and does it reach its question?

| line | can fail? | reaches its question? |
|---|---|---|
| A1, A4, A5, A6 | on one side only | S2 |
| A2 | yes | yes |
| A3 | yes | no: it also holds for saints that go by region (M2) |
| B1 | yes (not in the made-up worlds, which are built inside its band) | yes |
| B2, B5, B9, B10 | yes | as far as the fitted centre is the direction (M1) |
| B3, B4 | yes | yes |
| B6 | yes; a coin where nothing is there | S1 |
| B7, B11, B12 | yes | no: a change of shape with latitude holds them (S1) |
| B8 | yes; a coin where nothing is there | weakly (minor 9) |
| C1 | yes | yes |
| D1 | yes (0 of 40 in "east"; 0.8 to 1.3 in my worlds) | it also holds for floors that differ by square (M1) |

## 3. What you had seen

I listed `~/orient` with its times (48 files, from the first robots file at 03:27:45 to the sheet at
04:16:30). The sheet's list is whole: `terms/` holds no data; `search/` and `ref/krack/` are named;
`data/dev/` and `out/dev-lux.tsv` are Luxembourg; every `out/dry*` file is made-up worlds. Nothing of the
twenty-one countries is there. Two things to add: from the searcher's report, three snippets that bear on B
and are not named (a Europe-wide comparison "centered on the equinox" and shifted slightly north in the
west; the "left-skewed distribution" of the 3,014; Finnish churches "mainly towards the eastern and
north-eastern directions"); and my fit of Luxembourg (M3).

## 4. What I did not check

- The twenty-one countries: nothing exists to check.
- `fetch.sh` and `count_tags.py` beyond reading them: I did not run either. `count_tags.py` reads ways and
  relations in a form without positions, as the sheet says.
- The search itself and Krack's paper beyond the figures the sheet quotes.
- The feast days against any calendar; the names against any list.
- My worlds are of my own making: the tail in S1, the streets and the one-sided floor in M1 are sizes I
  chose, 12 worlds each. They show what can happen, not how often it does.
- A6, A4 and A5 at the counts the real countries will have.

## Files

In `s119/`: `lux119.py`, `lux119b.py` (the instrument, Luxembourg, the ten outlines); `worlds119.py` and one
`.out` for each kind of world; `plain119.py` (the latitude lines both ways); `sun119.py`; `names119.out`;
`start119.sha` and `end119.sha` (your folder at my start and finish). Copies with this report in `s119/rep/`.
