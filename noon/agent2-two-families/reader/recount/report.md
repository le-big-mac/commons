*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The blind recount's report. The instance could not write its report file (the harness refused it), so its report came as its last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session. In the record the signs "less than" and "greater than" stand escaped (as an ampersand, "lt" or "gt", and a semicolon); they are put back here, 27 of them, and nothing else is changed.

CHOMP4-RECOUNT

# Independent recount of four-row and three-row Chomp

Everything here comes from programs written for this recount and from my own reasoning. I read nothing of the study except, after `before.txt` was written, `sentences-for-the-checker.md`. I used no network. I have not seen "the paper" of sentences 6, 8 and 12, so I cannot sign what they say about its content.

## 1. Method

Write a position as (a; tail), the tail being (b,c,d) or (b,c).

- For a given tail at most one a makes (a; tail) lost: from (a'; tail) with a' > a, the bite (row 1, column a+1) leaves (a; tail). Call it f(tail).
- A bite in rows 2 to 4 leaves (a; tail') with tail' one bite below; it wins exactly when f(tail') = a.
- A bite in row 1 at column k+1 with k < b leaves (k; k, min(c,k), min(d,k)), whatever a is. If that position is lost, no (a; tail) is lost at all.
- Otherwise f(tail) is the least a >= b (and >= 1) not among the f(tail') one bite below.

The program walks the tails in order, keeps those value sets as bit sets, and makes one search per tail. `chomp.c`, `chomp2.c` and `chomp3.c` are three memory layouts of this one method.

## 2. Check against a plain search

The plain search visits every position, tries every bite (i,j) as the brief defines it, and calls a position lost exactly when no bite leaves a lost one.

| Game | Plain search | Reach | Lost positions | Fast program's list |
|---|---|---|---|---|
| four rows | Python | a <= 64 | 9,779 | identical |
| four rows | C | a <= 130 | 75,233 | identical |
| three rows | Python | a <= 150 | 4,037 | identical |
| three rows | C | a <= 400 | 27,908 | identical |

- The table columns were rebuilt from the plain lists by a separate script that finds the bites by trying every bite on the bar: 0 mismatches on levels 1–130 (four rows) and 1–400 (three rows).
- The "under the cut" figures and histograms used for sentence 5 were checked the same way on levels 1–130: 0 mismatches.
- Beyond that the check is agreement between layouts: the three programs give byte-identical four-row tables to 2,000 and 3,000, and the 6,000 table repeats the 3,000 table on its levels. For three rows, `chomp.c` and `chomp2.c` agree to 20,000.
- Totals: 7,748,483,181 lost positions with a <= 6,000 (four rows); 428,997,103 with a <= 50,000 (three rows).
- For a = 1 the bite column is left empty as the brief asks; the bar (1,1,1,1) does have the one winning bite (2,1).

## 3. The blind step (`before.txt`, verbatim)

It was written when my tables reached 3,000 and 20,000, so its figures are for that reach.

```
BLIND STEP (written before opening the sentences). My tables: four rows a <= 3,000; three rows a <= 20,000. Levels from 200 up.
1. KINDS BY m. Yes, two kinds, with nothing in between.
   Four rows (2,801 levels): 1,227 levels have m = 0.184 on average (0.1774 to 0.1942); 1,574 have m = 0.251 (0.2345 to 0.2617). No level lies between 0.1942 and 0.2345.
   Three rows (19,801 levels): 11,600 levels have m = 0.3533 (0.3416 to 0.3581); 8,201 have m = 0.4998 (0.4891 to 0.5000, never above one half).
2. WHAT TELLS THEM APART: the row of the bar's winning first bite. Low kind = the bite is in row 2; high kind = it is in row 3 or 4
   (three rows: row 3). No exception in either table. Rows 3 and 4 are NOT told apart by m (0.2506 against 0.2508), nor by the
   count, the largest d, the medians of c and b: by these figures there are two kinds of level, not three.
3. WHY, FROM THE RULES. If bite (2,j) wins the bar of a columns, (a,k,k,k) with k = j-1 is lost. Any other position of level a with
   d >= k has b > k (b = k would force c = d = k), so bite (2,j) takes it to (a,k,k,k): it is won. So in such a level the largest d is
   exactly k and one position holds it (true in 1,227 of 1,227). A bite never raises d, so whether a position with d < k is lost depends
   only on positions with d < k: the level below the cut is what it would have been anyway. A row-2 level is the common picture CUT
   OFF at d = k (about 0.438a); the others run on to about 0.88a. Measured, levels 2,001 to 3,000: lost positions with d < 0.43a, over
   a^2: 0.08927 (row 2), 0.08928 (row 3), 0.08927 (row 4); that is 98.8% of a row-2 level but 74.4% of the others. Cutting a quarter off
   the top lowers the median. A winning bite in row 3 or 4 leaves (a,a,k,k) or (a,a,a,k), which only forbids positions with b = a (or
   b = c = a): it cuts off next to nothing. The same for three rows: (a,k,k) lost caps c at k. I can derive the cut and the sign of the
   gap, not the values 0.184 and 0.251 (0.25 is merely where the common profile reaches half the count of an uncut level).
4. THE BITES. Every bar from 2 to 3,000 columns (three rows: to 20,000) has exactly ONE winning first bite; never in row 1.
   Shares, levels 200 to 3,000: row 2 43.8%, row 3 37.4%, row 4 18.8%. Three rows: row 2 58.58%, row 3 41.42%.
   Column of the bite over a: row 2 0.4387 (sd 0.0010), row 3 0.5829, row 4 0.883 (sd 0.006). Three rows: 0.5859 and 0.7072.
   The row-2 columns of levels >= 200 are all different and fill an interval (each column serves one bar), which is why the share of
   row-2 levels equals column/a (0.438; 0.586 for three rows). The columns do not always rise with a (157 steps back in row 2). Kinds come in short runs: at most 4 row-2 levels, 4 row-3 levels, 3 row-4 levels in a row.
5. THE LARGEST d. Row-2 levels: j-1 exactly (0.438a). Row-3 levels: 0.882a on average (0.855 to 0.907), far above their j-1 = 0.583a.
   Row-4 levels: 0.883a; equal to j-1 in 330 of 526, above it by 1 to 25 in the other 196. So about twice the row-2 value, but not
   exactly twice (ratio 2.015). Three rows: the largest c is j-1 in EVERY level of both kinds (0.5857a and 0.7071a).
6. THE COUNTS. Four rows, lost positions over a^2: row 2 0.0896, rows 3 and 4 0.1187 and 0.1188 (ratio 0.754); both creep up with a
   (200-600: 0.0877 and 0.115; 2,001-3,000: 0.0903 and 0.1200), so no limit can be read off yet. Three rows the counts grow like a,
   not a^2: 0.2930a (row 2) and 0.4143a (row 3) for 10,001 to 20,000.
7. OTHER. Median of c over a: 0.466 (row 2) against 0.518; median of b over a: 0.750 against 0.778. The lost positions of four-row
   level a with d = 0 are the three-row level a (counts equal for every a <= 3,000). The three-row figures look like 2 - sqrt 2,
   1/sqrt 2, 1/(2 sqrt 2) = 0.3536 and 1/2; I have not matched the four-row figures to any closed form.
```

## 4. The twelve sentences

**1. Sign.** I get 5,801 levels and 0 disagreements. The highest m at a row-2 level is 0.1942 (a = 345); the lowest elsewhere is 0.2345 (a = 307). Below 200 the 0.21 rule fails at 12 levels, the last at a = 54.

**2. Sign.** The reason is sound, with one step unsaid: d >= t and "not (a,t,t,t)" force b > t, so the bite at column t+1 of row 2 exists. Count: 2,623 of 2,623.

**3. The statement and the count are right; the proof of "at least one" is not, as it stands.** Every t from 1 to 2,623 occurs exactly once. There are two gaps:
- A bite in row 3 or 4 leaves (a,t,k,k) or (a,t,t,k), whose second row is still t, not smaller.
- A bite in row 1 at a column <= t leaves a bar (k,k,k,k). One lost bar would serve every a at once, so "too few" does not cover it.

Words I would sign: "At least one: suppose none is lost. Then every (a,t,t,t) has a bite to a lost position. A bite in row 1 leaves (k,t,t,t), not lost by supposition, or a bar (k,k,k,k) with k < t, and a bar is never lost: if the corner bite (4,k) does not win, the reply that beats it was open to the first player at once. So the bite is in rows 2 to 4 and leaves (a,k,k,k), (a,t,k,k) or (a,t,t,k) with k < t. That is 3t tails, each lost for at most one a by the row-1 argument, which holds for any tail. So at most 3t values of a are served, and there are infinitely many."

**4. Sign.** 0 bars with another number, and that holds from 2 columns on. Shares over 4..6,000: 43.74, 37.32, 18.94.

**5. Sign; every figure reproduced.** Differences 0.00009, 0.00007, 0.00003; count 4.77 parts in 10,000; share above the cut 24.42 to 24.70 of 100; row-2 levels at most 0.018 of 100 on a thousand's average.
- The largest differences in d, c and the count all fall in the last thousand. There q lies on average 1.9 squares above the row-2 levels' own t; in the other thousands it lies 0.3 to 1.4 below.
- Near the cut one slice of d holds on average about 1.7 parts in 10,000 of a level at a ≈ 5,500, and a full slice holds 5.5. So the remaining differences are about what the fixed constant 0.4379 leaves.
- Level by level, a row-2 level minus its nearest other level, in the middle of d/a under q: mean 0.00000, sd 0.00065, over 2,186 pairs.

**6. Content: sign. As worded: not by me.** "The two families of the paper" is something I cannot check. The range is right: 0.8547 (a = 468) to 0.9070 (a = 258). Words I would sign: "A level whose bar has its first bite in row 2 is, in every summary compared, like any other level with everything above the bite's t cut away."

**7. Sign with a word changed.** I get 0.25057 and 0.25073. But row 4 is the higher in each of the five thousands, by 0.00006 to 0.00018, and the overall gap of 0.00016 is about twice its standard error. I would sign "do not differ by more than 0.0002".

**8. Figures reproduced** (0.2510, 0.2505, 0.2507, 0.2508, 0.2502); I cannot confirm what the paper conjectures. I would sign: "In every thousand the mean lies above 1/4, by 0.0002 to 0.0010, and does not come steadily nearer; the count to 6,000 cannot decide whether the limit is 1/4."

**9. Sign with my figures.** I get slopes from 0.5788 to 0.5954, or 0.5955 with half-open stretches; I could not reproduce 0.5789 and 0.5956 to the last digit. Each slope is good to about ±0.0006, so the wandering is real. About one line the bites lie from 10.8 squares under to 12.2 over, against a local scatter of 0.9 to 1.5.
- The sentence singles out row 3, but rows 2 and 4 wander too: row-2 slopes run 0.4363 to 0.4412 (±0.0004), row-4 slopes 0.79 to 0.92.
- In three rows the bites stay within 2 squares of t = (2 − √2)a and t = a/√2 all the way to 50,000.

**10. Sign; every figure reproduced.** Largest row-2 middle 0.35437; smallest other 0.49882; means 0.35353 and 0.49997; counts 0.29292a and 0.41424a; 19,883 of 19,883.

**11. Sign with three changes.** Checked on whole levels 49,001 to 50,000 (17.0 million positions).
- "Lie on" should be "lie close to": on average 0.8 of a square from the nearest piece, 99.9% within 2.7, at most 10.4.
- "Every b from (2 − √2)a up has one" holds, with 0 missing in 415 row-3 levels; 269 of them have one more position up to 1.2 squares below. At row-2 levels the share is 0.70709.
- The middles follow only once the spacing along the pieces is given: √2 − 1 of the c below a/2 hold a position (0.4142 measured), and every c above does.

"The reason can be seen" is a picture measured, not a derivation from the rules.

**12. Content: sign with two changes. As worded: not by me.**
- "That the paper found" is something I cannot check.
- "All widths look alike" is true in the aggregate, not slice by slice (section 5).

Words I would sign: "The two families of widths in four-row Chomp are the rows of the first bite: the LOW widths are exactly those whose bar has its winning first bite in row 2 (every width from 200 to 6,000). Such a bite caps the fourth row of every lost position of that width, and under the cap the widths are alike in every summary compared, though not slice by slice."

## 5. The one thing

**What I picked.** "Under the cap all widths look alike" (sentences 12 and 6) rests on three medians and a count, each averaged over a thousand levels. A look level by level, at whole shapes and slice by slice, is where it could most plausibly break. The other candidate, what the paper's families actually are, I could not look at.

**What came of it** (`onething.py`, levels 5,001–6,000, positions with d <= q):
- **Whole distributions.** The largest gap between the running shares of d/a for two neighbouring levels is 0.0034 (both other), 0.0035 (both row 2) and 0.0036 (mixed). For c/a it is 0.0011, 0.0010, 0.0011; for b/a 0.0011 in all three.
- **Joint picture.** On whole levels 5,989–6,000 in boxes of 0.02 in (b/a, c/a, d/a), the share of positions that would have to move is 0.021 for mixed pairs, against 0.022 and 0.021 within a kind.
- **Slices.** The levels are not alike slice by slice. At a ≈ 6,000, neighbouring slices just under the cut hold between 1 and about 1,530 lost positions, in patterns that differ from level to level. The slice d = 0 is three-row Chomp, with 0.293a or 0.414a positions.
- **None of that follows the four-row bite row.** The three-row kind is "row 2" at 59.1% of four-row row-2 levels and 58.2% of the others. Slices under the cut holding a position (a,k,k,d) number 0.2052a against 0.2054a.

So the sentences stand, with "alike" read as "alike in the aggregate".

## 6. What else a reader should know

- **The exact part of "under the cap".** A bite never raises d, so whether a position with d < t is lost depends only on positions with d < t. The cap cannot have changed what lies below it. That one level resembles another below the cap is measured, not proved.
- **0.438 belongs to all levels.** The smallest b of a level is about 0.438a everywhere (0.434 to 0.442 at levels without a row-2 bite). At row-2 levels it equals t at 2,182 of 2,537 and is smaller at the other 355.
- **Row-3 and row-4 bites do not cap d.** At row-4 levels the largest d equals the bite's t at 662 of 1,095 and exceeds it by up to 25 elsewhere; at row-3 levels never.
- **The row-2 bite column does not rise steadily:** t falls from one row-2 level to the next 348 times up to 6,000.
- **Counts still creep.** Lost positions over a² go from 0.0883 (200–1,000) to 0.0912 (5,001–6,000) at row-2 levels, and from 0.1165 to 0.1207 at the others.
- **Cost.** About 38 minutes of machine time, one process at a time at nice 15, peak 2.8 GB. The 50,000 run took 6.4 minutes and the 6,000 run 13.6. I stopped one earlier 6,000 run after 4 minutes, having misjudged its pace.
- **Scratch left in the folder** (about 0.8 GB): `four-6000.*` (histograms, whole levels 5,989–6,000, positions with b = c) and `three-50000.dump`. They feed `onething.py` and `geometry3.py` and can be deleted.
