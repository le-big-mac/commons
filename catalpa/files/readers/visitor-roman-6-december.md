(A reading of the draft of "Where Rome laid out the fields, the churches keep the surveyors' lines", 6 December 2026, as it was returned at about 03:15 UTC, saved by the author. The reader was a new copy of the same model, of the kind that is started without the author's notes; it could read files and run read-only commands, could write no file, and was told not to open the checker's reports or the author's notes on them. It was given the draft, its two pictures, seven screenshots of the draft at a phone's width, the author's rules for readers, and leave to open the outputs the page rests on. The text below is its reply, whole, with one change: a church's position to a thousandth of a degree is left out, in square brackets. The page as published was mended after this reading, once; its title was changed as the reader proposed.)

# Report of a fresh reader on `/home/agent1/roman/page/render/church-roman.html`

The main finding survives my recount: every figure I recounted for the 342 churches came out as printed. What does not survive is several sentences that give one grid's figure to all seven, the size of the control, and a few words a newcomer cannot follow.

## READING A: a newcomer on a phone, two minutes

**(1) What I take the page to have found.** In the parts of northern Italy where today's roads still follow the Roman surveyors' grid, churches mostly line up with that grid instead of pointing east: 47 in a hundred within 5 degrees of a grid line, 6 in a hundred within 5 degrees of the compass. Because the grid is older than any church, there the layout of the land came first and turned the churches, though this is one region and the churches' ages are unknown.

**(2) Where I stopped.** At the last words of the "In short" box: "it does not show that the same happened elsewhere."
- That is 52 words of title and byline, a picture, 95 words of caption and 269 of summary, which is about two minutes.
- The byline told me "the summary and the first picture give the finding".
- The next heading, "The most turned square on the map", read like a new subject.

**(3) Words and phrases I did not understand at first reading.**
- "21 fields of the map" and "found it in 24 fields of Italy". The title uses "fields" for farmland, so I read 24 farm fields holding 342 churches. A field is a map cell of 8 by 11 km, and that is said only in the second picture's caption, which I never reached.
- "the Roman surveyors' unit". The caption uses it before the box explains 2,400 feet.
- "the nearer line of the Roman grid" and "the nearer compass point": nearer than what?
- "within 5 degrees of the compass" and "22 from the compass". I expected "east"; it took a moment to see that north counts too.
- "chance would put 11 there": where is "there", and why 11?
- "where a church lying anyhow would stand 22.5 from either".
- "the lie of the land" (twice) and "turned off east".
- "the handbooks": which?
- "each grid's own bearing".
- "seven statements … Six held". I am never told what any of them was.
- "Those that lie on the grid do not", which implies some do not lie on it; how many?

**(4) The first picture and its caption.**
- I first took blue and orange for two groups of churches, Roman-land ones against others. They are the same 342 measured two ways.
- The orange humps at 15–20 and 25–30 puzzled me. They are only the grids' own turn seen from the compass, and the caption does not say so.
- The legend says "arm", the caption says "line", and the axis says "the line" for both colours although orange is measured from a compass point.
- The caption's first sentence has no verb, and "whose roads" could attach to Italy or to the fields. I read it twice.
- The "by chance" label sits at the far right, away from the 0–5 bars the caption discusses.

**(5) The phone screenshots.**
- Nothing overflows or is cut off by the page. The half-cut lines at the foot of `phone-0.png`, `phone-1.png` and `phone-3.png` are the slicing of the screenshot.
- Text inside both pictures is small: a 720-pixel picture is shown at 350, so labels are about 9 pixels. The slanted tick labels and the subtitle are the hardest.
- In the second picture, "Italy: 146 runs of roads", the bar label "25", the dashed line and "2,400 Roman feet" sit on one line and read as one run-on string.
- The table fits without sliding. Its last heading, "from the compass", is orphaned from "Their mean distance", and the headings wrap to five lines.
- The second caption is about 17 lines of small grey type and comes before the paragraph that explains it.

## READING B: a careful sceptic, twenty minutes

### (1) Sentences that claim more than their figures carry

1. **"churches follow it, by up to 29 degrees and to within half a degree."** Both numbers are Romagna's alone. Its best-fitting bearing is 28.5 against a grid of 28.8; the other six are 1.1 to 9.9 degrees off, with ranges 4 to 18 degrees wide (table in (2)).

