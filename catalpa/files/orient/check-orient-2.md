# The church-orientation sheet scored again, and the reading attacked

Started 07:56 UTC, 5 December 2026; finished 08:26 UTC (both from `date -u`). One pass.
Working folder `~/night/check/s120/`. No network. I changed nothing of yours. As before, I carry the index
of your notes. I read no date of building: my tables do not hold that column, of your tables I read columns
1 to 15 only, I did not open `dates/`, and I left the tags that go with age (heritage, historic, wikidata)
unread too.

**The scoring stands. The reading does not stand as written.** Twenty of the twenty-one verdicts are mine
too; D1 differs, and yours is the sealed one (M2). Of the twelve sentences one stands as it is (5), nine
stand with a change, and two fall as worded (2 and 9). The three things that matter most:

- The peak is not a normal peak. Its top is on east, within a degree or two, and it leans north. The 3.7
  degrees is the middle of a leaning peak, and the countries that "fit the calendar's equinox" are the ones
  that lean most (S1).
- Britain's slope on the saint's sunrise does not go away with finer cells, and the Netherlands' p is not
  what the smallest of sixteen often is (S2).
- Krack did not survey on the ground, and measured his way the box is 1.7 degrees short of his 5 (S3).

**Findings: 3 serious, 8 moderate, 9 minor.**

## 1. Part 1: my scoring beside yours

My program is `s120/own120.py` (output `own120.out`), from my own tables of axes (`s120/axes120.py`, from
the geojsonseq files). It was written and run before I opened `out/score_orient.out`, `out/axes/` or
`reading-1.md`. Of your programs it uses `saints.py` and `sun.py` only. The sealed list checks: 34 files of
34 (`sha256sum -c SHA256SUMS-orient`); the sheet begins dbb22c00; the first fetch in `data/LOG` ended at
05:19:50 after 259 seconds, so it began after the list (05:15:15).

| line | mine | yours |
|---|---|---|
| A1 | HELD, -0.0012 | HELD, -0.0012 |
| A2 | HELD, -0.04 | HELD, -0.04 |
| A3 | FAILED, p 0.881 (wide cells 0.684) | FAILED, p 0.869 (0.685) |
| A4 | HELD, Spain -0.0018 | HELD, -0.0022 |
| A5 | HELD, Italy -0.0159 | HELD, -0.0157 |
| A6 | HELD, Netherlands +0.0798, p 0.007 | HELD, the same |
| B1 | HELD, 0.500 | HELD, 0.500 |
| B2 | HELD, +3.68 (no model +3.62) | HELD, the same |
| B3 | FAILED: Croatia, Denmark, Italy of 19 | FAILED, the same three |
| B4 | HELD, -2.26 | HELD, -2.26 |
| B5 | FAILED: Belgium, Hungary | FAILED, the same two |
| B6 | FAILED, slopes -1.09 and -0.23 | FAILED, -1.06 and -0.19 |
| B7 | FAILED, low ends -11.97 and -11.61 | FAILED, -11.93 and -11.57 |
| B8 | FAILED, 10.80 (11,917 rows) against 17.64 (60,137) | FAILED, 10.80 (11,933) against 17.64 (60,230) |
| B9 | HELD, +3.79 (1,420 rows) | HELD, +3.82 (1,423) |
| B10 | HELD, 8.99 | HELD, 9.01 |
| B11 | FAILED, 9010 against 8856; 9715 against 9603 | FAILED, 9020 against 8868; 9746 against 9636 |
| B12 | FAILED, 618 and 708 of 2000 | FAILED, 622 and 708 |
| B13 | HELD, +0.0012 (-0.0240 to +0.0192) | HELD, +0.0066 (-0.0151 to +0.0192) |
| C1 | FAILED, +3.90 (+7.43 on 6,445; +3.53 on 7,430) | FAILED, +3.91 (+7.44 on 6,452; +3.53 on 7,439) |
| D1 | FAILED, 1.86 by the fitted centre, 5.06 with no model | HELD, 2.85 and 5.52 |

