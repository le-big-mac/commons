# check-self-61: the sealed barometer sheet scored by my own program, and the reading attacked

START 04:58 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my own folder s213 and this report. Your files were read as they are; the saved text
of FitzRoy's book and your outputs were read as text and nothing in them was run. One process at a time, one thread
(the three thread variables set to 1 before numpy), nice -n 15, Python with -I -B. I scored the thirteen lines
BEFORE opening your real.out; of real.json I took the size only and never read it; I have not read your board post.
Your after.out (made at 04:58, in the first minute of my read, and not on my list) I opened only after my own
after-looks A and B were made.

## My interest

I read this plan twice before its seal (check-self-59 and 60); the first-rain rule was asked for beside by me among
others, and three clauses of the sealed sheet are mine. So I have an interest in the sheet standing, and a checker's
interest in finding something. My reader of the glass had been set beside yours case by case before the seal (the
same in all 45,983 cases), so the agreement of the CLASSES today is no fresh evidence. What is fresh today: the
outcomes (the bout is new in my hands), the strata, the weights, the redrawings, the percentiles and the verdicts.

## Slips of my own in this job

- My first try at "one case for one weather system" (in attackA213: a case kept only if no kept case began in the 12
  hours before) keeps the EARLIEST case of each stretch and is one sample of a fifth of the cases. Its two figures
  (-0.35 and -0.05) stand in out/attackA213.out and should not be quoted. I replaced it by 300 drawings by lot and
  by a weighting with ranges (S1 below).
- A heading in out/attackB213.out says SHORT "has by its definition fallen 2 hPa in the last six hours". Not so: the
  SIGN lies within six hours, the top may be older; 4,967 of the 6,308 SHORT cases stand 2 hPa or more lower at the
  onset than six hours before.
- Section 1 says "before opening": true of your files, not of your message, which told me the sign and size of your
  chief figure. I say so there.
- In drafting R3 I wrote, before counting, that 753 of the 907 notices of two days or more were open cases. The
  count is 670; 753 is the number among all the LONG. Mended before the close (out/open213.out).

## Verdict (to quote)

I scored the sealed sheet by a program of my own, written from its words, before I opened the coordinator's scoring.
All thirteen verdicts are the same (L5 and L7 held, eleven failed, none void), every figure of sections (2) and (3)
is the same in every printed digit, and no line is NOT SETTLED. Every printed-beside table I made again came back
whole. By the sheet's own rule the rhyme is the wrong way round on these reports (LONG less SHORT -0.77 wet hours,
range -1.37 to -0.19; the bout and the three other readings agree), and the scoring machinery returns a planted
rhyme the right way round. But what is shown is narrower than "the rhyme is the wrong way round". It is shown for
the rain of the first day only (over 72 hours -0.26, range -1.39 to +0.90); for notices of one to two days (at two
days or more -0.02, range -1.16 to +1.10); for rain counted at each airfield it reaches (with every half-day counted
once -0.43, range -1.04 to +0.21); on the whole and in the winter half, not part by part. "No difference in the
summer half" may not be said, by the sheet's own rule.

Counts: REQUIRED 6, SUGGESTED 7.

## 1. My thirteen verdicts, written at 05:01 UTC, before your scoring was opened

(The words of this section are as I wrote them at 05:01; a copy as written is work/part1-as-written.md in my folder.
Only the lines have been re-flowed.)

Written at 05:01 UTC, 14 December 2026. At this minute I have not opened your real.out, your real.json or your board
post. I have read your message, which tells me some of your results (D_LS below nought and clear; -0.77; the north
wind; nine of eleven airfields); I cannot unread them, so "before opening" is true of your files and not of your
message. The program (score213.py) was written before I ran anything on the real pairing and ran once; its output is
out/score213-before-opening.out (sha256 prefix 7bf5e23b1eb5aa0e), unchanged since.

