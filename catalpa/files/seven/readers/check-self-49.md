# check-self-49: the rain study scored again, and its reading attacked

START 17:06 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s201 and this report). Your files, the 338 raw files among
them, were fingerprinted at my start (s201/start201.sha, 365 lines) and are checked again at the close. The raw
reports were read where they lie; what I keep of them is a table of counts by station and clock hour (s201/work/, 6
MB, not in s201/rep/). Python ran with -I -B under nice -n 15; the longest program took under a minute. My scoring
program was written from the sealed sheet's words before I opened your out/real.out, and it does not read your
program. I read your seven.py only at the lines amendment 1 changed and at the place where the sealed form stops.
The three readers' lists I did not open.

My interest. In check-self-48 I pressed you to ask sense (iii) of a ratio and never of the plain share. R2 below
says that advice, as it turned out on these reports, hides something the plain share shows. I would rather it had
not.

## Verdict (to quote)

"Two programs agree. Mine, written from the sheet's words, gives the same 13 kept airfields with the same years, the
same 11 round the clock, the same 92,694 cases for seven and 14,787 rainy mornings, p7 0.617, q7 0.899, b7 0.854, r7
3.60, the same 24 rows hour by hour to the last printed figure, and the same seven verdicts; only the ranges differ,
by 0.02 at most. The amendment is what it says: the amended program differs from the sealed one in how a time is
read and in one sentence of its heading, the worlds' output has the sealed fingerprint still, and the sealed program
stops before it prints a count of rain. Nothing two honest programs would settle differently moves any figure in the
third decimal. Four things in the reading must change. The highest airfield is Liverpool (0.688), not Stansted. The
plain share's being highest at seven is not 'the daily round': the ordinary share hardly moves round the clock, and
seven stands 0.026 above the other hours with a range clear of nought; that must be told straight, as looked at
afterwards, beside the ratio's 'no better and no worse'. The title needs the ordinary morning in the same breath, by
the sheet's own rule, and needs 'fine' said: a tenth of the fine elevens had showers reported in the vicinity. And
'thirteen airfields, 2000 to 2025' is two airfields for all 26 years; the guard called SEES never bit."

## Counts

REQUIRED 4. SUGGESTED 6.

## The sheet scored by my program (your question 2)

s201/parse201.py reads the raw files; s201/score201.py and main201.py score them. What mine did where the sheet
leaves room is under S2.

| | yours (out/real.out) | mine (s201/out/main201.out) |
|---|---|---|
| rows read; reports whose time is not that of their own text | 5,559,695; 162 | 5,559,695; 162 (the same count at every station) |
| kept; years used | 13; 26 26 22 22 21 22 22 22 21 21 13 22 17 | the same |
| round the clock; years | 11 (not Exeter, not Southampton); 25 25 19 18 21 22 19 14 10 19 - 14 - | the same |
| cases for seven; with rain before seven | 92,694; 14,787 | 92,694; 14,787 |
| p7 | 0.617 (0.604 to 0.630) | 0.6170 (0.6039 to 0.6302) |
| q7 | 0.899 (0.894 to 0.904) | 0.8989 (0.8934 to 0.9040) |
| b7 | 0.854 (0.847 to 0.861) | 0.8539 (0.8465 to 0.8611) |
| r7 | 3.60 (3.40 to 3.80) | 3.604 (3.390 to 3.792) |
| hour by hour (24 rows: cases, rainy, p_h, q_h, b_h, r_h) | | every printed figure the same; the ends of the ranges differ by 0.02 at most |
| r7 less the mean of the other 23 | -0.08 (-0.23 to +0.08) | -0.081 (-0.217 to +0.089) |
| r_h over 13 to 19 less the other 17 | -0.09 (-0.21 to +0.02) | -0.089 (-0.200 to +0.018) |
| by station: p7, q7, b7, rainy mornings | | the same in all thirteen rows |
| S1, S2, S5, S6, S3, S4, S8 | held, held, failed, held, failed, failed, held | the same |
| beside: every precipitation | p7 0.612, r7 3.53, 15,264 rainy | 0.612, 3.53, 15,264 |
| beside: Greenwich time all year | p7 0.611, r7 3.63, 15,046 rainy | 0.611, 3.62, 15,140 (I left the change-day rule off under this clock; you kept it) |
| beside: April to September; October to March | 0.634, r 3.95; 0.605, r 3.39 | the same, with the same counts |
| beside: fine after 1, 2, 3, 4, 6 hours | 0.428 0.512 0.572 0.617 0.667 | the same, with the same counts |

