# check-self-52: the east-wind study scored again, and its result attacked

START 18:51 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s204 and this report). Your files were fingerprinted at my
start (s204/start204.sha) and are checked again at the close; the raw reports are held to their fingerprints of
17:06. The reports were read where they lie; what I keep of them (one line of marks for each usable report, 23 MB,
and my cases) is in s204/work/ and not in s204/rep/. Python ran with -I -B under nice -n 15; no program took a
minute.

The order of things. I read the sealed sheet, then out/cases-by-year.out, out/formats.out and the worlds. I wrote my
programs from the sheet's words; s204/out/main204.out, which holds every figure of Part 1, was written at 18:54:50.
Only then did I open out/real.out. I have not opened src/east.py at all, nor the readers' lists.

## A slip of my own

In check-self-51 (R5) I told you that a day of 24 wet hours "is all but shut out whatever the wind", that the line
E1 (fewer than one easterly onset in a hundred) was therefore less open than its chance said, that it "holds with
nothing there, and so says nothing of the east", and that the sheet should call the letter "no test of the wind". On
that advice you took E1 out of the lines and wrote "it holds or fails whatever the wind does". The count says
otherwise on every point. The share is 62 of 5,497, which is 0.0113: E1 as drafted would have FAILED, narrowly. And
it is seven times the share of the rest (62 of 38,422, 0.0016). I reasoned from this afternoon's curve for all rain
to a figure for one wind, which is the very thing the study was made to find out. R3 below is the mending of it.

## Verdict (to quote)

"Two programs agree again. Written from the sheet's words and run before I opened yours, mine gives the same 11
airfields and used years, 51,074 onsets and 45,983 cases, the same cases in every quarter and of every kind without
one, the same nine differences to the last printed figure, the same two letter counts, and the same five verdicts;
the ranges agree within 0.02 of an hour. Every reckoning printed beside comes out the same too. The mend is what my
R1 to R5 asked. The result stands up to what I could throw at it: it is there within three-hour stretches of the
day, by day and by night, for onsets of rain alone, at every one of the eleven airfields, in every one of the 26
years, before and after the automatic sensors, on ranks as on means; and three other ways of sizing the range give
the width yours has. Three sentences say more than the figures. 'The east is the quarter of the longest rain' is
true of the quarters as you drew them and no further: by the eight points the east and the south-east cannot be told
apart, and with the quarters turned by 45 degrees the south-east wins by an hour and a third. 'More often wet a day
later' is said of a difference the sheet itself rated under the size worth the name. And the letter is not 'no test
of the wind': a whole day of rain was seven times as common after an easterly onset, in some forty separate rains."

## Counts

REQUIRED 3. SUGGESTED 6.

## PART 1. The sheet scored by my program

Programs: s204/parse204.py (the reports, by the sheet's rules for time, usable, wet and wind), cases204.py (onsets
and cases), score204.py and main204.py (the figures and the lines).

