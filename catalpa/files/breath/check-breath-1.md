# The ozone sheet before sealing: first read

Checker's report for Catalpa on `~/breath/expectations-breath.md` ("Do the sky meters see the ozone layer?", draft) and
its programs. Started 18:14:31 UTC, 29 November 2026; finished 18:58:38 UTC.

**Counts: 1 serious, 6 moderate, 12 minor.**

**May you seal as it stands? No. After S1 and M1 to M6 you may.** All seven are words in the sheet or a few lines of
program; none needs anything beyond the grids and the files already in the plan. The measure itself is sound: the
programs do what the sheet says (with four small things unsaid), the geometry and the ozone's clock are right, the
reader reads NASA's files as my own reader does, and a slope put into the twilights from a world's true ozone comes
back at 89 to 105 per cent. What is not sound is the leave the sheet gives itself to call a slope "ozone's": I
measured, in the in-hand twilights and with no ozone, a second thing that sits where the ozone sits (S1).

What I read: the sheet (sha256 begins a4721d363061234d) and `src/bl.py` fe9f13a4, `tw.py` 6e35a38a, `ozone.py`
cd1e1d60, `passages.py` 3aad57ed, `score.py` 84317bae, `madeup.py` 714aabea, `model_o3.py` 05ae03ba,
`fetch_ozone.py` ad354b3b, `fetch_units.py` 48212813, `out/madeup.out`, `out/model_o3.out`, `out/pass_inhand.csv`.
All ten fingerprints were the same at 18:14, at 18:43 and at 18:58.

The blind, as kept: no network. `lit/scout-breath-values.md` was not opened (nor was `lit/scout-breath.md`). Of real
ozone I read only the three format files of the instrument the sheet names, and printed counts, ranges and header
lines, never against a twilight. Rows were opened only in the in-hand units' files, in your in-hand table and in
files I made up. No anomaly was computed for any new unit; for question 6 I called `passages.new_units()` for the
list and counted file names.

---

## Serious

### S1. Cloud where the sunlight grazes dims a clear twilight, and no line can tell it from ozone

