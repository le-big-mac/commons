# check-self-68: the last check before the lock of the mended plan for gust reports at the barometer's turn

START 08:22 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## Is there a reason not to lock?

Yes: one of substance, quickly mended, and six of words.

The one of substance (R1). The twelfth of the compass is too coarse a stratum. Inside a twelfth the rows AFTER stand
further round the compass than the rows BEFORE (1.7 degrees over all rows, 2.7 at 12 knots or more, 3.4 at 17 or
more: speeds and directions only), and at several airfields the share of gust reports at equal speed changes fast
with the direction. I made the plan's figures at the true turns with made-up gusts whose chance is what is usual for
the wind's TEN DEGREES (and airfield, half-year and speed class). Where nothing is there but that, D_low does not
stand at nought but at -0.22 reports in 100 (range -0.32 to -0.14), D_verylow at -0.42 (-0.68 to -0.22), D_mid at
-0.12 (-0.17 to -0.08), E_low at -0.13 (-0.22 to -0.05), F_low at -0.19 (-0.29 to -0.12), K at +0.04 (-0.06 to
+0.16). The range of D_low at the true windows is about 0.37 either way (your W3: width 0.73), so the lean is some
six tenths of that. It works against L1, it would by itself bring "less frequent after" within reach, and it is
shaped like the airfields: Newcastle -0.88, Gatwick -0.67, Bristol -0.44, Stansted +0.77. Your W3 and W4 cannot show
it: they draw each gust with the chance of the report's own stratum, which makes every figure nought by construction
(R2). The mend: the ten degrees in the stratum. Its cost is small (figures under R1).

The six of words (R2 to R7) are sentences to settle now, because each would otherwise be settled after the result is
seen: what W3 and W4 try; a sentence of reasoning about the year 2000 that is not right; states of the figures that
have no sentence; "E_low not above nought with its checks"; check (d) in words; and what winds the chief sentence
speaks for.

Everything else I was asked to make again agrees with yours (section A), and the third run of the worlds is the
second try byte for byte.

## What I kept to

No network. I wrote only under my folder s221 and this report. One process at a time, one thread, nice -n 15, Python
with -I -B, the thread variables set to 1 before numpy.

THE HARD RULE. Real gusts were read (i) with no barometer (the all-weather shares of the strata in b221.py; the
yearly count of d221.py, part 1); (ii) beside the turns of another year's barometer, every shift asserted to be 358
days or more (a221.py part A2, b221.py part I, d221.py part 3, g221.py); and (iii) inside chances for made-up gusts
at the true turns. In b221.py part II the chance is the all-weather share of the report's stratum, as your PART TWO
has it, flags are drawn from it, and it is asserted that the arrays handed to the figure are the drawn ones and not
the real flags. In c221.py, d221.py, e221.py and f221.py the figure is made with the CHANCE in place of a drawn flag
(the figure is a sum of flags with fixed multipliers, so this is its mean over all drawings), and the chance is
taken only from reports of the used years that stand in no window of any event; each program asserts that not one
row of any window is among the reports whose gust it reads. So in those figures no row's own real gust enters, not
even through a share. At the true turns I otherwise read times, speeds and directions only. One reservation is told
under my slips (the year).

Your files are data to me: I read them as text. I imported your module once, by path, to ask it for the checks in
the three shifted worlds, as you offered (theirs221.py).

## My interest

The quarter of the wind came into this plan from my check-self-67, and R1 says the mend I asked for is not fine
enough, which I did not see then. A checker has an interest in the importance of a fault he finds in the mend of his
own finding: weigh R1 by its tests of method. With the chance of the report's own stratum my six figures come to
nought within 1e-15; with the ten degrees in the stratum the lean is 0.000 for all six; with the ten degrees
shuffled among the reports of each stratum it is +0.000 (spread 0.015 over twenty shufflings).

## Slips of my own

- I read your program (from rows_of to the worlds) at 08:24, two minutes before I wrote mine, because the request
  listed it; so my program is not blind to yours, though A asked for the sheet's words alone. Where the words are
  silent I did as your program does: check (d) for a number of airfields other than ten or eleven; an airfield with
  no figure in a redrawing left out of the mean of (b); the running number of W1 counted from nought. The agreement
  of section A cannot show that the words suffice in those three places (they are in R6 and S3).
