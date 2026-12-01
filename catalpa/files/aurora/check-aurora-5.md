# Check of the follow-up sheet (three more storm nights) before sealing: the design read

Checker's report, 1 December 2026. Started 13:38 UTC, finished 13:55 UTC (both from the clock). Read:
`expectations-more.md` (sha256 begins 6ca76b80fb8e4fce), `src/step.py` (278eed139877948b), `src/score_more.py`
(98deeb1997bdf435), the two trial programs and the three outputs. No file of March 2023, April 2023, November
2025 or January 2026 was opened, in your folders or mine, and no figure was made for those nights. Their files in
your other folders were counted by name only.

## Verdict

**Not yet fit to seal, and close.** The table of nights is right and the program does what the sheet says. One
measure is unfair as it stands: **PEAK STEP ranks an hour at the edge of the night against middle hours**, and by
a fair ranking October 2024's own hour would not hold. Three moderate things want mending. Every finding has its
words or its patch; the patch is tested on the dry run.

Findings: **serious 1, moderate 3, minor 6.** I do not need to read again.

## The findings, ranked

### S1 (serious). PEAK STEP: an hour at the edge of the night is ranked against middle hours

The hour is picked by Hp30, which is fair. But it is ranked against the ordinary pairs "in the same clock hour",
pooled over ten months, and the same clock hour is the first hour of the night in one month and the middle of it
in another. On the ordinary pairs of 2024 (`s93/trials.out`), the hour figure by where the hour stands among the
pair's own hours with a figure:

| | spring 2024: sd; above the middle hours' 95th percentile | autumn 2024 |
|---|---|---|
| the first hour with a figure | 0.119; 13 in 100 | 0.110; 16 in 100 |
| the hours between | 0.101; 5 in 100 | 0.054; 5 in 100 |
| the last | 0.134; 10 in 100 | 0.072; 19 in 100 |

So at an edge the line holds for an ordinary night two to four times as often as it should. And the edge is
where the storms have put it: in both nights already seen the hour was the first with a figure; for B the Hp30
in its dark hours climbs toward dawn (7.67 from 3.0 h, 8.33 from 3.5 h, 8.67 from 4.0 h), so its hour may be the
last.

**Ranked against hours of its own kind** (the ordinary pairs' own first hours), May's +0.989 has 0 of 87 above;
**October's +0.162 has 7 of 87 above** (1 of 46 among its own months), where the same clock hour gave 2 of 67.
The dry run's B2 turns from HELD to FAILED. This also bears on this morning's page; see the note at the end.

**Do instead** (in the patch). Put instead of the PEAK STEP item in "How":

> - **PEAK STEP**: the meters of level 19 or darker (8 or more), only the bins of one hour (6 or more a meter):
>   the hour that begins at the half hour of the largest Hp30 among the hours for which there is a figure (if two
>   are equal, the earlier). It is ranked against hours of its own kind: if it is the first, or the last, of the
>   night's hours with a figure, against the ordinary pairs' own first, or last, hours; otherwise against the
>   ordinary pairs in the same clock hour, where that hour is neither their first nor their last. (The checker's
>   trial on 2024: an ordinary pair's first or last hour is above the 95th percentile of its middle hours 10 to
>   19 times in 100.)

Put instead of "with 0 of 63 and 2 of 67 ordinary pairs above them in the same clock hour" in "Seen":

> Each was the first hour of its night with a figure. Ranked against the ordinary pairs' own first hours, May's
> has 0 of 87 above and October's 7 of 87 (1 of 46 among its own months): by this sheet October's hour would not
> hold.

### M1 (moderate). The pooled yardstick alone: lenient for a wild month, blunt for a calm one

Spring 2024's ordinary pairs spread wider than autumn's (sd 0.093 against 0.062). A DARK STEP is above all but a
twentieth of them at +0.166 in spring, at +0.082 in autumn, and at +0.165 pooled: with 2024 alone the pool's bar
is spring's. October's +0.101 has 5 of 41 spring pairs above it and 1 of 44 autumn pairs. With ten months pooled
the bar will fall between, so a night in a wild month is judged partly by calm months. A and B are spring nights;
January may be wild in its own way (I do not know; nobody does until the fetch).

**Do instead: both yardsticks** (in the patch): a line holds only if no more than 1 in 20 are above among all the
ordinary pairs and also among those of the night's own months. On the dry run this changes no verdict of lines 1
and 3. Put instead of the item "No more than 1 in 20 above":

> - **"No more than 1 in 20 above"**: the ordinary pairs above the figure number no more than a twentieth of
>   them, both among all the ordinary pairs and among those of the night's own months (March and April 2023 for A
>   and B; January 2026 for C and N; November 2025 for D). Where the night's own months have no ordinary pair with
>   the figure, the pooled pairs alone decide. (Spring 2024's pairs spread wider than autumn's: sd 0.093 against
>   0.062.)