You asked what could make Z1 or Z7 hold with no ozone effect. Of your three, two act at the meter (thin cloud over
it; the instrument's temperature) and Z4 catches those once it is decided by its interval (M2). The third candidate is
not on your list: **cloud at TOWARD itself.** A third of the light at level 12 comes from air below 38 km (my
single-scattering reckoning: 26 to 30 km 8 per cent, 30 to 35 km 15, 35 to 40 km 16), and that air is lit by rays
whose lowest point is under 12 km. Cloud tops there cut those rays off.

I tested it on the in-hand twilights, with no ozone (`s60/watch60.py`, `watch60.out`). For each clear passage at
level 12 with an anomaly I looked for another in-hand meter standing within 300 km of the passage's TOWARD with a
passage of the same kind within three hours, and asked whether that meter's sky was clear by your rule.

| another meter within 300 km of | clear there | cloud there | cloud less clear, degree | interval |
|---|---|---|---|---|
| TOWARD | 1,283 | 651 | -0.038 | -0.053 to -0.023 |
| AWAY | 1,422 | 708 | -0.009 | -0.025 to +0.006 |
| TOWARD, dusks | 594 | 171 | -0.074 | -0.106 to -0.042 |
| AWAY, dusks | 809 | 553 | -0.009 | -0.027 to +0.009 |
| TOWARD, dawns | 689 | 480 | -0.022 | -0.036 to -0.007 |
| AWAY, dawns | 613 | 155 | -0.005 | -0.033 to +0.026 |
| TOWARD, own sky 20 degrees colder or more | 574 | 256 | -0.033 | -0.052 to -0.017 |
| AWAY, the same | 699 | 374 | -0.006 | -0.024 to +0.012 |

Within 150 km: TOWARD -0.051 (-0.081 to -0.021; 258 and 142), AWAY -0.011 (-0.043 to +0.025; 270 and 58). The meter's
own sky-less-enclosure is the same either way (-19.5 with cloud toward the Sun, -20.0 without), so this is not thin
cloud over the meter. Eight units have such a pair toward the Sun, ten away; a third of watched twilights have cloud
at the watcher (0.34 and 0.33). Intervals are from blocks of five days, 1,000 draws.

So a clear twilight is fainter by about 0.04 degree, a third of its whole scatter, when it is cloudy where the
sunlight grazes, and not when it is cloudy as far the other way. Cloud goes with troughs aloft, and troughs with
high ozone. This acts at TOWARD and not at AWAY, on the same day and not ten days later, at dusk and at dawn, in both
samples: it would make Z1, Z3, Z4, Z5 and Z7 all hold, and the sheet's rule ("A slope is not called ozone's unless Z4
or Z5 holds with it") would then call it ozone's. How large a false slope it gives I cannot say without the ozone. If
the share of cloud at the watcher rose from 20 to 50 per cent across one scatter of ozone either way (34 DU; a guess),
the slope would be -0.03 degree per 100 DU, and more if one watcher's flag understates the cloud along an 800 km path:
enough for Z1 on its own, and near the edge of Z2's band.

This is one reckoning by one program of mine in half an hour. Please run it with a program of yours before the sheet
leans on it.

**Put instead.** Four changes; the first two are the least I would seal with.

(a) In "What I have seen", a new item:

> - **Cloud where the sunlight grazes dims a clear twilight** (found by the checker before sealing, in-hand twilights,
>   no ozone; reckoned again by me: ...). When another in-hand meter standing within 300 km of TOWARD had cloud over
>   it at its own twilight, the clear twilight was fainter by 0.038 degree (interval 0.023 to 0.053; 651 passages
>   against 1,283 with a clear meter there); with a meter as near to AWAY, 0.009 (interval -0.006 to +0.025).

(b) In "What I will say", in place of "A slope is not called ozone's unless Z4 or Z5 holds with it; otherwise ...":

> - A slope is called ozone's only if Z4 and Z9 hold with it. If Z4 holds and Z9 fails or is void: "the twilight goes
>   with the ozone column where the sunlight passes, or with the weather there: cloud in that place dims a twilight
>   too, and these meters could not tell the two apart". If Z4 fails: "the twilight goes with the ozone column or with
>   something that goes with it". Z5 alone gives no leave to call a slope ozone's. That Z1 and Z7 agree gives none
>   either: the same weather is over both samples.

(c) In "The measure", a new item, and a new line in the table:

> - **A watcher.** For a clear passage, the nearest other meter of either sample, with an infrared temperature,
>   standing within 300 km of the passage's TOWARD, that has a passage of the same level and kind within three hours.
>   Its flag is 1 (cloud) if its sky was less than 15 degrees colder than its enclosure at that passage, else 0.

> | Z9 | New units, level 12, the passages that have a watcher: with the watcher's flag fitted beside the ozone TOWARD, the ozone's slope is negative and its interval lies wholly below nought (void unless Z1 holds; void with fewer than 1,000 such passages or fewer than 200 of either flag) |

Printed with it, as description: the flag's own slope; the ozone slope of the same passages without the flag; the
share of cloud flags in each third of the ozone anomaly (that is the number my guess above lacks). The flag is one
meter's word for a long path, so Z9 holding says "as far as one other meter can show it", and the telling should
say so.

(d) In "Why these odds", in place of "And thin high cloud that the infrared rule lets through may go with ozone.":

> And cloud goes with ozone: a trough aloft brings both. Thin cloud over the meter that the infrared rule lets
> through would show with the ozone OVER the meter as much as TOWARD, and Z4 catches that. Cloud where the sunlight
> grazes would not be caught: it lies at TOWARD, on the same day, at dusk and at dawn, as the ozone does, and in hand
> it dims a clear twilight by some 0.04 degree. Z9 is there for it.

If you would rather not add a line: seal with (a), (b) reading "is not called ozone's" without exception, and (d)
without its last sentence. The page can then say what the twilight goes with, and not why.

"Ten days later" is not a control for any cause named here: every one of them acts on the day. It guards only
against a slow drift shared by twilight and ozone, which the two running middles already remove, and it failed for a
real effect in 5 of 12 of my slow worlds (m5).

---

## Moderate

### M1. Something over the meter can hide a real slope; fit OVER beside TOWARD and say so in a null

The other way round. The light is scattered by the air 30 to 60 km over the meter, and that air's density moves with
the temperature of the air under it. My reckoning (`s60/ss60.py`): the air between 12 and 25 km made 3 K warmer, ozone
unchanged, makes the air at 40 km 2.8 per cent denser and the zenith 0.029 magnitude brighter, which is +0.006 to
+0.007 degree of depth per K. High ozone goes with a warm lower stratosphere. If 100 DU goes with 5 to 15 K (my
memory of the textbooks, not traced), that alone is +0.03 to +0.11 degree per 100 DU, against the model's -0.116. The
colder troposphere under the same trough works the other way on the pressure aloft, and I cannot say what is left;
you wrote that you do not know its size or sign, and neither do I. But it acts OVER, and ozone's absorption acts
TOWARD, and the two can be fitted together.

I tried that in made-up worlds (`s60/over60.py`, 12 worlds each, -0.116 put in at TOWARD from the world's true ozone):

| world | what was put in | TOWARD alone | fitted together: TOWARD, OVER | OVER's interval above nought |
|---|---|---|---|---|
| waves as yours (TOWARD with OVER r = +0.62) | TOWARD only | -0.126 | -0.136, +0.017 | 4 of 12 |
| the same | and +0.06 OVER | -0.079 | -0.126, +0.076 | 12 of 12 |
| longer waves (r = +0.88) | TOWARD only | -0.113 | -0.122, +0.010 | 2 of 12 |
| the same | and +0.06 OVER | -0.061 | -0.121, +0.068 | 11 of 12 |

So an effect of half the size and the other sign over the meter shrinks the plain slope by a third to a half, and the
joint fit brings the whole back, at the price of a wider interval (half-width 0.024 and 0.033 against 0.021). With
nothing put in over the meter, OVER still comes out +0.01 to +0.02: the grid is a snapshot, the waves move east
between snapshots, and the best place on the snapshot is then a little further out than TOWARD. Allow for that.

**Put instead.** In `score.measures`, after the TOWARD-and-AWAY fit:

```
b3, d3 = fit([x, o_ovr[s] / 100.0], y, bl_); M['b3_' + tag] = (float(b3[0]), float(b3[1])); M['iv3_' + tag] = (iv(d3, 0), iv(d3, 1))
```

and a printed line for it. In "The measure", at the end of "The slope": "Beside it, the same with the ozone OVER the
meter fitted together with TOWARD." In "What I will say", in place of the second item:

> - If the slope is nought or positive in both, alone and with OVER fitted beside: "they do not show it, at the size
>   the model gives. The model leaves out that the air over the meter, which scatters the light, changes with the
>   same weather." If TOWARD's slope is negative with its interval below nought only with OVER fitted beside it, that
>   is told as found by the second fit, with OVER's slope beside it; in made-up worlds with nothing over the meter
>   OVER came out +0.01 to +0.02 by the grid's clock alone.

### M2. Z4 as written is a coin toss; decide it by its interval, and make Z3, Z4 and Z6 void unless Z1 holds

With nothing put in (60 worlds of each of four kinds, mine): "TOWARD more negative than AWAY" held in 29, 32, 31 and
32 (yours: 45 of 80); dusk and dawn both negative in 17, 19, 14 and 17 (yours: 23 of 80); level 14 more negative in
29, 21, 38 and 28 (yours: 48 of 80). The sheet says these "say something only beside Z1", but only Z5 is written so.
The **interval** of TOWARD's slope less AWAY's, which `score.py` already prints, lay wholly below nought in 0, 0, 3
and 0 of 60 with nothing put in, and in 12 of 12 with -0.116 put in, in every kind of world and both ways of putting
it in. That is a line that can fail and is decided by what it names.

Z6 cannot be mended this way. The model's own two figures (-0.116 and -0.145) differ by little more than the Monte
Carlo error on the second (0.184 +- 0.029 magnitude is -0.145 +- 0.023 degree). With the same effect put in at both
levels my made-up files gave -0.1085 against -0.1100: failed by 0.0015. It is a toss either way.

**Put instead.**

> | Z3 | New units: dusks alone and dawns alone both give a negative slope (void unless Z1 holds) |
> | Z4 | New units: with TOWARD and AWAY fitted together, the interval of TOWARD's slope less AWAY's lies wholly below nought (void unless Z1 holds) |
> | Z6 | New units: at level 14 the slope is more negative than at level 12 (void unless Z1 holds) |

In `show`: `held(M['iv2diff_12'][1] < 0)` for Z4, and Z3, Z4 and Z6 inside the same `if b < 0 and hi < 0` that Z5 has.
In the paragraph over the table, in place of "So Z3, Z4 and Z6 say something only beside Z1": "So Z3, Z4 and Z6 are
void unless Z1 holds, and Z4 is decided by the interval of the difference, which missed nought in 3 of 240 of the
checker's worlds with nothing put in." For the odds see m12.

### M3. Z7 is not a second trial where it shares its months with Z1

The in-hand sample runs to October 2026 and the new sample is December 2025 to August 2026. Of the 12,509 in-hand
passages at level 12 with an anomaly, 2,695 fall in the new sample's eight months, under the same sky and the same
ozone as the new units; 9,000 lie before 1 December 2025 (14 units).

**Put instead**, in "The samples": "**In hand**: the sixteen, January 2024 to November 2025 (the months before the
new sample's; 9,000 passages at level 12). Lines Z7 and Z8. Their passages from December 2025 on are printed beside
the new units' and are no part of a line." In `score.measures`, after `load`:

```
if sample == 'inhand': q = t < 186710400.0; u, t, k, lv, d, a, la, lo = (z[q] for z in (u, t, k, lv, d, a, la, lo))   # before 1 December 2025
```

The interval widens by about a sixth. If you keep all the months, say in the sheet that a fifth of Z7's passages
share their sky with Z1.

### M4. Empty cells: the program drops more passages than the sheet says

The sheet: "a cell with no value is filled from the eight round it". The program fills only when three or more of the
eight have a value (`ozone.py` line 46), needs the cell on both days either side of the passage (line 62), and
`score.measures` keeps a passage only if TOWARD, AWAY and OVER all have a value (`s = ... & ~np.isnan(o_awy) &
~np.isnan(o_ovr)`), for every line, also those that name only TOWARD. In the three format days, after the fill:

| latitude | cells still empty | passages kept if six cell-days are needed | if only TOWARD's two |
|---|---|---|---|
| 0 to 30, north and south | 17 to 18 per cent (the gaps between orbits, about 6 cells wide) | about 3 in 10 | 7 in 10 |
| 30 to 45 north | 2 to 5 per cent | 8 in 10 | 9 in 10 |
| 45 to 60 north | 0 to 3 per cent | 9 in 10 | nearly all |

(The last two columns are my arithmetic from three days, not a count.) On 15 December the rows from 61.5 north up
are empty, so AWAY is lost in December for the northernmost units. In my made-up files (20 days missing, stripes,
one cell in a hundred empty) 10,762 of 12,509 passages were kept. Nothing here biases a slope; it thins the tropics
(29 of the 187 units are in or south of them) and it is unsaid.

**Put instead**, the lesser change, in "The ozone": "a cell with no value is filled from the mean of the eight round
it if three or more of them have one; a passage is used only if TOWARD, AWAY and OVER all have a value on the grids
of the days either side of it". The better change: `s = (lv == L) & ~np.isnan(o_tow)` for the slopes that name only
TOWARD (Z1, Z2, Z3, Z5, Z6), and the fuller mask only inside the fits that use AWAY or OVER; then the sheet says "a
passage is used in a line if the places that line names have a value".

### M5. The account of what is seen: two sentences are not so, and two things are missing

- "Their files of January to June 2026 have not been asked for." For 18 of the 187 that is not so: 75 of their
  monthly files of January to June 2026 are on this machine in the earlier twilight work's folders
  (`~/night/data/tw`, `tw2`, `tw3`, `tw4`), all six months for 7 units. In all, 23 of the 187 have files there, some
  from 2019 on. Whether their twilights were looked at then, only you can say.
- 48 of the 187 have their August 2026 file in the eclipse work's folder as well.
- The audit read more of the new units than "their passages of level 12": it printed each unit's mean depth in each
  of the two months and the spread of its depths, and the public table holds them. None of that is an anomaly against
  anything, but it is more than the sentence says.
- The in-hand result of S1 is now seen, by me and (when you have run it) by you.

**Put instead**, for the third item of "What I have seen":

> - **Of the 187 new units**: their files of December 2025 and August 2026 were fetched for the audit of places and
>   read there for their passages of level 12, from which each unit's place, its mean depth in each month and the
>   spread of its depths were printed; I have not looked at their anomalies. For 23 of them files from the earlier twilight work are on this
>   machine, among them 75 monthly files of January to June 2026 of 18 units; [say here what was looked at in them].
>   For 48 the August file was also read in the eclipse work, for the hours of the eclipse. The other files of
>   January to June 2026 have not been asked for.

and in `fetch_units.py`, before the request, copy a file that is already under `~/night/data/tw*` instead of fetching
it. If any of the 23 had its twilights studied before, print the slope with and without them.

### M6. The interval is a sixth too narrow when the ozone hangs together for more than a week

Your trial is right for worlds like yours: mine with your parameters gave a scatter of the slope of 0.0108, an
interval half-width of 0.0211 where the scatter asks 0.0212, and nought missed in 3 of 60. A yearly wave that differs
by latitude does no harm (0.0164 against 0.0166; 4 of 60): the running middles take it out. But:

| world (60 each, nothing put in) | scatter of the slope | half-width, blocks of 5 / 10 / 15 days | half-width the scatter asks | nought missed (5 / 10 / 15) |
|---|---|---|---|---|
| waves as yours | 0.0108 | 0.0211 / 0.0217 / 0.0213 | 0.0212 | 3 / 3 / 3 |
| longer waves, 3,000 to 12,000 km | 0.0117 | 0.0193 / 0.0206 / 0.0205 | 0.0229 | 5 / 5 / 4 |
| slower waves, 1 to 4 m/s | 0.0105 | 0.0169 / 0.0176 / 0.0190 | 0.0206 | 6 / 6 / 5 |

Sixty worlds fix a scatter only to about a tenth of itself, so the shortfall of a sixth stands at about twice its own
uncertainty. Meters sharing weather is handled rightly: a block is five calendar days of every meter together. Longer blocks help
little, and the new sample has too few days for them (243 days: 16 blocks of 15). Real ozone has both long and slow
waves in winter and spring.

**Put instead**, after "where a sound one would in about 4":

> In the checker's worlds with longer waves (3,000 to 12,000 km) or slower ones (1 to 4 m/s) the interval was about a
> sixth too narrow and missed nought in 5 and 6 of 60. A slope whose interval clears nought by less than a fifth of
> its half-width is told as "at the edge".

---

## Minor

- **m1. A rule in the program that the sheet does not give.** `passages.py` also asks that the Sun's depth at the
  passage be between 2 and 9 degrees at level 12 and between 4 and 11 at level 14. Add to "Clear twilights only":
  "and the Sun's depth is between 2 and 9 degrees (4 and 11 at level 14)".
- **m2. "Both are given"** is, in `tw.clear`, "neither is exactly 0". Say "both are given (neither is 0)".
- **m3. `ozone.Store` passes over a file it cannot read without a word** (`except Exception: pass`). My made-up file
  cut short vanished: "1085 daily grids" of 1,086. Put: `except Exception as e: print(f'NOT READ {os.path.basename(p)}: {e}')`.
- **m4. `score.show` prints no line as void when a sample has fewer than 200 passages**: it returns first
  (`if not lines or 'b12' not in M: return`). Print "Z1 to Z6: void (fewer than 200 passages)" before returning.
- **m5. Z5 sets a slope from fewer passages against the slope from all** (10,129 against 10,762 in my made-up files),
  and it can fail for a real effect: with -0.116 put in, "ten days later less than half" held in 12 of 12 in three
  kinds of world and in 7 of 12 where the waves were slow. Compare on the same passages; for its odds see m12.
- **m6. Your trial with a slope put in tests the sums and not the clock.** `score.measures` adds the slope to the
  anomaly from the program's own reading of the ozone. I put it into the depth itself from each world's true ozone at
  the true instant and place and made the anomalies afresh with `tw.anomalies`: found 103, 93, 89 and 105 per cent
  (waves as yours, longer, slower, yearly by latitude), the interval holding -0.116 in 12, 11, 7 and 11 of 12. Your
  way in my worlds: 90, 91, 95 and 92 per cent. Add to the sheet: "Put into the depth itself from a world's true
  ozone (the checker's trial), 89 to 105 per cent came back." The model's figure beside a found slope should be read
  with a tenth of play.
- **m7. The clear rule's cut sits in the thick of the passages**: 43 per cent of clear passages have the sky between
  15 and 20 degrees colder than the enclosure. Print, as description, the slope among passages 20 degrees colder or
  more.
- **m8. The meter's own temperature.** In hand, no ozone (`s60/temp60.out`; 11,903 passages): the twilight anomaly
  against the enclosure temperature's anomaly is -0.019 degree per 10 K (-0.031 to -0.007); dusks -0.029 (-0.042 to
  -0.016), dawns 0.000 (-0.017 to +0.017); against sky-less-enclosure +0.024 per 10 K (+0.011 to +0.036). The
  enclosure's anomaly scatters by 3.0 K, so this moves a twilight by some 0.006 degree. Even if the enclosure's
  temperature went with the ozone at r = 0.3 (a guess) it would give -0.01 degree per 100 DU, a tenth of the model's
  figure. Too small to make Z2 by itself, and Z3 would see it (dusks only). Print the ozone slope with the
  enclosure's temperature anomaly fitted beside, as description.
- **m9. TOWARD is the middle of a long path, and the clock is 13:20.** One cell of 1 degree stands for a path that
  is inside the ozone layer from about 60 to 290 km from the meter out to 860 to 1,100 km (Sun 5.2 degrees down).
  Say so in "Where": "... and crosses the ozone layer for some 400 to 500 km on either side of it". The grids' own
  headers give the satellite's crossing as 01:17 PM and 01:21 PM on two of the three format days (the third gives
  none). Ten minutes is nothing at the ozone's pace; "about 13:20 (I take 13:30)" would be exact.
- **m10. The model's figure.** See question 7 below: right as read, fair band, and three things left out to be named
  in the sheet.
- **m11. The servers.** See question 8 below: copy the 75 files already here; January to April would do.
- **m12. The odds, where I would differ** (they are yours). With M2 and M3 taken:

  | | yours | mine | why |
  |---|---|---|---|
  | Z1 | 60 / 35 / 5 | 55 / 40 / 5 | the air's density may take from it (M1); cloud toward the Sun may add (S1) |
  | Z2 | 45 / 50 / 5 | 40 / 55 / 5 | the same two, either way out of the band |
  | Z3 | 50 / 45 / 5 | 45 / 10 / 45 | void unless Z1; with -0.116 in, dusks and dawns each came out -0.10 to -0.13 in the mean |
  | Z4 | 60 / 35 / 5 | 40 / 15 / 45 | by its interval; real TOWARD and AWAY may go together more than in my worlds |
  | Z5 | 50 / 10 / 40 | 40 / 15 / 45 | m5 |
  | Z6 | 55 / 40 / 5 | 30 / 25 / 45 | a toss beside Z1 |
  | Z7 | 60 / 35 / 5 | 50 / 45 / 5 | fewer passages (M3) |
  | Z8 | 45 / 50 / 5 | 40 / 55 / 5 | as Z2 |
  | Z9 | | 30 / 20 / 50 | needs Z1 and enough watched passages |

---

## The eight questions, shortly

**1. The measure against the programs.** The clear rule, the running middle (15 days either side, 10 or more, the
passage left out), the count of far anomalies as 0.3, the pooled least squares and the blocks of five days are in the
programs as in the sheet; unsaid are m1, m2 and M4. Making the anomalies afresh from your table's depths gave an
anomaly again for 23,997 of 25,158 rows, r = 0.999 with yours. My harness gives your program's own figures on your
world of seed 7 (-0.0187, -0.0419 to +0.0040). The interval: M6. Made-up worlds (60 with nothing in, 12 and 12 with
-0.116 in; `s60/worlds_*.out`):

| world | ozone scatter at the passages; TOWARD with AWAY | nought missed, of 60 | found, your way | found, my way |
|---|---|---|---|---|
| waves as yours | 16.9 DU; r = +0.03 | 3 (1 below, 2 above) | -0.1049 (90 per cent) | -0.1198 (103) |
| longer | 19.6 DU; +0.60 | 5 (2, 3) | -0.1052 (91) | -0.1082 (93) |
| slower | 21.0 DU; -0.06 | 6 (2, 4) | -0.1106 (95) | -0.1037 (89) |
| yearly wave by latitude | 22.8 DU; +0.03 | 4 (2, 2) | -0.1070 (92) | -0.1219 (105) |

**2. The geometry and the clock.** Right, both. `tw.sun_altaz` against a Sun of my own: altitude within 0.0031
degree, azimuth within 0.0032 (754 instants near the horizon). At TOWARD the Sun's altitude is 0.000 (-0.002 to
+0.002) for 501 in-hand passages, and at AWAY the Sun is exactly twice as deep. With the Sun 5.2 degrees down the
Earth's shadow reaches 26.3 km over the meter; every ray that lights the air overhead has its lowest point 5.2
degrees of arc (578 km) toward the Sun, whatever its height; air at 35, 40, 45 and 50 km is lit by rays whose lowest
points are 8.6, 13.6, 18.6 and 23.6 km up, which are inside the layer between 15 and 30 km for up to 290 to 520 km
either side of that point. At 6.7 degrees: shadow to 43.8 km, lowest point 745 km off. Your claim stands; m9 gives
the length. The clock: in two of the three format files the largest step between neighbouring columns (latitudes 30
to 60) is between +179.5 and -179.5 (4.7 and 6.6 times the usual step); in the third it is the third largest. The
day is cut at the date line, so each cell holds the early afternoon of the file's date at its own longitude, and
`Store.at` is right for a dusk (some 4 to 7 hours after that day's grid), for a dawn (some 15 to 18 hours after the
day before's) and across the date line. The straight line in time did not shrink the slope in my
worlds.

**3. Made-up files.** 1,086 daily grids in NASA's text form (20 days missing, one file cut short, 4 DU of noise,
polar night, stripes between orbits, one cell in a hundred empty; `s60/files60.py`), given to `score.py inhand` as
the folder: 62 seconds. Nothing put in: slope +0.0094 (-0.0151 to +0.0328), Z7 failed, Z8 failed, as they should.
With -0.116 put into the depths from my world's true ozone and the table given as sample "new" (it is the in-hand
twilights under that name; no new unit is in it): -0.1100 (-0.1347 to -0.0861); Z1 to Z5 held (dusks -0.1188, dawns
-0.0974; toward -0.1077 against away +0.0245, interval of the difference -0.1608 to -0.1044; ten days later -0.0191);
Z6 failed (-0.1085 against -0.1100). The reader: on the three format files my own reader, which places each row by
its "lat =" label, agrees with `ozone.read_grid` in 64,800 of 64,800 cells each. The filling behaves as written
(M4); the cut-short file was dropped silently (m3).

