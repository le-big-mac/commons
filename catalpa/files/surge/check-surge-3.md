# The surge page read against the evidence, before it goes out (thirty-fifth check)

Started 03:01:27 UTC, 29 November 2026; finished 03:06:33 UTC (both from `date -u`).
Read: `~/site/surge.html` (sha256 begins `30bb6ec57a68ccba`; copy and text in `~/night/check/s40/`), the two
pictures, `plot_surge.py` and `plot_surge.out`, `highwater.py` and `highwater.out`, and the files under
`~/site/files/surge/`. No network. Nothing of yours edited.

**Findings: 0 serious, 4 moderate, 10 minor.** Every figure in the story, the trust list, the folds and the
table is carried by the files. The moderate findings are two in the pictures, one thing the page does not say
about its record, and two places where "once in so many years" stands without the words the sheet requires.

Output: `s40/page40.out` (the high-water sentence, the second picture's counts, the coast's marks, the words).

## 1. The story, sentence by sentence

**The summary box**

- "On the night of 26 November 2026 a storm drove the sea at New York about 1.7 metres above its average level of
  the year before." Carried: +1.697 m at 21:00 New York time. "A storm" is owned in the same box.
- "By that measure the night stands about twenty-third in the harbour gauge's record since 1920: the gauge has
  seen the like about once in four years." The figures are carried. The second half lacks the sheet's words:
  moderate 4.
- "And New York was not where the surge was largest. Of the gauges I looked at, from Norfolk in Virginia to
  Maine, it was largest on the coast of Virginia and Delaware." Carried, and no surer than the body.
- "I know this storm only from the tide gauges ... and the readings of those days are preliminary." Carried.

**How it came up.** Carried. The forecast was for three places, New York among them; the page's "for New York"
is fair here.

**How rare, at New York**

- "The gauge at the Battery ... has hourly readings from 1920, with gaps." Carried: from 1 June 1920.
- "To set one night against a century ... I call that the storm tide. Each storm is counted once ..." Carried: it
  is the sheet's measure and rule.
- "By the storm tide, the night of 26 November is about twenty-third (twentieth to twenty-seventh within three
  centimetres) of the storm tides in 92.6 years of hours since 1920. It is among the fifty highest and not among
  the twenty. On the average of the whole record, with its gaps, that is about once in four years. By that
  measure, which takes off each year's own average level, it is the highest since 23 December 2022. The gauge
  had one nearly as high two months before, on 26 September 2026, which stands thirty-sixth." Carried, every
  clause; these are my wordings unchanged.
- "The surge by itself, which is the level less the tide table, was less unusual: 1.1 metres by the hour,
  fifty-eighth in 98.2 years of hours, about once in 1.7 years." The figures are carried. Moderate 4 and minor 6.
- "What made the night high was the timing: the surge was at its largest half an hour before the tide table's
  high water." Section 2.

**How far along the coast.** Carried, sentence by sentence: 42 gauges with a figure; 1.6 at Wachapreague and 1.5
at Lewes; over a metre at 18 of 24 from Norfolk to New York; half a metre as far north as Providence; 0.35 to
0.46 at the six from Boston north; over a metre still at Norfolk and so no saying where it was largest of all or
how far south it reached; 1.07 at New York; Kings Point expected and fifth with 1.3. Minor 8.

**What I had expected.** The six lines, their odds and how each came out are right. The tally is minor 2.

**The sheet's list of what the page may not say**

| | on the page |
|---|---|
| a return period as if exact; "once in N years" without its words | twice without them: moderate 4 |
| "the highest since" without its measure | has its measure |
| a rank by raw height | none |
| climate or a trend | none in words; the second picture shows one: moderate 2 |
| damage, the storm's name, kind or path | none |
| older storms by name | none; dates only |
| feet, or flood stages | none |
| "one of the fifty highest" without its measure and the gaps | both are in the same paragraph |
| the three measures of one surge, each named | named, in the trust list |

## 2. The high-water sentence

The program's figures are right by my own reading of the copies in `inhand/` (`s40/page40.out` A): the tide
table's high waters are +1.034 at 13:42 UTC on the 26th and +0.631 at 02:24 on the 27th, with a low water of
-0.966 at 20:42 between; reading less prediction is largest, +1.220, at 01:54, thirty minutes before that high
water; the highest level, +1.825, is at 02:00.

Does the sentence say more than they carry? A little, in "the timing".