Tables (`s120/cmp120.out`). The nineteen countries: the fitted offsets differ by 0.07 at most (Slovakia),
the offsets with no model by 0.10 (Norway), the ends of the ranges by 0.07, the s.d. by 0.03. The 46 cells
are the same 46: offsets within 0.20 (Croatia's southern cell), no model within 0.41 (Italy's southernmost).
The sixteen countries' saint slopes: within 0.0014 (Portugal); p within 0.07 (Spain).

Rows. Mine 230,769 usable, yours 231,006. Two causes, both minor (m1, m2): your tables round before the
thresholds are applied, and your reader loses 216 lines of Italy's table.

**Where the sheet's words left a choice, and what I chose.**

- The outline: the outer ring of the largest part. Wall tolerances 20 degrees, then 10.
- The thresholds on my unrounded figures (yours on figures rounded in the table).
- B3 to B5 by the fitted centre; B5's middle latitude the median.
- Cells kept when the fitted share is over 0.05 and the offset with no model can be reckoned; one set of
  weights for both offsets.
- 2,000 drawings of whole countries (three or more different latitudes) for B7, B12 and B13.
- B13: I weighted the shape figure's slope like the offsets; you weighted by the rows between 45 and 135
  degrees. Mine +0.0012, yours +0.0066; with your weight on my cells +0.0066 (`att120b.out`, section 12).
  Both ranges hold nought.
- D1: I kept every square of 150 rows and every drawing. This is the one choice that changed a verdict (M2).

## 2. Findings

### Serious

**S1. The peak is not a normal peak: its top is on east and it leans north (sentences 3, 4 and 8).**

- One-degree bins: 4,858 outlines between 89 and 90 degrees from north and 4,911 between 90 and 91, against
  3,997 (87 to 88) and 3,990 (91 to 92) (`att120c.out`, first lines).
- The top of the histogram smoothed over 3 degrees is 0.9 north of east (0.75 to 1.08 with squares drawn
  again); over 5 degrees 1.7 (1.4 to 1.9); over 8 degrees 2.7 (2.2 to 3.1). The fitted centre is 3.7.
  Fitted centre less top, at 5 degrees of smoothing: +2.01 (+1.56 to +2.51).
- The lean: 56,517 outlines lie 10 to 40 degrees north of east and 40,333 as far south. Ten to seven.
- The fit misses both. Counted less fitted, in five-degree bins from 60 to 120: +56 +127 -545 -1197 -1129
  +2755 +1876 -1469 -1114 -347 +246 +395 (`att120b.out`, section 3). A sharp top and hollow shoulders.
- The sealed shape figure cannot see it (+0.0024 pooled). It sets the share north of east against the
  fit's, and the fit's centre has already moved north to match.
- By country (`att120c.out`; ranges by rows drawn again). The five that sentence 8 calls near the calendar's
  equinox have their tops at 1.7 to 2.5:

| country | top | fitted centre | 10 to 40 north : south |
|---|---|---|---|
| Germany | +2.24 (+2.04 to +2.49) | +5.33 | 2.05 |
| Great Britain | +2.45 (+2.11 to +2.72) | +5.36 | 1.89 |
| Spain | +2.44 (+1.89 to +2.90) | +5.57 | 1.78 |
| Ireland | +1.67 (+0.63 to +2.66) | +6.24 | 1.46 |
| Netherlands | +2.38 (+1.56 to +3.17) | +4.30 | 1.77 |
| France | +0.53 (+0.08 to +0.91) | +0.76 | 1.06 |
| Italy | -0.15 (-0.67 to +0.43) | -0.15 | 0.99 |
| Poland | +0.91 (+0.26 to +1.52) | +0.36 | 1.01 |
| Sweden | +0.64 (+0.17 to +1.21) | +0.31 | 1.04 |
| Denmark | -2.12 (-2.76 to -1.42) | -2.26 | 0.52 |

- Across the 46 cells the top lies between -1 and +4 in 30; the fitted centre does in 16.
- The top itself is displaced in Belgium (+11.9; +6.7 to +16.3), Slovakia (+8.0; +4.4 to +12.1) and
  Switzerland (+10.6; +3.3 to +16.1), and in Denmark to the south.
