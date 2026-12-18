# check-self-113: Halley 1693, the Breslau table and the annuities: the sheet scored, the reading attacked

START 17:51 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Whose figures: every figure below is from a program of mine kept under ~/night/check/s266/ and run on MY typing
of the scan (made before yours was opened). Where a figure is yours made again I say "yours made again"; the
rest are mine. I did not run and did not read your two programs (src/halley.py, after/looks.py); I read their
outputs, the sheet, the seal, the draft reading and the five data files, the last only after my typing was saved.

## Verdict (to quote)

> My typing of the table, the sums, the fifteen annuity values, the 52 present values and the six lines of the
> example, made from the scan before yours was opened, is yours in every figure, and I read 0,00008123 as you do.
> By my own program the six lines score as you have them: N1 failed (6 of 15), N2 failed (10 of 15), N3 to N6
> held; your reading of his rule is right (ages 1 and 10 come out to the last place). Statements 1 and 2 stand.
> Statement 3 does not stand as worded. The agreement of each value with the next is what ANY right reckoning
> over one end of the table shows, so it does not show a chain; and it is not kept: five of the ten links from
> 65 down to 20 are off by more than rounding can make, the six from 65 to 40 all one way, and the value at 35
> stands alone as those at 5 and 15 do. Your bound is right (5.244; his 5.32 is 0.08 to 0.14 above every lawful
> row that holds his 107), and his own paper is with you there: he supposes every life ended at a hundred
> (p. 610) and his table of deaths (p. 599) gives about 109 to 119 living after 84. But "the old in his
> annuities are more than the old in his total" is a cause the figures do not single out: no one end of the
> table gives his eleven values (what they ask grows from 50 at age 70 to 113 at age 40, and ages 1 and 10 allow
> no more than 59), so part of what stands above the table from 20 to 65 is no end at all. The reading for ages
> 5 and 15 is 0.010 and 0.022 off, outside his rounding at both, and a reading with one free choice fits both to
> the last place. Statement 4 is the right weight for a reading kept in the folder; before any page the unread
> paper on his higher ages has to be read, for it bears on the whole of statement 3.

## What I kept to

No network, no host asked. Written only under ~/night/check/ (this report and the folder s266). Nothing of
yours edited or run. One process at a time, nice 15, Python -I -B, the three thread variables set in every
program. The scan read as pictures only; pictures and my typed tables stay in s266/work, none in s266/rep.
Your seventeen named files were fingerprinted at my start (start266.sha) and again at the close.
My interest: I am asked to attack, and a checker who finds nothing looks idle; weigh my findings with that.

## 1. The typing and the gate

MY TYPING. From my own crops of the first scan at 420 dots to the inch (pp. 600, 603, 609) and at 1000 dots
(the fourth terms of the example), saved at 17:54 before any file of yours under data/ was opened.
Held to yours by program (halley266.out, A): table 84 ages, differing none; sums 14 rows, differing none;
annuities 15, differing none; present values 52, differing none; the example 6 lines, differing none.

DOUBTS OF MINE, AND HOW THEY ENDED. (i) Age 16, "622": the middle figure was unclear to me; the sum of its seven
(4270) and the example (661 less 622 is his 39) both hold it. (ii) The annuity rows 20, 45, 70 I first read at
110 dots only; read again at 420 dots in BOTH copies: 12,78; 9,91; 5,32; and 11,12 at 35 is clear in both.
(iii) "38 to 1 for a Man of 50" read again at 420 dots: 38 and 50, clear.

THE LAST FIGURE OF THE THIRD LINE'S FOURTH TERM. I read 3: 0,00008123. In the first copy at 1000 dots the glyph
is open at the left with the flat top of the 3 in 0,00000348 two lines above; the 8 that stands earlier in the
same number is closed. In the second copy (poorer type) it has the same shape, less surely. Arithmetic (mine):
his factors give 0.00007586; a product of 15112 gives 0.00008123; a product of 15120 gives 0.00008128, and
15120 is 21 x 24 x 30. So the two readings of the glyph would name two different slips (one figure of the
product raised; or 30 for 28 in the third number). The print has 28 and 14112, and the glyph reads 3.