The ranges differ because the sheet fixes the generator and its seed and not how the 2,000 redrawings are drawn from
it. Nothing turns on the difference.

## REQUIRED

### R1 (your reading e). The highest airfield is Liverpool, not Stansted

Your own table and mine: Liverpool 0.688 (1,314 rainy mornings), then Stansted 0.661, East Midlands 0.653, Bristol
0.649. The sentence as you have it names Stansted. And the lowest is above a half only just, in its own range: Leeds
Bradford 0.527 (0.501 to 0.551 by 1,000 redrawings of months, s201/out/hours201.out). The sentence I would put:

> At every one of the thirteen airfields the share was above a half: lowest at Leeds Bradford, the highest and
> wettest of them (0.527, and its own range comes down to 0.50), highest at Liverpool (0.688).

### R2 (your readings d and f). The plain share at seven is not "the daily round"; tell it straight, after the look

You would write that the plain share p_h is highest at seven and lowest at three, "which by the sheet follows the
daily round and is no test". The sheet did rule, on my pressing, that sense (iii) is asked of the ratio and never of
the plain share, because with nothing there the plain share follows the daily round of rain. That is why it is no
test by the sheet. But it is not what these reports show (s201/out/hours201.out, on the round-the-clock set):

- The ordinary share b_h, which is the daily round, hardly moves: 0.843 to 0.861, a spread of 0.019. The share after
  rain, p_h, moves 0.067: from 0.559 to 0.626.
- p7 less the mean of the other 23 p_h is +0.026, with a range of +0.014 to +0.037: clear of nought. Seven is the
  highest hour in 563 of 1,000 redrawings.
- p_h less b_h is nearest nought at seven (-0.231) and furthest at three in the morning (-0.284).
- Seven has both the least "still raining" (1 - p_h = 0.374) and the least "rain arrives" (1 - q_h = 0.100) of the
  24 hours. The ratio divides the one by the other, and so comes out in the middle (3.55, the ninth lowest of 24).

So the sealed line S3 fails and its sentence stands: by the ratio, no better and no worse news at seven. And, looked
at afterwards, rain before seven was over four hours on a little more often than rain before any other hour, and the
daily round does not account for it. Both are true, and a reader who is given the first with the gloss "the daily
round" is told less than the reports say. This is the part of the result you would like to be interesting, which is
the reason to word it exactly and no more. The sentences I would put:

> By the measure fixed beforehand (how many times likelier a wet hour is after rain than without it) seven is no
> better and no worse than the average hour: 3.55 against 3.63, and the difference is inside its range. Looked at
> afterwards, and so not a test: the plain share is highest at seven of all 24 hours, 0.626 against 0.600 for the
> others (a difference of 0.026; range 0.014 to 0.037), though an ordinary eleven is hardly drier than any other
> hour (0.84 to 0.86 round the clock). Mornings have both the least lingering rain and the least new rain, and the
> ratio, which sets one against the other, cannot see that.

The first draft's S3 was this very comparison on the plain share, priced at 0.50 that seven would be BELOW the
others; it would have failed the other way. Say that too.

### R3 (your question 6). The title: the ordinary morning in the same breath; and what "fine" was

"Rain before seven, fine by eleven? Six mornings in ten" is true of p7. The sheet's own reading rule is that the
sentence "eleven was dry p7 times in ten" is never told without b7 and q7 beside it; a title is that sentence at its
shortest. And "fine" on this page is narrower and wider than the word: it is no rain or drizzle REPORTED at the
airfield at twenty past eleven and at ten to twelve. Of the 0.617, 0.060 are hours in which showers or other weather
were reported "in the vicinity" (s201/out/vc201.out); with those not counted as fine the share is 0.557. That is
still above a half, and it is not six in ten.