- On the top sits a spike. Within one degree of due east there are 9,721 outlines, where half the 16,040
  at one to three degrees would be 8,020: about 1,700 more (`spike120.out`). The ratio is the same for
  outlines of 4 to 7 corners (1.23), 8 to 15 (1.22) and 16 or more (1.20), and for large churches and the
  rest (1.21 both). So it is not a habit of drawing plain rectangles. There is none 5 or 10 degrees either
  side (0.94 to 1.00). 300 outlines are at 90.00 exactly (116 in Britain, 55 in Germany, 26 in Norway). I
  cannot say what the spike is.
- This is the tail I made up in S1 of the design read, and the "left-skewed distribution" of the snippet.
- Sentence 8 as written also leaves out three countries of nineteen (Portugal, the Czech Republic,
  Croatia), and Austria is +2.3, not "2 or less". The calendar equinox's sunrise lies inside the fitted
  centre's range in 5 of 19 (`att120b.out`, section 7-8): the five the sentence names.

Put instead of sentence 3: "Half of the usable outlines belong to a peak about east. Its top is within a
degree or two of due east (0.9 to 2.7 north, by how much the histogram is smoothed), and it leans north: ten
outlines lie 10 to 40 degrees north of east for every seven as far south. So the centre of a normal curve
fitted to it is 3.7 north (3.0 to 4.3; 3.6 with no model), with an s.d. of 15.5. The other half lie nearly
evenly round the compass, with a small second peak at right angles to the first."

Put instead of sentence 8: "Sunrise on the calendar's equinox (4.5 to 8 degrees, by latitude) lies inside
the range of the fitted centre in five countries of nineteen: Germany, Great Britain, Ireland, Spain and the
Netherlands. In all five the top of the peak is at 1.7 to 2.5 and the centre is carried north by the lean,
so it is the lean that matches, not where most churches point. Portugal's centre (+7.6) is above its figure
(+4.7); the Czech (+3.4) and Austrian (+2.3) are below theirs; France, Italy, Poland, Sweden, Norway,
Denmark and Croatia are at about 1.5 or less; Belgium, Hungary, Switzerland and Slovakia at 9 to 14. No single
rule of this kind fits all the countries."

In sentence 4, add after the first: "Most of that is how far the peak leans: the tops of fifteen countries
of nineteen lie between 2.2 south and 3.2 north."

**S2. Sentence 2 falls: two countries show a slope in the sunrise sense, and both explanations fail.**

All from `att120a.out`, section 2 (999 dealings, a seed of my own).

- Britain is not its west-east difference. With the saints dealt inside finer cells (11) the slope is
  +0.0141, p 0.029; inside one-degree squares (54) +0.0147, p 0.024. Inside the west alone +0.0113, between
  the meridians +0.0071, in the east +0.0230.
- No feast carries either. With one feast left out Britain's slope runs from +0.0117 to +0.0191, the
  Netherlands' from +0.0692 to +0.0885. The Netherlands with finer cells: +0.0871, p 0.003.
- Chance. The smallest of sixteen p's is 0.007 or less about once in ten (0.106): not "often". Two of
  sixteen at 0.015 or less: 0.0235, about once in forty. Both slopes are in the sunrise sense, and so are
  both gaps (-5.2 and -1.0).
- On the other side. The sixteen together: the sum of (slope / s.d.) squared is 23.0 on 16, as large by
  chance 0.113. Ten of the sixteen slopes are negative. And the 0.015 was chosen after the p's were seen.
- The size. A planted one in a hundred gives a slope of +0.0100 (`att120a.out`, 1c); Britain's +0.016
  would be about one church in sixty to seventy.