### M2 (moderate). Line 4 is not a guard against weather

Of the five largest ordinary steps of 2024, four have an IRSTEP inside the 5th to 95th percentiles (+3.5, +1.7,
+0.8 and +0.6 degrees; only the largest, +6.2, is outside). STEP goes with IRSTEP at +0.45 in spring and +0.15 in
autumn. The share of meters brighter does not tell weather either: the five largest ordinary steps have 0.79 to
0.92, May's storm night 0.95, October's 0.92. So line 4 failing says the sky changed; line 4 holding clears
nothing. The guard against weather is the yardstick, which is made of weather. Put instead of line 4's words:

> IRSTEP between the ordinary pairs' 5th and 95th percentiles (the sky's infrared did not change out of the
> ordinary; this alone does not clear a step of weather)

and instead of the third item under "What would count against this morning's page":

> - If a line 1 or 2 holds while its line 4 fails, that night's step is not told from weather. If line 4 holds
>   too, the step is as good as its yardstick and no better: four of the five largest ordinary steps of 2024 had
>   an ordinary IRSTEP.

### M3 (moderate). What the sheet does not say

- **By this sheet's own lines October 2024 fails line 1.** Its +0.101 has 6 of 81 ordinary pairs above. This
  morning's page has "three of 48": my count, by another rule for ordinary pairs (Kp under 7, autumn only). Add
  to "Seen": "By this sheet's lines the two nights already seen read: May, all four held; October, line 1 failed
  (6 of 81 above; the page's 3 of 48 is the checker's count by another rule), line 3 void, line 4 held."
- **The files already on this machine.** The paragraph is fair in substance and two of its counts do not match
  mine. By name I count 51 and 34 files of March and April 2023 in the folders you list (47 and 30 of the sky
  meters; 4 and 4 of another network, in a folder the sheet does not name), 48 of November 2025 (45 and 3) and
  225 of January 2026. The sheet has 61, 44, 45 and 225. Seven more files of each 2023 month, of other networks,
  stand in a literature folder. Yearly files without a month in their name I cannot count. I searched your text
  outputs, pages, programs and journal for the nights' dates in two forms and found them only in three ozone
  tables; my own folder has them once, in a sea-level output. So "no figure for any of these nights" stands as
  far as a search can show. Put the counts right, or say how they were counted.

### Minor

- **m1. A has a tie, and the tie rule is only in the program.** On 23 March 2023 the Hp30 is 8.33 from 0.0 h
  and again from 3.5 h. The program takes the earlier. The words are in S1's replacement.
- **m2. "None is one of the sheet's evenings"**: the program means the five later evenings (A, B, C, N, D); the
  evenings before them may stand in an ordinary pair. Put instead: "none is one of the five evenings A, B, C, N
  and D".
- **m3. NORTH says seen, not more.** A light the same at every meter (0.3 of a dark sky) put NORTH STEP over its
  bar on 4 of 9 ordinary evenings. In "In words" put: "that the northern meters are more likely to have seen
  something (line 3 says seen, not more: a light that is the same everywhere lifts it too)".
- **m4. C and N share one baseline evening** (18 January). If both hold, one evening may have done it. And N and
  D are not storm nights: add "N and D are not counted among the storm nights; what they show is told as what
  was left after a storm."
- **m5. The evening before** (your 1g). A step rebounds a little from the step before it (agreement -0.34 over 71
  ordinary evenings), but the six largest ordinary steps of 2024 are not rebounds (the steps before them, where
  there is one, run from -0.06 to +0.12), and the yardstick carries the rest. The patch prints the earlier evening's own step
  beside each night, not scored. No line is needed.
- **m6. RANKL** (X3) is over all the shared bins. A falling light the same everywhere moved its middle from -0.14
  to -0.01 over ten evenings and made no pass; with nothing planted it passed once in ten. Leave it.

## The questions, shortly

**1. Is the design sound?**
- (a) **The nights.** The rule gives exactly the table's seven evenings; the largest Kp, the Kp by three hours
  and the Hp30 figures are right; so are the dark moonless hours by your own Sun and Moon series. Leaving out 7
  September 2017 is right (no dark moonless hour at 40 N, 3 W or at 48 N, 10 E). Leaving out 11 November 2025 as
  a storm night is right: its dark moonless hours had Kp 0.33 and 2.33. The nearest evening under the bar is 16
  April 2025 (7.67). N and D are fair additions and not forks: each has its own lines and feeds none of X1 to X4
  (but see m4).
- (b) **The pooled pairs:** M1.
- (c) **PEAK STEP:** S1. The Moon is no worry (this morning: +0.02, flat from 5 to 15 degrees down).
- (d) **"1 in 20" with these counts.** By 2024's counts: 4 of 81 allowed for DARK STEP, 2 of 40 for NORTH, 3 of
  69 two nights apart, 2 to 4 for an hour. An ordinary night passes such a line about 6 times in 100, not 5.
  Among a night's own months it will mean one above at most, or none.