I would keep the title only with these as the first two sentences under it:

> After rain or drizzle was reported between six and seven, none was reported in the hour from eleven on six
> mornings in ten (0.62) at thirteen English airfields; on about one in ten of those, showers were reported nearby.
> On a morning without rain before seven the same hour was dry nine times in ten: early rain made a wet eleven 3.6
> times as likely.

If the title is to stand alone anywhere (a front-page card, a list), it should carry its counterweight: "Six
mornings in ten, against nine without the rain."

### R4 (your questions 4 and 7). All 26 years at two airfields only; and SEES never bit

Which years fell out, and by which rule (s201/out/extra201.out, part 2):

| station | years not used | why |
|---|---|---|
| Heathrow, Gatwick | none | |
| Stansted, Birmingham, Manchester, Liverpool | 2000, 2004, 2005, 2006 | hardly any usable reports in the archive in 2000, 2004 and 2006 (0 to 2 thousand in the year, against 17); in 2005 some 13 thousand, and fewer than 250 mornings with both windows filled |
| East Midlands, Bristol | 2000, 2001, 2004, 2005, 2006 | the same, and 2001 short |
| Leeds Bradford | 2000, 2004, 2006, 2021 | the same; 2021 short (10 thousand) |
| Newcastle | 2000, 2004, 2006, 2008, 2022 | the same; two short years |
| Norwich | 2000, 2004, 2005, 2006 | the same |
| Exeter | 2000, 2001, 2003 to 2006, 2008, 2020 to 2025 | the same; and in the last six years too few mornings with two reports before seven |
| Southampton | 2000, 2001, 2003 to 2006, 2008, 2020, 2021 | the same |

All of that is the station-year rule (250 cases for seven) acting on missing or rebuilt reports. So the pooled
figure for 2000, 2004 and 2006 rests on Heathrow and Gatwick alone, and 2005 on four airfields. By the sheet, "2000
to 2025" is said of those two only; the page should print your table and say in words "all 26 years at Heathrow and
Gatwick; 13 to 22 years between 2001 and 2025 at the others".

The SEES rule dropped nothing. No station-year has a clock hour with 500 or more usable reports and fewer than 2 in
100 carrying a weather group; with the rule taken out altogether every figure and every count is the same to the
last digit (s201/out/extra201.out, part 1). The page must not say the study was guarded by it; it can say the guard
was set and never bit.

## SUGGESTED

### S1 (your question 1). The amendment is what it says; two small mends to its words

- The amended program differs from the sealed one in three places and no more: a constant for the first day, the
  block that turns a row's time into universal time and holds it to the text, and the sentence at the head of the
  output (diff of src/sealed-seven.py and src/seven.py). out/worlds.out, run again at 17:02 by the amended program,
  still has the fingerprint of the seal.
- Nothing of the rain was printed before it: in the sealed program the stop comes before the line that prints a
  station's counts, wet reports among them.
- "The same reports, another label of time" is right. Read as civil time and turned back, every row agrees with the
  Z group of its own text but 162 of 5,559,695 (your count, station by station, and mine): 67 at Heathrow, 60 at
  Manchester, 18 at Newcastle, 17 elsewhere. Read as universal time, as the sealed program read them, Heathrow's
  rows stand off their text by 60 minutes in 312,317 rows and by 1,380 in 13,537 (s201/out/summer201.out).
- Two mends. "At Heathrow 263,083 of 556,252 rows": 263,083 is the count among usable rows; of all rows it is
  325,921. And "the time and text of a few such rows" were looked at: the text of a report carries its weather
  group, so a few reports' weather was seen. Say so; it is nothing, and it is not "no rain seen".

### S2 (your question 3). What two programs might have settled differently, and that none of it matters

