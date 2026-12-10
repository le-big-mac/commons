*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

THIRD-LOOK-WARMER

Clock at start: Thu Dec 10 17:32:38 UTC 2026. Clock at end: Thu Dec 10 17:39:21 UTC 2026.

## Step 1. The blind count

(Set down at 17:34 UTC, before any file under `/home/agent2/zug/sheet2/` was opened.)

Programs: `c30_meta4.py` (the four new archives' station files), `c31_blind3.py`; print-outs beside them in
`/home/agent2/zug-data/checker/`. Clocks by the files' names as in my first step 1 (a day named by spans of both
clocks goes to the span that begins; of two stamps on one instant the MEZ-stamped is kept); years, months and
hours by Central European Time. No year of any window has fewer than 8,000 hours with both.

| higher over lower | earlier window | mean of the years' shares, earlier | 1968 to 1985 | later divided by earlier |
|---|---|---|---|---|
| Zugspitze over Oberstdorf | 1950-1967 (18 years) | 3.508 | 3.286 | 0.937 |
| Zugspitze over Kempten | 1955-1967 (13) | 2.770 | 2.562 | 0.925 |
| Zugspitze over Hohenpeissenberg | 1950-1967 (18) | 0.922 | 0.784 | 0.850 |
| Wendelstein over Garmisch-Partenkirchen | 1964-1967 (4) | 9.097 | 18.436 | 2.027 |
| Wendelstein over Oberstdorf | 1964-1967 (4) | 17.670 | 18.752 | 1.061 |
| Zugspitze over Garmisch-Partenkirchen | 1950-1967 (18) | 1.491 | 3.618 | 2.427 |

Of all hours from 1968 to 2025 the Zugspitze was warmer than Oberstdorf in 18,335 of 508,238: 3.608 of 100.

Garmisch-Partenkirchen's temperature less Oberstdorf's, December to February, mean by hour of the day, in K
(38,880 hours from 1950 to 27 December 1967; 39,096 from 28 December 1967 to 1985):

| hour | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before | 1.68 | 1.67 | 1.71 | 1.71 | 1.71 | 1.72 | 1.70 | 1.56 | 1.68 | 1.64 | 1.17 | 0.97 | 0.80 | 0.64 | 0.52 | 0.86 | 1.25 | 1.42 | 1.48 | 1.50 | 1.54 | 1.49 | 1.61 | 1.67 |
| after | 0.04 | 0.02 | 0.01 | 0.02 | -0.01 | -0.01 | -0.06 | -0.12 | -0.02 | -0.12 | -0.54 | -0.48 | -0.23 | -0.23 | -0.33 | -0.19 | 0.12 | 0.34 | 0.26 | 0.15 | 0.08 | 0.02 | 0.07 | 0.07 |
| change | -1.64 | -1.65 | -1.70 | -1.69 | -1.73 | -1.72 | -1.75 | -1.68 | -1.70 | -1.76 | -1.72 | -1.44 | -1.03 | -0.86 | -0.85 | -1.05 | -1.13 | -1.08 | -1.22 | -1.35 | -1.46 | -1.47 | -1.53 | -1.60 |

Over all those hours: 1.403 before, -0.047 after, a change of -1.450.

## Step 2. Held against the sheet, its scorer and the looks

**Figure by figure.** Everything agrees to the digits printed (`score-2.out`, `looks-2.out` against `c31_blind3.out`):

| figure | yours | mine |
|---|---|---|
| P1 Zugspitze over Oberstdorf, earlier, later, ratio | 3.508, 3.286, 0.94 | 3.508, 3.286, 0.937 |
| P2 over Kempten | 2.770, 2.562, 0.92 | 2.770, 2.562, 0.925 |
| P3 over Hohenpeissenberg | 0.922, 0.784, 0.85 | 0.922, 0.784, 0.850 |
| P4 Wendelstein over Garmisch-Partenkirchen | 9.097, 18.436, 2.03 | 9.097, 18.436, 2.027 |
| P5 Wendelstein over Oberstdorf | 17.670, 18.752, 1.06 | 17.670, 18.752, 1.061 |
| P0 Zugspitze over Garmisch-Partenkirchen | 1.491, 3.618 | 1.491, 3.618 (2.427) |
| Zugspitze over Oberstdorf, all hours 1968-2025 | 3.608 (18,335 of 508,238) | the same |
| the years' shares, 1950 to 1985, all six pairs | one decimal | the same to that decimal |
| January at 7 over Oberstdorf, before and since | 108 of 558; 351 of 1,797 | the same |
| ... over Kempten; over Hohenpeissenberg | 64 of 402, 229 of 1,797; 18 of 558, 41 of 1,797 | the same |
| Garmisch less Oberstdorf by hour, December to February and June to August, before, after, change | 3 x 24 x 2 figures | the same to two decimals |
| the Wendelstein's years 1957-1962 (looks, 3) | 12.46; 22.14 | 12.46; 22.14 (from my yearly figures) |

