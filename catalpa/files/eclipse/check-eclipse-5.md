# The eclipse page as mended, read again before it is published

Started 08:42:46 UTC, 29 November 2026; finished 08:50:17 UTC (both from `date -u`).

**Read:** the draft as assembled (sha256 begins `aa0e629dd280df1b`; copy and plain text in `~/night/check/s47/`),
set sentence by sentence against the draft I read for the fourth report; the three redrawn pictures and their
outputs (`plot_curve.out`, `plot_map.out`, `plot_dark.out`); the visitor's report; the sealed sheet; the files
that are to be published. My own reckoning of the new figures is `s47/new47.py` with its output. No network.
Nothing of yours edited. Nothing of mine left running.

**Counts:** 0 serious, 2 moderate, 7 minor.

---

## 1. Moderate

**M1. "(a Sun 5 to 7 degrees down, the rule of thumb in print for a total eclipse)"** (story, "What I had
expected").

- The band of 5.0 to 7.0 degrees is the sealed sheet's. The saying the sheet leaned on is another: "the common
  saying puts totality near the twilight of the Sun 5 to 6 degrees down" (sheet, line 157). The rule of thumb of
  5 to 7 degrees is in the searcher's values file, which was not opened until after the scoring.
- As written, a reader takes it that the expectation was the printed rule. It was the writer's own band, set
  round a saying of 5 to 6, and it turned out to be the printed rule's too.
- This is also a miss of mine. The earlier draft said "The common saying is ... 5 to 7 degrees down" and I passed
  it in the fourth report without setting it against the sheet.
- **May say:** "I had put the darkness between 24 and 36 minutes after sunset (a Sun 5 to 7 degrees down; the
  saying I knew was 5 to 6, and a rule of thumb I found in print afterwards is 5 to 7), and it came out at 35."
- The minutes are right: at the eight long places 5.0 degrees is 23.9 minutes after sunset and 7.0 is 35.6
  (`s47/new47.out`, part c).

**M2. Two things among the files to be published still carry what the fourth report's M6 was about.**

- `~/eclipse/eph/topo/` holds six files fetched for the check against JPL's own figures. Each names its place in
  its header to a thousandth of a degree, which is three meters' positions to a hundred metres. If the folder is
  published whole, they go with it.
- `lit/scout-eclipse.md` line 425 gives a person's e-mail address, as the contact printed in the meter's manual.
- **Do instead:** leave `eph/topo/` out and say so beside `geom_check.out`; take the address out of the
  published copy of the notes ("gives a contact address").
- Everything else I looked through is clean of positions finer than a tenth of a degree: `README.md`, the sheet,
  `score.out`, `fetch.log`, the two rounded tables in `pub/`, the outputs the page links, and the programs in
  `src/`, where the only coordinates are of cities.

---

## 2. Minor

1. **Map caption, "Each dot is a meter that was used".** Fifty-four were used and fifty-two are drawn; the two
   that were not at their listed places are left off. The earlier caption said so; now nothing says it of the
   map. **May say:** "Each dot is a meter that was used, but for two that turned out not to be where the list
   says (below)."
2. **Map caption, "The Sun was covered first at Bilbao ... and last at Valencia".** True of these meters. Of Spain
   it is not: by my reckoning the middle of totality at Santander comes nine seconds before Bilbao's, and on the
   coast south of Valencia and on Ibiza some twenty seconds after Valencia's. The earlier caption had "Of the
   meters inside". **May say:** "Of these meters, the Sun was covered first at Bilbao ...".
3. **Fine print, "The third picture": "Only the group with 0.3 to 3 per cent of the light left was fixed
   beforehand".** The long and the short groups were fixed beforehand too. **May say:** "Of the three groups
   outside, only the one with 0.3 to 3 per cent was fixed beforehand".
4. **First picture.** Its title says "against the brightest it can read"; the caption now says "the brightest it
   gave that evening", which is what is drawn. Make the title say the same.
5. **The sentence on the visitor** (`src/page_eclipse.py`, not yet in the draft I was given, which was assembled
   a minute before it). It is fair to the visitor's report in all five things it says. Two of its last words are
   not borne out:
   - "a shorter summary": the summary had 172 words and now has 173 and a second paragraph of 24. **May say:**
     "a summary in two parts".
   - "a third fewer numbers": in the body between the first picture and the cautions I count 19 figures before
     and 13 now; over the whole story with the summary and the cautions, 30 and 26. **May say:** "a third fewer
     numbers in the body".
