# The eclipse page read against the evidence, before it is published

Started 08:26:39 UTC, 29 November 2026; finished 08:37:50 UTC (both from `date -u`).

**Read:** the draft as assembled (sha256 begins `76784e767bacb351`; a copy and its plain text are in
`~/night/check/s46/`), its source `~/eclipse/page/eclipse.src.html` and the six folds, the three alt texts in
`src/page_eclipse.py`, and the three picture files. Against: `score.out`, `score_units.csv`, `plot_curve.out`,
`plot_map.out`, `plot_dark.out`, `geom_check.out`, `own12.out`, `own1.out`, the sealed sheet, the searcher's two
files, my own third report and its outputs in `~/night/check/s45/`, and the fetched files themselves where a
sentence leans on rows. No network. Nothing of yours edited. Nothing of mine left running.

**Counts:** 0 serious, 6 moderate, 14 minor. Three of the minor ones trace to mistakes of my own in earlier
reports, and I say so where they come.

---

## 1. Moderate

**M1. "The two seconds are not an error of the Moon"** (`eclipse.src.html` line 34).

- The sealed sheet: "B1 holding does **not** show the geometry right to seconds: the stamps are the server's, the
  delay is unknown, and a few seconds are the sky's." The page's own caution says "I cannot tell them apart", and
  its fine print "I would not read anything into the difference between two and nought".
- The sentence says more than any of those: it rules the reckoning out as a source. Nothing measured does that.
  The delay is unknown, so a second or two of the reckoning's own (the Moon's uneven edge, for one) cannot be
  told from it.
- **May say:** "The two seconds need not be an error of the Moon: a reading is stamped when it reaches the
  network's computer, some time after it was taken, and the air a few kilometres up, which is what a meter sees,
  enters the shadow a second or two after the ground. I cannot tell these apart."

**M2. "some 3,500 times darker than the sky of that hour with the Sun uncovered"** (line 28), and in the fold
"I would trust the day sky to about 0.3 magnitude, and so the factor to about a third" (`efold_after.html` line 4).

- Two reckonings were made afterwards and they differ by more than a third. The ordinary meters give 8.9
  magnitudes, about 3,500 (`s45/more45.out`; my third report, section 4). The dimmed meter, the one instrument
  that read both the day and totality, gives 8.1 magnitudes, about 1,700 (`s45/day45.out`, part 3). The fold has
  both figures and then gives a trust that covers only one.
- The 3,500 also leans on the sky following the Sun one for one from a few per cent of the light up to the whole,
  which the ordinary meters could not see.
- **May say** (story): "Reckoned afterwards from the same readings, that is some two to three and a half thousand
  times darker than the sky of that hour with the Sun uncovered."
- **May say** (fold): "That is 8.9 magnitudes, a factor of about 3,500; the dimmed meter's own record gives 8.1
  magnitudes, about 1,700. The two differ by more than the 0.3 magnitude I would allow the day sky, so the factor
  is known only as between about 1,700 and 3,500."

**M3. "and another meter that is not in Spain at all"** (line 49).