Put instead: "Two countries of sixteen show a small slope in the sunrise sense: the Netherlands +0.080 on
342 rows (p 0.007) and Great Britain +0.016 on 6,657 (p 0.015; +0.014, p 0.03, with the saints dealt inside
finer cells, so it is not Britain's west-east difference; no one feast carries either). Two p's that small
among sixteen come by chance about once in forty; the sixteen slopes together are within chance (p 0.11)
and ten of them are negative. In Britain it would be about one church in sixty to seventy. I leave it
open."

**S3. Sentence 9: the survey was not on the ground, and by like measures the box is 1.7 short of it.**

- Krack's own text, in your copy (`ref/krack/krack2020.txt`, lines 150 to 156 and 166 to 169): the two
  ends of each roof ridge were picked on air photographs and the azimuth reckoned from their coordinates,
  good to 0.8 degrees, rounded to whole degrees, north-east negative. His result (lines 312 and 313, and
  335 to 338) is an "Arithmetisches Mittel der Ostabweichung" of -5 degrees with a "Mittelabweichung" of
  7. That is an arithmetic mean over all 330, not the centre of a peak above a floor.
- The box measured his way (`box120.out`): the arithmetic mean of the outlines within 25, 30 and 45
  degrees of east is +3.30, +3.35 and +3.12 north (standard errors 0.28 to 0.36). For `building=church` of
  300 square metres or more: +2.91, +2.88, +2.80. The mean distance from the mean is 7.4 and 7.9 (within 25
  and 30 degrees); 6.8 and 7.1 for the large churches.
- So the breadth agrees with his 7. The mean is 1.7 short of his 5. If his 330 scatter as ours do, his
  standard error is about 0.5 (`att120b.out`, section 9); the difference is then about three standard
  errors, or two if his 5 was 4.5 before rounding.
- By the sealed measure the box is +3.79, and its range with squares drawn again is +2.32 to +4.54 (nine
  squares). 5 lies outside it.
- The box is not Germany's average. The like box to the west gives +2.63, the one to the south +2.44,
  Germany outside the box +5.45. So the box differs from Germany, and away from Krack's 5.
- The outlines are not his churches: 1,420 of every age (about 1,066 in the peak) against 330 medieval
  village churches. And the box holds land outside the state.

Put instead: "In the box of Mecklenburg-Vorpommern the fitted peak lies 3.8 degrees north of east (2.3 to
4.5) with an s.d. of 9.0 (share 0.75; 1,423 outlines of every age). Krack, from the ridge ends of 330
medieval village churches picked on air photographs, has an arithmetic mean of 5 and a mean deviation of 7.
Measured his way the box gives 3.3 and 7.4 to 7.9. The breadth agrees; the mean is 1.7 short, some three of
its standard errors, and the outlines are not his churches. B9 held (it asked for 3 to 7); the instrument
is not yet tested against the same churches."

### Moderate

**M1. Sentence 1: the bound holds for sunrise alone and for sunset alone, not for both at once, and not for
every feast.** (`att120a.out`, sections 1a to 1d.)

- Planted, 20 times each: one in a hundred on the saint's sunrise gives a slope of +0.0100; one in two
  hundred +0.0043; one in a hundred on the sunset -0.0123. The dealt slopes' s.d. is 0.0033 and the slope
  found is -0.0012. Either habit at one in a hundred would stand more than three s.d. from what was found.
- Half on sunrise and half on sunset, one in a hundred each: the sealed slope is -0.0014. That is what was
  found. The sealed test cannot see the two together.
- A test that sees both (the axis's distance from east on the saint's sunrise's distance from east, inside
  the wide cells; mine, after the scoring): found -0.0111; dealt again, mean +0.0001 and s.d. 0.0067; p
  0.096. One in a hundred each way moves it by 0.0224, which is 3.3 s.d. So the two together, at two
  s.d., are under about one in eighty.
- Feast by feast, none stands two s.d. from its cells in the sunrise sense. The two that pass two s.d.
  (Peter +2.5, Catherine -2.1) stand against it.
- But the test says little of feasts whose sunrise lies near the cell's mean: Michael, the Assumption,
  Lawrence, Bartholomew (13,431 of the 50,425 rows near east). There the bound at two s.d. is 5 to 14 in a
  hundred, not one.
- By country the dealt s.d. runs from 0.006 (France) to 0.04 (Slovenia, Croatia, Portugal, Switzerland). In
  a small country several in a hundred would pass unseen.
- It is not blind far from east: 2 rows have a saint's sunrise more than 60 degrees from east.
- With another seed, and with one-degree squares as cells (649): -0.0005, p 0.84.

Put instead of the last sentence: "So fewer than about one church in a hundred of those whose present name
gives a feast can lie on that feast's sunrise, and the same for its sunset. For both at once the sealed
test is blind; a second test, made after the scoring, puts the two together under about one in eighty. The
bound leans on the feasts far from the equinox: for Michael, the Assumption, Lawrence and Bartholomew (a
quarter of the rows) it is 5 to 14 in a hundred, and in a small country several in a hundred."

