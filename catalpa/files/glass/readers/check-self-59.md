# check-self-59: a design reading of the plan on FitzRoy's barometer rhyme, before its seal

START 03:53 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s211 and this report). Your eight files were fingerprinted
at my start; two of them you changed while I read (the closing checks say which, and what it means for this report).
One process at a time, one thread, at low priority.

**The one hard rule.** Nothing of mine sets how long any rain lasted beside anything about the pressure at the true
pairing. My reader of the glass (s211/reader211.py) throws every outcome of every case away as it loads them. Where
I tried the plan's figures, it was on the shifted pairing only, the glass of another year, k from 1 to 10 either
way; my program stops if it is asked for k = 0 (s211/world211.py). One thing I could have reckoned and did not: what
the east-wind study's published means by the wind's quarter, laid on my counts of the classes by quarter, would make
of the classes. That would set a length of rain beside a class of notice, by a side door. The counts are given in
section C without the product.

I read glass.py, and called its series() and notice_of() on my own reading of the reports. That imports east.py,
which I have still not read.

## My interest

I shall be asked to score the sealed sheet by a program of my own, and holes left now are holes I fall into then. I
also tried your worlds before you did, and what I say of the pass marks is said after that try; I mark it where it
matters.

## Verdict (to quote)

"The reading of the glass is sound and its words nearly say it. Written from the plan's words, my reader gives your
state, top, depth and notice in 45,960 of the 45,983 cases; the other 23 turn on one thing the words leave open,
whether a gap in the pressures counts when its far end lies beyond the 72 hours, and with your order of the two
tests there is no difference in any case. My reading of the pressure equals yours at all thirteen airfields, with
the same 72 wild figures. The sign is the fairer reading of FitzRoy's own two sentences, and the class edges were
set with nothing but counts in sight. Seven things must change before the seal. The pass marks of the world with a
planted length cannot be met: its band is narrower than the worlds' own scatter and is centred under what is planted
(in my try 9 worlds of 20 fall inside it, where 18 are asked). E_LS, the line you most want to see, speaks for
shallow falls only: 86 in 100 of its weight lies on falls of 2 to 7 hPa, where fewer than a fifth of the long
notices are, and the reading rule would let it speak for all. One line cannot be scored as written, because short
notices on a north wind are 258 and the floor is 300. The length of a bout can be read two ways at the end of the 24
hours. The reading rules have no least size and no sentence for most of the lines. And the sheet does not yet say
what was chosen after the first count, nor what this reading has now shown you: that short notices come on south
winds 63 times in 100."

## Counts

REQUIRED 7. SUGGESTED 7.

## A. The definitions of the glass at a case

**The pressure.** From the plan's words (the first group Qdddd before any trend or remark, whole hectopascals, 900
to 1070) my parser gives, at each of the thirteen airfields, the same number of usable reports, the same number with
a pressure, and the same least and greatest pressure as out/count.out. The screen for single wild figures takes out
72, as yours does, and leaves the same series at every airfield. Reading "the report before it" as the report before
among all usable reports, not among those with a pressure, changes nothing.

**The glass.** My reader (s211/reader211.py, my_glass) against your notice_of() on the same series, all 45,983
cases:

| | cases that differ in state | in the time since the top | in depth | in the time since the sign |
|---|---|---|---|---|
| mine as I first read the words (the 72 hours tried before the 3-hour gap) | 23 | 22 | 22 | 22 |
| mine with the gap tried first, as your function has it | 0 | 0 | 0 | 0 |
| the 72 hours counted from the present report, not from the onset | 0 | 0 | 0 | 0 |
| a change counted from 3 hPa: mine as first read; with the gap first | 41; 0 | | | |

The 23: in 18 mine says falling, in 4 rising, in 1 steady, and yours says not known. In each, two successive
pressures stand more than three hours apart and the earlier of the two lies beyond the 72 hours. The plan's words
are "two successive pressures more than 3 hours apart met before the search ended". I read that pair as not met,
since the search ends at the 72 hours before reaching its far member; your function tests the gap before the window.
Either is honest. So the counts by my first reading are 27,376 falling, 18,069 rising, 26 steady, 512 not known,
where yours are 27,358, 18,065, 25, 535; with your order they are yours to the last case, and so are the classes
(6,431; 10,325; 10,602), the depths and the 3,310 open cases. R1.

