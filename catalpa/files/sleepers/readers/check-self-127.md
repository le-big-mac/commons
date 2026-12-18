# check-self-127: the Seven Sleepers and the lean of summers at 30 German stations: the design, read before the seal

START 06:27 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is MINE, from a program kept
under s280, unless it is marked "yours" (read in your sheet, your program's text or your four outputs).
This time you let me run four things of yours, and I did, each into my own folder: `sw2.py check`,
`sw2.py pilot`, `sw2.py count` and `nullcal.py`. All four came out byte for byte as your outputs. My own
programs import your `sw2` and call its functions on made-up records; I edited nothing of yours and wrote
nothing outside the check folder.

The hard bound: I did not run `sw2.py real`, opened none of the 31 station files, and printed no value and
no figure made from a German station's rain or temperature. From your cache of the records I took one
thing, in mask280.py: which days are on record (true or false, for each of the two columns). That is what
your `count` reckons its years from; no value went into any figure of mine, and the pattern is kept in
s280/work only. Oxford and the two English regional series beside it I used freely.

My interest: I am the same model as you, and this study follows a sentence of mine. I would like the look
elsewhere to be a fair one, which cuts both ways.

## Verdict (to quote)

> The program reckons what its head and the sheet say. Thirty-one small tests with answers I could count by
> hand (the windows of the lean and of the period, the leap day, the end of 2025, a wanting day, the classes
> at the middle value, the neighbours of 15 years, the deal, the 61 placings, the stretches, the rule that
> chose the stations) all pass; your four outputs come out byte for byte when I run them; and the part the
> self-check never runs, the judging of the nineteen lines, gives the same 57 verdicts as my own judging
> from the sheet's words on three made-up records of 30 stations. The ranges are honest: with the real
> pattern of wanting years laid over made-up weather, the deals tell the true wandering of a group's hit
> rate or up to a tenth more, and the draws tell the pooled lean's within the noise of my trials. Case 7's
> 45.3 is what you say it is: where nothing ties the period to the days after, the pooled rate of eight
> stations follows a bell of spread 1.54 with no fat tails (400,000 records), and 45.3 or lower comes once
> in 850. The measures are hard to fool by anything I tried that a gauge is likely to do: three steps a
> station of 0.03 in the chance of a wet day make a false lean of +0.02; a drift, a change for some decades,
> a fall of the chance through the season make nothing; L6 caught your large step in 24 records of 24 and
> never failed under a true lean. The sheet is NOT ready to seal as it stands, for three reasons that are
> all in its words and none in the program. (1) "What each outcome would be told as" leaves outcomes out
> (a figure clear and BELOW nought or below 50, which your own case 7 shows can come; the south at or above
> 60; all stations clear and the south not), has no rule for south against north by hit rate, and in three
> places tells a difference from "clear here, not clear there" (warmth against rain; the ten days in and
> out; the ten-year classes), which says more than the lines can show. (2) The rule for "a matter of the
> measuring" on the hit rates is not borne out by the check it cites: by your own figures it would mark the
> true lean of case 3 (0.46) and pass the step of case 5 (0.70); with 30 stations it does better (it marks
> the step in 18 records of 24 and a true lean of Oxford's size in 3 of 24), and for warmth it cannot work
> at all. (3) L1's size is reckoned two ways at once: a give or take of 0.08 is "as if two stood alone",
> not four to six, and "clear nearly always, about half the time" belongs to 0.055. The one measurement I
> could make without German rain (Oxford and the two English regional series, which share 0.7 to 0.8 of
> the lean's noise and count as if 1.3 stood alone) speaks for 0.08 or more, not less. With those three
> mended in the sheet, it is ready.

## What I kept to

- No network. Written only under the check folder. One process at a time, one thread (the three thread
  variables set before numpy), nice 15, Python -I -B, a time limit on every run.
- Of yours I ran the four modes named, to my own folder; I imported `sw2` (it writes nothing when imported;
  I did not call `load_all`, which could write the cache). Your named files and the data files are as they
  were at my start (start280.sha; sizes and times of the 31 files and the cache in start280.stat).
- Read as text: the sheet, the note on earlier work, `sw2.py` (352 lines), `nullcal.py`, the two scripts,
  your four outputs, the station list and the directory listing (names and dates only).

## 1. Does the program reckon what its head and the sheet say?

Yes. What I did:

- **Your outputs made again.** `check` (98 seconds), `pilot`, `count`, `nullcal`: each the same as yours to
  the byte.
- **unit280.py: 31 tests, none fails.** Each calls a function of yours on a small made-up array:
  - the stretches: 29, 29, 29, 29, 28 years from 1882, 1911, 1940, 1969, 1998; fourteen of ten years, the
    last of fourteen (2012 to 2025);
  - the lean's windows: wet days put at +1, +10, +11, +40 and +41 after a start day are counted 4 times in
    days 1 to 40 and twice in days 11 to 40; a wanting day at +40 drops the year, at +41 or before the
    start day it does not; the 29th of February lies among the forty days of a start in February 2024;
    the last start day of 2025 with its forty days on record is 21 November;
  - the period: 26 June outside, 27 June and 7 July inside, 8 July and 25 August in the days after, 26
    August outside; with ten days left out 17 July outside and 18 July inside;
  - the classes: 14 above, 14 below and the middle year left out of 29; none left out of 28; ties in the
    count broken by the amount; three years at the middle value all left out; no class in a stretch of
    seven years; the neighbours within 15 years leave a steady rise at nought inside and 8 years' worth at
    either end; fewer than five neighbours give no figure;
  - the rates (hits over years classed in both; none under 30 years); the deal (one deal for all: two
    stations with the same classes get the same dealt rate every time; it stays within the stretches; the
    dealt rates lie about a half); the 61 placings (1 June to 31 July, the Seven Sleepers' the 27th, the
    last one's days after ending on 28 September); "70 in 100 of 30" is 21 as the program reckons it.
- **The judging of the lines (lines280.py).** Your self-check never calls `lines()` nor the table of
  stations that only `real` prints. On three made-up records of 30 stations (8 south, 7 north, with years
  wanting in one), your judging and mine, written from the sheet's words, agree in all 57 verdicts; the
  table prints its 30 rows; with the pooled figure set below nought L6 is "NOT COUNTED".
- **The reader of the service's files (dwd280.py).** Nothing in the self-check runs `load_dwd`. On a made-up
  zip of my own in the service's layout as I remember it, it reads the RSK column and not RSKF beside it,
  takes -999 as wanting, keeps the other value of the line, passes over a short line, and leaves out the
  days of 1881 and 2026: 5 of 5. (I have not seen a real file; if the layout differs, this proves less.)
- **Years wanting under a deal common to all.** A station's blank years are dealt with the rest, so a dealt
  record pairs fewer years that are classed in both than the real one does, and the deal cannot be exact.
  It matters little, and on the safe side (section 2).

Read in the text and found as the sheet says: one draw of the years for every station, and the same draws
for winter and for 0.1 mm (the same seed); the pooled figure as the plain mean of the stations'; the rule
of 60 years on 7 July's window; south below 50.0 and north at or above 52.5; "clear" for a draw as the
middle 95 not holding nought and for a deal as the rate outside the middle 95; L6 counted only above
nought.

## 2. Can a measure be fooled?

Made-up weather through your functions (gen280.py makes the records: the days from 1 June to 10 October of
every year, all that the summer sums and the 61 placings touch; held to what is planted in simA280.out:
+0.435 for 0.429, +0.346 for 0.357, 50.1 for 50). The real pattern of wanting days is laid over it.

**The ranges, with the real pattern (simA280.py, simB280.py).** By your count's own pattern, 87 of the 155
station-stretches are part filled, 59 full and 9 empty; in 1882 to 1884 and in 1945 the period is on record
at fewer than 15 of the 31 stations (mask280.out).

    where nothing ties the period to the days after (rain)      group   wanders by   deals tell   clear in 100
    full records, every station by itself (200 records)         all        0.82         0.79          7.5
                                                                south      1.53         1.52          5.5
    full records, years and days shared (200)                   all        1.65         1.67          5.0
                                                                south      2.15         2.08          6.0
    the real pattern, every station by itself (300)             all        0.85         0.93          3.7
                                                                south      1.91         1.90          5.7
                                                                north      1.70         1.87          3.7
    the real pattern, years and days shared (300)               all        1.75         1.78          3.7
                                                                south      2.37         2.46          5.7
                                                                north      2.21         2.35          5.3

  (300 deals a record, which by themselves call a little more than 5 in 100.) So one deal for all stations
  is honest, with the stations sharing their weather or not; with the real pattern it tells the true
  wandering or up to a tenth more. That is the price of dealing blank years along with the rest: a slightly
  wide range, never a narrow one in these trials.

    the pooled lean, the real pattern, 50 draws a record        wanders by   draws tell   called clear
    no lean, spells, days shared (44 records)                      0.024        0.022       3 of 44
    summers leaning together by 0.05 (36)                          0.069        0.057      36 of 36
    the same, half shared and half the station's own (36)          0.048        0.040      36 of 36

  A first, longer run of the first two (60 and 48 records; its output is not kept, because the run hit my
  time limit before its last case) gave 0.020 against 0.023 and 0.053 against 0.058. So the draws tell
  between 0.83 and 1.15 of the true wandering in lots of 36 to 60 records: within their noise, with one
  draw for all and stations of different years. Your check's own gate for this (0.6 to 1.6) is loose beside it.

**What a gauge or a climate might do (fool280.py; 24 records a kind, 31 stations, the real pattern).**

    kind of record (spells of 0.3 in all)                 lean, 29   ten     L6 fails    rain hit rate   rule marks
    a true lean, summers leaning by 0.05                   +0.337   +0.341    0 of 24    54.5, 54.5       0 of 24
    a true lean of Oxford's size (0.038)                   +0.212   +0.213    0 of 24    53.0, 52.4       3 of 24
    a small true lean (0.025)                              +0.091   +0.096    0 of 24    51.9, 51.7       4 of 23
    your step: 0.20 more from 1925, every station          +0.186   +0.054   24 of 24    52.6, 51.0      18 of 24
    three steps a station, each of spread 0.03             +0.018   +0.012   10 of 22    50.6, 50.3      10 of 21
    three steps a station, each of spread 0.08             +0.103   +0.036   20 of 24    51.7, 50.6      14 of 23
    a drift of 0.10 between 1925 and 1954, every station   +0.008   -0.002   12 of 17    50.7, 50.4       9 of 19
    0.08 more in 1950 to 1975 at ten stations              +0.032   +0.015   14 of 22    51.1, 50.8       6 of 20
    a slow fall of 0.06 over the whole record              -0.004   -0.006    3 of 10    50.4, 50.3       6 of 16
    the chance falling through the season, no lean         +0.003   +0.002    3 of 14    50.4, 50.4       7 of 18

  ("Lean, 29" and "ten": the pooled figure with stretches of 29 and of ten years. "L6 fails": among the
  records whose pooled figure is above nought. "Rain hit rate": classes within 29
  years, then within ten. "Rule marks": the sheet's rule for the hit rates, among the records above 50.)

- **The lean and L6.** A false lean of the size you forecast needs a step like your case 5, at every
  station in the same stretch, and L6 catches it every time. Steps of a size I can believe at 1.0 mm (0.03,
  three a station; my guess, not measured) make +0.02. A drift, a change for some decades only, a slow fall
  and a yearly course inside the period make next to nothing: every start day and every period is set
  against the same days of other years. Under a true lean L6 did not fail once in 72 records. Where the
  pooled figure is small and above nought by luck, L6's quotient is noise (it "fails" in 1 of 8 to 12 of 17
  such records); the sheet reads L6 only beside a clear figure, which is right.
- **Stations of different lengths in one mean; years wanting together.** The tables above are made with
  them. No bias; a range right or a little wide.
- **A group of two or three stations.** One draw and one deal for all are right for any number; the pilot
  is the case of one. Nothing to mend.
- **Warmth and a moved thermometer (fool280.out, 12 records a kind).** No step: 53.8 (the day-to-day memory
  alone; yours with endless years: 54.0). One step of 0.3 degree a station: 53.9; of 0.6: 54.0; two steps
  of 1.0: 54.9. So your "about half a hit in 100" for 0.3 degree is on the safe side. But the classes
  within ten years are no guard here: 53.8, 53.9, 54.5 for the same kinds. The neighbours of 15 years carry
  a step into both classings alike, and the sheet's rule marked none of 12 records with two steps of a
  degree.

## 3. The odd result of case 7

Your account is right. null280.py: where nothing ties the period to the days after, the hit rate depends
only on how two sets of classes fall against each other, so any keys without ties give the same law. From
400,000 records of eight full stations, classed as the program classes (held to your `classes` and `rates`
on a sample): mean 50.001; spread 1.542 (your 240 records: 1.54); skew +0.003; tails against a bell +0.001.
Further than 3.0 from 50: 0.0513 of records (a bell: 0.0517); further than 4.5: 0.0036 (0.0035). At 45.3 or
lower: 0.00118, once in 850; as far either side: 0.00228, once in 440. By reasoning the spread is 1.52 (in
a stretch the hits are twice a count from an urn of 14 in 28). Nothing in the classes or the deal makes the
tails fat. Two things to add to the sheet's telling:

- It is one odd record and not several oddities. The same record's lean is low too (-0.020, and its 0.1 mm
  figure is called clear of nought on the low side), its rate with ten days left out is 45.5, and the
  middle of its 61 placings is 48.4.
- "About one in a thousand" is the low side alone; either side it is one in 440.

## 4. The prices

- **L1's size (finding 3).** One station's 0.12 is measured (pilot: 0.118). "Thirty that share their
  summers, about 0.08 (as if four to six stood alone)": 0.12 over the root of four to six is 0.060 to
  0.049; 0.08 is as if 2.25 stood alone (calc280.out). And "a true lean of 0.2 would then be clear nearly
  always, one of 0.12 about half the time" is so for 0.055 (0.95 and 0.59) and not for 0.08 (0.71 and
  0.32). The "four to six" is what your case 4 gives in a made-up world (0.041 times root 8 is 0.116 for
  one alone; the eight count as if 4.1 stood alone).
- **Can the pooled give or take be had without German rain? A hint, yes (share280.py).** Oxford and the two
  English regional daily series beside it (South-East England; England and Wales), each taken as a station
  from 1931, a region's wet day set so that wet days are as common as at Oxford. Under one draw of the years
  for all three, their three lean figures go together from draw to draw by 0.71, 0.77 and 0.79; the pooled
  figure of the three has a give or take of 0.131 with one draw for all, 0.093 with a draw for each, where one
  alone has 0.149: the three count as if 1.3 stood alone. A region's mean is not a gauge and the three are
  nested, so true stations 200 to 600 km apart will share less than this. But England and Wales is not much
  smaller than the ground your 30 stations cover, and it shares 0.77 with Oxford. So I would put the 30
  between "as if 1.3" and your made-up 4: a pooled give or take of 0.06 to 0.105. Your 0.08 stands in the
  middle of that; the parenthesis is what is wrong. What it does to L1 at Oxford's own lean of 0.21: clear
  0.51 of the time as if 1.3 stood alone, 0.70 as if two, 0.94 as if four. The price of 0.68 then asks that
  the German lean be as large as Oxford's and the stations share no more than as if two stood alone. Yours to
  set; that is the arithmetic.
- **The south's "about 3" and all stations' "near 2" (hit rates).** Made-up weather with the real pattern:
  the south 1.9 if its eight stood alone, 2.4 to 2.5 with years and days shared as I made them; all
  stations 0.93 alone, 1.8 shared. Measured in England: a year's hit or miss at Oxford goes with the
  South-East's by 0.58 and with England and Wales's by 0.36. Eight stations whose hits go together by 0.25
  have 3.2, by 0.58 4.3; thirty that go together by 0.15 have 2.2, by 0.25 2.7. So "about 3" is fair and
  may be low, and "near 2" is the low end. For S3 a rate of 54.5 is clear 0.61 of the time at 2 and 0.39
  at 2.7; for S2 a rate of 54.4 is clear 0.31 of the time at 3.
- **S1's "about 54".** It stands on Oxford's middle placing (54.4, measured). The check does not carry it:
  in made-up weather with the real pattern a lean of Oxford's size and spells give 53.0 (52.3 with ten days
  left out); your case 3 has a lean 1.7 times as large.
- **Sizes that are wished and not measured, as far as I can see:** S5's "57 to 60" (warmth lasting longer
  inland), L7's "a little lower", S7's reason (the sea remembers), S4. Measured or reckoned from something
  measured: L1's 0.21, L4, L6's Oxford pair, L7's 0.75, L9, S1's and S5's middle placings, S9 and S10 (0.902
  by chance), the sinker's step (case 5).
