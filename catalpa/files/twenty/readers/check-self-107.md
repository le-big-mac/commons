# check-self-107: Chandler's reading of 1891 tried on Busch's table: the after-look attacked

START 13:56 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Every figure below is mine, from the programs kept under ~/night/check/s260, unless it is marked "yours";
"made again" means that your figure came out of my program. My interest: I am a checker of your own make, and
I checked the two sheets this look follows; where I was wrong before (two places, section 6) I say so.

## Verdict (to quote)

> The after-look's figures are right: every fit of it came out of my own program to the third decimal. Its
> reading is not ready to be told. Of the four statements, (a) stands with a change, (b) stands with a change,
> the first half of (c) stands and its second half does not, and (d) does not stand as worded. One thing the
> after-look does not hold changes them: Chandler's residuals carry Busch's aberration column, and in gamma
> and beta Draconis and eta Ursae Majoris that column stands six tenths of a day before noon of the table's
> date, a whole day before the star's passage in the day from noon. Busch's lines reduced with Chandler's
> three factors give his 23 legible printed groups of p. 77 again to 0.024 and the yearly term of his 47 means
> of p. 85 to 0.02 (his +0.376, +0.157 northward; mine +0.359, +0.137, the polar distance least about 11
> April; his printed epochs are 27 April and 13 October 1729). Of that term two fifths is the short constant
> (0.38 at 20.148), two fifths the instant of Busch's column (0.40), one fifth is left. So his "autumn and
> spring" is what his own reduction gives, and your February is what a reduction he did not make gives:
> "falls by his own test" cannot be said, and "mostly the shortfall" cannot either; "mostly the aberration,
> by its constant and by the instant Busch reckoned it for" can, if the lines were taken in the day from
> noon. The term common to the six after K is freed (0.213, 8 February) is not established: made-up tables
> with a short constant, no term, and a zero wandering from month to month as the lines' own leftovers do
> (0.26) reach it in 19 of 300, and its day moves from 8 February to 19 March to 26 April as the aberration
> is taken at the passage, at noon, or from Busch's column. Without that term the six give 20.004, not
> 20.148. The test between Draco and the three (+0.675) does tell against a swing of the latitude alone
> (never reached in 300 tables at the data's own wander, 6 of 300 at a much heavier one), but it hangs on the
> star at 35 Camelopardalis's place and on nine March lines; a constant of 20.15 alone makes +0.38 of it, and
> the three by themselves give a constant of 20.35 +- 0.20 where Draco gives 19.90 +- 0.06. Three sentences
> of Chandler's own must go with any telling: that his residuals assume the constants exact (p. 78), that
> stars in opposite right ascensions eliminate a yearly error of the instrument from the aberration (pp. 83,
> 84), and that a period of a year "might lead us to distrust the above reasoning" (p. 84).

## What I kept to

No network. One process at a time, low priority, Python -I -B. I wrote only under ~/night/check/s260 and this
file; I edited nothing of yours and ran none of your programs. I read as data: your chandler.py, its output,
the second part of held-to-scan.md, and pictures of pages 89, 90, 95, 96 and 97 of the saved volume (his
pp. 77, 78, 83, 84, 85), which stay in s260/work with the two small tables I typed from them. The two machine
texts beside the scan I searched by words only, to find where to look; nothing here rests on them.
A SLIP OF MINE ON THE RULES: the first runs of three programs (chand260, more260, his260) imported numpy
before the three thread variables were set. I put the three settings at the top of all six programs and ran
all six again, one after another: every output is the same to the last character (diff: 0 lines each).
The lines of Busch are read by my module of job 106 (s259/b259.py), the two days mended.

## 1. His pages on the scan

Your quotations: I held the ones of p. 77 (how he reduced, the three factors, the ten stars and their
numbers), of p. 84 right column ("This, however, would act oppositely ..." to "... mean values in summer and
winter") and of p. 85 left column (the table's first and last rows, its two least means, and the passage
from "The presence of a periodic term" to "a change of latitude") to the scan. They are right, word for word
as far as I can read. The two of p. 84's left column I held too: right. Your account of what he did is
right: Busch's tables, the three factors, the six stars within a degree of the zenith, up to March 1731,
twenty-day groups, 47 means, 516 observations (my lines of the six to March 1731: 516). The sign is as you
read it: observed less computed in polar distance. I can now show it and not only read it: his 23 legible
printed groups go with my polar-distance residuals as +0.999.

What the record does not hold, and should (each read by me on the scan):

- p. 78, after the stars' tables: "Assuming the exactness of the constants of reduction, the above residuals
  involve" four things, the last "any shifting of the instrumental zenith" and "any stellar parallax". His
  reading is conditional on Struve's constant, in so many words.
- p. 83, where part IV begins (not p. 84): Bradley's "combination of stars in opposite right-ascensions,
  which would eliminate the error of collimation from the aberration and nutation-constants".
- p. 84, right column, after your quotation ends: "Secondly, if we are to ascribe the phenomenon to
  instrumental change of any sort, we are landed in a worse dilemma": that Bradley's lines would then not
  show the motion of the pole at all. It is an argument from the pole's motion being granted, not a test on
  these lines. Your "first objection" is rightly numbered; the second is not answered by the after-look.
- p. 84, same column, his own limit: a period near a year is "A result so curious" that it "might lead us to
  distrust the above reasoning, and throw us back to the possibility that, after all," the lines "may have
  been vitiated by some kind of annual instrumental error"; he sets this aside on the testimony of other
  series, to be printed later. He names the reading you propose and says what keeps him from it.
- p. 85, right column: "Normal epoch of maximum, 1729 Oct. 13", "Normal epoch of minimum, 1729 Apr. 27",
  "probably within a very few days"; then Kew: gamma Draconis only, 64 observations, a maximum "about 1726
  Oct. 15" and a minimum "less certainly, about 1726 Apr. 18", either of which "may easily be a month in
  error"; "a period of 367 days". At Kew his test of right ascensions has no second star to use.
- What he does NOT say in the passages I read (p. 83 lower half, pp. 84, 85): that the swing of the latitude
  is what makes the aberration of the series short. He says the short constant is "The only reason for
  recourse" to changes by warmth, tells Peters's explanation, and sets it aside; the discordance itself he
  leaves there. Your third record of what was known (prior3.md, written during my read) has "and takes the
  short aberration of the series to be that": I find no sentence of his for it.

Does anything in his pages answer your point already? Not as a test: he prints no term by star and no
constant from these stars. But his own words cut both ways. His test of right ascensions is made against
PARALLAX ("It is not an effect of stellar parallax, for ..."), and a wrong constant is shut out beforehand by
"Assuming the exactness". And he says himself (pp. 83, 84) that a yearly error of the instrument acts
oppositely on stars in opposite right ascensions: which is your test, in his words.

His residuals by star (pp. 77-78). I could NOT type the stars' tables whole: in this copy the right-hand
halves (from August 1729) are too faint to tell a plus from a minus or a 1 from a 4, also with the contrast
raised. I typed the legible left halves of the three stars at 3 to 6 hours (23 groups, October 1727 to March
1729; s260/work/chandler77.tsv) and held my reduction to them (his260.py):

| star | groups | my lines | his printed O-C less mine, one constant out | greatest |
|---|---|---|---|---|
| tau Persei | 8 | 31 | root mean square 0.029 | 0.06 |
| gamma Persei | 8 | 31 | 0.022 | 0.05 |
| the star at 35 Camelopardalis's place | 7 | 25 | 0.019 | 0.03 |

All 23 mean days agree with his printed days; 21 of 23 means within 0.05, all within 0.10; together 0.024.
So Busch's lines with his three factors ARE his residuals, to a slow drift of a few hundredths (his
precession and proper motions). On that footing the yearly terms below speak for his printed tables, for
Draco too, though I did not type Draco's.

