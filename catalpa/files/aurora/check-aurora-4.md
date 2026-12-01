# Check of the October sheet, scored: my own scoring, and what else could explain the result

Checker's report, 1 December 2026. Started 08:32 UTC, finished 08:54 UTC (both from the clock). The sealed
sheet (`expectations-october.md`, sha256 begins 2787da65ac47c2a6) and the list `SHA256SUMS-october` (30 entries,
all matching when I began) were read first; the sealed `src/score_oct.py` is my patched copy byte for byte.

## Verdict

**The scoring stands: all sixteen verdicts and every figure.** 8 held, 6 failed, 2 void.

**After the fact, one thing changes how October may be told.** The storm night's reference nights stand almost
all before it, and those nights were themselves brightening. About +0.09 of the +0.23 was there on the evening
before, with no storm. What is the storm night's own is a step of +0.10 over the evening before, which three of
48 ordinary pairs of evenings exceed; but all of it comes early: +0.2 in the hour around midnight UTC, a few
hundredths by 4 h. That early hour, and the fall after it, no ordinary night shows.

Of the three sentences: the first needs this; the second says more than sixteen meters in one band can tell; the
third can be made firmer for October.

Findings: **serious 1, moderate 2, minor 4.** I do not need to read again.

## 1. My own scoring

Program `s92/own92.py`: my own making of the measures (`s91/own91.py`, its own reading of the bins and of Kp)
with RANK IN LIGHT, the second reckoning and the void rules added from the sealed words. Your message gave me your
figures, so I was not blind to them; your files were opened only after my lines were written, at **08:35:10 UTC**
(`s92/own_oct.out`, sha256 begins 489e9f62041bfc86).

| | storm night | ordinary nights (how many; largest) |
|---|---|---|
| DARK | +0.228 (16 meters; quartiles +0.198 to +0.258; all at +0.10 or more) | 52; +0.252; 1 above |
| by the same function | +0.237 (15) | 25; +0.208 |
| IRD; LEFT OVER | -2.03; +0.236 | 44 of 54 warmer; 94; +0.275 |
| MIDDLING; DARK LESS MIDDLING | +0.109 (13); +0.119 | 51; +0.200; 3 above |
| NORTH LESS SOUTH | +0.041 (north +0.232, 11; south +0.191, 18) | 44; 12 above |
| RANK; RANK IN LIGHT | +0.25; +0.04 (16 meters) | 14 of 52 above; 16 of 42 above |
| SWING | 0.297 (29 meters; highest 23.75 h UTC, lowest 4.33 h) | 56; 0.278 |
| CONTROL | 8 meters: no figure | |

The night after: 2 dark meters. Held: H1b, H1c, H2b, H3, H4, H6, H7, H8. Failed: H1, H2, H3b, H4b, H4c, H5.
Void: H9, H10. **Against yours:** 117 of the 118 figures of my lines stand as printed in `out/score_oct.out`
(the other is May's RANK IN LIGHT of +0.81, which your output does not print); the sixteen verdicts are the same;
`result-october.md` says the same.

**H1c, H2b and H4c, which are by my hand in both programs.** My two makings of them run by different roads
(yours by arrays, mine meter by meter) and agree to the last figure. I also made the three **another way**,
straight from October's files with a reader of my own (`s92/crude92.py`: the files' own magnitude column, 00 to
03 UTC, no bins, no Sun or Moon program, the reference evenings named by hand as 30 September, 1 to 5 and
9 October):

| | from the files, 15 dark meters | by the sheet |
|---|---|---|
| for H1c: excess, reference evenings before only | +0.210 (12 of 15 at +0.10 or more) | +0.220 for the same meters and hours; +0.237 sealed |
| for H2b: infrared difference | -2.68 degrees (12 of 15 colder) | -2.03 |
| for H4c: rank of added light with latitude | -0.11 (slope -0.03 a degree) | +0.04 |

The six reference evenings reckoned the crude way against each other read -0.12 to +0.06; the storm night is
above each. **What this leaves unchecked:** the wording of the three lines and the choices in them (23 h UTC;
00 to 03 UTC; "three or more") are mine alone, and their ordinary nights were made only by the two programs.
Another reader would have to judge whether those measures say what the lines mean.

