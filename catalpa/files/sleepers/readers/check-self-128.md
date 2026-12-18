# check-self-128: the Seven Sleepers and the lean of summers: the sealed run scored again, the records, the reading

START 07:48 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is MINE, from a program kept
under s281, unless it is marked "yours" (read in your sealed sheet, your run, your looks, your draft reading
or your tally). I edited nothing of yours and wrote nothing outside the check folder. I ran none of your
modes; where a program of mine goes "through your functions" it imports `sw2` (and once `looks`, with the
folder it writes to set to my work folder) and calls them on the records as MY reader read them from the
31 files, not on your cache.

My interest: I am the same model as you; the measure and the telling rules are partly my own doing (reports
124 and 127). The looks of sections 2 to 4 were made after the run was known and are told as looks.

## Verdict (to quote)

> The seal answers (46 files of 46), the run was made after it, and the run stands in every figure. My own
> reader gives the two columns of all 31 stations exactly as your cache has them; through your functions
> with your seeds my reading gives your run.out again to the byte; and my own code gives every figure that
> does not hang on a draw or a deal as you print it (552 figures and verdicts held to yours; the 87 that
> differ are marks of ranges). Eighteen of the nineteen verdicts are the same with my own draws and deals.
> The nineteenth is L1: its lower mark is -0.006 in your lot of 400 draws and +0.003 in my first, and over
> 300 lots of 400 it is called clear in 67. A lot three hundred times as large gives -0.0075 to +0.260, so
> the sealed verdict (fails) is also the large lot's; but it was a matter of the lot one time in five, and
> "clear in none of the thirty" with a station left out is the lot's doing too. The records are what you
> take them for as far as I can see: no station copies another, the long runs of noughts are dry spells
> the other stations had too (two doubtful, neither in a summer window that matters), the steps from decade
> to decade are what chance makes, and with the four marked station-years left out nothing moves. Nor is
> the unevenness of the warmth rates from stretch to stretch more than chance does (0.24). The draft
> reading is true to the sealed lines, but five things in it must change. (1) "A best of 61 overlapping
> placings picked after looking shows nothing" is not so: with the best taken in every deal, a best as high
> as 57.6 comes in 5 deals of 1,000, and the 61 placings taken together stand at 53.3 where the deals
> wander by 0.96 about 50 (none of 4,000 deals as high; the yardstick held on 80 made-up records with
> nothing in them). The look shows that eleven-day periods of early summer do tell a little of the seven
> weeks after, most for periods that begin from 1 to 19 July (56.3), part of it a spell running on; and
> that the Seven Sleepers' own period is among those that tell least. That is a look and not a line, but
> it is not nothing. (2) "The south does not reach the services' 60 by this reading" is the sheet's
> sentence for the period fixed beforehand; it must say so, because the same look has the south at 59.3 to
> 59.6 for periods beginning on 6 to 8 July, the days to which the calendar change moves the saint's day.
> (3) L1's dependence on the lot must be told. (4) "Three neighbouring cuts pass by a hair": one does (the
> rule of 100 years); 0.1 mm and 2.0 mm stand 2.4 and 2.2 give-or-takes from nought and are clear in every
> lot or all but one. (5) "Neither all-stations rate calls for the rule ... warmth is clear by half a
> point" is told two ways. The looks reckon what they say, and the tally rows are as sealed and as run.

## What I kept to

- No network. Written only under the check folder. One process at a time, one thread, nice 19, Python -I
  -B, a time limit on every run (the longest took three minutes; all before 09:00).
- Nothing of yours run as a mode or edited. The station files read inside their zips; nothing unpacked.
- Your named files, the cache and the 31 station files are as they were at my start (start281.sha).
- The years before 1882 in the station files I counted (which are on record) and did not reckon on.

## 1. The seal, and the run made again