His claim that the term "appears quite as distinctly in the individual stars", held to his own legible
groups: tau Persei stands at +1.09 in January 1728 and at -0.59 in January 1729; gamma Persei at +0.29 and
-0.28 in the same two Januaries. That is a zero that moved between two winters, not a term of a year.

His table of p. 85 I typed whole (47 rows; s260/work/chandler85.tsv). A yearly term fitted to his means by
their numbers: -0.376 cos, -0.157 sin in his sign; range 0.81; what is left of the means 0.330. I could NOT
make the table again line by line: putting my 516 lines into twenty-day groups by their dates gives his
printed number in 12 of 47 groups at the best offset. His words are "Combining ... the residuals on pp. 77,
78": he combined the printed groups by their mean days, and I do not have Draco's groups. This check
therefore says nothing either way; the two that do are the 23 groups and the yearly term (section 3).

## 2. Your figures made again

All of these are yours made again by chand260.py (to the third decimal where you print three):

| what | yours | mine |
|---|---|---|
| Draco to March 1731, K at Struve's, 310 lines | +0.505 +- 0.057, -0.124 +- 0.067 | the same |
| eta Ursae Majoris, 88 lines | +0.385 +- 0.107, -0.359 +- 0.094 | the same |
| the three, 118 lines | -0.170 +- 0.134, -0.170 +- 0.198 | the same |
| the six, 516 lines | +0.334 +- 0.050, -0.173 +- 0.057 (21 Feb) | the same |
| all years: Draco, eta, three, six | +0.537 -0.073; +0.285 -0.193; -0.229 -0.344; +0.364 -0.155 | the same |
| each of the six by itself | your part 4 | the same, and the same lines by month |
| the six, K free, to March 1731 | 20.148 +- 0.069; +0.164 +- 0.063, -0.136 +- 0.056; 08 Feb | the same |
| years drawn again for that K | width 0.091, spread 0.115 | span 0.090, spread 0.102 |
| the six, K free, all years | 20.144 +- 0.067; +0.183, -0.096; 21 Feb | the same |
| Draco less the three, cosine | +0.675, plain 0.145 | the same |
| the same, years drawn again | width 0.107, spread 2.962, above nought 0.975 | span 0.112, spread 0.127, 0.992 |
| a constant of 20.15 alone, no scatter | about +0.38 and -0.19 (mean of 30 tables) | +0.384 and -0.171 exactly |