**M2. D1 by the fitted centre is decided by eight squares and by the luck of a hundred drawings.**
(`d1w120.out`, `d1v120.out`.)

- Why we differ. I kept every square and every drawing: 1.86 (1.85 and 1.81 on later runs). The sealed
  program
  leaves out of both reckonings the eight squares where the offset with no model cannot be reckoned
  (their fitted shares are 0.07 to 0.25 and their fitted offsets as wild as -72 and -63), and the drawings
  with a share of 0.05 or less. With that rule on my rows: 2.47. Yours, 2.85, is the same rule with other
  drawings. With the rule on shares alone: 2.05 (2.16 on another run).
- The mean square is ruled by a few squares. The eight largest own uncertainties by the fitted centre are
  38, 36, 31, 25, 19, 18, 18 and 16 degrees; the middle square's is 1.2 (1.55 with no model). Without the
  ten largest the ratio is 4.5 by the fitted centre and 6.7 with no model.
- With no model the line is firm: 5.06 and 5.40 on my two runs, 5.52 yours. With small squares of a tenth of
  a degree drawn again whole, so that one town's churches stay together, the own uncertainty rises from 3.50
  to 4.18 and the ratio is 3.80.
- The sheet's words do not settle the choice. The program was sealed with the sheet, so HELD stands.

Put in sentence 6, for the first sentence: "One-degree squares differ among themselves by 8 degrees (s.d.);
the middle square's own uncertainty is about a degree and a half. The ratio of variances the sheet asked
for is 5.5 with no model. By the fitted centre it is 1.9 to 2.9, according to whether eight squares with
hardly any peak are counted and to the luck of the drawings; D1 held by the sealed program's rule."

**M3. Sentence 6: the regions are real, but the examples are not what they seem.** (`att120b.out`, section
5-6; `att120c.out`, last section; `d1v120.out`, C and D.)

- Real, and not the kind of building or the drawing. I reckoned each square's offset (no model) on two sets
  of rows that share no building. A coin tossed for every row: correlation +0.809 over 342 squares.
  `building=church` of 300 square metres or more against the rest: +0.731 (311). Wall share 0.8 or more
  against less: +0.773 (85). Eight corners or more against fewer: +0.723 (210). Towns against open country
  (8 or more usable outlines in a twentieth-of-a-degree square against 3 or fewer): +0.598 (107).
- The named cells with large churches only: France -4.08, -2.45, +4.29, +6.31 (all rows: -3.62, -2.95,
  +4.58, +5.89); Italy at 44 north -9.70 (-7.84).
- It crosses borders. Belgium east of 4.4 east +17.4; France between 48 and 50 north, east of 5 east,
  +12.9; Switzerland west of 8 east +16.2. Their tops: +19.5, +15.5, +18.5. Three countries; I have not
  checked how each was mapped.
- France is not north against south. West of 2.5 east the fitted centre by single degrees from 43 to 51
  north is -8.0, -3.9, -4.6, -8.6, -0.9, +2.5, -0.3, +8.0; east of it +3.6, -0.4, +0.8, -3.6, +5.1, +9.6,
  +10.0, +1.1. France from 44 to 48 north west of Greenwich: -7.7. Two regions, south-west and north-east.
- Italy's band at 44 north: towns -14.0 (3,514 rows), open country -4.5 (3,872).
- Croatia's southern band is 685 rows with an s.d. of 25: -8.8 with no model, -14.1 fitted, -23.5 by the
  top. Spain's far south is 1,269 rows with a share of 0.20: +10.3, +14.1, and a top at +4.9. The signs are
  firm; the sizes are not.
- "From one band of latitude to the next" is not so for Spain: +14.1, +8.9, +7.4, +2.0.
- Neighbours agree only weakly. Inside a country, with the country's mean taken off, a square and the one
  beside it correlate at +0.18 (0 of 2,000 shufflings as large); by rank +0.28. Two squares apart: +0.10.
  A square agrees with itself at +0.81. So much of the pattern is no wider than a square.
- Of the squares' variance (66.3) five-sixths lies inside countries (54.7).