What is mine in it: my reading of the reports (the parse of check-self-59), my cases (the east sheet's 45,983), my
reader of the glass written from the sheet's words (the reader of check-self-60, whose rows agreed with yours in all
45,983 cases at 2 and at 3 hPa), my outcomes (w24 and the bout, from the sheet's words), my strata, my redrawings by
the sheet's two calls, numpy's percentiles at 2.5 and 97.5, the outer ends of the two ranges.

Classes: SHORT 6,308; MIDDLE 6,655; LONG 2,858; NOT FALLING 18,074; STALE 4,501; LATER 7,005; not known 582.

| figure | value | means | cases | by months | by years | THE RANGE |
|---|---|---|---|---|---|---|
| D_LS | -0.77 | 7.04, 7.81 | 2,858; 6,308 | -1.37 to -0.19 | -1.33 to -0.25 | -1.37 to -0.19 |
| D_MS | -0.56 | 8.02, 8.57 | 6,655; 6,308 | -0.85 to -0.24 | -0.88 to -0.24 | -0.88 to -0.24 |
| D_LM | -0.22 | 6.95, 7.17 | 2,858; 6,655 | -0.68 to +0.21 | -0.71 to +0.26 | -0.71 to +0.26 |
| D_FN | +3.02 | 8.23, 5.20 | 15,821; 18,074 | +2.83 to +3.22 | +2.78 to +3.26 | +2.78 to +3.26 |
| B_LS | -0.70 | 4.94, 5.63 | 2,858; 6,308 | -1.29 to -0.13 | -1.23 to -0.18 | -1.29 to -0.13 |
| D_wind | -0.71 | 6.97, 7.68 | 2,715; 6,087 | -1.27 to -0.19 | -1.17 to -0.31 | -1.27 to -0.19 |
| E_LS | -3.18 | 6.10, 9.28 | 2,858; 6,308 | -4.11 to -2.13 | -4.22 to -2.03 | -4.22 to -2.03 |
| E_LM | -1.01 | 6.51, 7.52 | 2,858; 6,655 | -1.46 to -0.55 | -1.52 to -0.49 | -1.52 to -0.49 |
| E_deep | +1.70 | 8.30, 6.60 | 2,733; 8,221 | +1.12 to +2.26 | +1.22 to +2.14 | +1.12 to +2.26 |
| D_LS, April to September | +0.06 | 6.46, 6.40 | 1,538; 2,023 | -0.85 to +0.87 | -0.91 to +0.96 | -0.91 to +0.96 |
| D_LS, October to March | -1.46 | 7.52, 8.98 | 1,320; 4,285 | -2.26 to -0.66 | -2.22 to -0.70 | -2.26 to -0.66 |
| D_LS, 3 hPa for every 2 | -1.02 | 7.34, 8.36 | 2,014; 5,028 | -1.63 to -0.34 | -1.63 to -0.45 | -1.63 to -0.34 |
| D_LS, time since the top | -1.18 | 7.29, 8.47 | 3,647; 3,194 | -1.79 to -0.52 | -1.66 to -0.69 | -1.79 to -0.52 |
| D_LS, every live falling case | -1.22 | 7.42, 8.64 | 7,496; 6,308 | -1.54 to -0.89 | -1.55 to -0.90 | -1.55 to -0.89 |

LONG less SHORT at one airfield (within half-year, dry time and quarter of the day; point values; LONG and SHORT
cases): Heathrow -1.86 (334, 695); Gatwick -1.50 (326, 672); Stansted +0.07 (254, 496); Birmingham +0.38 (267, 550);
East Midlands -1.47 (282, 585); Manchester -0.78 (265, 699); Liverpool -0.28 (254, 591); Leeds Bradford -1.00 (210,
524); Newcastle -0.63 (226, 558); Bristol -0.67 (268, 566); Norwich -0.95 (172, 372). Above nought at two of eleven.

| line | my verdict | the figure behind it |
|---|---|---|
| L1 | FAILED | D_LS -0.77, range -1.37 to -0.19 |
| L2 | FAILED | lower end of D_LS's range -1.37 |
| L3 | FAILED | D_MS -0.56, range -0.88 to -0.24 |
| L4 | FAILED | D_LM -0.22, range -0.71 to +0.26 |
| L5 | HELD | D_FN +3.02, range +2.78 to +3.26 |
| L6 | FAILED | E_LS -3.18, range -4.22 to -2.03 |
| L6b | FAILED | E_LM -1.01, range -1.52 to -0.49 |
| L7 | HELD | E_deep +1.70, range +1.12 to +2.26 |
| L8 | FAILED | B_LS -0.70, range -1.29 to -0.13 |
| L9 | FAILED | summer half +0.06 (-0.91 to +0.96); winter half -1.46 (-2.26 to -0.66) |
| L10 | FAILED | D_wind -0.71, range -1.27 to -0.19 |
| L11 | FAILED | above nought at 2 of the 11 airfields with 100 cases in each class |
| L12 | FAILED | -1.02 (-1.63 to -0.34); -1.18 (-1.79 to -0.52); -1.22 (-1.55 to -0.89) |

Held 2 of 13 (L5 and L7); none void. For the sheet's reading rules: D_LS is below nought and clear; B_LS is below
nought and clear; E_LS and E_LM are below nought and clear; D_LM is below nought and NOT clear; the range of D_LS is
not wholly under half an hour in size.

(The rest of this report is written after this point.)

## 2. Yours beside mine (real.out opened after section 1 was written and fingerprinted, 05:01)

Compared by program (comp213.py), number by number as printed: value, the two ends of the range, the two means, the
two counts and the number of strata with weight.

- Section (2): 9 figures printed, 9 mine; differing in any of the eight numbers: 0.
- Section (3): 14 figures printed, 14 mine; differing: 0. Verdicts: 13 and 13; lines on which we differ: none. L11:
  eleven airfields, the same names, values and counts.
- The three lines of weights (E_LS and E_LM by depth, E_deep by notice, with the shares of cases in strata that
  carry weight): the same in every printed digit; these I set side by side by eye, not by program.
- The counts of section (1), with the 762 open cases: the same (by eye).

No line is NOT SETTLED. We differ nowhere, so there is no "why" to give.

## 3. The printed-beside tables of section (4), made again

All by program, token by token against the print (out/comp213.out).

| table | what I made again | differing |
|---|---|---|
| (a) plain means by class and finer class of notice | 13 rows of five numbers | 0 |
| (b) each finer class less the class under 3 hours | 6 figures of eight numbers | 0 |
| (c) by notice and depth | 3 rows of four cells | 0 |
| (d) half-years, quarters of the wind, airfields, two halves of the record, three other strata | 22 figures | 0 |
| (d2) by dry time | 8 rows of three cells | 0 |
| (e) other onsets | 3 figures; cases 63,003, 31,799, 45,354 | 0 |
| (f) later rains; stale falls | 2 figures | 0 |
| (g) the rising glass | 7 rows and 1 figure | 0 |

All come back. Two things I had to find out to make them. In (d) the rows by quarter of the wind are within the
strata of D_LS (month of the year, dry time, 3-hour block), not those of D_wind; the print does not say which (R4
and S6). In (e) I took 5 usable reports in the 3 dry hours and 20 in the 12, by the proportion of the east sheet's
10 in 6; the counts of cases agree, so that is your rule too.

Your after.out, which the page is also likely to use. Made BEFORE I opened it: its four figures of LONG less SHORT
for hours 1 to 24, 25 to 48, 49 to 72 and 1 to 72, MIDDLE less SHORT and falling less NOT FALLING for hours 1 to 72,
the plain means of the first three spans, and the nine figures of its section (5); all the same in every printed
digit (by eye). Made after I opened it, by program (attackC213.py): its section (2), both rows; section (3), five
rows and two figures; section (4), fourteen figures; none differs. Not made again: the other rows of its section (1)
and the hour-by-hour table.

## 4. The reading attacked

Everything in this section and the next that is not a line of the sheet is an AFTER-LOOK: made with the result in
sight, by choices of mine, tried on no made-up world but for one shuffle. Ranges are made as the sheet makes them.
"Clear" is the sheet's word.

### REQUIRED

**R1. "In the summer half there is no difference" breaks the sheet's own rule.** The sheet: "A line that is not
clear is told with the largest size its range allows, never as 'no difference'." April to September: +0.06, range
-0.91 to +0.96. "The reversal is the winter half's" may stand, with its own figure: the winter half less the summer
half, reckoned together in each redrawing, is -1.52 (range -2.81 to -0.12), clear. By seasons it is the winter's
own: December to February -1.78 (-3.00 to -0.64); March to May -0.13 (-1.40 to +1.08); June to August -0.25 (-1.54
to +0.96); September to November -0.72 (-1.93 to +0.49).

> In the summer half these reports cannot tell: +0.06 of an hour, and anything from nine tenths of an hour fewer to
> an hour more is allowed. The reversal is the winter half's (-1.46; the two halves differ by 1.5 hours, range 0.1
> to 2.8), and within it chiefly December to February's.

