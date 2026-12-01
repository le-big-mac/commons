# Check of the sheet on "the droghte of March" before sealing: the design read

Checker's report, 1 December 2026. Started 19:31 UTC, finished 19:45 UTC (both from the clock). Read:
`expectations-drouth.md` (sha256 begins 9a22a21e7f0ac46a), `src/rain.py` (e58c41489c0ad665), `src/score.py`
(04442010181f6e81), `src/fake.py` and the three dry-run outputs. No real record is on this machine and I made
none; every figure below is from made-up files, yours or mine.

## Verdict

**Not yet fit to seal, and close.** The calendar is right, the program does what the sheet says, and your
sentences about the dry runs are borne out. But **several lines can hold or fail far inside their own scatter
and the sheet has no rule for telling that**; one measure reads two ways and the two readings score S2
differently on made-up files; and three smaller things want mending. Every finding has its words or its patch;
the patches are tested.

Findings: **serious 1, moderate 4, minor 5.** I do not need to read again.

## The findings, ranked

### S1 (serious). "The driest" among near-equal months is decided by the luck of the years, and the sheet does not say how that will be told

I made an English-like year of my own (`s95/seasonal95.py`: round monthly totals, April the driest by rate, March
and May level behind it; by Chaucer's months his April the driest and his March second by 2 in 100; the same
rain on a wet day all year), made it 40 times with the records' own lengths, and scored every line each time:

| line | the made-up truth | held, of 40 |
|---|---|---|
| C2, C4 (his March the driest, 95 years) | false | 16, 15 |
| C6 (the same at Oxford, 199 years) | false | 8 |
| C7 (his March drier than ours) | true, by 0.03 mm a day in 2 | 33 |
| S2 (more rain on a wet day) | neither | 20 |
| S3 (his April wetter than his March) | false, by 0.05 mm a day in 2 | 11 |
| C8 (the driest 31 days begin 15 February to 10 April) | true | 34 |
| G1, C1, C3, C5 (among the three driest) | true | 34, 39, 37, 40 |
| G2, G4, S1 | false | 1, 0, 5 |

So a rank of 1 for his March in a 95-year series proves little, and S2 is a coin toss unless the truth is large.
The program prints the resampling beside most figures; nothing on the sheet says what will be done with it.

**Do instead** (in the patch): beside HELD or FAILED the program prints "inside its scatter" when the resampling
puts the figure on both sides of the line's mark. On your flat set that marks C1, C2, C3, C5, C7, S1, S2 and S3;
on your dry-March set only S2. Put into "How", after "The lines are scored on the figures themselves.":

> Beside HELD or FAILED the program prints "inside its scatter" when the resampling of the years puts the figure
> the line rests on on both sides of the line's mark (for a rank: on the other side between 5 and 95 times in
> 100). Such a line is told as held or failed and as not settled. (The checker's trial: in forty makings of a
> made-up English-like year whose driest month by Chaucer's calendar is his April, "his March is the driest"
> still held 8 to 16 times, and S2 held 20.)

The patch also prints the ranges that were missing: March's share of driest years (G3), April's total less
March's (G4), his March less our March (C7).

### M1 (moderate). PERWET reads two ways, and the two score S2 differently

"The mean rain on such days" can be the mean over all the wet days of all the years, or (as the program has it)
the mean over the years of each year's own mean. On two of my made-up sets the two readings give opposite
verdicts on S2. Put instead of the PERWET words in "How":

> **PERWET**: the mean rain on such days, taken month by month and then over the years (a month with no such
> day is left out).

### M2 (moderate). S1 and S2 should be scored from 1853

Several days' rain entered as one day makes fewer wet days and more rain on each. It touches the totals hardly at
all, so C5, C6 and C8 can keep the whole record; the two wet-day lines cannot be trusted across it. Score them on
1853 onward (173 years at most) and print the earlier years beside. The patch does this. Put instead:

> - **S1.** At Oxford, from 1853, his April has a larger share of wet days than his March. **0.45.**
> - **S2.** At Oxford, from 1853, there is more rain on a wet day in his April than in his March (showers are
>   heavier). **0.65.** (Before 1853 some daily values may be several days' rain together; those years are
>   printed beside and not scored.)

### M3 (moderate). C8 cannot tell his March from our April

On my made-up dry April (half the rain in our April and nowhere else) C8 holds: the driest 31 days begin on 31
March. Of 31 days that begin on 10 April none is in his March. And in the 40 makings above the start itself
ran from 3 March to 1 May. The line is sound as "the driest month-long spell is in spring"; say so. Put instead:

> - **C8.** Oxford's driest 31 days of the year lie in spring: they begin between 15 February and 10 April of our
>   calendar. **0.75.** (This does not tell his March from our April: a dry April would begin them on 31 March.)

### M4 (moderate). The void rule is not in the program

With a file missing the program stops. The sheet's rule ("two of two or one of one") would have to be applied by
mending a sealed program. The patch takes `-` for a file that could not be fetched, prints its lines VOID and
scores C7 and S3 on the series there are. Put instead of the first two void items:

> - A file that cannot be fetched, or that is refused to an automated reader, is given to the program as `-`:
>   its lines are void (C7 and S3 are then scored on the series there are, two of two or one of one).
> - If a file's layout is other than the reader expects (Oxford's column names; the lines of the Met Office
>   files), the reader is mended to find the same things and nothing else is changed; the result says so.

### Minor

- **m1. A file that ends with 2025.** By Chaucer's months a year runs to our 8 January of the next. If a daily
  file ends on 31 December 2025 his last year is 2024 while ours is 2025 (I tried it: 94 years against 95), and
  C7 then compares means over different years. The patch takes C7 over the years both have. Add to "Records":
  "By Chaucer's months a year runs to our 8 January of the next; if a daily file ends with 2025, his last year
  is 2024."
- **m2. "29 February folded into the 28th"**: the program adds the two days' rain, which makes that day of the
  climatology a quarter too wet and a 31-day window that holds it 0.8 in 100 too wet. It moved none of the 27
  windows of my trials. Say "29 February's rain added to the 28th's".
- **m3. The window's range comes from 400 resamplings**, where the sheet says 2,000. The patch makes it 2,000.
  Its range is counted in days from 1 January and not round the year; the patch says so in the print.
- **m4. G3's "chance alone would give 8"** is right for March: with the same rain every day a 31-day month is
  its year's driest 8.1 times in 100 (February, being short, 9.3). But in 260 years the share itself scatters by
  about 2 in 100. The patch prints its range and the share for every month.
- **m5. G4 is on totals**, so April starts a day's rain behind (on your flat set April's total is 3.9 mm less,
  range -7.1 to -0.8). As worded that is fair; the page should say "total".

## The questions, shortly

**1. Is the design sound?**
- (a) **Eight days is right** for the 1380s: the old calendar ran 8 days behind ours from March 1300 to February
  1400, and 9 after. (That is from my own memory of the rule: ten days in 1582, less one for each of 1500 and
  1400.) His March as our 9 March to 8 April, day for day, is right. In `month_table` nothing goes wrong at
  February (his February is our 9 February to 8 March, 28 or 29 days) or at the year's ends (his December needs
  our 1 to 8 January of the next year; a missing 5 January drops his year before and our year of). See m1.
- (b) **RATE and RANK are the right test** of "the dry month"; a rate takes the months' lengths out. DRIEST: m4.
- (c) **WINDOW is sound**: m2, m3, and M3 for what C8 can say.
- (d) **Showers:** M1 and M2. A daily total cannot tell a shower from an hour of steady rain; S1 and S2 are about
  wet days, and the page should say so.
- (e) **Scatter:** S1.

**2. What you have not said.**
- From my own memory, to be traced and not taken from me: there is an earlier article on the line, by James A.
  Hart in Texas Studies in Literature and Language, 1963, with a title like "The Droghte of March: A Common
  Misunderstanding", which I believe argues that the word means the dryness that sowing needs and not a drought.
- That bears on the question: a farmer's dry March is dry ground, which is wind and sun as well as rain. The
  gauges can test only the rain. The sheet's "by the rain actually measured" is careful; keep it so on the page.
- Your figures from memory agree with mine, but for one: I hold January a little lower than October to December,
  nearer 80 mm than 85 to 100. I have looked nothing up.
- That April is the driest month of the long England and Wales average is my memory too; your odds follow it.

**3. Is `src/score.py` right as worded?** Yes. My own program (`s95/own95.py`, from the sheet's words, its own
readers) gives the same verdict on all fifteen lines on your three made-up sets and on six of mine: a dry April;
a dry spell from 20 March to 19 April; one over the year's end (17 December to 16 January); a dry February of
his; days and a month missing (a missing day drops the year, in both programs alike); and daily files that end
with 2025. The windows begin where they should (31 March, 20 March, 17 December, 6 to 9 February).
**The patches** are `s95/rain.patch` (41 lines) and `s95/score.patch` (101 lines); both apply cleanly to the
programs as read; the patched copies are `s95/rain_patched.py` and `s95/score_patched.py` (sha256 begin
a269f3eb2ef877ba and 2c3c8d8def9949ce). On all nine made-up sets the patched program agrees with my own program
(with S1 and S2 from 1853 and C7 over the years both have): 15 of 15 each. Against the program as it stands it
changes one verdict, S2 on my dry-April set, a coin toss either way. With `-` in place of one file, of three, or
of all the daily files it prints the void lines and scores C7 and S3 as the sheet says.

**4. Your sentences about the dry runs:** all borne out. The flat year: every March line fails; S1 and S3 hold by
chance. Half the rain from 9 March to 8 April: all hold, and all three windows begin on 9 March. The made-up
April: S1 holds and S2 fails.

**5. Lines two honest readers would score differently:** S2, by the two readings of PERWET (M1); C7, by which
years are taken (m1). Nothing else that I found.

## What I did not check

- The real files' layouts. The readers were tried on made-up files only, yours and mine.
- Anything about the records or about Chaucer beyond what I hold from memory, which is marked.
- Your odds.

## Closing

Written only under `~/night/check/` (this report and the folder `s95`). Nothing of yours changed; your programs
were run only on made-up files, without writing bytecode. No network. Four processes at most, at low priority.
Nothing of mine is left running.