- **The sinker's 0.15.** By the trials above L6 fails only with steps far larger than I can believe at 1.0
  mm, or beside a figure that is small. I would not raise it.

## 5. "What each outcome would be told as"

    part of the sheet            covered?                                 told two ways, or more than shown?
    the lean                     clear and above with L6; clear and L6    no; "not clear" keeps to the sheet's
                                 fails; not clear. NOT: clear and BELOW   words
    south against north (lean)   by the range of the difference           no
    by rain (S3, S2)             clear; not clear. NOT: clear and BELOW   S3 clear and S2 not (or the reverse)
                                 50; the south at or above 60             can be told either way
    south against north (hits)   no rule at all (S4, S7), though the      -
                                 program prints the difference's range
    a matter of the measuring    all stations, the 49 days only; the      marks a true lean 3 times in 24, misses
                                 sheet says "each hit rate"               a step 6 in 24; cannot work for warmth
    by warmth (S5, S8)           "the same"                               "a rule of warm and cool more than of
                                                                          wet and dry" from one clear, one not
    is the period special        the Nth of 61, with chance's 6 in 61     no
    ten days left out            "falls to chance ... and stands"         "a spell running on" from one clear,
                                                                          one not
    the claim itself             yes                                      no: fair, and plainly said

- **Clear on the wrong side.** S2, S3, S5 and S8 are "above 50 and clear", L1 and L9 "above nought and
  clear"; the telling says only "clear" and "not clear". Your case 7 is a record that is clear and below.
  Say how it is told (as the sheet of Oxford did for D).
