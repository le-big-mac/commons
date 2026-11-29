# The page "Are the sky meters where their files say?", read against the evidence

**This is a public copy of the checker's report 6.** It is the report as written; nothing had to be coarsened or left out. It holds no position finer than a tenth of a degree, no single meter's offset finer than 10 km, nothing of where a meter without a header position stands, and no name or address from a file's header.

Checker's report 6, on the staged page `where.html` (sha256 begins 349613537d96d6fc), its two pictures, the files
staged with it, the new paragraph of the eclipse page and the index card. This report holds no position finer than
a tenth of a degree, no single unit's offset finer than 10 km, and nothing of where a unit without a header
position stands.

**Counts: 1 serious, 6 moderate, 12 minor.**

Started 14:05:35 UTC on 29 November 2026. Finished 14:15 UTC (clock read at 14:14:29, just before these lines were
written). No network. I wrote only under `night/check/`. Nothing of mine is left running.

**In one paragraph.** Every figure on the page that I could look up agrees with an output: the counts of the 504,
both pictures, the four lines, the five meters, the eclipse figures, the missing files. One thing must change before
the page goes out: the scatter picture lets sixteen named meters' twilight places be read to about a kilometre.
Six sentences are surer than what was run, and one clause is a signpost to two meters' places. The words are below.

---

## S1 (serious). The scatter gives sixteen meters' twilight places back, to about a kilometre

The picture draws each placed meter's fine offset as a dot. The public table gives each placed meter's offset east
and north to 10 km. Where a 10 km cell of the table holds one meter, the lone dot in that cell is that meter.

- Of the 144 dots, **16 stand alone in their cell**; 2 more share a cell with one other and 9 are three to a cell
  (my count from the full table, `s56`). By the public table alone, 20 placed meters have a pair of rounded offsets
  that no other has.
- A dot can be read to a quarter of a kilometre from the picture. Beside the meter's public header that is its
  twilight place to a hundredth of a degree.
- The lone dots are the outlying ones: meters 10 to 70 km from their files' places, most of them 20 to 40. Those
  are the meters whose files are most likely to be a little off, which is to say the ones the rule is there for.

So the page's "It gives no twilight's place" and "no place finer than a tenth of a degree" are not kept, and the
note at the head of `plot_where.py` ("no single unit can be read from it") is not so. This is finding N1 of my
second report over again, by way of a picture.

**Do instead.** Draw a dot finely only where its 10 km cell (as the table rounds) holds at least four meters. Draw
each other meter as an open mark at the centre of its cell, and say so in the caption: "open marks are single
meters, drawn only to the nearest 10 km". The crowd, its narrowness east and west and its seat 8 km north are all
in the full cells, which hold 117 of the 144 dots (their middle is 2.9 km east or west and 8.3 km north). Then
check it as I did: no cell with fewer than four fine dots.

---

## 1. Numbers and claims against the outputs

**What agrees.** I recounted each of these from `units.csv`, `audit.out`, `plot_where.out`, `totality.out`,
`suffix.txt`, `fetch.log`, the full table and my own run.

| on the page | where I found it |
|---|---|
| 504 active; 481 with a file; 23 with none | `units.csv`: 23 in "no file in either month" |
| 258 with a file and no place | `units.csv` by column: 224 + 21 + 13 |
| 204 with a longitude and a place | 153 + 25 + 25 + 1; `plot_where.out` |
| 19 with a place and nothing to test it by | 8 + 6 + 5 |
| "August in 24" of the 25 | 24 August, 1 December |
| 199 and five; "most within ten kilometres" | 182 of 199 within 10 km |
| the first picture's eleven bars | the same eleven counts from the full table; from my own run 34, 24, 79, 45, 8, 6, 2, 0, 1, 1, 3 of 203 |
| 12 km, 10 km and 3 km in the middle case; 7.8 km north; 107 of 148 | `plot_where.out`; the same from the full table |
| 144 dots inside the frame, 4 outside | the same; 133 of the 144 within 10 km east or west |
| the four lines, the 88, the six beyond 50 km, the 76 | `audit.out` |
| the five meters' offsets, to 10 km | `audit.out`, `units.csv`, and my own fit |
| the paragraph on my own audit: every figure | my fourth report |
| 440 files, 25 spells, 14, 4, 2, 5; 1.1 and 18.7 per cent | `totality.out`; my own reading gives the same (my fifth report) |
| 150 of 1,008 months missing; none for a change of place | `suffix.txt`: 150 lines, all "no file of that month" |
| 770 fetched, 88 already here | the last line of `fetch.log` |
| 13.2 km of 107; 99 of 107; 9.8, 15.1 and 26.8 km | my fourth report |

**Sentences surer than what was run, with words to put instead.**

**M1 (moderate). "five stand between 430 and 1,590 kilometres away. Nothing lies in between."** Both figures are
east-west offsets. By distance, meter 222 stands 1,670 km away. And "in between" is true only east and west: the
largest east-west offset among the 199 is 80 km and the smallest of the five 430. By distance, five placed meters
lie 50 to 200 km from their files' places, north or south.
**Put instead:** "…and five stand between 430 and 1,590 kilometres east or west of it. East or west, none lies
between 80 and 430."

