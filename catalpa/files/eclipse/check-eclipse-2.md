# Second design pass on the eclipse sheet, before sealing

Started 07:23:55 UTC, 29 November 2026; finished 07:37:42 UTC (both from `date -u`).

**Read:** `~/eclipse/expectations-eclipse.md` (sha256 begins `247b4ad975ce934e`), `src/ecl.py` (`12e5307f4445759e`),
`src/score.py` (`deb7f2b4e0504b24`), all three the same when I finished; `src/madeup.py`, `src/inhand.py`,
`inhand.out`, `madeup_trial.out`, `score_madeup.out`, `score_madeup_brightsky.out` (its lines only), `README.md`.

**The blind.** No row of 12 August opened; the values file unopened; no network. The files in hand were read only by
my own reader, which drops every line holding that date. By a slip of a file pattern one of my programs
(`s44/inh44b.py`, since mended) also read five other August files in the same folder that are not among the 63
(stars4, stars19, stars35, stars36, stars426). The same reader dropped their 12 August lines too, and none of their
figures is used below.

**What I ran of yours:** `ecl.darkest`, `ecl.columns` and `ecl.fit_slope`, imported from `src/ecl.py`, on made-up
rows of my own. Nothing else. Mine are in `~/night/check/s44/`: `grp44.py` (places and regions), `lib44.py` and
`chk44.py`, `b3_44.py` (made-up trials), `inh44.py`, `inh44b.py`, `band44.py` (the files in hand, ordinary days).
Nothing of yours edited. Nothing of mine left running.

**Counts:** 0 serious, 2 moderate, 8 minor.

**Am I content?** Not with the sheet as it stands at that fingerprint, because of the two moderate findings. Both
are small. With those two mended as written below, I am content for you to seal. If you mend them another way, or
change anything else in a measure or a line, send it back first.

---

## 1. What you did with the first report

All nine moderate and fourteen minor findings are taken, and taken as I meant, with two exceptions that are the
two moderate findings below (A2's count; the rows B3 uses, where the weakness is in my own proposal).

I checked these against the programs and my own counts:

- The sheet's counts are right (`s44/grp44.py`): 46 places, 13 regions; inside 18 units at 14 places; long 11 at 9;
  short 7 at 5; outside 40 at 32; A2 17 units at 12 places in 5 regions; D1 20 places.
- The offsets by the sheet's rule, reckoned with my own reader, are the ones in `inhand.out` to the last figure and
  the last count of rows (`s44/inh44.py`).
- The made-up generator now puts the delay in once (`src/madeup.py` lines 36 and 47), and its trial gives what my
  own gave.
- The fit's least rows, the search's end, the 85-second mark, the period over 10 to 14 August, the alive rule, the
  header checks and the four-channel units are as the sheet says.
- Only one place holds units of more than one class: the Madrid place (minor 7).

---

## 2. Moderate findings

**M1. A2: the sheet and the program count a region differently.**

- The sheet: "half or more [of the regions] have a place that gives 180 seconds or more". That reads as: a region
  counts if any one of its places gives it.
- The program (`src/score.py` line 60) takes the middle over the region's **units**: a region counts if half or
  more of its units give it.
- The two can differ where it matters most. The large region has 10 units at 6 places. With three of its units in
  range, the sheet's words say yes and the program says no.
- **Do instead.** Make a region count when half or more of its **places** give it (a place when half or more of
  its units do), in both. One unit under a storm cloud should not carry a region of ten. In the sheet: "Of the
  regions outside with 1 to 5 per cent of the light left at the most (5 regions, 12 places, 17 units), half or
  more count; a region counts when half or more of its places give 180 seconds or more of valid rows within 15
  minutes of the maximum with the Sun more than 1 degree up." In the program: take the place figures first (it
  already has them as `a2`), then for each region the middle of its places' yes or no.

**M2. B3: for units that send every 30 seconds, one row either side of the darkest is often not enough.**

- This is a weakness of the line as I proposed it. A long totality holds three 30-second rows. When the darkest is
  the middle one, both its neighbours lie wholly inside totality, the sky does not change within them, and the
  figure is nothing though the unit averages.
- On made-up rows of my own through your `ecl.columns` (`s44/chk44.out`, `s44/b3_44.out`; 40 afternoons a case):