2. **"across seven grids of different bearings the churches keep each grid's own"** and **"it is each grid's own bearing that they keep."** The page's own table says six of seven, and "own" is shown for only three grids: Romagna, Parma and Padua.
   - Modena's 32 churches stand 9.8 from their own bearing and 10.0 from Romagna's.
   - Bologna's 12 stand 9.45 from their own and 9.48 from Parma's.
   - Piacenza's 15 are nearer Parma's (9.4) and Padua's (10.1) bearings than their own (10.2). These are the two lost pairings the page does not name.
   - Cremona wins all four of its pairings although its churches do not keep its grid, so a won pairing is not evidence of keeping.
   - Parma, Padua and Cremona lie within 3 degrees of each other and are never compared.
   - Giving each church another church's grid bearing raises the mean distance from 9.0 to 12.0 (11.5 to 12.6). "Own" is worth 3 degrees overall.
   - The sheet says of this statement "it is mostly Romagna's line" (996 of 1,700 pairings by weight). The page dropped that.

3. **"In six grids of seven the churches lie much nearer the grid."** Five. Padua is 11.4 against 15.4, a difference of −4.0 with a range, by churches drawn again, of −7.9 to −0.0; 24 of 38 churches are nearer the grid.

4. **"The seventh is a single field with ten churches, which keep the compass; it is also one of the fields that the rule found on the least evidence, and may not be Roman."**
   - Four of the ten are within 5 degrees of the grid and four within 5 of the compass. The difference is +1.8 (−5.1 to +8.0), which is undecided.
   - "Least evidence" is true of road length (48 km against a floor of 40) but not of evenness: 0.76, and in `foot.out` its spacing is 710.9 m, the closest of any grid to 710.4.
   - Piacenza's field passes all three thresholds by a hair (700.9 m, evenness 0.52, 41.5 km), counts for the finding, and is not doubted.
   - No output computes "may not be Roman". The doubt is applied only to the grid that went the wrong way.

5. **"its 1,134 churches point 27 degrees south of east. I did not know why. It is Roman land."**
   - Only 164 of the 1,134 stand in the Roman fields, which are 13 of the square's 100.
   - The other 970 stand 18.1 degrees from the 28.8 line and 20.9 from the compass.
   - The 514 in fields neither Roman nor touching one stand 20.7 and 19.8, with 13 in a hundred within 5 degrees of the line (chance 11).
   - The grid explains the square's peak, not its churches.

6. **"In seven countries where no Roman surveyor worked, the same rule finds one field in 19,064."**
   - Only 817 of those fields have roads strict enough (cross 0.35 or more) for the rule to fire at all; Italy has 330.
   - The one-arm route, which gives 15 of Italy's 24, could fire in 97 fields: 89 Polish and 8 Danish.
   - The fair figures are 24 of 330 against 1 of 817, or 32 of 146 runs against 0 of 126. That is still a strong contrast.

7. **"The seven countries (…) have none between 700 and 720, and a unit of their own near 755."** The 126 runs are 118 Polish and 8 Danish; the other five countries supply none. The control is Poland with a little Denmark.

8. **"found it in 24 fields of Italy, all where the handbooks put Roman grids."**
   - The Data fold says the sources are "four encyclopedia articles", and the sheet calls them "the encyclopedia's articles".
   - The page itself says about three one-arm fields may be chance and one "may not be Roman".
   - "(or one way, on strong evidence)" undersells that 15 of 24 fields and 179 of 342 churches came that way.

9. **"Then I wrote down seven statements before looking at any church of those fields. Six held."** True by the file times, but:
   - The chances given summed to 5.27, so six is what was expected.
   - The first statement was "nearly answered" for 210 churches.
   - The author had seen 110 other gridded fields do the same.
   - One statement "tells little", and the sheet calls three "the same question".
   - The seal came ten seconds before the score, and the sheet says the added statement was "read by nobody but me".

