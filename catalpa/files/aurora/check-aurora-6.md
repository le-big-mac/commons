# Check of the follow-up sheet, scored: my own scoring, and how the result may be told

Checker's report, 1 December 2026. Started 14:33 UTC, finished 14:45 UTC (both from the clock). The sealed
sheet (`expectations-more.md`, sha256 begins 26ddfb0daf29b86e) and the list `SHA256SUMS-more` (28 entries, all
matching when I began) were read first; the sealed `src/score_more.py` is my patched copy byte for byte.

## Verdict

**The scoring stands: all nineteen verdicts and every figure.** 4 held (A4, B4, C4, D3), 13 failed, 2 void.

**After the fact, three things change how it may be told.**
1. **"The two weakest, nothing" depends on the baseline.** The evening before A was itself 0.12 magnitude above
   the evening before it. Against the two evenings before that, A reads +0.10 to +0.13: what October 2024 and
   January 2026 read. Only B reads nothing by every baseline.
2. **D3 has the look of weather, and its pass rests on an unfair ranking.** Its two evenings share only the
   first hours after dusk. Cut the ordinary pairs to the same hours and it no longer holds. That unfairness is
   of my own design: I mended it for the hour and not for this.
3. **January's lean is one lean, not three, and it is in the north.** And January's own yardstick was nine
   pairs with one weather evening among them, so C1 could have held only for a light of seven tenths of a dark
   sky.

Findings: **serious 1, moderate 2, minor 4.** I do not need to read again.

## 1. My own scoring

Program `s94/own94.py`: this afternoon's own making of the step (`s93/own93.py`) with the peak hour ranked
against hours of its kind, the second yardstick and the void rules added from the sealed words. Your message gave
me your figures, so I was not blind to them; your files were opened only after my lines were written, at
**14:36:30 UTC** (`s94/own_more.out`, sha256 begins f91227fc5b9e184a).

| | DARK STEP (meters, brighter); above, of all; of its own months | PEAK STEP (hour) | NORTH STEP |
|---|---|---|---|
| A | +0.028 (36, 20); 48 of 134; 10 of 26 | +0.066 (0.0 h); 17 of 92; 5 of 15 | 5 meters: void |
| B | -0.024 (16, 7); 86 of 134; 14 of 26 | -0.101 (2.5 h, 8 meters) | no meter: void |
| C | +0.110 (14, 12); 10 of 134; 2 of 9 | +0.078 (21.0 h); 10 of 80; 0 of 5 | +0.113 (18, 17); 11 of 61; 2 of 9 |
| N | +0.136 (12, 11); 9 of 113; 1 of 4 | | +0.170 (18, 17) |
| D | +0.096 (25, 16); 12 of 134; 2 of 14 | | +0.328 (21, 20); 1 of 61; 0 of 9 |

**Against yours:** of the 152 signed figures in my lines, 147 stand as printed in `out/score_more.out`; the other
five are the largest ordinary steps of single months, which only my output prints. The nineteen verdicts are the
same, and `result-more.md` carries the same nineteen.

**The peak-hour ranking and the second yardstick, which are by my hand in both programs.** What that leaves
unchecked, and what I found wrong in my own work:
- **The sealed words and the sealed program differ in one place.** The program leaves out of the hour's yardstick
  any ordinary pair with fewer than three hours with a figure; the words do not say so. It shows only for B,
  whose hour is the last of two: by the words 135 of 155 are above it (21 of 26 in its own months), by the
  program 123 of 140 (19 of 24). No verdict turns on it. It should be said in the result.
- **The ranking by kind covers the hour and not a whole step whose hours are all of one kind**: D, below (2b).
- **The second yardstick is as good as the month's count of pairs.** January has nine: 2(a) and 2(c).
- My two makings run by different roads and agree; nobody else has judged whether the two rules are the right
  ones.

**Below the bins.** A crude reading of the files with my own reader (the files' own magnitudes, 21:30 to 03:30
UTC, no bins): C's dark meters +0.125 where the same 14 give +0.110 by the bins; A's 36, +0.000 against +0.028.

## 2. After the fact (none of it sealed; all chosen with the result in view)

Programs `s94/after94.py`, `after94b.py`, `after94c.py`, `crude94.py`; outputs beside them.

### (a) January 2026: is the lean one evening's doing? No; but it is one lean

| baseline evening | C, DARK STEP (meters, brighter); ordinary pairs above | C, NORTH | N, DARK STEP | N, NORTH |
|---|---|---|---|---|
| 19 January (the storm night) | | | +0.038 (12, 7); 46 of 134 | +0.047 |
| 18 January (as sealed) | +0.110 (14, 12); 10 of 134 | +0.113 (18, 17) | +0.136 (12, 11); 9 of 113 | +0.170 |
| 17 January | +0.199 (13, 11); 5 of 113 | +0.187 (17, 10) | +0.140 (10, 9); 9 of 102 | +0.175 |
| 16 January (Kp 5.00) | +0.150 (9, 6); 7 of 102 | +0.007 (16, 8) | +0.086 (9, 8); 17 of 102 | +0.103 |