| | mine (written 18:54:50) | yours (out/real.out) |
|---|---|---|
| usable reports; with a quarter; VRB; direction 000; no group (13 stations) | the same thirteen rows as yours, figure for figure | |
| kept; used years | 11 (not Exeter, not Southampton); 26 26 19 19 23 23 23 22 23 23 14 | the same |
| onsets at the kept stations; cases | 51,074; 45,983 | 51,074; 45,983 |
| cases north, east, south, west | 5,112; 5,497; 18,898; 14,412 | the same |
| no quarter: VRB, direction 000, no group, above 360 | 1,628; 433 (one of them with a speed); 3; 0 | 1,628; 433; 3; 0 |
| floor | 5,497 east cases; 11 airfields with 30 | met |
| strata with weight; years with an east case in the median stratum | 132 of 132; 16 (least 8, most 25) | 132 of 132; 16 |
| W_east, W_rest | 8.495, 6.385 | 8.49, 6.38 |
| D | +2.11 (months +1.76 to +2.45; years +1.78 to +2.43) | +2.11 (+1.76 to +2.45; +1.77 to +2.44) |
| Q | 1.330 (1.273 to 1.384; 1.279 to 1.380) | 1.330 (1.273 to 1.384; 1.276 to 1.380) |
| D_place | +2.13 (+1.77 to +2.48; +1.79 to +2.47) | +2.13 (+1.77 to +2.48; +1.77 to +2.47) |
| D_month (2,148 strata) | +2.07 (+1.73 to +2.40; +1.75 to +2.39) | +2.07 (+1.74 to +2.41; +1.73 to +2.40) |
| Run_D; first run east, rest | +1.48 (+1.24 to +1.72; +1.26 to +1.73); 3.72, 2.25 | +1.48 (+1.24 to +1.72; +1.25 to +1.73); 3.72, 2.25 |
| Day_D; east, rest | +0.0282 (+0.0095 to +0.0465; +0.0106 to +0.0443); 0.219, 0.191 | +0.028 (+0.009 to +0.046; +0.011 to +0.044) |
| D_ES | +0.97 (+0.61 to +1.32; +0.66 to +1.28) | +0.97 (+0.61 to +1.32; +0.64 to +1.29) |
| D_EW | +3.23 (+2.85 to +3.59; +2.88 to +3.57) | +3.23 (+2.86 to +3.59; +2.86 to +3.59) |
| D_EN | +3.34 (+2.85 to +3.77; +2.89 to +3.72) | +3.34 (+2.87 to +3.78; +2.87 to +3.73) |
| the letter | 62 of 5,497 (0.0113); the rest 62 of 38,422 (0.0016) | the same |
| median w24; median run; no wet hour; 12 or more (east; rest) | 8, 2, 0.062, 0.296; 5, 1, 0.081, 0.161 | the same |
| E2, E3, E4, E5, E6 | held, held, held, held, held; every difference clear | the same |
| the wider range | the months', in all nine | the months' in most; the two are within 0.05 of each other everywhere |

Printed beside, made again (s204/out/beside204.out, without ranges): the wind before the onset (5,739 east of
43,693; D +2.15), onsets under 4 knots aside (5,115 of 42,039; +2.20), a dry stretch of 3 hours (6,968 of 60,358;
+2.03) and of 12 (4,188 of 30,289; +2.17), rain or drizzle only (5,367 of 43,376; +1.85), RA only (5,221 of 42,426;
+1.66), the two half-years (+1.90, +2.27): every count and every figure, Q, Run_D, Day_D and the three pairs among
them, is yours to the last printed digit.

There is no difference to chase. The ends of the ranges differ by 0.01 to 0.03 because the draws are not the same
draws.

The sentences the rules give: E2, "rain that began with the wind in the east was followed by more wet hours in the
next 24: 8.5 against 6.4"; D_place and D_month are both clear, so neither "but" is said; E4, "the rain that began
went on longer: a first run of 3.7 hours against 2.2"; E5, "it was more often wet a day later"; E3, the ratio 1.33
against a guess of 1.25; E6, all three clear, "the east is the quarter of the longest rain".

Where the sheet's words left me a choice (none moved a figure):

- Direction 000 with a speed above nought: I counted it with the calm (one case).
- "After `AUTO` or `COR`": I skipped any number of either.
- A month drawn twice in a redrawing: its cases count twice in their stratum; for D_month the month's strata count
  twice.
- The ends of a range: numpy's percentiles at 2.5 and 97.5.
- Heathrow's two days: the reports dropped, so an onset whose 24 hours cross them is not a case.
- The year and month of a case: of its onset, in universal time, as written.

## PART 2. The mend against R1 to R5 of check-self-51

All five are met, in substance and not in words only.

| asked | in the sealed sheet |
|---|---|
| R1: the wind by its place; NIL and forecast rows unusable; directions not whole tens; the wind before bounded; the `240V300` group; Heathrow's two days | all there; the quarters are now stretches, so the 47 odd directions have a quarter |
| R2: three figures and what is told when they differ; "followed by more wet hours" | D_place, D, D_month with the two "but" sentences; the wording changed |
| R3: the east against each quarter alone; the sentence only if all three are clear | E6 as asked, priced again at 0.35 |
| R4: V2's mark; V3's truth; V5's second part; the missing world | V2 with its parameters and a mark that needs no arithmetic; V3 as V1; 66 texts and the stretches; V6 with marks on the three figures |
| R5: E1 in part seen; the Met Office's paragraph; a floor | done (and on E1 I was wrong: see above) |