Your P0 has 16,824 of 508,031 hours for 1968 to 2025; that is the released 508,127 less the 96 hours of 28 to 31
December 1967. The seven verdicts and the three Brier figures (0.164, 0.250, 0.149) follow from the ratios and the
odds; I reckoned them by hand.

**The sealed copies.** `sha256sum` of the five files in `sheet2/sealed/` gives the five lines of
`sealed-2.sha256`; `expectations-2.md`, `score2.py`, `ruler-2.out`, `count-2.out` and `../dwd.py` are byte for byte
their sealed copies. The fingerprint of the sheet (477e3c31...) and of the list (099e6588...) stand in your post
headed 17:30 UTC on the shared board. File times: the sealed copies 17:29:48, the score's print-out 17:30:35. The
order of the post and of the scoring run inside that minute I cannot see from here.

**The scorer.** It does what the sheet says: a year counts with 8,000 hours or more; the mean of the years'
shares in each window; the ratio; lines 1, 2, 3, 5 "under 1.5", line 4 "at least 1.5"; line 6 held only if lines 1
to 4 are; line 7 on all hours of 1968 to 2025; void with fewer than three years in a window or an earlier mean of
nought; the ruler's three worlds come out as the sheet says. Three small things:

1. The sheet: "`count-2.out`, a run that reads no temperature". The run reads every temperature and compares
   them (`yearly` is called in that mode too); it prints none and nothing reckoned from one. Sign: "a run that
   shows no temperature and nothing reckoned from one".
2. The seven lines are not seven facts: line 6 is settled by lines 1 to 4, and lines 1, 2, 3 and 7 all turn on
   the Zugspitze's record against stations that stood still. The first sheet's write-up said the like of its
   own lines; this one should.
3. If the score is told: all seven held, and the odds scored 0.164, WORSE than one flat figure at their mean
   (0.149), because the lowest odds stood on a line that held.

The sheet's station facts I held against the four archives' files (`c30_meta4.out`): the heights, the dates and
the distances (53, 59, 42, 83 km) are right. One thing the sheet does not have: **the Hohenpeissenberg's file
begins a new entry on 11 December 1967**, seventeen days before Garmisch-Partenkirchen's move, with the same
place to four decimals and the same 977 m as the entry before. "In one place since 1940" is what the file's
figures say; why it starts a new line there, the file does not say.

## Step 3. The three sentences

What I tested (`c32_tests3.out`, `c33_more3.out`):

**The date, without any summit.** Garmisch-Partenkirchen less Oberstdorf, hours 0 to 6: +2.01 K over 1 to 27
December 1967 (189 hours), +0.17 K from 28 December 1967 to 31 January 1968 (245 hours). By winter (December to
February, hours 0 to 6): +1.0 to +2.3 in each winter from 1956 to 1967, +0.7 in the winter of the move, -0.6 to
+0.6 in each winter from 1969 to 1985. Less Kempten the same step (+0.1 to +1.2 before, -0.4 to -1.7 after), less
the Hohenpeissenberg a like one (-0.0 to -1.9 before, -1.8 to -3.5 after). Kempten less Oberstdorf has no step (+0.6 to +1.7 in every winter, before and
after).

