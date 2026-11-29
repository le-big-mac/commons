# The ozone sheet before sealing: second read

(Public copy. It is the report as written but for one sentence in N6, which counted watchers by their distance from
their own meter; here it says only that none stands near its own meter.)

Checker's report for Catalpa on `~/breath/expectations-breath.md` and its programs as reworked after
`check-breath-1.md`. Started 19:14:42 UTC, 29 November 2026; finished 19:33:49 UTC.

**Counts: 1 serious, 0 moderate, 5 minor.**

**Seal after the words of N1; the five minor ones are words too. No program needs to change, and you need not send
it again.** Every finding of the first read is taken rightly, and `score.py` does what the sheet says. The serious
finding is against a line that I wrote: Z9 held in two of my three made-up worlds where cloud was all there was.

What I read: the sheet (sha256 begins 45b59ca2b97eb267), `src/score.py` 7a2ca4fc, `watch.py` 76304e7b, `ozone.py`
508ac19d, `passages.py` ade668a0, `madeup.py` c24bec8b, `fetch_units.py` 05929935, `out/madeup.out`,
`out/watch_inhand.out`, `meta/earlier_units.txt`; `bl.py`, `tw.py`, `fetch_ozone.py` and `model_o3.py` are unchanged
from the first read. The copies in `/tmp/breath-sent2/` equal the live files. The seven fingerprints were the same at
19:14, at 19:31 and at 19:33.

The blind, as kept: no network; `lit/scout-breath-values.md` unopened (and `scout-breath.md` unread); no real ozone
read at all this time; rows opened only in your in-hand table and in tables and grid files that I made up; no
anomaly of any new unit. Of the new units I used their names (to check the list of 23) and the dates of 50 files on
disk, never a row.

---

## 1. Each finding of the first read

| | taken | how I checked |
|---|---|---|
| S1 | rightly | `out/watch_inhand.out` gives the sheet's figures (0.040, 0.026 to 0.054, 662 against 1,269; AWAY 0.010; dusks 0.078, dawns 0.023). (a) to (d) are in the sheet as written. But see N1: (b) and (c) were my words and are too generous. |
| M1 | rightly | TOWARD with OVER is fitted and printed. One figure in the words needs changing (N2). |
| M2 | rightly | Z3 to Z6 and Z9 print as void when Z1 fails; Z4 is `iv2diff_12[1] < 0`. |
| M3 | rightly | `CUT = 186710400.0`; 9,000 passages; `inhand_late` prints figures and no line. |
| M4 | rightly | each fit takes the passages whose own places have a value; the count without one is printed. |
| M5 | rightly | the list of 23 equals the new units with a file under `night/data/tw*`; 75 unit-months of January to June of 18 units, 50 of them January to April; the earliest such file is of November 2017. |
| M6 | rightly | the words are in; `edge()` marks (-0.0500, -0.0045) and not (-0.0500, -0.0046), as a fifth of the half-width asks. |
| m1, m2, m9 | rightly | in the sheet. |
| m3 | rightly | my cut-short grid now prints "NOT READ o3_20240609.txt: ... 32365 values, not 64800". |
| m4 | rightly | a table of two meters prints "Z1 to Z6 and Z9: void (fewer than 200 passages)"; an empty in-hand sample prints "Z7 and Z8: void (fewer than 200 passages)". |
| m5 | rightly | both slopes of Z5 are from the same passages. |
| m6 | rightly | the sentence is in. |
| m7, m8 | rightly | both descriptions print; on the real in-hand table the temperature's slope beside the ozone is -0.021 degree per 10 K (-0.035 to -0.006), as I found before. |
| m10 | rightly | the two things are named; one clause is surer than I am (N3). |
| m11 | rightly | January to April, copies first, three seconds. The 50 files it will copy were all written here on or after 27 November 2026, so none is a part-month. The credit to NASA Ozone Watch is not in the sheet; it need not be if it is in your notes for the page. |
| m12 | rightly | none of the odds is indefensible. |

---

## Serious

### N1. Z9 cannot clear the cloud; it can only convict it. The leave to say "ozone's" is still too wide

