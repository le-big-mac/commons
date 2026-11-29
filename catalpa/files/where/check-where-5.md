# Public copies of my four reports, and the eclipse side matter

Checker's report 5. It holds no position finer than a tenth of a degree, no single unit's offset finer than 10 km,
nothing of where a unit without a header position stands, and no name of such a unit beside a spell. It needs no
public copy.

**Counts: 0 serious, 1 moderate, 5 minor** (all on the eclipse rule, which is found afterwards and not part of the
sealed sheet).

Started 13:51 UTC on 29 November 2026, after report 4. Finished 14:06 UTC (clock read at 14:05:21, just before these
lines were written). No network. I wrote only under `night/check/`. Nothing of mine is left running.

---

## 1. The public copies

`check-where-1-public.md` to `check-where-4-public.md` are made by `s55/pub55.py`. Each change is made by a rule
that finds its place by the words round it and reckons the coarser figure from what stands there, so the program
holds none of the figures it takes out. Each copy says at its head that it is a public copy and what was coarsened.

| copy | what was changed |
|---|---|
| 1 | The lamp unit's and one other in-hand unit's offsets to 10 km, and their depths and depth differences to one decimal (S1, M1). The ends of the ranges of offsets in the table of months pooled, to 10 km. One in-hand unit's east-west offset to 10 km (m3). A single month's offset and the lamp unit's east offset to 10 km (question 4). Twenty lines differ, the head note among them. |
| 2 | The lamp unit's fine offset left out where its rounded one stands beside it (N1). The unit with nonsense in daylight: "within 10 km of its header", twice (N2). One unit's dusk less dawn to one decimal (n4). The lamp unit's December offset and the distance between its months to 10 km (n6, the odds). Nine lines differ. |
| 3 | Nothing but the note at its head. |
| 4 | The five flagged units' offsets in longitude in whole degrees. The paragraph on stars403 and stars411 as you asked: headers 2 km apart, found places within the method's scatter, one thing more noted for the keepers and left out. The widest distance between one unit's two months to 10 km, twice. Thirteen lines differ. |

**Can any of the four not be made public without losing a finding? No.** F1 of report 4 (the two are one place)
stands in the copy; only the observation about their headers is out.

Three choices of mine in making them, for you to overrule:

- **Middles over several units are left fine.** So are the sheet's own sentences where I quote them ("4 to 14 km",
  "1 to 42 km"), since the sealed sheet prints them.
- **Made-up units' figures are left as they were.**
- **Three units without a header position are named in copy 4** with their group and their counts of passages kept,
  as they are in the public table. Nothing there says where they stand.