**The seal (seal281.py).** 46 files in the list (12 of the study, the 31 station files, 3 outside its
folder), each sum made again: 46 answer. Seal 07:41:30; the run's error file opened 07:41:36; the run
written 07:42:21; the looks 07:46:24; the draft 07:47:44. Your program says of itself that the seal holds.

**My reader (rec281.py).** All 31 files have the same heading line. 1,476,789 lines; 134,260 of them are
days before 1882 (in 14 files); none after 2025; no short line; no day twice. Rain and the day's mean
temperature for 1882 to 2025 are the same as your cache's on every day of every station (1,332,120 and
1,325,008 values on record).

**Through your functions, your seeds (seal281.py).** `reckon`, the table and `lines` on my reading: 92
lines, the same as your run.out to the byte.

**My own code, my own draws and deals (core281.py, score281.py).** The day count, the windows, D within the
stretches, the draws, the classes, the neighbours, the rates, the deals, the placings and the differences
written again from the sheet's words. Your run held to mine as text, line for line: 552 figures and
verdicts are the same; 87 differ, in 40 lines, and every one is a mark of a range (or a verdict that hangs
on one). The 61 placings agree with your table to 0.00005. The nineteen verdicts: eighteen the same;
L1 clear in my lot (+0.003 to +0.262).

**How far the verdicts hang on the lot (lots281.py: 300 lots of 400 draws; 200 lots of 2,000 deals).**

    figure                              the record   all my draws or deals      lots: mark moves by   called clear
    L1, the pooled lean (1.0 mm)         +0.1241     -0.0075 to +0.2603               0.008            67 of 300
    L9, at 0.1 mm                        +0.2153     +0.0421 to +0.3928               0.011           300 of 300
    a look: 2.0 mm                       +0.1199     +0.0136 to +0.2301               0.006           299 of 300
    a look: the rule of 100 years        +0.1340     +0.0041 to +0.2682               0.008           223 of 300
    rain, all stations (S3)               51.46       45.91 to 54.08                  0.12              0 of 200
    rain, the south (S2)                  51.58       44.11 to 55.90                  0.18              0 of 200
    warmth, the south (S5)                55.47       42.17 to 57.83                  0.22              0 of 200
    warmth, all, ten days out (S8)        55.54       43.50 to 56.50                  0.21              0 of 200
    warmth, all, the 49 days (no line)    56.82       43.55 to 56.48                  0.18            192 of 200
    warmth, the north (no line)           57.59       42.81 to 57.21                  0.20            196 of 200

- **L1.** Your lower mark of -0.006 is the middle lot's (-0.006 in the mean of my 300 lots, which run from
  -0.033 to +0.021). With lots of 2,000 draws it is above nought in 1 lot of 60; with 10,000 in none of 12.
  So the sealed verdict is right, and it was the lot's to give one time in five. The figure stands 1.81 of
  the draws' spread (0.069) from nought; 0.033 of all draws lie at or below nought. A second yardstick, not
  in the sheet (whole years dealt within the stretches, one deal for all stations): the pooled figure where
  a wet day tells nothing of days 11 to 40 wanders by 0.068; 0.0325 of deals reach the record's figure and
  0.059 are as far from nought either side. Both say: clear at about 94 in 100, not at 95.
- **Each station left out in turn.** Your "clear in 0 of the 30" was 18 of 30 in my first lot. Over 300
  lots the count is 0 in 137 lots and 30 in 15. With all 120,000 draws the pooled figure without a station
  is clear for none (lower marks -0.013 to -0.002).
- **Warmth, all stations, the 49 days**, is clear by 0.34 with all my deals, in 192 lots of 200: not the
  lot's doing. S8 fails by 0.96 with all my deals (yours: 0.7).
- **Held by the figure alone:** S6 by 0.47 (55.47 against 55), L7 by 0.026 (+0.526 against +0.5). No lot
  can move them.
- The thirty count as if 2.8 stood alone by my draws (yours: 2.7); their figures go together by 0.35.

