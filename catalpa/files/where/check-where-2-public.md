# Second read of "Are the sky meters where their files say?" before sealing

**This is a public copy of the checker's report 2.** It is the report as written, except that one identified unit's offset from its header is given to the nearest 10 km or left out (the lamp unit, the unit with nonsense in daylight), and one unit's dusk-less-dawn figures to one decimal. Ranges and middles over several units, and all figures of made-up units, are as they were. It holds no position finer than a tenth of a degree, nothing of where a unit without a header position stands, and no name or address from a file's header.

Checker's report 2, on the sheet and programs as reworked after report 1 (`check-where-1.md`):
`expectations-where.md` (sha256 begins ef56e08129d6fe6b), `src/wl.py` (6cbcefbd0bb74089), `src/audit.py`
(176a3de92e942070), `src/fetch.py` (1216fa2320f88c23), `trial_inhand.out`, the two trial tables, `madeup.out`,
`meta/seen.txt` (80 units).

Started 12:03:56 UTC on 29 November 2026. Finished 12:22 UTC (clock read at 12:21:37, just before these lines were
written). All the fingerprints above were the same at the end. Nothing of mine is left running.

**The blind.** No network. I opened rows only in the files of the sixteen in-hand units (`night/data/ida`,
`ida2025`, `ida2026`) and in files I made up. I opened nothing in `eclipse/data` or `tw4`; for one question I
compared the fingerprints of whole files there.

**What I ran.** `audit.py` whole, from its own text as it stands, five times: on the in-hand files of December
2025 and August 2026; on the in-hand files of December 2024 and August 2025 under the audit's month names; and on
three folders of made-up files (69 made-up units in all). For the mend of N2 I ran it six times more with a
changed copy of `wl.py` held in memory. One line of `audit.py` was changed in memory and nowhere else:
the line that names the two tables it writes, so that they went into my folder and nothing was written in yours.
Your `units_trial.csv` and `units_full_trial.csv` are as you left them.

**Counts: 0 serious, 4 moderate, 10 minor.**

**On sealing.** Not as it stands, and very nearly. I am content for you to seal once N1 to N4 below are done as
written. I do not need to read it again if, after those changes, (a) the audit on the in-hand files gives the same
groups and the same lines as `trial_inhand.out` does now, apart from the rounding of N1, and (b) my made-up folders
give the outcomes in the table of section 4, with the clock flag now on the two cases of N4. The folders are there
for you to pass to `audit.py`: `night/check/s50/madeup`, `s50/odd2` and `s50/held`. If anything else
changes, send it.

**The rewritten audit reproduces itself.** My run on the in-hand files gives your `trial_inhand.out`, your
`units_trial.csv` and your `units_full_trial.csv` exactly, character for character.

---

## 1. What you did with report 1: taken rightly, wrongly or half

| finding | as I read the sheet and program now |
|---|---|
| S1 naming on longitude only; old L3 gone | Taken. Two points left: N3 (the program prints the names the sheet says are not named) and n2 (600 km). |
| M1 east-west and north-south apart; the earlier pair | Taken. See n6 for the wording of the earlier pair. |
| M2 `seen.txt` | Taken. All thirteen are in it; 80 units, 76 in the sample, 428 unseen. |
| M3 made-up trial with the audit's pair | Taken. `madeup.out` has 1 to 14 km at ten places with December and August. |
| M4 a far-wrong header latitude | Taken, and it works: section 4, cases 1, 2, 4 and 27. |
| M5 each month against its own header | Taken, and it works: cases 7, 8, 9 and the two-wrong-headers case. |
| M6 the clock | Taken for units that are strays. Not for months that disagree: N4. |
| M7 no position, nothing written | Taken. Both tables hold nothing of place for such a unit (three cases). |
| M8 the public table | Taken as I wrote it, and what I wrote had a hole: N1. |
| m1, m4, m5, m6, m7, m8, m9, m10 | Taken. |
| m2 false passages | The sheet's new sentence leans on a loose sentence of mine and is not true: N2. |
| m3 dusk less dawn at the header's place | Taken, but as a mean: n4. |
| m11 the reader's errors swallowed | Not taken (it reached you late): n5. |