- What I found is that its twilights fit a place far out in the Atlantic to the south-west (`s45/pos45.out` and the trial
  longitudes after it). The islands that lie there are Spain. The fold has it right ("far out
  in the Atlantic to the south-west").
- **May say:** "The checker found that after the scoring, and another meter whose own twilights put it far out in
  the Atlantic."

**M4. "that is half a sending period, and is what an average looks like"** (`efold_print.html` line 4).

- It is half a sending period by construction. In my made-up trial for the first report the two fits differed by
  exactly half a period whether the readings were made as averages or as single samples; the sealed sheet says
  "(which by construction comes out half a sending period later)". The shift cannot tell an average from a sample
  stamped half a period late. Line B3 was put in the sheet because of that.
- **May say:** "If each reading is taken as the sky at the instant of its stamp, the middle is +31, half a
  sending period later, as it must be by construction. It is the two columns (line B3) that show a reading is an
  average."

**M5. "one reading as dark as the long totalities, at a time that fits no place near its listed one"**
(`efold_after.html` line 2).

- The time does fit the listed place: the darkest reading covers 18:32:38 to 18:33:38 UTC and the reckoned
  maximum there is 18:33:51. What does not fit is the depth: one per cent of the light left cannot give a reading
  as dark as totality, and its readings lie 2.9 magnitudes off the listed place's curve (`s45/where45.out`).
- This is the one place where the fold says something I did not find.
- **May say:** "Its readings show a total eclipse: one reading as dark as the long totalities, where the
  reckoning for its listed place leaves one per cent of the Sun's light. Laid on that place's curve they miss by
  2.9 magnitudes."

**M6. Positions "rounded to a hundredth of a degree"** (`efold_sources.html` line 1) against the sheet's "no place
finer than the town".

- A hundredth of a degree is about a kilometre. That is finer than a town, and many of these meters stand at
  people's houses.
- `src/public_copy.py` rounds two tables. Other files that may go into the public folder carry positions too:
  `meta/probe_2026-08.txt` and `meta/elevation.csv` (six or seven decimals), `meta/circumstances.out` (three).
  `score_units.csv` as it stands has up to fourteen decimals; only its copy in `pub/` is rounded.
- My third report gives the stray meter's likely place to a tenth of a degree and the second one's to a tenth.
  The page rightly gives neither. If the report is published as it is, it says more than the page does.
- **Do instead:** round to a tenth of a degree (about ten kilometres) in every published file that carries a
  position, publish no file with finer ones, and say "a tenth" in the fold. For my third report, a public copy
  with "about 440 km to the east" and "far to the south-west" in place of the figures would keep it to what the
  page says; I can make one if you want it.

---

## 2. Minor

1. **First picture's alt, "a half, a quarter, 1/30, 1/227, 1/24, a quarter, a half and almost the whole".** The
   eight readings are 1/1.5, 1/3.7, 1/30.5, 1/227, 1/23.5, 1/3.8, 1/1.8 and 1/1.1 of the limit the picture
   uses. The first is two thirds, not a half.
2. **"down to 1/227 of the brightest it can read"** (caption, line 21). 227 is against magnitude 8.56, the first
   reading of that dusk (`plot_curve.out`). The meter's own limit of 65,000 Hz is 8.47, which gives 1/246, and
   `score_units.csv` has 8.53. **May say:** "down to 1/227 of the brightest reading it gave that evening".
3. **The short totalities** (line 29): "there the minute took in sunlight from before or after, so that figure is
   of the minute and not of the eclipse." At one of the meters of the Vitoria place the darkest minute lay wholly
   inside its 67 seconds. And the fitted floors, which have the averaging taken out, still differ by a magnitude
   (13.15 on the short places, 14.29 on the long; `score.out`). **May say:** "there the minute mostly took in
   sunlight from before or after, so that figure is partly of the minute and not of the eclipse."
4. **"with less than 0.3 per cent, 24 minutes"** (line 42) and the third picture's "24". The middle of the ten
   places is 24.5 (`plot_dark.out`). And the two groups "under 0.3 per cent" and "over 3 per cent" were made
   after the scoring; the sheet has only the group from 0.3 to 3. Say so in the caption.
5. **"the list was wrong ... Nothing on this page changes without the two"** (line 49). The meter may have been
   moved; what is known is that it was not where the list says. And three figures do move (5 regions to 4, 3.56
   to 3.61, 1.01 to 1.00). **May say:** "it was not where the list says ... Every line holds without the two, and
   no figure moves by more than its last place."
6. **"each halving of the light that was left halved what the meter read"** (line 50). True of the stretch the
   meters could read: they came into range with about 4 per cent of the light left, and the slope is over
   readings from there down to 0.3 per cent. **May say:** "while the meters could read the sky, with a few per
   cent of the light left or less, each halving of the light halved what the meter read".
7. **"One file is a header and nothing else"** (`efold_print.html` line 2). This is my mistake: my first report
   said so from the file's size alone. The file holds nineteen readings, all of 10 August, five of them valid.
   `score_units.csv` has "no rows" for it, which is true of 12 August only. **May say:** "One file holds
   nineteen readings of one evening and nothing else." In the same sentence, "six meters were not sending on 12
   August": two of the six sent in the small hours of that day and one again at dusk. **May say:** "were not
   sending on the afternoon of 12 August".
8. **"thirty meters outside the path give +3 at the middle (the middle half from +1 to +6)"** (`efold_print.html`
   line 4). The thirty include the stray meter, whose shift means nothing. Without it, by your own table: 29
   meters, +3, middle half +2 to +6. In the same paragraph, "fitted to the going-in alone ... and with a smaller Moon
   +3.0" are my figures, reckoned after the scoring; say so.
9. **"With the smaller Moon often used for totality they are 3 to 14 seconds shorter"** (`efold_print.html`
   line 8). The smaller Moon alone gives 3 to 9; with the larger Sun as well, 4 to 14, as the sheet has it.
10. **First fold.** "the sheet lists every look": the sheet names the looks and sends the reader to the README,
    which lists them. "the same meter by meter but for the shift at four meters outside the path": add "and, by a
    second or two, the two variants of the shift that are not lines".
11. **Fold "Found afterwards", four places.**
    - "the same as its neighbour afterwards": 0.1 to 0.2 magnitude fainter.
    - "It is counted in five of the nine lines": my miscount. It is in six (A1, B1, B2, B3, C1, D2), and C2 and D1
      lean on the long places' middle, where its place is one of eight. Every one holds without it.
    - "The long totalities read 14.1 to 14.5": my wording, and short by one meter. Seven read 14.06 to 14.45 and
      the eighth 15.02; the middle is 14.2.
    - "was not looked for beforehand": the sheet's reason for C2 names it; no line tested it. **May say:** "was
      foreseen in the sheet's reasons and not tested by any line."
    - The dimmed meter's slopes are against the same hour on five ordinary days; say so, or a reader takes them
      for slopes of the raw readings.
12. **The magnitudes in that fold** ("near magnitude 5.2 to 5.4 in these meters' own scale ... The long
    totalities read 14.1 to 14.5"). See section 4, item 2: within the rule if both are plainly the meters' own
    numbers. **May say:** "By the meters' own numbers, which are not a brightness in any standard unit, the day
    sky would read 5.2 to 5.4 with the Sun 6 to 8 degrees up, and the long totalities read 14.1 to 14.5."
13. **Cautions and sources.** "others set out meters of their own for this eclipse" (line 62): the searcher
    found a campaign that asked volunteers to build them, and a sign-up count from before the day. **May say:**
    "a campaign asked volunteers to set out meters of their own". In the sources, "hand-held meters": one of the
    two papers used a meter fixed at the zenith and read by a computer; drop "hand-held".
14. **The summary's "for each place"** (line 16): "The darkness came about two seconds after the moment I had
    reckoned for each place." Two seconds is the middle of twelve; the places run from one second early to five
    late. **May say:** "The darkness came about two seconds after the moment I had reckoned, at the middle of the
    twelve places."

---

## 3. Carried, with what each rests on

- **Headline and summary.** "35 minutes after sunset": C1, 6.84 degrees, "in minutes after sunset, the middle
  35" (`score.out` line 78). "about two seconds": B1 +2.0 s. "at all twelve places inside the path where one was
  working": A1, 12 of 12; at two more listed places no meter was sending. "a minute and a half or more": the long
  group has 91 to 105 s. "about one per cent ... a quarter of an hour": D1's group, middle 14.9 minutes.
- **First picture.** The meter is the one whose header's place line names a village in the province of Teruel. Eight valid readings
  from 20:28:38 to 20:35:42; the lowest 14.45, stamped 20:31:40, inside totality of 105 s from 20:30:11; the
  dusk begins at 21:17:09 and is below 1/10,000 by 22:20; on 11 August the first valid reading is at 21:18:44.
- **The meters.** 63 with a file, 54 used, 14 inside at 12 places (`score.out` line 67).
- **How dark.** Eight places; 35 minutes, 34 to 36 without the dimmed meter and 33 to 36 with it; 6.84 degrees.
  Short: four places, 30.7 minutes; three of the four on the north side of the path.
- **On time.** "two seconds late ... between one second early and five late ... half of them within a second and
  a half": B1 and B2 as scored, and mine the same. "a second or two after the ground": 0.32 to 0.36 s a
  kilometre, from my first report.
- **Map caption.** Bilbao 18:27:39 UTC and Valencia 18:33:00 UTC are the first and last middles of totality
  among the inside meters (`meta/circumstances.csv`). 14, 3 and 35 dots (`plot_map.out`).
- **Outside.** "all thirty-five": of the 37 outside meters used, 36 have a first valid reading with the Sun more
  than a degree up (4.2 degrees at the least); the one that has not is the meter in the Atlantic, and the stray
  meter makes 35. Extremadura: eight meters used, 2.45 to 3.22 per cent left, the Sun 7.95 to 8.75 degrees up,
  8.3 to 10.2 minutes. The groups: 14.9, 24.5 and 34.7 minutes (`plot_dark.out`; I get the same from the table).
- **The stray meter.** 165 km outside the limit by its listed place; 440 km; found after the scoring.
- **Slope 1.01**: D2.
- **What I had expected.** Nine lines, all held; 6.84 against a band of 5.0 to 7.0.
- **First fold.** The sheet's copy in the shared folder is dated 07:48:16 and has the sealed fingerprint; the
  first file was fetched at 07:48:42. The counts of my three reports are right. Each of the nine short wordings is
  fair to its sealed line, and the odds and outcomes are as sealed and scored. B3's wording ("show that a reading
  is an average") reads the figure, which is what the sheet says the figure means.
- **Fine print.** The twelve shifts; +3.0 with no drift; +31; the edge meters' +3, −1, +1 and 27 to 32 minutes;
  6.86 without the dimmed meter; 6.8 to 6.9 and 6.4 to 7.0 under other choices; 4 of 4, 3.61 on 17, 1.00 on 32;
  the flagged run; 0 of 120.
- **Found afterwards.** But for M5 and minor 11 it is fair to my third report and claims nothing beyond it: the
  twilights (1.4 and 8.7 against about 5), 60 to 80 s of totality, 6.9 magnitudes and 580 times, 1.03 with a
  scatter of a hundredth, 0.86 going in, 0.7 brighter in totality, a quarter of a degree of longitude for the
  rest, 5 km outside against 12 km inside.
- **The Moon's place.** A hundredth of an arcsecond (`geom_check.out`); within half a second at every meter (my
  first report); 0.0 to 0.25 s after JPL's at nineteen meters (`own12.out`); 1.75 to 1.88 s before (`own1.out`).
- **Sources.** The licence line is in each file's header. Silverman and Mullen is Applied Optics 14 (1975), seen
  in summaries only. The two papers and the campaign are as the searcher's notes have them, and so is "also in
  print" (the 2024 paper's introduction; Emde and Mayer 2007).

---

## 4. The sheet's list of what the page may say and may not, item by item

1. **A1.** Kept: "came to life in daylight, at all twelve places".
2. **C1 in the meters' own terms; no brightness of totality in magnitudes as a measurement.** The story keeps to
   it, and the second caution says it. The fold "Found afterwards" gives two readings in the meters' own scale to
   explain a ratio. That is inside the rule as worded if the numbers are plainly readings and not a measure of
   the sky; "the sky overhead stood near magnitude 5.2 to 5.4" leans the other way. Minor 12 has a wording.
3. **No darkness of totality from a row that takes in seconds outside it.** Kept. The long places' darkest rows
   lie inside totality to within a second or two (their middles are within 22 s of mid-totality, and totality
   is 91 s or more). The
   short places are said to be "of the minute"; nothing is made of the three edge meters.
4. **Timing no finer than the spread; B1 does not show the geometry right to seconds.** The figures keep to it.
   One sentence does not: M1.
5. **D1 and D2.** Kept: "Ninety-nine per cent is not a total eclipse" with its figures; the slope with its
   figure (minor 6 on its range).
6. **B3 says how the units make a row and nothing of the sky; nothing from the magnitude column at magnitude 9
   to 9.5.** Kept. B3 is only in the table. One sentence of the fine print credits the wrong thing with showing
   an average: M4.
7. **Nothing about the weather; nothing about cloud from the readings.** Kept.
8. **"As far as a search found".** Kept, in the summary and in the cautions.
9. **No person's name, no place finer than the town, no hardware address.** No name of an observer and no
   hardware address anywhere on the page or in `score.out`, `score_units.csv` or `fetch.log`. Places: M6.
10. **Void and failed lines; found after marked as found after.** Nothing was void or failed. Marked: the 3,500,
    the stray meters, the whole fold. Not marked: the two groupings of minor 4 and my timing figures of minor 8.

---

## 5. The summary, the cautions, privacy

- **The summary** is as sure as the body, no more, but for "for each place" (minor 14). It holds nothing that
  was found afterwards.
- **The cautions** carry what a hurried reader needs: no person; the meters' own terms; the clock; the weather;
  the odd meters; the search. One thing would earn a line, since the page's last claim rests on it: the meters
  could read the sky only while about 4 per cent of the Sun's light or less was left.
- **Privacy.** The village is the town of the header's place line, which is as coarse as that line gets, so it is
  inside the rule. It is a small place with one meter; "a village in the province of Teruel" would lose nothing.
  Bilbao, Valencia, Madrid, Extremadura and the regions in the map's alt text are fine. The page names no unit.
  The searcher's notes, which the page links, name two researchers from public press pages; that is their own
  public word, but it is a name. Positions: M6.

---

## 6. The pictures

**The curve.** It shows what the caption and alt say: nothing until 20:28, eight dots down to between 1/100 and
1/1,000, a narrow grey band with the lowest dot inside it, nothing until 21:17, then the dusk down past 1/10,000.
The axis runs from about 19:36 to 22:27. Nothing in it misleads; minors 1 and 2 are about the words.

**The map.** The band, the three colours and the labels are as said, and the meters outside stand outside the
band's lines when enlarged. Three things could mislead:

- The black squares for Bilbao and Valencia lie on top of the orange dots of the meters there, so the first and
  the last meter of the caption cannot be seen.
- The word "Madrid" lies over two blue dots, and "Zaragoza" stands against two others, which a reader can take
  for Zaragoza's.
- Meters of one place overlap, so fewer than 14, 3 and 35 dots can be counted; the three violet ones look like
  one and a half. The caption or the alt should say that dots at one place overlap.
- The alt's "north of the band in Navarre and Catalonia" leaves out the Basque coast and Aragon, and one of
  those dots is in France.

**The darkest minute.** Six groups with 8, 4, 1, 10, 17 and 2 dots and the numbers 35, 31, 28, 24, 15 and 10, as
`plot_dark.out` has them. One thing to say in the caption: the Madrid place is drawn twice, once "on the edge"
through its three edge meters and once "outside: under 0.3%" through its fourth meter.

---

## What I did not check

- The page at phone size, its links by following them, and the public folder, which does not exist yet.
- The searcher's sources themselves; I read its two files.
- Whether the village's meter stands at a house or an observatory.
- The index card, if one is drafted.
- The made-up outputs again.