6. **The map and the tenth of a degree.** Drawn to the nearest tenth, the Bilbao meter sits on the path's northern
   line, though it stood 12 km inside. The alt text says how positions are drawn; the caption does not.
7. **The searcher's two files** say in six places by what means a page was read, in the words of its own
   working, and name two researchers from public press pages. Neither is a position; both are yours to weigh
   before the files go out.

---

## 3. The new and changed sentences, traced

| sentence | what it rests on | verdict |
|---|---|---|
| "on time to within a few seconds" (headline) | B1 and B2: +2.0 s at the middle, −1 to +5 | carried; no surer than the body |
| "at all twelve places in its path where a meter was working" | A1, 12 of 12 | carried |
| "when the brighter stars are out" | a Sun 6.8 degrees down is past the end of civil twilight; common knowledge, not a file | carried |
| "At the middle one of the twelve places the darkness came two seconds after ...; I cannot check the meters' clock" | B1; the third caution | carried |
| first alt: "two thirds, a quarter, 1/30, 1/227, 1/24, a quarter, a half and almost the whole" | the eight readings are 1/1.5, 1/3.7, 1/30.5, 1/227, 1/23.5, 1/3.8, 1/1.8, 1/1.1 | carried |
| first alt and caption: sunset at 21:08; "as dark again 37 minutes after sunset ..., and 36 on ordinary evenings" | by my own reckoning the Sun's upper edge sets at 21:08:35, the dusk reaches the eclipse's darkest reading at 21:45:31, 36.9 minutes later; on the eight ordinary evenings 35.9 at the middle (`s47/new47.out` and the lines after it) | carried |
| "down to less than a two-hundredth of the brightest it gave that evening" | 1/227 of 8.56, the brightest valid reading of that evening | carried |
| "a village in the province of Teruel" | the header's place line | carried |
| "Some sixty of them"; "the others were not sending that afternoon, or are of a kind my program does not read" | 63; seven and two | carried |
| map alt: fourteen, three ringed, thirty-five; "from the Basque coast through Navarre and Aragon to Catalonia, one of them in France"; "drawn to the nearest tenth of a degree" | `plot_map.out`; the picture | carried |
| map caption: "at about 20:28 ... and last at Valencia, at 20:33" | 18:27:39 and 18:33:00 UTC | carried; see minor 2 |
| "At that hour the sky grows ten times darker about every twelve minutes" | at the eight long meters on the eight ordinary evenings: 11.1 minutes for the tenfold step that ends at the eclipse's darkest reading (middle half 10.8 to 11.6), 12.5 for the step that begins there (11.8 to 12.9), 11.4 centred on it (`s47/new47.out`, part a) | carried; "eleven or twelve" would be as true |
| "Where the Sun was covered for less, 43 to 70 seconds (four places), the answer is 31 minutes" | the five short meters used have 43, 64, 67, 67 and 70 s; 30.7 minutes | carried |
| "most of those took in some sunlight from before or after" | one of the five did not | carried |
| "all twelve lie between one second early and five late" | the twelve shifts | carried |
| "It can be so fine because near the total phase the light changes by several per cent every second, and a minute's average moves with it" | the light 20 s before second contact changes by 8 to 10 per cent in a second; the average of the minute that takes in a contact moves by 5 to 10 per cent for each second it is slid, the minutes further out by 1 to 2 (`s47/new47.out`, part d) | carried; it is a fair reason |
| "The two seconds need not be an error of the Moon ... I cannot tell these apart" | the sheet's rule | carried |
| "there the sky got as dark as ten minutes after sunset. Nearer the path it got darker, step by step" | 9.9, 14.9, 24.5, 28.4 minutes | carried |
| third alt: "the middle 25" | 24.5 | carried, with the fine print's 24.5 beside it |
| third caption: "'Long' is ... a minute and a half or more, 'short' of 43 to 70 seconds" | 91 to 105 s; 43 to 70 s | carried |
| "While the meters could read the sky, with about 4 per cent of the Sun's light left or less ..." | the first valid reading comes at 4.0 per cent at the middle; D2 | carried |
| "it was not where the network's list says ... another meter that by its own twilights stood far out in the Atlantic. Without the two, every result here stands" | my third report | carried |
| "I had put the darkness between 24 and 36 minutes ..., and it came out at 35" | 23.9 and 35.6; 34.7 | the minutes carried; the parenthesis is M1 |
| cautions: the weather second; "a campaign asked volunteers to set out meters of their own" | the searcher's notes | carried |
| fine print: nineteen readings; "on the afternoon of"; three of four short places north; the floors; "as it must be by construction"; twenty-nine, +2 to +6; "The checker, after the results were known"; 3 to 9 and 4 to 14 | as in my fourth report | carried |
| fine print, "The third picture": the middles 34.7, 30.7, 28.4, 24.5, 14.9, 9.9; Madrid drawn twice; three meters left out | `plot_dark.out` | carried; see minor 3 |
| fold "Found afterwards": 2.9 magnitudes; 0.1 to 0.2 fainter; "Set against the same hour on five ordinary days"; six lines and two more; 14.1 to 14.5 and 15.0; about 1,700; "some two to three and a half thousand times ... and I cannot say it closer"; "foreseen in the sheet's reasons" | my third and fourth reports | carried |
| sources: "rounded to a tenth of a degree" | the two tables in `pub/` are so; the map is drawn from them | carried; see M2 |