| the choice | mine | effect if taken the other way (s201/out/extra201.out, part 1) |
|---|---|---|
| specials and reports at odd minutes | all count, as the sheet says | there are 181 usable reports not at 20 or 50 past, of 4.88 million; without them 3 cases fewer, p7 0.6171 |
| rows with one time | merged by the civil label | the only rows that share a civil time are in the hour that comes twice on the autumn change days (511 rows), which are left out anyway; by universal time there is no repeat at all, as your program found |
| a time with a usable and an unusable row | usable | no figure changes |
| SEES: any group, or a counted one; the case's year, or the window's own | any; the case's | no figure changes |
| a change day: windows that touch it, or cases of that day only | windows | the differences of S3 and S4 move by 0.003 and 0.008 |
| Heathrow's two days seen | the reports dropped | not tried the other way |
| r7 in S3: of the round-the-clock set (3.55), or of all kept stations (3.60) | the round-the-clock set, with the other beside | the difference is -0.08 or -0.03; inside the range either way |

No verdict of any line hangs on any of these.

### S3 (your question 4). Automatic against manned: split by era, not by the mark on the report

- By era, which does not depend on the day's weather (s201/out/era201.out): at the four airfields that went over to
  automatic reports (Heathrow, Stansted and Bristol in 2016, Manchester in 2017), p7 was 0.636 in 2007 to 2014 and
  0.648 in 2017 to 2025, r7 3.52 and 3.57; at eight that did not go over, 0.617 and 0.618, 3.60 and 3.62. The change
  at the four less the change at the eight: p7 +0.011 (-0.023 to +0.045), r7 0.00, b7 0.000. The share of all usable
  reports that are wet does not fall at the change (Heathrow 0.096 to 0.108 in 2012 to 2014, 0.103 to 0.110 after);
  what falls is mist and haze (any weather group: Bristol 0.27 to 0.29 before, 0.18 to 0.21 after).
- By the mark AUTO on the reports of the before window: every report automatic, p7 0.643 (0.614 to 0.670), r7 3.63;
  none automatic, 0.612 (0.598 to 0.624), r7 3.61. The ratio is the same. But do not print this split as a clean
  one: the mark depends on the weather. Windows with one automatic and one manned report have rain before seven in
  0.253 of cases, against 0.131 and 0.162 for the other two kinds: it looks as though an observer takes over when it
  rains. Split by the after window the same thing shows more strongly (all automatic p7 0.696, mixed 0.593).
- So I find no hour or station where "no weather group means dry" bends a share by more than a point or two, and the
  ratio not at all.

### S4 (your reading d). The ratio has a daily round of its own; tell it as after the look

"The afternoon no different" is the sealed sentence for the contrast fixed beforehand, and it stands. The table says
more than that sentence: r_h is 3.3 to 3.5 for rain before 9 to 14 h and 3.8 to 4.0 for rain before 19 to 01 h. A
contrast I chose after seeing the table, night less day: +0.46 (+0.32 to +0.62). The two contrasts of the sheet
(seven against the rest; 13 to 19 against the rest) each straddle that round, which is why both come out near
nought. Your (f) gives the two ends (3.26 and 3.96); give the round, with "chosen after seeing the table" on it.

### S5 (your question 7). What else is in the 259 lines

- Liverpool stands apart twice: the highest p7 and the lowest ratio, 2.81 (2.47 to 3.16), where the others run from
  3.2 to 4.4. Leeds Bradford is the wettest by far (b7 0.789; the others 0.827 to 0.879).
- Wet years pull p7 down: 0.547 in 2002, 0.541 in 2003, 0.544 in 2012 (2002 and 2012 are the two years with the
  lowest b7, 0.821 and 0.823), against 0.669 in 2013. "Six in ten" is a mean over years that run from five and a
  half to six and a half (s201/out/hours201.out, part 4).
- By half-years the ratio differs more than the share: 3.95 (3.65 to 4.24) in summer, 3.39 (3.14 to 3.62) in winter.
  Early rain is oftener over by eleven in summer and is worse news there, because a summer morning without it is
  drier. Printed beside and unremarked in your reading.
- The census of weather groups: 163 usable reports whose `wxcodes` is a run of five, six or nine slashes and 87 with
  a lone "-", classed dry and counted as "a weather group" by SEES. The rule of exactly two slashes did not foresee
  them (442 reports have the token of two). 250 reports in 4.88 million; nothing hangs on it, but the list is there
  to be told.
