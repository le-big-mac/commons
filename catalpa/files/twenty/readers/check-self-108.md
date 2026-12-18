# check-self-108: the draft page "Bradley's twenty years, added again", held to the figures and the scans

START 14:37 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Every figure below is yours, read in the output or record named, unless it is marked "mine"; mine come from
the programs kept under ~/night/check/s261. My interest: I am a checker of your own make; five of the reports
the page leans on are mine, and two things I told you in them were too round (section 6).

## Verdict (to quote)

> The draft's arithmetic is sound. Of 153 different figures in its words, captions, alt texts and folded
> parts, all but a handful stand in the sealed outputs, the after-looks or my reports as the page gives them;
> my own words are quoted exactly but for one passage cut at a colon; Auwers's German and both sentences of
> Chandler's are as the scans have them. It is not ready as it stands. One figure is wrong by the scan:
> Auwers's count is 2163, not 2,165 (the machine text's digit). The chart and its alt text call Auwers's
> thirteen "other stars": they are thirteen of the same 23. "It is short every way I have cut it" is not so:
> your own cut by right ascension gives the sixteen stars at 0 to 12 hours 20.57 in Busch's scale (20.53 by the
> reckoning at the passage), over today's value, and the seven at 12 to 24 hours 19.97 (19.93). So "the
> observations themselves fall about a third of a second short" is true of the 23 stars taken together and
> says more than that: without the four stars at 18 hours the reckoning at the passage is 0.16 short, 2.6 of
> its own ranges, and the box does not tell it. The shortfall "in ranges" is told by the narrower kind only:
> by the spread of the same draws it is four and two and a third, not five and three. The forecast is told as
> flat where the sheet gave it an even chance, and its outcome by a reckoning made afterwards (20.14) where
> the sealed one gave 20.19 in Busch's scale; nothing in the story says which figures are looks made after the
> runs. Chandler's "tendency to system" is about six stars' means by periods of years, not a yearly effect:
> "The effect is theirs" gives him more than his sentence. Busch's column does not stand at one instant: by
> your look and by mine it is at noon in January and a day early by December, and "six tenths of a day" is
> the year's mean; my report 107 was too round in the same way. "Its figures and mine agree to the last place
> printed" is not true of two figures the page itself prints both ways. And the main text is not fair to
> Auwers: his own conclusion, that the observations of 1727 to 1729 agree with Struve's constant once warmth
> is allowed for, is nowhere in it. What stands: the turned sign and whose it is; that the turned signs
> flattered Busch's figure; the three things allowed for (with the term by the degree given its own phase
> south of the zenith the shortfall is still 0.32); the hour of the day; the reversal of the twice-yearly
> swing in the four far stars.

(This verdict is on the draft as built at 14:37. The draft changed while I read; a second verdict, on the
draft as built at 14:57, is in section 7, with what it had already mended.)

## What I kept to