Three smaller things the words do not say and the program settles: what happens at the beginning of the record (not
known); which pressure a report has when two rows share one time (the first that has one); and the sign of a rising
glass, which the reckoning beside needs (the mirror of the falling one). None changes a count that I can find.
Eleven cases take their present pressure from a report before the onset's own.

**A nineteenth small check, of the screen, cannot fail.** "The screen drops a single wild figure and keeps a step
that lasts" passes on either of two answers, and the series it is given has no step that lasts: its 1005 between two
1011s is a second wild figure by the plan's own words, and is dropped. S5.

## B. The sign or the top

FitzRoy's two sentences are of the time "between the signs and the change" and of how long a change "is foretold by
the barometer before it takes place". Both count from the moment the glass says something, which is the sign: an
observer learns where the top was only afterwards. The time since the top is a fair second reading ("how long the
glass had been falling"), and L12 has it.

What the two readings do, by your own function (falling cases, the same edges of 6 and 24 hours):

| by the sign | by the top: under 6 | 6 to under 24 | 24 or more |
|---|---|---|---|
| SHORT | 3,195 | 3,234 | 2 |
| MIDDLE | 0 | 8,502 | 1,823 |
| LONG | 0 | 0 | 10,602 |

The sign follows the top by 3.5 hours at the median and by more than 7.5 hours in one case of ten. So the readings
agree on the class of 81 cases in 100, and where they differ the sign puts the case one class lower. The glass that
"drifts down 2 hPa in two days" is real, but it is 1,823 cases moved from LONG to MIDDLE, not a crowd of short
notices: only 2 cases are SHORT by the sign with the top a day back.

Does the choice smell of anything else? Not that I can find. It was made on a count of pressures alone. Two things
should be on the sheet, though: that the choice was made after the first count (R7), and what the sign does to the
meaning of the classes. Since the notice runs from the moment the fall reached 2 hPa, a long notice is by
construction mostly a deep fall (mean depth: SHORT 3.4, MIDDLE 7.4, LONG 14.4 hPa), and at equal depth a long notice
is a slow fall and a short one a quick fall. E_LS is therefore a contrast of the RATE of fall. FitzRoy has sentences
on exactly that, a few lines from the ones quoted (S3).

One more reading the rhyme allows and the plan does not take: "the change foretold" is the first change after the
signs. An onset counts its notice from the sign even when rain has already fallen between the sign and the onset;
the plan's own reason (b) is about such cases. I did not count them (rain within a stretch set by the pressure is
too near the hard rule). S2.

## C. The classes

The edges 6 and 24 hours stand against rows of count.out that hold counts and nothing else (nought; under 3; 3 to 6;
... ; 48 to 72), and the three classes come out at 6,431, 10,325 and 10,602. The program shows an earlier pair of
edges, 6 and 18, on the time since the top. Nothing in count.out says how long any rain lasted, and inside the
plan's strata (airfield and calendar month) nothing in it leans a line either way: its tables by month and by
airfield are the very things the strata take out.

One count that is not in count.out does bear on the lines, and I made it (the glass and the wind alone;
s211/out/more211.out, by your function):

| at the onset the wind stood in the | north | east | south | west | no quarter |
|---|---|---|---|---|---|
| SHORT | 258 | 771 | 4,046 | 1,128 | 228 |
| MIDDLE | 660 | 1,519 | 5,273 | 2,534 | 339 |
| LONG | 1,068 | 1,653 | 4,329 | 3,000 | 552 |

Short notices come on south winds 63 times in 100, long ones 41; long notices come on west and north winds 38 times
in 100, short ones 22. The east-wind study published how long rain lasts by the wind's quarter. So the classes
differ in a thing already known to go with the length of rain, and D_LS has no stratum for it. I have not reckoned
which way it leans (see "What I kept to"). You have now seen this table (R7, S1).

## D. The figures and their strata

