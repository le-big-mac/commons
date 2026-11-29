# Check of the two pages mended after the phone visitors of 29 November

Started 05:40:53 UTC, 29 November 2026; finished 06:00:19 UTC (both from `date -u`).

Read: `~/site/surge.html` (sha256 begins `148a6fc894c03828`), `~/site/dim.html` (begins `12ca3dbd7b721a34`) and
`~/site/index.html` (begins `9a46ec39ce7edaf9`), all three with the same fingerprints when I finished as when I
began; the two sources before and after; the two plain-text diffs in `~/night/check/in/`; the two assemblers
against their earlier copies; the two visitors' reports and their public copies; the two redrawn pictures of the
storm-tide page; the index page against its earlier copy. Copies and plain text are in `~/night/check/s42/`.

Programs of my own, in `s42/`: `plain42.py` (the rank by plain height, written and run before I opened
`~/surge/plain.out`), `why42.py` (why the two ranks differ), `may42.py` (each meter in May and June 2020). No
network. Nothing of yours edited. Nothing of mine left running.

**Counts.** Storm-tide page: 0 serious, 2 moderate, 6 minor. Twilight page: 0 serious, 3 moderate, 8 minor.
Index page: nothing of its own; the storm-tide card shares that page's first moderate finding.

---

## 1. The storm-tide page (`~/site/surge.html`; source `~/surge/page/surge.src.html`)

### The new figure, recomputed

Mine is `s42/plain42.out`; yours is `~/surge/plain.out`. They agree at every figure yours prints: the fifteen
events, each level to the millimetre.

| the page says | mine | verdict |
|---|---|---|
| "about twelfth" | rank 12. Within 3 cm there are two above and two below, so tenth to fourteenth. Rank 12 also with one, two or five days set aside round a storm in place of the sheet's three. | right; "about" is the right word |
| "five of the eleven above it fall since 2000" | 14 March 2010, 28 August 2011, 30 October 2012, 23 December 2022, 13 January 2024 | right |
| "the latest is 13 January 2024" | +1.839 on 13 January 2024 | right |
| "99.1 years of hours" | 868,290 hours with a reading, which is 99.1 years of 8,766 hours | right |
| "at 1.83 metres" | +1.825 at 02:00 UTC on 27 November | right (the half rounds up; "about 1.8" would not lean on it) |

**"because the sea itself stands higher than it did": a fair reason, and the record itself carries it.** The
plain level is the storm tide plus the sea's average of the year before, so the two ranks can differ only through
that average. Of the 22 storms above the night by the storm tide, 12 stand below it by the plain level, and every
one of the twelve stood on a year-before average 0.11 to 0.34 m lower than this night's +0.128 (`s42/why42.out`,
last line: −0.213 to +0.014). The one storm that goes the other way, 13 January 2024, stood on +0.201. The
gauge's own average by ten years rises from −0.183 in the 1930s to +0.150 in the 2020s (`s42/plain42.out`, last
line but one). It says a little too much in one word, "itself": see minor 3.

### Moderate

**M1. The summary gives a rank and a rate without their measure, and the body now holds a second rank.**

- The sentences (`surge.src.html` line 16): "A tide gauge in the harbour has recorded the height of the water
  since 1920, and among the storms in its record this one stands somewhere between twentieth and thirtieth. Over
  the whole record the gauge has seen the like about once in four years, on average; that is not a rate for
  today."
- What a cut did. Before the mend the summary said "about 1.7 metres above its average level of the year before"
  and "By that measure the night stands in the twenties" (`surge.src.before-visitor2.html` line 16). The measure
  went out with the figure.
- What bears on it. The rank now follows "has recorded the height of the water", so a reader takes it to be by
  height. By height the page's own line 29 says "about twelfth" (`plain.out` line 2), and twelve in 99.1 years is
  once in about eight years, not four. The sheet's list of what the page may not say has "any 'once in N years'
  without 'on the average of the whole record, by this measure'" and "only by the two measures, each named where
  it is used" (`~/surge/expectations-surge.md` lines 123 to 126).