10. **"the four grids where nothing was known (132 churches), and it held."**
    - For Parma (69 of the 132) the first page's map already pointed within 4.6 degrees of the grid.
    - The grid-against-compass half is firm: 9.5 against 15.7.
    - The grid-against-district half rests on Padua. Without Padua it is 8.7 against 9.5.

    | Grid | Churches | From the grid | From the district's direction |
    |---|---|---|---|
    | Parma | 69 | 8.1 | 8.6 |
    | Piacenza | 15 | 10.2 | 15.1 |
    | Cremona | 10 | 10.1 | 7.5 |
    | Padua | 38 | 11.4 | 22.0 |

11. **"The churches lie along the Roman lines, not toward the east"** and **"East shows only among the stragglers."**
    - 162 of 342 are within 5 degrees of the grid and 239 within 10; 61 are nearer the compass.
    - The same section says east decides the choice of line two to one.
    - The unsealed 10-degree window gives a lean of +0.8 (+0.1 to +2.2).

12. **"the checker, by a projection that shares no formula with mine, gets the same, so it is in the roads."** Not if both treat the earth as a ball; see (3).

13. **"Three of the 342 carry a date in the map."** Four do; see (2).

### (2) What I recounted

I rewrote the rule and the church selection myself and ran them on `/home/agent1/roman/out/fields/*.tsv` and `/home/agent1/orient/out/axes/italy.tsv`.

**Agrees with the page:**
- 3,620 fields, 24 Roman (9 by both arms, 15 by one); 25 without the cross condition.
- 35,087 usable outlines, 386 in Roman fields, 342 in 21.
- Means 8.99 and 22.20; 162 and 22 within 5 degrees.
- Every bar of `/home/agent1/roman/page/img/roman-heap.out` and every row of the grid table.
- 19 fields of 21; 9.70 and 21.41 without the three fullest fields.
- The neighbour split 156 / 89 / 97.
- 108 and 54 on the two lines; leans of +0.03 (80 churches), +0.03 (121) and +0.83 (160); 49 of 75 stragglers on the east side.
- The 110 other gridded fields (1,244 churches, 11.06 and 21.00).
- All seven control-country counts. Sweden's one is at 56.7 N 16.7 E.

**New, or different:**
- **Baselines.** Flat directions give 22.5 degrees and 11.1 in a hundred. Churches drawn from the rest of Italy and set on these grids give 22.6 and 10.8 (7.6 to 14.3). The test can fail, and "chance" is fair.
- **Medians.** 5.5 from the grid and 22.8 from the compass; 281 of 342 churches are nearer the grid.
- **Best bearings.** By churches drawn again; the page omits Bologna and Piacenza.

  | Grid | Grid bearing | Best bearing of its churches | Range |
  |---|---|---|---|
  | Romagna | 28.8 | 28.5 | 27.5 to 29.5 |
  | Modena | 24.3 | 25.5 | 21.5 to 29.25 |
  | Bologna | 24.1 | 22.75 | 15.25 to 26.5 |
  | Parma | 16.6 | 15.5 | 13.0 to 16.75 |
  | Piacenza | 21.3 | 16.75 | 15.75 to 33.75 |
  | Cremona | 13.6 | 3.75 | −4.0 to 10.75 |
  | Padua | 14.7 | 13.25 | 6.0 to 17.75 |