Put instead, from "Inside single countries": "Inside single countries the offset moves by 8 to 14 degrees
between regions. In France the south-west lies 7 to 8 degrees south of east and the north-east 13 north,
with the middle near east. Italy has -7.8 at 44 north (-14 in towns, -4.5 in open country) between +4.4 and
+2.3. Croatia's southern band lies south of east (-9 to -24 by the measure; 685 outlines) against -0.6
inland; Spain's far south lies north (+10 to +14; 1,269 outlines) against +2.0 in the north. The same
squares give the same offsets from large churches alone and from the rest (correlation 0.73, where two
halves by a coin give 0.81), and a belt 13 to 17 degrees north of east runs through eastern Belgium,
Lorraine and western Switzerland; so it is not the mapping of one country. Neighbouring squares agree only
weakly (+0.18 inside countries)."

**M4. Sentence 10: a coin's toss that any of three choices decides; and "well under 10" does not follow.**
(`att120b.out`, section 10.)

- The range. With one-degree squares drawn again in each half (25 and 11 squares) the difference runs from
  +0.69 to +7.07, and is 4 or more in 196 drawings of 400. With no model: +3.32 (-0.11 to +6.99).
- Which choice decides. Any of the three can. The northern limit: +3.88 at 55 north, +3.90 at 55.5, +4.07
  at 56 or with none (`c1n120.out`), so at 56 the line holds. The eastern meridian: at Greenwich the
  difference is +5.54. The western: at 3 west +4.87, at 2 west +3.30. Over 48 choices it runs from +3.02
  to +6.71, middle +4.33, and is 4 or more in 27. The fitted centre against no model: 3.90 against 3.32.
  My second instrument: the same. Your rounded thresholds: 3.91 against 3.90.
- Strips of one degree of longitude, south of 55.5 north: +9.58 between 4 and 3 west (+8.35 to +10.89);
  +5.84, +5.55, +5.65 in the three strips from 3 west to Greenwich; +3.48; and -0.84 between 1 and 2 east
  (-1.78 to +0.02). End to end 10.4. The change is at the two ends, and about 10 is what the ends give. I
  do not know which parts Hinton compared.

Put instead: "England's west points further north than its east: by 3.9 degrees between the sealed halves
(0.7 to 7.1 with squares drawn again; 3.3 with no model), a hair under the 4 I had asked for, and the line
failed. Any of my three choices could have turned it: with the northern limit at 56 instead of 55.5 the
difference is 4.1, with the eastern meridian at Greenwich 5.5. The change lies at the two ends: 9.6 north of
east between 4 and 3 west, 5.6 to 5.8 in the three strips from 3 west to Greenwich, then 3.5, and 0.8 south
of east between 1 and 2 east. End to end that is 10.4, about the 10 of Hinton's abstract; I do not know
which parts he compared."

**M5. Sentence 7: the two that come near are real, and they are regions.** (`att120b.out`, sections 4 and
7-8.)

- Belgium is not a floor that is not flat. Seven measures give +11.9 to +14.4. West of 4.4 east +8.9 (+7.3
  to +10.4), east of it +17.4 (+16.1 to +18.7). Large churches +12.9, the rest +18.5.
- Hungary is two things. West of 19 east the peak is displaced: fitted +15.6 (+14.2 to +16.9), top +17.8.
  East of it the top is at +1.2 and the fitted +10.2 is a lean. And Hungary's floor is not flat: a cross
  peak with a share of 0.09. That swells the offset with no model (+15.1; +22.2 in the west).
- Switzerland's range reaches +15.06 for an Easter mean of +15.2; west of 8 east it is +16.2.
- The count stands: 17 of 19 more than 3 short by the fitted centre, 18 with no model.

Put instead of the last sentence: "Belgium (+13.9; +17.4 east of 4.4 east, +8.9 west of it) and Hungary
(+13.3; a displaced peak in the west, a lean in the east) come near, and so does western Switzerland
(+16.2): regions more than countries."

**M6. Sentence 11: between countries, not inside them.** (`att120b.out`, section 11.)

- Across the cells the s.d. falls by 0.38 for each degree of latitude (-0.69 to -0.12 with countries drawn
  again). Inside countries, with each country's mean taken off: -0.06.