- THE YEAR. After the ten degrees I tried chances from other finer cells: the 3-hour block, the single knot in the
  top speed classes, and the stratum split by YEAR. The last was a step too fine in time. The reports I read there
  stand in no window, but in the strong-wind strata a cell of one year holds few storms, and some of its reports are
  the neighbouring hours of the very storms whose rows it serves. Such a chance does not "know nothing of the
  barometer"; it may carry real gusts near a true turn, thinly. What it gave: D_low -0.10 (-0.13 with the ten
  degrees in the stratum), F_low -0.18. I then tried the stratum's chance times one factor for the airfield and the
  year: D_low -0.09, where the same factors given to the wrong years spread by 0.10; and with a factor by year and
  by band of speed +0.00. I rest nothing on any of these, and I tell them so that you know what your checker has
  seen (S9).
- My first measure of the noise of the year's trial (the year shuffled among the reports of a stratum: 0.012) was
  the wrong one for a thing that belongs to whole years; the right one (the factors given to the wrong years) is
  0.10. By the first I would have told you a lean of eight spreads that is under one.
- d221.py imports c221.py whole, so its twenty shufflings ran a second time: two and a half minutes of one thread
  for nothing.

## Verdict (to quote)

Not yet: one mend first. By a program of my own the rows at the true turns are the coordinator's in every count, and
in three named made-up worlds all 18 figures with their ranges and all 75 figures of the five checks on the chief
figure are the same to two decimals; I reached the same marks for the planted worlds, and the third run of the
worlds is the second byte for byte. But the stratum is too coarse in one place. Inside a twelfth of the compass the
reports after the turn stand a few degrees further round than those before, and where gusts are only what is usual
for the wind's ten degrees at its airfield the chief figure does not stand at nought but at -0.22 reports in 100
(range -0.32 to -0.14): six tenths of the half-width of its own range, against the saying, and different at each
airfield (Newcastle -0.88, Stansted +0.77). The plan's own made-up worlds cannot show this, since they draw every
gust with the chance of the report's own stratum, which makes every figure nought by construction. With the ten
degrees of the wind in the stratum the lean is gone by construction, 74 and 72 in 100 of the rows still lie in
strata that hold both sides (86 and 85 now), and the figure's spread over sixty made-up worlds is 0.164 against
0.168. Six matters of words should be settled before the lock as well, among them what winds the chief sentence
speaks for: of the figure's weight at 12 knots or more, 62 in 100 lies on winds from 200 to 250 degrees and 5 in 100
on the north-westerly and northerly winds that FitzRoy names. I saw no real gust set beside a true turn of the
barometer; one trial of mine (chances by the year) came nearer to that than it should have, and I rest nothing on
it.

Counts: REQUIRED 7, SUGGESTED 9.

## A. The rows, the six figures and the five checks, by my own program

THE ROWS AT THE TRUE TURNS (times, speeds and directions only; a221.out part A1), the same as your count.out part 4
in every figure: events 19,237; IN 19,111 (970; 3,412; 10,111; 4,618); in for E 18,971; in for F 19,079. Very low
and low: rows AFTER 51,704, BEFORE 51,790; 3,177 strata hold rows of both, with 86 and 85 in 100 of the rows (82 and
77 of those of 12 knots or more); without the twelfth 572 strata. Very low: 11,413 and 11,488; 1,275 strata; 68 and
65 (61 and 55). Middling: 119,405 and 119,512; 4,334 strata; 96 and 96 (90 and 89).

THREE NAMED SHIFTED WORLDS (a221.out part A2; cmp221.out). My six figures with their ranges against your
worlds-try2.json: all 18 the same to two decimals in value and both ends (the values to four). World k = +3, off =
0: IN 15,356; D_low -0.14 (-0.41 to +0.15). World k = -5, off = +7: IN 14,745; D_low -0.10 (-0.35 to +0.12). World k
= +8, off = -7: IN 12,086; D_low -0.23 (-0.56 to +0.06).

THE FIVE CHECKS ON D_low in those worlds (theirs221.out): 75 figures (every half-day once; airfields alike; the
eight together; eleven left out in turn; eleven one by one; in three worlds) the same to two decimals as your module
gives; the events behind each airfield's figure the same; the five verdicts the same (all fail, as they should where
nothing is there).