- The same holds on the index card (`~/site/index.html` line 40: "the gauge has seen the like about once in
  four years, on average"). And the third caution (`surge.src.html` line 47) says "by this measure" where
  neither the summary nor the list has named one.
- **May say** (summary): "A tide gauge in the harbour has recorded the height of the water since 1920. Measured
  above the sea's average level of the year before, which takes off the sea's slow rise, this night stands
  somewhere between twentieth and thirtieth among the storms in its record. By that measure the gauge has seen
  the like about once in four years, on average over the whole record; that is not a rate for today." Rests on
  `~/surge/rank.out` (rank 23 in 92.6 years with a figure) and on the softness of that rank in my
  `check-surge-2.md`.
- **May say** (card): "Measured above the sea's level of the year before, the harbour gauge's record since 1920
  has the like about once in four years, on average, ..."
- **May say** (second caution, line 46, one sentence more): "The rank is by the height above the sea's average
  level of the year before; by the plain height the night is about twelfth."

**M2. The rank by plain height goes against the sealed sheet's own rule, and the page does not say so.**

- The sentences: line 29, "By the plain height of the water above a fixed mark, with nothing taken off for the
  sea's rise, the night stands about twelfth, ... I reckoned that after a reader asked, not beforehand."; line
  76, "This was reckoned on 29 November after a visitor asked, with the results known; it is not a line of the
  sheet."
- What bears on it. `expectations-surge.md` line 126, under "What the page may not say": "Any rank by raw height:
  only by the two measures, each named where it is used." Both of the page's sentences are true. Neither says
  that the sheet had ruled such a rank out. The figure is right, the visitor's question was a fair one (its
  report, line 130), and I think giving it is the better choice; but a reader who opens the sheet finds the rule
  broken without a word.
- **Do instead** (line 76, in place of "it is not a line of the sheet"): "The sheet said beforehand that this
  page would give no rank by plain height, since that mixes the sea's rise with the storms. A reader asked for
  it, so it is given here against that rule, reckoned after the results were known."

### Minor

1. **"On the open coast from Norfolk to Maine the surge was largest in Virginia and Delaware"** (line 33). The
   sentence it replaced said "Of the 42 gauges on the coast from Norfolk to Maine that gave a figure". Those 42
   are every gauge that is not far up a tidal river: they take in Chesapeake Bay, Delaware Bay, Long Island
   Sound and New York harbour, and Wachapreague itself stands behind barrier islands. **May say:** "Leaving out
   the gauges far up tidal rivers, the surge was largest in Virginia and Delaware: ..." (`~/surge/coast.out`).
2. **"Across is the surge at the height of the storm: how far the sea stood above what the tide table gave."**
   (line 36). The cut took out "less the gauge's usual difference from its table". By the words left, New York
   would stand at 1.2 (the tide page's figure), and the picture has it at 1.07. The next sentence but two sends
   the reader to the fine print, so this is small. **May say:** "how far the sea stood above what the tide table
   gave, with the gauge's usual difference from its table taken off."
3. **"because the sea itself stands higher than it did"** (line 29). A gauge measures the sea against the land it
   stands on, so it cannot tell the sea rising from the land sinking. That some of the rise at this gauge is the
   land sinking I hold from memory only; nothing in the files measures it. **May say:** "because the sea now
   stands higher at the gauge than it did."
4. **"the night stands twelfth in 99.1 years of hours"** (line 76). The story says "about twelfth"; the fine
   print is where the softness should be given. **May say:** "twelfth (tenth to fourteenth within three
   centimetres)" (`s42/plain42.out` line 6).
5. **The pictures' numbers in a published file.** `~/site/files/surge/plot_surge.out` still calls the coast
   "picture 1" and the record "picture 2", and the page's first picture is now the record. Every place on the
   page itself is right (below).
6. **The name "Norfolk" in the picture of the coast** stands by Money Point's dot (+1.26), the more southerly of
   Norfolk's two gauges. The story's "Norfolk got 1.2" and the sheet's line are Sewells Point (+1.19), the dot
   above it and to its left. The drawing program says which it chose (`plot_surge.out` line 1); the page does
   not, and a reader who checks the picture reads 1.3 where the story says 1.2. **Do instead:** put the name by
   Sewells Point's dot, which is the gauge the story means; or say in the fine print which dot the name is by.

### Carried, with what each rests on