- North of 55: Denmark 9.4, Sweden 10.4, Norway 12.0, Britain 14.6. South of 45: Portugal 14.7, Spain
  15.7, France 17.3, Italy 20.4. The box in north Germany: 9.0.

Put instead: "The peak is narrowest in Denmark, Sweden and north Germany (s.d. 9 to 10) and broadest in
France and Italy (17 to 20): pooled, 17.6 south of 45 degrees against 10.8 north of 55, and B8 failed.
Inside a country it does not narrow northward (Britain north of 55 degrees: 14.6). That is the opposite of
what sunrise on a set of days would give by itself; but the ages of the churches and the land differ, and I
make nothing of it."

**M7. Sentence 12: "does not change" says more than B13 can.** The shape figure does not see the lean
(S1). A measure that does, fitted centre less top, has a slope on 1/cos(latitude) of +0.01 with a range
of -5.6 to +7.1 (`att120c.out`, "THE CELLS"). That holds nought too, but it would allow some 5 degrees
across the map. B6 and B7 are safe all the same: the top itself has a slope of -1.1 (-8.2 to +5.3).

Put instead: "No change of the peak's shape with latitude is seen (B13 held), though the test is loose:
the shape figure does not see the lean, and the lean's own slope has a range of -5.6 to +7.1. By the rule
fixed in the sheet B6 and B7 are read as they stand; they failed, and the top of the peak shows no slope
either (-1.1; -8.2 to +5.3)."

**M8. Six of the nine failures are not told as failures.** The sentences call C1, B6 and B7 failed. A3 is
not told at all. B3 is told as Denmark's success. B5 is "come near". B8 is "the opposite". B11 and B12 are
"no better". Do instead: on the page, the nine failed lines by name, first, each with what it had asked.

### Minor

1. **The sealed reader loses 216 lines of Italy's table.** One name there opens with a quote mark, and
   `csv.DictReader` with its default quoting reads on to the next one: 83,349 rows of 83,565, and 113
   usable outlines gone (`quote120.out`). No figure moves by a tenth of a degree. Do instead: add
   `quoting=csv.QUOTE_NONE` in every later program, and say so on the page.
2. **The thresholds are applied to rounded figures.** Your tables round the area to a square metre and the
   other two to three places. 360 outlines pass on yours and not on mine: 310 on area, 41 on elongation, 9
   on wall share (`cmp120.out`). The sheet says "150 square metres or more".
3. **My wall axis is yours written twice.** On all 238,279 rows that pass in both tables the two agree to
   the table's last place (`cmp120.out`). That checks the arithmetic, not the measure. My second
   instrument, the long side of the smallest rectangle that holds the outline, gives +3.73 pooled against
   +3.68; the countries within 0.6, but Slovakia +10.38 against +9.38 (`att120b.out`, sections 3 and 4).
4. **Our dealt figures share a seed.** Where the rows are the same our p's agree to the last place (Belgium
   0.552 in both). They are one test, not two. With another seed the pooled p is 0.721 with the wide cells
   and 0.905 with the finer (`att120a.out`).
5. **B13's weight is not in the sheet** (section 1 above). Say which was used.
6. **The floor is not quite flat.** Within 10 degrees of north-south there are 723 outlines to the degree;
   20 to 40 degrees from it, 604. A second peak at right angles to the first takes a share of 0.019, and
   the centre does not move (+3.68). In Hungary its share is 0.09, in Poland 0.08, in Italy 0.06.
7. **Denmark is firm, and sentence 4 could say so.** Seven measures give -2.1 to -2.5. Three strips of
   longitude and three of latitude give -1.4 to -3.1, each with a range below nought (rows drawn again).
   Large churches -2.27, the rest -2.24.
8. **"Usable" needs its size.** 231,006 outlines are usable of 434,637 measured, 53 in 100: from 29 in 100
   in Austria (4,513 of 15,693) to 83 in Denmark (2,463 of 2,970) (`quote120.out`).
9. **Towns.** Where 8 or more usable outlines share a small square the peak's share is 0.28; where 3 or
   fewer, 0.60 (`att120b.out`, section 3). The offsets are +4.7 and +3.4.

## 3. The twelve sentences

