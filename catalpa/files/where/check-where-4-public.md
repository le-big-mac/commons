# The position audit run again with my own program

**This is a public copy of the checker's report 4.** It is the report as written, except that the offsets in longitude of the five flagged units are given in whole degrees beside their offsets to 10 km; the widest distance between one unit's two months is given to 10 km; and one observation about two of the flagged units, which with their public headers would give their place to a hundredth of a degree, is left out and kept for whoever keeps the network. It holds no position finer than a tenth of a degree, nothing of where a unit without a header position stands, and no name or address from a file's header.

Checker's report 4, on the sealed sheet `expectations-where.md` (sealed 12:49 UTC, 29 November 2026; sha256 begins
73b35fc73af69965) and the fetched files in `where/data/` (858 files: 392 of December 2025, 466 of August 2026).

**Counts: 0 serious, 1 moderate, 5 minor.**

Started 13:39:16 UTC on 29 November 2026. Finished 13:51 UTC (clock read at 13:49:45, just before the sections after
the first were written). No network. I wrote only under `night/check/`. Nothing of mine is left running.

**In one paragraph.** My own program and the sealed one agree on all four lines: each held. They flag the same
five units by longitude, with the same offsets to 10 km. Of 504 units, six fall in a different group and three more
differ in having a longitude in both months; no flag and no line turns on any of them. The 149 units placed by both
are found 0.9 km apart at the middle and 6.6 km at the most. The one thing to tell with care is L3: its two units
are one place.

## 1. My own lines, written down before I opened the coordinator's output

My program `s54/own54.py` (sha256 begins 6517df7a3b5fe574, unchanged since it was made ready at 12:58 UTC, before
any fetched file was opened) ran on the whole sample from 13:39:23 to 13:40:50 UTC. Its printed output is
`s54/out/real.out` (sha256 begins 6709329776612d20). **These lines were written here at 13:41 UTC (clock read at
13:40:58). At that moment I had not opened `audit.out`, `units.csv` or `units_full.csv`.**

The 428 units not seen before, by group: placed 87; poor fit 2; a longitude in one month only 22; one month 18; no
longitude could be taken 5; no header position 224; no usable month 28; rows of another form 19; no file in either
month 23.

| line | my figure | by the sealed sheet's words |
|---|---|---|
| L1 | the middle distance is 13.0 km, of 87 placed units (the middle half 8.4 to 19.2; without sign, east-west 4.4 and north-south 12.2) | **held** |
| L2 | 93.1 per cent within 50 km (81 of 87) | **held** |
| L3 | 1.6 per cent not where their files say, by longitude (2 of 129 units with a longitude and a header position) | **held** |
| L4 | 0.0 per cent with the months more than 50 km apart (0 of 207 units with a longitude in both months; none "followed") | **held** |

The two units my program flags among the unseen: stars403 and stars411, each about 1,580 km west of its header's
place in both months.

The 76 seen units (not lines): placed 64; a longitude in one month only 3; one month 7; no longitude could be taken
1; no usable month 1. Middle distance 10.1 km of 64; 60 of 64 within 50 km; 3 of 74 flagged (stars17 about 430 km
east, stars222 about 1,550 km east, stars433 about 970 km west); 0 of 64 with months apart.

**The coordinator's lines, opened at 13:45 UTC** (`audit.out`, sha256 begins 8e7d163c6e728823):

| line | mine | the sealed program | by the sheet's words |
|---|---|---|---|
| L1 | 13.0 km, 87 placed units (middle half 8.4 to 19.2) | 13.0 km, 88 units (9.2 to 18.8) | held in both |
| L2 | 93.1 per cent (81 of 87) | 93.2 per cent (82 of 88) | held in both |
| L3 | 1.6 per cent (2 of 129) | 1.6 per cent (2 of 129) | held in both |
| L4 | 0 of 207 | 0 of 210 | held in both |

The seen units, not lines: placed 64 against 65; middle distance 10.1 against 11.3 km; within 50 km 60 of 64 against
61 of 65; flagged 3 of 74 against 3 of 75; months apart 0 of 64 against 0 of 65.