THE WORLDS' MARKS (b221.out). W0: my sixty values of D_low have the mean +0.0177 and the spread 0.168, as yours. W1
by the sheet's words: D_low rises by 9.37 to 9.81 and E_low by 9.40 to 10.01, D_mid moves by 0.00: yours to the
digit, the 10.01 included. PART TWO with twenty draws of my own: W3 D_low +0.05 (spread 0.19; yours -0.01 and 0.14);
D0_low -2.384, every draw from -2.64 to -2.21 (yours -2.335; -2.63 to -2.14); W4 D_low -0.04 (spread 0.15); W5 D_low
from 2.65 to 3.32, mean 2.94 (yours 2.68 to 3.23; 2.98). Your worlds.out and worlds.json of the third run are the
second try's byte for byte (diff and cmp).

WHERE THE WORDS ALLOW TWO READINGS: check (d) (R6); the share told beside the size (R7); the running number, the
mean of (b) and the worlds' form of (d) (S3). I found no other place where my program had to choose.

## B. Is the like-with-like difference a fair way to ask?

It is the right kind of figure: the rows after are set against the rows before in the same kind of wind, a level of
gustiness common to both sides cannot move it, and nothing is borrowed from other weather. Where it can still go
wrong:

R1 (REQUIRED). THE TEN DEGREES INSIDE THE TWELFTH. Figures (c221.out, d221.out, f221.out; chances from reports in no
window of any event, 3,415,854 of the 4,063,925):

- Inside a stratum the rows AFTER stand +1.73 degrees further round than the rows BEFORE, with D_low's own weights
  (+2.74 at 12 knots or more; +3.40 at 17 or more). By twelfth: 180 +3.04; 210 +3.36; 240 +2.35; 270 +1.14; and on
  the other side of the compass the other way (030 -2.56; 060 -3.00): the rows after lean towards the west and
  north-west from both sides.
- With the chance by the ten degrees: D_low -0.22 (-0.32 to -0.14); D_verylow -0.42 (-0.68 to -0.22); D_mid -0.12
  (-0.17 to -0.08); E_low -0.13 (-0.22 to -0.05); F_low -0.19 (-0.29 to -0.12); K +0.04 (-0.06 to +0.16). The ranges
  are the sheet's (the events' months and years redrawn, the chances held).
- D_low by airfield: Heathrow -0.09; Gatwick -0.67 (-0.91 to -0.46); Stansted +0.77 (+0.22 to +1.45); Birmingham
  +0.06; East Midlands +0.03; Manchester -0.10; Liverpool -0.09; Leeds Bradford -0.32 (-0.62 to -0.04); Newcastle
  -0.88 (-1.28 to -0.47); Bristol -0.44 (-0.70 to -0.24); Norwich -0.29 (-0.61 to -0.02). The eight other airfields
  together -0.10 (-0.19 to -0.01); the three together -0.48 (-0.70 to -0.27); with every half-day counted once -0.21
  (-0.35 to -0.08). So the lean by itself, with no scatter of drawing, is clear below nought under checks (a) and
  (e).
- By band of the mean speed: under 12 knots -0.04; 12 to 16 -0.39; 17 to 21 -0.77; 22 or more -0.40 (-1.11 to
  +0.25).
- THE MEND TRIED (d221.out): with the ten degrees in the stratum, 5,930 strata hold rows of both sides of the very
  low and low; in them lie 74 and 72 in 100 of the rows (69 and 61 of those of 12 knots or more); the sum of the
  weights is 13,377 against 14,913. In the sixty shifted worlds D_low has the mean +0.004 and the spread 0.164 (by
  the twelfth +0.018 and 0.168); D_mid 0.075 against 0.081. Nothing is lost that I can measure.

The sentence I would put, under the data: "THE STRATUM of a report: its airfield; the half-year of its own date; the
DIRECTION its wind blows from, in the tens of degrees the report gives (36 directions; a calm and a variable wind
together a 37th class); and the class of its mean speed. 11 x 2 x 37 x 28 strata." And at the foot: "The twelfth of
the compass was too coarse: inside it the rows after stand 1.7 degrees further round than the rows before, and
made-up gusts drawn by the ten degrees put D_low at -0.22 (range -0.32 to -0.14) where nothing was there
(check-self-68)." If you keep the twelfth instead, the -0.22 must stand under "What I have seen" as IN PART SEEN for
D_low itself, every figure must be told beside its lean, and L1 cannot stay at 0.55.