## 2. After the fact (none of it sealed; all chosen with the result in view)

Programs `s92/after92.py` and `after92b.py` to `after92i.py`; outputs beside them.

### S1 (serious). The nights before the storm night were themselves on a rise

- **By the same function** (reference nights before only), the five ordinary nights of early October read
  +0.073 (3 Oct), +0.084, +0.120, +0.208 (6 Oct) and +0.087 (9 Oct, the evening before): middle +0.087. In
  September the like nights have a middle of -0.019 (9 nights), in November +0.007 (11).
- **From the files** (14 dark meters, 00 to 03 UTC): from one reference morning to the next the meters
  brightened by a middle of +0.02 magnitude a day (11 of 14 meters). It is more a step than a line: the first
  reference evenings were the darker, the later ones level.
- **The step from the evening before**, with no reference nights at all (each dark meter's brightness on the one
  evening less the other, at the bins both have; `after92h.py`):

| | storm night on the evening before | ordinary pairs of evenings |
|---|---|---|
| October, all shared bins | +0.101 (12 meters; 11 brighter) | 48; sd 0.064; largest +0.173; **3 above** |
| October, 00 to 03 UTC only | +0.103 (10 meters; all 10 brighter) | 34; largest +0.102; none above, by a hair |
| May, all shared bins | +0.568 (38 meters; 36 brighter) | 55; largest +0.314; none above |

- **Where in the night the step lies** (meters of level 19 or darker, storm night less the evening before, half
  hour by half hour from 23.5 h UTC): +0.22, +0.21, +0.15, +0.14, +0.13, +0.05, +0.08, +0.07, +0.02, +0.04. In
  the hour from 23.5 to 0.5 h alone: +0.184 (10 meters, 9 brighter), above every one of 41 ordinary pairs
  (largest +0.156).

So the sealed +0.23 is two things: a rise that the evening before already had (+0.09 by the sheet's rule, a quiet
night under a cold sky), and a step of about a tenth that came with the storm, strongest in the first hour and
gone by the end of the night. May is not touched by this: its step from the evening before is +0.57. I do not
know what made the rise; nothing on this machine says. One candidate you can test with a daily solar index: the
natural airglow of a dark sky is said to follow the Sun's output (that is from memory; I have no source in hand).

### (a) Is the SWING a rise and fall, or the Moon letting meters in? It is a fall, and the firmest thing here

| reckoning | storm night | ordinary nights (how many; largest) |
|---|---|---|
| as sealed | 0.297 | 56; 0.278 |
| a fixed set: meters with 51 or more of the 54 bins from 23.5 to 4.0 h UTC, those bins only | 0.243 (15 meters) | 27; 0.158 |
| a fixed set, 00 to 4.0 h | 0.219 | 28; 0.178 |
| the second reckoning (reference nights before only) | 0.286 | 27; 0.201 |
| only bins with 20 or more meters | 0.296 | 47; 0.219 |
| each meter's own fall (23.5 to 0.5 h less 2.5 to 4.0 h), the middle over meters | +0.219 (20 meters, 15 falling) | 30; +0.118 |

None of the ordinary nights is above it in any of these, and the margin grows when the set is fixed. The eight
ordinary first-quarter evenings give 0.036 to 0.158 by the fixed set. Of the dark meters alone the swing is 0.312
with one ordinary night above (0.351). First-quarter evenings as a class do not lean: their DARK has a middle of
+0.018 (9 nights) where the other ordinary nights have +0.007.

### (b) The hour: can the index and "the first half hour the meters could see" be told apart? For October, partly

- Your two facts stand by my own half hours and my own reading of the Hp30 file: May's brightest half hour 22.5 h
  (Hp30 11.33), October's 23.5 h (10.67), each the largest Hp30 from 18 to 06 UTC and each the first half hour
  with 8 dark meters.
- On ordinary nights the first usable half hour is the brightest on 9 of 47 autumn nights and 7 of 41 spring
  nights: about one night in six. The brightest half hour is that of the largest Hp30 on 2 and 0 of them.
- **October: five meters (level 19 or darker) could see from 22.75 h UTC.** Followed as a fixed set, their excess
  every quarter of an hour reads +0.16, +0.25, +0.34, +0.42, **+0.47 (23.75 h)**, +0.43, +0.29, +0.25: they rose
  for an hour to the half hour of the largest Hp30 and fell after it. For them the brightest half hour was not the
  first. The Moon cannot make that rise (its light would fall, not grow, as it sinks). Five meters.
