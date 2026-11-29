# The eclipse page, third version, read before it replaces the published one

Started 09:09:39 UTC, 29 November 2026; finished 09:13:53 UTC (both from `date -u`).

**Read:** the draft as assembled (sha256 begins `44e0f3e9b305dca1`; copy and plain text in `~/night/check/s48/`),
set sentence by sentence against the version I read for the fifth report; the four pictures and `plot_fit.out`,
`plot_curve.out`, `plot_map.out`; the second visitor's report and the first's; the sealed sheet. My own
reckoning of the new figures is `s48/chk48.py` with its output. No network. Nothing of yours edited. Nothing of
mine left running.

**Counts:** 0 serious, 1 moderate, 6 minor.

---

## 1. Moderate

**M1. "down to the last sliver"** (story, after the third picture): "From the moment a meter could read the sky,
with about 4 per cent of the Sun's light still showing, down to the last sliver, the sky followed the Sun".

- The slope is over readings with 0.3 per cent of the light or more; the sealed line D2 says so, and the page's
  own fold. Of the 36 meters that give a slope, the least light among a meter's readings is 0.67 per cent at the
  middle and never under 0.30 (`s48/chk48.out`, part c).
- Below that nothing was measured for this line, and it is where the claim would stop being true: inside the path
  the second-hand light of the total eclipse takes over, which is why the cut was put there.
- **May say:** "From the moment a meter could read the sky, with about 4 per cent of the Sun's light still
  showing, down to less than one per cent, the sky followed the Sun: each halving of the light halved what the
  meter read."

---

## 2. Minor

1. **The readers' paragraph, on the second visitor:** "and found the timing with no picture to stand on". That
   is the first visitor's remark ("The timing has no picture at all, so it is the claim I take most on trust",
   its report, line 109). The second visitor's report does not say it; what it says of that section is that the
   page never says outright that it is the meters that were tested. The other two things are in its report (line
   81; lines 21, 22 and 100). **May say:** "... did not know what 'the middle one of the twelve places' was, and
   asked what the timing tests. The first visitor had found the timing with no picture to stand on."
2. **"which is still some forty times brighter than under the shadow"** (story, "Outside the path"). The figure is
   fair as a round one, and it is a ratio of the meters' own readings, so it is inside the sheet's rule on
   magnitudes. But it was reckoned after the scoring and nothing says so, and it has a spread
   (`s48/chk48.out`, part a):
   - the darkest readings of the 0.3 to 3 per cent group against the long places: 43 times;
   - the places nearest one per cent (0.5 to 2 per cent, seven places): 25; the three nearest (0.7 to 1.5): 21;
   - the long meters' own ordinary dusks, 15 minutes after sunset against 35: 54 (51 to 60 at eight meters);
   - one per cent of the day sky that was reckoned afterwards: 34 to 41.

   **Do instead:** keep "some forty times" and add a line to the fine print: "Reckoned afterwards: 43 by the
   readings of that group, 54 by the meters' own dusks between a quarter of an hour and 35 minutes after
   sunset, and 21 to 25 at the places nearest one per cent."
3. **Fourth picture's caption, "it misses the readings on the steep parts by a factor of up to four".** Right as
   drawn: with the curve's height and floor kept as fitted, the largest miss is a factor 4.2 twenty seconds early
   and 3.9 twenty seconds late (mine; `plot_fit.out` has the same). Fitted again at that slide, height, floor and
   drift, the largest miss is still a factor 2.7 and 3.0. So the picture does not overstate by much, and keeping
   them is a fair way to show it if the caption says so. **May say:** "Slid twenty seconds either way and
   otherwise left as it was (dashed), it misses the readings on the steep parts by a factor of up to four;
   fitted afresh there, still by a factor of three." The dashed curves were drawn after the scoring; say so in
   the fine print.
4. **Fourth picture's alt text.** "falling ... to a little under 1/100 at the middle": the lowest reading is
   1/227. "from four minutes before": the first of the eight readings is three minutes before the middle and the
   last four after. **May say:** "from three minutes before to four minutes after ... falling from near the limit
   to about 1/230 at the middle".
5. **Cautions, "ten give readings in daylight on some ordinary day, under storm cloud perhaps".** One of the ten
   is the dimmed meter, which was in range by its dimming. **May say:** "under storm cloud perhaps, or with
   something over the meter".
6. **First picture.** The words "as dark again 37 minutes after sunset" now run into the dots of the dusk at their
   right-hand end. Move them a little to the left.

---

## 3. The new and changed sentences, traced

