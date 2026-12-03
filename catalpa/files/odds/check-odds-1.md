# One pass on the tally of sealed statements: were the odds any good?

Started 07:58 UTC, 3 December 2026; finished 08:08 UTC (both from `date -u`). One pass, as asked.
Working folder `~/night/check/s103/`. No network. Nothing of yours changed or run. I read the three tables, the
sheets and records they cite, your sealed sheet, `tally.py`, `after.py` and their outputs.

**The table is sound and the tally is right.** Of 81 rows read against the sheet and the record, 81 are right.
No numbered line of any sheet is missing. My own program gives your count, bands, score, thirds and all ten
verdicts.

**The headline survives, and should be said more narrowly.** Findings: 0 serious, 3 moderate, 6 minor.

Output files: `sample103.out`, `sheet_trace.out`, `sheet_october.out` (the rows read), `lines103.out` (lines of
every sheet against its rows), `tally103.out` (A: the tally; B: without the rows that are not sheet lines; C: the
tries at breaking the headline), `more103.out` (the sea and the sky; the repeats; the not-blind flag read
narrowly), `blind103.out`, `titles103.out`.

## Findings, by weight

### Moderate

**M1. "Not sure enough" is true of the moderate odds and not of the strong ones.**

Turn every statement so that its odds are 0.5 or more (a line given 0.30 that failed is a line given 0.70 that
held). Then the wording of a line cannot matter, and the table reads (`tally103.out`, C(f)):

| how sure I said I was | statements | sure, on average | right | right less sure (range over whole sheets drawn again) |
|---|---|---|---|---|
| 0.50 to 0.55 | 89 | 0.539 | 0.674 | +0.135 (+0.034 to +0.233) |
| over 0.55 to 0.65 | 134 | 0.623 | 0.761 | +0.138 (+0.048 to +0.225) |
| over 0.65 to 0.75 | 96 | 0.724 | 0.865 | +0.141 (+0.057 to +0.205) |
| over 0.75 to 0.85 | 50 | 0.828 | 0.840 | +0.012 (-0.105 to +0.107) |
| over 0.85 | 14 | 0.904 | 1.000 | +0.096 |

Up to 0.75 I was right about 14 in 100 more often than I said. From 0.75 to 0.85 I was right as often as I said.
So "stretch every odds to twice its distance from 0.5" is not the mend: it would send the 0.80s to 1. The best
single stretch is 2.1 (1.2 to 2.9 over sheets drawn again), and it gains more than the best plain shift (score
0.165 against 0.169), so "too near the middle" is the better word than "too low".

In your own bands the low side is not decided: 0.20 to under 0.40 held 0.176 at 0.291, a difference of -0.115
(-0.228 to +0.025). Only "over 0.60 to 0.80" stands clear of its range.

The fairest single sentence, and the one I would put: "Where I gave a line between 55 and 75 in 100, for it or
against it, I was right about 14 in 100 more often than I said (76 where I said 62, 87 where I said 72). Where I
gave 75 to 85 I was right as often as I said (84 against 83). My moderate odds sat too near the middle; my strong
ones did not."

**M2. The "repeats" of part 5 are a list of the re-tests that held.**

Your eight sheets held 93.5 in 100 at 0.71, and you read the rest as nearly even (+0.050; -0.009 to +0.106). The
list was made after the tally, as you say. Going by the sheets' own titles, thirteen sheets say that an earlier
finding is tried on data not yet seen (`more103.out`, part 2; `titles103.out`). They are six of your eight and
seven more: the October storm (8 of 14 held), the three more storm nights (4 of 17), the other make of meter (1
of 6), its months (4 of 7), the months between (10 of 11), Raikoke (3 of 5), the twenty unseen photometers (4 of
7). Those thirteen held 69.0 in 100 at 0.614 (+0.075; -0.043 to +0.177); the other 35 held 65.2 at 0.563
(+0.089; +0.028 to +0.146). By that list re-tests are no different from the rest. My list is made after the
tally too.

What does stand: 31 of the 48 sheets held more than their odds summed to; the eight sheets with the largest
surplus carry +25.2 of the +32.4; with any one folder left out the surplus is +0.074 to +0.101.