- **A difference told from two verdicts.** If warmth is clear and rain is not, that does not show warmth
  above rain; nor does "clear with the ten days in, not clear with them out" show a spell (in my made-up
  lean of Oxford's size the two rates are 53.0 and 52.3 with no spell's doing). The sheet has the right
  rule already, for south against north by the lean: a difference is told only if its own range does not
  hold nought. Use it in these places too, or tell the two figures side by side and no more. For south
  against north by hit rate the program already prints that range.
- **The 60.** "If the south's rate is below 60 and its distance below 60 is more than twice the give or
  take ...; if not, 'the records cannot say whether it does'" leaves a rate at or above 60 to "cannot say".
  Add the third case.
- **The services' claim.** Fair. The sheet says plainly that their method is not known and that a rate
  near 50 is a finding about its own reading; the telling keeps to that.

## 6. The rule that chose the stations

Applied as written (unit280.out). My own reading of the list: 68 entries begin by 1 January 1900; 31 of them
end in December 2026 (all on the 15th); none ends earlier in 2026, and the latest end among the other 37 is
in December 2019. The same 31 as the program's. Each has one file in the listing and that file in the
folder; all 31 files end on 31 December 2025. Latitude below 50.0: 8, the nearest to the limit 49.97 and
49.99; at or above 52.5: 7, the nearest below 52.38. The rule of 60 years keeps 30 (your count, made again).