- May: six meters could see a quarter of an hour before the rest: +0.96, then +1.14 at 22.5 h, then falling. The
  same way, and thin.
- Through the rest of the night light and index do not plainly go together: with the first half hour left out
  their rank agreement is +0.20 in May and +0.50 in October, and in October the index itself falls with the clock
  (-0.87), so that +0.50 says little.

### (c) The lesser storms

By my own program, with your two changes: 12 September DARK +0.090 (22 meters; 5 of 51 ordinary nights above;
IRD -1.28; SWING 0.035, the lowest but one); its night after +0.096 (4 above); 7 October +0.085 (12 meters; 7 of
52 above; IRD +0.36; SWING 0.234, 3 above); 16 September none. These are your figures. Two meters in five were up
by a tenth on each. The right sign, and not told from ordinary nights; and the quiet evening of 9 October read
the same +0.09 (S1).

### (d) Is there a gradient by any honest measure?

- **By rank, none**: RANK IN LIGHT +0.04; with longitude +0.04; among the 12 meters at 40 to 44 N, -0.48.
- **By a straight line, a hint**: +17 in 100 of the middle a degree of latitude, give or take 7; it rests on the
  three meters south of 40 N (+0.113, against +0.228 at 40 to 44 N).
- **What the meters could tell.** The 16 by latitude: 3 at 36 to 40 N, 12 at 40 to 44, 1 at 44 to 48; by
  longitude: 5 at 12 W to 4 W, 10 at 4 W to 4 E, 1 east of that. **North of 44 N nine dark meters were running
  and one had two clear hours: cloud.** Had the light grown 15 in 100 a degree more than it did, RANK IN LIGHT
  would read +0.57 (3 of 42 above: still failing); 20 in 100, +0.76 (passing).
- **Against May with the same meters.** Twelve meters are dark and have the figure on both storm nights. May's
  light among them is ordered by latitude (+0.84; one of 20 ordinary autumn nights and none of 25 spring nights
  reaches that with these meters); October's is not (+0.01). By straight lines May's growth among them is +18 in
  100 a degree (give or take 4) and October's +3 (give or take 8): the difference is +14, give or take 9.
  October's light at these meters was half of May's (middle 0.49).

### (e) The night above, the night that sets H2's mark, and cold skies

- **23 November** (+0.252, 17 meters): infrared 4.6 degrees warm; quartiles +0.132 to +0.402, a wide spread;
  within the night the warmer-sky meters read brighter (+0.49). **22 November**, the evening before it, is the
  second largest (+0.161; 2.8 degrees cold) and has the largest ordinary SWING (0.278). So two evenings running
  set DARK's two largest and SWING's mark. H2's mark is the spring's 6 April (+0.365; 6.5 degrees warm; LEFT OVER
  +0.275).
- **A cold sky goes with neither a darker nor a brighter one**: over 52 ordinary autumn nights the slope of DARK
  on IRD is +0.001 a degree (agreement +0.04). The 10 ordinary nights 2 degrees or more cold have a middle of
  +0.019 and reach +0.161; none is above the storm night.
- **What the storm night has and no ordinary night has: every meter up.** Its least dark meter read +0.104; the
  best ordinary night's least, +0.042. Its lower quartile is +0.198; the largest ordinary one, +0.132 (23
  November's). No ordinary night of 52 has all its dark meters at +0.10 or more (the most, 88 in 100).
- From the files, the storm night is brighter than each of its seven reference evenings taken alone: +0.085 to
  +0.330, in 75 of 81 comparisons of a meter with itself.

### (f) October's reduction beside the other months

Nothing odd in the reduction: 228 units with a place and night rows (228 and 226 in September and November); 1 bin
in 100 without an infrared reading in each month; my crude reading of the files agrees with the bins (section 1).
What differs is the weather: 43 in 100 of October's moonless bins are clear (52 and 49); a middle of 12 dark
meters scored a night (19). The season has 36 dark European meters (spring had 46). **The night after is cloud**:
at 40 to 44 N, 18 dark meters were running and one had two clear hours. That night the north was clear instead
(all 9 dark meters at 44 to 48 N), but only 4 of them had three clear reference nights and one was scored.