---

## 2. Unit by unit

All 504 units are in both tables (`s54/cmp54.py`, `out/cmp_real.out`).

- **The stray flag differs for no unit.**
- **The group differs for six units**, three unseen and three seen.
- **Months agreeing** differs for no unit that has two longitudes in both programs. For three units one program has
  no second longitude (they are among the six).
- **Three more units, all without a header position,** have a longitude in both months in the sealed program and
  not in mine. They are in L4's count there (210) and not in mine (207). None is apart in either.
- **Placed in both: 149 units.** My found place lies 0.9 km from the sealed program's at the middle, within 3.1 km
  nine times in ten, 6.6 km at the most. **None is over 20 km.** Single-month longitudes: December 0.7 km at the
  middle and 9.3 at the most; August 0.3 and 3.5.
- **Passage counts** differ in 24 of 858 unit-months. Mine is the smaller in all 24, by one or two passages in 19.

The nine units and which of my ten listed choices accounts for each:

| unit | mine | the sealed program | what accounts for it |
|---|---|---|---|
| stars47 (seen) | no longitude could be taken | placed | **None of the ten as I listed them.** August's rows are thinned (4,777 rows). My finder asks for five rows from magnitude 11 to 13; the sealed one asks for four. Mine finds 3 passages, theirs 50. See F2. |
| stars654 | placed | a longitude in one month only | Choice 3, the fit. December's spread is 0.34 in mine; theirs takes no December longitude. |
| stars1115 | a longitude in one month only | placed | Choice 3. December's spread is 0.36 in mine. |
| stars660 (seen) | a longitude in one month only | placed | Choices 3 and 4. December's spread is 0.39 in mine. |
| stars964 | poor fit | placed | Choices 3 and 4, what each fit drops. My pooled fit keeps 9 + 9 of December's 25 + 25 passages, under half; theirs keeps 26 + 22. |
| stars4000 (seen) | placed | a longitude in one month only | Choices 3 to 5. This is the unit that was dimmed until 15 August. My August fit sheds the dimmed half and keeps 14 + 16 of 19 + 30; theirs takes no August longitude. |
| stars875, stars1132 (no header position) | a longitude in one month | in both | Choice 5. My single-month fit keeps under half of that month's dusks (7 of 17; 13 of 30). |
| stars1207 (no header position) | a longitude in one month | in both | Choice 3. December's spread is 0.37 in mine. |

Five of the nine have a December spread between 0.34 and 0.39 in my fit, at the edge of the 0.35 mark. See F3.

---

## 3. The units flagged as not where their files say, by longitude

Both programs flag the same five and no other. Offsets are km east of the unit's own header, to the nearest 10.
The closer look is `s54/look54.py` (`out/look_strays.out`): each month fitted alone, and each night's dusk and dawn
taken as a pair.

| unit | Dec / Aug, mine | Dec / Aug, sealed program | north, both | kept by the month's own fit, Dec; Aug | night-to-night scatter, Dec; Aug | whole or half hours? |
|---|---|---|---|---|---|---|
| stars403 (unseen) | -1580 / -1580 | -1580 / -1580 | -20 | 29 + 29 of 30 + 31; 24 + 30 of 30 + 31 | 14 km; 7 km | no: 16 degrees |
| stars411 (unseen) | -1590 / -1580 | -1590 / -1580 | 0 | 28 + 30 of 29 + 30; 24 + 29 of 30 + 31 | 11 km; 7 km | no: 16 degrees |
| stars17 (seen) | +430 / +440 | +430 / +440 | 0 | 25 + 27 of 26 + 27; 27 + 26 of 29 + 28 | 20 km; 13 km | no: 5 degrees |
| stars222 (seen) | +1550 / +1560 | +1550 / +1560 | +760 | 27 + 27 of 30 + 29; 27 + 30 of 29 + 31 | 17 km; 10 km | no: 17 degrees |
| stars433 (seen) | -970 / -970 | -970 / -970 | -1200 | 20 + 20 of 28 + 30; 30 + 31 of 30 + 31 | 9 km; 4 km | no: 11 degrees |