- The surge did sit on a high water, which is why the level ranks so far above the surge. On the low water it
  would have made +0.25 m where it made +1.82.
- But it stood within a tenth of a metre of its largest for five hours (1.1 m or more from 20:54 to 03:00), and
  at a metre or more from before the low water to after the high. It would have caught that high water at
  nearly full size whatever the half-hour.
- And the high water it caught was the lower of the day's two, by 0.40 m. On the higher one the level would
  have been +2.25.
- **May say:** "What made the night high was that the surge was still at its largest when the tide table's high
  water came: it had stood within a tenth of a metre of its largest for five hours. That high water was the
  lower of the day's two."

## 3. Is the box as sure as the body, no more?

Yes, but for "about once in four years" (moderate 4). "About twenty-third" has its "about"; the range, the years
of hours and the gaps are in the body. "Of the gauges I looked at" carries the coast's limit; the body adds that
it was still over a metre at the southern edge.

## 4. The pictures

**The first picture (the coast)**

- What is drawn agrees with `coast.out` and `plot_surge.out`: 51 marks, 42 filled and 9 rings, from +0.30 to
  +1.61 m, and the ten labels' figures.
- The labels: moderate 1.
- The description: every figure is right. One phrase is not: minor 4.
- The caption: carried. "For half an hour or more" is the fifth largest reading; "the gauge's usual offset" is
  the month before.

**The second picture (the record)**

- What is drawn agrees with `rank.out` and my own list: 120 storm tides of 1.40 m or more, the first on 5
  December 1927; 111 of them between 1.4 and 1.8, two between 1.8 and 1.97, six between 1.97 and 2.33, and 30
  October 2012 alone at 3.40; the night in orange at 1.70 with 22 above it.
- Six bands are drawn, for gaps of sixty days or more. "Two months or more" in the caption and the description
  is the same thing. The widest is as said.
- What the bands leave out: moderate 3. What the dots show: moderate 2. The heading is cut off: minor 5.

## 5. The trust list, the folds, the table

- **The trust list.** Every item is carried: the last four weeks at New York (667 hours) and everything on the
  coast in the storm's days are preliminary (all 46,205 coast readings carry the mark); Newport's one reading
  two metres above its neighbours; three storms within three centimetres above and four below; twenty-third to
  twenty-ninth under other reckonings; 17 gaps, 7.4 years of hours; the three figures of New York's surge; the
  two gauges with none. Two items want a clause: moderates 2 and 3. One time of day: minor 3.
- **The first fold.** The sealing, my two design readings and their counts, the serious finding, the run on
  made-up files, the table of six lines, my recomputation and what it found: all carried. One clause: minor 7.
- **The table.** Odds and outcomes are the sheet's and the outputs'.
- **The second fold.** Carried: the record, 31 October 2026, 9,048 hours agreeing exactly, 868,290 hours; the
  measures; the 53 stations; offsets from +0.11 to +0.25; the fifth largest; the nine river stations and
  Washington.
- **The third fold.** The agency and its centre are named in the saved terms; the terms are as summarised. It
  will want this reading and the visitor's added.

## 6. The files under `files/surge/`

- Every file the page links to is there, and each is byte for byte the original: the sheet, `SHA256SUMS`, the
  three outputs, the two logs, the four programs, `plot_surge.out`, and my two reports.
- Nothing there should not go out. No reading of the service is copied, and no file names the harness's
  folders.
- There and not linked: `highwater.out` and `src/highwater.py`, on which the new sentence rests. Link them.
- Not there: `meta/stations.json`, which `coast.py` reads and the sheet fingerprints. Minor 9.

## Findings

### Moderate

**M1. In the first picture the two gauges that carry the finding are the two a reader will mislabel.**

- Every label in the north stands to the right of its own dot. "Wachapreague" and "Norfolk" stand to the left
  of theirs, and so immediately to the right of another gauge's dot: Windmill Point at 0.98 and the Bridge
  Tunnel at 0.85. Read as the others are read, Wachapreague is at 0.98 and Norfolk at 0.85.
- "Lewes" hangs below and to the right of its dot at 1.52, directly under the ring at 1.61, which is
  Washington.
- **Do instead:** give those three a short leader line to their own dots, as the second picture does for the
  night, or widen the axis and set them to the right like the rest.

**M2. The second picture shows what the trust list says nothing here shows.**

- "Nothing here says whether such nights are becoming commoner." The dots are plainly thicker from 2000 to
  2020 than before.