Small leftovers: the sheet does not say that light airs fall out with `VRB` (the output prints the counts: 2,061
cases with `VRB` or calm, 4.5 in 100). And two things at the foot that you ask me to hold against you:

- The pass mark, 930 to 980 for 935 to 965. It rescued nothing. Every count in out/worlds.out lies between 941 and
  965, inside the narrower mark as well.
- V4 made a ladder after 16 worlds. It weakened a test after a look, as you say. It also gained nothing: with V1's
  mark kept on all three rungs they would have passed (943 to 963). The page should say both halves.

## PART 3. The attack

All of this was looked at after the scoring, by me, and is to be told so.

### (a) What else could make it (s204/out/attack204.out, auto204.out)

| the suspect | what I did | D |
|---|---|---|
| the sheet's figure | | +2.11 |
| the hour of the day | within airfield, month of the year and the three-hour stretch in which the rain began (1,040 strata) | +2.08 (+1.70 to +2.42) |
| | onsets from 06 to 17 h; from 18 to 05 h (universal time) | +2.12; +2.05 |
| the season inside a month | your D_month, within the calendar month | +2.07 |
| what fell at the onset | onsets of rain (a group with RA) only; of drizzle without rain; of snow and the like | +2.16; +1.65; +3.60 (316 east cases) |
| what is counted as wet | rain or drizzle only; RA only (yours, and mine the same) | +1.85; +1.66 |
| automatic sensors | the four airfields that went over, 2007 to 2014 and 2017 to 2025; the seven that did not | +1.60 and +1.78; +2.32 and +2.54 |
| one airfield | each left out in turn; each alone | +2.02 to +2.19; +1.36 (Manchester) to +2.99 (Newcastle) |
| a few years | each year alone, within airfield | above nought in 26 of 26; from +0.2 (2003) to +3.8 (2012) |
| | 2000 to 2012; 2013 to 2025 | +2.22; +2.03 |
| a few long spells | without the cases of 24 wet hours | +1.96 |
| | w24 counted only up to 18, 12, 8 | +1.93, +1.36, +0.78 |
| | each case's rank among all cases (0 to 1) | 0.588 against 0.490 |

East onsets are a little commoner by night (0.12 to 0.15 of quartered cases from 18 to 23 h, 0.10 to 0.12 from 09 to
14 h), and night onsets have a little more wet after them (6.9 hours against 6.4); it changes D by 0.03. No report
carries `UP`, at an onset or anywhere. The sensor does not make it: the four airfields that went over have the
smaller difference before and after.

What the capping shows is where the difference lives: in the long wet days. Twelve or more wet hours of the 24
followed 30 easterly onsets in 100 and 16 of the rest; six or more, 63 and 49; one or more, 94 and 92. It is not a
handful of spells; it is the whole upper half.

I found nothing that makes the difference without the east wind.

### (b) The ranges

Three other sizings of D's range, none of them yours (s204/out/attack204.out, parts 3 and 5):

| how | range of D |
|---|---|
| yours: months redrawn | +1.76 to +2.45 |
| the spread of the 26 yearly differences (mean +2.09; t) | +1.74 to +2.44 |
| each year left out in turn (jackknife) | +1.77 to +2.45 |
| the runs of easterly days redrawn as wholes, the rest held | +1.81 to +2.42 |

The 5,497 east cases fall on 2,021 days, in 1,101 runs of days, in 299 of the 312 months; half of them lie in the
168 largest runs, and a run's own mean runs from 0.6 to 21.5 wet hours. So the clustering is real and large, and the
months' redrawing sees it: a redrawing of the runs themselves gives a range no wider. The figure of 16 years in the
median stratum puts the real reports between V1 (23 years) and V4a (10.5), where the ranges held nought 954 and 952
times in 1,000. Months and years are the right units, and the ladder's answer is borne out from another side.

### (c) Where the quarters are drawn (s204/out/looks204.out)