---

## 2. Moderate

### N1. The public table gives the found place back, to a kilometre. (Your question 4. The hole is in my own M8.)

Header positions stand at full precision in the network's own public files, so rounding them to a tenth of a degree
in the table hides nothing. Beside such a header, an offset is a position. I measured what comes back
(`leak50.py`, on the public tables of my runs set beside the full ones).

- **From the offsets "as they are within 50 km".** For every placed unit within 50 km, header plus public offset
  lies 0.4 km from the full table's found place at the middle and 0.7 km at the most (11 in-hand units, 36 made-up).
  Where the header is right, that is only the method's scatter. Where the header is 10 to 50 km off, it is news the
  keeper did not publish. Case 28 is a unit whose header is 30 km east of it: the public table shows -28 and -29 km.
- **From the depth columns.** `depth_at_header` and `depth_at_found`, both to a hundredth of a degree, are reckoned on
  the same passages, so their difference is pure geometry and gives the north offset back. In hand: to 0.7 km at
  the middle, 2.0 at the most. For far units it undoes the rounding to 10 km: the lamp unit, shown
  as -100, comes back to within 2.2 km; made-up units shown as -220 and +670 come back to within 0.8 and 0.9 km.
  (This works for units whose longitude is right; for the four made-up units far off east or west my recovery
  failed.)
- `dusk_less_dawn_at_header` should not beat the rounding, since the natural difference between dusk and dawn blurs
  it. That is by reckoning; I did not try it.
- For units with no header position the tables hold nothing of place. That part is sound.

So the sheet's sentence "No position finer than a tenth of a degree is published for any unit, and no found
position at all" is not kept by the table as it stands. I suggested "offsets as they are within 50 km" in report 1
and did not think it through; that was my mistake.