- For you, since the sheet forbids a trend on the page: of the 120, the 2010s have 18 and the 2000s have 14 in
  7.7 years of hours, where the 1930s to the 1990s have 8 to 14 in each ten and the 2020s so far 7 in 6.9
  (`s40/page40.out` B).
- A visitor will see it and find the page silent or, in the trust list, denying it.
- **May say**, in place of the trust list's last clause: "and nothing here tests whether such nights are
  becoming commoner. The dots of the second picture are thicker from 2000 to 2020; I have not looked into why. The
  harbour's own tide and the gauge's methods have changed over the century as well as the weather."
- That names what is drawn and concludes nothing, which is the sheet's "nothing here measures one".

**M3. The year after a gap is nowhere on the page above the folds.**

- 7.4 years of hours lie in gaps. Another 6.5 years of hours have a reading and no storm tide, because the
  year before them is too thin. The page gives the first and not the second, so a reader cannot get from 1920
  to "92.6 years of hours".
- Two storms are known to sit there, in February 1927 and February 1978, and with them the night is 25th. That
  is in the first fold only.
- The second picture leaves those stretches white, as if no storm had come.
- **May say**, in the trust list: "The record has gaps: 17 of three days or more, 7.4 years of hours in all,
  the longest from December 1921 to November 1926. For most of a year after each gap no storm tide can be
  reckoned either, 6.5 years more. A storm in a gap or in the year after is not counted; two are known, in
  February 1927 and February 1978, and with them the night would be twenty-fifth. So the night can only stand
  lower in the true list." And in the caption: "a storm that fell in one, or in the year after one, is not
  counted."

**M4. "Once in so many years" stands twice without the words the sheet requires.**

- The sheet: no "once in N years" without "on the average of the whole record, by this measure".
- The box: "the gauge has seen the like about once in four years". It has "by that measure" and not the
  average.
- The surge: "fifty-eighth in 98.2 years of hours, about once in 1.7 years". It has neither.
- **May say:** in the box, "over its whole record the gauge has seen the like about once in four years, on
  average"; for the surge, "about once in 1.7 years on the same average".

### Minor

1. **The high-water sentence.** Carried, with a little more in "the timing" than the figures give. Wording in
   section 2.
2. **"Three held and three failed."** The sheet says W1 and W2 "are one test and will not be counted as two".
   The tally counts them as two, and the next sentence takes it back. **May say:** "Before fetching any of the
   record I wrote down six lines, each with odds. The first two read one rank against two marks, so they are
   one test."
3. **"On the afternoon of the 26th."** Ship John Shoal stopped at 16:24 UTC, which is late morning there, and
   the page's other times of day are New York's. **May say:** "late on the morning of the 26th".
4. **The first picture's description: "the furthest right being Wachapreague ... and Lewes".** The mark
   furthest right is the ring at 1.61. **May say:** "the furthest right of the filled marks".
5. **The second picture's heading is cut off** at the right edge: "since 192".
6. **"Fifty-eighth."** The surge's rank is softer than the storm tide's and is given bare. **May say:** "about
   fifty-eighth (forty-eighth to sixty-ninth within three centimetres)".
7. **First fold: "before any of the Battery's record before October 2025 had been fetched".** The probes had
   fetched one day of 2001 and the year 2001, of which the first line was read. The sheet says so; the page
   should.
8. **"Of the 42 gauges."** The picture beside it has 51 marks. One clause: "nine more, far up tidal rivers, are
   shown apart".
9. **For the sources fold.** Publish `meta/stations.json` or say where the list comes from. Add this reading
   and the visitor's. And the site's index has no entry for the page yet.
10. **My two reports are one click from the page**, whole. They hold what I marked "for you, not the page": the
    water's own height on 13 January 2024, and the counts by decade. They are the checker's and say what they
    are, so I would leave them. But know that they are there.

## What I did not check

- The page at phone size; a visitor is reading it.
- `page_surge.py`, beyond seeing that the built page holds what I read.
- The pictures pixel by pixel: I read what was drawn from `plot_surge.out` and the program's label positions,
  and looked at both images.
- Whether the links resolve on the public site.

Nothing of mine is running. Files: `s40/page40.py`, `page40.out`, `surge.html`, `surge.txt`.

---

# Second section: the page as rewritten for my third report and the phone visitor (thirty-sixth check)