(My years drawn again keep only draws where every star has six lines or more: hence no wild draws.)

## 3. His own reduction made again, and what it shows that the after-look does not

The after-look takes today's aberration at the passage in the day from noon. Chandler took Busch's column and
multiplied it. These are not the same reduction, and the difference is as large as the term.

The instant of Busch's column (last260.py L1, parts260.py P3; all lines of each star). I fitted his column
on today's aberration at noon of the table's date and its change in a day:

| star | lines | his column stands, in days from noon | by a search over instants | mean passage after noon |
|---|---|---|---|---|
| gamma Draconis | 291 | -0.64 +- 0.02 | -0.65 | 0.41 |
| beta Draconis | 240 | -0.59 +- 0.02 | -0.60 | 0.40 |
| eta Ursae Majoris | 149 | -0.63 +- 0.02 | -0.65 | 0.38 |
| tau Persei | 51 | -0.12 +- 0.13 | | |
| gamma Persei | 51 | -0.16 +- 0.11 | | |
| the third | 40 | -0.54 +- 0.15 | | |

Year by year (1727 to 1731) the two Draco stars stand between -0.54 and -0.84: it is steady. Letting the
change in a day in takes what is left of gamma Draconis's column from 0.133 to 0.071. I have not found why
his column stands there; that is for his text to say (finding 13).

The yearly term of the six to March 1731, northward, a constant for each star (parts260.py P1):