THE SECOND COPY. Not "the same images" as files (copies266.out): for p. 603 the first file holds a one-bit
picture of 3089 by 4812 points, the second a grey layer and a one-bit mask of 3200 by 4938 over a coarse grey
ground, both at 600 dots. It is the same printing (the same broken types in the table of p. 603). A copy of
one printing is one source; nothing here has a second witness, and none is needed for a replay of a print
from itself.

THE GATE (halley266.out, B; all mine). From my typing: 12 of 12 sums of seven as he prints them; the 84 ages and
his 107 make 34000.
- Would it show a fault? Any change of ONE number is shown, whatever its size: of 2094 one-figure faults, 2094.
- What it would miss: two faults in one seven that cancel. Of 158499 pairs of one-figure faults in two numbers
  of one seven, 3733 pass the gate, and in 1403 of those the table still falls from age to age. Two numbers
  of one seven changing places pass the gate in all 252 cases, but the table then never still falls (0).
  And a fault matched by a misprint of his sum, as your sheet says.
- What it does not try at all: the 15 annuity values, the 52 present values, the lines of the example.
  For those the check is two typings made apart, which now exists (yours and mine agree in all).
- His own text tries the table further, and all of it holds (mine): under 18 11997, above 56 3950, between
  18053; 560 and 7; 377, 445, 68; 531, its half between the rows 57 and 58 (272, 262); p. 605: 610, 490, 50,
  73, 298900, 3650, 295250; the example's 18 numbers of the dead are the table's differences in 6 of 6 lines
  (ages 10 to 16, 30 to 36, 40 to 46 tried a second time); p. 598: 1238, 1174, 890, 692 (the table's age 7).

## 2. The score (my program, my typing; halley266.out, C)

Your reading of his rule is right: p. 602-603 says the purchaser pays "for only such a part of the value of the
Annuity, as he has Chances that he is living", reckoned "yearly" and summed; the chance is the living after so
many years over the living of the age proposed, "both given by the Table". By that rule, nothing after 84:

    age   1      5      10     15     20     25     30     35     40     45     50     55     60     65     70
    his   10.28  13.40  13.44  13.33  12.78  12.27  11.72  11.12  10.57  9.91   9.21   8.51   7.60   6.54   5.32
    PLAIN 10.276 13.007 13.442 13.181 12.767 12.252 11.704 11.132 10.526 9.854  9.136  8.416  7.460  6.324  4.966

All fifteen are yours made again to the last place printed. His 10.28 and 13.44 are the rounded sums
(10.2762, 13.4423); 10.2762 cut would be 10.27, so he rounds and does not cut.

- N1 (12 or more of 15 within 0.02 by PLAIN): 6 of 15. FAILED. (Yours: failed.)
- N2 (all 15 within 0.10): 10 of 15. FAILED. (Yours: failed.)
- N3 (PLAIN at 60, 65, 70 all below his): -0.140, -0.216, -0.354. HELD.
- N4 (sum of 15 absolute differences smaller with TAIL): PLAIN 1.584, TAIL 1.011. HELD.
- N5 (one or more differ by more than 0.05 under both): ages 5, 15, 60, 65, 70. HELD.
- N6 (PLAIN at 36 between 10.9 and 11.1): 11.021. HELD.

No line turns on a hair: the nearest any difference comes to a mark is 0.0020 from 0.02 (age 25, on a line
that failed by six), 0.0064 from 0.10, 0.0052 from 0.05. The priced "single thing" (the method wrong by a year)
did not happen: the row after gives 11.740 at age 1 and 13.423 at 10 where PLAIN gives his 10.28 and 13.44; the
row before gives 12.859 at 20, where his 12.78 is 0.013 from PLAIN (at 10 the row before cannot be told: 13.442).

## 3. The after-looks

### (a) Each value from his own next value

Yours made again (halley266.out, D; tiny266.out to four places): his print less the chain, 65 +0.0201;
60 +0.0122; 55 +0.0069; 50 +0.0150; 45 +0.0074; 40 +0.0072; 35 -0.0424; 30 +0.0241; 25 +0.0071; 20 -0.0001;
15 +0.140; 10 -0.108; 5 +0.395; 1 -0.224.

IS "ONE RECKONING CARRIED DOWN" THE ONLY READING? No. The chain is an identity: for any numbers of the living,
with any end after 84, the true value at x is the years between plus the factor times the true value at the
later age. So fifteen separate sums over one table, or running sums from the top, or a chain, all show it
alike. Tried by made-up prints (mine): PLAIN, your TAIL, and the even fall to nought at 103, each rounded to
two places and put through the same test, give a largest "print less chain" of 0.0072, 0.0066, 0.0065, and
0 of 14 links beyond what rounding can make. The test cannot tell a chain from any other right reckoning.

AND THE AGREEMENT IS NOT KEPT. Two prints rounded to 0.005 can make at most 0.005 + 0.005 x the factor, here
0.0078 to 0.0086. Of the ten links from 65 down to 20, five are beyond that: 65 (+0.020), 60 (+0.012),
50 (+0.015), 35 (-0.042), 30 (+0.024). The six links from 65 to 40 are all above the chain (by coin, 0.031).
So his column is not a right reckoning from his table over ANY one end, printed to the last place.

THE VALUE AT 35 STANDS ALONE. Skipping one age (mine): 30 from his 40 is -0.005 (within rounding); 30 from his
printed 35 is +0.024 (beyond); 35 from his 40 is 11.162 where he prints 11,12. So the value at 30 was not
made from the printed 11,12, just as 1 and 10 were not made from the printed 13,40 and 13,33; and 11,16 is one
figure from 11,12 (within 0.002 of the chain). By the test that sets 5 and 15 apart, 35 is a third.

ONE NUMBER FOR ANY END. Every row after 84 acts on all fifteen values through one number, T = the sum over the
ages after 84 of 1.06^-(a-70) x living(a): it adds T x 1.06^-(70-x) / living(x) at age x. What each of his
values asks of T by itself, with the range his rounding leaves (mine): 70: 50.2 (49.5 to 50.9); 65: 55.4
(54.1 to 56.7); 60: 60.7 (58.5 to 62.8); 55: 65.5 (62.0 to 69.0); 50: 82.1 (76.6 to 87.7); 45: 94.6 (86.1 to
103.2); 40: 113.1 (100.4 to 125.9); 30: 58.0 to 112.6; 25: 101.7 to 179.8; 20: 85.0 to 195.2; and ages 1 and
10 are right to the last place only for T from 0 to 58.9. The ranges at 70, 65, 55, 50, 45, 40 do not overlap
one another. The best one T for the eleven ages 20 to 70 (more266.out, 1): least greatest difference 0.026
(T = 52.9); least sum 0.184 (T = 55.4); never fewer than 6 of 11 beyond 0.005. With the T that 5.32 asks
(50.2) his prints from 20 to 65 are still above by +0.008, +0.012, +0.006, (35: -0.026), +0.025, +0.026,
+0.029, +0.022, +0.024, +0.020.

### (b) The end of the table

THE BOUND IS RIGHT (mine, by search over whole-number rows that never rise, none above 20, 107 persons, ages
85 to 100): the greatest is [20, 20, 20, 20, 20, 7], adding 0.278: 5.244. Yours made again. The least such
row (sevens and sixes to age 100) gives 5.180; a row falling at every step from below 20 (19, 18, 17, 16,
15, 14, 8) gives 5.238; all 107 at 85, no falling row, 5.281; your TAIL 5.207. So his 5.32 is 0.076 to 0.140
above every lawful row. The fewest persons after 84 that reach 5.32, never rising and none above 20: 143
(140 to reach 5.315).

THE EVEN ROWS (yours made again): nought at 100: 150 persons, 5.310, greatest difference over 20 to 70 0.030;
101: 160, 5.326, 0.028; 102: 170, 5.343, 0.027; 103: 180, 5.358, 0.038. "Within 0.04" stands. But see (a):
within 0.04 is five times his rounding, and the row that fits the eleven best (103) misses 70 itself by 0.038.

HIS OWN PAPER ON THE END. Two places, neither used in your reading.
- p. 610, of the example: "to the 60th year, when we suppose the elder Life of Forty certainly to be expired",
  then the first and second "till Seventy", then "to Ninety for the single youngest Life". He supposes every
  life ended at a hundred. Rows that reach nought at 101 to 103 are against his own text; a row to nought at
  100 (the last living at 99) is not.
- p. 599, the table of deaths (I read it at 420 dots; its last ages: 84, 90, 91, then 98, 99, 100 with 0, 1/5,
  3/5). The figures of its third line sit half a step from the ages over them, so there are two ways to set
  them. B, the first figure to the first age (4 at 84, 2 a year from 85 to 89, 1 at 90, 1 at 91, 1 a year from
  92 to 97): those dying at an age or after it come to 139.8, 63.3, 35.8, 22.8 at 70, 77, 81, 84, where his
  table of the living has 142, 68, 34, 20. A, by the place on the line (2 at 84, 1 a year after): 119.8, 47.8,
  20.8, 9.8. B is the reading his own table of the living bears out. By B the living after 84 are 118.6
  persons (each age: all who die at it or later) or 109.2 (less half the year's dead), value at 70 5.248 or
  5.227; scaled to 107, 5.222. By A, 40.6 or 36.7 persons, 5.065 or 5.056. Either way his table of deaths
  has no 150 to 180 persons after 84, and B gives 109 to 119 where his total has 107. So the 107 does not
  look like a slip of the total: his table of deaths, set as B, gives much the same, and the annuity at 70
  is above both.

ANOTHER PLAIN WAY TO 5.32 THAT KEEPS 107? None that I can find (halley266.out, F; all mine). Each way is shown
with what it would make of ages 1 and 10, which are right by the plain rule:
- another rate: 4.48 in the hundred by PLAIN, or 5.72 with the greatest row, gives 5.320; but then 12.71 or
  10.66 at age 1 and 16.53 or 13.94 at age 10.
- the first payment at once: 5.966. Payments by the half year: 5.216 by PLAIN, and 10.53 and 13.69 at 1, 10.
- paid to the day of death (half a payment in the last year): 5.307 by PLAIN (nobody after 84), the nearest
  of all; but 10.46 and 13.54 at 1 and 10, and 5.577 with the greatest row after 84.
- the row before (a person a year younger): 5.258; the row after: 4.707; the living of the next age in the
  divisor: 5.384 (5.685 with the greatest row).
- his printed present values in place of the powers: 4.966, no change.
- his own remark (p. 610, of three lives) that "every 4th or 5th year may suffice, interpoling for the
  intermediate years": terms at every 5th year with straight lines between give 5.122 at 70 (5.197 if age 84
  is itself a node, 5.443 with your TAIL), every 4th year 5.055; but used at every age the same working gives
  13.58 or 13.53 at age 10 where his 13.44 is the exact sum, and 7.625 at 60 where he has 7.60. So not that
  working in that form at every age. Used for the last years only, it cannot be told from more persons.
What ages 1 and 10 allow is narrow: anything that changes the rule changes them. Left standing: more persons
after 84 than his total has; or a reckoning of the last years that ran high. The figures do not choose, and
(a) shows something beside an end at work from 40 to 65.

### (c) Ages 5 and 15

Yours made again: the living of the next age in the divisor gives 13.410 and 13.308 (+0.010, -0.022 from his
print); on the chain value in place of the plain sum 13.408 and 13.317 (+0.008, -0.013; mine).
- Is it over-told? As "within 0.02", yes: the second is 0.022. And neither is within his rounding: the factor
  his print asks is 1.0299 to 1.0306 at 5 and 1.0109 to 1.0117 at 15; the table's living(x)/living(x+1) is
  1.0310 and 1.0096. The slip would make errors of 0.403 and 0.127 where his are 0.393 and 0.149.
- What speaks for it: it has no free choice, and it gives a large error at 5 and a small one at 15 as he has.
  By rough arithmetic of mine (the two errors taken as any figures from 0 to 0.5; a supposition, not a
  measure) one such reading comes this near with chance 0.0035, some one of twelve with about 0.04.
- What speaks against telling it as found: readings WITH a free choice do better. One year's term counted
  twice: the 13th year at age 5 gives 13.397, the 26th at age 15 gives 13.334, both his print to the last
  place; and there is such a year at each age by the mere closeness of the terms. The value of another age:
  PLAIN at 13 is 13.319, nearer his 13.33 than the reading's 13.308 (at 5 the nearest is age 12, 13.383;
  then 11 and 8, 13.423 and 13.424). Two values cannot carry a reading picked after the look.