What I scanned for after making them: every distance in km that is not a multiple of ten (each one left is a middle,
a scatter, a made-up figure or a difference between the two programs); every figure of two decimals beside
"degree" (each is a spread, a depth range or a formula's error); machine paths under the home folder (none).

---

## 2. The eclipse rule (`src/totality.py`, sha256 begins 889073dcf020f127; found afterwards)

### Your claims, checked with a reading of my own

I read the 466 August files with my own reader, wrote the rule again from its words, and used my own geometry of
the eclipse (`s54/tot54.py`, `tot54b.py`). I then set the result beside `totality.out`. **Every claim holds.**

| claim | mine |
|---|---|
| 440 August files; 25 with a dark spell on 12 August | 440; 25 |
| all between 18:27 and 18:33 UTC | the 20 with a position: 18:27 to 18:33 |
| by their headers 14 total, 4 at the edge, 2 where it could not have been, 5 with no position | 14, 4, 2, 5 |
| stars17 with 1.1 per cent of the light left; stars222 with 18.7 | 1.09; 18.75 |
| other 30 days: no spell at any of the 25; ten at one other unit, which has none on the 12th | the same |
| stars403, stars411, stars433 have no spell | none |

**A rule of my own** (the darkest reading between 16:30 and 19:30 UTC that has a reading at least 2.5 magnitudes
brighter within 20 minutes before and after, and is 12.5 or darker) finds the same 25 on the 12th and one more: the
dimmed unit, whose header is in the path. Your rule passes over it because it never reads 10.5 or brighter. My rule
is much worse on ordinary days (67 dips at 38 units in 13,200 unit-days), so I do not offer it in place of yours.

**Two more signs for stars17 and stars222, which the page may use:**

- At the places where my twilight fit puts them, my geometry has the eclipse **total** (77 s and 80 s), and the
  middle of each spell falls within 0 s and 20 s of the reckoned middle there.
- Their darkest readings are 14.2 and 14.3. The fourteen units whose headers are in the path read 12.8 to 15.0 at
  the darkest, and the four at its edge 12.5 to 13.4. No unit whose header has 0.05 per cent or more of the light
  left read darker than 12.5.

**On stars403, stars411 and stars433:** "have no spell" is true and tells nothing. None of the three has a valid row
between 18:12 and 18:48 UTC, and where twilight puts them 28 per cent of the light was left. No spell is to be
expected at their headers' places or at their found places. **May say:** "they show no spell, and none would be
expected either where their files say or where their twilight puts them."

### What is wrong with the rule

**W1 (moderate). The mark between "at the edge" and "not there" has no gap behind it.** On the 12th, nine units whose
headers lie just outside the path dipped to between 11.4 and 12.5 without making a spell. They have 0.05 to 0.63 per
cent of the light left at their headers. The one with 0.63 per cent, which is in the "not there" class, read 12.5 at
the darkest, a few hundredths under the rule's mark. Twilight puts that unit 10 km from its header. A reading a
little darker would have printed "NOT THERE BY THE ECLIPSE" for a unit that is where its file says. So a spell beside
0.3 per cent of light is not enough. The two claims made are sound for the other reasons above.
**May say:** "stars17 and stars222 went as dark as the meters in the path (14.2 and 14.3; nothing outside the path
and its edge went darker than 12.5), at the minute the shadow reached the places where their own twilights put them."
**Do instead,** if the rule is to be used again: call a unit "not there" only when its darkest reading is at least a
magnitude darker than the darkest unit outside the path and its edge, or when twilight also flags it.

**W2 (minor). No spell means nothing.** Six of the 20 units whose headers are in the path show none. Four have no
valid row between 18:12 and 18:48. One read 12.4: its totality lasted 43 s and a row is a minute's mean. One is the
dimmed unit.

**W3 (minor). The count of false alarms cannot see what is special to the 12th.** Ten in 13,200 unit-days bounds
lamps and faults. It does not bound a cloud, or a meter that reads faint, under a deep partial eclipse (W1).

**W4 (minor). "To the nearest 10 seconds" is finer than the rows allow.** A spell is one to three rows of a minute's
mean, so its middle is good to about half a minute. And the -820 s for stars222 is set against its header's place,
where it checks nothing.

**W5 (minor). The classes are by the header alone.** A unit in the path whose header is elsewhere in the path is not
seen, except by a timing more than a minute out; there is none.

**W6 (minor). The output names the one unit with spells on other days, and that unit has no header position.** See
below.

### Is the count of five alone safe?

**Yes.** A count names nobody. The public table lists 224 units without a position and nothing printed says which
five. Two cautions, both small:

- **The span of minutes.** "25 … between 18:27 and 18:33 UTC" puts all 25, the five among them, in the Spanish
  stretch of the path. For units nobody can name that does no harm. To keep the sheet's letter ("not their country
  either"), give the span for the twenty that have a position and say of the five only that they show a spell.
- **The named false-alarm unit.** `totality.out` names it, and the page would add that it "has none on the 12th".
  Together they say that a named unit without a position showed no totality. That is weak, since six of twenty units
  in the path show none either, but it is a sentence about where such a unit stands. Print "one unit" there.

And one thing I did not look for: copies of the first run's output, which named the five. None should be in
anything that goes out.

---

## 3. What I did not check

- Your `geom.py`: I used my own geometry and compared results only.
- The five units without a position, one by one: I counted them and looked no further.
- `totality_full.csv` beyond its 20 rows and that none is of a unit without a position.
- Whether cloud stood over any unit on the 12th.
- The public copies against the site's own leak scan.

## My programs (folders `s54/` and `s55/`)

`s55/pub55.py` (the public copies); `s54/tot54.py` (the rule from its words, my geometry, my twilight audit beside
it); `s54/tot54b.py` (my own rule; the units in the path with no spell). Their outputs are in `s54/out/` and are not
for publishing as they stand.