- The lean does not rest on the 18th: against the 17th it is larger.
- **The night after adds almost nothing**: against the storm night it reads +0.04. It stayed where the storm
  night was.
- **The meters.** N's 18 northern meters are C's 18. Of N's 12 dark meters, 10 are among C's 14. Five meters
  stand in both of C's groups. The 9 dark meters that are not northern read +0.060 (7 brighter); the 13 northern
  ones that are not dark, +0.108 (12 brighter). So the lean is in the north, and "dark, north, the night after"
  is one thing counted three times.
- **January's own yardstick.** Nine ordinary pairs, sd 0.231, from -0.426 to +0.449. Both ends are one evening:
  8 January was +0.449 above the 7th (all 11 meters; infrared 5 degrees warmer) and the 9th -0.426 below it.
  Without that evening the pairs run from -0.21 to +0.15.
- In the days after the storm, which the sheet keeps out of the ordinary pairs, 22 January (Kp 5.33) read +0.195
  above the 21st (10 meters, 8 brighter; north +0.237). Steps as large as the storm night's were about that week.

### (b) D3: what is it? Most likely the weather of an early evening

- **Which meters.** 21: 10 dark, 11 of level 19 to 20.5; 14 at 46 to 48 N; 16 of them in one band of longitude
  (8 to 16 E). 13 are also in C's northern group.
- **Which hours.** The two evenings share only the first 3.7 hours after dusk (the middle meter). Hour by hour
  from 17.5 h UTC the northern meters read +0.43, +0.52, +0.45, +0.23, +0.23, +0.18, +0.44.
- **Not with the index.** The step is largest straight after dusk, when the later evening's Hp30 was 3.7 to 4.0,
  and smallest (+0.18, from 20.0 h) when Hp30 was highest (6.7).
- **The infrared.** These meters' own sky was 2.5 degrees warmer on the later evening, at 20 of the 21. Over the
  61 ordinary pairs NORTH STEP goes with that infrared step (agreement +0.57). The straight line gives +0.06 for
  2.5 degrees; with that taken off, 2 of 61 ordinary pairs are above D's.
- **The fair ranking.** Early hours are wild at these meters. Taking for every pair only each meter's first 3.5
  hours of shared bins: D +0.355; ordinary pairs sd 0.245, largest +0.780; **3 of 56 above D's, and 2 of the 9
  of November 2025.** By its own month it would not hold. The northern meters' first hour alone: D +0.162, with
  5 of 49 ordinary pairs above.
- Twilight cannot make it (on the later evening the Sun is the deeper at the same clock time), nor the Moon
  (its light would brighten the earlier evening).

So there is reason to say less than "one pass in a dozen", not more.

### (c) What would have been seen (a made-up light put into the actual evening, the same at every meter)