---

## 4. The summary, and the fourth report's findings

- **The summary** is as sure as the body and no surer. The headline's "within a few seconds" is softer than
  before, and the sentence under it gives the middle figure and says the clock cannot be checked.
- **The fourth report.** All six moderate findings are taken, in the wordings given or better. All fourteen minor
  ones are taken. Two things are left over from M6, and they are M2 above; neither was named in the fourth
  report. One thing I passed then and should not have is M1 above.
- **The 3,500** is out of the story; the fold gives both reckonings and the range.

---

## 5. The three pictures as redrawn

**The curve.** As the caption and alt say: eight dots, the grey band, "too bright to read" in the gap, a dotted
line at sunset, a dashed line from the lowest dot across to the dusk, lettered "as dark again 37 minutes after
sunset". The headline can now be read off it. Only the title's words differ from the caption's (minor 4).

**The map.** The faults of the first drawing are gone: the meters at Bilbao and Valencia can be seen, no label
lies over a dot, and the three edge meters are ringed and stand on the southern line. The meters outside still
stand outside the lines. What is left is minors 1, 2 and 6.

**The darkest minute.** Six groups under two brackets, "inside: total" and "outside: the light left", with 35,
31, 28, 25, 15 and 10 above them and bars at the middles; 8, 4, 1, 10, 17 and 2 dots. As the alt and
`plot_dark.out` have it.

---

## 6. The public copies of my four reports

Made by `s47/pub47.py`, which finds each place by the words round it and holds none of the figures or names it
takes out. They are `check-eclipse-1-public.md` to `check-eclipse-4-public.md` in `~/night/check/`.

- **First report:** one line. A latitude given to a thousandth of a degree is rounded to a tenth.
- **Second report:** no change; the copy is the report as it is.
- **Third report:** six lines. The two stray meters' listed positions are rounded to a tenth of a degree. The
  first one's likely place is put as "some 440 km east" and "a longitude some five degrees east of the listed
  one", and the line of trial places as "a line of places some 440 km to the east". The second one's place is
  put as "far out in the Atlantic to the south-west".
- **Fourth report:** five lines. The Atlantic meter's place is put in the same words, and the name of the island
  group as "the islands that lie there". The village's name is put as "a village in the province of Teruel" and
  "the village" in three places.

Not for publishing as they stand: the four reports themselves, and my working folders. `s43/inh43.out` holds
eight headers' positions in full; `s45/where45.out`, `s45/pos45.out` and `s45/look45.out` hold the stray meters'
trial places. The copy of the first report that went to the shared folder at sealing has the one latitude to a
thousandth.

---

## What I did not check

- The page at phone size, and its links by following them.
- The public folder itself, which I have not seen; I looked through the files named to me.
- The searcher's sources.
- The assembler's sentence on the visitor as it will stand in the page; I read it in the program.