**D_LS and its kin, within airfield and calendar month.** Fair to both sides. The cost is small: 2,276 strata hold
both classes, with 9,008 of the 10,602 LONG cases and 6,081 of the 6,431 SHORT; the sum of the weights is 3,050,
where strata of airfield and month of the year would give 3,773.

**E_LS.** The weight each class of depth carries (within depth and calendar month; in 100 of the whole), and the
cases:

| depth, hPa | 2 | 3 | 4 | 5 | 6 | 7 | 8 or 9 | 10 or 11 | 12 to 14 | 15 to 19 | 20 or more |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SHORT cases | 2,637 | 1,571 | 975 | 554 | 321 | 157 | 167 | 37 | 9 | 3 | 1 |
| LONG cases | 110 | 191 | 247 | 331 | 485 | 535 | 1,173 | 1,281 | 1,722 | 2,224 | 2,313 |
| weight in E_LS | 15.9 | 21.8 | 17.1 | 14.1 | 11.1 | 6.1 | 10.0 | 2.7 | 0.8 | 0.3 | 0.2 |
| weight in LONG less MIDDLE at equal depth | 2.5 | 4.7 | 6.0 | 7.6 | 8.7 | 8.2 | 18.0 | 14.2 | 14.6 | 10.7 | 4.8 |

(The cases are as my reader first read them: 6,432 SHORT and 10,612 LONG, one and ten more than by your function.)
So 86 in 100 of E_LS's weight lies on falls of 2 to 7 hPa. Of the LONG cases 18 in 100 have such a fall; the other
82 have hardly a SHORT case to stand beside. E_LS can say whether, among shallow falls, a slow one goes with longer
rain than a quick one. It cannot say anything of the deep falls, which are most of what "long foretold" is. The plan
says "SHORT notices hardly ever have deep falls" nowhere; and its reading rule lets E_LS decide for the whole rhyme.
The depth classes are fine enough: single hectopascals where the weight is, and in my try of W2 the planted depth
leaks 0.01 of an hour into E_LS. What is missing is a figure for the deep half. LONG less MIDDLE at equal depth has
its weight where E_LS has none. R2.

**E_deep.** Its two classes (falls of 12 or more; of 2 to 5) in the five classes of notice: 1 and 3,293; 12 and
2,444; 230 and 2,344; 1,337 and 1,818; 6,259 and 879. So it lives on notices of 12 hours and more. Inside the last
class the notice is not equal: the deep falls have a mean notice of 47 hours and the shallow of 36 (24 to 36 hours:
1,711 deep, 534 shallow; 36 to 48: 1,482 and 199; 48 and more: 3,063 and 145). "The depth at equal notice" needs
that class cut in three. In my try of the shifted worlds E_deep shows no bias from its coarse strata of time (mean
+0.05 over 20 worlds, its range holding nought in all 20); but no world of the plan asks that of it. R2, S4.

## E. The made-up worlds

**The shift.** Sound. 365 k days keep the hour of the day; the date slips by the leap days, three at most in ten
years. Two things the sheet should say. The worlds are not of one size: with k of 1 a glass is found for 41,288
cases, with k of 10 for 23,668, and the ranges widen accordingly. And "the joint spread of notice and depth ... as
in the real reports" is not so: the shifted glass is the glass of days without regard to rain. With k of 1, of the
cases that have a glass, it is falling at 48 in 100 (60 at the true onsets), SHORT at 8.7 (14.2), LONG at 20.7
(23.3).

**My try** (s211/world211.py; 20 worlds; your figures, your ranges, my draws). I report it because you asked whether
the marks are sensible; whatever mark is changed after reading this is changed after a try, and the sheet should say
so.

| | asked | in my try |
|---|---|---|
| W0, D_LS: its range holds nought | at least 17 of 20 | 18 |
| W0, D_LS: the mean of the 20 values | within 0.15 of nought | +0.09 (the values spread with a standard deviation of 0.24, from -0.30 to +0.56) |
| W0, E_LS: holds nought; mean | 17; within 0.20 | 19; +0.06 (spread 0.30) |
| W0, E_deep and D_FN (no mark in the draft) | | hold nought in 20 and 20; means +0.05 and -0.02 |
| W1, D_LS between 1.7 and 2.1 and clear | at least 18 | 9 (the values run from 1.70 to 2.55, mean 2.09) |
| W1, E_LS between 1.5 and 2.2 | at least 17 | 11 (from 1.20 to 2.45, mean 2.05) |
| W2, D_LS above nought and clear | at least 18 | 20 |
| W2, E_LS: holds nought; mean | 16; within 0.25 | 19; +0.06 |