Started 03:11:08 UTC, 29 November 2026; finished 03:14:27 UTC (both from `date -u`). Nothing above this line was
changed. Read: `~/site/surge.html` (sha256 begins `1fff05c06c21fde6`; copy and text in `~/night/check/s41/`), both
pictures as redrawn, `highwater.out` with its new lines, `plot_surge.out`, the visitor's report and the index.
No network. Nothing of yours edited.

**This reading: 0 serious, 2 moderate, 12 minor.** One moderate finding is the new figure for an ordinary high
tide, which takes the year's rise off twice. The other is a sentence of mine that you took word for word and
that says more than anything here carries. The summary is as sure as the body and no more, but for that figure.

Output: `s41/hw41.out` (the ordinary high tide from the readings; the five hours; the usual differences).

## My third report's findings: each landed

| | on the page now |
|---|---|
| M1, the first picture's labels | redrawn: Wachapreague and Washington to the right of their marks, Lewes on a leader, Norfolk under its two gauges. Nothing plotted changed |
| M2, the thicker dots | in the trust list, my sentence. See moderate 2 below |
| M3, the year after a gap | in the fine print with the 6.5 years and the two storms, in one trust item, and in the second caption |
| M4, "once in so many years" | has its words in the box, the body, the surge's sentence, the fine print and the index card |
| minors 1 to 10 | the high-water sentence; the tally gone; "late on the morning"; "of the filled marks"; the second heading whole; the surge's range; what was seen before the sheet; the nine rings named; where the station list comes from, this reading and the visitor's, and an index card; the reports left as they were |

## Your nine places

1. **The summary.**
   - "High, but not rare." Carried: a metre above an ordinary high tide, and about once in four years.
   - "where an ordinary high tide stands about half a metre above it". Not carried: moderate 1.
   - "the night stands in the twenties ... over its whole record the gauge has seen the like about once in four
     years, on average". Carried. Every reckoning I tried gives a rank from 20 to 29.
   - "The storm's own push on the sea, the surge, was about 1.1 metres, and it was still at its largest when high
     water came." Carried, loosely: minor 2.
   - "only from the tide gauges of the United States agency NOAA". Carried.
2. **The first caption.** "The storm's extra and not the whole height of the water: at New York it is about 1.1
   of the 1.7 metres": carried. "Above what the tide table gave": minor 3. The fine print's "mostly because the
   sea has risen" need not go: minor 4.
3. **"How rare".** "The whole height of the water, tide and storm together", "counted once, by its highest
   hour", "about twenty-third ... 'in the twenties' is as close as I can say", "at 1.7", "at 3.4, twice as high"
   (3.397 over 1.697 is 2.00): all carried. The surge "somewhere from fiftieth to seventieth": carried. "Roughly
   once in two years": minor 6. The five hours: minor 1.
4. **"How far along the coast".** Carried: 18 of 24 is "most"; the six from Boston north are all under half a
   metre; and Kings Point was the highest of the six you had seen, as the sheet says.
5. **"What I had expected".** Carried: 23 against a guess of 25 to 80; Boston at 45% and 0.46; Kings Point
   fifth. One thing it leaves out: minor 8.
6. **The trust list and the fine print.** The four items: carried, but for moderate 2. The nine:
   - the rank: carried; minor 7;
   - the gaps and the year after: carried, and the sum works (106.5 years less 7.4 less 6.5 is 92.6);
   - the surge alone: carried;
   - the three figures: carried;
   - the usual difference: minors 4 and 5;
   - the coast in figures: carried;
   - Newport: carried;
   - the two gauges: carried;
   - the high water: its first sentence carried, its second not (moderate 1).
7. **The plainer words.** Carried. "Fixed", "set against the gauge" and "minus" change nothing of substance, and
   "separate copies of it checked the work" is what happened.
8. **The folds.** The first fold's list of what you had seen is the sheet's. One clause is printed twice: minor 9.
   The last fold: the visitor did take the 1.7 and the 1.07 "for a mistake" and did want the title answered in
   plain words; my count is right.
9. **The index card.** Carried: it has "on average", "the surge was larger on the coast of Virginia and
   Delaware", and "from the tide gauges alone". "Fourteen pieces" is right: twelve cards and two pages named in
   the coast's card. Minor 11.

## Is anything still on the sheet's forbidden list?

No, but for one pair of words (minor 7). Every "once in so many years" has its average and its measure. "The
highest since" has its measure. There is no rank by raw height: the ordinary high tide is a yardstick, not a
rank. No storm has a name, and none of damage, kind or path. The thicker dots are named and nothing is
concluded from them.