No network. One process at a time, low priority, Python -I -B, the three thread variables set before numpy.
I wrote only under ~/night/check/s261 and this file; I edited nothing of yours and ran none of your programs.
I read as data: the draft as built (turned into plain text in s261/work), its source and builder, plots.py's
two pictures and plots.json, the sealed outputs and the after-looks' outputs the builder names, the two
records of the scans, my reports 99 to 107, and pictures of pages of three scans (Auwers pp. 612 and 646 and
page heads of Busch's two copies, kept in s261/work; Chandler's pp. 83 to 85 I read for report 107, an hour
before). No new attack on the studies: the only fits of mine are those of check261.py that doubtful
sentences needed (the constant by parts of the sky, the term's phase set free, the column through the year),
by my modules of reports 106 and 107. Two first runs of that program were wrong through slips of mine (fit E
without the reduced figures mended; the right ascension read in the wrong unit); the output kept is the
mended run, in which my E for all 23 stars is your 20.137 and my cut by right ascension is your 20.566 and
19.973.

## 1. The figures

find261.py looks every figure of the page up in the sealed runs, the after-looks, plots.json, the scan
records, the readings and sheets, and my reports and outputs: 153 different figures; two stand nowhere (1832,
a year; 40.27, which is twice 20.137) and five only as the first digits of a longer figure, all rightly
rounded. "Found" is not "right for its sentence", so I went through them by hand. Those that are not right:

WRONG
- "2,165 observations" (fold, The table). On the scan of Auwers's p. 646, read at reading size: "von 2163
  Beobachtungen nicht weniger als 214". The machine text has 2165, and so have your readings. 2163 less 214
  is 1,949; the table has 1,953 lines: four more than his count allows, which the page should say.
- "thirteen other stars" (the chart's own label and its alt text). Auwers's thirteen are thirteen of the 23
  (your again106.out lists them by their codes); the fold says so rightly ("the ten others").
- "without the three in Cassiopeia 0.47". 20.5052 less 20.028 is 0.477: 0.48. (The assertion lets it pass by
  a tolerance of 0.008.)
- "It is plus ... for all fifteen others" (fold, The sign). Lambda Cassiopeiae is +0.067 in the sealed run
  and -0.048 by the after-look's laying of the counts (sign2.out); it is +0.990 with the one sum mended (my
  report 106). "Plus" is the run's figure only; say "near nought, plus once the sum of 16.6 is mended".

RIGHT, BUT OF A KIND THE SENTENCE DOES NOT NAME
- "a range of 0.07 ... 0.12", "some five ranges ... and three", and the chart's two bars: these are half the
  width that holds 68 in 100 of the draws, named only in the fold. The same draws' spreads, on the same lines
  of ranges.out, are 0.092 and 0.156. The shortfall of 0.358 is 4.8 and 2.9 by the half-widths, 3.9 and 2.3
  by the spreads (mine of report 106 for the years: 5.2 and 4.0).
- "without the four stars that cross at 18 hours it is 0.14 short": that is reckoning C in Busch's scale
  (20.362 from 20.505). The sentence stands in the paragraph of the reckoning at the passage, where it is
  0.156 (mine: E 20.339 +- 0.060 plain); Cassiopeia there 0.480.
- "20.35 and 20.13" (fold, Beside Auwers): C in Busch's scale, set beside his 20.460 and your 20.22, which
  are in today's unit. In today's unit 20.34 and 20.12; by the reckoning at the passage 20.30 and 20.13 (mine).
- "18.65 to 21.5" (the stars' own figures) and the fold's groups: Busch's scale; the groups say so, the main
  text does not. The difference is 0.01.
- "Busch's book of 1838: 20.21" on the chart: his own scale, Wanstead and Kew together, beside three rows in
  today's unit from Wanstead alone. Like with like it is 20.195 (his 20.205 for Wanstead, in today's unit).
- "each with a range of 0.2 to 0.3 by years drawn again" (the nodding by groups): the half-widths (0.197 to
  0.292). The spreads of the same draws are 0.228 to 1.018 (Perseus 1.018, Cassiopeia 0.449; looks2.out).
- "about four of its ranges" (the term by the degree): 3.85 by again106.out's width (0.0273), 3.4 by
  ranges.out's (0.0306), three and a half by mine of report 106.
- "the later ones 20.06": looks.out prints 20.053; mine on the mended table is 20.063. The assertion passes
  by a tolerance of 0.012.
- "the middle of April": the split whose figures the fold prints (+0.144, +0.089) puts it at the Sun's
  longitude +32, the 22nd of April; the 18th is my split of report 106.
- "Auwers's bar is the range he gives": he gives 0.175 as a probable error; the bar is 0.259 (section 4).

NOT FOUND, OR NOT HELD BY ME
- "his pp. 14 to 56" for Table V. By your record of the first study p. 56 is the leaf of corrections; the
  first copy's last page is numbered 54 and headed Wanstead; in the second copy the page after the last
  Wanstead page is headed "Reduction of the Observations at Kew". So the 1,953 lines seem to end before p.
  56. I could not settle it in the time, and no assertion holds it.
- "three faults in my plan" (report 100): its verdict names four things that would have sunk lines (the
  dates, the multiplier, a figure printed a second off, a misprint in his sums).
- The lists of 1895 and 1903, the instrument's length and reach, and the earlier page's "fifteen dates" and
  "half a second": not in the files named to me; not doubted, not held.

THE BUILDER'S ASSERTIONS THAT ASSERT LESS THAN THE SENTENCE
- "some five ranges ... and three": asserted on the widths only (4.5 to 5.2, 2.7 to 3.2); the spreads are on
  the same lines of the output.
- "0.14 short ... 0.47": asserted on C in Busch's scale for a sentence about the reckoning at the passage.
- "It is short every way I have cut it": no assertion; looks.out has a cut that is over (section 3).
- "for the stars he has all the year round it stands some six tenths of a day before noon": asserted for
  gamma and beta Draconis's one figure each (-0.75 to -0.55); nothing looks at column2.out.
- "Its figures and mine agree to the last place printed": no assertion; not so (section 3).
- "the three things it can rule out ... do not account for the shortfall", "So the size of this effect is
  well shown", "2,165 ... 214", "pp. 14 to 56", "differed in three cells": no assertion.
- "The turned signs had made his figure look a little better": asserted only as B under A; enough.

## 2. The quotations

quotes261.py: 20 passages between quotation marks; 18 stand word for word in my reports or your records.
- Mine: all as the reports have them and of the right subject, but "Claim 3 stands for the four typed
  stars, and it is Auwers's." ends with a full stop where report 101 has a colon and goes on. The fold says
  that my ranges for the reckoning as Busch tabulated it "are a little wider" than yours for the reckoning at
  the passage: that is not why my "3.3 to 4.8 ... 1.5 to 2.4" differ from "five and three". Mine are for C's
  shortfall of 0.311 and give both kinds of range; for E by my own ranges it is 4.0 to 5.2 by the years. The
  difference is the kind of range.
- Auwers, p. 612 (read again on the scan): "dass auch nicht ein einziges der darin abgeleiteten Resultate
  als aus den Beobachtungen hervorgegangen bezeichnet werden kann": as the page has it (the print writes the
  first word with a long s). The English beside it is fair. The sentence goes on: the constants "muessen als
  voellig unbegruendet angesehen werden".