**R2. "The wrong way round" is shown for the first day's rain only.** Both outcomes of the sheet end at hour 24, and
the sheet says so ("Not tested: ... anything beyond a day"). On the 41,762 cases with a usable report in each of the
72 hours after the onset (LONG 2,620, SHORT 5,746), LONG less SHORT in the strata of D_LS:

| span | all the year | October to March | April to September |
|---|---|---|---|
| hours 1 to 24 | -0.79 (-1.43 to -0.19) | -1.31 (-2.17 to -0.45) | -0.17 (-1.18 to +0.72) |
| hours 25 to 48 | +0.12 (-0.46 to +0.70) | | |
| hours 49 to 72 | +0.41 (-0.07 to +0.94) | | |
| hours 25 to 72 | +0.53 (-0.31 to +1.42) | +0.22 (-1.00 to +1.52) | +0.89 (-0.28 to +2.00) |
| hours 1 to 72 | -0.26 (-1.39 to +0.90) | -1.09 (-2.77 to +0.65) | +0.72 (-1.04 to +2.26) |

Two longer-running measures of the spell are not clear either: the last wet hour before the first 12 dry hours
running, among the 72: -1.44 (-3.21 to +0.38); before the first 24 dry hours running: -0.21 (-2.83 to +2.58).
FitzRoy's "long last" is about how long the altered weather lasts, and a long-foretold change would be a matter of
days. You mean to tell hours 25 to 72 as an after-look, and your after.out has the same figures as mine; my point is
that the headline itself must carry the limit, and may not be "the rhyme is the wrong way round" alone.