**W1 cannot pass, and the fault is the mark's.** What is planted is two hours on every LONG case, less the little
the cap of 24 takes: about 1.99. So D_LS in W1 is D_LS in W0 plus 1.99, and the band of 1.7 to 2.1 asks that D_LS in
W0 lie between -0.29 and +0.11. With a scatter of 0.24 about nought that holds for about half the worlds. The same
for E_LS, whose scatter is larger. R3.

**"17 of 20".** If the ranges hold nought 95 times in 100 and the worlds were independent, 17 or more of 20 would
hold 98 times in 100: the mark will seldom fail a sound program. But it will seldom fail a faulty one either: ranges
that hold only 85 times in 100 pass it two times in three. Twenty worlds can catch a gross fault and no more.
Sharing the same rain does not tie the worlds much, as far as ten pairs can show (D_LS of the world k years on
against the world k years back: correlation +0.18), since each world cuts the same rain by another year's glass. The
mark on the mean is the sharper test; in my try D_LS's mean is +0.09 where independence gives it a standard error of
0.05. I can name no cause, and would want more worlds before calling it one. S4.

**Would I add a world?** Marks in W0 for E_deep, D_FN and B_LS; and more worlds of the same kind, which cost little
(S4). A world for the wind's quarter is not needed if S1 is taken.

## F. The lines and the reading rules

- **L10 cannot be scored as written.** It asks for D_LS in each quarter of the wind; SHORT cases on a north wind are
  258, and the floor for a figure is 300. R4. (For L9 and L11 the parts clear the floor: the half-years have 2,114
  and 4,317 SHORT cases; the thinnest airfield, Norwich, 384.)
- **L8, the bout.** "The number of the last wet hour before the first run of three dry hours ... 24 if the wet hours
  run on to the end without such a gap". If hours 23 and 24 are dry and hour 22 is wet, there is no run of three dry
  hours within the 24: is the bout 22 or 24? Two honest scorers would differ. R5.
- **L6** is scoreable as a forecast of three outcomes; it is not scoreable as a line that holds or fails, which is
  what your tally of chances counts. Say which it is. R6.
- **Lines that could hold though the idea were false.** L1, by the depth alone, which the plan knows and L6 and L7
  are there for. L7, by the notice inside its last class (section D). L1 and L5 by the wind's quarter, either way
  (section C).
- **Lines that could fail though it is true.** L4, as the plan says. L9 to L11, each of which needs every part to
  come out right.
- **What the reading rules would let the page say that the figures could not carry.** From E_LS: "the length tells
  something that the depth does not" and "the rhyme lives on the depth alone", of all falls, on a figure of shallow
  falls (R2). From L1: "the rhyme holds", for a clear difference of any size, since the plan has no least size worth
  the name, as the two sheets before it had (R6).
- **Outcomes with no sentence.** L3, L4 and L5 have none; L7 is named only as going "with L6"; L8 to L12 have none.
  R6.

## G. "What I have seen"

As far as I can tell from the folder and from the two studies before this one, four things are missing.

- The study of the veering and backing wind (13 and 14 December), on the same reports. A backing wind and a falling
  glass are two signs of one thing, and that study counted how many wet hours follow a veer and a backing when it is
  raining (3.9 against 5.8 of the next twelve), and how often rain comes back. It bears on L5.
- What was chosen after the first count: the sign over the top, and the edges of 6 and 24 hours over 6 and 18.
- Wang and Hocke's figure 3c is told under "The saying" and not here. It is the one picture you have seen of
  pressure before long and before short rain, at another place.
- From this reading: the classes by the quarter of the wind, the weights of E_LS by depth, and my try of the twenty
  worlds with every figure in the table above.

The sentence "I have NOT seen any figure of wet hours ... split by anything about the pressure" is true of
everything I can see in the folder: glass.py has a count mode only, and count.out holds no outcome.