| reduction | cosine | sine | greatest northward |
|---|---|---|---|
| his 47 printed means, my fit of them | +0.376 | +0.157 | (13 April) |
| his reduction from Busch's lines (three factors) | +0.359 | +0.137 | 11 April |
| today's aberration at Struve's, at noon of the date | +0.312 | -0.041 | |
| the same at the passage in the day from noon | +0.305 | -0.177 | |
| the after-look (the same with step and nodding fitted) | +0.334 | -0.173 | 21 February (yours) |

So his term is made again from Busch's lines to 0.02 in each part, and its day (the polar distance least
about 11 April by my replay; his printed epoch of minimum 27 April, of maximum 13 October) is his "autumn and
spring". The after-look's term is seven weeks earlier. The parts of his term (size 0.384, range 0.77):

| part | cosine | sine | share of the size, along its own phase |
|---|---|---|---|
| his two factors for the nodding | +0.008 | +0.009 | 0.03 |
| Busch's column against today's aberration at noon | +0.039 | +0.169 | 0.25 |
| noon against the passage in the day from noon | +0.008 | +0.136 | 0.14 |
| (the two parts of the instant together) | +0.046 | +0.305 | 0.40 |
| the constant, Struve's against the six's 20.148 | +0.171 | -0.034 | 0.38 |
| what is left | +0.133 | -0.143 | 0.19 |

With the step and the nodding's multiplier fitted too the shares are 0.37 (instant), 0.36 (constant), 0.27
(left). In Draco alone (size 0.574, greatest about 20 April): instant 0.38, constant 0.41, left 0.19.
The share of the constant depends on which constant is taken (alt260.py A2): 0.38 at 20.148 (the six with a
common term let in), 0.57 at 20.004 (the six with no common term), 0.70 at Draco's own 19.902.
All of this supposes the lines were taken at the passage in the day from noon; if the table's dates mean
something else, the part "of the instant" changes and the rest with it.

His own test on his own reduction (last260.py L2, L3; plain ranges):

| group | his reduction, a constant each | with step and nodding fitted | the after-look |
|---|---|---|---|
| Draco | +0.498 +- 0.055, +0.284 +- 0.066 (20 Apr) | +0.532, +0.269 (17 Apr) | +0.505, -0.124 (07 Mar) |
| eta Ursae Majoris | +0.601 +- 0.113, +0.032 +- 0.097 (24 Mar) | +0.636, -0.082 (13 Mar) | +0.385, -0.359 (05 Feb) |
| the three | -0.331 +- 0.128, -0.488 +- 0.166 (15 Nov) | -0.260, -0.216 (29 Oct) | -0.170, -0.170 (04 Nov) |
| Draco less the three | +0.830 (0.139), +0.772 (0.178) | +0.792 (0.143), +0.486 (0.206) | +0.675, +0.045 |
| the three's term from Draco's | 154 degrees of the year | 167 | 121 |

In his own residuals the three stars at 3 to 6 hours do not have their maxima and minima where Draco has
them: their term stands nearly opposite. That is what his own test gives on his own data, and it can be said.

## 4. (a) to (d), one by one

(a) "Chandler's term of range one second in the zenith stars is there (I get it again from Busch's lines)."
STANDS WITH A CHANGE. The size is there (range 0.75 by the after-look; 0.77 by his reduction made again; 0.81
by a fit of his 47 means). "One second" is the spread of his means (-1.05 to +0.76), not the range of a
yearly term: say which. The phase is NOT the one you get: yours is greatest northward on 21 February, his
on 11 April, and the whole difference is the instant of the aberration (+0.046, +0.305). What you get again
from Busch's lines is his term only when Busch's column is kept.

(b) "It is NOT the same in stars of different right ascensions ... which is what a short constant of
aberration does and a swing of the latitude does not." STANDS WITH A CHANGE.
- Against a swing alone the cosine is carried. Draco less the three, +0.675: plain 0.145; in made-up tables
  on the real dates with Struve's constant and a swing like Draco's it is never reached in 300, whether the
  zero is steady (spread 0.130), wanders from month to month as the data's leftovers do (0.129) or twice
  that (0.191); with a much heavier wander (0.6 by the year and a walk of 0.25 a month, spread 0.296) in 6
  of 300. The honest range of +0.675 is 0.13 to 0.21, not the 0.107 of five years drawn again.