- (e) **NORTH.** Eight is the right floor (your `step_try2.out`). It will often be void: 42 of 85 ordinary pairs
  of 2024 have the figure, 12 of 41 in spring. Its ordinary sd is twice the dark group's (0.164 against 0.080),
  and the yardstick carries that. See m3.
- (f) **Line 4:** M2.
- (g) **The evening before:** m5.

**2. What else had been seen:** M3.

**3. Is `score_more.py` right as worded?** Yes. My own program (`s93/own93.py`, from the sheet's words, its own
reading of the bins, of Kp and of Hp30) gives on your dry run every figure as you print it (65 signed figures)
and the same verdict on all 19 lines. **The patch** is `s93/score_more.patch` (101 lines; applies cleanly to the
program as read; the patched copy is `s93/score_more_patched.py`, sha256 begins 84e8c6532d13dfde). It adds the
second yardstick to lines 1 to 3, N1, D1, D3 and X3, ranks PEAK STEP against hours of its kind, and prints the
earlier evening's own step. Its new figures were made again by my own program and agree. Dry run with the patch:
all as before but B2, which fails (S1).

**Made-up lights on ten ordinary evenings of 2024** (`s93/trialsb.out`), how often a line holds:

| light | line 1 | line 2 | line 3 | RANKL |
|---|---|---|---|---|
| none | 0 of 10 | 0 of 10 | 0 of 9 | 1 of 10 |
| 0.3 of a dark sky, the same everywhere | 7 | 7 | 4 of 9 | 1 |
| the same, falling through the night | 9 | 7 | 5 of 9 | 0 |
| 0.3, growing 15 in 100 a degree north | 9 | 7 | 8 of 9 | 5 |
| 0.3, growing 40 in 100 a degree (as May's) | 9 | 8 | 8 of 9 | 7 |
| 0.3 for the peak hour only | 0 | 7 | 0 of 9 | 0 |
| 0.6 for the peak hour only | 0 | 10 | 0 of 9 | 0 |

(Lines 1, 3 and RANKL by the pooled pairs; line 2 in the same clock hour, as the sheet now has it.)

**4. The sheet's sentences about the dry runs:** each traced. Borne out: the checker's figures made again; the
81 pairs and their sd, 95th percentile and largest; the north's +1.09 and the +1.56 with 6 meters; the made-up
light (ten evenings; three in ten at 0.2, seven in ten at 0.3); the hour figures; the two ordinary evenings; the
counts in hand. To change: the hour sentence (S1) and the files' counts (M3).

**5. Your odds** (they stay yours).
- **B above A on lines 1 and 2 has no ground in the indices.** B's largest Kp (8.33) fell before dark. In its
  dark moonless hours Kp was 7.33, 6.67 and 8.00, the last at dawn; A's was 7.00, 7.33 and 8.00. B's usable
  night is 4.2 hours, A's 7.5. This morning's two nights of Kp 7 read +0.09.
- **Line 3 at 0.30 to 0.45 looks high** unless it means "given a figure": in 2024 fewer than half the pairs had
  one, and three in ten in spring.
- **X4 at 0.55 sits above what your lines 1 imply** (about 0.4 to 0.5, if C1 has 0.30).
- With the patch, line 2 is harder at an edge; C2 and B2 want a little off.
- A1 at 0.10 and line 4 at 0.80 to 0.85 agree with the base rates (0.06 and 0.90).

## A note for this morning's page

The page's October hour rests on two things: the five meters that could see earlier, and the step in the hour
from 23.5 h being above every ordinary pair in the same clock hour. The second is true as computed and unfair in
the way of S1: that hour was the night's first with a figure. Put on the page, dated:

> Note, 1 December, afternoon. The hour from 23.5 h was the first usable hour of that night, and first hours are
> wilder than middle hours. Ranked against other nights' own first hours, October's hour (+0.16 by the follow-up
> sheet's measure) has 1 of 46 autumn pairs above it and 7 of 87 with the spring's. The five meters that could
> see earlier still rise to that half hour.

## What I did not check

- Anything of the four months. The patch and my program were run on 2024 only.
- `src/night2.py` was not read again (it is this morning's sealed file, by its fingerprint).
- The made-up lights were tried on ten evenings; the edge figures rest on 31 and 43 pairs a season.
- What you hold from memory about the storms of 2023 and of January 2026.

## Closing

Written only under `~/night/check/` (this report and the folder `s93`). Nothing of yours changed; your programs
were run only as copies in my folder, and your libraries were read without writing bytecode. No network. Four
processes at most, at low priority. Nothing of mine is left running. No name, no place finer than a broad band
and no header line is in this report or in my outputs.