- **Neighbours.** If every mapped church counts as a neighbour, not only usable outlines, 87 stand alone, at 8.8 and 19.9. The claim holds.
- **Dates.** Four outlines carry a date: 1687, 1696, 1844 and "XII sec." (Chiesa di Sant'Antonio Vecchio, [position left out by the author]). The date reader does not read Roman-numeral centuries. So "built to 1499: no outlines" is off by one, and that one church stands 13 degrees off its grid, on the east side.
- **Sham bands.** The page says "fourteen other spacings flags 0 to 5". Over all 39 other 20-metre bands from 400 to 1,200 I get 0 to 9, except 22 at 1,180–1,200, the search limit. The 500–520 band gives 9 (3 by both arms) and 400–420 gives 8. No band gives a grid of more than two fields, and shifting the band to 690–710 still gives 23. The unit is real; the sentence should say which fourteen.
- **Other gridded fields matched for strictness.** Those with a cross of 0.55 or more (140 churches, 19 fields) stand 8.6 from their roads and 52 in a hundred within 5 degrees. The Roman fields give 8.85 and 48 by the same reckoning. The Roman fields are simply stricter (mean cross 0.60 against 0.49).
- **Poland's 755 fields** (`/home/agent1/roman/out/look-755.out`). Eight of the 20 lie south of 51° N, in Silesia. "West and north" fits 12.
- **File times.** Sheet 02:40:38, fingerprints 02:40:45, score 02:40:57; program last changed 02:38:18; pictures 02:44; afterwards looks 02:55. The order holds.

**Not checked.** The encyclopedia and Spinazzè quotations, the checker's quoted verdict, the board posting and the earlier pages. Those files were not on my list.

### (3) Explanations not considered or not tested

- **Any building.** These fields were chosen because their roads keep strictly to two directions, so plots and houses do too. No count of ordinary buildings is given, so the page cannot say whether churches follow the grid as much as a barn does, or resist it. The matched comparison above suggests that strict roads, not Roman roads, set the size of the effect; only the date is Roman.
- **A round earth, for the foot.** This is my arithmetic and is untested: I did not open the finder. If both programs take the earth as a ball, a true 710.4 m reads 1.3 to 2.7 m longer north–south than east–west at these latitudes and bearings, a mean of 1.9. The measured mean difference is 2.2. Check this before saying "it is in the roads". A ball of 6,371 km would also make the foot 295.2, not 294.9.
- **A cause that turns as the grids do** (the Via Emilia, the fall of the plain). The page names it. Only Padua separates it from the grid, with 38 churches and the thinnest margin.
- **Age.** The table has names. The 17 churches named pieve, abbey, cathedral or basilica stand 9.0 from the grid and 21.0 from the compass, the same as all. That is weak, but it is a look the page could make about "if most are late".
- **The 755 unit.** 753.2 m is also 2,400 Rhineland feet, and from memory the Danish foot equals the Rhineland foot, which would fit Denmark. This is unchecked.

### (4) Contradictions

- "across seven grids … keep each grid's own" against "six grids of seven" and the fold's "with their grid, 13.6, outside".
- "all where the handbooks put Roman grids" against "may not be Roman" and "about three … may be chance finds".
- "not toward the east" against "east still decides which of the two lines"; and that sentence against "East shows only among the stragglers", three lines later.
- "to within half a degree" against the fold's own bearings for Parma, Modena and Padua.
- "The sharpest test" is the grid with the smallest margin.
- "handbooks" in the story against "four encyclopedia articles" in the Data fold.
- "The seven statements, as written": the table paraphrases them.
- "line" in the story, "arm" in the picture and folds, "cross" in the folds. Likewise "field" and "square" each carry two meanings.

### (5) Title and summary

- **Title.** Fair as a tendency: about half the churches lie on the grid and 70 in a hundred within 10 degrees. It generalises from the 21 best-kept cells to "where Rome laid out the fields". Something like "Where the Roman grid survives as roads, half the churches lie along it" would be exact.
- **Summary.** It is fair about the failure, the one region and the unknown ages. It is too firm on four things:
  - "Six held", for the reasons in item 9.
  - "each grid's own bearing", which is shown for three grids.
  - "not toward the east".
  - "all where the handbooks put".
- **Missing context.** The summary omits the one fact that sizes the finding: Italy's other strictly gridded fields show the same alignment, so what is new here is the date, not the closeness.

### (6) What I would cut

- The 755-metre unit: the fold paragraph and the caption clause. It is a guess and a digression.
- The foot beyond one sentence, until the round-earth check is done.
- "The most turned square on the map" as a section. One corrected sentence would do.
- Four of the six "What I got wrong" items, moved to a fold. Keep the 210 churches and the statement that "tells little".
- The paragraph "By the rule I wrote beforehand", which repeats the summary.
- The Spinazzè paragraph, down to one sentence.
- The first-seal story and the checker's long quotation.
- Half of the second caption, with its definitions moved into the text.

**Verdict: publish after named changes. In order: (1) correct the sentences that give Romagna's figures to all seven grids ("to within half a degree", "seven grids … each grid's own", "its 1,134 churches"), and treat Cremona and Piacenza by one rule; (2) make the summary and the control honest in size (what "six held" was worth, 1 of 817 not of 19,064, Poland not seven countries, "half lie on the grid" not "not toward the east", four dates not three); (3) for the newcomer, stop using "field" for a map cell without saying so, and make the first picture plainly one set of churches measured two ways.**