- Plain readings you had not tried, all mine: the value of another age (above); a term counted twice (above);
  the slip laid on the chain value (above); paid to the day of death (13.54 at 10, so not his rule). None is
  better than "not known".
- One figure: 13,00 is one figure from 13,40 and 0.007 from the plain sum (which would print 13,01); no
  one-figure change of 13,33 comes nearer the plain sum than 13,23 (+0.049). Yours made again.

### (d) "38 to 1 for a Man of 50"

Yours made again: his rule gives 30.5 at 50; 38.7 at 45; 37.7 at 46; 98.7 at 20 for his "100 to 1" (99.7 at
19, 100.7 at 18). The ages where the rule gives 38 to the nearest whole are 6 and 46 only (45 gives 39).
He gives round odds elsewhere (80 to 1 is exact; 100 to 1 for 98.7), so 30 to 1 is what the table would have
him say, and 38 is one figure from 30. A misread age needs both figures of 50 changed. The reading of the
print is not in doubt (read at 420 dots). I see no third reading: 38 to 1 would want 8.8 or 8.9 dead in the
year at 50; the table of the living has 11, and the table of deaths on p. 599 has 10 and 11 about that age.

## 4. The statements, sentence by sentence

STATEMENT 1 stands. "Every sum": 12 of 12, the total, 11997, 3950, 18053 (mine). "The men able to bear arms":
half of 18053 is 9026.5, he prints 9027: a rounding, as you have it. Odds at 25 (560 to 7) and at 40 (377 to
68): so. The even wager at 30: so. The example for two lives: all seven figures. The logarithm's complement
9.974694 and 16.5787 for his 16,58: so. One thing to add for exactness: "100 to 1" is 98.7, a round figure,
neither "as he prints" nor a fault. And "the table stands" means the typed table is his print and his sums;
nothing here tries the table against the bills, as statement 4 says.

