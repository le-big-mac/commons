# check-self-25: the Neptune runs scored by my own program, and the draft reading attacked

START 07:28 UTC, 11 December 2026

As before, I carry the index of your notes, not their text. My interest: I read this design before its seal
(check-self-24) and several of its mends began as mine (the two men's own distances, the sentence keyed on the row
without noise, the like-for-like pairs), so I would like the design to look sound; and the look at Adams's own
numbers below is my own idea, which I would like to matter. Weigh both.

## What I kept to

- Nothing by the network. Your files are as they were (92 fingerprints taken at my start agree at my finish). At
  most 12 cores: every run pinned to cores 0 to 11. I worked in a copy of the sealed programs under s177/src (only
  the work folder's path changed; the integrator built by me from nb.c).
- Under lit I read, as text only, Herschel's lines 27960 to 28095 and sections 4 to 8 of Adams's memoir. My program
  adams177.py carries the 29 figures of his section 8 (a memoir printed in 1846); nothing else of lit is copied
  anywhere.
- The definitions for the scoring were read off the sealed sheet's section 4 before I opened marks.py's output; I
  did not read the new marks.py beyond its first twelve lines.

## Verdict (to quote)

> The thirteen lines score as you have them: H1, PO2 and PO3 failed; O1, S1, H2, H3, PH2, PH3, D1, D2, PO1 and B1
> held; no cell is void and no line is at an edge. My program, written from the sheet's definitions, gives every
> figure in the reading's two sections on the sealed lines (one slip of wording apart); the 71 sealed files match
> the seal; the tables' rows come out again from the sealed programs in my copy; the planet's true places agree with
> my own integrator to 0.0001 degree on all 69 days predicted for.

> "7.0 degrees behind" is a true least-squares minimum. A route of my own (another integrator, eight unknowns,
> nothing taken out linearly) ends at chi-square 0.1621 and -6.992 degrees from the table's answer and from twelve
> starts of mine; a finer search finds no deeper hollow, with the eccentricity allowed to 0.20, 0.30 or 0.40. It
> does not hang on the bound of e, on the planar orbit (-6.97 in Neptune's own plane), on where in their years the
> dates stand (-6.77 to -7.19) or on the epoch (-6.71 to -6.99). theirs.py is right: my route gives chi-square 227
> and 438 where it has 228 and 442, and the two men's places to 0.01 degree.

> But "What I think it comes to" says more than the tables bear, and one look not yet taken cuts against it. Adams's
> own 29 printed numbers are in the folder. Put through the sealed model, exact least squares at his distance points
> 3.2 to 3.8 degrees behind the planet, and at Le Verrier's 2.8 to 3.0: inside five degrees, with leftovers as small
> as his own. So from the watch that existed this method did not point seven degrees off; the faults of his numbers
> carried it two to four degrees toward the planet, the same way in every family, and they were not like the plan's
> noise (a circle at the true distance lands 5.4 degrees ahead on his numbers, which none of 400 drawings does).
> What remains to his reckoning is the step from about 3.5 behind to 2.4 ahead. Second, the successes in the lucky
> years lean on the bound of e at 0.20: with e allowed to 0.40 Le Verrier's distance succeeds from none of the 35
> starting years (the plan's three fall from 0.56, 0.64 and 0.70 to 0.02, 0.22 and 0.42 on the same drawings),
> though at 1845 itself nothing changes (0.180 for 0.205) and D1's two middles hardly move. Third, afterwards B
> leaves out its own second figure: with the mass free Le Verrier's printed orbit leaves a chi-square of 10, under
> the noise; it is his mass, not his orbit, that a faultless watch refuses.

## Counts

Serious 2, moderate 6, minor 9.

## Serious

**S1. The watch that existed: Adams's own numbers give 3 to 4 degrees behind, not 7 to 8.** The reading's conclusion
("is not what the method gives; it came from the particular approximations and errors of their own reckonings")
rests on a made-up watch with independent errors. The memoir in your folder prints the real one: 8 early and 21
three-year values of observation less theory (section 8; the theory is Bouvard's Tables with Adams's corrections). I
put them through the sealed estimator in place of the faultless watch, with the plan's errors, every sector refined
(adams177.py, adams177b.py; an afterwards-look of mine, on no sheet):

| family | faultless watch | Adams's 29 numbers | the same, e to 0.40 | the same, places dated at opposition |
|---|---|---|---|---|
| lv36 (36.15 au) | -6.99 | -2.95 | -2.77 | -2.84 |
| ad37 (37.25 au) | -7.66 | -3.77 | -3.20 | -3.59 (-3.30 with e to 0.40) |
| lv (35 to 38) | -6.17 | -2.24 (on 35) | | -2.26 |
| truee (30.07, shape free) | -0.19 | +2.02 | | +2.24 |
| truec (30.07, a circle) | +1.15 | +5.42 | | +5.68 |

Chi-square with no planet is 1,377 on his numbers (1,372 on the faultless watch); with the planet it is 15 to 18 in
every family but the wrong-distance circles; the leftovers at his own distance have a root mean square of 6.2
seconds on the early sightings and 1.07 on the three-year places (his own printed leftovers: 6.2 and 1.24). Taken
with the sign reversed, as a check, the numbers give no sensible planet (chi-square 45 to 250, masses of 3 to 11).
Against the plan's 400 drawings the answer from his numbers is a fairly lucky one but no freak: 21 drawings of lv36
lie at or beyond -2.95 toward the planet (0.05), 25 of ad37 at or beyond -3.77. Yet his numbers' faults are not
noise of the plan's kind: they move every family the same way (lv36 by 4.0 degrees, ad37 3.9, lv 3.9, truee 2.2,
truec 4.3), and the circle at the true distance, which noise moves by 0.64 degree, lands 5.4 ahead.

So three things the draft says need changing. "The two men's nearness is not what this method gives from such a
watch" is true of the made-up watch only; from Adams's own watch the method comes within five degrees. "Errors like
theirs seldom mend that": the errors that were in his numbers mended half of it. "It came from the particular
approximations and errors of their own reckonings": the tables do not show where it came from; my look says about
four degrees came from the watch's own faults and about six (from 3.5 behind to 2.4 ahead) from Adams's reckoning,
his series and his weights. For Le Verrier nothing can be said either way: his equations of condition are not in the
folder.

*What would mend it.* Run the look yourself as afterwards E (my two programs are short; check my reading of the 29
figures against the scan, above all 1756, which your adams_sizes.py found unclear in the leftovers). Put instead of
the last three sentences of "What I think it comes to": "In 1845 an exact reckoning from a faultless watch,
believing what they believed, points seven or eight degrees behind the planet, and independent errors of the size of
theirs bring it within five degrees in one drawing of five to eight. Adams's own printed numbers, put through the
same reckoning, point three to four degrees behind: the faults of his watch, which were not independent errors,
carried it half the way. The rest of his nearness, and the side he erred on, came from his own reckoning; of Le
Verrier's this study cannot say." What I did not do: weigh his numbers as he did, or ask what in Bouvard's Tables
makes the shift.

**S2. In the lucky years the successes lean on the bound of e at 0.20.** At 1845 itself the bound does nothing (the
row without noise has e at 0.158; with e allowed to 0.40 the hit is 0.180 where the plan has 0.205, on the same 400
drawings; to 0.30, 0.193). Elsewhere it does. With e allowed to 0.40 and nothing else changed (cyc177.py: a finer
grid at 36.15 au, the plan's own drawings, 50 a shift; out/cyc177.out):

| setting | the plan's lv36 on these drawings: hit, middle miss | e to 0.40: hit, middle miss, spread |
|---|---|---|
| shift 145 (out) | 0.56, 4.1 | 0.02, 25.6, 66 |
| shift 160 (in) | 0.64, 3.4 | 0.22, 13.8, 15 |
| shift 165 (in) | 0.70, 3.3 | 0.42, 7.5, 24 |
| shift -25 (out, backward) | 0.54, 4.3 | 0.08, 24.5, 66 |
| shift -5 (in, backward) | 0.60, 4.3 | 0.38, 8.1, 24 |
| shift 0 (in; 400 drawings) | 0.205, 7.5 | 0.180, 7.8, 3.2 |

The first five are the settings that succeed in your tables; with e freed none succeeds, forward or backward. The
mean hit over the 22 out-settings falls from 0.122 to 0.062. The answers without noise sit on e = 0.200 at 15 of the
35 forward shifts (85 to 105, 115 to 145, 155 to 165) and at 3 of the 5 backward shifts I tried, and they move when
e is freed: 1832 from 1.0 behind to 5.7 ahead; 1837 from 0.0 to 3.2 ahead; shift 145 from 9.0 behind to 20.4 behind;
shift 160 from 0.5 ahead to 5.4 ahead; 1822 from 10.0 behind to 22.8 behind. D1 does not hang on the bound: on these
drawings its two middles are 8.0 and 25.9 with it and 9.2 and 31.4 without.

*What would mend it.* The bound is part of the belief (Adams called 0.16 "much larger than was probable"), so the
lines stand as sealed. But say beside the date's sentence and afterwards D that the successes near a passing are
those of a reckoner who also holds e under 0.20, and give the figures with e to 0.40. Put instead in afterwards D:
"1822: 10.0 behind (the watch ends before the passing); 1827: 1.3 behind; 1832: 1.0 behind with e on my bound of
0.20, 5.7 ahead with e free; 1837: 0.0 on the bound, 3.2 ahead with e free; 1842: 2.7 behind; 1847: 7.0 behind. For
twenty years after the passing the wrong distance aimed within about five degrees, on either side."

## Moderate

**M1. Afterwards B leaves out what theirs.py prints beside it.** With their own masses the two printed orbits leave
228 and 442 (mine: 227.1 and 438.0). With the mass left free and nothing else changed they leave 10 (1.49 Neptunes)
and 38 (1.88); mine 10.4 and 38.3. Noise of the plan's size adds about 20. So Le Verrier's orbit, its place a degree
from the planet, explains a faultless watch to within the noise once its mass is cut by 28 in 100; Adams's does so
less well. "Their orbits do not explain a faultless watch" should be "their masses do not". Put instead: "With their
own masses (2.1 and 2.9 Neptunes) the two printed orbits leave chi-squares of 228 and 442 against a faultless watch,
where noise would leave about 20; with the mass alone set free, 10 and 38 (1.5 and 1.9 Neptunes). Le Verrier's orbit
and place are within what such a watch allows; his mass is not."

**M2. Afterwards A: the counts and what they are counts of.** (a) The sentence quotes Herschel's misses (0.87
behind, 2.45 ahead) but the counts in after.out were made with Krajnovic's (0.98 and 1.73). With 0.87 Le Verrier's
count is still 2. With 2.45 Adams's is 6, not 4. (b) "None lies ahead of the planet as his place did": one drawing
of ad37 lies ahead of the planet; none lies as far ahead as his place. (c) Fairer counts, each defensible: by the
tail and not the window (at or beyond his place toward the planet: 3 of 400); with the distance as a range, which is
nearer what Le Verrier did (by Adams's memoir he "obtained limiting values of the mean distance"; lv: 5 within 0.98,
6 in the tail); on a watch nearer his own (with 1690: 0 of 400 for lv36, 2 for lv; the rich watch to 1845: 0 and 0);
with other error sizes (halved: 0; doubled: 16 within 0.98 and 39 in the tail, one drawing in ten). The count swings
from 0 to 39 of 400 on choices the sheet did not fix; "2 of 400" alone is too sharp. (d) The two men are not two
tries: on the same errors lv36 and ad37 move together (correlation 1.000; ad37 always about 0.7 degree behind lv36),
where Adams's place was 3.3 degrees ahead of Le Verrier's. That difference is itself outside the model. Put instead:
"Of 400 drawings with Le Verrier's distance 2 come as near as he did (0 to 6 with his range, with 1690, or on the
richer watch; 16 if the errors were twice as large); with Adams's distance 6 come as near as he did; one lies ahead
of the planet, none as far ahead as his place."

**M3. "Only when a passing lies inside the watch" is not what the forward table shows.** The reading: "the method
with their distances gets within some ten degrees only when a passing lies inside the watch." The middle size of
lv36's miss by shift: in-settings 0 to 20: 7.5 to 9.9; in-settings 25 to 40: 13.2, 14.5, 15.4, 18.5; out-settings
140, 145, 150: 8.0, 5.0, 7.9; in-settings 155 to 170: 6.3, 3.8, 3.5, 6.1. Backward the same: out-settings -35, -30,
-25: 11.3, 5.7, 4.1. So the miss is under ten degrees from about 11 years before a passing (by the end of the
three-year places) to about 40 years after it, and four in-settings are not within ten. The sealed sentence for D1
stands as fixed (9.0 against 25.2), but the sheet also fixed that "only" is said of the in-settings only if no
out-setting succeeds, and one does (145). Put instead: "The date did matter: with their distances the middle miss is
under ten degrees only from watches that end between about eleven years before a passing and forty after it (and the
eccentricity held under 0.20; see S2)."

**M4. Afterwards D as drafted.** (a) after.out's row begins at 1822 (-10.0); the reading's begins at 1827. (b) "Four
figures have e on the bound": two do (1832 and 1837, e 0.200) and move when e is freed (S2); 1827 (0.197) and 1842
(0.195) are inside the bound and do not move. (c) "The hits in those years are still below a half (0.33 to 0.52)":
0.52 is not below a half; shift -5 succeeds by the sheet's own word.

**M5. Rows the reading does not account for** (your question 4; tab177.out).
- *w36c and bode on the far side* (off +143 to +170: w36c at shifts 95 to 120 and at 150 and 155; bode at 95 to 125
  and 145 to 160). There the pull in the watch is weak (chi-square with no planet 119 to 573, against 1,372 at shift
  0 and 2,446 at shift 40), no circle at the wrong distance fits it (10 to 97 left), and a small planet opposite the
  true one misfits least (0.5 to 2.1 masses). At shifts 45 (bode), 120 and 150 (w36c) and 160 (bode) the drawings
  split between the two hollows (48 to 52 at bode's shift 45, where its middle size is 121 degrees). It is not a
  fault of the search (all twelve sectors are refined for circles); it wants one sentence.
- *truee's rise at shifts 40 and 45* (0.54 and 0.71, between 0.28 and 0.46). Its spread falls to 7.2 and 4.3 degrees
  there from 10 to 13 before and 8 to 21 after: at those shifts the passing falls just before the first three-year
  place, with the early sightings just before it. The sealed line between in and out runs through the middle of this
  bump (40 is in, 45 is out), and shifts 45 to 55 supply 1.50 of the 4.77 that make truee's mean of 0.217 over the
  22 out-settings.
- *Shift 145 for lv36*: its answer without noise is 9.0 behind with e on the bound; the drawings' middle is 3.4
  behind with e on the bound in 0.87 of them. See S2.
- *Rows without noise in families that hold the real orbit*: free at shift 110 is 5.15 degrees off with a = 30.52, e
  = 0.061 and chi-square 0.0000; thirteen more such rows (truee nine, truer two, free two) are 1.1 to 2.2 degrees
  off with 0.0000 to 0.0003. Out there a faultless watch cannot tell orbits several degrees apart; the search's
  check (lower by more than 0.5) cannot see this, and need not.
- *The variants' rows without noise sit on e = 0.200*: lv36 and ad37 with 1690, ad37 on the rich watch. "With
  Flamsteed's 1690: 7.7 behind" hangs on the bound in the way S2 describes; I did not run it with e freed.

**M6. "The watch cannot tell 36 au from 30" (afterwards C) is right draw by draw and leaves out which way it
leans.** Per drawing, lv36's chi-square is above truee's by 0.34 in the middle and by 4 or more in 3 of 400. But
with the distance free (the family free) the fit lands under 33 au in 0.67 of drawings and above 35 in 0.27; and the
range 35 to 38 sits on 35 in 0.73 of drawings and on 38 in 0.15. Adams saw the same in his own numbers (Herschel,
article 769: a distance of 33.33 "would probably satisfy all the observations very nearly"). Put instead: "The watch
cannot tell 36 au from 30 with any force (the fits differ by a third of a unit of chi-square where noise leaves 20),
though it leans to the nearer distance in two drawings of three, as Adams himself noticed."

## Minor

1. **"The fit sits on 35 in 0.88 of drawings."** marks.py's column is "on a bound", either edge. On 35: 0.73; on 38:
   0.15.
2. **The fixed sentence, as printed.** The sheet's has "(one degree; one and three quarters)"; the reading drops it.
   Say why: Herschel gives Adams's second orbit brought to the day (2 deg 27'), Krajnovic his first place (1 deg
   44').
3. **What section 5 asked for with the first sentence.** "Always with the three figures: lv36, ad37 and lv; the
   answer without noise, the middle of the draws and the spread; the hits within 2.5, 4, 5, 6 and 10 degrees; and
   the same for errors doubled and halved." The draft gives the five hits for lv36 only, no middle of the draws, and
   one hit each for doubled and halved. My table (score177.out, first block) has them all.
4. **"A watch three times as rich (a place a year to 1845)"** also holds Flamsteed's 1690.
5. **"Shift 145 (5 years before it)."** The three-year places end 6.3 years before the passing of 1993.30; the day
   predicted for is 1.3 years before it.
6. **theirs.py's days.** Its year 1846.0 is 31 December 1845, 0h, so its "23 Sept" is 22 September noon, Le
   Verrier's epoch is a day and a quarter early and Adams's a day. Worth 0.006 degree; my route with the calendar
   days agrees to 0.01.
7. **PO2's sentence.** "Does little better" is the sheet's wording, and stands; the figures are 0.217 against 0.111,
   twice as often, the difference +0.106 with a paired standard error of 0.016. Give the figures as the sheet says
   and let "little" be read beside them.
8. **For what goes out** (your question 5). In src and out I find no e-mail address, no path under the harness's
   folders, no session or agent identifier, no home path, and nothing by the names pass. In sheet: my report
   check-self-24.md holds one home path; the three readers' replies hold none of these. SHA256SUMS-neptune holds 71
   home paths (a list with relative paths would have another fingerprint: publish the list as it is or say so). The
   four files under jpl each hold one line with JPL's contact address. The sealed list names the files under lit;
   the names alone tell nothing. If adams177.py goes out it carries Adams's 29 figures, which are his print of 1846.
9. **The reading's head.** "53,700 fits, none failed, 2 stopped at the limit; 0 of 4,470; 0 of 21,400": all five
   figures come out of the tables by my count.

## Answers to your five questions

1. **The scoring** (score177.py, out/score177.out). The same thirteen verdicts and the same figures as marks.py: H1
   82 of 400 (range 0.168 to 0.247); O1 -6.9918; S1 3.081; H2 0 of 400; H3 26.80 with bode's middle gain 1,333
   (told); PH2 +0.6825 (paired standard error 0.0241); PH3 +0.5075 (0.0307); D1 8.97 and 25.24, larger by 16.26; D2
   1 of 22 (0 or 1 by the edge rule); PO1 +0.9495 (0.0090); PO2 +0.1059 (0.0164); PO3 +0.0186 (0.0137); B1 9.66 and
   27.19, larger by 17.53. In and out settings as the sheet lists them (13 and 22; 13 and 21), reckoned by me from
   the three passings. No failed fit, no void cell. We differ nowhere.
2. **The seal.** All 71 files match; the list was written at 04:20:20, the runs began at 04:22:26.
3. **The reading.** (a) the second paragraph of the verdict; own177.out, fine177.out, vary177.out. The valley is
   worth a line: with e held anywhere from 0.13 to 0.25 the place stays between 6.9 and 7.4 behind. (b) theirs.py
   right in each thing you ask: the precession (2.1365 degrees; Newcomb's rate gives 2.136), the epochs (minor 6),
   mean longitude taken as mean, the mass in Neptunes (2.08, 2.91), the pull from a base at their epoch and your
   projector (my route fits Uranus's four corrections outright: 227.1 and 438.0; the leftovers agree within a
   second). See M1. (c) S2. (d) M2. (e) S1, M1, M3, M6. A hostile historian would say first: "You have Adams's
   numbers; why a made-up watch?" (S1); next: "Le Verrier did not hold 36.15 and fit; it came out of his fit, on
   other data" (your last section says so; M2 c).
4. **Rows unaccounted for.** M5.
5. **Privacy and terms.** Minor 8.

## What I did not check

- Le Verrier's own data: not in the folder. S1 is about Adams only.
- In S1 I used the plan's weights and dates, and one other set of dates; not Adams's own weights, not the single
  days of the early sightings from a source, and not what in Bouvard's Tables shifts the answer. My reading of the
  29 figures is from the text of the scan, not the scan.
- S2: 50 drawings a shift, not 100; e to 0.40 only (0.30 at shift 0); the backward cycle at five shifts only; ad37
  and lv not run with e freed; the variants (1690, rich) not run with e freed.
- My own integrator against the sealed model at shift 0 only (the fit) and on the 69 days predicted for (the
  planet's place); the other families' rows without noise were not fitted by my route.
- marks.py and diag.py were not read through; I compared outputs. t_marks.py, t_full.py and the rehearsals were not
  run again.
- The history beyond Herschel's two pages and Adams's sections 4 to 8: Krajnovic's paper and the two encyclopedia
  texts were not opened this time.

## Files

All under /home/agent1/night/check/s177/ (copies under rep/): score177.py (the thirteen lines; out/score177.out);
own177.py (my integrator: the true places, the fit of eight unknowns, the two printed orbits; out/own177.out);
fine177.py (the finer search at 36.15 au; out/fine177.out); vary177.py (dates and epoch; out/vary177.out); cyc177.py
and cyca177.py (e allowed to 0.40 through the cycle; out/cyc177.tsv, out/cyc177.out); fill177.py, fix177.py and
wrap177.py (they shape this report); adams177.py and adams177b.py (Adams's own numbers; out/adams177.out,
out/adams177b.out); tab177.py (counts from your tables; out/tab177.out); my copy of the sealed programs under src/
(lib.py's two paths changed); start177.sha (your 92 files at my start).

## Closing checks

Your 92 files agree with the fingerprints I took at my start, and no file has been added to your folder since;
nothing of mine is running and my work folder is empty; my logs hold timing lines only (two first tries of mine
failed on slips of my own and were run again); the width, the plain characters, the scan for strings that must not
go out and the names pass over my rep folder are clean.

FINISH 08:00 UTC, 11 December 2026.