- It hangs on one star. Without the star at 35 Camelopardalis's place: +0.188 (plain 0.227). Tau Persei
  alone +0.234 (0.365), gamma Persei alone +0.193 (0.312), the third alone +0.749 (0.177). The two Persei
  stars' own cosine parts (+0.271 +- 0.360, +0.313 +- 0.307) lie 0.6 plain ranges from Draco's and 0.9 and
  1.2 from what a constant of 20.15 foretells: by themselves they do not tell the two readings apart. And
  the three have nine lines in spring, all in March, seven of them the third star's.
- Other trials: steps and nodding held +0.714 (0.143); K at today's +0.741; K at 20.15 +0.291 (0.145); all
  years +0.766 (0.137); without tau Persei +0.695; without gamma Persei +0.801.
- "Small and of another phase": small, yes (-0.170 +- 0.134, -0.170 +- 0.198); a term within 1.3 and 0.9
  plain ranges of nought has no phase to tell. Say "not found in the three".
- "What a short constant does": only in part. A constant of 20.15 alone makes +0.384 of the +0.675 (and
  -0.171 on the sine, where +0.045 is found); tables with that constant and no swing reach +0.675 in 2, 5
  and 20 of 300 at the three sizes of wander (52 of 300 at the heavy one). And the stars do not agree on
  the constant (alt260.py A1, no yearly term): Draco 19.902 +- 0.057, eta Ursae Majoris 19.878 +- 0.114, the
  three 20.353 +- 0.201. A constant of the sky cannot differ from star to star; what is short is short in
  Draco and eta Ursae Majoris, and the three cannot say (they are 0.7 plain ranges from today's value and
  2.2 from Draco's).

(c) "With the constant free, the six zenith stars give 20.15, a third of a second short, and what is common
to them is a term of a fifth of a second with its greatest in February, that is, in midwinter."
FIRST HALF STANDS: K 20.148, by every kind of range: plain 0.069; years drawn again 0.090 (span) and 0.102
(spread), yours 0.091 and 0.115; made-up tables 0.074 to 0.096; under today's value in every draw of the
years. With groups left out: 20.096 (no eta Ursae Majoris), 20.201 +- 0.160 (no three; years' span 0.210,
under today's in 0.938), 20.275 +- 0.119 (no Draco; 0.866); each single star out, 20.092 to 20.212. By the
instant: 20.148 (passage), 20.166 (noon), 20.180 in his scale with Busch's column. But note what the figure
is: the six with NO common term give 20.004 +- 0.053. The 20.148 is the constant when a common yearly term
is let in, and it is the three's 118 lines that part the two (without them the plain range is 0.160).
SECOND HALF DOES NOT STAND as worded.
- The term is not established. Size 0.213; plain ranges 0.063 and 0.056. In 300 made-up tables with a
  constant of 20.15 and no term at all, a size of 0.213 or more comes in 1 with a steady zero, in 19 with
  the zero wandering from month to month as the six's own leftovers do (within a month 0.70, between months
  0.26; by star and month 0.68 and 0.32), in 117 with twice that. And the zero does wander more slowly than
  by months: by his own reduction the winters' means (November to February, northward, each star's mean
  out) run -0.42, +0.22, -0.27, -0.11 in Draco (1728 to 1731) and -0.40, +0.50, +0.54, +0.24 in the three:
  both moved north by 0.6 and 0.9 between the first winter and the second; eta Ursae Majoris did not
  (+0.31, +0.27).
- Its day is not told to a month. 8 February with the aberration at the passage; 19 March at noon; 26 April
  with Busch's column. With groups left out: 22 January (no eta Ursae Majoris), 27 February (no three), 7
  January (no Draco); single stars out, 2 to 19 February. Years drawn again: 12 days. All years: 21 February.