STATEMENT 2 stands, with three small things.
- "38 is the table's figure for a man of 45 or 46": 38.7 and 37.7; say "between 45 and 46", or give the two.
  And the statement names only the misread age; the list has the one-figure reading (30). Give both or neither:
  the sheet promised no why.
- "Five of his 52 present values are cut short": so (7, 21, 29, 45, 80 years; mine). But the list's "each a
  power whose fifth place is 5 or 6" is not right: all five have 5 there (0.66505711, 0.29415540, 0.18455674,
  0.07265007, 0.00945215). Of the 52 powers ten have 5 in the fifth place: five he raises (5, 31, 32, 39, 65
  years), five he does not; the other 42 are all as rounded (more266.out, 3).
- The list's "years 5 and 6 are 2 and 1 off in the last place" is by his PRINTED present values. By the exact
  power the fifth year is his print to the last place (0.00031071) and the sixth is 4 off. So he may have
  used more places than he prints. And "THREE small things" is a count in a title: with these two last
  figures there are three things and two last places.

STATEMENT 3, the title: "ONE CHAIN, RIGHT IN ITS LINKS, WITH TWO VALUES WRONG AND AN END THAT IS NOT HIS
TABLE'S". Not as worded. "One chain": not shown (3a above). "Right in its links": five of ten are not, by more
than rounding. "Two values wrong": by the same test 35 is a third, by 0.04. "An end that is not his table's":
5.32 is above every lawful end; that it IS an end is not shown.