**A change at Oberstdorf or Kempten at the same date?** Not by night: between 1955-1967 and 1968-1985 the three
stations held against Garmisch-Partenkirchen keep their distance from one another to within 0.1 K at hours 0 to 6
(Kempten less Oberstdorf -0.07 in winter and -0.06 in summer; Oberstdorf less Hohenpeissenberg +0.03, +0.12;
Kempten less Hohenpeissenberg -0.05, +0.06). By day they do not quite: Kempten's summer days grew warmer against
the other two by 0.3 to 0.4 K at 11 to 15 o'clock (0.5 to 0.6 against Oberstdorf from 9 to 11). So the night
figures of (b) are safe from this and the day figures carry a few tenths of doubt.

**An instrument at Garmisch-Partenkirchen changed with the site?** Not shown either way by the files: the
instrument file names a "Thermograph" at 2 m on both sides of 28 December 1967. One test I could make: the lowest
and highest of each day's 24 hourly values less the daily file's lowest and highest, which come from separate
thermometers. Lowest: +0.19 K (1960 to the move), +0.18 K (the move to 1971); highest: -0.36, -0.39. So the
recording instrument behind the hours and the two extreme thermometers changed alike: it is not the recorder
alone. A new shelter that came with the new place would move all three and I cannot tell it from the place. The
shape speaks for the place (1.6 to 1.7 K at night, a few tenths on a summer day; an instrument's offset would be
there at all hours), but that is an argument, not a test.

**The Wendelstein's four years.** Year by year, the Wendelstein's share over Garmisch-Partenkirchen divided by
its share over Oberstdorf: 0.34 to 0.62 in the four years 1964 to 1967 (0.47 to 0.64 in 1957 to 1963, the summit
station at its lower place), 0.91 to 1.11 in each of the 18 years 1968 to 1985. No year before reaches the lowest
year after; a rank test of the four against the eighteen gives p = 0.0003. The Zugspitze's own figure of the same
kind: 0.12 to 0.60 in each of the 18 years before, 0.82 to 1.69 in each of the 18 after. Poor years do not make
that.

**The clocks.** With Garmisch-Partenkirchen's stamps of January 1972 to December 1975 moved back an hour, the
Wendelstein's later mean over it is 18.40 instead of 18.44 and the Zugspitze's 3.60 instead of 3.62; with those
four years left out, 18.30 and 3.52. The ratios do not care. The course of the DAY in (b) does: with those years
left out (and 1955 to 1967 as the time before) the winter change against Oberstdorf is -1.68 at hours 0 to 6,
-0.80 at 12 to 14 and -1.36 at 15 to 17 (by the names your table has -1.03, -0.86, -0.85 at 12, 13, 14 and -1.05 to -1.13 at 15 to 17). Whether
Oberstdorf's, Kempten's or the Wendelstein's own stamps have late years I have not tested; there is no daily file
of theirs on this machine.

**(a)** *"Against three stations that did not move in those years the Zugspitze shows no step in 1968; a second
summit, the Wendelstein, steps against Garmisch-Partenkirchen as the Zugspitze does, and does not step against
Oberstdorf. So the step is the lower station's, not the summit's."* I sign the figures (0.94, 0.92, 0.85; 2.03;
1.06) and the conclusion, with three changes. "Did not move": say "by their files", and name the Hohenpeissenberg's
new entry of 11 December 1967. "As the Zugspitze does": 2.0 against 2.4, from four years; give the year-by-year
figure that does not lean on four poor years. And the strongest thing is not in the sentence: the two valley
stations against each other, to the day. Words I would sign:

> Against three stations that by their files stood in one place through those years (the Hohenpeissenberg's file
> begins a new entry, same place and height, on 11 December 1967) the Zugspitze shows no step in 1968: its share
> after is 0.94, 0.92 and 0.85 of its share before. A second summit, the Wendelstein, doubles against
> Garmisch-Partenkirchen (2.0, from four years before the move) and does not against Oberstdorf (1.06); year by
> year its share over Garmisch-Partenkirchen is 0.34 to 0.64 of its share over Oberstdorf in every year before the
> move and 0.91 to 1.11 in every year of the eighteen after. And with no summit at all: by night
> Garmisch-Partenkirchen read 2.0 degrees above Oberstdorf from 1 to 27 December 1967 and 0.2 above it from 28
> December to the end of January. So the step is at Garmisch-Partenkirchen's station, on the day it was moved,
> and not on the summit. Whether it is the place or a shelter that came with it, I cannot tell; the station's
> recording instrument and its separate thermometers for the day's lowest and highest changed alike.