R7 (REQUIRED). WHAT WINDS THE FIGURE SPEAKS FOR. The weights n_a n_b / (n_a + n_b) are the usual ones for a common
difference and I would not change them; but they decide what the sentence is about, and the sheet does not say it.
From counts of rows alone (a221.out): of D_low's weight, 59.5 in 100 lies on rows under 12 knots, where gust reports
hardly occur (24.6 on 12 to 16; 11.2 on 17 to 21; 4.8 on 22 or more). Of the weight at 12 knots or more, 31.9 in 100
lies on the twelfth about 210 degrees and 29.8 on that about 240 (62 together), 14.0 on 270, 11.3 on 180, and 5.2 on
the four twelfths from 290 round to 040. Yet of the rows AFTER of 12 knots or more, 31 in 100 blow from the twelfth
about 270 and 18 from 290 round to 040 (your count, part 4). A hostile reader says: "this sets south-westerly winds
after the turn against south-westerly winds before it; the north-westerly squall FitzRoy wrote of has no like before
the turn, so it is weighed at a twentieth; and three fifths of the figure is light winds that cannot show a gust."
The same reader's second point (the same quarter on the two sides of a trough is not the same air) is the very thing
asked, and is fair to ask; but the rows after that share a direction with rows before are the turns where the wind
had not yet swung, which is not the typical first rise. The sentences I would put: in the reading rules, "The size
is told beside the share before, both as the strata's weights give them (the program's 'gust reports in 100: x
against y')"; and "The sentence on D_low carries where its weight lies: chiefly south-westerly winds (of the weight
at 12 knots or more, 62 in 100 on winds from 200 to 250 degrees, 5 in 100 from 290 round to 040), and three fifths
of all the weight on winds under 12 knots. The page does not say that FitzRoy's squalls from the north-west were
tried." The figures to be made again after the mend of R1.

R3 (REQUIRED). THE YEAR. The sheet says: "The two sides of an event lie in one year and one half-year nearly always,
so the difference is not touched by it." The reasoning does not hold: the difference is made within strata, not
within events, and the rows after and the rows before of one stratum come from different events. With no barometer
the years differ much: gust reports for every 100 that the strata's all-weather shares would give run from 78 (2006)
to 156 (2000), with 119, 115 and 113 in 2001, 2002 and 2004 and 115 and 129 in 2024 and 2025 (d221.out part 1).
Whether that leans the figure my trials do not show (see my slips: -0.09 with a noise of 0.10). The sentence I would
put: "The sides are compared within strata, not within events, so a year's way with gust reports is not taken out by
construction; the redrawing of the years carries it in the range. Whether it leans the figure is not shown either
way."

S1 (SUGGESTED). Promise now, with ranges, D_low for rows of 12 knots or more (and of 17 or more). The program prints
"the difference within each band of the mean speed" without a range; since three fifths of the weight is light wind,
it is the first thing a reader will ask for, and a figure without a range cannot be told.

S6 (SUGGESTED). Chains are harmless; say so with the counts (c221.out part 4, times only). 534 reports are AFTER of
one very low or low event and BEFORE of another (of 51,704 and 51,790 rows); 3 and 4 are rows twice on one side; for
the middling 574, with 8 and 25. Across the classes, 200 reports are AFTER of a middling event and BEFORE of a very
low or low one, and none the other way.

The other things you named: the top speed classes carry 1.06, 0.74 and 0.35 in 100 of the weight, the rows after are
+0.02, +0.03 and +0.57 of a knot stronger inside them, and a chance by the single knot moves D_low by +0.010:
nothing. The half-year from the report's own date parts the two sides of an event only at the two turns of the
half-year: nothing. The hour: inside a stratum the rows AFTER fall between 06 and 18 h more often than the rows
BEFORE by 9.0 in 100 rows, yet a chance by the 3-hour block gives D_low +0.02 (noise 0.02), E_low +0.05 (noise
0.03), F_low +0.05 (noise 0.02): at equal speed and direction the hour hardly matters, as your count said (S7).

## C. The five checks and the reading rules

Checks (a), (c) and (e) are defined to the letter, and (b) but for one case (S3): my program, written before I had
your figures for the checks, gives your 75 figures. (d) is not quite.