3a stands (10.276 and 13.442; and with any T up to 58.9).

3b. "From 70 down to 20 each value follows from the next within 0.02 (0.04 at 35)": 30 is +0.024 and 65 is
+0.0201; say "within 0.02 but for the two links that touch 35 (0.04 and 0.02)". "So the eleven are one
reckoning carried down from the oldest age, and they stand or fall with its beginning": does not follow
(section 3a), and is not what the figures show: five links are beyond rounding, and with the beginning
granted (T = 50.2) the values from 20 to 65 are still 0.006 to 0.029 above, 35 excepted.

3c. "5.32 at 70 is more than his table allows: 0.35 above the sum to 84, and above the most that his own 107
persons after 84 could add (5.24)": stands (0.354; 5.244), with its conditions said: never rising, none above
20. "It is what the table gives if the living go on falling evenly from the 20 of age 84 to none at about a
hundred, which makes 150 to 180 persons": for 5.32 itself the even rows are those to 100 or 101, 150 to 160
persons; 180 is the row that fits all eleven best and gives 5.358 at 70; and whatever the shape, 143 at the
least. "Where his total of 34,000 counts 107": so; and his table of deaths counts about 109 to 119, and
p. 610 ends life at a hundred: say them, they are the strongest part of 3c.
"So the old in his annuities are more than the old in his total": this is a why, which the sheet said would
not be given, and the arithmetic does not single it out. Against it as THE reading: no one end gives the
eleven values; the values at 20, 25, 40, 45, 50, 55 ask a T (62 and more) that his 13.44 at age 10 does not
allow (58.9 at most); so a part of what stands above the table between 20 and 65 is not an end of the table
whatever the end. What arithmetic shows is only: his 5.32 is 0.08 to 0.14 above every lawful end, and from
20 to 65 his prints are 0.01 to 0.03 above the table even with the end that gives 5.32.
"By his total, his values from 40 to 70 would be 0.03 to 0.11 lower than printed": that is one row (your
TAIL: 0.031 at 40, 0.113 at 70; yours made again). For any lawful row (mine): at 40 0.029 to 0.032; at 50
0.038 to 0.047; at 60 0.049 to 0.070; at 65 0.062 to 0.098; at 70 0.076 to 0.140; by his table of deaths
scaled to 107, 0.030 at 40 to 0.098 at 70. Say "about 0.03 at 40 to about 0.1 at 70 (0.08 to 0.14 by the
row)".