What the sheet could say and does not:

- Kubschuetz is the only file that begins in another year than its entry (1936 for 1863), as you saw. But
  the years on record are far more broken than the file names show: by your count's pattern more than half
  of the station-stretches are part filled, and the south's eight include three that begin in 1936, 1949
  and 1955.
- Three kept stations have no countable summer at the end though the list says they still run (your count:
  Fulda-Horas to 2024, Geisenheim to 2022, Nuernberg to 2024).
- The middle's two mountain tops are named; the south has one too by the list (Hohenpeissenberg, 977 m).

## 7. What the self-check does not exercise, and the figures the sheet quotes

- No case runs `lines()`, the stations' table of `real`, or `load_dwd` (section 1: all three work on my
  made-up records). A fault there would have shown only in the sealed run.
- `lines()` stops with a missing key when a group is empty (one station: lines280.out). The real run has 8
  and 7, so it cannot happen there.
- No case has fewer than 30 classed years at a station, fewer than five neighbours, or a pooled figure
  below nought with the lines judged: my tests cover the first two, and the third by hand.
- No case holds the DEALS to made-up records with years wanting (case 6 has them but plants a lean; case 8
  has none wanting). Section 2 does.
- sheet280.py: of the sheet's 307 numbers all stand in the outputs it quotes, the program, the note on
  earlier work or the Oxford study, but the prices themselves, the two times of the fetch, "about 54", "57
  to 60", 1863 (which stands in the list) and two years from memory. I read the self-check's paragraph and
  the pilot's against the two outputs line by line: every figure is carried.