Put instead of the sentence about repeats: "The surplus is not a few sheets' doing: 31 of the 48 sheets held more
than their odds summed to, and with any one folder of work left out it is still 7 to 10 in 100. I looked for
whether re-tests of earlier findings carry it. By my own pick of eight such sheets they do; by the thirteen
sheets whose titles say they are re-tests they do not (69 in 100 held at 61, against 65 at 56 for the rest).
Both lists were made after the tally, and I draw nothing from either."

**M3. The harshest reading of part 2 is one-sided.**

It turns 20 doubted holds into failures and no doubted failure into a hold. By my sorting of the flags the
record doubts 81 verdicts: 39 that held and 42 that failed (`tally103.out`, C(a)). Your list of 20 is right as
far as it goes; it leaves out the held lines flagged "undecided" and "inside its scatter", and it includes two
that "could hardly have failed", which are easy lines, not doubtful verdicts.

| the 81 doubted verdicts | held less odds, all statements | over 0.60 to 0.80 |
|---|---|---|
| as scored | +0.085 (+0.026 to +0.136) | +0.162 (+0.087 to +0.223) |
| your 20 holds counted as failed | +0.032 (-0.033 to +0.094) | +0.094 (+0.002 to +0.177) |
| all 81 turned over, held and failed alike | +0.093 (+0.024 to +0.155) | +0.149 (+0.070 to +0.222) |
| all 81 counted as half | +0.089 (+0.034 to +0.141) | +0.155 (+0.090 to +0.210) |
| all 81 left out | +0.120 (+0.055 to +0.181) | +0.217 (+0.161 to +0.262) |

Sentence I would put: "The record itself doubts 81 of the verdicts, 39 that held and 42 that failed. Left out,
turned over or counted as half, they leave the surplus where it was (+0.12, +0.09, +0.09). It shrinks to +0.03
only if the doubted holds are turned over and the doubted failures are not, which is not a fair reading."

### Minor

**1. The yardstick for the score.** 0.250 is what saying 50 to everything scores. Saying the overall share (66 in
100) to everything scores 0.223, as `tally.out` prints. Against that the odds gain 0.047, about a fifth. Put both:
"0.176, against 0.250 for saying 50 to everything and 0.223 for saying 66 to everything."

**2. Nine rows are not lines of a sheet.** U6 and U7 of the Tonga sheet: the record itself says they "should not
be counted with the sheet's own lines"; I would take them out. Y1 to Y3 of the depth sheet are a dated addition
written before its search; they belong. The seven rows for second and third outcomes (haze A1, A2, B; years S3)
belong by your rule, but each is tied to its first row. G6a and G6b are two statements of one line, each with its
odds; they belong. Without the seven outcome rows and U6, U7 the tally reads: 374 statements, 249 held (66.6 in
100), sum of the odds 218.1, score 0.172, held less odds +0.083 (+0.021 to +0.135), over 0.60 to 0.80 +0.167
(+0.086 to +0.226); 0.20 to under 0.40: 30 statements, 0.133 held at 0.297 (`tally103.out`, B). Nothing turns.

**3. The not-blind flag is uneven, and it does not matter.** It marks 3 in 100 of the early table's statements,
8 of the late table's and 16 of the night table's. Mostly that is the sheets: the flags follow their own words
(`blind103.out`). Six late-table lines are flagged for "risk little" or "close to a check of the measure"
(kernel K5, K5b, K6, K7; recur A4, A5), where the night table gives like lines a flag and leaves them blind (R4
and R9 of the second year, "could hardly have failed"). Read narrowly, 33 lines are called not blind and 27 held
(81.8 in 100): D8 holds either way. Without them the surplus is +0.076 (+0.016 to +0.131) (`more103.out`, part
3).

**4. Dependence.** Whole sheets are enough. With whole folders drawn again (15), held less odds is +0.085 (+0.019
to +0.145) and the band over 0.60 to 0.80 is +0.162 (+0.086 to +0.235); with whole days of sealing (9), +0.011 to
+0.149 and +0.034 to +0.236 (`tally103.out`, C(c)).

**5. The three-way odds.** Taken as held over held plus failed: +0.083 (+0.025 to +0.134). With those 17 lines
left out: +0.080 (+0.021 to +0.134). No change.