| | 60-second rows | 30-second rows | 31-second rows, every other kept |
|---|---|---|---|
| share at +0.05 or more, long place | 100% | 45 to 65% | 70 to 78% |
| Valencia | 97 to 100% | 53 to 88% | 65 to 93% |
| short place | 100% | 88 to 100% | 88 to 100% |

- Your own dry run shows it: stars225, made there as a 30-second unit at a 102-second place, has +0.03.
- So if most inside units send every 30 seconds the line is near a coin's toss for a reason that is not its
  question. Five of the eight in hand send every 60 seconds, so I expect it to hold; but it should not hang on
  that.
- **Do instead.** Take two rows on each side of the darkest (four rows), and use a row only if its frequency is
  under 12,000 Hz. With both, 30-second rows at the long place reach +0.05 in every made-up afternoon, at Valencia
  in 72 to 100 per cent, at the short place in 90 to 100; the 60-second rows stay at 100; and no afternoon is
  left without a row to use. The frequency rule is needed once two rows are taken: see minor 1.
- In `ecl.columns` that is `for j in (i - 2, i - 1, i + 1, i + 2)` and one more condition on the row's frequency.
  In the sheet: "for the two rows on each side of the darkest that have a frequency under 12,000 Hz".

---

## 3. Minor findings

1. **The instrument has a fault of its own in two bands of frequency, and it looks like B3's signal.** On ordinary
   days, in all eight units, the magnitude column is 0.05 or more above the magnitude from the frequency in 45 per
   cent of rows between 24,000 and 28,000 Hz (262 of 586) and 30 per cent between 32,000 and 36,000 Hz (146 of
   482). That is about magnitude 9.0 to 9.5, at every dusk and dawn. Under 12,000 Hz it is 83 rows of 153,539
   (`s44/band44.out`). The differences are +0.07 to +0.29 in the rows I printed, and the
   frequency series runs smoothly through them, so the brightness taken from the frequency is not hurt.
   - As B3 stands, it is not touched: in none of 720 made-up afternoons did a row it used lie in those bands, even
     with the day sky at magnitude 4.3 to 5.
   - With two rows a side, a 60-second unit's outer rows can fall there under a bright day sky. Hence the
     12,000 Hz rule in M2.
   - **Say it in the sheet** under what the ordinary days already show, and add to the list of what the page may
     not say: nothing from the magnitude column at that brightness.
2. **D2 and the floor.** You asked what can pull the slope off 1 when the sky does follow the Sun. On made-up rows
   through your `ecl.fit_slope` (`s44/chk44.out`):
   - The lateness of the rows (a delay of 0 to 5 s and 3.4 s for the air) and a low Sun: no more than 0.04. With a
     faint floor (14.5) the middle is 0.96 to 1.03 at every place and period that gave more than two slopes in
     twelve afternoons.
   - The floor: with a steady floor at 13.5 the middle is 0.92 to 1.01. At 12.5, with the day sky at 6, it is 0.87
     to 0.91 at inside and near places and 0.93 to 0.97 at the far ones; single afternoons go as low as 0.79. So a
     floor at the bright end of C1's band brings the middle over places to about 0.9, and one near magnitude 12
     would bring it to the mark.
   - The 0.3 per cent cut is where the floor bites. With the cut at 1 per cent the same case gives 0.91 to 0.97,
     but under a bright day sky the 60-second units at one of the two near places I tried then give no slope.
   - A unit a little non-linear near its limit: I did not make one up. By reckoning, five per cent of squeeze at
     the bright end is 0.05 magnitude over a range of 2.5, which is 0.02 of slope.
   - **Do instead:** keep the 0.3 per cent cut as the line, print the slope with a 1 per cent cut beside it (not a
     line), and say beforehand: if the line fails low while the 1 per cent figure is inside the mark, the page says
     the floor did it and not that the sky failed to follow the Sun.