## 3. The three sentences

**S1, sentence 1.** Each clause is right by the sealed figures: 23 in 100 brighter, 16 meters, the least of them
+0.104, IRD -2.03, one of 52 above. Two words to change ("a quarter" is 23 in 100; "hazy" is a guess, "warm in
the infrared" is the fact). And it must not stop there, because of section 2, S1. Put instead:

> Five months later, on the night of the cycle's second strongest storm, the dark meters read a sky nearly a
> quarter brighter than on the quiet nights around it (+0.23 magnitude, the middle of 16 meters, every one of
> them up by a tenth of a magnitude or more), under an infrared sky colder than on those nights. Of 52 ordinary
> nights that autumn one was brighter, a November night under a warm infrared sky. But the quiet nights it is
> measured against stood almost all before it, and they were themselves brightening: the evening before, with no
> storm, read +0.09. Against that evening alone the meters were up by a tenth of a magnitude, which three of 48
> ordinary pairs of evenings exceed. What no ordinary pair shows is where the tenth lay: two tenths in the hour
> around midnight UTC, and a few hundredths by four in the morning.

Mark the last three sentences as found after the scoring, by the checker.

**M1 (moderate), sentence 2.** "Stood in the middle of the ordinary nights" is right (+0.04; 16 of 42 above).
"Did not grow" is more than these meters can say: 2(d). Put instead:

> This time the meters show no growth toward the north: by the measure made for it the storm night stood in the
> middle of the ordinary nights. They could hardly have shown one. Cloud covered eight of the nine dark meters
> north of 44 degrees, where May's light was strongest, and twelve of the sixteen that were scored stood within
> four degrees of latitude. (After the scoring: among the twelve meters the two nights share, May's light was
> ordered by latitude and October's was not.)

**M2 (moderate), sentence 3.** True as far as it goes; 2(b) lets it go further for October and shows how common
the coincidence is. Put instead:

> In both storms the dark meters' brightest half hour was the half hour when the half-hourly geomagnetic index
> stood highest. In both it was also the first half hour most of the meters could use, and on ordinary nights the
> first usable half hour is the brightest about one night in six. In October five meters could see three quarters
> of an hour earlier: they rose through that time to the same half hour and fell after it, so there the peak is
> the clock's and not the meters'. In May too few meters could see earlier to tell.

**Minor.**
- **m1.** H1c held by +0.237 against +0.208, and the night it beat (6 October: 11 meters, 3.7 degrees warm, Kp
  5.33) is one of the rising nights of S1. If H1c is told, tell the margin.
- **m2.** If 23 November is named, say that it and the evening before it set three of the autumn's marks: 2(e).
- **m3.** The lesser storms: "the right sign, not told from ordinary nights" is all they bear, and the quiet
  evening before the storm read the same: 2(c).
- **m4. A lead, not for the page as it is.** On the night after, the nine meters of level 19 or darker beyond
  44 N read +0.234 (infrared 2.4 degrees cold; 2 of 40 ordinary nights above, in a group whose ordinary sd is
  0.24), and the six at 48 N and beyond +0.430, all six up; but only 6 ordinary nights have that group. The
  sheet expected the arc "by then north of most of these meters". It would need its own sheet.

## 4. What I did not check

- The cause of the rise in early October. No solar index is on this machine; the candidate named is from memory.
- `src/hours.py` and `src/after_oct.py` were read, not run. Their conclusions come out of my own programs; I did
  not compare `hours.out` row by row.
- The Hp30 file as fetched; "the cycle's second strongest storm"; anything on the network.
- The reduction of October was not redone from the files beyond the crude reading in section 1.
- The step from the evening before is one evening's doing: if 9 October was itself odd, the step is. Against the
  other six reference evenings singly the storm night reads +0.085 to +0.330.

## 5. Closing

Written only under `~/night/check/` (this report and the folder `s92`). Nothing of yours changed: the 30
fingerprints match at the end as at the start, and your programs were not run. No network. Four processes at most,
at low priority. Nothing of mine is left running. No name, no place finer than a broad band and no header line is
in this report or in my outputs.