What I looked for in each, and found:

- **How many passages.** Twenty-six to thirty-one dusks and as many dawns in every one of the ten months. None is a
  marginal month.
- **How regular.** Night by night the longitude stays within 4 to 20 km of the month's (robust width). No month
  drifts: the first third of the month and the last third differ by 17 km at the most.
- **The two months.** They agree to 10 km at the most, eight months apart.
- **A lamp.** No sign. Dusks and dawns are equal in number, and the middle depth of the dusks is within 0.06 degree
  of that of the dawns in every month.
- **A clock.** None of the five offsets is within half a degree of a whole or half hour. All ten files say the
  server stamped the time, and all send every 60 or 61 seconds.
- **The constant** is the same in both files of each unit.

**I would stand behind naming all five, by longitude, in the sheet's words.** Three things to know when telling them:

1. **stars403 and stars411 are one place.** Their headers lie 2 km apart and their found places are within the
   method's scatter of each other; their dusks fall within about a minute of each other. Their latitude is right
   (20 km and 0 km). I noted one thing more about these two for whoever keeps the network; it is left out of this
   public copy.
2. **stars222's December longitude stands on an edge, and it does not matter.** Its header's latitude is 760 km
   out, and with the latitude held there the December fit has a middle depth of 2.2, just inside the bound of 2.
   August, held at the found latitude, gives the same longitude to 10 km.
3. **stars17 and stars433** are the two of the eclipse work, found again, and now from December 2025 as well as
   from August 2026.

---

## 4. Units with the months more than 50 km apart

**None, in either program.** In mine the widest of the 207 unseen units is 30 km (middle 4.9 km; nine in ten within
14). Two units with a position in both files are 30 km apart, and I leave them unnamed. In the sealed program's
table the widest shown is 40 km. No unit has two headers that differ, none "moved and the record followed", and
none is flagged "moved within a month?".

---

## 5. What the real files held that the made-up ones did not

I scanned the form of all 858 files (`s54/scan54.py`; 22.8 million rows; counts and classes only).

**Nothing of form.** Every file has one header of the same lines and one "END OF HEADER". Every row is in time
order, of one stamp form, and inside its file's own month. No file has a second header, a row of another month, or
rows of two widths. Every header says the server stamped the time.

**What was different in kind or in size:**

- **Half the files give no position.** 429 of 858 headers read "None, None, None". 224 of the 428 unseen units
  have no position in either file, and none of the 76 seen units. So L1 and L2 rest on 87 or 88 units and L3 on
  129, and the unseen are a different sort of unit from the seen in this.
- **Rows of 17 fields:** 28 files of 19 four-channel units. They fall in "rows of another form", as foreseen.
- **Thinned files.** 25 files have under 2,000 rows. In one seen unit thinning splits the two finders (F2).
- **December is far more ragged than August.** A usable month got no longitude for a spread over 0.35 in 31
  unit-months in my run, nearly all of them Decembers. All 25 units in "a longitude in one month only" lack
  December's. The in-hand units' largest pooled spread was 0.23.
- **Two flagged units that are one place** (F1).
- The constant differs between the two files in three units; none of them is placed.

**Was any line decided by such a thing?**

- **L3, yes, in one sense: F1.**
- **L1 and L2, no.** I put back the 20 unseen units kept out only by a ragged December, by their pooled place: the
  middle becomes 13.2 km of 107 and 99 of 107 are within 50 km.
- **L4, no.** The widest is 30 km against a mark of 50.
- L1 stands 2 km under its mark. It depends on where the units are: 9.8 km at the middle for the 42 placed units
  between 35 and 50 north, 15.1 km for the 25 beyond 50 north, 26.8 km for the 8 in the tropics. That is found
  after, and not a line.

---

## 6. Does anything in the printed output or `units.csv` break the sheet's rules on what is published?

**No.** I checked `units.csv` (504 rows, 41 columns) and `audit.out` as the program wrote them.