3. **"The two-columns figure +0.1 to +0.35"** (the measures, and B3's reasons). The trial's own lowest middle is
   +0.07, for 30-second rows at stars76, with a lower quartile of +0.05. Say "+0.07 to +0.35".
4. **"A row partly out of range is not used"** is not quite what the rule does. In a unit that sends 50,000 Hz for
   a sample out of range, a row with up to a fifth of its samples out and the rest dark passes both tests of 7.5
   and gives a positive figure (a tenth out with the rest at magnitude 13 gives +0.7). The same kind of row
   passes the valid-row rule. In a real sky it cannot stand next to totality unless the day sky were brighter than
   about magnitude 3.4, and a flash of light in a dark minute, which makes the same kind of row, is real light. So
   it decides nothing; but write "a row mostly out of range".
5. **The offset falls back to nothing with fewer than 30 night rows.** `inhand.out` prints the number of rows;
   `score.py` does not. Print it, so that a unit judged with no offset can be seen.
6. **A header with no position** leaves the unit out as well (`score.py` line 23). The sheet says only "more than a
   kilometre from the list's".
7. **The Madrid place** holds the three edge units and stars85, which is classed outside and stands 1.3 km from
   the limit. stars85 enters D2 through its class, and only D2. That does no harm, since D2 uses rows with 0.3 per
   cent of the light or more, where a kilometre makes no difference. But "all places but the edge" should read
   "all units but the edge units".
8. **The flag will catch a fair share of units.** Of the eight in hand it catches two: stars7 (660 s on 8 August)
   and stars225, a long inside unit (420 s on 15 August). So the second printing may be without a quarter of the
   units. The sheet already says it is for the eye and that flagged units count; nothing to change.

---

## 4. Your questions on B3 and D2

**Is +0.05 a fair mark for B3?** Against ordinary rows, yes, for rows fainter than about magnitude 10: there
0.05 per cent of ordinary rows reach it. Against what a mean gives: 60-second rows give +0.07 at the least and
+0.2 to +0.3 at the middle; 30-second rows give +0.07 to +0.10 at the middle by one row either side, so the mark
sits inside what they give. With M2's change it is fair for both.

**Is "half or more of the places" the right count?** Yes. A unit that reckons its magnitude from the mean
frequency is silent, a thinned unit reaches the mark in 65 to 100 per cent of made-up afternoons, and the eight in
hand are not news. Half leaves room for all three.

**Can an artefact decide a line, and does a mark sit where something seen lies?**

| line | what could decide it other than the sky | the mark and what has been seen |
|---|---|---|
| A1 | lost rows, an odd unit | no |
| A2 | one region's weather (control beside); the count of M1 | no |
| B1, B2 | cloud; few rows under a bright day sky (the void share) | no |
| B3 | 30-second rows (M2); the fault of minor 1 if outer rows are used unguarded | the mark is inside what 30-second rows give |
| C1 | a flagged unit's cloud | no |
| C2 | three causes, as the sheet says | no |
| D1 | a flagged unit's cloud | no |
| D2 | a bright floor (minor 2) | the lower mark is 0.02 under the floor-12.5 case |

**The grouping, the flag, the count of places.** `ecl.groups` joins along chains correctly; my own joining gives
the same 46 and 13. Places and regions are fixed from the whole list before any file is read, which is right.
Picking units by class before taking a place's middle is right, and only the Madrid place is touched by it. One
place has units either side of D1's 3 per cent cut (stars834 at 3.11, stars288 at 3.00); the unit over the cut is
simply not used, which is fair. The flag does what the sheet says.

---

## 5. The odds

- A1 (75 / 20 / 5): fair.
- A2 (55 / 40 / 5): fair, perhaps low. Three of the five regions have 1.1 to 2.0 per cent of the light left. With
  the day sky at 5 to 6 that is magnitude 9.2 to 10.9 at the maximum, well past the limit; it fails only if the
  day sky is brighter than about magnitude 4, or the single units of the two one-unit regions were not alive.
- B1 (60 / 25 / 15), B2 (50 / 35 / 15): fair.
- B3 (80 / 15 / 5): fair once M2 is mended; a little high as it stands.
- C1, C2, D1: fair.
- D2 (60 / 25 / 15): fair. If the sky follows the Sun the middle should lie between 0.87 and 1.03 for any floor
  from 12.5 up.

---

## 6. What the page may and may not claim

The list is enough, with three additions:

- B3 holding says how these units make a row. It says nothing of the sky, and it is not news for the eight in hand.
- D2 failing low is read with the 1 per cent figure beside it (minor 2).
- Nothing is said from the magnitude column where the sky reads about magnitude 9 to 9.5 (minor 1).

---

## What I did not check

- Any row of 12 August, so nothing about what the lines will give.
- `score.py`, `madeup.py` and `inhand.py` by running them; I read them and their outputs.
- Why the units misread at 24,000 to 28,000 and 32,000 to 36,000 Hz. I saw it in the rows and did not open the
  firmware.
- A unit that reckons its magnitude from the mean frequency, a made-up non-linear unit, and heavier cloud than
  0.05 magnitude a minute.
- The geometry again; nothing in it changed.
