# check-self-115: the jump of 20 March 1728 in Bradley's sector: the sealed sheet scored, the draft reading attacked

START 19:45 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Whose figures: every figure below is from a program of mine under ~/night/check/s268/, run on my own readers of
Busch's rows (b259 of report 106, my stars of report 95) and on my own typing of Chandler's table of 1901, made
before yours was opened. "Yours made again" is said where a figure of yours comes out again; the rest are mine.
None of your programs was run. I read src/step.py and the data lines of after/his1901.py as text.

## Verdict (to quote)

> The score is as you have it: G, L2, L5, L6 failed; L1, L3, L4, L7 held; every figure of the sealed run comes
> again from my own rows. Two of the four that held hang on a hair (L4 by 0.027 on a figure whose own range is
> 0.31; L7 by 0.029, and below the mark with any one of three stars left out), and L3 hangs with L1. Statement
> 1 stands. Statement 2 stands in its chief part and not in two others. It stands that the winter is displaced
> by 0.8 to 1.0 and that his 0.90 over-corrects the autumn: by his own model the autumn of 1727 should stand
> 0.66 above the autumn after, and it stands 0.02 above (range 0.21 by the stars, 0.14 by the nights). It does
> not stand that the autumn "did not" move: a fourteen-month term of his size and phase takes 0.24 off that
> very difference, your own three levels give +0.29 +- 0.10, his means +0.36 +- 0.12; what is shown is a
> displacement of the autumn between nought and 0.4. And it does not stand that the change fell between 15
> and 29 December old style: against the same days a year later the nights of 5, 6 and 12 December already
> stand +0.8, +0.5 and +1.1 high, the 13th and 14th do not, the 21st and after do; the fits cannot tell a
> beginning before 5 December from one after the 15th. His own means are as you say (my typing is yours in
> all 62 groups; the jump free +0.55 +- 0.10; two levels +0.36 and +0.80; his printed leftovers of the autumn
> -0.31). But the draft is unfair to him in one thing that matters: he made a second solution with the ten
> groups left out, and drew his fourteen-month term "near the maximum" from both; so it does not rest on the
> single correction. What it rests on there is the yearly term, which he holds at 0.15 or less; with the
> yearly term free the ten groups left out give 0.14 +- 0.07. Statement 4 is right in substance (0.35 to 0.42
> for the six stars, 0.39 with the stretch's rows simply left out). Your quotations of the register are word
> for word on the scan, and no note is lost between 15 and 21 December; but the note of 12 December is cut
> before its end, two things on p. 233 are left out, and the page before (223), which I had no leave to read,
> ends a note on a "gradual alteration" that stands by the first days of December.

## What I kept to

No network. Written only under ~/night/check/ (this report and s268). Nothing of yours edited or run. One thread
(the three variables set before numpy in every program), nice 15, Python -I -B. Scans read as pictures only;
pictures and my typed table stay in s268/work, none in s268/rep. Your named files fingerprinted at my start (24
files; the seal's eight verify) and again at the close.
The register: you gave leave for printed pp. 224 to 226 and 233, and those four I read on the scan (PDF pages
354, 355, 356, 363). Two things went beyond that leave, by my fault; they are told under "My slips".
My interest: the attack found more against the draft's dating than against anything else; a checker likes to
find; weigh it with the figures.

## 1. The score (step268.out; all yours made again)

My rows: 1953; the two with the day printed "17, 18" (S13, S14) are left out as you leave them (1951), and
scored a second time with them in as the 17th. Nothing changes but the last figures of L7.

- G (0.50): 7 of 13 stars within 0.40 of his figure in C (asked 9); my weighted mean +0.697 against his +0.840
  for the same stars, apart 0.144 (asked 0.25). FAILED. Yours: failed.
- L1 (0.75): the thirteen in M +0.752 (range by the stars' scatter 0.193). HELD.
- L2 (0.55): the stars' scatter C 0.637, M 0.670. FAILED.
- L3 (0.65): 38 other dates, none as large; the largest +0.683 (16 Sept 1728 new style). HELD.
- L4 (0.60): the last four days before +0.054 (11 rows), the first four after -0.473 (17 rows): +0.527. HELD.
- L5 (0.50): the six in his reduction, yearly term 0.384 without the jump, 0.361 with it (jump +0.427 +- 0.082).
  FAILED.
- L6 (0.40): the six, aberration 20.153 without, 20.175 with: nearer today's by 0.022. FAILED.
- L7 (0.70): all 23, jump +0.529 +- 0.063 (+0.534 with the two rows in). HELD.

Your tally's eight rows are right. On the hanging together:
- L1, L4, L7 one sign, L5, L6 one event: so, as marked.
- L3 hangs with L1 too: its yardstick is L1's own figure. Not marked.
- L4 held by 0.027 (marked). Its figure is a difference of 11 and 17 rows whose own range is 0.31 (misc268.out);
  by the number of days taken each side it runs +0.30, +0.43, +0.34, +0.53, +0.62, +0.66 for one to six days.
  "It is sudden" is not tried by a line like that.
- L7 held by 0.029, with a plain range of 0.063; with S08 left out it is +0.478, and it is below 0.50 with any
  one of three stars left out (one of the 23 with the two rows in). Not marked as a hair.
- What sank L5 and L6 is not the thing the sheet priced (the jump not in Busch's rows): the jump is there, and it
  is not a lasting one. An unforeseen thing again.

## 2. Statement 2

### (a) The same months a year apart (g268.out, 1; the nine pairs are yours made again to the last place)

Sep-Nov 1727 less 1728 +0.020 (0.213; 20 stars, 9 positive); Dec 1727 less Dec 1728 +0.542 (0.193; 17, 14);
Jan-Mar 1728 less 1729 +0.982 (0.115; 19, 19); the six other pairs from -0.425 to +0.158, their root mean
square 0.220.

What other causes make of the two chief differences (mine; seconds; first year less second, polar distance):

    cause                                                        Sep-Nov        Jan-Mar
    Busch's precession and proper motion (today's put in)         +0.026         +0.032
    Busch's two nodding columns (today's ten terms put in)        +0.002         -0.034
    a yearly term of 0.35, at its worst phase                     0.023          0.052
    an aberration 0.35 short of today's                           +0.049         -0.028
    Chandler's fourteen-month term of 1901 (0.300, his phase)     -0.236         +0.143
    any fourteen-month term of 0.2 to 0.3, at its worst phase     0.18 to 0.26   0.14 to 0.22

So nothing in Busch's columns and nothing yearly touches these differences by more than 0.05. The fourteen-month
term does: it is the one cause that a year apart does not cancel (a year is 307 degrees of its period). With
Chandler's own term the displacement read from the two pairs is +0.26 for the autumn and +0.84 for the winter;
by his own model (0.90 before the break, and that term) the pairs should read +0.66 and +1.04, and they read
+0.02 and +0.98. That is the plainest form of your point: his 0.90 over-corrects the autumn by 0.55 to 0.65
(0.644 by this comparison; 0.608 and 0.545 by the levels fitted in my rows and in his means; misc268.out).
(Star by star Busch's precession column is not today's for four stars: S13 -0.41, S14 +0.48, S10 +0.28, S01
+0.16 a year by a straight line through his column, probe268.out; they cancel in the means above.)

### (b) "ALL 19 positive"

The stars do hang together through the nights, and the count says no more than the mean. With the nights
drawn again (the rows of a night kept together) the winter difference has a half-width of 0.115, the same as by
the stars' scatter; the autumn's is 0.141 (0.213 by the stars). In 1000 draws all the stars are positive in
348; the stars' scatter about the mean is 0.49, so with a mean of 0.98 a star below nought would be two
scatters off. Nineteen of nineteen is what +0.98 +- 0.12 looks like, not a second proof.

### (c) The cut of the months moved (g268.out, 2; onset268.out)

The winter does not depend on the cut: 27 Dec to 31 Mar +1.015; 1 Dec to 29 Feb +0.888; 1 Jan to 29 Feb
+1.024; 1 Feb to 31 Mar +0.868 (ranges 0.11 to 0.17). The autumn does. Month by month (new style):

    1727-09 +0.10   1727-10 +0.07   1727-11 +0.19   1727-12 +0.54   1728-01 +1.36   1728-02 +0.80   1728-03 +1.01
    1728-04 -0.23   1728-05 +0.78 (4 nights a year later)   1728-06 -0.11   1728-07 +0.03   1728-08 +0.13

with ranges of 0.13 to 0.33 each. December new style is 20 November to 20 December old style: all of it lies
BEFORE the days in which the draft puts the change, and it reads +0.54 +- 0.19. Its first 26 days alone (to
15 December old style): +0.458 (0.202 by the stars, 0.204 by the nights; 8 nights against 13). With those 26
days taken into the autumn (1 Sep to 26 Dec) the autumn reads +0.175 in place of +0.020.

Night by night, each row less the same star within 20 days of the same date a year later (old-style dates;
rows in brackets): 14 Nov +0.10 (13); 17 Nov -0.09 (6); 22 Nov +0.17 (4); 5 Dec +0.81 (7); 6 Dec +0.52 (4);
12 Dec +1.09 (8); 13 Dec +0.14 (11); 14 Dec +0.29 (9); 21 Dec +1.45 (5); 29 Dec +1.19 (12); 3 Jan +1.42 (5);
16 Jan +1.60 (7); 24 and 25 Jan +0.12, +0.15 (5, 5); 16 Feb +1.62 (6); 18 Feb +0.15 (4). By stretches: 21
October to 22 November old style -0.089 +- 0.149; 5 to 11 December +0.844 +- 0.209 (12 rows, 3 nights); 12
December +1.092 (8 rows); 13 December +0.143 (11); 14 and 15 December +0.275 (10); 21 to 29 December +1.229.

So by the measure that cancels the season, the nights of 5, 6 and 12 December stand high already; the two
nights about the wire's break stand low; the nights from the 21st stand high; and single nights inside the
stretch stand as low as +0.1 (24, 25 Jan, 18 Feb). Your nights list (looks3, G4) takes each star's mean over
a window of three months off, which leaves the season in; it cannot date the change. And the fits cannot
either (scan268.out, D): with a level before let in, a stretch beginning before 5 December old style falls
89.0 units, one beginning after the 15th 90.1, one on the 13th 80.8. The stretch alone: 82.3 for a beginning
before 5 December (yours: "5 to 15 Dec new style" the best), 78.7 for one after the 15th.

What can be said: the stretch began at some time between 22 November and 21 December 1727 old style; there
are no rows between 22 November and 5 December. "Between 15 and 29 December" is not shown, and "the first two
nights with the new wire do not show it" is true of two nights out of a stretch whose nights vary by more.

### What stands of statement 2

- "From ... to 20 March 1728 the stars stood 0.8 to 1.0 second farther from the pole": stands (0.87 to 1.02 by
  the cut; 0.84 with his fourteen-month term allowed; +0.79 and +0.82 in the fits, yours made again).
- "the autumn of 1727 did not": not shown. +0.02 +- 0.21 raw; +0.26 with his fourteen-month term; up to 0.26
  either way with any such term; +0.18 with December's first 26 days; +0.292 +- 0.081 in your three levels
  (by the nights +0.18 to +0.38, and in 0 of 300 draws nought or less); +0.36 +- 0.12 in his own means. Say:
  less than the winter by about a half second; itself between nought and 0.4.
- "His single correction of 0.90 ... fits his own means worse than two levels; his own printed leftovers show
  it": stands (section 3).

## 3. His own means (his268.out)

MY TYPING. From my own cuts of the page's one-bit text layer (PDF page 296), all 62 groups, saved at 19:51 before
your typing was read. The figure 4 is worn in this scan and looks like 1; in 31 rows a 4 or 1 was settled by his
two rules, in 5 a weight by the counts of 1891, and 2 Kew dates (1865, 2053) I cannot settle by eye. Against
yours: differing rows none. His rules hold in 62 of 62 rows. His 47 Wanstead groups are the 47 means of 1891
as I typed them in job 107 (mean or date differs in 0; 516 observations).

HIS SOLUTION, and the jump in other forms (all yours made again):
- the jump held at 0.90: fourteen-month 0.322 +- 0.065, yearly 0.357 +- 0.070, sum of squares 14.286 (his own
  printed O-C give 14.278);
- the jump free: +0.547 +- 0.098 (11.575);
- two levels: +0.355 +- 0.120 and +0.800 +- 0.136 (10.328); fourteen-month 0.170 +- 0.066, yearly 0.436;
- three levels: +0.328, +0.592 +- 0.323, +0.813 (10.207);
- his printed O-C of the ten groups: -0.32 -0.41 -0.32 -0.18 -0.17 -0.09 -0.08 -0.30 +0.16 +0.39; the five
  autumn groups -0.312 in the mean (weight 23), the December group -0.09 (weight 2), the FOUR groups of January
  to March -0.002 (weights 6, 3, 6, 1). The draft says "the three winter ones".
Mine besides: the winter over and above one level for all ten is +0.444 +- 0.174; by his own scatter (0.505 for
a group of weight 1) a mean of weight 23 has a range of 0.105, so -0.312 is three ranges.

"HIS OWN PRINTED LEFTOVERS SHOW IT": fair, with its measure. The leftovers are after a fit that was free to
bend toward those groups, so they understate. In 2000 made-up tables with ONE jump of 0.90 and his scatter, a
winter level as much above the autumn's as 0.444 comes in 25; and the place of the split was chosen after the
look. About 1 in 80 before that allowance: a good reason, not a proof.

THE FALL OF THE FOURTEEN-MONTH TERM (0.322 to 0.170). It is not a second finding beside the two levels; it is
the same one. In tables made with one jump the fall is +0.00 with a spread of 0.04 (as large as 0.152 in 1 of
2000); in tables made with the two levels as fitted it is +0.145 with a spread of 0.034. So you may say: IF
the winter stood 0.44 above the autumn, his means give 0.17 +- 0.07. You may not say that his term was 0.17.

WHAT HE DID, WHICH THE DRAFT DOES NOT TELL. On p. 72 he writes that he has "made two solutions, one including
and one excluding these observations"; on p. 74 he gives, after his equations (A), a second pair (B) for "A
similar solution, excluding the dates 2352090-2270 which were affected by the change in collimation", and a
table of six suppositions about the yearly term with the fourteen-month term's size under A and under B; on
p. 75 he draws from both that its radius, "whatever the uncertainty as to the constants of the annual term at
this epoch may be", "was in 1728 near the maximum" (0.23 to 0.35). I made his table again from my typing: with
the yearly term held as in each of his six suppositions my fit gives, under A and B, 0.270 and 0.222 (his 0.27,
0.23); 0.282, 0.293 (0.29, 0.31); 0.317, 0.284 (0.35, 0.30); 0.320, 0.301 (0.33, 0.32); 0.336, 0.307 (0.34,
0.32); 0.251, 0.238 (0.25, 0.25). So I have his second solution rightly. In all six the yearly term is 0.15
or less (his ground: the values of 1828 to 1892). Let it go free with the ten groups left out and it comes
to 0.453 +- 0.063, and the fourteen-month term to 0.144 +- 0.069; held at his own direct value (0.303) the
second solution gives 0.205. So statement 5 is wrong as worded: his 0.30 does NOT rest on the single
correction, for he gets 0.23 to 0.32 without those groups. In that solution it rests on the yearly term
being small. What your two levels and my free second solution show is that his means cannot hold both a
fourteen-month term of 0.3 and a free yearly term once the ten groups are loosened.

## 4. Statement 4 (g268.out, 4; yours made again)

The six zenith stars, rows before 15 March 1731, today's aberration at the passage with its size free: yearly
term 0.198 with no jump, 0.272 with a lasting jump, 0.366 with the stretch, 0.354 with three levels; aberration
20.153, 20.175, 20.219, 20.214. In his reduction 0.384, 0.361, 0.498, 0.472. All as in your looks3, G3.
What it rests on: 57 of the 516 rows, on 28 nights (GD 12, BD 10, S18 5, S03 8, S05 9, S11 13). Mine besides:
- those 57 rows left out altogether: yearly 0.392, aberration 20.263 +- 0.073; all rows before the break left
  out (388 rows): 0.424, 20.322 +- 0.079; in his reduction 0.515 and 0.503;
- by the nights drawn again the yearly term's half-width is 0.08; each of the six left out in turn gives
  0.281 (S03 out) to 0.426 (GD out).
So "about 0.35" is right as a middle; the range is 0.28 to 0.43, and the result does not hang on how the
stretch is modelled, since leaving its rows out gives the same. "0.4 second from end to end" on the page of
the 22nd becomes 0.7 to 0.85. The aberration's range in statement 4 (20.16 to 20.22) is too narrow: by the
treatments tried it runs from 20.15 to 20.32, each +- 0.07 to 0.08; with the rows before the break left out
it is 2.2 ranges short of today's, not 4.

## 5. The register (Rigaud 1832, printed pp. 224, 225, 226, 233, read on the scan)

YOUR QUOTATIONS IN F, held to the scan:
- 12 December (p. 224): word for word as far as it goes. It is cut before the end of his sentence, which goes
  on: "which was more than sufficient to make the plummet hang at a proper distance from the graduated edge."
  The cut part says what the adjustment was for: the plummet's distance from the limb, by a screw that moves
  the top work east and west, that is across the arc and not along it. The note stands before the
  observations of the 12th.
- 13 December (p. 225): "it broke this time just at the notch at the top"; he fixed on another "after ten of
  the clock, just soon enough to observe Capella". As you tell it. It broke after ten stars of the morning of
  the 13th (p. 224, "13 Mane").
- 15 December (p. 225): "Cold snowy weather." and "differ some one way and some another": word for word.
- "no note between the 15th and the 21st": so on the scan. The remark of the 15th is followed at once by the
  first star of the 21st. The next note is on the 29th (p. 226: wind from the north-west, the stars "moved
  very steady all this night"), of no bearing.
- 20 March (p. 233): "catched in something and broke about a yard from the bottom": word for word; "March 20.
  I put on another wire this evening": so.
WHAT F LEAVES OUT ON P. 233. (i) The memorandum's matter: "'Tis sufficient to pinch the wire with the head of
the small screw at top (after 'tis in the notch and drawn up with the plummet on) without turning the wire
round the screw." That is a change in the way the wire was made fast, on the very evening of the jump. (ii)
The note under the first two stars of the 21st: "The wind blowed so strong that I could not adjust the spot
with any certainty, by reason of the motion of the plummet." It bears on the first night after the break.
THE MACHINE TEXT against the scan on these four pages: every note is there (eight notes looked for by program,
eight found word for word, reg268.out); nothing is lost, and between the remark of the 15th and the first
entry of the 21st the text holds nothing but figures. One point differs: a full stop for the comma after "By
these observations".
CHANDLER'S QUOTATIONS (no. 513, p. 71, read on my cuts at 400 dots): faithful in every word. He writes
"somehow" for "some how", "plumb line" for "plumbline", sets a semicolon for a colon, and ends the first
passage at "Capella" where the register goes on ", as follows:". His "after observing ten stars", "four stars"
and "eleven stars" are the register's counts (10; 4; 10 and 1). He does not give "Cold snowy weather", the
note of 12 December, or the wind note of 21 March. "Chandler does not speak of the note of 12 December": so,
by my reading of his pp. 71 and 72.
THE PAGE BEFORE. The machine text just before p. 224 ends a note with the words "owing to cobwebs, as is
evident likewise from the gradual alteration, it continually increasing all the time I observed it", and
after it stand entries headed "6 Mane". I saw these lines only because a print of mine began too early; I
did not read p. 223 on the scan, having no leave. A "gradual alteration" noted in the first days of December
is the very place where section 2(c) puts the beginning. It has to be read before anything is said of when
the stretch began or what began it.

## 6. The draft's wording

- "What Chandler printed", 3: add his second solution and his table of suppositions (section 3). Without it
  the draft makes him rest everything on one correction, which he did not.
- Statement 5: see section 3. Not "rests on the single correction".
- After-look D and statements 2 and 3: the dating (section 2c). Statement 3's "the first nights after do not
  show the displacement, the nights from the 21st do" leaves out that the nights before the adjustment show it.
- "He did examine 13 Dec 1727 and found nothing": so; his words are "An independent examination, like those
  made hereafter in the other cases, confirms Bradley's conclusion." Your window there (-0.454 +- 0.137 over 49
  and 41 days) is yours made again; with 10 days each side it is -0.159 +- 0.220, with 20 days -0.286 +- 0.202.
  The two do not quarrel: his is a look at the days about the break, yours takes in January.
- The sealed run's list: "(for epsilon Ursae Majoris 4 of the 9 between 21 March and 11 May)" is a count from
  the register, which the same draft says is not typed and was read in the machine text only. I could not
  check it within the four pages. A count from a machine-read table should be read on the scan or left out.
- "their root mean square 0.31, where the rows' scatter alone would give about 0.17 to 0.2": by my count the
  38 dates' own ranges have a median of 0.191 and a root mean square of 0.229; 10 of the 38 differences are
  beyond twice their own range.
- After-look C gives "+- 0.10" and "+- 0.12" for the three levels: those are half-widths by the nights (mine:
  +0.18 to +0.38; +0.70 to +0.94); the plain ranges are 0.081 and 0.089. E gives plain ranges. Name the kind.
- Statement 1 stands. Beside it belongs that at the break itself the step in short windows is +0.31 to +0.54
  (10, 20, 30 days each side, ranges 0.16 to 0.29), and that the first night after had the wind.
- The title's "displaced winter": with the beginning in doubt, a stretch from December to March.

## Findings

1. REQUIRED. Statement 2, "the autumn of 1727 did not": not shown. The year-apart +0.020 leaves a fourteen-month
   term uncancelled (his own takes 0.236 off it); your three levels give +0.292 +- 0.081, his means +0.355 +-
   0.120. Say "between nought and 0.4, about a half second less than the winter".
2. REQUIRED. The dating "between 15 and 29 December 1727 (old style)", in statement 2 and after-look D: not
   shown. Against a year later the nights of 5, 6, 12 December read +0.81, +0.52, +1.09, the first 26 days of
   December new style +0.458 +- 0.20; the fits do not choose (89.0 against 90.1). Say "between 22 November
   and 21 December old style". Statement 3 changes with it.
3. REQUIRED. Read printed p. 223 (and 222) of the register on the scan before any word on the beginning or its
   cause: its last note speaks of a "gradual alteration ... continually increasing all the time I observed it".
4. REQUIRED. Tell Chandler's second solution (the ten groups left out; equations (B); the table of six
   suppositions). Statement 5 as worded is wrong: his fourteen-month term does not rest on the single
   correction. With the yearly term free and the ten groups out: 0.144 +- 0.069 (yearly 0.453); with his
   suppositions (yearly 0.15 or less) my fit gives his 0.23 to 0.32 again.
5. REQUIRED. E: "the three winter ones right (0.00)": four groups (2210 to 2270; weights 6, 3, 6, 1; -0.002).
6. REQUIRED. F, 12 December: quote to the end of his sentence ("... to make the plummet hang at a proper
   distance from the graduated edge"). And F should carry the two things of p. 233 that bear on the break: the
   new way of making the wire fast, and the wind on the first night after.
7. REQUIRED. Statement 4: give ranges. Yearly term 0.35 to 0.42 by the treatment, 0.28 to 0.43 by the star left
   out, +- 0.08 by the nights; aberration 20.15 to 20.32 (20.322 +- 0.079 with the rows before the break out),
   not "20.16 to 20.22".
8. REQUIRED. "for epsilon Ursae Majoris 4 of the 9 between 21 March and 11 May": read on the scan or take out.
9. SUGGESTED. "ALL 19 positive": give the range by the nights (0.115) and drop the count as a proof; all are
   positive in 348 of 1000 draws.
10. SUGGESTED. Say what his model itself asks of the two pairs (+0.66 and +1.04) beside what they read (+0.02
    and +0.98): the plainest form of "over-corrects the autumn".
11. SUGGESTED. The fall of the fourteen-month term and the two levels are one finding; say "if the winter stood
    0.44 above the autumn"; and give the chance (25 of 2000 tables with one jump; the split chosen after).
12. SUGGESTED. Tally: mark L3 as hanging with L1; mark L7 as held on a hair (0.029; below 0.50 with S08, or any
    one of three stars, left out); L4's figure has a range of 0.31. Note that the thing priced to sink the
    sheet did not happen and another did.
13. SUGGESTED. Name the kind of every +- in the draft (plain, by the stars' scatter, by the nights).
14. SUGGESTED. "about 0.17 to 0.2" for the other dates' own scatter: 0.19 to 0.23 by my count.
15. SUGGESTED. Statement 1: add the step in short windows (+0.31 to +0.54) and that L4's four nights turn on
    the number taken (+0.30 to +0.70).
16. SUGGESTED. Busch's precession column for S13, S14, S10 and S01 differs from today's by 0.16 to 0.48 a year
    in a straight-line look; it does not move the means here, but S13 and S14 are the two stars with the day
    "17, 18", and their rows deserve a look.
17. SUGGESTED. The title and the word "winter": "a displaced stretch, December 1727 to March 1728".
18. SUGGESTED. The window at 13 December: say that with 10 and 20 days each side it is -0.16 +- 0.22 and -0.29
    +- 0.20, so that his "nothing" and your -0.45 are told as two looks at two spans.
19. SUGGESTED. The page of the 22nd: "0.4 second from end to end" to 0.7 to 0.85 with its range, when the
    reading is settled; and his yearly term of 1901 (0.303) beside what his means give with the ten groups
    loosened (0.44 to 0.45).

## What I did not check

- The register beyond the four pages: nothing of it. His sixteen stars are not made again from his source; the
  night of 16 April stays unexplained; the count for epsilon Ursae Majoris is unchecked.
- Whether anyone since 1901 has written on this jump (no network; you say so too).
- Your made-up tables of step.py check (the sheet's "seen" figures): not made again.
- The two Kew dates I could not settle by eye (1865, 2053) are as you have them; they carry weight 1 each.
- The fourteen-month term in MY rows (your G: 0.17, 0.12 to 0.25): not made again.
- The stars' proper motions and places are the Bright Star Catalogue's through my reader of report 95, with
  the precession of 1976; no second catalogue was used here.
- The chance figures of section 3 suppose his scatter in proportion to one over the root of his weights.

## Commands and files

All under ~/night/check/s268/ (run as: nice -n 15 ~/ipd/.venv/bin/python -I -B NAME):
- rows268.py: my rows with the sheet's three reductions, the window and the fit (a module).
- step268.py -> out/step268.out: the eight lines scored, twice (with and without the two rows).
- g268.py -> out/g268.out: the year-apart pairs, the causes, the nights drawn again, the cut moved, star by
  star, the six zenith stars.
- onset268.py -> out/onset268.out: night by night against a year later.
- scan268.py -> out/scan268.out: your after-looks A, C, D made again; the beginning moved.
- his268.py -> out/his268.out: his table from my typing, his two solutions, the levels, made-up tables.
- probe268.py -> out/probe268.out: Busch's precession and nodding columns against today's.
- misc268.py -> out/misc268.out: the other dates' ranges, short windows, L4 by the days taken.
- reg268.py -> out/reg268.out: the notes of the four register pages looked for in the machine text.
- crop268.py, mask268.py: cut parts of a page (pictures stay in work/).
- lookup268.py -> out/lookup268.out: the figures of this report looked up in my outputs and your files.
- start268.sha, start268.time; end268.sha at the close.
- work/: my typing of his table (his1901.tsv), pictures of his five pages and of the four register pages.
  None of these is in rep/.

## Closing checks

- Your named files (24 fingerprinted): unchanged from my start to my close (start268.sha against end268.sha,
  the same). The seal's eight files verify, 8 of 8.
- Files that appeared under ~/step1728/after during my read, none of them named to me and none opened by me:
  held-to-scan.md (19:47), prior.md (19:47), twenty.py with its two outputs (19:48), letter.py (20:12). If
  held-to-scan.md or prior.md already answer findings 3, 6 or 8, this report does not know it.
- The lookup (lookup268.out): 380 figures in this report, 17 not found as they stand, each looked at by hand:
  +1.36 is +1.359 rounded; 0.029 is 0.529 less the mark 0.50; 307 is 306.8 rounded; 80 is 2000 over 25; 106
  and 115 are reports; 72, 222, 223, 225 are printed pages and 354, 355, 356, 363 pages of the saved file;
  1828 and 1892 are his years.
- Lines longer than 118: 0. Bytes outside plain ASCII: 0 (report, programs, outputs). The sweep for harness
  paths, addresses and identifiers: 0. The two avoided words: 0 in the report, the programs, the outputs and
  my typed table.
- The names pass: clean on s268/rep and clean on the whole folder.
- s268/rep holds the programs, their outputs, the two fingerprint files, the start time and this report (25
  files); no picture and no typed table. The 41 files of s268/work stay there.
- Nothing of mine is running.

My slips in this job.
1. misc268.py at first held a loop with no end. It ran some two minutes, the shell's time limit moved it to
   the background, and I stopped it by its number. While it ran I started nothing but the command that stopped
   it. Every later run of that program carried a time limit.
2. The register, beyond your leave, twice. My print of the machine text began some 1,700 characters before
   p. 224 and so showed the last lines of p. 223 (told in section 5). And to find the offset between printed
   and saved pages I rendered the saved page 340 at 50 dots, which is printed p. 210 of the register: I saw
   its head line and could not read its body at that size; a second trial page was rendered and deleted
   unopened. I read nothing of either and report both.
3. his268.py stopped at its first run on an empty column (Wanstead alone); mended, no figure changed. My first
   reading of his equations (B), at 110 dots, was +0.291 and -0.233; at 400 dots they are +0.201 and -0.253,
   which his own table bears out (0.32 with no yearly term). The program's print was mended before this report.
4. The first draft of this report had "0.4 to 0.65" for the over-correction (now 0.55 to 0.65, from a
   program), "1 Nov to 22 Nov old style" for a stretch that begins on 21 October old style, and "nine
   passages" for eight; the check of the register's notes was first made by loose commands and then put into
   a program (reg268.py), whose first two forms missed three notes through the text's hyphen sign.

Counts: REQUIRED 8, SUGGESTED 11. Finished 20:14 UTC, 16 December 2026 (the shell's clock).

FINISH 19 (REQUIRED 8, SUGGESTED 11)