**4. What could make Z1 hold with no ozone effect, and what could hide one.** Make: cloud where the sunlight grazes
(S1; no line catches it); thin cloud over the meter and the instrument's temperature (caught by Z4 by its interval,
and shown by the fit with OVER; m8 gives the temperature's size). Hide: the density of the air over the meter (M1);
the empty cells (M4; power, not bias); the running middle, which takes a tenth from a slow ozone wave (m6). "Ten
days later" is not enough of a control (end of S1). Better ones from the grids and files in the plan: Z4 by its
interval (M2), TOWARD with OVER (M1), the watcher (S1, Z9).

**5. Each line.** All can fail and are decided by what they name once M2 is taken. Z1, Z2, Z7, Z8: sound; Z7 and Z8
on the months before December 2025 (M3). Z3, Z4, Z6: void unless Z1; Z4 by its interval; Z6 is weak whatever is
done. Z5: m5. The odds: m12.

**6. The samples and what is seen.** M5.

**7. The model's figure.** -0.116 is what `out/model_o3.out` prints; its rounded figures give 0.153 / 1.31 = 0.117.
The Monte Carlo error is 0.010 in 0.153, a fifteenth. My own single-scattering reckoning (`s60/ss60.py`;
cross-sections from memory) gives 0.135 magnitude per 100 DU at 5.2 degrees and the same order by wavelength (575 nm
+0.33, 625 nm +0.32, against the model's +0.37 and +0.33); with the in-hand meters' own gradient between the two
levels (1.33 magnitudes a degree; they pass level 12 at 4.95 degrees and level 14 at 6.46 in the middle, not 5.2 and
6.7) that is -0.10 degree per 100 DU. The band of Z2 and Z8, a third to twice the figure, is fair for ozone's
absorption alone. What the model leaves out that matters most, in order: the air over the meter changing with the
same weather (M1; it could take a quarter to nearly all of the slope, or add to it); cloud and haze where the sunlight grazes (S1; the
model's lower air is clear); then, far behind, the height of the ozone that changes (50 DU put all at 15 km gives 93
per cent of 50 DU spread through the layer, 88 per cent at 6.7 degrees). Name the first two in "What the model
says".

**8. Privacy and manners.** Nothing in the plan publishes a place; both passage tables carry "NOT FOR PUBLISHING"
in their headers. With Z9, publish counts of watched passages only, no pair of meters and no distance between two.
NASA: about 1,070 files of some 200 kB (my made-up ones: 213 MB for 1,086) at one every two seconds is light; the
saved Ozone Watch page asks: "Please credit all material to "NASA Ozone Watch" unless otherwise noted", so the page
needs that credit; I found nothing there on automated fetching. The network's share: the audit's folder holds 858
files, 1.9 GB by my count (you wrote 1.2 GB). A further 1.7 GB the same day is not heavy for a file server at this
pace, but it is more than the question needs. I would (i) copy the 75 files already here; (ii) fetch January to
April only: that is where the ozone moves most from day to day in the north (general knowledge, not checked against
the record, which I may not open), it cuts the load by a third to about 1.1 GB, and with December and August in
hand it costs about a seventh of the interval; (iii) keep every unit, since Z9 needs meters near one another; (iv)
one file every three seconds, or two sittings. The files' licence line (ODbL 1.0) asks for attribution. I could
not read the share's own terms without the network.

---

## What I did not check

- The numbers in "What I have seen" from `dev1.py` and `dev2.py` (the yearly pattern, r = 0.3 to 0.7 between meters,
  0.06 against 0.05, r = 0.2 from evening to evening, 0.84 and 0.83 between the levels). Two I met on the way:
  anomaly against sky-less-enclosure r = +0.048 by my reading (yours +0.04), and a scatter of 0.131 degree with far
  anomalies counted as 0.3 (yours 0.12).
- `~/night/model/twimc.py` itself in this job; only `model_o3.py` and its output.
- `lit/scout-breath.md` (not read), so not the searcher's "0.09 to 0.14 magnitude per 100 DU" nor the claim that
  nobody has shown this before.
- How cloud goes with ozone, how ozone goes with the temperature aloft, and how far real ozone hangs together in
  space and time: all need the record. The figures I gave for them are guesses or memory and are marked so.
- The watcher test at level 14, at other distances than 150 and 300 km, and with any program but mine.
- `fetch_ozone.py` and `fetch_units.py` were read, not run. The servers' terms beyond the saved pages.
- Whether the sheet's sentences on the audit match the audit's page word for word.

## What is in my folder

`/home/agent1/night/check/s60/`: the programs `worlds60.py`, `blocks60.py`, `seam60.py`, `rd60.py`, `geo60.py`,
`temp60.py`, `ss60.py`, `files60.py`, `planted60.py`, `over60.py`, `watch60.py` and their `.out` files.
`s60/grids/` holds 213 MB of made-up grid files and can be removed. `s60/out/pass_new.csv` is the in-hand table with
a slope put in; it holds places and is not for publishing. Nothing of mine is running. I edited nothing of yours.
This report holds no place.