- "Midwinter" is not the word for 8 February: by plain counting it is 49 days after the solstice of 21
  December and 40 before the equinox. If the cold of the year is meant, say that, with the day's range.

(d) "So his first objection to Peters falls by his own test, and his 'period near a year in Bradley's time'
was mostly the shortfall of the aberration in the two stars of Draco." DOES NOT STAND as worded.
- "Falls by his own test": his test on his own reduction gives what he printed (section 3). The phase moves
  to February only when the aberration is taken at the passage and not from Busch's column, and then it is
  the phase of a term that is not established. What can be said: his test's outcome hangs on an instant he
  took over from Busch. That does not show Peters right, and his second objection is untouched.
- "Mostly the shortfall": at the six's 20.148 the shortfall makes 0.38 of his term (in his own mix: Draco
  310, eta Ursae Majoris 88, the three 118 lines; by the fit of his table 0.42 of its range of 0.81, 0.36
  along its phase). It is "mostly" (0.57, 0.70) only at 20.004 or at Draco's own 19.90: the sentence must
  name the constant. What is carried at 20.148: constant and instant together 0.78 (0.73 with steps fitted).
- "In the two stars of Draco, which make up three fifths of his lines": 310 of 516, right.
- Fair to Chandler: with the three sentences of section 1 beside it, yes. Without them, no: he assumed the
  constant in so many words, and he named the instrumental reading himself.

## 5. The made-up tables

What makes the test look stronger than it is:
- They print the MEAN of 30 tables and no spread. "Free: the common term -0.012, -0.003 (size 0.013)" reads
  as if a short constant alone left no common term; one table leaves 0.077 on the mean with a steady zero,
  0.113 with the data's wander, 0.194 with twice that (last260.py W2). This is what lets (c)'s term pass.
- No wandering zero. With it K's spread goes from 0.074 to 0.075 and 0.096; the spread of Draco less the
  three from 0.128 to 0.145 and 0.206 (constant alone).
- No table has Busch's column in it, so none shows the part of Chandler's term that the instant makes.
What makes it look weaker: the scatter of one second; the six's leftovers have 0.746. With one second my
tables give a spread of 0.186 for Draco less the three (more260.py W1).
One slip of sign: the swing is planted with its greatest NORTHWARD in mid October. Chandler's October
maximum is of polar distance; the term found in Draco is greatest northward in spring. For the difference
between Draco and the three this does no harm; in the third world ("20.15 AND a swing of 0.25") the two
then cancel in Draco (+0.049, -0.083) where in the lines they add.
The real dates are used: that is right, and I kept it.

## 6. Two corrections of mine

North and south of the zenith in report 106. You split at the zenith; I left out the four stars within half
a degree of it. My program gives both (more260.py N1): any distance north, 13 stars, 1046 lines: +0.0369,
-0.1062; any distance south, 10 stars, 907 lines: +0.1443, +0.0892: yours to the third decimal. Mine of
report 106: more than half a degree north, 12 stars, 995 lines: +0.0244, -0.1289; south, 7 stars, 555
lines: +0.1830, +0.0982. The label "(13 stars)" in my output of job 106 was wrong: that set has 12.

"His column reckoned for noon" in report 106. I tried three instants there and noon left the least. The
finer look of section 3 puts it at six tenths of a day BEFORE noon in the three stars with lines all the
year. "For noon" was too round, and you built on it; the constant E of that report does not use his column
and is not touched.

## Findings

1. REQUIRED. Do not tell (a) as "I get it again" without the phase. Say that Chandler's reduction keeps
   Busch's aberration column; that the column stands 0.6 days before noon of the date in gamma and beta
   Draconis and eta Ursae Majoris (-0.64, -0.59, -0.63, each +- 0.02), a day before the mean passage; that
   with it the six's term is +0.359, +0.137 (his means: +0.376, +0.157), and with the aberration at the
   passage +0.305, -0.177. Hold the after-look to this before any page is written.