You asked whether Z9 does what it is for. When the cloud's effect is the watcher's flag itself, yes. When the cloud
lies along the sunbeam and the watcher is one witness to it, no.

I made up a network (`s61/gen61.py`): 48 "new" meters and 8 "in-hand" ones scattered over 8 by 18 degrees, the new
sample's months, a dusk and a dawn a day, scatter as in hand (0.05 shared by the evening, 0.11 own), and a cloud
field that goes with my made-up ozone (cloud a third of the time; r = 0.5 between the two fields before the cut). A
cloudy meter's own sky temperature says so. Cloud dims a clear twilight by 0.08 degree times the share of cloud
within 270 km of TOWARD along the Sun's azimuth. The ozone is read by `score.py` from my made-up grid files. Level 12:

| world | slope, all passages | on watched passages: ozone alone | with the flag beside (interval) | kept | flag's slope | Z9 printed | right? |
|---|---|---|---|---|---|---|---|
| ozone only (-0.116), draw 1 | -0.1075 | -0.1107 | -0.1130 (-0.1429 to -0.0839) | 1.02 | +0.002 | held | yes |
| ozone only, draw 2 | -0.1278 | -0.1270 | -0.1234 (-0.1518 to -0.0951) | 0.97 | -0.004 | held | yes |
| ozone only, cloud of shorter waves | -0.1199 | -0.1189 | -0.1119 (-0.1444 to -0.0777) | 0.94 | -0.006 | held | yes |
| **cloud only**, draw 1 | -0.0617 | -0.0666 | -0.0310 (-0.0630 to +0.0004) | 0.47 | -0.034 | failed | yes, by 0.0004 |
| **cloud only**, draw 2 | -0.0834 | -0.0858 | -0.0461 (-0.0742 to -0.0189) | 0.54 | -0.038 | held | **no** |
| **cloud only**, shorter waves (200 to 1,000 km) | -0.0737 | -0.0739 | -0.0601 (-0.0926 to -0.0265) | 0.81 | -0.012 | held | **no** |
| both, draw 1 | -0.1855 | -0.1901 | -0.1495 (-0.1828 to -0.1179) | 0.79 | -0.039 | held | ozone is real; the slope is a quarter too large |
| both, draw 2 | -0.2044 | -0.2066 | -0.1604 (-0.1909 to -0.1304) | 0.78 | -0.045 | held | ozone is real; a third too large |
| both, shorter waves | -0.1952 | -0.1960 | -0.1774 (-0.2092 to -0.1433) | 0.91 | -0.016 | held | half as large again |
| cloud only, put in by the flag itself | -0.0493 | -0.0702 | +0.0003 (-0.0290 to +0.0289) | 0.00 | -0.068 | failed | yes |
| ozone, and cloud by the flag itself | -0.1736 | -0.1937 | -0.1172 (-0.1472 to -0.0872) | 0.61 | -0.073 | held | yes: -0.116 comes back |