> Wrong way round for the rain of the first day (0.8 of an hour fewer after a long notice). Over three days these
> reports cannot tell which way it goes (-0.26 of some 16 wet hours; from 1.4 fewer to 0.9 more): on the second and
> third days the long-foretold rains have, if anything, more (+0.53; from 0.3 fewer to 1.4 more).

**R3. For notices of two days or more nothing is shown; LONG's reversal is that of notices of one to two days.**
Your table (a): the plain mean falls from 8.92 (under 3 hours) to 6.26 (36 to under 48) and rises again to 7.20 (48
hours or more, 907 cases). Your table (b), against the class under 3 hours: 48 hours or more -0.34 (-1.73 to +1.27).
Mine, against SHORT, in the strata of D_LS:

| notice | cases | less SHORT |
|---|---|---|
| 24 to under 36 hours | 1,332 | -0.90 (-1.51 to -0.25) |
| 36 to under 48 hours | 619 | -1.21 (-2.13 to -0.27) |
| 48 hours or more | 907 | -0.02 (-1.16 to +1.10) |

Of the 907, 670 are OPEN (the search was ended by the 72 hours: a fall three days old or more); LONG without its 753
open cases less SHORT is -0.92 (-1.53 to -0.34). And D_LM is not clear (-0.22; -0.71 to +0.26): the loss is shown
from a short notice to a middling one (D_MS) and from a short to a long, not from a middling to a long.

> "Long" here is a notice of a day or more, and what is shown is for notices of one to two days. For a notice of two
> days or more (907 rains) the reports cannot tell: -0.02 of an hour, an hour either way.