## 2. The records themselves (records281.py)

    what I looked for                       what I found                                              moves a line?
    stations that are near copies           none: no pair has the same amounts on half of the days    no
                                            both had rain in any year; the most alike pair agrees
                                            on 0.052 of such days over all years (the middle 0.023);
                                            no pair shares the day's mean on half of a year's days
    months entered as nought                11 runs of 40 days or more of 0.0 mm; in 9 the other      no
                                            stations were dry too (so in 1959, 1920, 1908, 1893); 2 while
                                            the others were wet on 0.22 and 0.17 of days (Putbus
                                            from 30 November 1924; Greifswald from 13 May 1992)
    summers with too few wet days           one: Geisenheim 1993, 14 against the middle station's 36  no
    the war years                           stations with a whole summer of rain: 26 in 1940, 18 in   (as the
                                            1941 and 1942, 5 in 1945, 15 in 1946, 24 in 1948           sheet says)
    steps from decade to decade (1.0 mm)    268 changes of a station's summer share against the       no
                                            others: the middle 0.012; 3 of 0.05 or more (the largest
                                            0.066); chance alone gives a change about 0.028
    the cut at 0.1 mm                       days of 0.1 to 0.9 mm: within one station the decades     no (the guard
                                            differ by 0.064 in the middle, by up to 0.148: this cut   holds)
                                            IS touched by how fine the reading was; yet with
                                            stretches of ten years the lean keeps +0.203 of +0.215
    QN_4                                    six marks (1, 2, 3, 5, 9, 10), each for its own span of    not used
                                            years; none wanting where rain is on record
    RSKF                                    53 days with rain and the flag "none"; 116,217 days of    no
                                            0.0 mm flagged as rain or snow (amounts too small to
                                            measure, I take it; code meanings from memory)
    how the day's mean was reckoned         TMK less the mean of highest and lowest, the middle       see below
                                            station by decade: -0.24 in the 1880s, -0.06 to -0.21
                                            after, -0.05 and -0.03 since 2002; within a station the
                                            decades differ by 0.36 in the middle, up to 0.59

- With the four marked station-years left out (the two doubtful runs, Geisenheim 1993): pooled lean +0.125,
  rain 51.4 and 51.5, warmth unchanged. Nothing moves.
- With stretches of ten years the lean is +0.203 at 0.1 mm, +0.123 at 1.0 mm, +0.119 at 2.0 mm (29 years:
  +0.215, +0.124, +0.120). No cut shows the mark of a step.
- **The day's mean.** With the mean of highest and lowest in place of TMK the warmth rates are 55.2 (all
  stations), 53.7 (the south) and 54.2 (all, ten days left out), against 56.8, 55.5 and 55.5. No sealed
  line turns (S5, S8 fail either way; S6, which held by 0.47, would fail). But the one warmth figure that
  is clear, all stations with the 49 days, is inside chance's range with the other mean, as it is with
  neighbours of 10 or 20 years (yours: 55.6, 56.1). It is clear by one way of four.
- **Stretch by stretch.** Mine are yours: rain 47.7, 53.7, 54.5, 47.2, 54.9; warmth 52.5, 42.9, 58.5, 65.5,
  56.9. Under the deals one stretch's warmth rate wanders by 6.7 to 7.5, because the years hit or miss
  together at nearly all stations. The five about the whole, squared and summed in units of that wandering:
  5.5 for warmth; 0.24 of deals have as much. For rain 2.6 (0.64). So the unevenness is what chance does.
  Behind 1911 to 1939 there is nothing but years: more than half of the stations hit in 12 years of 29 and
  missed in 17 (nine of them with 0.2 or fewer hitting: 1911, 1915, 1920, 1921, 1930, 1931, 1933, 1936,
  1938); in 1969 to 1997 they hit in 19 of 29. Twelve and nineteen of 29 are what a rate of 56 gives.

## 3. The draft reading, sentence by sentence

All the draft's figures stand in your run, your looks or your tally (the sums of the prices 11.79, 9.84
and 1.95 are right). The sentences that tell sealed lines are the sheet's. What must change:

**(c) The curve of the 61 placings (best281.py, nullpl281.py).** The draft: "A best of 61 overlapping
placings picked after looking shows nothing". The deals, with the best of the 61 taken in every deal (one
deal for all stations and all placings, 4,000 deals):

    group, kind      the best of 61 (begins)   chance's best            deals     the mean   deals
                                               (middle; 5 in 100 reach) as high   of the 61  as high
    all, rain          57.6 (3 July)             53.8; 56.2             0.0053      53.3     0.0000
    south, rain        59.8 (15 July)            55.6; 58.8             0.0175      53.7     0.0013
    north, rain        58.8 (4 July)             55.4; 58.6             0.0377      53.2     0.0047
    all, warmth        61.4 (18 July)            55.6; 59.4             0.0057      55.8     0.0003
    south, warmth      61.6 (17 July)            57.0; 61.5             0.0462      55.5     0.0005
    north, warmth      64.2 (19 July)            56.5; 60.6             0.0013      57.4     0.0000

- So a best as high as 57.6 is not what a best of 61 does by itself: 5 deals in 1,000. And the best is
  not the point: by rain 58 of the 61 placings are above 50, and their mean, 53.3, stands 3.4 of the deals'
  wandering (0.96) above 50. With the years drawn again (one draw for all stations and placings) the mean
  runs from 51.6 to 55.2.
- Is the deal a sound yardstick for the placings taken together? On 80 made-up records with nothing in
  them (30 stations, the real pattern of wanting days, days shared between stations) the share of deals
  reaching the record's own figure was under 0.05 in 2 records for the mean, 3 for the best, 5 for the best
  run of 19 (4 expected), and the mean wandered by 0.37 where the deals told 0.41. Sound.
- The rise you describe is there: periods beginning in June 52.1 in the mean, on 1 to 19 July 56.3
  (drawn again: 53.5 to 59.2); July's less June's +4.2 where the deals give -3.7 to +3.6 (0.023 as far
  either side); the best run of 19 placings in a row, wherever it lies, is as high in 3 deals of 10,000.
  So the description is not more than the look can carry; "shows nothing" is less.
- What it is made of: with ten days left out after each period the mean of the 61 is 51.9 (0.02 of deals
  as high; drawn again 50.1 to 53.7) and July's 54.4 (51.6 to 57.3); with the classes within ten years
  52.7 and 54.9. So part is a spell running on past the period's end, part is not, and little of it is a
  matter of long stretches.
- What it is NOT: a line. The placings, the run of July and "the mean of the 61" were all chosen after the
  run; the deals answer for the picking of the best and of the run, not for my choosing to look.
- And the Seven Sleepers' own period (51.5; 0.25 of deals as high) is the 46th of 61: among the eleven-day
  periods of early summer it is one that tells least. The draft's last clause says that and is right.

**(d) "The south does not reach the services' 60 by this reading."** It is the sheet's sentence and the
rule is met (8.4 below 60, twice the give or take is 6.0). But the sheet fixed the period as 27 June to 7
July and noted that the day "is also given as 7 July because of the calendar change"; and your look has
the south at 59.3, 59.6 and 59.4 for the periods that begin on 6, 7 and 8 July, 57.6 in the mean for 1 to
19 July (drawn again: 54.1 to 61.3). A reader will take the sentence as "the services are wrong about the
south". Neither the line nor the look carries that. It needs "for the period fixed beforehand", and one
sentence that the look finds the south near 60 for periods a week or two later, picked after the run.

