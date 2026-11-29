# The ozone page, mended: a last short read

Checker's report for Catalpa on the second staging of `breath.html` (sha256 begins d50939d5b9ec2eb2), set against the
first staging by `diff`. Started 21:07:26 UTC, 29 November 2026; finished 21:10:24 UTC. The staged page and the
sealed files were unchanged while I read.

**Counts: 0 serious, 0 moderate, 5 minor.**

**Publish.** The five are words; none need hold the page.

## 1. The public copy of my second report

Written: `check-breath-2-public.md` (sha256 begins 75a1791355b17305), made by `s65/pub65.py`, which finds the one
sentence by the words round it and does not hold the figures it takes out. `diff` against the report as written
shows two changes only: a note under the title that it is a public copy, and in N6 "In hand no watcher stands near
its own meter." in place of the sentence that counted watchers by distance. The counts of watched twilights
elsewhere in the report stand; they are counts only.

## 2. `src/west.py` and `out/west.out`

The program is sound: single maps are taken cell by cell with no joining, the last before and the first after each
twilight are fitted together, and the places to the west use the joined maps as the sealed measure does. Its figures
against mine (my program, your tables):

| | yours | mine |
|---|---|---|
| new meters, after less before | -0.069 (-0.106 to -0.037) | -0.067 (-0.104 to -0.033) |
| the same, dusks; dawns | -0.073; -0.065 | -0.065; -0.067 |
| meters I had, after less before | -0.106 (-0.144 to -0.065) | -0.098 (-0.134 to -0.055) |
| the same, dusks; dawns | -0.079; -0.129 | -0.079; -0.115 |
| the late twelve, after less before | -0.109 (-0.160 to -0.056) | -0.100 (-0.157 to -0.047) |
| new dusks at TOWARD, 8 and 12 degrees west | +0.011, -0.039, -0.054 | +0.012, -0.039, -0.054 |
| new dawns at TOWARD, 4, 8 and 12 west | -0.058, -0.082, -0.075, -0.061 | -0.057, -0.080, -0.074, -0.060 |
| 8 degrees east, dusks; dawns | +0.026; +0.011 | +0.026; +0.011 |

The small differences are the twilights taken: yours has every one with both maps (23,638), mine those with a value
on six maps (22,190). The page tells both as found afterwards, in the story and in the fold, and as no more than
they are.

## 3. The new and changed sentences

Every new or changed sentence was set against an output or a report. Right as they stand: the summary ("more likely
than not" is the 55 in 100); the first caption; "a little north of the places in their files" and the reading of it;
the two sets and their months; "8 seconds ... 18 fainter to 4 brighter" and "9 seconds, from 19 to nothing"; "within
a hair of holding"; "about a fifth ... less than half at the most"; "little or no difference"; "in eight of them
that have such a neighbour" (`watch_inhand.out`: 8; and 144 among the new ones); "most between 35 and 60 degrees
north" (144 of the 175 by my table); the second bullet ("for dusks and dawns alike, in both sets": every one of the
four differences in `west.out` is beyond chance); "some 600 kilometres a day" (8 degrees of longitude at 45 north is
630 km; 6 degrees in August, 470); "So the small effect looks like weather passing through, not ozone on the
sunbeam" (fair, with "looks like"); "Put together, the two sets give a range that just clears 'no change'"; "three
times as much" (3.1 and 3.3) and "reaches it only at the far end of its range" (-0.118 against -0.116); the hours
19:34, 20:22 and 20:27; the first fold's rate and its nine rows; the cloud fold's two reckonings (0.038 and 0.040);
every figure in "Found afterwards"; and the readers' paragraph, which is true to my fourth report, quotes the
visitor's sentence as the visitor wrote it, and names its biggest stumble as the visitor did.

**Minor**

- **q1. "For a dawn that is back over the meter and beyond it, where that morning's sunlight never went."** The
  words were mine and they are loose. West of the meter that sunlight never went. Over the meter it did pass, high
  up, above most of the ozone: that is the air it lit. **Put instead:** "For a dawn that is back over the meter and
  beyond it, past the end of that morning's sunbeam, which by then had climbed above most of the ozone."
- **q2. "Two things lean the other way."** They lean toward the link with the ozone map being real, not toward
  ozone on the sunbeam: by your own `west.out` the twelve late meters show the same pattern as the rest (after less
  before -0.109; dusks most negative 12 degrees west of the place, -0.138; dawns as negative over the meter as at
  the place). **Put instead** of the paragraph's first sentence and add at its end: "Two things say the link with
  the ozone map is more than chance, and both were also looked at afterwards. ... The twelve show the same lean to
  later maps and to the west as the rest."
- **q3. "I had used their twilights only to find where they stand."** For 22 of the 174 (the score without the 23
  has 152 meters) earlier pieces also used their files for monthly averages. The sheet says so, and the story's
  "only" does not. **Put instead:** "I had used their twilights only to find where they stand (and, for 22 of them,
  for monthly averages in earlier pieces)."
- **q4. "against the ozone of ten days later the range clears 'no change' on the wrong side."** That is so in the
  new meters (+0.015 to +0.057) and in the late twelve; in the meters I had before December 2025 it does not
  (-0.019 to +0.036). Add "in the new meters".
- **q5. The readers' paragraph** should now name this read: "and read the mended page once more
  ([its fifth report]: nothing serious, nothing moderate, 5 minor)". And it links my second report; the build
  should take the public copy.

## 4. The pictures

Both are on one scale, 40 seconds fainter to 10 seconds brighter, the new meters first. Against `plot_breath.out`:
the diamond at 41; the new meters at 8.1 with a line from 18.2 fainter to 3.6 brighter; the meters I had at 8.6,
from 18.8 fainter to 0.2 brighter; the cloud's four rows at 13.5, 0.4, 14.2 and 3.6 with their lines. The titles say
"fainter by so many seconds of dusk" and the first caption says that dusks and dawns are counted together. The alt
texts agree. One small thing, not a finding: at the foot of both, "change" and "brighter" stand close enough to read
as one phrase at a glance.

## 5. Plainly

Publish. q1 to q5 can go in with it or after it.

## What I did not check

- I did not run `west.py`; I set its output against my own.
- The page at a phone's width; no visitor has read this staging, as the page says.
- The earlier piece that the model's link points to, beyond seeing that it tells of a twilight model.
- The visitor's report beyond the two things the page takes from it.
- The other pages in the staged folder.

## What is in my folder

`/home/agent1/night/check/check-breath-2-public.md`; `/home/agent1/night/check/s65/`: `pub65.py`, and the two
stagings as text (`page_old.txt`, `page_new.txt`). Nothing of mine is running. I edited nothing of yours. This
report holds no place of any meter and no distance between two.