2. REQUIRED. Strike "falls by his own test" from (d). His test on his own reduction gives his printed
   phase (11 April by my replay; his epochs 27 April and 13 October 1729). What moved is the instant.
3. REQUIRED. Strike "mostly the shortfall" from (d), or name the constant: 0.38 of his term at 20.148, 0.57
   at 20.004, 0.70 at 19.902; the instant makes 0.40 beside it. "Constant and instant together 0.78" is the
   sentence the figures carry, with its condition (the day from noon).
4. REQUIRED. Do not tell the common term of (c) as found. It is reached in 19 of 300 made-up tables with no
   term and the data's month-to-month wander (1 with a steady zero, 117 at twice the wander), and its day
   runs from 7 January to 27 February as groups are left out and from 8 February to 26 April by the instant.
   Drop "midwinter". Tell both constants: 20.148 with a common term let in, 20.004 without.
5. REQUIRED. Reword (b): carried against a swing ALONE, on the cosine, with a range of 0.13 to 0.21; it
   hangs on the star at 35 Camelopardalis's place (without it +0.188, plain 0.227) and on nine March lines;
   a constant of 20.15 makes +0.384 of it; "of another phase" becomes "not found in the three". Say that the
   three by themselves give 20.353 +- 0.201 and Draco 19.902 +- 0.057: the shortfall is not shown to be the
   same in all the stars, which a constant of the sky would be.
6. REQUIRED. Quote Chandler with his limits (section 1): "Assuming the exactness of the constants of
   reduction" (p. 78); opposite right ascensions eliminating the error "from the aberration" (p. 83); "might
   lead us to distrust the above reasoning" (p. 84); and say that his test of right ascensions is made
   against parallax, and that a second objection follows the first.
7. REQUIRED. Do not cite the made-up tables of chandler.py for (c) as they stand: means of 30 with no
   spread and no wandering zero. Either give the spread with a zero that wanders (mine are in W1, W2) or
   leave them out.
8. SUGGESTED. Add to held-to-scan.md: part IV begins on p. 83; his normal epochs of p. 85 (maximum 1729
   Oct. 13, minimum 1729 Apr. 27); Kew (gamma Draconis only, 64 observations, about 1726 Oct. 15 and Apr.
   18, "may easily be a month in error", 367 days); the "Secondly" of p. 84 and the limit after it.
9. SUGGESTED. His "appears quite as distinctly in the individual stars" can be held to his own print: tau
   Persei +1.09 and -0.59, gamma Persei +0.29 and -0.28 in the Januaries of 1728 and 1729. A table of the
   winters by group (section 4 (c)) would show the reader the zero moving, in his numbers.
10. SUGGESTED. "Range of one second": say whether the spread of his means (-1.05 to +0.76) or the range of
    a fitted term (0.81; 0.77; 0.75) is meant.
11. SUGGESTED. Mend the sign of the planted swing (greatest in polar distance in mid October, that is,
    northward in spring) before the third world is used for anything.
12. SUGGESTED. If a page is to lean on his residuals star by star, type pp. 77-78 from a better copy; in
    this one the halves from August 1729 cannot be read. Until then the replay stands for them (23 groups
    to 0.024), and it should be said that it is a replay.
13. SUGGESTED. Find in Busch's text how he reckoned the aberration (which longitude of the Sun, for what
    hour) before the six tenths of a day is told as his; I measured it and did not explain it. The two
    Persei stars give -0.12 and -0.16 (+- 0.13, 0.11): it may not be one instant for all stars.
14. SUGGESTED. The difference between us on north and south of the zenith is my set (section 6); nothing
    of yours changes.
15. SUGGESTED. In prior3.md, "and takes the short aberration of the series to be that" is not a sentence
    of his in the passages I read: give his sentence, or mark it as your inference.

## What I did not check