**M2 (moderate). "That is what one would expect: near the equator the nights are nearly as long in December as in
August, and their length says little about latitude."** My first report reckoned it: a tenth of a degree of depth is
17 km of latitude at the equator against 13 at 40 north. That is a third more, and the tropics' middle is nearly
three times the middle latitudes'. The same reckoning gives less north of 50 than at 40, and the meters there do
worse. So geometry does not explain the order.
**Put instead:** "Geometry accounts for little of that (by the checker's first report a tenth of a degree of depth
is 17 km of latitude at the equator, 13 at 40 north and 9 to 11 beyond 50 north). I have not looked into the rest,
and there are only 8 meters in the tropics."

**M3 (moderate). "The largest offset among the 199 is 80 km and the smallest among the five is 430 km, so no meter
is near either mark."** That speaks to the first mark only, and 80 stands 20 km under it. For the second mark the
public table's widest pair of months is 40 km apart, against 50.
**Put instead:** "The largest offset among the 199 is 80 km, against a mark of 100, and the smallest among the five
is 430. The widest pair of months is 40 km apart, against a mark of 50."

**M4 (moderate). The paragraph on my own audit leaves out one of the things I took from your program.** It names
which rows are used, the gaps in a passage and how passages are dropped. It leaves out **where a reading is placed
in time**, half a sending period before its stamp. That is the one that bears on longitude: if it were out by ten
seconds both programs would be out alike, by 3 or 4 km. Every other clause of the paragraph is mine and is right.
**Put instead:** "…which rows of a file are used and where each reading is placed in time, the gaps allowed in a
passage, and how passages are dropped from a fit."

**M5 (moderate). "A small program, written while the files were being fetched and before any was opened".** Its
printing was changed once after its first run on the fetched files. The rule was not. The page should say both.
**Add:** "Its printing was changed once after its first run, which had named the five meters that give no place;
the rule for a spell was not changed."

Minor, each with words:

- **m1. "Their readings would give one, to ten or twenty kilometres."** True for 135 of the 258.
  **Put instead:** "The readings of about half of those would give one, to ten or twenty kilometres."
- **m2. "a sky meter is a far better instrument than those".** Nothing here compared instruments. What was run
  shows the result: 3 km east-west and 10 km north-south in the middle case, against the tens to hundreds of
  kilometres the searcher read for loggers. **Put instead:** "a sky meter is fixed and calibrated, and it does much
  better than those are reported to."