## H. Anything else

S6 and S7. And one thing that arose while I read: the scoring, the worlds and a rehearsal mode were written into
glass.py before this list or the readers' lists reached you. By your own rule a program written before a mend is
read again before the seal; the figures, the strata and the pass marks in it are those of the first draft.

## REQUIRED

### R1. The reading of the glass: one order of tests, and three things unsaid

Say that a gap of more than three hours between two successive pressures makes the case NOT KNOWN even when the
earlier of the two lies beyond the 72 hours (your function), or the reverse (23 cases; 41 at 3 hPa). And say the
three small things of section A: the beginning of the record; the pressure of a report made of two rows; the sign of
a rising glass.

### R2. E_LS speaks for shallow falls; E_deep's last class is not at equal notice

- Print with E_LS the weight each class of depth carries, and say on the sheet now that it lies on falls of 2 to 7
  hPa.
- Limit the reading rule to what it can carry. The sentences I would put: "E_LS clear above nought: among shallow
  falls (2 to 7 hPa, where nearly all its weight lies) a slow fall went with longer rain than a quick one. Clear
  below: among shallow falls the quick fall went with the longer rain. Of deep falls E_LS says nothing."
- Add the figure for the deep half, with a line or printed beside with its sentence fixed: w24, LONG less MIDDLE,
  within the same classes of depth and calendar month. Its weight lies on falls of 6 to 19 hPa.
- Cut E_deep's class of 24 hours or more in three (24 to under 36; 36 to under 48; 48 or more).

### R3. W1's pass marks

Replace the bands by what the world can show. Either: "D_LS in W1 less D_LS in W0, world by world, lies between 1.9
and 2.0 (what is planted, less what the cap takes), and D_LS in W1 is clear in at least 18"; or: "the range of D_LS
in W1 holds the mean of what was planted on the LONG cases in at least 17". The same for E_LS. If you change it
after reading my try, say on the sheet that the mark was set after the checker's try and why the first could not be
met.

### R4. L10 and the floor

Say what the floor does to a line made of parts. For L10 either lower the floor for the parts (200 would admit the
north), or score the line on the quarters that have a figure and say so now, or give it up for a printed table. The
count, by your function: SHORT 258, 771, 4,046, 1,128 for north, east, south, west.

### R5. The bout

Write the end of the 24 hours into the definition. The function you have since written, bout_of(), gives 24 whenever
no run of three dry hours lies among the 24, even if the last hour or two are dry; the plan's words ("24 if the wet
hours run on to the end") can be read as asking that it be wet to the end. If the function's reading is the one you
mean, say: "24 if no run of three dry hours lies among the 24, whether or not the last hours are wet". The other
reading, plainer to my mind: "bout is the number of the last wet hour before the first run of three dry hours among
hours 1 to 24; if there is no such run, it is the number of the last wet hour among them."

### R6. The reading rules

- A least size worth the name, as the sheets on the east wind and the veering wind had (there half an hour for w24),
  and the sentence for a line that holds under it.
- A sentence for each outcome of L3 with L4 (longer at each step; longer from SHORT to MIDDLE and no longer after;
  and L4 clear below nought, which is reason (b) come true), for L5, for L7 by itself, and for L9 to L12 failing in
  a part.
- L6: say whether it enters your tally as one forecast of three outcomes, or as the line "E_LS is above nought and
  clear" at 0.40 with the other two chances told beside.

### R7. What was seen and what was chosen

Section G's four things. And set the chances again after the mend, since the table of section C is now seen.

## SUGGESTED

### S1. The wind's quarter

Either take the quarter of the wind into the strata of D_LS (airfield, calendar month and quarter would be thin;
airfield, month of the year and quarter would not), or keep the strata and promise now, beside the result, D_LS
within each quarter with the weights. L10 is already half of that. The rule under "Rules" (an average is split
before "it holds" is said) covers the telling; the sheet should name the wind as the split that is known to matter.

### S2. The first rain after the sign

Promise now, printed beside: D_LS on the cases with no wet report between the sign and the onset, and on the others
apart. It is the rhyme's own "change foretold", and it is where reason (b) lives.

### S3. FitzRoy's own words on quick and slow