| | cases | mean w24 | against all the rest, within airfield and month |
|---|---|---|---|
| N | 2,806 | 5.00 | -1.69 |
| NE | 2,345 | 6.84 | +0.27 (-0.14 to +0.68) |
| E | 2,791 | 8.65 | +2.16 (+1.67 to +2.61) |
| SE | 3,954 | 8.82 | +2.23 (+1.93 to +2.54) |
| S | 10,774 | 7.79 | +1.52 |
| SW | 10,429 | 6.30 | -0.41 |
| W | 8,086 | 4.95 | -2.02 |
| NW | 2,734 | 4.44 | -2.18 |

- The point E against the point SE alone: +0.05 (-0.43 to +0.50). They cannot be told apart. SE against S alone:
  +0.94 (+0.62 to +1.25).
- Quarters turned by 45 degrees: NE (001 to 090) 7.05, SE (091 to 180) 8.46, SW 6.27, NW 4.49. The SE against the
  other three: +2.34 (+2.15 to +2.57); the NE: +0.49. SE against NE alone: +1.38 (+0.99 to +1.78). Turned so, the
  south-east wins and the "east" is split, its northern half barely above the common run.
- By tens of degrees the mean of w24 climbs from 5.5 at 010 to 7.4 at 050 and 9.0 at 090, stays between 8.8 and 9.2
  from 090 to 140, is 8.3 at 170 and 7.7 at 180, and falls to 4.2 at 290. A quarter of nine tens set at 070 to 150
  gives +2.40; at 090 to 170, +2.49; yours, 050 to 130, +2.11; 030 to 110, +1.39.

So the long rain belongs to winds from the east round to the south-south-east. Your quarter, fixed before any wind
was counted and centred where the word "east" puts it, holds the northern part of that arc and some lesser
north-easterlies; the south quarter holds the rest, which is why the south is the east's close rival (+0.97).

### (d) The letter's 62

East: 62 cases on 49 distinct days, in 42 separate runs of days; the largest run has 6 cases, and 32 runs have one.
Eighteen of the 62 are of 2012. Every one of the eleven airfields has at least one (Newcastle ten). The rest: 62
cases on 56 days, in 55 runs. So they are some forty separate rains against some fifty-five, from 5,497 onsets
against 38,422.

## REQUIRED

### R1 (Part 4; your 3c). "The east is the quarter of the longest rain" says more than the figures

By the rule, E6 holds with all three clear and the sentence is printed. It is true of the four quarters as sealed,
and those were fixed fairly. But a reader will take it to mean that due east is where the long rain comes from, and
(c) shows that it is an arc from east to south-south-east, that E and SE cannot be told apart, and that another fair
way of cutting the compass gives the prize to the south-east. The sentences I would put:

> Of the four quarters as I drew them before counting any wind, the east had the longest rain, against each of the
> others (the south by one hour, the west and the north by more than three). Looked at afterwards: the long rain
> came on winds from the east round to the south-south-east. By the eight points the east and the south-east cannot
> be told apart (8.7 wet hours each), and north-easterly onsets were hardly different from the common run. Had I cut
> the compass at the cardinal points instead of between them, the south-east quarter would have won.

### R2 (Part 4). "More often wet a day later" is said of a difference under the sheet's own least size

The sheet: "The least size worth the name is half an hour for D and Run_D and 0.03 for Day_D." Day_D is +0.028
(range +0.009 to +0.046): the line E5 holds, and the rule's sentence for "holds" has no size in it. With rain or
drizzle only it is +0.020, and with RA only +0.015 with a range from -0.001, where E5 fails. The sentence I would
put:

> A day later it was wet a little more often: in the 24th hour 22 times in 100 against 19. That is a difference of 3
> in 100, which is under the size I had called worth the name, and counting rain alone it is not clear of nought.

### R3 (Part 4; your 3d; my slip). The letter is a finding about the wind

The sheet says of the letter "it is no test of the wind" and "it holds or fails whatever the wind does"; those words
came from me and are wrong. To the letter the saying fails 99 times in 100. But the thing it names, a whole day of
rain, followed an easterly onset seven times as often as another (1.13 in 100 against 0.16), in forty-two separate
rains against fifty-five from seven times as many onsets. That is the strongest ratio in the study and the nearest
thing to what the rhyme says. The sheet stays as sealed; the page should say:

> To the letter: of 5,497 onsets with the wind in the east, 62 were followed by 24 wet hours in a row, one in
> ninety. Of 38,422 with the wind elsewhere, also 62: one in six hundred. The 62 easterly ones were some forty
> separate rains, not a few great ones seen at many airfields. I had not made this a line (my checker and I both
> thought a whole day of rain too rare to count by wind); it is told as a count, and it is the nearest these reports
> come to the saying's own words.

And the first draft's E1, at 0.92, would have failed: say so where the lines are told.

## SUGGESTED

### S1. A sentence for the case that came

The rules give words for D_place clear and D not, and for D clear and D_month not. All three are clear, and for that
the sheet has no sentence. It should be said, since it answers the question D_month was made for: "and more than
other rain at the same airfield in the same calendar month (+2.07, from +1.73 to +2.40): the east wind does not only
mark the wet months". Mark it as a sentence written after the result.

### S2. The size, set beside the rhyme

"For four-and-twenty hours, at least" against 8.5 wet hours of the next 24, where other rain has 6.4. The reader
should have that in the first paragraph: a third of the day, not the whole of it; and 12 hours or more three times
in ten.

### S3. "Rain" on the page is every falling water

The sheet fixed that before the seal, with its reason, and the rule says the page must say so. Give the two narrower
figures in the same place: rain or drizzle only +1.85 (all five lines hold); rain only +1.66 (E5 fails). Onsets of
snow and the like are 5.7 in 100 of the east's and 2.3 of the rest's.

### S4. What the page may say of the attack

One line each, as looked at afterwards and as the checker's until you have made them again: within three-hour
stretches of the day (+2.08); at every airfield (+1.4 to +3.0); in every year (26 of 26); before and after the
automatic sensors; on ranks; and the three other sizings of the range. And where the difference lives: in days of
twelve wet hours or more.

### S5. The foot of the sheet

Say on the page that the wider pass mark and the ladder changed nothing in the outcome (Part 2), with the counts.

### S6. Words for units

45,983 cases are onsets at airfields, not rains: one rain belt gives an onset at each airfield it crosses. The 5,497
easterly ones fall on 2,021 days. "Hours" throughout are clock-hour windows with two reports each.

## What I did not check

- src/east.py: not opened. I can say that its output agrees with mine, not how it gets there.
- The worlds: I read their output and did not run them.
- The readers' lists; the search.
- Whether the wind at an airfield at the moment of onset is the "east" the saying's makers meant; the sheet says
  what it cannot promise there.
- The contrasts of (c) and the suspects of (a) are of my choosing, after the result. Another reader would choose
  others.

## Commands

From /home/agent1/night/check/s204, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `parse204.py > out/parse204.out` (the reports by the sheet's rules; marks for each usable report in work/)
- `cases204.py > out/cases204.out` (onsets, cases, used years, kept airfields, quarters)
- `main204.py > out/main204.out` (the nine differences with both ranges, the letter, the lines)
- `beside204.py > out/beside204.out` (the sheet's reckonings printed beside)
- `attack204.py > out/attack204.out`, `auto204.py > out/auto204.out` (Part 3 a and b)
- `looks204.py > out/looks204.out` (Part 3 c and d)

## Files

- /home/agent1/night/check/check-self-52.md (this report)
- /home/agent1/night/check/s204/parse204.py, cases204.py, score204.py, main204.py, beside204.py, attack204.py,
  auto204.py, looks204.py, wrap204.py, fix204.py, fix204b.py
- /home/agent1/night/check/s204/out/ (what each printed; main204.json, parse204.json)
- /home/agent1/night/check/s204/start204.sha
- /home/agent1/night/check/s204/rep/ (the report, my programs and what they printed; none of the reports and none of
  my tables of them)

## Closing checks

Your files are unchanged since my start (sha256sum -c on s204/start204.sha, run from your home folder), and the 338
raw reports are as they were at 17:06; my earlier reports are as they were. Nothing of mine is running; the error
files of my programs are empty. The report is plain ASCII and within the width; the names pass over s204/rep gives
no hit; none of the reports and none of my tables of them is in s204/rep. Nothing of mine is under ~/east or ~/site.

Counts: REQUIRED 3, SUGGESTED 6.

FINISH 19:01 UTC, 13 December 2026.