R6 (REQUIRED). CHECK (d) IN WORDS. The sheet gives two cases ("of the ten ... at least eight"; "all eleven, and then
nine of eleven"); the program has a rule, four fifths rounded up, of whichever airfields qualify, and it will be
needed: in your rehearsal (d) is taken of seven airfields (six needed) and for E_low of six (five needed), and any
split or finer band will have its own number. For K the words do not say which class's events make an airfield
qualify (the program: the very low and low). "None is clear the other way": none of those that qualify (the
program), or none of the eleven? At the true turns the count is as the sheet says (c221.out part 3): for D_low ten
airfields have 300 events or more (the fewest Stansted, 322; Norwich 246); for E_low ten (Stansted 321); for F_low
ten (Stansted 320); for D_mid eleven (the fewest Norwich, 614); for D_verylow none (the most Newcastle, 144). Nine
of eleven is the right fellow of eight of ten: with eleven fair coins nine or more fall one way 67 times in 2,048
(3.3 in 100), and eight or more of ten 56 times in 1,024 (5.5 in 100); eight of eleven would be 11.3 in 100. The
sentence I would put: "(d) Of the airfields whose own figure rests on 300 events or more (for K: of the very low and
low), at least four fifths, rounded up (eight of ten; nine of eleven), have a figure of the same sign as the whole,
and none of them is clear the other way."

R4 (REQUIRED). STATES WITH NO SENTENCE. The rules for depth ("After a LOW barometer ...") are written for D_low
above nought only: they speak of L4 and of D_low and D_mid "holding", and a line holds only above nought. So:

- D_low below nought, clear, checks passed: the sentence is written, but not whether it says "a low barometer's", "a
  turn of the barometer, whatever its depth" or "a bottom of 995 hPa or lower". I would put: "The three wordings of
  depth are used on D_low's side of nought: for 'L4 holds' read 'K is clear, with its checks, on the side of D_low';
  for 'D_mid holds' read 'D_mid is clear, with its checks, on the side of D_low'."
- D_low holds, and K is clear but one of K's checks fails, or K is clear on the other side: none of the three cases
  fits. I would put: "In every case not named, 'after a bottom of 995 hPa or lower' is said, and K is told with its
  range and its state."
- F_low below nought, clear, checks passed: no sentence. I would put: "gust reports were fewer in the six hours
  after the barometer's lowest reading than in the two hours up to it".