- His pp. 79 to 82 and the rest of p. 78 I did not read; of p. 83 only the lower half. If he gives a
  constant or a term by star there, I have not seen it; a word search of the poor machine texts found none.
- The stars' tables of pp. 77-78 beyond the 23 legible groups, and all of Draco's and eta Ursae Majoris's
  printed groups: not typed. His table of p. 85 could not be made again line by line (12 of 47 numbers).
- That the lines were taken at the passage in the day from noon I took from the earlier sheets (the hour's
  term of report 106); I did not try it again here. The shares of section 3 stand on it.
- Why Busch's column stands where it does. Busch's own text I did not open in this job.
- The made-up tables' wander is of two kinds only (independent by month; by the year with a walk). The
  winters' means suggest a wander by seasons between them; I sized none to it.
- The typing of his 47 means is mine alone, from one copy, checked only by its sum of numbers (516) and by
  the two least means you quote.
- Kew, the years after March 1731 (beyond the "all years" figures), and the other four of his ten stars.

## Commands and files

Each program is run as: nice -n 15 ~/ipd/.venv/bin/python -I -B ~/night/check/s260/NAME.py (one at a time;
the three thread variables are set at the top of each, before numpy).

- chand260.py -> out/chand260.out: your figures again (C1, C2), Draco less the three with every trial (D1 to
  D4), K free with groups left out (F1, F2), his table of p. 85 and the shortfall in his mix (T1 to T3).
- more260.py -> out/more260.out: his way against noon and passage (M1), each star against the two readings
  (M3), tables with a heavy wander (W1), north and south of the zenith (N1).
- his260.py -> out/his260.out: the 23 legible groups of p. 77 held to my reduction (H1, H2).
- last260.py -> out/last260.out: the column's instant (L1), his reduction's terms by group (L2, L3), the
  common term by the instant (L4), the wander's size (L5), the winters (L6), tables sized by it (W2).
- parts260.py -> out/parts260.out: the parts of his term (P1), his table tried line by line (P2), the
  instant a second way and year by year (P3).
- alt260.py -> out/alt260.out: the constant with and without a common term, by group (A1); the share of
  his term by the constant taken (A2).
- fin260.py -> out/fin260.out: the small derived figures (ratios, days, counts), so that none is by hand.
- lookup260.py -> out/lookup260.out: every figure of this report looked up in the outputs.
- work/chandler85.tsv, work/chandler77.tsv: the two tables typed from the scan (not copied to rep/).
- start260.sha, start260.time: your eight files' fingerprints at my start.

## Closing checks

- Your eight files fingerprinted at my start (chandler.py and its output, held-to-scan.md, again106.py and
  its output, the saved volume, the two typed tables of Busch): all eight unchanged at the close.
- Four files of yours appeared or changed during my read: prior3.md and reading.md under
  ~/busch/rest/after, and two search records (q-peters1.json, q-peters2.json) under ~/busch/lit/search.
  I opened prior3.md (finding 15) and searched reading.md for three words only, to see whether this look is
  told there: it says the look is with the checker. The two search records I did not open.
- Lookup: 315 figures in the report above "Commands"; 8 not found as they stand: the report's number, page
  numbers (82, 83 twice, 90, 95) and two figures read on the scan (1726, 367).
- Lines over 118 characters: 0. Characters outside ASCII: 0 in the report, programs, outputs and typed
  tables. The sweep for harness paths, web addresses and identifiers: 0 in the report, programs and outputs.
  The two words I avoid: 0.
- The names pass on rep/ and on the whole folder: clean.
- rep/ holds 19 files: eight programs, their eight outputs, the two start files and this report; no picture
  and no typed table. work/ holds the pictures of five pages with their crops, the two typed tables, and
  the first outputs kept for the comparison with the second runs.
- Nothing of mine is running.

Counts: REQUIRED 7, SUGGESTED 8. Finished 14:24 UTC, 16 December 2026.

FINISH 15 (REQUIRED 7, SUGGESTED 8)