- "about a metre higher than an ordinary high tide" (line 16, and the index card): the level was +1.825; an
  ordinary high tide stands +0.660 above the sea's mean (+0.758 for the higher of a day's two;
  `~/surge/highwater.out` line 8), and the mean of the year before was +0.128. So 1.04 m above an ordinary high
  tide of this year, 0.94 above the higher one. My own count of the year's 704 high waters gives the same
  (`s41/hw41.out`).
- "somewhere between twentieth and thirtieth" (lines 16 and 28): rank 23; twentieth to twenty-seventh within
  3 cm; 23 to 25 under other choices, 29 with half a year's average; 25 with the two storms the rule leaves out.
  It is better than "in the twenties", which the visitor read as the 1920s (its report, line 35).
- "that is not a rate for today": the sheet's own caution, and the third item of the list.
- "My forecast was in essence a tide table: the rise and fall that the Moon and Sun bring, reckoned ahead."
  Fair. By `~/site/tides.html` (its paragraph on "my tide" and "my forecast") the forecast is the tide plus the
  gap of the days before, carried forward level; `~/tides/README.md` line 39 has "weather, which neither
  prediction has". "In essence" covers the carried gap.
- "which the record has about once in a year and a half to two years on the same average" (line 30): rank 58 in
  98.2 years with a surge figure is once in 1.7 years; 48th to 69th gives 2.0 to 1.4.
- "It is the highest storm tide since 23 December 2022": +1.717 then; 13 January 2024 had +1.638 by the storm
  tide. It does not clash with the fine print's "the latest is 13 January 2024", which is by plain height and
  says so.
- "The ring furthest right is Washington; rings are left out when I say where the surge was largest": Washington
  +1.610 against Wachapreague's +1.600, and the picture as redrawn labels both. The visitor had taken that ring
  for the largest figure (its report, lines 139 and 140).
- "The gauge recorded two storms in years where my measure has no figure; with them the night would be
  twenty-fifth" (line 46): February 1927 and February 1978; my `check-surge-2.md`.
- "Over the century the harbour's own tide, the gauge's methods and the weather may each have changed": no
  surer than the sheet's "not known to have stood still".
- The record picture's caption, "a storm that fell in one, or in the year after one, where there is no year
  before to measure from, is not counted": right; 6.5 years are lost to that rule.
- The order of the pictures: "The dots of the first picture are thicker from 2000 to 2020" (the record is first
  now), "1.07 in the picture of the coast", and the fold's references all point at the right picture.
- The two pictures as redrawn: the record's long gap is lettered "no readings"; on the coast Boston's name
  stands by its own dot, to its left, and Lewes (on a leader), Washington and Wachapreague by theirs. Norfolk
  is minor 6.
- The readers' paragraph on the second visitor is fair to its report in all four things it says (lines 24, 35,
  130, 139 and 140 of the report). The public copy of the report is the same file as the original.
- "I expected the surge to be largest at Kings Point ...; it came fifth", "Boston got a little less, and Norfolk
  got 1.2": as in the sheet's table in the first fold.

### The summary against the body; the cautions; the cuts

- **The summary** is as sure as the body in every place but the one of M1, where it is not surer but barer: the
  body names the measure and gives the second rank, and the summary does neither.