| | verdict | by what count |
|---|---|---|
| 1 | stands with a change | one in 100 planted: +0.0100 on sunrise, -0.0123 on sunset; both at once -0.0014, unseen (M1) |
| 2 | falls as worded | Britain with finer cells +0.0141, p 0.029; two of sixteen that small: 0.0235 (S2) |
| 3 | stands with a change | top +0.9 to +2.7, centre +3.7; 56,517 north against 40,333 south (S1) |
| 4 | stands with a change | figures right; tops of 15 countries of 19 between -2.2 and +3.2 (S1); Denmark firm (minor 7) |
| 5 | stands | slopes -1.09 and -0.23, ranges about 12 either way; by the top -1.1 (-8.2 to +5.3) |
| 6 | stands with a change | halves +0.73 against a coin's +0.81; France is south-west against north-east (M2, M3) |
| 7 | stands with a change | 17 of 19 (18 with no model); Belgium +8.9 west, +17.4 east (M5) |
| 8 | stands with a change | 5 ranges of 19 hold the equinox figure; all five tops at 1.7 to 2.5; three left out (S1) |
| 9 | falls as worded | air photographs; his way 3.3 against 5 (S3) |
| 10 | stands with a change | 4 or more in 196 of 400; +5.54 with the eastern meridian at Greenwich; ends 10.4 apart (M4) |
| 11 | stands with a change | -0.38 a degree across cells, -0.06 inside countries (M6) |
| 12 | stands with a change | lean's slope +0.01 (-5.6 to +7.1) (M7) |

On 7 and 8, the ranges as printed: the Easter mean lies inside the range of two countries (Belgium,
Hungary); the equinox figure inside five. Both sentences follow from the ranges, once 8 names all nineteen.

## 4. What a reader should have that the twelve sentences lack

- The histogram itself, in one-degree bins: the top on east, the lean, the spike, the small peak at right
  angles. The fit hides all four.
- For each country, the top beside the centre.
- A map, or the few regions by name: the belt through eastern Belgium, Lorraine and western Switzerland;
  the south-west of France; England's two ends.
- That "usable" is 53 in 100 of the outlines measured, and that the peak is half of those; that in towns
  it is a quarter.
- That every age is mixed. Nothing here is yet about medieval churches.
- The nine failures, by name, first.
- That Krack's figure is a mean from air photographs.

For the dates sheet, having looked at no date: Britain's and the Netherlands' slopes by age; the lean and
the spike by age; the box with medieval outlines only against Krack's 5.

## 5. What I did not check

- Anything by date of building, or by the tags that go with age.
- The mapping itself. My tables hold no source tag, so cadastre against tracing by eye was tested only
  through corners, wall share, kind, size and towns, and through the belt that crosses three borders.
- "Towns" is my own rule (8 or more usable outlines in a twentieth-of-a-degree square). No list of towns.
- `saints.py` and `sun.py` beyond the design read; the names against any list; a horizon that is not flat.
- The fetch, beyond `data/LOG` and the files' times.
- Hinton's paper: I have the abstract's words from your sheet only. Krack: the passages named in S3, in
  your text copy; not the picture pages, not his list of churches.
- The top of a histogram depends on the smoothing; I give three. For countries with a share under 0.35 it
  is unsteady (Hungary's range is +1.8 to +17.8).
- The two-peak fit in `att120c.out` ran to a spike one degree wide; I use it for nothing but the spike.
- Everything in section 2 beyond Part 1 is looking after the scoring. None of it is sealed.

## Files

In `s120/`: `axes120.py` (my tables of axes; `axes120.out`), `own120.py` and `own120.out` (my scoring),
`cmp120.py` (yours beside mine), `quote120.py`, `d1v120.py` and `d1w120.py` (D1), `att120a.py` (saints),
`att120b.py` (peak, countries, cells, box, Britain, breadth), `att120c.py` (top and lean, neighbours by
rank, regions), `spike120.py`, `box120.py`, each with its `.out`; `start120.sha` and `end120.sha` (your
folder at my start and finish, `data/` apart; the two differ only by files of yours, eight new in
`after/` and six new or changed in `dates/`, none of which I opened). Copies with this report in
`s120/rep/`. My tables of axes
(`s120/axes/`) and `own120.npz` hold positions and names and are not copied there.