- Auwers, p. 646 (read again): "mit verkehrtem Zeichen": right. What is taken with the sign turned is "die
  Groessen B.-R.", observed less reckoned; the fold says "the observations". The sentence names three causes,
  not two: "Zu einem geringen Theile" the "bloss genaeherte Form meiner Ausgleichung" and the difference of
  the material; "zum groessern Theil" Busch's neglect of warmth; for five stars "hauptsaechlich" the sign.
  The fold leaves out the first, which is Auwers's own limit on his figures.
- Chandler, p. 84: "the aberration-constant deduced from them is undeniably erroneous by a quarter of a
  second": right, and its subject (Bradley's sector observations) is right.
- Chandler, p. 84: "a tendency to system in the mean residuals, which hints at some slight instrumental
  change dependent on the zenith-distance": the words are right; THE SUBJECT IS NOT the page's. His sentence
  begins "In at least three of the periods of time into which the whole series is divided" and speaks of "the
  above table": the means, by five periods of years, of six stars' residuals, set out by declination. It is a
  hint of a change from period to period that goes with the zenith distance. It is not a yearly effect, and
  he does not say it is. "Set the far stars aside for that reason" is right.

## 3. Sentences that say more than the figures carry

"So the observations themselves fall about a third of a second short" (box); "Bradley's observations
therefore do fall short, by about a third of a second, of what the sky was doing". STAND WITH A CHANGE.
What the figures carry is the 23 stars taken together: 20.137, short by 0.358, four to five ranges by the
years and two and a third to three with the stars drawn too; two of 400 draws reach today's value. It is not
one amount over the sky, and not shown in every part of it (mine, check261.out, K2, K3; yours where marked):

| stars | lines | at the passage (E) | short of today's |
|---|---|---|---|
| all 23 | 1953 | 20.137 +- 0.043 | 0.358 |
| the 16 at 0 to 12 hours | 911 | 20.526 +- 0.093 | -0.031 |
| the 7 at 12 to 24 hours | 1042 | 19.929 +- 0.140 | 0.566 |
| without the four at 18 hours | 1303 | 20.339 +- 0.060 | 0.156 |
| without gamma and beta Draconis | 1422 | 20.229 +- 0.055 | 0.266 |
| Auwers's thirteen, 1727 to 1729 | 745 | 20.298 +- 0.070 | 0.198 |
| the ten others, 1727 to 1729 | 543 | 20.131 +- 0.067 | 0.365 |