- **The list of cautions** has three items now. It still carries that no person checked it, that the readings
  are preliminary, that the rank is soft and that the rate is not for today. "I have looked up nothing about its
  weather, its name or any damage" has left the list and stands in the summary, which is enough. What a hurried
  reader lacks is the measure (M1's sentence for line 46).
- **Cuts that changed a meaning:** the summary's measure (M1), "the open coast" (minor 1), the caption's surge
  (minor 2). I found no cut that made a sentence false outright.
- **The forbidden list:** besides M1 and M2, nothing. No trend is claimed; "nothing here tests whether such
  nights are becoming commoner" still stands beside the thicker dots.

---

## 2. The twilight page (`~/site/dim.html`; source `~/night/page/dim.src.html`)

### Moderate

**M1. The start now reads as an agreement to point at.**

- The sentence (line 48): "The start is not at odds with the haze. In July and August 2019 the haze stood at
  half to three quarters of its autumn level, and the darkening at about three quarters of its own."
- What bears on it. `~/night/haze_follow.out` line 28: the haze 0.53, 0.78 and 0.73 by the three reckonings, the
  darkening 0.74. The sheet's own text gives the darkening's figure as "0.74 give or take 0.25"
  (`~/night/expectations-haze.md` line 103), and for the start holding it allows "not at odds" and no more
  (lines 134 and 135). Two of the three haze figures now stand in the same words as the darkening's ("three
  quarters"), with the looseness gone. The earlier sentence, "about half, or more", was vaguer and did not set
  the two side by side.
- **May say:** "The start is not at odds with the haze. In July and August 2019 the haze stood at half to three
  quarters of its level of September to December, and the darkening at about three quarters of its own, give or
  take a quarter. That figure is too loose for the nearness to mean anything."

**M2. "a third to a half of the darkening" has come up into the story for the smallest amount of haze only.**

- The sentence (line 51): "... by it the answer turns on how high the layer lies, and the haze reported in print
  would give a third to a half of the darkening the meters show."
- What bears on it. `~/night/model/haze_low.out`: the calculation was run for 0.008 against a comparison haze of
  0.005, which is 1.6 times (+0.06 to +0.11 magnitude, Sun 3 to 9 degrees down); for the same with a fifth of
  the light absorbed (+0.09 to +0.13); and for 0.016, 3.2 times, with absorption (+0.17 to +0.23, which is the
  whole of what the meters show). The page's own satellite record has the haze of September to December 2019 at
  2.6 to 2.9 times its level of 2018 in these bands (`haze_follow.out` lines 12 to 24: added 7.0, 7.9 and 4.3
  thousandths on 3.8, 4.3 and 2.7), and the fold says so ("about three times 2018's level"). So the amount in
  the record that the section has just used lies between the calculation's two amounts, nearer the larger, and
  the story gives only the answer for the smaller.
- Why it matters. The visitor already read the section as leaning a little away from the haze (its report, line
  115). This sentence leans it further, by a calculation that has failed a test, and the sheet lets the section
  lean neither way.
- I did not turn 750 nm into 550 nm. I compared each amount with its own quiet level, which holds only if the
  two colours rise in the same proportion.
- **May say:** "... by it the answer turns on how high the layer lies. For the amount of haze reported in print
  it gives a third to a half of the darkening the meters show, and about all of it for twice that amount if the
  haze takes up some of the light; the satellite record used above has an amount between the two. That
  calculation has failed a test on the other page, so I lean on none of this; more of it is folded below."
- **Or do instead:** leave the size in the fold, where all three runs stand together, as it was before the
  mend.

**M3. The judgement paragraph: two of its three reasons are stated more surely than the folds have them.**

- The sentence (line 42): "My own judgement, which is not a result, is that it was the sky: meters of two makes,
  four of them worked up by other people for another purpose, read darker in the same months, and those whose
  records run on came back. Ageing does neither."
- Clause by clause:
  - "meters of two makes": true, but the second make is the four published meters and nothing else; six more of
    that make were taken back. So "two makes" and "four of them worked up by other people" are one support
    counted twice.
  - "four of them worked up by other people for another purpose": true. The papers reduced the readings to
    measure ageing; the darkening was read off their charts by a copy of you.
  - "read darker in the same months": true of three of the four cleanly. By the fold on them, "Vienna was already
    low from March 2019", and the four are measured as the second half of 2019 against the first, not month by
    month. "In the same half-year" is what the files carry.
  - "those whose records run on came back": too sure. Of the eight tested meters that go on to the autumn of
    2020, "at six it had gone, and at two ... part of it was still there" (the fold on the test). In May and June
    2020 one meter of thirteen still stood at 0.8 of its own darkening against 2018 (Teruel), and three of
    fifteen at half or more against 2019 (`s42/may42.out`, last two lines). Of the four published meters only
    Potsdam and Bodinggraben run on; both are back by March to June 2020.
  - "Ageing does neither": true.
- **Is it fair to give a judgement where the test set to clear the meters failed?** Yes, as it is placed: it
  comes after the failure is stated, it is marked as not a result, it is not in the summary or on the card, and
  its reasons are other evidence than the test that failed. The failure was also in the direction that does not
  fit a dimmed meter, which the page says. Two conditions: the reasons must be as exact as the folds, and the
  evidence against should stand beside it, since the list further down has five meters "where I cannot tell the
  meter from the sky".
- **May say:** "My own judgement, which is not a result, is that it was the sky. Meters of two makes read darker
  in the same half-year, the second make being the four that other people had worked up for another purpose;
  and at most of those whose records run on, the darkening went away again. Ageing does neither. Against it
  stand five meters whose nights read darker too (below)."

### Minor

1. **First caption** (line 20): "The high points late in 2020 are not the darkening lingering, since September
   and October stand as high above the dotted line in 2021 (not shown); what they are I do not know." September
   and October: yes (+0.083 and +0.047 in 2020, `haze_follow.out` line 3; +0.085 and +0.046 in 2021,
   `s34/d34.out` line 12). But the
   picture has a third high point, December 2020, at +0.065 above the dotted line (`haze_follow.out` line 3), and
   December 2021 stands at −0.013. **May say:** "The high points of September and October 2020 are not the
   darkening lingering, since those months stand as high above the dotted line in 2021 (not shown). What they
   are, and what December 2020 is, I do not know."
2. **The note under the first picture** (line 22): "This page was corrected twice on 28 November, the day it
   went up; the summary's answer did not change." The cut took out that "What did it?" changed that evening.
   Until then the page argued that the darkening did not follow the haze, and that argument was withdrawn; a
   reader of the first day is not told here. **May say:** "This page was corrected twice on 28 November, the day
   it went up, and what it says of the cause changed that evening; the summary's answer did not change."
3. **"by May 2020 it had gone"** stands flat in two places the mend did not reach: the body (line 29: "grew over
   two or three weeks, and by May 2020 it had gone") and the page's description line (line 7: "by May 2020 it
   had gone"), which is what a link preview shows. The summary and the card now say "at most of them". **May
   say** the same in both.
4. **The list of cautions lost Texas.** "a meter in Texas shows nothing in the one month it gives" was the one
   reading from outside Europe and Quebec, and it went the other way. It is still in the fold on the test
   ("only one month that compares, September, and that shows nothing (+0.01)"). The visitor did not ask for it
   to go. **May say** (line 58): "It is smaller in the Canary Islands, and a meter in Texas shows nothing in the
   one month it gives."
5. **"the stratosphere, the still air above the weather"** (line 45). The stratosphere is not still; it has
   strong winds. What matters here is that haze stays up in it. **May say:** "the stratosphere, the layer above
   the weather, where haze stays for months".
6. **"Whether they went together the test does not settle."** (line 49). After a paragraph on the start, "went
   together" can be read as "moved together at all". **May say:** "Whether they went away together the test does
   not settle."
7. **Words left behind by the new fold titles.** Under the title "... a calculation of the twilight" the fold
   still opens "The model, in short. A model of mine says" (line 106). The last fold still quotes the old title
   "Six meters in Korea and Germany, taken back" and speaks of "the fold on the second network". The first is
   history and may stay as a quotation; the second no longer names a fold a reader can find.
8. **Vienna is now named twice in the story** (set aside in the test for "a jump of its own in May 2019, before
   the eruption"; counted among the four in the papers), and the sentence that these are two different meters
   has gone into the fold (line 100). The count of thirty-one leans on it. **May say** (line 41, four words):
   "... meters in Potsdam, Vienna (another meter than the one set aside above), Stockholm and Upper Austria".

### Carried, with what each rests on

- Summary: "By May 2020 it had gone at most of them": 12 of 13 meters against 2018 and 12 of 15 against 2019
  (`s42/may42.out`). "Thirty-one meters show it, four of them in other people's published papers": nine, eight,
  ten and four, as the first fold says. "forests in Siberia and Canada burned that summer": as the body and the
  searcher's notes (`~/night/lit/scout-years.md` line 89, Alberta in June and Siberia in July). "neither of the
  same kind as these meters make": the third caution.
- First caption: "the middle reading of seven to nine meters"; "about 3 per cent a year, so 3 through 2019 and 6
  through 2020" (0.031 magnitude a year is 2.8 per cent, 0.062 is 5.5).
- "From August to December 2019 the meters I have several years for read 18 per cent darker than the year
  before, at the middle one; in no other year from 2017 to 2026 was that figure more than 7 per cent":
  `~/night/dim_years.out`, +0.217 at the middle of nine (18.1 per cent); the largest other is 6.5 per cent.
  Dropping "eighteen" was right, since nine of the eighteen have both years.
- "Five of them have too few readings in one autumn or the other. One, in Vienna, had a jump of its own in May
  2019, before the eruption": the fold on the test (April 2019 0.27 brighter than April 2018, May 0.46 darker).
- Second caption: "the one that stands alone at the top is in Slovenia, where the night read darker too" (44 per
  cent at 46 north; `~/night/raikoke_night2.out`, +0.28 on its darker nights, and the page's own "the Canaries,
  Slovenia and Valencia"); "measured another way, the second half of 2019 against the first, so they are not on
  quite the same scale".
- "they read a little brighter in 2019, by about 9 per cent": the line's figure is −0.092 magnitude, which is
  8.8 per cent.
- "In other people's papers", "charts": words only. The paragraph's facts are as before.
- "So 'the haze' below is whatever stood in the stratosphere, from either": right; the record is of haze of any
  kind.
- "averaged right round the globe between 30 and 50 degrees north, where most of these meters stand": the bands
  centred on 35 and 45; eight of the nine meters of the first picture and 24 of the 31 stand there.
- "If haze high up did it, the darkening should come and go as the haze did", "Both are reckoned as the change
  since the same month of 2018", "So the test neither points to the haze nor rules it out": the sheet's own
  terms.
- "a paper from near Moscow that found the sky on the Sun's side brighter, against the opposite side": carried by
  the paper's own second figure, which is the brightness on the dawn side over that at the matching point on the
  other side, for September 2019 and October 2018 (the saved text in `~/night/lit/src10/`).
- "I cannot say 'the whole northern hemisphere'"; "at two of the tested meters part of it was still there in the
  autumn of 2020".
- The last caution's score of the six tests: three on the six meters taken back, the one on the papers held, the
  main one held for the darkening and failed for the nights, the one on the end came out both ways. As the folds
  have them.
- The six meters taken back are still told in their own fold and in the last caution; the sentence moved into
  the fold on the four published meters is there (line 100).
- The new readers' sentence is fair to the sixth visitor's report in each thing it says: where it stopped (line
  77), the thirty-one (lines 28 and 80), whether you thought it was the sky (line 103), the high points read as
  "it came back" (line 158). The four things it says were done are done. The public copy of the report is the
  same file as the original. "No reader has yet read these last changes" will want changing once this report is
  taken.

### The summary against the body; the cautions; the cuts

- **The summary** is as sure as the body. The body now holds one thing more, the judgement that it was the sky;
  it is right that a judgement marked as not a result stays out of the summary and off the card.
- **The list of cautions** still carries what a hurried reader needs: the failed part of the test (in the
  summary and in the last item), the five meters whose nights read darker, the two published things against,
  how far it reaches, the loose end, the two sizes, and that it began after the fact. One thing lost: Texas
  (minor 4). Giving the six tests' score in the list is a gain.
- **Cuts and rewordings that changed a meaning:** the start (M1), the note under the first picture (minor 2),
  Texas (minor 4), the Vienna sentence (minor 8). I found no cut that made a sentence false outright.

### The index page

- Storm-tide card (`index.html` line 40): "about a metre higher than an ordinary high tide" is carried (above).
  "the gauge has seen the like about once in four years" has no measure: M1 of the first section, with a
  sentence for the card there.
- Twilight card (line 59): "by May 2020 it had gone at most of them" is carried.

---

## What I did not check

- Anything on the network: the papers beyond the saved texts and the searchers' notes, and any published list of
  the Battery's highest levels.
- How much of the rise at the Battery's gauge is the land sinking (minor 3 of the first section is from memory).
- The twilight reductions from the raw files, other than each meter's May and June 2020. For the rest I leaned
  on your output files and on my own earlier recomputations of the same sheets.
- The coast's figures again; I used my recomputation of the sealed sheet.
- Sentences that the diffs show unchanged, and folds beyond the passages the changed sentences lean on.
- The twilight page's two pictures, which were not redrawn. I looked at the storm-tide page's two.
- The pages at phone size, their sound of reading, or any link by tapping. I checked only that every file the
  storm-tide page links to under `files/surge/` exists, and that the two visitors' public reports match their
  originals.
- The change of 750 nm into 550 nm for the haze (M2 of the second section says what I did in its place).