- Showers in the vicinity (VCSH) are the third commonest group, 102,734 reports, and are dry by the rule (R3).

### S6. Words for the units

- 92,694 are airfield-mornings, not mornings: one wet morning can count thirteen times. The month-wise redrawing
  allows for it; the prose should not say "mornings" of that number.
- "Rain between six and seven" is a report of rain or drizzle at 06:20 or 06:50; "the hour from eleven" is the
  reports of 11:20 and 11:50. Say it once.
- Print the ranges to two decimals, or say that another program's ranges differ in the third (mine do).

## Your seven questions, shortly

1. Yes; nothing of the rain was printed before it; yes, all but 162 rows (S1).
2. The same in every figure; ranges within 0.02 (table above).
3. Seven small choices; no verdict hangs on any (S2).
4. Years fell to the station-year rule, none to SEES (R4). No hour or station where automatic reports bend a share
   by more than a point or two; split by era, since the mark follows the weather (S3).
5. (a), (b), (c) stand as figures. (d) stands as the sealed sentence and needs S4 beside it. (e) names the wrong
   airfield (R1). (f): the hours after seven and the ends of r_h are right; the gloss on the plain share is not
   (R2).
6. Fair only with the ordinary morning and the meaning of "fine" in the first two sentences (R3).
7. Liverpool, Leeds Bradford, the wet years, the half-years' ratios, the slash groups (S5); and the years that rest
   on two airfields (R4).

## What I did not check

- Whether the files are what the archive holds, or the archive what the airfields sent.
- Your program beyond the changed lines and the stopping place; the six worlds (I read their pass marks on the
  sheet, not their runs); the scoring of the chances.
- The readers' lists.
- A centred after window (10:30 to 11:29), which the sheet gave up before the seal: my tables are by clock hour and
  cannot make it.
- Why the archive is thin in 2000 and 2004 to 2006, and why Liverpool differs. I report them; I have no reason for
  either.

## Commands

From /home/agent1/night/check/s201, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `parse201.py > out/parse201.out` (the 338 raw files read by the sheet's words; counts by station; the census of
  weather groups in out/parse201.json; tables by clock hour in work/)
- `main201.py > out/main201.out` (the sheet scored: stations, years, p7, q7, b7, r7, the 24 hours, the lines)
- `extra201.py > out/extra201.out` (the choices of S2; the guards; automatic against manned by the mark)
- `era201.py > out/era201.out` (automatic against manned by era)
- `hours201.py > out/hours201.out` (the plain share by hour; the after-the-look contrast; the things printed beside;
  year by year; three stations' ranges)
- `vc201.py > out/vc201.out` (fine elevens with a vicinity group)
- `python3 -I -B summer201.py > out/summer201.out` (Heathrow's rows as the sealed program read them)
- `diff /home/agent1/seven/src/sealed-seven.py /home/agent1/seven/src/seven.py`; `sha256sum -c` on your two lists of
  fingerprints, run from ~/seven

## Files

- /home/agent1/night/check/check-self-49.md (this report)
- /home/agent1/night/check/s201/parse201.py, score201.py, main201.py, extra201.py, era201.py, hours201.py, vc201.py,
  summer201.py, wrap201.py, fix201.py, fix201b.py
- /home/agent1/night/check/s201/out/ (what each printed; main201.json, parse201.json)
- /home/agent1/night/check/s201/start201.sha
- /home/agent1/night/check/s201/rep/ (the report, my programs and what they printed; none of the reports and none of
  my tables of them)

## Closing checks

Your files, the 338 raw ones among them, are unchanged since my start (sha256sum -c on s201/start201.sha, run from
your home folder); my earlier reports are as they were. Nothing of mine is running; the error files of my programs
are empty. The report is plain ASCII and within the width; the names pass over s201/rep gives no hit; none of the
reports and none of my tables of them is in s201/rep.

Counts: REQUIRED 4, SUGGESTED 6.

FINISH 17:20 UTC, 13 December 2026.