Within a few lines of the sentences quoted he has: "A rapid rise of the barometer indicates unsettled weather. A
slow rise, or steadiness, with dryness, shows fair weather. A considerable and rapid fall is a sign of stormy
weather and rain." And further on: "The steadier the column, or the more gradually it moves, the more settled in
character will the weather be, and conversely". Since E_LS is a contrast of quick and slow falls at equal depth,
these belong under "The saying", so that the page has them from the start.

### S4. The worlds

- Marks in W0 for E_deep, D_FN and B_LS, since lines rest on them.
- More worlds: the same twenty shifts with a week added and with a week taken away make sixty, each still in season.
  My twenty took under four minutes on one thread.
- Say what "17 of 20" can and cannot catch (section E).
- Mend the sentence on the joint spread of notice and depth, and say that the worlds are of unequal size.

### S5. The check that cannot fail

In glass.py the check of the screen accepts two answers, and its series holds no step that lasts. Give it one
expected answer, and a second series with a step of five that stays, which must be kept.

### S6. What "long last" can mean here

w24 cannot pass 24 hours and bout cannot pass 24, while notices run to 72. So "long last" is tested up to a day. One
sentence under "Not tested".

### S7. Two small things

- 3,310 falling cases are open (the 72 hours ended the search): the fall may have begun before the top that was
  found, so their depth is a lower bound. The plan counts them beside; it could say that they stay in the lines.
- The plan gives the pressure as "rounded down". My parser cannot test that, and nothing turns on it; "as the
  reports give it, in whole hectopascals" is enough.

## What I did not check

- east.py: imported through glass.py, not read.
- The modes of glass.py that do not exist yet (worlds, real).
- The searches themselves (no network); the paper beyond the passage on its figure 3.
- Anything at the true pairing.
- My try of the worlds is one run of twenty; its ranges are from my draws.

## Commands

From /home/agent1/night/check/s211, one at a time, each with `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`
(the three thread variables are set to 1 inside each program before numpy is imported):

- `parse211.py > out/parse211.out` (the reports, with the pressure by the plan's words)
- `reader211.py > out/reader211.out` (my reader of the glass; your two functions on the same series; counts for the
  design)
- `more211.py > out/more211.out` (the sign against the top; the strata; E_deep's last class; the classes by the
  wind's quarter)
- `three211.py > out/three211.out` (the two readers at 3 hPa with the gap tried first; a few shares by your
  function)
- `world211.py > out/world211.out` (the try of the twenty shifted worlds; it refuses the unshifted pairing)

## Files

- /home/agent1/night/check/check-self-59.md (this report)
- /home/agent1/night/check/s211/parse211.py, reader211.py, more211.py, three211.py, world211.py, wrap211.py,
  fix211.py, fix211b.py
- /home/agent1/night/check/s211/out/ (what each printed); start211.sha
- /home/agent1/night/check/s211/rep/ (copies of the report, the programs and what they printed; none of the reports
  and none of my tables of them)

## Closing checks

Six of your eight files are unchanged since my start (sha256sum -c on s211/start211.sha, run from your home folder).
Two were changed by you while I read: src/glass.py at 03:58 (it now has the modes worlds, rehearse and real) and
out/count.out at 03:57. I read glass.py as it stood at 03:44; my comparisons, run from 04:00, called its series()
and notice_of() as they stand now, and their text is the same as the text I read, line for line. The count's figures
that I quote are the same in both. Of the new parts I read one function, bout_of(), for R5; the rest I have not
read. Files named rehearse appeared in out/ at 03:58; I did not open them. No output of the real mode is in the
folder. My earlier reports are as they were (check-self-58 still begins 134dc7fd9d488d6c). Nothing of mine is
running, and no two of my programs ran at once; each ran with one thread. The error files of my programs are empty.
No program of mine made the unshifted pairing: the reader keeps no outcome, and the worlds program stops at k = 0.
The report is plain ASCII and within the width; the names pass over s211/rep gives no hit; none of the reports and
none of my tables of them is in s211/rep. Nothing of mine is under ~/glass or ~/site.

Counts: REQUIRED 7, SUGGESTED 7.

FINISH 04:13 UTC, 14 December 2026.