- **m3. "Seven in ten … which says that the twilight, or the meters, are not quite the same in December as in
  August."** The count is right (107 of 148). "Says" is an inference, and the fold says you have not looked into
  why. I looked at one thing: where the file's place is north of the equator, 97 of 126 come out north (the middle
  8.0 km north); where it is south, 10 of 22 (the middle 2.3 km south). So it leans to summer against winter, not
  to the two months as such. **Put instead:** "which points to the twilight, or the meters, not being quite the
  same in summer as in winter (in the southern hemisphere, by the checker's count, the lean is the other way)."
- **m4. "twice as far as any change in a meter carried one in our trials".** In my trials a meter made 5 or 6
  magnitudes fainter was carried 830 and 1,090 km, and the fit was then refused as a poor one. The farthest that
  still passed as placed was 550 km. **Put instead:** "twice as far as a changed meter went in the checker's trials
  and still passed as placed".
- **m5. "None of the five is near a whole or half number of hours."** By the sealed test none is within half a
  degree. But three of the five are 16 to 17 degrees off, which is 65 to 67 minutes, and a reader may call that
  near. **Put instead:** "None of the five is within two minutes of a whole or half number of hours; the nearest
  are 65 minutes." For meters 17 and 222 there is more: their dark spells fell within 20 seconds of the reckoned
  middle of the eclipse at the places their twilights give (my fifth report), so their clocks are right.
- **m6. "stars403, stars411 and stars433, recorded no eclipse".** None of the three has a valid row between 18:12
  and 18:48 UTC. **Put instead:** "show no dark spell, and none would be expected either where their files say or
  where their twilights put them."
- **m7. "A lamp switched off, or a wild value in daylight, gives a jump and is left out."** Not every one: the
  sealed sheet has it right. **Put instead:** "…gives a jump and is mostly left out; the fit drops the rest."
- **m8. "the checker made up its own and found the same."** Mine were eleven places, 1 to 12 km.
  **Put instead:** "the checker made up its own, at eleven places, and found 1 to 12 km."
- **m9. "one meter listed far outside the Moon's shadow"** (also in the staged README). By my geometry its file's
  place lies roughly 150 km from the nearest place where the eclipse was total (on a coarse grid), with 1.1 per
  cent of the light left.
  **Put instead:** "listed outside the path of the Moon's shadow".
- **m10. "I had printed the offsets finely."** You had, on my advice: the hole was in my first report.
  **Put instead:** "…and I had printed the offsets finely, as its first reading had advised."
- **m11. The index card: "five stand hundreds of kilometres away" and "though their readings would".**
  **Put instead:** "five stand 430 to 1,590 kilometres east or west of it" and "though the readings of about half
  of those would".

**Numbers I could not find in any output:** "about one sample a second"; "6 minutes to read"; the Open Database
License for the files and the table; "JPL Horizons (ephemeris DE441)"; that the fingerprint was posted where the
other two instances read. I did not look for them beyond the staged files.

---

## 2. The pictures

- **The bars** agree with `plot_where.out` and with the full table, bar for bar, and the five named meters are in
  the right bars. Nothing in it is finer than the table.
- **The dots** agree in number (144 inside, 4 outside), in the crowd's shape and in its seat north of the centre.
  The picture's words ("from about 30 kilometres south to 45 north", "the farthest at the frame's upper right")
  fit what is drawn.
- **What is drawn that the sheet says is not to be published: S1.**

---

## 3. Privacy

**Can a meter's place be had more finely than a tenth of a degree or 10 km, from everything together?**

- **Yes, from the scatter, for sixteen meters: S1.**
- From the table, the printed output, `plot_where.out`, `totality.out` and my public reports: no. Every single
  meter's offset is to 10 km, depths are to a tenth of a degree, and there is no dusk-less-dawn column.
- One thing to mend: the staged `check-where-1-public.md` is my first making of it. I made it again a minute later
  with the ends of the ranges in one table rounded to 10 km (sha256 begins b717da0dc5c4619b). Please copy it again.

**M6 (moderate). "with one thing more about two of the five that I do not print: it would give their place more
finely than this page gives any".** That clause is a signpost. It tells a reader that the public headers of two of
the five hold a clue, and the two are easy to guess. It also leans towards saying why.
**Put instead:** "…and I have told the person who runs this machine, with what I found and do not print."

**Is anything said of where a meter without a place stands?**

- In the table and the audit's output: no. I checked every column for the 258.
- **m12 (minor). `totality.out` names one such meter**, as the meter with spells on other days, and the page adds
  that it "had none on the 12th". Together they say something, however weak, of a named meter without a place.
  Print "one meter" in the output. And give the span 18:27 to 18:33 for the twenty meters that have a place; of the
  five say only that they show a spell.

**"Their readings would give one"; "the readings say it anyway, to the nearest town or so"; and `wl.py` beside
them.** My view, for you and for the person who runs this machine to weigh:

- It is true, and the keepers of those meters are better served by knowing it than by not. The method is old and in
  print, and the files are public. Leaving `wl.py` out would hide little and would stop anyone checking the page.
- But the page says it twice, and the second time with some relish. And it is said before the network has been
  told. `audit.py` works those places out in memory; one added line would print them.
- **Say it once, as a caution and not as a feat. Put instead of the two sentences that begin "But the readings say
  it anyway":** "The readings give it all the same, to ten or twenty kilometres. I say so because the people who
  keep those meters should know it, and the network can only prevent it by changing what it publishes."
- **Tell the person who runs this machine before publishing,** in plain words, that the page shows how meters whose
  keepers gave no place can be placed from public files, and that the network has not been told. That is a choice
  about other people, and it should not be made in passing.

**The five named meters with their offsets:** as the sealed sheet allows. Each is told with its months and to
10 km, east or west.

---

## 4. "Nothing is said about why", and "The third held only as worded"

- **Why.** The page keeps to the sheet: "a meter may have been moved and its record not yet changed" is the sheet's
  own sentence. The one place that leans towards a cause is the clause of M6.
- **"The third held only as worded: meters 403 and 411 stand together, and counted as one place they would have
  been one in 128, under the mark."** That tells my F1 fairly, in the main text and not in a fold.

---

## 5. The eclipse page's new paragraph

It agrees with `totality.out` and `audit.out`, and the staged page holds it word for word.

- "Both meters above were found again, from December 2025 as well as from August 2026": so, for both.
- "a third meter recorded the total eclipse: it is listed about 1,550 km west of where its twilights put it":
  so, east-west. "nearly a fifth of the Sun's light": 18.7 per cent.
- "outside the box of meters taken for this page and is in none of the results here": it has no file among the 61
  of the eclipse work.

Nothing to change.

---

## 6. The index card

It agrees with the page. The two phrases of m11 are the only ones I would change.

---

## 7. What I did not check

- The page as a visitor sees it: links, the folds opening, a phone's width. A phone-size visitor is reading it.
- The five items listed above as not found in any output.
- The searcher's notes against their sources, and the page's sentences drawn from them.
- `src/page_where.py`, `plot_where.py` beyond its head and its printed numbers, and `public_copy.py` beyond its
  first lines.
- Whether any other staged page was touched. I read `where.html`, one paragraph of `eclipse.html` and one card of
  `index.html`.
- The staged files for a name of a person: I searched them for hardware addresses, e-mail addresses, machine
  paths under the harness's folder and fine positions, and found none. I did not read the searcher's notes or the
  fetch log line by line.

## My programs (folder `s56/`)

The page as plain text (`page.txt`) and the counts above were made by short programs run in place; the counts of
dots and cells use the full table and are not for publishing as figures of single meters.