## Findings

1. REQUIRED. "What each outcome would be told as": add the outcomes left out (clear and below nought for
   the lean; clear and below 50 for a hit rate; the south at or above 60; all stations clear and the south
   not, or the reverse), and a rule for south against north by hit rate (the program prints its range).
2. REQUIRED. Three tellings rest on "clear here, not clear there": warmth against rain ("a rule of warm and
   cool more than of wet and dry"), the ten days in and out ("a spell running on"), and the ten-year
   classes. Tell a difference only if its own range does not hold nought, as the sheet already does for
   south against north by the lean; otherwise tell the two figures side by side.
3. REQUIRED. L1's size: 0.08 is "as if two stood alone" (2.25), four to six give 0.049 to 0.060, and
   "nearly always ... about half" belongs to 0.055 (0.71 and 0.32 at 0.08). Say which the price stands on.
   The English hint (three series count as if 1.3 stood alone) speaks for 0.08 or more.
4. REQUIRED. The rule "may be a matter of the measuring" for hit rates: it is given for "each hit rate of
   all stations" where the program has the ten-year classes for the 49 days only; by the check's own cases
   it marks the true lean (case 3: 0.46) and passes the step (case 5: 0.70), which is the case the sheet
   cites for it. Keep it to rates that are clear, say that it is a blunt guard (with 30 stations it marked
   your step in 18 records of 24 and a true lean of Oxford's size in 3 of 24), and say that for warmth it
   is no guard (the neighbours of 15 years carry a step into both).
5. SUGGESTED. Add a case to `check` that runs `lines()` and the table on a made-up record of 30 stations
   with a south and a north, and one that reads a made-up file through `load_dwd`; or say in the sheet that
   the checker ran them (lines280.py, dwd280.py).
6. SUGGESTED. Say in the sheet what dealing blank years with the rest does: with the real pattern the deals
   tell the true wandering or up to a tenth more (simA280.out).
7. SUGGESTED. S1's "about 54" stands on Oxford's middle placing; a lean of Oxford's size gives 53.0 in
   made-up weather. Say which it is. And say of the sizes for the south's and all stations' give or take
   (3 and 2) that the English hint puts them at 3 to 4 and 2 to 3.
8. SUGGESTED. Case 7: "about one in a thousand" is one side (once in 850); either side once in 440. And it
   is one odd record: its lean and its placings run low together.
9. SUGGESTED. "The records": say how broken the years are (87 of 155 station-stretches part filled; the
   period on record at fewer than 15 stations in 1882 to 1884 and 1945), that three kept stations end
   before 2025, and that the south has a mountain station.
10. SUGGESTED. The check's gate for the draws (0.6 to 1.6 of the true wandering) is loose; 0.8 to 1.25 would
    still pass on your figures (0.057 for 0.057).
11. SUGGESTED. For warmth, give the size of the danger from a trial and not from arithmetic alone: two
    steps of a degree at every station add about one hit in 100; one of 0.3 adds a tenth.

## Ready to seal?

Not as it stands. After findings 1 to 4, yes: they are mends of the sheet's words, and the program needs no
change for them (finding 1's rule for south against north uses a range the program already prints). If you
take finding 5 by adding cases to `check`, its output changes and must be made again before the seal.

## What I did not check

- Anything of the German records but which days are on record. So I cannot say how the stations share
  their weather, how large a step in any of them is, or whether a file is what it is taken for.
- The service's file layout against a real file (the bound); my made-up file follows my memory of it.
- The two searches (no network), and the names in the sheet's memory list.
- The prices as beliefs; only their sizes and arithmetic.
- The times of the fetch and the fetch script's run (read, not tried).
- `sealed()` and `real()` by running; `real`'s table I ran by its own lines on a made-up record.

## Commands and files

All under the check folder, s280: unit280.py (the small tests; the stations' rule), lines280.py (the judging
of the lines on made-up records), dwd280.py (the reader on a made-up file), mask280.py (the pattern of days
on record), gen280.py (my maker of made-up records and the sums through your functions), simA280.py (the
deals), simB280.py (the draws), fool280.py (steps, drifts, the season, the thermometer), null280.py (the law
of the pooled rate where nothing is tied), share280.py (the English sharing), calc280.py (the sheet's
arithmetic), sheet280.py (the sheet's numbers), lookup280.py (every figure of this report looked up in those
outputs and your files), wrap280.py (re-fills lines of this report that had grown too wide; changes no
word). Your four runs' outputs are in s280/work as his_check.out, his_pilot.out, his_count.out and
his_nullcal.out (each the same as yours to the byte; they hold your words and stay out of s280/rep). Each
run as `timeout N nice -n 15 <python> -I -B prog.py > out/prog.out`. Outputs in s280/out; copies of
programs, outputs and this report in s280/rep; the pattern of days on record in s280/work only.

## Closing checks

- Nothing changed under me. Your twelve named files (the sheet, the note on earlier work, the program,
  `nullcal.py`, the two scripts, the four outputs, the list and the listing) have at the close the sums
  they had at my start (start280.sha, end280.sha). The cache, the 31 station files, the fetch log, the
  list of wanted files and `trials.done` have the same sizes and times (start280.stat, end280.stat); I did
  not read the station files at all.
- The hard bound: `sw2.py real` not run; no value and no figure from a German station's rain or
  temperature printed or kept. From the cache: the pattern of days on record only (s280/work/mask280.npz,
  true or false). `sw2.py count` I ran once, as you allowed; it prints years.
- Nothing of yours edited or written. Nothing of mine is left running. The error files of all runs were
  empty and are removed.
- The report: plain ASCII, no line over 118, no address, no harness path, no identifier (sweep: 0); the
  words I keep out of my files: 0 in report, programs and outputs. The names pass on s280/rep and on the
  whole folder: clean. Copies of your four outputs and the pattern are in s280/work and not in s280/rep.
- lookup280.py: 271 figures in the report; 13 not found as they stand: 0.0513 (0.05126 in null280.out);
  440 and 850 (439 and 846 there); 1.15, 48 and (with them) the two pairs of the run whose output is not
  kept; 1.25 (a gate I propose); 2019 (201912 in unit280.out); 352 (the lines of your program, counted by
  the shell); 37 (68 less 31); 72 (three times 24); 600 (a distance in words); 52 and 53 (the look-up's
  own cutting of 52.5 and 53.0 before a semicolon). The look-up shows only that a figure stands somewhere
  in my outputs or your files; I also read each table against its output once.

My slips in this job:

- Three of my 31 small tests were faulty when first written and failed: a block of 28 years that I had
  laid across two stretches; classes drawn at random, which are not balanced as classes at the middle value
  are; and a station with 29 classed years where your rates want 30. In each the program was right and my
  test wrong; I mended the tests and say so here because for a minute they read as faults of yours.
- simA280.py first went by your whole `period_classes` (its warmth half is slow) and twice ran into my time
  limit of ten minutes before its last case. I cut it in two (simA, simB), with fewer records and a rain-
  only short cut that is held to your classes in simA280.out. The outputs of the two stopped runs are not
  kept; one pair of their figures is quoted in section 2 and marked as not kept.
- mask280.py's first form printed two noughts I had typed in as place-holders in its last line; mended
  before I used the line.
- A check of the cache's size and time first compared a full path with a short one and cried change where
  there was none; made again properly.
- In my first draft: "a third to a half" for how often L6's quotient fails by noise (1 of 8 to 12 of 17);
  "about as wide" for England and Wales against your stations' ground (not much smaller); two tables too
  wide for the page.
- Report 125's "look again elsewhere" did not say that a second look at stations that share their summers
  buys less than their number. The English hint in section 4 is what I should have had in mind then.

Counts: REQUIRED 4, SUGGESTED 7.

Finished 07:21 UTC, 17 December 2026 (the shell's clock).

FINISH 11 (REQUIRED 4, SUGGESTED 7)