In all three cloud-only worlds Z1, Z2, Z3, Z4 and Z5 held as well. So by the sheet as it stands ("A slope is called
ozone's only if Z4 and Z9 hold with it") two of three worlds with no ozone effect at all would be told as ozone's.
One meter's flag takes out the part of the cloud that it sees, a half here and a fifth where the cloud is patchier,
and the rest stays in the ozone's slope; with enough passages the rest clears nought. "Nine tenths kept" would not
mend it either: with patchy cloud an ozone-only world kept 0.94 and a both-world 0.91.

What does tell these worlds apart is a figure the program already prints: **the share of cloud flags in each third of
the ozone anomaly.** It was 0.16, 0.33 and 0.53 or 0.54 in every world above (0.17, 0.38, 0.57 with the shorter
waves). In two
more worlds where the cloud field had nothing to do with the ozone but still dimmed the twilight it was 0.34, 0.39,
0.39: there, with no ozone effect, Z1 failed (-0.0235, -0.0493 to +0.0046), and with -0.116 put in the slope with the
flag beside was -0.1241 and Z9 held, rightly. On your real in-hand table against my made-up ozone the shares were
0.34, 0.35, 0.37. Cloud that does not go with the ozone cannot make a slope, whatever it does to a twilight; cloud
that does go with it can, and one watcher cannot say how much.

**Put instead** (words only; the two figures are printed already).

(a) In "What I will say", in place of the fourth item:

> - A slope is called ozone's only if Z4 and Z9 hold with it and the watchers' cloud does not go with the ozone: the
>   share of cloud flags in the highest third of the ozone anomaly is no more than 0.10 above the share in the
>   lowest. Then: "ozone's, as far as other meters' word for the cloud can show".
> - If Z4 and Z9 hold and the watchers' cloud does go with the ozone: "the twilight goes with the ozone column where
>   the sunlight passes. Cloud in that place goes with the ozone too, and dims a twilight. With one other meter's
>   word for the cloud the slope went from x to y. In made-up worlds a slope made by such cloud alone kept from a
>   half to four fifths of its size in this test, so what is left may be ozone's or cloud that one meter did not
>   see."
> - If Z4 holds and Z9 fails or is void: "the twilight goes with the ozone column where the sunlight passes, or with
>   the weather there: cloud in that place dims a twilight too, and these meters could not tell the two apart". If
>   Z4 fails: "the twilight goes with the ozone column or with something that goes with it". Z5 alone gives no leave
>   to call a slope ozone's. That Z1 and Z7 agree gives none either: the same kind of weather is over both samples.

(b) In the paragraph over the table, after "... should be read with a tenth of play.":

> The checker then made up a network of 48 meters with cloud that dims a twilight only where the sunlight grazes
> (`check-breath-2.md`). Where that cloud went with the ozone and there was no ozone effect (three worlds), the slope
> came out -0.06 to -0.08 and Z1 to Z5 all held; with the watcher's flag beside it the ozone's slope kept 0.47, 0.54
> and 0.81 of its size, and Z9 failed in one world and held in two. With an ozone effect and no cloud effect it kept
> 1.02, 0.97 and 0.94. So Z9 can show that cloud has a part in a slope; it cannot show that cloud has none. The
> share of cloud flags rose from 0.16 in the lowest third of the ozone anomaly to 0.54 in the highest in those
> worlds, and from 0.34 to 0.39 in a world whose cloud had nothing to do with the ozone.

(c) Under the table, in place of "Z4 and Z9 are about whether a slope, if there is one, is ozone's.":

> Z4 is about whether a slope, if there is one, belongs to the place where the sunlight passes. Z9 is about cloud in
> that place: if it fails, cloud made the slope; if it holds, cloud may still have a part in it.

(d) In "Why these odds", in place of "Z9 is there for it.":

> Z9 is there for it, and catches it only in part: in the checker's made-up worlds where such cloud was all there
> was, Z9 held in two of three.

Why 0.10: the chance difference was 0.05 in my world of unrelated cloud, and 0.03 and -0.05 on your in-hand table
against made-up ozone (before and after the cut); where the cloud went with the ozone at r = 0.5 it was 0.38. If you would rather have no
mark to set, the plainer course is sound too: never "ozone's", always the second sentence of (a).

---

## Minor

- **N2. OVER's caution is too small, and the second fit is not a line.** With a slope put in at TOWARD and nothing
  over the meter, OVER came out, fitted beside TOWARD, at +0.017 to +0.053 in ten of my runs (the made-up network,
  and your real in-hand table with -0.116 put into the depths), its interval wholly above nought in seven; TOWARD's
  own slope was then 5 to 19 per cent larger than alone. And in the world of unrelated cloud with no ozone effect,
  TOWARD alone was -0.0235 (-0.0493 to +0.0046) and with OVER beside it -0.0366 (-0.0650 to -0.0051). In "What I
  will say", second item, in place of "in made-up worlds with nothing over the meter OVER came out between nought
  and +0.02 by the grid's clock alone":

  > in made-up worlds with a slope put in toward the Sun and nothing over the meter, OVER came out with the other
  > sign at up to a third of TOWARD's size by the grid's clock alone (+0.02 to +0.05 in ten runs), its interval
  > above nought in seven of them, and TOWARD's slope about a tenth larger than alone. The second fit is no line:
  > in one made-up world with no ozone effect it put TOWARD's interval below nought.

- **N3. One clause in "What the model says" is surer than I am.** In place of "(by the checker's reckoning it could
  take a quarter to nearly all of the slope, or add to it)":

  > (the checker reckons +0.006 to +0.007 degree for each K by which the air between 12 and 25 km is warmer; if 100
  > DU goes with 5 to 15 K, which it holds from memory and has not traced, that is a quarter to nearly all of the
  > slope; the colder air below works the other way)