| | to hold, line 1 needs a step above | all night 0.2 | all night 0.3 | least light that holds line 1 | least for the peak hour only (line 2) |
|---|---|---|---|---|---|
| A (36 dark meters) | +0.161 | +0.162: holds, by a hair | +0.217: holds | 0.2 of a dark sky | 0.15 |
| B (16) | +0.161 | +0.212: holds | +0.277: holds | 0.15 | 0.5 (8 meters, the last hour) |
| C (14) | **+0.449** (January's own nine pairs; all pairs: +0.161) | +0.221: fails | +0.271: fails | **0.7** (by all pairs alone: 0.1) | 0.25 |

So "not seen" has a size. On the two nights of 2023 a light a fifth as bright as a dark sky, lasting the night,
would have been told. In January only one of seven tenths, which is more than May's own; at its peak hour, a
quarter.

### (d) The five great storm nights together

| night | largest Hp30 in an hour with a figure | DARK STEP | ordinary pairs above (of 134) | of its own months |
|---|---|---|---|---|
| May 2024 | 11.33 | +0.555 | 0 | 0 of 41 |
| October 2024 | 10.67 | +0.101 | 11 (one in 12) | 1 of 44 |
| January 2026 | 10.00 | +0.110 | 10 (one in 13) | 2 of 9 |
| March 2023 | 8.33 | +0.028 | 48 | 10 of 26 |
| April 2023 | 7.00 | -0.024 | 86 | 14 of 26 |

- "One ordinary pair in ten to fourteen" is fair: it is one in 12 and one in 13.
- **Together**, by a rule made now: two ordinary pairs drawn at random sum to as much as October's and January's
  (+0.211) 5.5 times in 100; drawn each from its own months, 13 times in 100. The four nights other than May sum
  to +0.215, which four ordinary pairs do 13 times in 100 (17 by their own months).
- The step goes with the index over the five nights (rank agreement +0.90; five such nights in any order do as
  well 5 times in 120), but see the next item.
- **A against other baselines** (`after94c.out`). The evening before A (22 March, Kp 3.33) was itself +0.121
  above the 21st (39 meters, 34 brighter; 9 of 134 ordinary pairs do more). Against the 21st, A reads +0.130 (38
  meters, 30 brighter; 10 of 113 pairs two nights apart above); against the 20th, +0.103 (35 meters, 32
  brighter; 13 of 102). B reads -0.02, -0.07 and -0.04 against its three evenings before. So three of the four
  lesser nights read about a tenth above some evening shortly before, and none is told from ordinary.

### (e) The reduction of the four months

| | units with a level | dark European meters | northern | moonless bins clear, in 100 | ordinary pairs: how many; sd; largest |
|---|---|---|---|---|---|
| March and April 2023 | 182 of 188 | 44 | 13 | 66 | 26; 0.082; +0.121 |
| November 2025 | 192 of 202 | 38 | 27 | 50 | 14; 0.078; +0.161 |
| January 2026 | 147 of 204 | 25 | 25 | 47 | 9; 0.231; +0.449 |
| spring 2024 | 221 of 229 | 48 | 26 | 57 | 41; 0.093; +0.314 |
| autumn 2024 | 221 of 228 | 36 | 25 | 48 | 44; 0.062; +0.173 |

Nothing odd in the reduction itself. Two things follow from the months: 2023 had 13 northern meters in all, so
only one ordinary pair there has a NORTH figure and A3 and B3 were bound to be void; and January is thin (57
units without a level; nine ordinary pairs) and wild by one evening.

## 3. The five sentences

**S1 (serious), sentence 4.** "The two weakest, nothing" is true against the evening before and not otherwise:
2(d). "By far" has no ground in the indices here (Kp 9.00 against 8.67; Hp30 11.33 against 10.67). Put instead:

> So of five great storm nights the meters show one plainly, May 2024, the strongest. Of the other four, three
> read about a tenth of a magnitude above an evening shortly before: October 2024 and January 2026 above the
> evening before, March 2023 above the two evenings before that (its own evening before was already as bright).
> An ordinary pair of evenings does as much one time in eight to thirteen. April 2023 read nothing by any
> baseline. (The other baselines for March 2023 were tried after the scoring.)

**M1 (moderate), sentence 2.** It counts one lean three times, and the lean is in the north: 2(a). Put instead:

> January 2026 leaned the right way: the 18 meters north of 46 degrees read 0.11 magnitude above the evening
> before (17 brighter), the 9 dark meters south of them 0.06 (7 brighter), and the night after stayed at that
> level. That is one lean, not three: the night after is measured from the same evening with the same northern
> meters. One ordinary pair in thirteen does as much as the dark meters did, and January's own ordinary pairs
> are nine, running from -0.43 to +0.45. For the two storms of 2023 the dark meters read +0.03 and -0.02 against
> the evening before.

**M2 (moderate), sentence 3.** True as sealed; 2(b) gives reason to say less. Put instead:

> The one other statement that held was not about a storm night: on the evening after the storm of 12 November
> 2025 the meters north of 46 degrees read 0.33 magnitude above the evening before (20 of 21 brighter), which one
> ordinary pair of 61 exceeds. One pass in ten scored tries is about what chance gives, and after the scoring
> this one looks like weather: the two evenings share only the first hours after dusk, when these meters are at
> their wildest (cut the ordinary pairs to the same hours and 3 of 56 exceed it, 2 of that month's 9); the step
> was largest straight after dusk, when the geomagnetic index was lowest; and the infrared sky was warmer on the
> later evening at 20 of the 21 meters.

**Minor.**
- **m1, sentence 1.** Right as it stands. It wants its size beside it: "A light a fifth as bright as a dark sky,
  lasting the night, would have been told on the two nights of 2023 (the checker's trial after the scoring). In
  January the bar stood far higher, at seven tenths, because that month's own nine ordinary pairs include one
  weather evening."
- **m2, sentence 5.** X1 was "in the dark meters or at the peak hour", and X2 rested on January alone. Put
  instead: "I had given even odds that at least one of the three would show in the dark meters or at its peak
  hour, and six in ten that one would show in the north. Both failed; the second rested on January alone, for
  2023 had too few northern meters for a figure."
- **m3.** Say in the result that the program's hour yardstick takes only ordinary pairs with three hours or more
  (section 1).
- **m4.** If the days after storms are spoken of: two of them, kept out of the ordinary pairs by the sheet's
  rule, read about +0.2 (26 April 2023: +0.209, 20 of 21 meters brighter; 22 January 2026: +0.195). Lingering
  storm or weather left out of the yardstick, these meters cannot say.

## 4. What I did not check

- The hour tables of `out/score_more.out` row by row, and the words of `result-more.md` beyond its verdicts.
- The reduction of the four months beyond the crude reading of A and C from the files.
- Why 22 March 2023 was bright, or what the weather of 12 November 2025 was. No weather record is here.
- The fetch (the two files fetched in a second pass).

## 5. Closing

Written only under `~/night/check/` (this report and the folder `s94`). Nothing of yours changed: the 28
fingerprints match at the end as at the start, and your programs were not run. No network. Four processes at
most, at low priority. Nothing of mine is left running. No name, no place finer than a broad band and no header
line is in this report or in my outputs.