- D_low not clear while D_mid or K is clear with its checks: no sentence. I would put: "The figure that is clear is
  told in its own words ('after a middling bottom ...'; 'the change at the turn was larger after low bottoms than
  after middling ones'), and nothing is said of the saying."

Your three cases: a figure below nought and clear with checks passed is covered for D_low and E_low and for the very
low ("the same sentences"), not for F_low, D_mid or K (above). K clear and D_mid not: covered ("After a LOW
barometer"). E_low and F_low clear with opposite signs: E_low below and F_low above gives two sentences that say one
thing; E_low above and F_low below needs the sentence for F_low above.

R5 (REQUIRED). "F_low above nought, clear, checks passed, and E_low not above nought with its checks" reads two
ways: "E_low's sentence is not told" (E_low not clear, or below nought, or above with a failed check), or "E_low is
at or below nought, and its checks pass". They part when E_low is above nought and not clear, or clear with a failed
check; and under the first reading "a rise of 2 hPa is seen too late to give warning" would be told while E_low's
range still allows a warning. I would put: "F_low above nought, clear, checks passed: 'gust reports were more
frequent in the six hours after the lowest reading than in the two hours up to it'. Only if E_low is below nought
and clear with its checks is added: 'a rise of 2 hPa is seen too late to give warning of them'. If E_low is not
clear: 'whether the first rise still gives warning these reports cannot tell', with E_low's range."

## D. The worlds

R2 (REQUIRED). WHAT W3 AND W4 CAN SHOW. In W3 every report's chance is that of its own stratum (or of a wider class
common to the whole stratum), so in each stratum the rows after and the rows before have one chance, and the mean of
every like-with-like figure is nought whatever the strata are: with the chance in place of the flag I get 1e-16 for
all six (c221.out). The same holds in W4, where both sides get the chance times 1.5. So W3 tries the ranges and the
bookkeeping at the real windows (a real use: your 19 of 20), and W4 shows that the mend from an anomaly to a
difference took away the first draft's fault; neither can fail because a stratum is too coarse, which is the fault
R1 found. This is the same thing I said of the first draft's W2, one level down, and I did not see it in W3 until I
made it. Two consequences: the lean of K in W3 (-0.09, 2.1 standard errors) needed no chase, being chance by
construction, as your sixty other draws found; and item 7 at the foot ("a world that can fail for the reason it is
there") is true of W5 only. The sentence I would put, under PART TWO: "In W3 and W4 the mean of every figure is
nought by construction, since a gust is drawn with the chance of the report's own stratum; they try the ranges and
the program at the true windows, not whether the strata are fine enough. That is tried by a chance taken from a
finer cell than the stratum (W6)." And a W6, which after the mend of R1 can only be the 3-hour block (S7).

W5 can fail and is of the right size, loosely marked (S2). W1 I have by arithmetic of my own to the digit.

IS THE MISSED MARK HONESTLY HANDLED? Yes. The sheet tells the miss, the old band and the reason; the program prints
that the first form is not met; and the reason is right: the planted share is one tenth less the reports that were
gust reports already, give or take the chance share of multiples of ten among a world's rows, and my own figures are
yours (9.37 to 9.81; 9.40 to 10.01). The new band is about one either way of what arithmetic gives, and not shaped
to let 10.01 through by a hair.

ARE THE MADE-UP GUSTS CLEAN OF THE TRUE PAIRING? For the figures with the direction in the stratum, yes, wholly:
their mean is nought whatever the real gusts did, and their scatter hangs on the rows' strata alone. For D0_low not
wholly (S4).

S2 (SUGGESTED). W5's marks are loose. Over twenty draws the spread of D_low is 0.175 (mine), so "between 2.0 and
3.6" is the mean and 4.6 spreads either way, and "the mean between 2.6 and 3.2" is between seven and eight standard
errors of the mean either way: a program a tenth short would pass. The exact value can be had without drawing (the
figure with the chance in place of the flag); I would mark the mean of the twenty within three of its standard
errors of that.

S4 (SUGGESTED). "No real gust is read" (PART TWO) is not so to the letter: the all-weather share of a stratum holds
the real gusts of the rows themselves. Of all reports of the used years, 2.5 in 100 stand BEFORE or AFTER a very low
or low event; of those of 17 knots or more, 9.5 in 100 (b221.out). For the figures with the direction in the stratum
this cancels exactly; for D0_low it does not, so a small part of the -2.3 is the real pairing's own. I would put:
"no real gust is read beside a turn, except as one of the reports of its stratum's all-weather share (2.5 in 100 of
all reports are rows of the very low and low; 9.5 in 100 at 17 knots or more)".

S7 (SUGGESTED). Put the trial by the 3-hour block on the sheet as W6 or as a print: inside a stratum the rows after
are day rows 9.0 in 100 more often than the rows before, so the hour could lean the figure, and it does not (+0.02
for D_low). It is the one trial of a finer cell that is left once the direction is exact.

## E. The chances, and what is in part seen

I saw nothing that shows a real gust at a true turn, in your outputs or mine, with the reservation of my slips.

- D0_low: its sign is all but given away, and the sheet says so. The count's part 4 (the rows after of 12 knots or
  more blow from the west, those before from the south) with the quarter table gives the direction, and the made-up
  -2.3 gives the size; only a real difference above +2.3 would turn it.
- D_low as the sheet stands (by the twelfth): until this check nothing gave it away. Now R1 does, in part: its
  nought-point is -0.22. With the ten degrees in the stratum nothing gives D_low away, and the chances can stand as
  they are; I see no reason in my figures to move L1, L3, L3b, L4 or L6 after the mend. (The lean of K was nought,
  +0.04.)
- Not said on the sheet: the rows' own part in the all-weather shares behind the -2.3 (S4); and, once you have read
  this report, my trials by the year (S9).

S9 (SUGGESTED). Under "What I have seen": "My checker's trials with chances by the year (which may follow single
storms): D_low between -0.13 and +0.00, none clear of its noise (0.10). Not used."

## F. Words that two programs or two tellers could take differently

R6, R5, R7 and R4 above. And:

S3 (SUGGESTED). Three places where I followed your program because the words were silent. W1: "running number at its
airfield" is counted from nought over all the airfield's reports with a mean speed, used years or not, in order of
time. Check (b): an airfield with no figure in a redrawing is left out of that redrawing's mean; and "clear by that
range" means clear with the sign of the whole. The worlds' print of how often (d) passes takes "the ten airfields
with the most events" and counts those "above nought", because a shifted world leaves few airfields with 300 events
(seven, seven and two in the three named worlds) and its figure has no sign to keep; in the three worlds that gives
4, 4 and 3 of ten where the figure's own sign gives 6, 6 and 7. The sheet should say each.

S5 (SUGGESTED). "From the same quarter" in the verdict's words: a reader takes a quarter for 90 degrees. After the
mend: "from the same direction (to ten degrees)".

S8 (SUGGESTED). After the mend, no further round is needed for the three worlds if you hold the mended program to
figures I have laid down now (out/g221.out and g221.json: the six figures with ranges and the five checks on D_low
with the ten degrees in the stratum; world k = +3: D_low -0.13 (-0.42 to +0.16); k = -5: -0.18 (-0.42 to +0.04); k =
+8: -0.23 (-0.58 to +0.05)). The worlds must be run again, and the sheet's figures that hang on the strata made
again (6,778 strata with a report; 86 and 85; 82 and 77; the marks' figures; the weights of R7).

## What I did not check

- The readers' three lists against the foot of the sheet item by item: I read the head of each item (some 350
  characters) and found none that the foot does not answer or name as not taken.
- first-squall.py, lean_k.py, prior-search.txt and the first draft of the sheet: not opened in this check.
- The count mode's parts 1 to 3 on the mended strata; part 4 I made again in full.
- The ranges in PART TWO by my own program: I made values only, so "the range holds nought in 19 of 20" is yours. In
  PART ONE I made ranges in the three named worlds only; the 57 of 60 is yours.
- The checks on figures other than D_low: my program makes them for the like-with-like figures; K's check (a) is not
  yet written in it. The printed-beside part of your scoring I read and did not run.
- rehearse.out beyond its form (the lines of the figures, the lines, the checks and the weights).
- Whether the ten degrees are fine enough: a report gives no finer direction, so I cannot try it.
- Why the year's trial leans as it does, and whether a year's way with gusts moves the real figure (R3).

## Commands

All from my folder, each as one process: `nice -n 15 <python of the numpy environment> -I -B a221.py` (then b221.py,
c221.py, d221.py, e221.py, f221.py, g221.py, theirs221.py), with the three thread variables set to 1; a few lines of
python to set your worlds-try2.json beside my a221.json (cmp221.out); `diff` and `cmp` of your third run against the
second; `sha256sum -c` on my list of your files at the start and at the close.

## Files

In s221: a221.py (rows; figures; checks; three worlds), b221.py (W0 and W1 in sixty worlds; PART TWO), c221.py
(chances from finer cells; speeds and directions inside a stratum; events by airfield; rows twice), d221.py (the
years with no barometer; the mend tried), e221.py (a factor for airfield and year), f221.py (the lean with ranges,
by airfield and by speed), g221.py (the three worlds with the ten degrees in the stratum), theirs221.py; their
outputs in out/; copies of all of these in rep/; start221.sha.

## Closing checks

- Every figure of this report looked up by program in the outputs it rests on (160 figures; the three not found are
  my own arithmetic of the coins under R6).
- Your seven files that I fingerprinted at my start (the sheet, squall.py, count.out, worlds-try1.out,
  worlds-try2.out, lean_k.out, rehearse.out) are unchanged at my close. During my read the outputs of your third run
  of the worlds appeared (worlds.out, worlds.log, worlds.json, worlds.done, at 08:29); nothing else in your folder
  is newer than my start.
- No process of mine is running; no python process at all at my close. My error files are empty.
- The sweep for addresses, harness paths and identifiers over this report and rep/: 0. Lines over 118 columns: 0.
  Characters outside plain ASCII in the report and rep/: 0. The two words I avoid: 0. The names pass over my folder
  and over this report: totals: {}.
- No page image, raw report or large table is in rep/; work/ is empty.

Counts: REQUIRED 7, SUGGESTED 9.

FINISH 08:56 UTC, 14 December 2026.