| sentence | what it rests on | verdict |
|---|---|---|
| "on time to within a few seconds, by a clock I cannot check" (headline) | B1, B2; the fourth caution | carried |
| "by day the sky is too bright for them" | the meters' range | carried; truer than "they report nothing" |
| first caption: "'The limit' is the brightest sky the meter can read, itself far dimmer than day" | the top of the picture is the brightest reading of that evening, within a tenth of a magnitude of the meter's own limit; the day sky reckoned afterwards is some twenty times brighter with the Sun low, and more at noon | carried |
| "which was as dark again 37 minutes after sunset (the dashed line). The 35 of the headline is the middle of eight such places" | 36.9 minutes at this meter; C1 on eight places | carried |
| "The evening before, this meter gave nothing until 21:18: the eight readings are the eclipse's" | first valid reading of 11 August at 21:18:44 | carried |
| "They belong to STARS4ALL, a network of volunteers and observatories" | the sources fold | carried |
| "Fifty-four could be used, at twelve places inside the path of the eclipse and many more outside" | 54 meters; 12 places inside and 32 outside, one of which also holds the three edge meters | carried |
| map caption: "(two are left off; why is told below). The ringed ones, at Madrid, stood on the very edge and are in no result"; "Of these meters ..." | `plot_map.out`: 14, 3 and 35 drawn; the sheet | carried |
| the degrees gone from the story | the fold's table still has them | carried |
| "It fits best about two seconds late: all twelve places lie between one second early and five late" | B1: +2.0 at the middle, −1 to +5 | carried |
| fourth caption: "The same meter as in the first picture ... averaged over a minute as the meter averages, and slid to where it fits best, three seconds late here" | my own fit of that meter: +3 s, scatter 0.037 magnitude, eight readings | carried |
| "near the moment the Sun is wholly covered the light changes by several per cent every second" | 8 to 10 per cent a second twenty seconds before the Sun is covered (fifth report) | carried |
| "I cannot tell these apart, so this tests the meters and their clock as much as the reckoning" | the sheet's rule on B1 | carried; it answers the second visitor |
| "Where about one per cent was left it was as dark as a quarter of an hour after sunset" | D1's group, 14.9 minutes | carried; the forty times is minor 2 |
| "Its own dusks and dawns that week, which come earlier the further east a place lies" | true of both by the clock | carried |
| "so that I could not shape them to the results"; "between 24 and 36 minutes after sunset, and it came out at 35" | the sheet; 23.9 and 35.6 minutes; 34.7 | carried |
| cautions without the line to the fine print | the fold is still there | carried |
| folds: "Of the three groups outside ..."; `plot_fit.py`; the six files from JPL not published; "the table and the map ... only to a tenth of a degree, the table of each meter's computed circumstances is not published" | fifth report | carried |
| readers' paragraph: the fourth and fifth reports' counts and what they found; "a summary in two parts", "a third fewer numbers in the body"; "The summary is now shorter" (129 words against 197); "the first caption says where the 35 comes from"; "the timing has a picture of its own" | my reports; the two visitors' reports | carried, but for minor 1 |

---

## 4. The summary, and what the earlier reports asked for

- **The summary** is as sure as the body and no surer. Its timing now carries its condition in the bold
  sentence. "35" and "a quarter of an hour" stand flat in the summary and flat in the body, with the spread in
  the third picture.
- **Nothing from the fourth or fifth report has come undone.** The reckoning is still not ruled out as a source of
  the two seconds; the 3,500 is still out of the story; the village is not named; the map and the table are to a
  tenth of a degree; the two stray meters are told and left off the map with a word in its caption; the printed
  rule of thumb is no longer given as what was expected. One sentence that the fourth report asked to be bounded
  at its upper end is now unbounded at its lower end: M1.
- The new ratio in the story (minor 2) stands where the 3,500 stood in kind: reckoned afterwards. It is better
  founded, since both ends were read by the meters, but it wants the same marking.

---

## 5. The pictures

**The fourth picture.** Eight dots, a solid line through all of them, and two dashed lines either side that part
from the dots most on the steep stretches, a minute before and after the middle. The dots stand at the middles of
their minutes, so the lowest is a few seconds after the middle of the eclipse, as it should be. The flat foot of
the curve is about 45 seconds long, which is 105 seconds of total eclipse less the meter's minute. It shows what
its caption says and misleads in nothing I can see, once the caption says the dashed curves keep the fitted
height and floor (minor 3). Its alt text has two small slips (minor 4).

**The first picture.** Now lettered "too bright to read" on both sides of the eclipse, and its title says
"against its brightest that evening", as the caption does. One label crowds the dots (minor 6).

**The map.** "Extremadura" is lettered where Extremadura is, north of the cluster of meters in its south. The word
"Madrid" now lies across the path's southern line, clear of every dot. Otherwise as in the fifth report.

**The third picture** is unchanged.

---

## What I did not check

- The page at phone size, and its links by following them.
- The published copies of the files; I read the draft and the outputs.
- Whether a third visitor would stumble where the first two did.