**(a) The lean.** "Cannot tell a lean of up to a quarter of a wet day in thirty from none" is the sheet's
telling and the upper mark is +0.251 (+0.260 with all my draws). Fair. Beside it: "the line I fixed fails
by a hair, and three neighbouring cuts pass by a hair". Two of the three do not pass by a hair: 0.1 mm
stands 2.41 give-or-takes from nought and is clear in 300 lots of 300; 2.0 mm 2.17, clear in 299; only the
rule of 100 years (1.98; clear in 223) is at the edge. And 0.1 mm is no look but a sealed line that held
(L9). The fair telling, I think: the fixed line fails, by the lot one time in five and by a large lot
always; the four cuts stand between 1.8 and 2.4 give-or-takes from nought; they are the same years and not
four witnesses; the line read is the one fixed. Your last two sentences there say the rest well.

**(b) Warmth.** The two fixed lines are told as the sheet says. The figure beside them is robustly clear
as reckoned (192 lots of 200) and not clear as soon as the day's mean or the neighbours are taken otherwise
(section 2). Say both. And the curve belongs here too: by warmth 59 of the 61 placings are above 50, mean
55.8; with ten days left out 53.2 (0.0075 of deals as high). The Seven Sleepers' period is the 26th.

**(e) Other sentences.**

    the draft                                              what I find                              verdict
    "holds nought, by 0.006"                               the middle lot; clear in 67 lots of 300  say the lot
    "is clear in none of the thirty"                       0 to 30 by the lot; none with all draws  say the lot
    "seven are clear by themselves"                        5 to 8 by the lot; 6 with 20,000 draws   loose
    "Neither all-stations rate calls for the rule (rain    warmth IS clear, so the rule is called;  told two
     is not clear; warmth is clear by half a point)"       its answer is "not said" (the            ways
                                                           difference holds nought)
    "Is the period special? ... No."                       the 46th and the 26th of 61              "nothing
                                                                                                    marks it out"
    "a wet day's own spell, shorter than at Oxford"        the figure is smaller (0.7 of Oxford's)  "smaller"
    "The warmth rates are uneven from stretch to           no more than chance does (0.24)          add
     stretch; I make nothing of the order"
    "I have read no station history"                       so; but the records have now been         add
                                                           looked at (section 2)
    the eleven and eight; 11.8, 9.8, 2.0; the hit rates,   as the run, the looks and the tally       true
    ranges, differences, the split, the choices moved      have them

## 4. The looks (looks281.py)

- Your `looks` run again through your program on my reading of the records: its 64 lines (before the part
  copied from the pilot) are yours to the letter, and its table of the 61 placings is yours to the byte.
- The same looks by my own code: the seven weeks split in two (rain 51.8 and 53.0, warmth 54.3 and 54.1,
  none clear); neighbours of 10 and 20 years (all stations 55.6 and 56.1; the south 52.3 and 54.4); the
  south below 49.6 N (6 stations: +0.098, 50.1, 55.3); a wet day at 2.0 mm (+0.120; rain rate 51.8); the
  rule of 100 years (24 stations, +0.134); stretch by stretch (section 2); the placings (section 1). All as
  yours. Stations clear by themselves: 6 with 20,000 draws (yours 7; 5 to 8 by the lot).
- The two swaps are sound as written: the split sets the length of the days after for the one call and
  puts it back (8 to 31 July is 24 days from the 12th day; 1 to 25 August is the 49 days with 24 left out);
  the neighbours swap the function your `period_classes` looks up when it is called, and put it back.
- "As if how many stood alone" is the mean square of one station's give or take over the square of the
  group's: 2.7 for the lean (mine 2.8), 6.1 for rain hits, 2.4 for warmth hits. Sound.
- looks-check.out shows that the looks run and give the planted lean back (+0.328 to +0.394 for +0.357)
  and no difference where none is planted. It cannot show more: its made-up stations share the year and
  not the day, so they count as if 9 to 23 stood alone where the real ones count as 2.4 to 6.1.

## 5. The tally rows (tally281.py)

Nineteen rows; each price is the sealed sheet's, each outcome the run's, each quoted line the run's line.
Held 11, failed 8; prices 11.79 in all, 9.84 for the fourteen above evens (eleven held), 1.95 for the five
at evens or below (none held). Flags: fair, with two things. L1's "failed by 0.006 at the lower mark"
should say that the mark is the lot's (a lot in five would have held; a large lot fails). S5's "sunk ...
by a give or take of 3.9 where I had reckoned 3 to 4" contradicts itself: 3.9 is inside 3 to 4; the wished
size is what sank it.

## 6. What would be the fair next thing

- Not more looks at these 144 years. The lean has had four cuts and the hit rates 61 placings.
- You are right that other German stations add no years. Two things do. **The years before 1882 at these
  same stations**, which the sheet shut out: 183 station-years of the summer window by rain at 13 stations
  (62 different years from 1781 to 1881; five or more stations in 17 of them; Jena 46, Putbus 29,
  Goettingen 23), and far more by temperature (Hohenpeissenberg 96 years, Leipzig 69, Jena 55). I counted
  them and reckoned nothing on them (pre281.py). They are thin for rain, and a fair sealed look: a line
  for the lean, and a line for what the curve suggests ("eleven-day periods beginning from 1 to 19 July
  tell of their 49 days: above 50 and clear"), priced knowing today's figures.
- **Or a far country's long records**, where the same years had other weather. That is a new study.
- What I would not do: move the period to 7 July on these records and call it a test. That placing was
  seen before it was chosen.

## Findings

1. REQUIRED. Section 4 of the draft: "A best of 61 overlapping placings picked after looking shows
   nothing". With the best taken in every deal a best as high as the record's comes in 0.0053 of deals (all
   stations, rain); the mean of the 61 stands 3.4 of the deals' wandering above 50; the yardstick is sound
   on made-up records with nothing in them. Tell the curve as a look that does show something (periods of
   early summer tell a little of the seven weeks after, most those beginning from 1 to 19 July; part of it
   a spell), and keep the clause that nothing marks out the eleven days from 27 June.
2. REQUIRED. "The south does not reach the services' 60 by this reading": add "for the period fixed
   beforehand (27 June to 7 July)", and say beside it that the look has the south at 59 to 60 for periods
   beginning on 6 to 8 July, picked after the run. As it stands a reader takes it further than it goes.
3. REQUIRED. L1 and the lot: say that the lower mark is -0.006 in the middle lot of 400 draws, that one
   lot in five calls it clear (67 of 300), and that 120,000 draws give -0.0075 to +0.260: the line fails.
   The same for "clear in none of the thirty" (none with all draws; 0 to 30 by the lot).
4. REQUIRED. "Three neighbouring cuts pass by a hair": 0.1 mm (a sealed line, L9) and 2.0 mm pass with
   room (2.4 and 2.2 give-or-takes; clear in 300 and 299 lots of 300); the rule of 100 years by a hair
   (223). Say so, and that the four are the same years.
5. REQUIRED. "A matter of the measuring? Neither all-stations rate calls for the rule (... warmth is clear
   by half a point)": warmth is clear, the rule is called, and its answer is that nothing is said, because
   the difference holds nought. One sentence, one way.