(The ranges are the fits' own. By years drawn again yours for C are 0.315 and 0.289 for the two halves, 0.155
for Auwers's thirteen.) The two halves differ by 0.60; each by itself is weak, since within one half of the
sky a common yearly term is nearly the aberration itself. But the box says "the observations themselves", and
the reader of the box is not told that a third of the lines (the four stars at 18 hours, 650) carry most of
it, nor that the three at 3 to 6 hours stand at 20.35 +- 0.20 where Draco stands at 19.90 (report 107).

"It is short every way I have cut it." DOES NOT STAND. looks.out, "right ascension 0 to 12 hours": C 20.566
+- 0.093 (years 0.315), over the 20.505 of that scale; made again by mine, and 20.526 at the passage. It is
one of 17 cuts in looks.out and 5 groups left out in again106.out, the only one over, and its range is wide;
but the sentence is about every cut.

"The turned signs had made his figure look a little better than his own method deserved." STANDS: 20.148 to
20.078 from his lines; 20.137 to 20.079 from his printed equations (report 106); 20.21 to 20.09 in his final
equations with four stars' constants turned (report 101). One line is wanting: why "his sums made again"
(20.14) is not his book's 20.21. His final figure is from the stars' equations weighted, with Kew.

"the three things it can rule out". STANDS, better said as "has allowed for, each in one form". The form of
the third is not the whole (north and south differ). I tried what that does (mine, K4, K5): with the term by
the degree given its own two parts south of the zenith, E is 20.174 +- 0.045, short by 0.322; with the common
term split too, 20.158, short by 0.338. So the sentence holds with the term's phase set free.

"So the size of this effect is well shown." STANDS WITH A CHANGE: 0.105 a degree for all, 0.11 from the
north and 0.17 from the south (yours; 0.13 and 0.21 by my split), three and a half to four ranges by the
years. That it is there is well shown; its size to a factor of two.

"a single cause acting on the arc would not do that." Says more. What the two sides show is that one term in
proportion to the distance north, of one phase, does not fit both (the sine parts differ by 0.195 where the
years' ranges are 0.028 and 0.029). A single cause that acts otherwise than in proportion is not shut out.

Busch's column: "some six tenths of a day before noon ... about a day before the star crossed". DOES NOT
STAND as worded. It is not one instant. Your column2.out has it for gamma Draconis as -0.14 less 0.86 times
the fraction of the year; mine (T1): -0.08 at the start of January and -1.04 at the end of December for gamma
Draconis, +0.02 and -1.04 for beta, -0.00 and -1.05 for eta Ursae Majoris; what is left of gamma's column
falls from 0.071 to 0.037 when the instant is let run. By thirds of the year gamma stands at -0.16, -0.63
and -0.84. So: at noon in January, a day before noon by December, six tenths on the year's mean; before the
star's passage, from under half a day to a day and a half. A column that loses a day in a year is a clue to
how he reckoned it, which "stands six tenths early" hides. Other stars by your column.out: -0.49 (Capella)
to -1.11 (epsilon Ursae Majoris), iota Herculis +0.07. "The dates in the registers run from noon to noon":
what is shown is the dates of his table and of Bradley's printed reduction; the registers were not opened.

"It is his" and "no more than his". "It is his" STANDS. "No more than his" is said in the same breath as an
eighth star he does not name: say "his, but for the eighth".

Beta Ursae Majoris. "Less than a tenth of a second" is right (0.078, report 106). "His sentence is about
stars where it made the difference" is right with "chiefly". Add that beta Ursae Majoris is one of his
thirteen compared stars (his +0.435 against Busch's -0.229), and that his silence says neither that he saw
its sign nor that he did not. "For the eight stars those totals equal the totals of his own lines taken the
wrong way round": "go with", not "equal": delta Persei's (bn) is 86 off and its figure is +0.414.

The nodding. "It is reversed" STANDS for the four (+1.98, 0.20), and I said as much in report 105. It rests
on Capella and alpha Persei: tau Persei and the 35th by themselves are +0.17 +- 1.04 and +2.14 +- 1.35; the
four without Capella +1.65 (0.26); on the same days without Capella +0.82 with a half-width of 0.58. "A
fifth of the true amount ... to twice it": the figures are right; the fifth (Cassiopeia, +0.22) is within
its own range of nought, so "in sign" is not shown there, and the sentence should say so.

Two more that I met: "which he had no means to see" (of the two yearly terms): the figures say only that he
did not allow for them. "Expected the true value to come out" and "up to the true value": the band was 20.25
to 20.70, at an even chance.

## 4. The two pictures

The chart of the constant. Five dots at 20.21, 20.14, 20.07, 20.14 and 20.46; today's line at 20.50; the
fourth row has a thick bar from about 20.06 to 20.21 and a thin one from 20.01 to 20.26; Auwers's bar runs
from 20.20 to 20.72 and crosses the line. All as the alt text says, and "the first four dots all lie left of
the line" is right (so does the fifth, by 0.04). Three things:
- The label "thirteen other stars" (section 1).
- Auwers's bar. Its length is right arithmetic: 0.175 over 0.6745 is 0.259. But the caption calls it "the
  range he gives": he gives 0.175, a probable error; say that it is made a mean error. It is drawn THICK,
  which on the fourth row means "years drawn again"; its kind (how the stars differ) is the THIN bar's. And
  a mean error is a root mean square, while your bars are half-widths of 68 in 100, which for these draws are
  narrower than their spreads: by the spreads your bars would run 20.05 to 20.23 and 19.98 to 20.29. His
  other figure (0.063 by his weights, 0.093 as a mean error) would give a bar from 20.37 to 20.55, which
  crosses the line too. So: fairly drawn in length, not in style, and described a little short.
- The first row is his scale with Kew in it (section 1).

The chart of the stars. 23 dots (I counted them); the axes and the blue line as the alt text says; Capella
at -1.3 and -1.4, 18 Camelopardi at +0.9 and +1.0, delta Persei at -0.9 and -1.5, beta Cassiopeiae and 9
Aurigae well above the line: right. "Most dots lie along the line" is fair. The picture labels iota
Herculis (foretold +0.64, found +0.13), which the alt text does not name. Of the "20 of the 23", three stars
at the zenith have a foretold figure of 0.02 or less and could hardly fail or pass (gamma Draconis, the 35th
of the Camelopard, eta Ursae Majoris): among the other 20 it is 17 (small261.out).

## 5. What the page does not say, and fairness

One line each:
1. Which figures are looks made after the runs, knowing them: the 20.14 at the passage, its ranges, the
   groups left out, the test on stars left out, north and south apart, the hour's term, the column's instant,
   the nodding by groups. The sealed reckoning gave 20.186 in Busch's scale (20.18 in today's unit).
2. That the forecast of 20.25 to 20.70 was given an even chance (the fold says it; the story and the box
   say "I had written down beforehand that this would" and "expected").
3. Where the shortfall sits (the table of section 3), and that gamma and beta Draconis are 531 of the 1,953
   lines.
4. Auwers's own conclusion (p. 646, read on the scan): the thirteen stars agree "im Mittel genau mit
   Struve's Aberration", and the whole of 1727 to 1729, "nahe drei Viertel aller" Wanstead observations,
   "viel besser" with Struve's constant than Busch had them with his. With warmth allowed for, he found no
   shortfall. The page's own reckoning on his thirteen stars and years is 0.16 to 0.20 short with a range of
   0.16 by the years: there the two do not disagree. The main text tells none of this.
5. Why Busch's printed 20.21 is not "his sums made again" (weights, and Kew).
6. That 2163 less 214 is not 1,953.
7. That Busch's column runs through the year.

Unfair, or nearly:
- To Auwers: point 4; "thirteen other stars"; a bar drawn 1.48 times his printed figure and called "the
  range he gives"; his own limits left out ("bloss genaeherte Form", "kein grosses Gewicht": the second is
  in the fold as "least suited", the first nowhere).
- To Chandler: the subject of his sentence (section 2). The rest is fair, and "prints no constant of his
  own" is right for the pages I read (77, 78 in part, 83 to 85).
- To Busch: "is early" judges his column by today's reckoning before it is known how he reckoned; "differs
  from today's as if reckoned for an earlier instant" is what is shown. "A fair number of slips": 167 of 495
  cells do not equal the sums of his lines to a tenth, and part of that is lines he left out; fair if the
  fold's counts stay beside it.
- "Quoted for half a century as proof": Chandler's and Peters's words bear "taken as showing"; Auwers in
  1869 says the figure had seemed a rival to Pulkovo's, propped by the agreement of Kew and Wanstead.

## 6. Two things of mine that the page repeats

- Report 107, "that column stands six tenths of a day before noon of the table's date, a whole day before
  the star's passage": too round. I fitted one instant and did not look within the year; your column2.out
  had the run. The figures of that report that use the column itself (the parts of Chandler's term) do not
  depend on it.
- Report 106, "he reckoned for noon or thereabouts": I agreed with you then. "What I got wrong" takes it all
  on itself; the checker was wrong with you.

## 7. The draft changed while I read: the second draft held to the same findings

Sections 1 to 6 are about the draft as built when I started (14:37), which I read whole. At my closing
check three of your nine files had changed (the draft, its source, the builder; 14:53 to 14:57). I then read
the second built draft whole (fingerprinted by me at 15:01: second261.sha) and held every finding to it;
find261.out and quotes261.out are now of the second draft (161 different figures; 22 quoted passages, the
same two not word for word). After 15:01 the source, the builder and both pictures changed again. Of that
third state I have looked only at the first picture as made again at 15:01, and at groupsE.out (15:00),
which makes all ten of my figures of section 3's table again to the third decimal and adds their ranges by
the years (without the four at 18 hours the shortfall of 0.156 is 1.0 to 1.5 of them). I see that this
report was being used before it was finished; what follows is so that nothing is mended twice or missed.

> On the second draft (built 14:57): five of my ten required points are met or nearly (the ranges told as
> "four to five" and "two to three"; the forecast at an even chance with the sealed 20.18 before the 20.14;
> the alt text's "thirteen of the stars"; the two figures of the groups now named as "that same reckoning";
> Auwers's 20.46 now in the story), and the picture made again at 15:01 mends its label and Auwers's bar.
> Still open: the count 2163 (the draft now says "1,951 rows ... the other two": it is 1,949 and four);
> "It is short every way I have cut it"; the box, which still does not say where the shortfall sits;
> Chandler's sentence and "The effect is theirs"; the fold on Busch's column, which still has one instant and
> calls it the checker's measure; and what Auwers concluded. Three new sentences say more than their
> sources: "was said in 1838" (in 1838 Busch's 20.21 stood beside the 20.255 he reduced with; it became
> short when Pulkovo's figure came), "The rest are slips of addition and of copying", and "one over-strict
> condition of mine" (both against report 101). "On the fixed forecasts its figures and mine agree to the
> third decimal" is true of the two Busch sheets and not of the two Wanstead ones.

Finding by finding (the numbers are those of the list below):

MET in the second draft
- 5: "four to five times the first, and two to three times the second"; the fold names the kind, gives the
  spreads (0.09 and 0.16) and my ranges for C rightly. One sentence is left over in "What the checker
  found": "Its ranges ... are a little wider than mine" (section 2).
- 6: "at an even chance" in the box and the story; "It came out at 20.18. Afterwards I also reckoned ...
  20.14". The folds still do not mark the groups left out, the test on stars left out, north and south
  apart, the hour's term and the nodding by groups as looks made afterwards.
- 13 (weights and Kew), 16 ("something here ... of about that size"; "should give one date"), and the
  kind of 4's two figures ("where with all 23 that same reckoning gives 0.32").
- 2 and 11 in the picture as made again at 15:01 (the label, a thin bar, "weighted, with Kew"); the second
  draft's alt text is right.
- 10 in part: Auwers's 20.46, "with a wide uncertainty", and "least suited" are in the story.

STILL OPEN in the second draft
- 1: "2,165 ... that would be 1,951 rows, and I have not looked for the other two": 2163, 1,949, four.
- 3: "It is short every way I have cut it" stands unchanged.
- 4: the box says "The observations do, as far as his table can say" and nothing of where it sits. (The
  builder of 15:02 asserts a sentence with 20.53 and 19.93, which would meet it.)
- 7: Chandler's sentence and "The effect is theirs": unchanged.
- 8: the fold "Busch's column of aberration" still has "stands some six tenths of a day before noon of the
  date (the checker's measure; mine, a little coarser, agrees)". The checker's measure is now the run of
  section 3; the story's "runs as much as a day early" is right.
- 9: now "On the fixed forecasts its figures and mine agree to the third decimal, and on the looks made
  afterwards to a hundredth or two". The first is true of the two Busch sheets. On the two Wanstead sheets
  it is within 0.010 (report 99) and within 0.015 but for one sealed line, the same days, +1.250 for +1.208
  (report 105).
- 10: what Auwers concluded (section 5, point 4).
- Of the small things: 0.47 for 0.48; lambda Cassiopeiae's "plus"; "pp. 14 to 56"; 20.35 and 20.13 in
  Busch's scale; "about four times"; the quotation of report 101; "three faults".

NEW in the second draft
- "That Bradley's observations come out short was said in 1838 and again in 1891, each time on Busch's
  figures." Not in 1838. Busch reduced with a constant of 20.255 and found 20.21; nothing was short until
  Pulkovo's figure of the 1840s. Auwers's p. 612 (read on the scan) says Busch's figure had seemed to find
  a prop, against Pulkovo's, in the agreement of the two instruments. It was said on Busch's figures by
  Peters (as Chandler tells him) and by Chandler in 1891, and denied by Auwers in 1869.
- "The rest are slips of addition and of copying, most of them small" (fold, His sums). More than is shown.
  Of the first study's 56 cells not equal to a tenth, 37 are near and 19 are not (up to 300 in a sum of
  squares); ten differ by a round amount, the mark of a slipped digit; (ab) is out in 11 of 14 star-periods
  and no single fault I tried explains it (report 101, finding 5). In the second study ten stars' counts by
  period are not the table's, so some cells differ by rows and not by addition.
- "(most of the failures through one over-strict condition of mine)" (fold, The forecasts). Report 101 said
  of the same thought: true, "but it should not be heard as 'but for (ab) they would hold'". The condition
  was that all five coefficient sums come out; his slips defeat it (seven lines fell by it; for iota
  Herculis four of the five sums fail). It was not over-strict: it met what is there.
- "the answer could be anything within half a second either way": that is the fit's own range (0.53). By
  years drawn again it is 1.6 (yours) or 0.9 to 1.1 (mine, report 106), and the answer itself came out at
  23. Name the kind, or say "anything within a second or more".
- "the four stars near gamma Draconis": gamma Draconis is one of the four.
- "the uncertainty he gives" (caption) and "turned into the same kind of range as mine" (fold): he gives a
  probable error; a mean error is a root mean square, and yours are half-widths. "His probable error made a
  mean error" says it.
- The nodding, now a fold: "give or take 0.2 to 0.3" are half-widths (Perseus's spread is 1.0); Cassiopeia's
  0.22 is within its own range of nought, so "in sign" is not shown there. "1.00 ... give or take 0.20",
  "1.98 ... give or take 0.20", the zero's fall of a second and a quarter (1.26 +- 0.20 in your reading of
  the first Wanstead study) and "about -1" for a common error stand as your outputs and readings have them.
- Not held by me: "about 20.2" for the table of 1728, and Newton's foretelling (the earlier page). "A small
  coin at four kilometres" is right arithmetic (19.4 millimetres).

## Findings

Numbers 1 to 19 are on the first draft; section 7 says which of them the second draft has met. Numbers 20
to 25 are on the second draft.

1. REQUIRED. "2,165": the scan has 2163. Mend the page and the readings, and say that 2163 less 214 is
   1,949 against the table's 1,953.
2. REQUIRED. "thirteen other stars", in plots.py's label and in the alt text: thirteen of the 23, in 1727
   to 1729, by his own reduction.
3. REQUIRED. Strike "It is short every way I have cut it", or give the cut that is not: the sixteen stars
   at 0 to 12 hours 20.57 (Busch's scale; years 0.3), the seven at 12 to 24 hours 19.97.
4. REQUIRED. The box and the section "What the table cannot tell": say "the 23 stars taken together", and
   put into the box that the amount hangs on the stars at 18 hours. Give the main text's two figures in the
   page's own reckoning: 0.16 without the four at 18 hours, 0.48 without Cassiopeia.
5. REQUIRED. Name the kind of range in the story and the caption, or tell both: "four to five" and "two and
   a third to three". Mend the fold's sentence on why my multiples differ (the shortfall 0.31 against 0.36,
   and the kind of range).
6. REQUIRED. The forecast: "an even chance"; its outcome by the sealed reckoning (20.19 in Busch's scale)
   before the 20.14; and mark in the story which figures are looks made after the runs.
7. REQUIRED. Chandler's "tendency to system": say that it is in six stars' means by periods of years, and
   change "The effect is theirs" (Auwers's warmth is of the kind; Chandler saw a hint of another time-scale).
8. REQUIRED. Busch's column: not "stands some six tenths of a day before noon" but "runs from noon in
   January to a day early in December (six tenths on the mean)"; the same in "What I got wrong".
9. REQUIRED. "Its figures and mine agree to the last place printed": not so. Capella's group is +2.10 by
   yours and +2.08 by mine, both on the page; the same days are +1.21 by yours and +1.25 by mine (report
   105). True: to the third decimal on the sealed lines of both Busch studies; within 0.015 on the nine
   other stars but for that one.
10. REQUIRED. Tell Auwers's own conclusion in the main text (section 5, point 4), in a sentence.
11. SUGGESTED. The chart: say that Auwers's bar is his probable error made a mean error; draw it thin; put
    Busch's first row in today's unit or say it is his own scale with Kew.
12. SUGGESTED. Units and kinds in the folds: 20.35 and 20.13 (Busch's scale; 20.34 and 20.12), the nodding's
    ranges (half-widths; Perseus's spread is 1.0), "about four of its ranges" (three and a half to four).
13. SUGGESTED. One line on why 20.21 is not 20.14 (his weights, and Kew).
14. SUGGESTED. Auwers in the fold: three causes with "zum groessern Theil"; "observed less reckoned" for
    "the observations"; "laid such differences to warmth" has for its subject the differences between his
    figures and Busch's, star by star.
15. SUGGESTED. Beta Ursae Majoris: one of his thirteen; his silence says nothing either way; "his, but for
    the eighth"; "go with" for "equal".
16. SUGGESTED. "Well shown": give the size's run (0.10 all, 0.11 north, 0.17 south). "A single cause":
    "one term of one phase does not fit both sides".
17. SUGGESTED. The nodding: Cassiopeia's fifth cannot be told from nought; the reversal rests on Capella
    and alpha Persei.
18. SUGGESTED. Small things: 0.47 for 0.48; "pp. 14 to 56"; lambda Cassiopeiae's "plus"; "the later ones
    20.06"; "the middle of April"; "three faults"; the quotation of report 101 cut at a colon; "20 of the 23"
    with three stars that could hardly fail; "no means to see"; "up to the true value"; "as proof"; "the
    dates in the registers"; that the checker agreed about noon.
19. SUGGESTED. Builder: assert the spreads beside the widths; the group figures in the reckoning told; the
    cut by right ascension for any sentence about every cut; column2.out's run; the digit 2163 from the
    record of the scan and not from a reading.
20. REQUIRED (second draft). "Was said in 1838 and again in 1891": not in 1838; and say that Auwers denied
    it in 1869.
21. REQUIRED (second draft). "The rest are slips of addition and of copying, most of them small": say what
    is shown (ten round amounts; (ab) not explained; counts by period that are not the table's).
22. REQUIRED (second draft). Strike "over-strict": seven of the nine failed lines fell by the condition
    that all five sums come out, which his slips defeat.
23. SUGGESTED (second draft). "Within half a second either way": name the kind of range (the fit's own).
24. SUGGESTED (second draft). "The four stars near gamma Draconis"; "the uncertainty he gives"; "the same
    kind of range as mine".
25. SUGGESTED (second draft). The nodding fold: the kind of "give or take"; Cassiopeia's 0.22 cannot be
    told from nought.

## What I did not check

- The first Wanstead study's figures (8 of 10; 19.98 and 19.75) beyond their standing in your reading and
  my report 99; the first Busch study's 70 of 126 beyond my report 101.
- The lists of 1895 and 1903, Newcomb, Peters; the earlier page; the instrument's description.
- Busch's own text, for the weights and for how he reckoned the aberration; the page range of Table V.
- Chandler's pp. 79 to 82. Auwers beyond pp. 612 and 646 in this job (p. 645 in report 103).
- The third state of the page: the source and builder as changed after 15:01, beyond the first picture
  and groupsE.out. Any sentence written after 14:57 is unread by me.
- The page as a page: links, layout, the phone, the files it promises under files/twenty/.
- Whether the years' ranges of my cuts by the reckoning at the passage are like yours for C: I drew none.
- The digit 2163 I read in one copy at 450 dots to the inch; it is plain there, but it is one copy.

## Commands and files

Each program is run as: nice -n 15 PYTHON -I -B ~/night/check/s261/NAME.py (one at a time).

- text261.py DRAFT OUT: the draft turned into plain text (work/twenty.txt the first draft, work/twenty-now.txt
  the second; kept in work/ only).
- find261.py -> out/find261.out: every figure of the page looked up in seven groups of files (as kept: of
  the second draft; the first gave 153 figures, two found nowhere, five as first digits).
- quotes261.py -> out/quotes261.out: every quoted passage looked up word for word (as kept: of the second
  draft; the first gave 20 passages, the same two not word for word).
- check261.py -> out/check261.out (needs numpy): K1 to K5 the constant by parts of the sky and with the
  terms split; R1 to R4 the multiples, the units, Auwers's bar, the days; T1 the column through the year.
- small261.py -> out/small261.out: small counts and differences taken from your outputs by program.
- lookup261.py -> out/lookup261.out: every figure of this report looked up.
- start261.sha, start261.time: your nine files' fingerprints at my start; second261.sha, second261.time:
  the page's seven files as they stood when I read the second draft.

## Closing checks

- Your nine files fingerprinted at my start: at the close three are as they were (held-to-scan-3.md,
  plots.json, the second picture); six changed during my read (the draft, its source, the builder, plots.py,
  the first picture, and held-to-scan.md of the rest). Of the seven fingerprinted at 15:01, four have changed
  again (the draft, its source, the builder, the first picture). So this report is on two drafts that are
  both older than the page as it now stands.
- Other files of yours that appeared or changed since my start: two build scripts and a build log of the
  page; plots.log; page_bradley.py; the readings of both Busch studies; groupsE.py with its output; three
  pictures of Auwers's p. 646 under look/. Of these I read groupsE.out only.
- Lookup: 302 figures in the report above "Commands"; one not found as it stands (450, the dots to the
  inch of a picture).
- Lines over 118 characters: 0. Characters outside ASCII: 0 in the report, programs and outputs. The sweep
  for harness paths, web addresses and identifiers: 0. The two words I avoid: 0 in the report, programs and
  outputs (the draft's own text, which has one of them, stays in work/).
- The names pass: clean on rep/ and on my programs and outputs. On the whole folder it counts 11, all in the
  three copies of your draft's text in work/ (3, 4 and 4), each at the one line of the draft that holds the
  two words I avoid; those copies are your text, they are the record of what I read, and they are not in
  rep/.
- rep/ holds 16 files: six programs, five outputs, the four start files and this report; no picture and no
  copy of the draft. work/ holds the three texts of the draft, the pictures of the scans' pages and their
  crops.
- Nothing of mine is running.

Counts: REQUIRED 13, SUGGESTED 12. Finished 15:08 UTC, 16 December 2026.

FINISH 25 (REQUIRED 13, SUGGESTED 12)