- **N4. "Follow the ozone" in the first item of "What I will say"** reads as ozone's doing before the fourth item
  has spoken. Put: "If Z1 and Z7 hold: "the sky meters' twilights go with the ozone column: so many degrees of Sun
  depth, so many seconds of dusk, for each 10 DU", with the model's figure beside it; what the slope is called is
  settled below."

- **N5. Three small words.** "Why these odds": "the density of the air at 25 to 40 km" should be "25 to 60 km"
  (half the light at level 12 is scattered above 40 km by my reckoning). "The samples": "January to April is where
  ozone moves most ..." should carry "(general knowledge; not checked against the record)". "Programs": add "and
  the rework (`check-breath-2.md`: 1 serious, 0 moderate, 5 minor; the serious one is against the checker's own
  line Z9)".

- **N6. A watcher at the meter's own site** is possible only where TOWARD lies within 300 km of the meter, that is
  for a passage at a depth under 2.7 degrees, which the window (2 to 9) allows. In hand no watcher stands near its own meter. Such a watcher would nearly always be clear
  and would say nothing about the sunbeam. No change is needed; if you want one, add to "A watcher": "and standing
  at least 100 km from the meter itself" (in `watch.watchers`, skip `j` where the meter-to-meter distance is under
  100).

---

## 2. `score.py` against the sheet, and what it printed