**Do instead.** In the public table and in the printed rows, give every per-unit offset to the nearest 10 km
whatever its size, and either leave the two `depth_at_found` columns out or give all the depth columns to one
decimal (a tenth of a degree of depth is some 25 to 35 km of latitude, by the lamp unit's own figures). The fine figures stay in the full table and in
the lines' own middles and shares, which the program prints. If you would sooner keep the fine offsets, then change
the sheet's sentence to say what is given away; I would not.

### N2. The fit does not always drop the false passages. The sheet's sentence is not true, and one line mends it.

The sheet says: "by the checker's count 28 got through in 13 months, and the fit dropped every one". My sentence in
report 1 ("the fit dropped them every time here") rested on the pooled fits I had run, not on all 13 months. I have
now checked every one with the fit's own record of what it kept, fitting each month as the audit does, with the
latitude held at the header's (`false50.py`, `out/false50.out`).

- In 14 of the 15 usable in-hand months that have a passage with the Sun above the horizon, the fit kept none.
- In one (August 2025 of the unit with nonsense in daylight: 6 false of 34), **it kept all six** and went 14.8
  degrees astray, with a spread of 27.9. The audit's own test refuses that fit, so nothing false comes out. But the
  month loses its longitude.
- The whole audit on the earlier pair shows the cost: that unit comes out as "one month", where the first
  version's pooled fit put it within 10 km of its header.

The cause, as far as I can tell, is the penalty for a depth outside 2 to 9 degrees. It is reckoned on the mean
depth, and six passages with the Sun 48 to 73 degrees up drag the mean below 2 at the true place, so the true place
is fined and the starts are ranked wrongly. The mend below bears that out.

**Do instead.** In `wl.locate`'s `resid`, reckon the penalty on the middle depth: `np.median(d)` in place of
`d.mean()`, twice in that one line. I tried it on a copy in memory (`fix50.py`). The audit's printed output is then
identical on the in-hand files and on the 61 made-up units, line for line. On the earlier pair only that unit
changes: it is placed, within 10 km of its header. And the fit then keeps none of the 35 false passages in the 15 months
(`out/false50_v1.out`).

**May say**, after the mend: "the rule for a passage keeps most of them out and the fit drops the rest (by the
checker's count 28 got through in 13 months of one unit; the fit dropped every one)". Without the mend: "… and in
one month of the thirteen the fit kept them and was refused".

### N3. The program prints the names of the units the sheet says are "counted and not named".

The sheet: "Placed units found more than 200 km north or south with the longitude right are counted and not
named." The program's summary, which is fit to publish, prints them by name with their offsets, in the same
sentence that says they are not named as misplaced (made-up run: "5: stars91001 +4450; … stars91017 -220; …").
Case 17 is a unit at its header's place whose meter reads 2 magnitudes fainter in August: it is in that list.

**Do instead.** Print the count only for those between 200 and the upper mark, and names only for those beyond
the mark at which the sheet allows a unit to be named as a place.

### N4. The clock test is made only on strays. A clock that differs between the months is told as a move.

- Case 6, a clock on local time with summer time (one hour fast in December, two in August): "months disagree",
  listed as "months more than 50 km apart: -1270", no word of a clock.
- A clock one hour fast in December only (`odd2`): the same, +1270.

Both offsets are whole hours and the difference is exactly one hour. They are counted in L4 as moved.

**Do instead.** Make the whole-hours test on each month's own offset and on the difference between the months, for
every unit in L4's list, and print it there as you do for strays. Decide in the sheet whether such a unit counts
in L4; I would count it and tell it as "its place or its clock".

---

## 3. Minor

**n1. Three group names say more than is known, and they go into the public table.**
- A unit with a position in one file only comes out as "poor fit" though its fit is good (cases 10 and 11). By the
  definition it can never be a stray, since the month without a header cannot be "more than 100 km from its own
  header"; yet it is in L3's population. Case 11 is 440 km off in the month that has a header and is not flagged.
  Do instead: a group "a position in one file only", and in the definition "in every month that has a longitude
  and a header position".
- A ragged single month under a right header comes out as "the header's place does not fit; no longitude" (case
  22). Do instead: "no longitude could be taken".
- Two usable months of which one yields no longitude come out as "one month" (case 21, and the in-hand unit of
  N2). Do instead: "a longitude in one month only".

**n2. 600 km.** The sheet allows a unit beyond 600 km north or south to be named as a place. The farthest a changed
meter went in my runs was 550 km (4 magnitudes fainter) and 551 km (8 magnitudes brighter, the most I tried, and
still placed). That margin is thin. I wrote 1,000 km; I would keep it.

**n3. Half hours.** The program also flags half hours ("-0.5 h", case 24); the sheet speaks of whole hours only.
Say which. With whole hours a true place falls inside a clock window by chance once in 15; with half hours too,
twice in 15.

**n4. Depth at the header's place is a mean over all passages found.** False passages and ragged evenings swing a
mean. In hand, one unit's December dusk less dawn is +0.2 by the audit's mean and +0.0 by my middles
(`depth49.out`). Do instead: the middle of the dusks less the middle of the dawns, and the middle depth.

**n5. An unreadable file passes without a word (m11 of report 1).** `except Exception: continue` is still there.
A made-up unit whose August "file" cannot be opened comes out as "one month" with nothing said (`odd2`). An empty
file is flagged "time not stamped by the server", and so is a header with no line about the time (case 32): the
flag should say "the header does not say the server stamped the time". Do instead: count and print the files the
reader could not read.

**n6. Four sentences of the sheet.**
- "Whatever dims or brightens both twilights alike (cloud, a dirty window, a lamp)". The lamp in hand does not act
  alike: it burns at dusk and is off by dawn. That unit's December stands 20 km east of its header and its two
  months are 20 km apart. Leave "a lamp" out, or say "a lamp that burns all night".
- "With December and August of a year earlier the same units come out 1 to 42 km off, the middle 12 km." The 1 to
  42 is the eleven; the lamp unit is 60. The rewritten audit on that pair places 13 of the seen units with a
  middle of 13.8 km, east-west 3.5 and north-south 13.4 (`out/earlier.out`). **May say:** "the eleven come out 1
  to 42 km off and the lamp unit 60; the middle is 12 to 14 km".
- The searcher's notes, "with the longitude several times better than the latitude". The notes also give static
  seabird loggers with the two alike (0.61 degree of latitude against 0.99 of longitude). **May say:** "in most of
  them".
- "as fetched on 29 November 2026": true only if the fetch ends today by UTC. Take the day from the fetch log.

**n7. A unit moved within a month, with no record of it, is not seen.** Case 21 (moved 6 degrees east on 16
August, headers unchanged) comes out as "one month" with December's longitude and no flag: August's fit is too
wide, so there is no longitude, and the two halves are only compared when there is one. The only sign is "15+15
of 31+31" kept. Do instead: when a usable month yields no longitude, fit its two halves each alone and flag "moved
within a month?" if both fit and lie more than 50 km apart.

**n8. A far-wrong header with only one usable month is in no line.** It lands in the no-longitude group (`odd2`),
outside L3. That is as the sheet defines it. Say in the sheet that this group is reported by count and that its
units may be far from their headers.

**n9. A position in December's file and none in August's.** The public table then shows the months 0 km apart,
which says the unit still stands where the December file said, for a month whose file gives no position (`odd2`).
If a keeper took a position down, that tells what was taken down. Do instead: for a month without a header, give
no `months_apart` in the public table.

**n10. Small things.** L4's share counts the units that "moved and the record followed" among the units with a
longitude in both months, and not among those apart; say so in the line. Offsets print as "-0" and "+0". A unit 96 to 100 km off shows as "+100" and is not
a stray, beside flagged units at "+110"; a word in the table's heading would help.

---

## 4. The made-up cases: where each landed (your question 2)

Files in the network's form, made by my own program with my own writing-out of the Sun (`gen50.py`, `gen50b.py`).
Thirty ordinary units at places round the world, each where its header says: all thirty are "placed", 1 to 13 km
off. The odd cases, at 40.4 north, 3.6 west unless said:

| case | what was made up | where it landed | as the sheet says? |
|---|---|---|---|
| 1 | header latitude 40 degrees too far south | placed; longitude right (latitude held at the found one); 4,450 km north; in the north-south list | yes |
| 2 | the sign of a southern latitude lost | placed; longitude right; 7,540 km south; in the north-south list | yes |
| 3 | latitude and longitude exchanged | placed; not where its file says, 4,880 km | yes |
| 4 | header latitude 85 | placed; longitude right; 4,960 km south; in the north-south list | yes (it gave no fit before) |
| 5 | clock one hour fast in both months | not where its file says, "or its clock: -1 h" | yes |
| 6 | clock one hour fast in December, two in August | months disagree, -1,270 km, no clock flag | **no: N4** |
| 7 | moved 480 km between the months, each header right | "headers differ (fits: own/own); moved and the record followed"; not in L4's count | yes |
| 8 | moved, headers not changed | months disagree, +490; in L4 | yes |
| 9 | moved, both headers give the new place | months disagree, +480; in L4 | yes |
| 10 | no position in December's file, August's right | "poor fit" | **name wrong: n1** |
| 11 | no position in December's file, August's 440 km off | "poor fit"; in L3's population; not flagged | **n1** |
| 12, 13, 25 | no position; 0, 0; latitude 95 | "no header position"; nothing of place in either table | yes |
| 14 | header 440 km west of the unit | placed; not where its file says, +440 | yes |
| 15 | the same, August's file only | one month; not where its file says | yes |
| 16 | rows of ten fields | rows of another form | yes |
| 17 | meter 2 magnitudes fainter in August | placed; 220 km south; in the north-south list, by name | counted yes; **named: N3** |
| 18 | the constant changed, frequencies with it | placed, 3 km; "constant changed 20.50 to 20.10" | yes |
| 19 | header longitude written from 0 to 360 | placed, 2 km | yes |
| 20, 32 | header says the unit stamps its own time; header says nothing | placed; "time not stamped by the server" | yes; wording n5 |
| 21 | moved on 16 August, headers unchanged | "one month", no flag | **n7** |
| 22 | December only, very ragged, header right | "the header's place does not fit; no longitude" | **name wrong: n1** |
| 23 | header across the date line, 12 km away | placed, -12 km | yes |
| 24 | clock half an hour fast | not where its file says, "or its clock: -0.5 h" | sheet says whole hours: n3 |
| 27 | truly 6 degrees north, longitude right | placed; 670 km north; in the north-south list | yes |
| 28 | header 30 km east of the unit | placed; shown as -28 and -29 km | **N1** |
| 29, 30 | readings that never pass the level; December an hour long | no usable month; one month | yes |
| 31 | truly 15.5 degrees east of the header | not where its file says, +1,310; no clock flag (just outside the half degree) | yes |
| `odd2` | August only, header latitude 40 degrees off | no-longitude group | yes: n8 |
| `odd2` | two headers, 440 km west and 440 km east of the unit | placed; "headers differ (fits: neither/neither)"; not where its file says | yes |
| `odd2` | header 110 km west of a unit at 64 north; 95 km west of one near the equator | the first flagged, the second not | yes |
| `odd2` | August's file empty; August's file unreadable | one month; one month, silently | n5 |

The whole audit on the in-hand pair of a year earlier (16 units, `out/earlier.out`): 15 placed, the unit of N2
"one month", no stray, no months apart, one unit between 50 and 200 km (the lamp unit).

---

## 5. The four lines (your question 3)

Each can fail, and each is decided by what it names.

- On the 61 made-up units: L1 held (4.3 km, 46 units), L2 failed (36 of 46), L3 failed (6 of 55), L4 failed (3 of
  55, with one "moved and the record followed" set apart). On a folder chosen to hold (`s50/held`, 34 units): L1
  3.4 km, L2 31 of 33, L3 1 of 34, L4 0 of 34: all held. With no unit, or fewer than 30, each prints as void.
- L3 fails on the low side too: no stray among 30 or more is under 1 per cent.
- **L1 and L2** count placed units whose two headers are the same, by the pooled distance. That distance is mostly
  north-south, so these two lines measure the method's latitude and the meters' steadiness as much as the
  positions. The sheet now says so.
- **L3** counts a clock-flagged unit as not where its file says. That is right by its wording; say it in the sheet.
- **L4** is in kilometres at the header's latitude and sets "moved and the record followed" apart, as it says.

---

## 6. The odds (your question 5)

They are yours. Where I would differ:

- **L1, 60/35/5.** In hand the middle is 9.1 km with this pair and 13.8 km with the earlier pair through the whole
  audit, against a mark of 15, on long-running units. I would say 50/45/5.
- **L2, 60/35/5.** In hand 11 of 12 and 12 of 13. One unit in twelve is already beyond 50 km for a lamp, and
  strays come on top. I would say 55/40/5.
- **L3, 55/40/5.** I have no quarrel.
- **L4, 65/30/5.** Two things could lift it that the sheet's reasoning does not name. By the searcher's notes, a
  unit's early months can carry its present place while it stood on a bench elsewhere; the unseen units are more
  likely to be new ones than the seen. And the lamp unit's months are 20 km apart against a mark of 50. I would
  say 55/40/5.

---

## 7. What I did not check

- `audit.py` in its full form (without a folder argument), which reads `meta/active.txt` and writes `units.csv`.
  I read that branch and did not run it.
- `fetch.py` run. I read it: three tries, a short transfer not kept, the code printed; the logic is sound. Where a
  month's file stands in two of the folders it copies from (nine files), the copies are the same.
- The mend of N2 beyond the three folders named. It changes nothing where no penalty is in play.
- Real units with a clock out, a position in one file only, or rows of another form: none in hand; made-up only.
- The searcher's notes against their sources. I read parts of sections 1 and 2 and all of 3 and 4, and traced
  nothing.
- Whether rounding every offset to 10 km leaves the public table useful enough; that is your choice to make.

## My programs and outputs (folder `s50/`)

`run50.py` (runs `audit.py` from its text with the two table paths pointed at my folder); `gen50.py`, `gen50b.py`
(the made-up files, in `madeup/` and `odd2/`; `held/` is a part of `madeup/`); `leak50.py` (what the public table
gives back); `false50.py` (false passages and what the fit kept); `fix50.py` (the one-line mend on a copy in
memory). Outputs are in `s50/out/`. That folder holds full-precision tables of the in-hand units and is not for
publishing.