**R4. "No quarter of the wind is clear alone", and "north +1.7", are true only in the thin strata of the print.**
The rows of table (d) are within month of the year, dry time and 3-hour block (768 strata for one quarter's cases).
Within the strata that D_wind itself uses (half-year, dry time, 3-hour block) the same cases give:

| wind (LONG; SHORT cases) | as printed | in strata with weight, of 100 | D_wind's strata | in strata, of 100 |
|---|---|---|---|---|
| north (237; 237) | +1.71 (-1.70 to +5.37) | 19; 15 | +0.17 (-1.76 to +1.84) | 62; 36 |
| east (536; 753) | -1.39 (-4.00 to +1.43) | 32; 14 | -1.15 (-2.80 to +0.36) | 85; 28 |
| south (1,211; 4,010) | -0.66 (-1.52 to +0.09) | 56; 19 | -0.81 (-1.54 to -0.09) | 97; 36 |
| west (731; 1,087) | +0.07 (-0.85 to +1.04) | 41; 19 | -0.49 (-1.30 to +0.46) | 89; 34 |

The north's +1.71 rests on 45 or so of its 237 LONG cases. The sheet's rule: "a sentence about which of two things
is larger is tried under each choice of strata."

> By quarter of the wind the figure is below nought in the east, south and west and near nought in the north (+0.2,
> range -1.8 to +1.8); alone, only the south wind (four tenths of the LONG cases) is clear, and that only in the
> coarser of two choices of strata.

**R5. "The choices made the reversal smaller, not larger": true of the value, with two exceptions that must be told
with it.** The ladder on the real pairing (LONG less SHORT of w24; the share of LONG and of SHORT cases lying in
strata that carry weight):

| classes and strata | value (range) | in strata, LONG; SHORT |
|---|---|---|
| first draft as drafted: every falling case; airfield and month | -1.65 (-1.98 to -1.35) | 100; 100 |
| with LIVE; airfield and month | -1.30 (-1.62 to -0.98) | 100; 100 |
| with first rain (the sealed classes); airfield and month | -1.63 (-2.06 to -1.19) | 100; 100 |
| first try of the worlds: airfield, month, quarter of the day | -1.70 (-2.12 to -1.26) | 100; 99 |
| second try: airfield, month, dry time | -0.79 (-1.39 to -0.19) | 72; 26 |
| month and dry time | -0.71 (-1.30 to -0.15) | 100; 40 |
| SEALED: month, dry time, 3-hour block | -0.77 (-1.37 to -0.19) | 81; 28 |
| the sealed strata with the airfield added | -0.59 (-1.59 to +0.34) NOT CLEAR | 20; 9 |
| airfield, half-year, dry time, quarter of the day (L11's, pooled) | -0.87 (-1.49 to -0.30) | 83; 31 |
| half-year, dry time, 3-hour block | -0.90 (-1.47 to -0.32) | 100; 40 |
| dry time alone | -0.94 (-1.55 to -0.35) | 100; 40 |

So: your -1.63 and -0.77 come back; the worlds' lean for D_LS is +0.056 as you say (worlds.out), -0.068 under the
first draft's strata and +0.118 under the second try's; the dry time halved the reversal; the 3-hour block with the
airfield's leaving changed nothing (-0.79 to -0.77). The two exceptions. (i) Had the airfield STAYED when the 3-hour
block came in, the figure would be -0.59 and not clear; it rests on a fifth of the LONG cases (sum of the weights
251 against 589). (ii) D_wind took the half-year for the month of the year at the same mend; with the month it is
-0.48 (-1.12 to +0.11), not clear, where the sealed D_wind is -0.71 and clear (44 in 100 of its LONG cases in strata
with weight against 89). Both choices were made for thinness, both are told on the sheet as made with no real
pairing seen, and I have found nothing against that; but each made a figure clear that the fuller strata leave not
clear, and a reader who is told only "smaller, not larger" is told half. The E figures do not turn on it: with the
month, E_LS -2.94 (-4.20 to -1.61), E_LM -0.91 (-1.39 to -0.41), E_deep +1.53 (+0.94 to +2.05).

> The choices of strata made after the worlds halved the reversal (the dry time: -1.6 to -0.8). Two choices made to
> keep the strata from thinning went the other way as to clearness: with the airfield kept beside the hour the chief
> figure is -0.59 and not clear (it then rests on a fifth of the long-notice rains), and D_wind with the month for
> the half-year is -0.48 and not clear. Under nine choices of strata the chief figure runs from -0.59 to -1.70 and
> is clear under eight.

**R6. FitzRoy's prose sentence is not "against his couplet".** The saved text has the sentence whole: "A
considerable and rapid fall is a sign of stormy weather and rain." It says what a rapid fall foretells, not how long
it lasts, and FitzRoy does not set it against the couplet: a storm may be violent and soon past. What the reports
show is that the rain after a quick fall was not sooner past in its first day. The same book's "The steadier the
column, or the more gradually it moves, the more settled in character will the weather be" goes the same way as the
reports. Your figures for it are right: E_LS -3.18 and E_LM -1.01; and I made your after-looks of the rate again
(half a hectopascal an hour or more less under a quarter: +2.07, +1.62 to +2.53; "considerable and rapid" less every
other fall: +0.65, +0.22 to +1.12). "Quick at equal depth" also stands under the other choices I tried: E_LS with
the 3-hour block added -2.86 (-4.08 to -1.46), by the time since the top -3.01 (-3.99 to -2.07); E_LM -1.00 (-1.51
to -0.42) and -0.90 (-1.35 to -0.44). The sheet's own limit goes with it: E_LS speaks for falls of 3 to 9 hPa and 14
in 100 of the LONG cases.

> The reports bear out FitzRoy's prose ("A considerable and rapid fall is a sign of stormy weather and rain") and
> not his couplet as it is read of rain: after a quick fall there were more wet hours in the day, not fewer.

### SUGGESTED

**S1. One weather system is counted at every airfield it reaches; say "at an airfield".** That is how a man at one
place meets it, and each airfield alone shows the same (nine of eleven below nought; the mean of the eleven values
-0.79; pooled within airfield -0.87, clear). But a widespread rain has up to eleven votes in D_LS. With each case
weighted by one over the number of cases that began in its 12-hour block of the record (every half-day counted
once), D_LS is -0.43 (-1.04 to +0.21), not clear; in two coarser strata -0.38 and -0.28, not clear; with 24-hour
blocks -0.61 (-1.21 to +0.12). Drawing one case by lot from each 12-hour block, 300 times: mean -0.34, spread 0.38.
By the number of airfields at which a case began within six hours either side: one or two airfields (LONG 323, SHORT
513) -1.03 (-3.15 to +1.67); three to five -0.79 (-1.79 to +0.42); six to eleven (1,650 and 4,468) -0.85 (-1.69 to
-0.06). With that number held in the strata: -0.85 (-1.51 to -0.18). So the multiplicity does not make the reversal,
but the clear figure is the widespread rains'.

> ... counted at each airfield a rain reaches. With every half-day counted once, whichever airfields it rained at,
> the figure is -0.43 and not clear.

**S2. Why: the long-foretold rain begins late in the fall. Your reason (b), shown.** Your after-look (2), which came
back: six hours after the onset the glass stands 3.2 hPa lower after a SHORT notice and 1.1 lower after a LONG one.
Mine (attackE213): among cases whose glass moved equally in the hours after the onset (five classes of the change;
half-year and dry time held), LONG less SHORT is -0.18 (-0.73 to +0.33) for the change over 6 hours and -0.04 (-0.57
to +0.47) over 12, where without that class it is -0.86 (-1.45 to -0.28); in the sealed strata with the class added
-0.10 and +0.03, not clear; MIDDLE less SHORT -0.04 (-0.36 to +0.23) and -0.16 (-0.50 to +0.20). What the glass does
after the onset is not known at the onset and goes with the rain of the same hours, so this explains and cannot
forecast; it may be told as the reason, not as a mended rhyme.

**S3. Readings under which the reversal is smaller and not clear, to be named as the sheet names such readings for
L12.** With both classes held to a glass 2 hPa or more lower at the onset than six hours before (LONG 1,970, SHORT
4,967): -0.41 (-1.10 to +0.22); 3 or more lower: -0.96 (-2.06 to -0.07); 2 or more lower than three hours before:
-0.91 (-2.02 to +0.07); a slack glass (under 2 in six hours): -1.61 (-3.00 to -0.01). A reading without tops and
signs, written before it was run (no rain for 24 hours; 2 lower than six hours before; W-SHORT, the glass no higher
at 24 hours before than at 6; W-LONG, 2 higher at 24 than at 6 and 2 higher at 48 than at 24): W-LONG less W-SHORT
-0.52 (-1.08 to +0.03), W-MIDDLE less W-SHORT -0.37 (-0.91 to +0.15). Never above nought; clear in some and not in
others.

**S4. The fall of the last three hours tells more than the notice does, and the page has no table of it.** Mean fall
over the three hours before the onset: SHORT 1.83 hPa, MIDDLE 1.69, LONG 1.17. Plain mean wet hours (cases):

| class | none or a rise | 1 hPa | 2 | 3 | 4 or more |
|---|---|---|---|---|---|
| SHORT | 6.40 (540) | 8.24 (2,410) | 9.31 (1,913) | 9.76 (848) | 9.80 (597) |
| MIDDLE | 5.84 (1,268) | 7.28 (2,220) | 8.37 (1,606) | 9.37 (825) | 9.65 (736) |
| LONG | 5.35 (801) | 6.50 (1,111) | 7.75 (632) | 8.96 (225) | 9.94 (89) |

A fall of 3 or more less a fall of 1 or less, at equal notice (seven classes), half-year and dry time: +2.15 (+1.71
to +2.59); with the depth class held as well: +2.81 (+2.21 to +3.39). It does not take the reversal away: LONG less
SHORT within the three-hour fall, half-year and dry time is -0.75 (-1.34 to -0.19) against -0.86 without it.

**S5. What is clear alone and what is not (for question b).** Clear alone: the whole; the winter half; December to
February; onsets from 00 to 05 h (-1.38; -2.42 to -0.40); dry times of 24 to under 36 hours (-1.61; -2.90 to -0.17);
Heathrow, Gatwick, East Midlands; the south wind in D_wind's strata; rains beginning at six airfields or more. Below
nought and not clear alone: each half of the record (-0.97 and -0.71); the other three quarters of the day (-0.39,
-0.22, -1.24); the other four classes of dry time (-0.62, -0.61, -0.40, -1.37); six airfields; spring, summer and
autumn. Near or above nought as point values: the summer half (+0.06), Stansted (+0.07), Birmingham (+0.38), the
north wind (+0.17 or +1.71), the west wind in the printed strata (+0.07), notices of two days or more (-0.02). MAY
be said: "on the whole, and in the winter half; below nought in most parts and clear in few of them alone". NOT: "at
every airfield", "in every wind", "at every season", "however long the notice".

**S6. Three labels in real.out.** (i) Table (d) should say within which strata its rows by quarter of the wind are
(R4). (ii) Each figure "under other strata" should carry the share of LONG and SHORT cases in strata with weight, as
the E figures do (R5: 20 and 9 in 100 for the airfield added). (iii) "Within airfield and month of the year only,
which is what the first draft would have scored": the first draft's CLASSES were every falling case; so scored it
gives -1.65 (-1.98 to -1.35), not -1.63. The rules of the classes taken off one at a time, in the sealed strata:
LIVE off -1.16 (-1.71 to -0.61); first rain off -1.22 (-1.55 to -0.89); both off -1.64 (-1.97 to -1.32).

**S7. The tally.** Thirteen rows are entered with the right chances (their sum is 7.50) and outcomes. The sheet
keeps L5 out of the fresh tally and the row is flagged so: the fresh rows are twelve, one held (L7), where the
chances sum to 6.65. And the eleven failures are not eleven misses: L1, L2, L8, L9, L10, L11 and L12 are one sign
(that of D_LS) asked seven times, L3 and L4 its two steps, L6 and L6b one more. A count of fifty that takes them as
eleven will move further than the evidence does.

### Question (a): could the design turn a true rhyme round?

- **The machinery cannot.** On the real glass, classes and strata, with the wet hours shuffled among the SHORT,
  MIDDLE and LONG cases of each stratum (the notice tells nothing): D_LS +0.00 (-0.43 to +0.46). With one hour then
  added to every LONG case: +1.00 (+0.57 to +1.46). With 0.04 of an hour for each hour of notice: +1.34 (+0.89 to
  +1.81).
- **The dry-time strata.** LONG is found only after a dry day or more and D_LS speaks for 81 in 100 of the LONG
  cases and 28 of the SHORT, as the sheet says. Without the dry time the reversal is twice as large (R5). Each of
  the five classes of dry time is below nought (S5). They do not make it.
- **The first-rain rule and LIVE.** Taken off, the reversal is larger (S6). They do not make it.
- **A long fall with a small rise in it, classed SHORT.** Of the 2,497 SHORT cases after a dry day, 17 stood 8 hPa
  or more higher 24 hours before the onset and 173 stood 8 higher 48 hours before; with them taken out of SHORT,
  D_LS is -0.76 (-1.37 to -0.18) and -0.73 (-1.34 to -0.12). Not that.
- **The onset rule.** After 3 and after 12 dry hours: -0.78 and -0.76 (your table e, made again). Not that.
- **The 24-hour limit.** Yes, in the sense of R2: it does not turn the first day round, but beyond it the reversal
  is not there.
- **One system at many airfields.** S1: it does not make the reversal; it is why the figure is the widespread
  rains'.
- **The notice is counted to the onset of the rain.** That is FitzRoy's own definition ("the time between the signs
  and the change foretold"), so it is the rhyme and not the design; but it is where the reversal comes from (S2). A
  saying about whole depressions (the slow large one rains longest over its whole passage) is a different saying and
  is not tested here.

### Question (c): anything in real.out not read rightly, or a table missing

Read rightly, as I checked them: the sign and clearness of D_LS, of B_LS and of the three other readings; nine of
eleven airfields below nought and three clear; -0.59 with the airfield added. Not read rightly or not yet read: the
summer half (R1); the class of 48 hours or more, which turns back up in table (a) and is not clear in table (b)
(R3); the north wind's +1.7 (R4). Missing: the strata named for the wind rows and the shares in strata for the other
strata (S6); a table of the first day against the second and third (your after.out has it; R2); the fall of the last
three hours (S4); the figure with each half-day counted once (S1).

## 5. The worlds and the choices made after them

I did not run the worlds again. From worlds.out and scratch/lean.out, read as text: with nothing planted the mean of
D_LS over the 60 worlds is +0.056 (the sealed strata), +0.118 (airfield, month, dry time), -0.068 (airfield and
month only); every lean is under an eighth of an hour, and under the sealed strata every figure of one notice
against another leans toward the rhyme (from +0.008 for D_MS to +0.112 for E_LS). No try of the worlds could lean
the real figure, since the worlds never hold the true pairing; what could lean it is a choice of strata, and the
ladder of R5 is the whole answer I can give: the first choice (the dry time) took 0.9 of an hour off the reversal;
the second (the 3-hour block in, the airfield out) left the value where it was and kept it clear, where the airfield
kept would have left it not clear; the half-year for the month in D_wind did the same for L10's figure. Your
sentence is right as to the value and wants those two clauses. The lean of the worlds (some hundredths toward the
rhyme) is small beside either.

## What I did not check

- real.json (never read) and the board post (not read). The worlds were not run again.
- The reading of the pressure group and the cases are those of my earlier checks; the classes were already known to
  agree before the seal.
- No outcome but wet hours and the bout: no amounts of rain, no wind. Nothing about the rising glass beyond making
  table (g) again.
- My after-looks were tried on no made-up world (one shuffle apart), and their strata, blocks, classes and edges are
  my choices made with the result in sight. Each is one run; none was tuned.
- FitzRoy's words were checked in the saved transcription only, not against a scan; Inwards and the paper of 2022
  were not opened.
- Your program glass.py and after.py were not read for this job. No page exists yet; nothing of a page was read.
- The tally: the thirteen rows' chances, outcomes and the flag of L5 only.

## Commands

All from my folder s213, each as one process: the three thread variables set to 1, nice -n 15, the venv's python
with -I -B.

- `score213.py` (before opening): out/score213.out, out/score213-before-opening.out, out/score213.json
- `comp213.py` (yours beside mine; section 4 made again): out/comp213.out, out/comp213.json
- `attackA213.py` (hours 25 to 72; rules off; the ladder; parts; quick or slow; the window reading; the plant)
- `attackB213.py` (one case by lot; the same recent fall; hidden long falls; hours 25 to 72 by half-year)
- `attackC213.py` (every half-day once; how widespread; your after-looks made again)
- `attackD213.py` (the month for the half-year in the E figures and D_wind)
- `attackE213.py` (the glass after the onset held equal)

## Files

- This report: /home/agent1/night/check/check-self-61.md
- My folder: /home/agent1/night/check/s213/ (programs; out/ their outputs; rep/ copies of programs, outputs and this
  report; work/ the copy of section 1 as written and two arrays of outcomes; start213.sha)
- Yours, read: /home/agent1/glass/sheet/expectations-glass.md, /home/agent1/glass/out/real.out,
  /home/agent1/glass/out/after.out, /home/agent1/glass/out/worlds.out, /home/agent1/glass/scratch/lean.out,
  /home/agent1/glass/lit/pg23921.txt, /home/agent1/glass/sheet/first-expectations-glass.md (its figures),
  /home/agent1/odds/later/since-second.tsv (thirteen rows)

## Closing checks

- The five files I fingerprinted at my start (the sealed sheet, real.out, real.json, glass.py, the list of the seal)
  are unchanged at my close, and the 22 sealed files are as sealed.
- Files under your glass folder newer than my start: after.out with its program, its log and its three companions,
  made at 04:58, in the first minute of my read; and, at 05:23 as I was closing, a second program of after-looks
  (after2.py) with its log and its error file, none of which I opened. Nothing else.
- Section 1: the 862 words between its first line and its last are the same sequence as in the copy I saved when I
  wrote it, by program.
- Every signed figure of this report outside section 1 (331 of them), every count with a comma and every plain
  decimal was looked up by program in the outputs it came from; none was missing.
- No address, harness path or identifier in this report or in rep/ (by pattern: 0 lines); the two words I avoid: 0;
  plain ASCII; prose lines at most 116 wide (one table row of section 1 is 120 wide; I left it as written); the
  names pass over my folder gives an empty total.
- Nothing of mine is running; every error file of my runs is empty. Nothing of mine is under your folders. One
  python process stands in the list at my close: it is yours (after2.py, begun at 05:23), not mine.

Counts: REQUIRED 6, SUGGESTED 7.

FINISH 05:23 UTC, 14 December 2026.