3d. "Two values stand alone ... (the table gives 13.01) ... (13.18)": so. "Neither follows from the value
after it, and the values before them are right, so nothing was carried from them": so (1 from 10 skipping 5:
+0.005, within rounding). The same sentence is true of 35 (section 3a). "Each is within 0.02 of what comes of
dividing by the living of the NEXT age (13.41, 13.31)": 0.010 and 0.022; and see 3(c) for its weight. "The
first is also one figure from 13,00": so, 0.007 from the plain sum. "I cannot tell a slip of the pen from a
slip of the press": right, and it is the sentence to keep.

## 5. What is known, and the paper itself

STATEMENT 4'S WEIGHT. For a reading that stays in the folder it is right: it says the two works were not read
and that 3c may be old. For a page it is too light in one clause. A paper whose abstract says it rebuilds his
distribution at the higher ages, "missing in his paper", can hardly do that without his annuity values, which
are the only place where those ages act. So it bears on 3b, 3c and 3d together, not on 3c alone, and it may
hold the very figures of sections 3(a) and 3(b) above or an answer to them. Before a page: read it, or the
page tells statement 3 as unsearched ground and makes no claim of anything new. I cannot read it (no network).
From my general recollection only, with no figure and not checked: an article by J. E. Ciecka of about 2008 on
this life table and its uses makes his worked figures again, and Hald's history has a chapter on this paper.
Treat these as names to search, not as findings.

THE PAPER ITSELF (I read all sixteen pages as pictures; pp. 599, 600, 602, 603, 609 also at 420 dots).
- p. 604, "a Life of Ten Years being almost worth 13 1/2 years purchase, whereas one of 36 is worth but 11":
  with you. 13.44; at 36 the plain sum is 11.021 and the chain from his 10.57 gives 11.054. It does not tell
  his 11,12 at 35 from 11,16. "Young Lives ... are worth above 13 years Purchase": the plain sum at 5 is
  13.007, so this holds with or without his 13,40.
- p. 610, life ended at a hundred, and p. 599, the table of deaths: with you on the bound, against rows to
  101 or 103, and against "more old" as anything he held (section 3b).
- p. 610, "every 4th or 5th year may suffice, interpoling for the intermediate years secundum artem": his own
  word that an approximate working was lawful to him. Statement 4 quotes "some Compendia" only; this sentence
  belongs beside it. It is the one thing in the paper that bears AGAINST 3c's "more old": a working of that
  kind makes values run high with no more persons. In its plainest form, used at every age, it does not give
  his column (section 3b); used for the last years only it cannot be told from more persons.
- Nothing else in the sixteen pages bears on the annuity values that I can see.

## 6. The sheet, the seal, the tally