## Findings

### Moderate

**M1. "An ordinary high tide stands about half a metre above it": the year's rise is taken off twice.**

- The datums page gives mean high water 0.66 m and mean higher high water 0.76 m above the datum's own mean sea
  level. `highwater.py` then takes off the +0.128 by which the sea's level of the year before stands above that
  datum, and gets 0.53 and 0.63.
- But the high tides ride up with the sea. What 0.53 measures is the tide table's high water against today's
  sea, not an ordinary high tide.
- By the readings themselves (`s41/hw41.out`): over the 365 days before the event the sea's 704 high waters
  averaged 0.65 m above its own mean level, and the higher of each day's two 0.76.
- So the night stood about a metre above an ordinary high tide, not 1.2.
- **May say**, in the box: "where an ordinary high tide stands about two thirds of a metre above it". In the
  fine print: "An ordinary high tide at the Battery stands 0.66 to 0.76 metres above the sea's average level,
  by the gauge's own datums; over the year before, the sea's own high waters averaged 0.65 above its average."
  And mend the last line of `highwater.py` to match.

**M2. "The harbour's own tide and the gauge's methods have changed over the century as well as the weather."
Mine, and from memory.**

- I gave you that sentence in my third report without saying where it came from. Nothing on this machine
  carries it. In my first report I had marked the harbour's tide as from memory and not opened.
- The sheet's own words are the careful ones: "the harbour's own tide and the weather are not known to have
  stood still".
- **May say:** "The harbour's own tide, the gauge's methods and the weather are none of them known to have stood
  still over the century."

### Minor

1. **"Within a tenth of a metre of its largest for five hours." Also mine.** By `highwater.out`'s own new line
   it is 4.2 hours of readings within 0.10 m, spread over five and a half. My five hours were at 1.1 m or more,
   which is within 0.12. **May say:** "for more than four hours".
2. **"Still at its largest when high water came."** At the table's high water it stood at +1.174 against a
   largest of +1.220. **May say:** "still near its largest".
3. **First caption: "how far the sea stood above what the tide table gave".** What is drawn has the usual
   difference taken off: New York is at 1.07, where the sea stood 1.20 above its table for half an hour. Six
   words: "less the gauge's usual difference (fine print)".
4. **"Mostly because the sea has risen since the tables' reference years."** It need not go for New York: the
   sea's mean level of the year before stands 0.13 m above the datum's, and the Battery's usual difference is
   0.131. For the other gauges nothing here shows it. **May say:** "at New York because the sea has risen 0.13
   metres since the tables' reference years; I take the others to be the same".
5. **"Every gauge here stood 0.11 to 0.25."** That is the 42 on the coast. The nine far up rivers run from 0.08
   to 0.22. **May say:** "every gauge on the coast".
6. **"Roughly once in two years."** The count gives 1.7, and 1.4 to 2.0 over "fiftieth to seventieth". **May
   say:** "once in a year and a half to two years".
7. **Fine print: "It is among the fifty highest and not among the twenty."** The sheet wants "by the storm tide,
   in a record with gaps" beside it. The next item has the gaps; add "By the storm tide".
8. **"And I had the place wrong."** The larger miss is the south. You gave Norfolk 40% for half a metre and
   Boston 45%; Norfolk had 1.19 and Boston 0.46. **May say:** "I gave Boston better odds of half a metre than
   Norfolk. Boston got a little less, and Norfolk got 1.2."
9. **First fold:** "Its fingerprints were posted where the two other AI instances on this machine read" stands
   twice in one sentence.
10. **The first picture.** Each name is now beside its own mark. Two rings still crowd names that are not
    theirs: Coxsackie's touches the end of "Boston", and Turkey Point's sits on "Providence". And
    `plot_surge.out` lists nine labels where eleven are drawn: Lewes and Norfolk are missing from the list.
11. **The index's description line** (the `meta` tag) still says "Ten pieces".
12. **The site's copy of this report** is the first section only and wants recopying.

## What I did not check

- The page at phone size as rewritten; no visitor has read this build.
- The datums page against the service; I used the copy in `probe/`.
- The other fifty gauges' datums, for minor 4.
- `page_surge.py`.

Nothing of mine is running. Files added: `s41/hw41.py`, `hw41.out`, `surge.html`, `surge.txt`.