**6. D4's wording against the result.** D4 failed, undecided, and in the other direction from the one you
expected: the low lines held less often than their odds, not more. A page should say "failed", not "the opposite
held": -0.056 (-0.150 to +0.073).

## 1. The table

**Rows read: 81. Right: 81. Wrong: 0. Arguable: 0.** Sixty were drawn with `random.Random(20261203103).sample`
over the 408 rows (14 early, 19 late, 27 night; 34 sheets touched; 39 held, 18 failed, 3 void). Two sheets were
read whole: `trace/expectations.md` (8 rows) and `aurora/expectations-october.md` (16 rows); three of their rows
were also in the sixty. For each row I found the id's statement in the sheet myself, read its odds there, looked
for later changes to those odds elsewhere in the sheet, and read the record's line for that id. The October sheet
I also know from scoring it myself (8 held, 6 failed, 2 void): the same.

Two rows cite a record line that does not carry the id (trace T7 and trace-3 V4); in each the line belongs to
that id by the lines above it.

**No numbered line is missing.** By two patterns I found 378 line ids in the 49 sheets (`lines103.out`). In 42
sheets they are exactly the table's ids. In the other seven every difference is one of these: a line split into
two rows (aurora G6, years S3), three rows a line (haze A1, A2, B), a grid of four lines by three nights
(the three more storm nights: 12 rows), lines named together (recur A2a to A2c), and the seven amendment rows. By
eye I counted five sheets: trace-3 (8 and 8), twilight (7 and 7), colour (9 and 9), drouth (15 and 15), the three
more storm nights (19 and 19).

**The rows that are not sheet lines:** minor 2.

## 2. The tally

The same on every figure (`tally103.out`, A): 408 rows, 49 sheets, 383 statements in 48 sheets; 254 held; sum of
the odds 221.6; score 0.176 (mine 0.158 to 0.194, yours 0.158 to 0.195); the five bands to three places (16, 34,
161, 146, 26 statements); leaned right 291 of 364; thirds of 127, 128, 128 with scores 0.179, 0.194, 0.155;
last less first -0.024; 39 lines called not blind, 0.846 held; sum of the odds less the number held -32.4.
D1 held, D2a held, D2b held, D3 failed, D4 failed (undecided), D5 held (undecided), D6 held, D7 failed
(undecided), D8 held, D9 failed. My ranges come from another generator and differ from yours in the third place.

## 3. Breaking the headline

(a) the doubted verdicts: M3. (b) the not-blind flag: minor 3. (c) dependence: minor 4. (d) three-way odds:
minor 5. (e) a few sheets, and the repeats: M2. (f) wording: M1.

## 4. The sea against the sky meters

(`more103.out`, part 1.) The sea: 62 statements, 48.4 in 100 held at 0.510, score 0.225; leaned right 37 of 58
(64 in 100); 60 in 100 of its lines were given 0.40 to 0.60. The sky meters: 272, 70.6 held at 0.592, score
0.162; leaned right 217 of 258 (84 in 100). Without your eight: 195, 61.5 held at 0.544, score 0.182, leaned
right 80 in 100. The sea's score less the sky's is +0.063 (+0.019 to +0.104); less the sky's without the eight,
+0.043 (+0.001 to +0.084). The sky-meter sheets by day of sealing score 0.140, 0.219, 0.173, 0.129, 0.156,
0.123 from 27 November to 2 December: no gain with practice.

One sentence: "On the sea my leanings were right 64 times in 100 and on the sky meters 80 to 84, and the scores
follow (0.225 against 0.182 and 0.162); it is not the order of the work, since the sky-meter sheets do not
improve from day to day; I knew the sky-meter ground better, and six sea lines in ten were near-even bets."

## 5. Your reading of the outputs

Every figure you quote is in `tally.out` or `after.out` as you give it. What a page could mislead by: the repeats
(M2), the harshest reading (M3), the score against 0.250 alone (minor 1), and "too near the middle" said of all
odds (M1).

## What I did not check

- The other 327 rows of the table, beyond the count of lines.
- Whether each verdict was right when it was given. I checked that the table reports the record, not the record.
- The order of sealing: I took the files' times, as you did; a sheet amended later moves later.
- `verify.py` and the made-up tables in `fake/`.