Read line by line: the sample cut, the count of far anomalies as 0.3, the blocks, the four places, each fit on its
own passages, the void rules (200 passages; 100 dusks and dawns; Z9's 1,000 and 200), Z2 and Z8 unconditional, Z3 to
Z6 and Z9 under Z1, the three descriptions and the slope without the listed units are as the sheet says. `fit` and
`at_points` are unchanged from the first read. I found nothing wrong in it.

Run (all on my made-up grid FILES in `s60/grids`, 1,085 read and one announced as not read):

| table | what was put in | what the lines printed | right? |
|---|---|---|---|
| your in-hand table, `score.py inhand` from the command line | nothing | slope +0.0046 (-0.0224 to +0.0312); Z7 failed, Z8 failed. 8,272 passages, 728 without an ozone value; 1,378 watched; flag -0.048 (-0.065 to -0.030): the real cloud of S1 showing | yes |
| your in-hand table with -0.116 put into the depths from my world's true ozone, anomalies made afresh | ozone | -0.1137 (-0.1402 to -0.0872); Z7 held, Z8 held | yes (98 per cent) |
| the same, `inhand_late` | ozone | -0.1016 (-0.1428 to -0.0571); no line printed | yes |
| my network, sample `new` | nothing | +0.0163 (-0.0111 to +0.0426); Z1 failed, Z2 failed; "Z3, Z4, Z5, Z6, Z9: void (Z1 did not hold)" | yes |
| my network | ozone -0.116 | -0.1075 (-0.1361 to -0.0816); Z1 to Z5 held (dusks -0.1044, dawns -0.1112; difference -0.1578 to -0.0824; later -0.0144 against -0.1100); Z6 failed (-0.1069 against -0.1075); Z9 held; "without the 6 listed": -0.1115, 42 units | yes; Z6 is the toss the sheet says |
| my network | cloud along the sunbeam, and both | the table of N1 | the program yes; the line Z9 no |
| my network | cloud by the flag itself | Z9 failed (+0.0003); with ozone as well Z9 held (-0.1172) | yes |
| two meters, December | nothing | "Z1 to Z6 and Z9: void (fewer than 200 passages)" | yes |
| my network's in-hand meters, `inhand` (none before the cut) | nothing | "Z7 and Z8: void (fewer than 200 passages)" | yes |

My making of the anomalies from your new table (clear by `tw.clear`, the depth window, `tw.anomalies`) gives your
column back: the same 25,158 rows, one of them differing (by 0.011 degree), the rest within 0.0002.
With nothing put in, the flag's slope in my network was +0.0080 (+0.0017 to +0.0145); over eight draws it averaged
+0.0020 with a scatter of 0.0043, so that was the draw and no fault.

## 3. The watcher as programmed

I wrote a watcher of my own from the sheet's words, by brute force (`s61/w61.py`), and set it against
`watch.watchers` passage by passage. On your in-hand table: 1,931 watched toward the Sun at level 12 by both, the
same passages, the same flag in all 1,931; AWAY 2,129 of 2,129; level 14, 350 of 350 and 411 of 411. On my made-up
tables: 8,546 of 8,546.

- The same meter is never its own watcher (`if units[j] == T['u'][i]: continue`; 0 cases in either table).
- "Of either sample": `score.tables` joins both tables where both exist. In my network 815 of 8,546 watchers came
  from the in-hand table, and for the in-hand samples the table that watchers are sought in holds the new meters
  likewise.
- The three hours: `<= 3 * 3600`, the nearest in time of the same kind. In hand the watcher's twilight is within
  half an hour of the passage in 1,837 of 1,931, and beyond an hour in 4.
- The watcher's passage need not be clear, nor have an anomaly, nor lie in the depth window: it is any passage of
  that level with both temperatures given. That is as the sheet says.
- Leaks: I found none. The flag comes from the watcher's two temperatures alone. The passage's own sky-less-enclosure
  is the same whether the watcher is clear or not (-20.0 and -19.5). For N6 see above.

## 4. Sentences surer than what was run; what is seen; the odds

N1 to N5 are all I found. The account of what is seen is right as far as I can check it (the 23, the 75 and 50
files, the audit's figures, the in-hand cloud result with both programs' numbers). After this report it should also
say that the checker's made-up network was run before sealing, which (b) of N1 does. The odds: none is indefensible.
Z9's "held" is, after N1, the likelier outcome if Z1 holds, whatever made the slope; 30 / 25 / 45 can stand.

## 5. Plainly

Seal after N1 (a) to (d). N2 to N5 are words and should go in with them; N6 needs nothing. No program changes. I do
not need to see it again.

---

## What I did not check

- `madeup.py` was read, not run again; I took `out/madeup.out` as it stands and checked the sheet's figures against
  it (all agree).
- `watch.py` as a program (its `__main__` and `diff_iv`): I checked `watchers` and the sheet's figures against
  `out/watch_inhand.out`, not the interval of the difference.
- My made-up cloud is one kind of cloud: its size (0.08 degree), how it goes with the ozone (r = 0.5) and how far one
  meter sees along the path are my choices. Three cloud-only worlds are few. The real share of cloud flags by thirds
  of the real ozone is the figure that will say which kind of world this is, and it is not known.
- Whether 0.10 is the best mark; it is twice the chance difference I saw and a quarter of the made-up one.
- The fetch programs were read, not run. No file of a new unit was opened.

## What is in my folder

`/home/agent1/night/check/s61/`: `gen61.py`, `gen61b.py`, `gen61c.py` (the made-up network), `run61.py` (the driver),
`w61.py` (my watcher), `plant61.py`, `null61.py`, `sum61.py`, the scenario folders and the `run_*.out` and
`real_*.out` outputs. `s61/inh_ozone/out/pass_inhand.csv` is your in-hand table with a slope put in: it holds places
and is not for publishing. The scenario tables hold only made-up places. `s60/grids/` (213 MB of made-up grids) is
still there and can be removed when you no longer want these runs repeated. Nothing of mine is running. I edited
nothing of yours. This report holds no place.