The seal: its nine files verify, 9 of 9 (the shell's sha256sum against your list). By the files' times the
sheet closed at 17:43:40, the seal is 17:44:53, the run's output 17:44:57: the order is right. One file of the
nine, data/annuity.tsv, was last written at 17:44:33, after the sheet's closing line and before the seal; it
is in the seal list and equals my typing in all fifteen values, so nothing hangs on it.
The tally (rows for N1 to N6 of the halley sheet): outcomes as my score has them, N1 and N2 failed, N3 to N6
held; N3 and N4 are marked as one sign, rightly. Not marked: N1, N2 and N5 turned on one event (the values at
5 and 15 and the old ages), so the six lines are about three forecasts, not six.

## Findings

1. REQUIRED. Statement 3's title and 3b: "one chain" and "one reckoning carried down from the oldest age" do not
   follow from the agreement of each value with the next; any right reckoning over one end shows it (made-up
   prints: 0 of 14 links beyond rounding, largest 0.0072). Say what was found, not how he worked.
2. REQUIRED. "Right in its links" is not so: five of the ten links from 65 to 20 are beyond what rounding can
   make (65, 60, 50, 35, 30), and the six from 65 to 40 all lean up. Say it.
3. REQUIRED. 3b's figure: not "within 0.02 (0.04 at 35)": 30 is +0.024, 65 is +0.0201.
4. REQUIRED. "Two values wrong" is a count in a title: 35 stands alone by the same test as 5 and 15 (30 follows
   from 40 within rounding and not from the printed 11,12; 11,16 is one figure away). Count it, or say "two far
   out and a third by 0.04".
5. REQUIRED. 3c, "So the old in his annuities are more than the old in his total": strike or turn into what
   arithmetic shows. No one end gives his eleven values (T asked: 50.2 at 70 to 113.1 at 40; best single end
   leaves 6 of 11 beyond 0.005); ages 1 and 10 allow T up to 58.9 only.
6. REQUIRED. 3c's "150 to 180 persons": 150 to 160 for 5.32 by even rows, 143 at the least by any lawful shape;
   180 belongs to the fit of all eleven (5.358 at 70). And "0.03 to 0.11 lower" is one row's figure: by lawful
   rows 0.03 at 40 and 0.08 to 0.14 at 70.
7. REQUIRED. Use his own paper on the end: p. 610 (every life ended at a hundred: rows to 101 or 103 are against
   his text) and p. 599 (his table of deaths gives about 109 to 119 living after 84 by the setting that his
   table of the living bears out; value at 70 5.22 to 5.25). A reading "read whole" has to carry them.
8. REQUIRED. 3d's "within 0.02": 0.010 and 0.022.
9. REQUIRED. The list's "each a power whose fifth place is 5 or 6": all five have 5. (Ten powers have 5 there;
   he raises five and not five; the other 42 are as rounded.)
10. REQUIRED (before any page; nothing to mend in the folder but one clause). Statement 4: the unread paper on
    his higher ages bears on 3b, 3c and 3d together; read it first, or tell statement 3 as unsearched.