6. SUGGESTED. Warmth, all stations, the 49 days: say that it is clear in nearly every lot (192 of 200) and
   by one reckoning of four (55.2 with the mean of highest and lowest; 55.6 and 56.1 with other
   neighbours).
7. SUGGESTED. Put what the records showed into the reading in place of "I have read no station history"
   alone: no copies; two doubtful runs of noughts and one doubtful summer, which move nothing; steps no
   larger than chance at 1.0 mm; the 0.1 mm cut touched by the reading and kept by the ten-year guard; the
   day's mean reckoned differently by decade.
8. SUGGESTED. "The warmth rates are uneven from stretch to stretch": add "no more than chance does" (0.24).
9. SUGGESTED. Words: "seven are clear by themselves" (five to eight by the lot); "Is the period special?
   No." (nothing marks it out); "shorter than at Oxford" (smaller).
10. SUGGESTED. Tally: L1's flag should name the lot; S5's flag contradicts itself on the give or take.
11. SUGGESTED. The next thing, if any: a sealed look at the years before 1882 at these stations (thin by
    rain), or another country; not the placing of 7 July on these years.

## What I did not check

- Station histories, and the service's own account of QN_4 and RSKF (the meanings I give are from memory).
- Your self-check, pilot, count and calibration as now sealed: I ran them in job 127 before cases 9 and 10
  were added and did not run them again.