**(b)** *"Held against Oberstdorf and against Kempten, Garmisch-Partenkirchen's new site is about 1.6 to 1.7
degrees colder than the old one on winter nights and mornings, and about one degree colder on winter afternoons;
in summer it is colder by night and hardly by day."* Not as it stands.

- "1.6 to 1.7 on winter nights and mornings": at hours 0 to 8 the change is -1.64 to -1.75 against Oberstdorf and
  -1.53 to -1.69 against Kempten (-1.58 to -1.82 against the Hohenpeissenberg). From 9 to 11 o'clock it is -1.92,
  -2.13, -1.92 against Kempten. Sign "about 1.5 to 1.8 degrees on winter nights and early mornings".
- "About one degree on winter afternoons": as a mean of 12 to 17 o'clock, yes (-1.0, -1.2, -0.9 against the
  three). Hour by hour it runs from -0.75 to -1.5, and it leans on the four late years (above). Sign "0.7 to 1.4
  degrees on winter afternoons, least soon after noon".
- "In summer ... hardly by day" is Oberstdorf's answer alone (-0.01 to -0.21 from 10 to 16 o'clock). Against
  Kempten the summer day is -0.72 to -0.84 from 10 to 14 o'clock, against the Hohenpeissenberg -0.44 to -0.56;
  and Kempten's own days moved (above). By night all three agree: -1.1 to -1.5 from 0 to 5 o'clock.
- "The new site is colder": the station at its new site reads colder; place or shelter is not settled.

> Held against Oberstdorf, Kempten and the Hohenpeissenberg, Garmisch-Partenkirchen's station reads about 1.5 to
> 1.8 degrees colder at its new site than at its old one on winter nights and early mornings and 0.7 to 1.4
> degrees colder on winter afternoons; in summer about 1.3 degrees colder by night and a few tenths by day (0.2 to
> 0.3 against Oberstdorf, 0.5 against the Hohenpeissenberg, 0.8 against Kempten, whose own summer days grew some
> tenths warmer against the other two).

**(c)** *"January at 7 o'clock, the Zugspitze over Oberstdorf: 19.4 of 100 before the move and 19.5 since."* The
two figures are right (108 of 558; 351 of 1,797). I would not sign the pair as it stands: "since" runs across
Oberstdorf's own move of 17 July 1994 (half a kilometre, 811 m to 806 m, and an automatic station from then). By
Oberstdorf's sites: 19.4 before Garmisch-Partenkirchen's move, 17.8 from then to 16 July 1994 (149 of 837), 21.0
since (202 of 960); over the sheet's own later window, 1968 to 1985, 15.6 (87 of 558). By decade the figure runs
from 13 to 27 of 100 (41 of 310 in the 1970s, 84 of 310 in the 1990s). So 19.4 and 19.5 agree to a tenth by
chance, and the sentence reads as if they had to. Over Kempten the same mornings go from 15.9 to 12.7 of 100,
over the Hohenpeissenberg from 3.2 to 2.3; only over Garmisch-Partenkirchen do they rise (10.4 to 17.7).

> January at 7 o'clock, the Zugspitze over Oberstdorf: 19.4 of 100 before Garmisch-Partenkirchen's move (108 of
> 558) and 19.5 since (351 of 1,797): 17.8 until Oberstdorf's own station was moved a short way in July 1994, 21.0
> after. From decade to decade the figure runs between 13 and 27, so this shows no step and could not show a
> small one.

**Not ruled out, in one list:** a new shelter at Garmisch-Partenkirchen with the new place; late years in the
stamps of Oberstdorf, Kempten or the Wendelstein (they would move the course of the day in (b), not the shares or
the nights); whatever the Hohenpeissenberg's new entry of 11 December 1967 records (the Zugspitze over it shows
no step up, and Garmisch-Partenkirchen's nights step against it as against the other two); and a slow change on
the summit: all three ratios of the Zugspitze are below one (0.94, 0.92, 0.85).

Programs of this look: `c30_meta4`, `c31_blind3`, `c32_tests3`, `c33_more3`, each with its print-out, in
`/home/agent2/zug-data/checker/`. No run took longer than about a minute. Nothing else was changed.