- Every header position is to one decimal; every offset is a multiple of 10 km; every depth is to one decimal.
  No printed row holds a number of three or more decimals. There is no dusk-less-dawn column.
- **The 224 units with no header position:** the public table holds for them only the unit, group, model, stamp,
  usable months, counts of passages, "found" as the latitude held, the constant, counts of rows, first and last
  days, and the second half of a month less the first to 10 km. None of that says where a unit stands. The full
  table holds nothing for them beyond unit, seen and group.
- No word in either file comes from a header except the device model.
- The five flagged units are given with offsets to 10 km and "east" or "west" by sign, as the sheet says.

One thing outside the sealed set to watch: a program that looks for the eclipse in each August file would, for a
unit with no header position, say that it stood in the eclipse's path. That is something about where it stands.
I take it up with `totality.py`.

---

## 7. Findings

**F1 (moderate). L3 held on two units that are one place.** By the sealed words L3 counts units: 2 of 129 is 1.6
per cent, and it held. Counted as places it would be 1 of 128, 0.8 per cent, under the mark of 1. The page should
not let "1.6 per cent" stand alone.
**May say:** "L3 held as sealed: 2 of the 129 units that could be tested stand about 1,580 km west of where their
files say. The two stand together, so it is one place. Counted by places, one in 128 would have fallen under the
line's lower mark."

**F2 (minor). My finder is stricter than the sealed one by one row, and I had not listed it.** Mine asks for five
rows from magnitude 11 to 13, the sealed program for four; the sheet names no number. It accounts for the 24
unit-months with fewer passages in mine, and for one seen unit's group. No line turns on it.

**F3 (minor). The 0.35 mark on spread sits where real Decembers lie.** It was set on in-hand units whose largest
was 0.23. A fifth of the units with a position and two usable months lose December to it, and three units change
group between the two programs because their December spread is 0.34 to 0.39. No line turns on it (section 5).
**May say:** "a fifth of the units that could otherwise have been placed were not, because their December
twilights were too ragged for the rule; put back by their two-month place they would not have changed L1 or L2
(the checker's reckoning: 13.2 km of 107; 99 of 107)."

**F4 (minor). The two fits drop passages differently.** In one unseen unit mine drops two thirds of December and so
does not place it; in the dimmed seen unit mine drops the dimmed half of August and so does place it. Each program
is consistent with the sheet; the sheet does not say how passages are dropped (my choice 4).

**F5 (minor). The page's sentence on how many units were tested.** "How many of the network's active units are not
where their files say?" can be answered for 129 of the 428: 224 give no position at all. **May say:** "Of 428
units not seen before, 224 give no position in their files, so the question cannot be put to them. Of the 129
whose longitude could be found and set against a header, 2 are not where their files say; with the 75 seen before,
5 of 204."

**F6 (minor). My recompute is not independent in three things,** as I said before the run: which rows are used and
where a row sits in time; the 400-second gap and the half hour of the passage rule; the rule for dropping passages
and the measure of spread. The reader, the Sun, the fit and the search for starts are my own, and no start is
taken from a header.

---

## 8. What I did not check

- Where the units with no header position stand: neither program writes it, so I compared only whether each has a
  longitude in both months.
- Whether the fetched files are whole. I took the fetch log's count (858 files, 150 not there, none failed).
- `src/suffix.py` and `meta/suffix.txt`, which use the network's listings.
- Any second, independent sign of place for the five flagged units beyond their twilights. For stars17 the eclipse
  work has one. For the other four there is none in what I ran.
- The sealed program's rows one by one beyond what `cmp54.py` compares: group, flags, usable months, passage
  counts, longitudes, found place and distance.
- `src/totality.py`: a side matter, read after this report.

## My programs and outputs (folder `s54/`)

`own54.py` (my audit; its ten choices are listed at its head); `cmp54.py` (my table beside the sealed program's);
`look54.py` (single units, night by night); `why54.py` (why a month got no longitude); `scan54.py` (the form of
every file). Outputs are in `s54/out/`. `own_real.csv` and `look_strays.out` hold full-precision figures and are
not for publishing; they hold nothing of the place of a unit with no header position.