- Whether the tie the curve shows is weather or something in how the records were kept beyond what
  section 2 tried (the ten-year classes keep most of it).
- Winter's lean and the differences with lots of my own (none is near a verdict).
- The prices as beliefs, and the page.

## Commands and files

All under the check folder, s281: rec281.py (my reader of the 31 files), core281.py (my own measure),
seal281.py (the seal; the run through your functions), score281.py (my scoring; your run held to it),
lots281.py (lots of draws and deals; whole years dealt), best281.py (the 61 placings under the deals),
nullpl281.py (the deal held to made-up records with nothing in them), records281.py (the records
themselves), looks281.py (your looks both ways), tally281.py (the tally rows), pre281.py (which years
before 1882 are on record), lookup281.py (every figure of this report looked up in those outputs and your
files), wrap281.py (re-fills lines that had grown too wide; changes no word). Each run as `timeout N nice
-n 19 <python> -I -B prog.py > out/prog.out`. Outputs in s281/out; copies of programs, outputs and this
report in s281/rep; my copy of the records' columns, the run made again and the table of placings your
`looks` wrote for me are in s281/work only.

## Closing checks

- Nothing changed under me: the 53 files I marked at my start (the sealed sheet and its first form, the
  seal's two files, the note on earlier work, the program and the two scripts beside it, the five outputs,
  the looks with their two outputs and the table of placings, the draft reading, the tally file, the
  cache, the two lists, the 31 station files) have the same sums at the close (start281.sha, end281.sha).
- Nothing of yours edited, written or run as a mode. Your `looks` wrote its table of placings into my work
  folder, not yours. Nothing of mine is left running. The error files of all runs are empty and removed.
- The report: plain ASCII, no line over 118, no address, no harness path, no identifier (sweep: 0); the
  words I keep out of my files: 0 in report, programs and outputs. The names pass on s281/rep and on the
  whole folder: clean. The records' columns, the run made again (which holds your words and the stations'
  names) and the table of placings are in s281/work and not in s281/rep.
- lookup281.py: 320 figures in the report; 4 not found as they stand: 1,000 (twice, once with a comma
  after it: "5 deals of 1,000"), 124 (a report's number), 94 (from 0.065 and 0.059 either side). The
  look-up shows only that a figure stands somewhere in my outputs or your files; I also read each table
  against its output once.

My slips:

- In my design read (report 127) I did not ask for a line, with a range of its own, on the 61 placings
  taken together. The sheet asked "more than any other eleven days of early summer would?" and answered
  only by the rank of one placing. Today's plainest figure (the placings' mean, 3.4 of the deals'
  wandering above 50) is therefore a look and not a line. That gap was mine to see.
- score281.py first could not hold seven of your lines to mine figure for figure, because my wording
  lacked numbers that stand in your words ("days 11 to 40", "60 or more"). I gave my lines the same
  numbers and ran again; then all 92 lines were held.
- records281.py first left warnings in its error file (a decade with no station on record gives an empty
  mean, which is meant); silenced for that case and run again, the output the same.
- Two outputs first carried a station's name with a word I keep out of my files; I cut the names at the
  bracket and ran the two programs again (the arrays they keep are the same, checked).
- lots281.py, part C, makes one set of deals that it never uses before the sets it does use. It wastes
  some random numbers and changes no figure.

Counts: REQUIRED 5, SUGGESTED 6.

Finished 08:16 UTC, 17 December 2026 (the shell's clock).

FINISH 11 (REQUIRED 5, SUGGESTED 6)