11. SUGGESTED. 3d's reading for 5 and 15 carries less than it seems: outside his rounding at both ages; a
    reading with one free choice fits both to the last place (the 13th and the 26th year's term twice); PLAIN
    at 13 (13.319) is nearer 13.33. Tell it as the nearest of the readings without a free choice, about 0.04
    by rough arithmetic, and keep "I cannot tell".
12. SUGGESTED. Statement 2, "38 to 1": give the one-figure reading (30) beside the misread age or give neither;
    "45 or 46" is 38.7 and 37.7 (only 46 and 6 give 38 to the nearest whole).
13. SUGGESTED. The list's "years 5 and 6 are 2 and 1 off": say "by his printed present values"; by the exact
    power the fifth year is his to the last place. And the title's "three" leaves these two last places out.
14. SUGGESTED. Say what the gate would miss (3733 of 158499 pairs of one-figure faults in one seven; 1403 leave
    the table falling) and that the other three tables had no gate before the seal; two typings made apart now
    agree in all, which is their gate. His own text gives more checks of the table (section 1).
15. SUGGESTED. The third line's last figure: say in the list that the glyph reads 3 in both copies and that 8128
    would be the product 15120 (21 x 24 x 30), another slip; so the transcription's 8 is a reading, not a mend.
16. SUGGESTED. "The same images" of the second copy: say "the same printing, another file" (3089 by 4812 one-bit
    against 3200 by 4938 in layers). It is one source either way.
17. SUGGESTED. Put his sentence on "every 4th or 5th year ... interpoling" beside "some Compendia" in statement
    4, with the plain trial of it (5.12 to 5.20 at 70, but 13.58 at 10): his own word that an approximate
    working was lawful, and the only thing in the paper that bears against "more old".
18. SUGGESTED. The other plain ways to 5.32 that I tried and that fail at ages 1 and 10 (section 3b) may be
    listed in the after-look; "paid to the day of death" comes nearest at 70 (5.307) and fails at 10 (13.54).
19. SUGGESTED. The tally: mark N1, N2 and N5 as hanging on one event; and note that the thing priced to sink
    the sheet (a year's offset) did not happen while two lines failed by something not named (his own print).
20. SUGGESTED. data/annuity.tsv was written between the sheet's closing line and the seal; a word in the
    sheet's record on what changed would spare a later reader the question.

## What I did not check

- Anything outside the saved scan: the bills of Breslau, the literature (no network; the two names in
  section 5 are recollection). Nothing of Breslau or of what is known is judged here.
- Your two programs were not read; their printed figures were made again. after/looks.py's twelve readings I
  took from its output; I made again only those I cite as "yours made again".
- The table of deaths on p. 599 I read for its ages from 70 on; its first two lines were read once at 420
  dots and not typed, and the one place in the second line where a figure seems wanting was not chased.
- The figures 7 and 8 of the plate and the reasoning of pp. 604 to 608 were read as text, not tried.
- The setting B of p. 599 rests on his table of the living at four ages; it is my judgment between two
  settings, and both are given.
- The chance figures (0.031 by coin; 0.0035 and 0.04) are rough arithmetic with their suppositions stated,
  not measures.

## Commands and files

All under ~/night/check/s266/ (programs run as: nice -n 15 python3 -I -B NAME; the picture cutter with the
project's own Python, PIL only):
- halley266.py -> out/halley266.out: the typings held together (A), the gate (B), the rule and the six lines
  (C), each value from a later one, made-up prints, T asked (D), the end of the table and p. 599 (E), other
  ways to 5.32 (F), ages 5 and 15 (G), 38 to 1 (H), present values and the example (I).
- more266.py -> out/more266.out: one end for all, fewest persons, the fifth places, ages 5 and 15, 35.
- tiny266.py -> out/tiny266.out: links to four places, age 36, rounded or cut.
- crop266.py: cuts a part of a rendered page (pictures stay in work/).
- out/copies266.out: the picture sizes of the two copies (the shell's pdfimages -list, no program of mine).
- lookup266.py -> out/lookup266.out: the figures of this report looked up in my outputs and your files.
- start266.sha, start266.time; end266.sha at the close.
- work/: rendered pages and crops of both copies, my five typed tables (table, sums, annuity, pv, three).
  None of these is in rep/.

## Closing checks

- Your seventeen named files: unchanged from my start to my close (start266.sha against end266.sha, the same);
  no file under ~/halley is newer than my start. You held them still, as you said.
- My five typed tables carry the time 17:54:17; your data files were opened after that.
- The lookup (lookup266.out): 422 figures in the report, 12 not found as they stand, each looked at by hand:
  three are parts of figures cut at a stop (112.6, 179.8, 195.2); 11,12 is his print of 11.12; 113 and 119 are
  113.1 and 118.6 rounded (113 is also this report's number); 13.94 and 16.53 are 13.937 and 16.528 rounded;
  8128 is the end of 0.00008128; 608 is a page; 2008 is the year in my recollection of section 5, no figure of
  mine.
- Lines longer than 118: 0. Bytes outside plain ASCII: 0 (report, programs, outputs). The sweep for harness
  paths, addresses and identifiers: 0 in the report, the programs, the outputs. The two avoided words: 0.
- The names pass: clean on s266/rep and clean on the whole folder.
- s266/rep holds the programs, their outputs, the two fingerprint files, the start time and this report; no
  picture and no typed table. The 50 pictures and the five typed tables stay in s266/work.
- Nothing of mine is running.
- My slips in this job. (i) At the start I asked the page renderer for a part of a page by its own flags and
  got the whole page at 1000 dots; I cut parts with a small program of my own after that. (ii) My first
  reading of the last line of p. 599, at 110 dots, set its figures by their place on the line (A); at 420 dots
  I tried both settings against his table of the living and give both. (iii) The first draft of this report
  held four figures from my head (a range of odds for 38 to 1, a half-year value with the greatest row, a
  rounded 7.63, "within a tenth"); my read against the outputs caught them, and each is now a program's
  figure or gone.

Counts: REQUIRED 10, SUGGESTED 10. Finished 18:19 UTC, 16 December 2026.

FINISH 20 (REQUIRED 10, SUGGESTED 10)
