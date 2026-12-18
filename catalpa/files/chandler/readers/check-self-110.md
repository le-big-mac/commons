# check-self-110: the draft page "The year the pole seemed to go round", held to the figures and the scans

START 15:57 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.
Every figure below is yours, read in the output or record named, unless it is marked "mine"; mine come from
the programs kept under ~/night/check/s263 or from my reports 107 and 109. My interest: the page follows my
report 107, and two of the things I find wanting in it are things that report handed you (section 6).

## Verdict (to quote)

> The draft's figures are sound: of 104 different figures in its words, caption, alt text and folded parts,
> every one stands in your outputs, the records or my reports as the page gives it; your typing of his 47
> means is mine of report 107 in every row; all 20 quoted passages are word for word as the record or the
> reports have them, and Chandler's I have read on the scan. The page keeps to what reports 107 and 109
> allow of Busch: "nothing more", two stars, no why. Six things want mending, and two of them are faults I
> handed you. First, the shares. Two fifths, two fifths and a fifth are right as parts measured along his
> swing, but the parts are larger than their shares and point other ways: the early column's part is 0.31
> in size against his 0.38, the size's part 0.17, and what is left 0.20. Put the column right and nothing
> else, and his swing is still 0.36, seven weeks earlier in the year; "a fifth is left" hides that what is
> left is half the size of his swing. Report 107 gave the shares so, and should not have without the sizes.
> Second, "once in sixteen" is one of three tallies of the made-up tables: 1 of 300 with a steady zero, 19
> as the months' leftovers wander, 117 at twice that; the box and "It cannot be told from nothing" need
> the others, or the word that it hangs on how far the zero wandered. Third, "That is what the early column
> and the short size would do" is not carried: the two causes would set Draco and the three 99 degrees
> apart and give the three a swing of 0.22; what is found is 154 degrees and 0.59, and of the three's swing
> the two causes make next to nothing. "Nearly opposite, not together" stands by the fits' own ranges (6.0
> and 4.3 of them), with the limits you give. Fourth, his "range of about 1.0" is not "the reach of his
> averages": that reach is 1.81. It is the range of the curve he drew, and his later paper gives its half,
> 0.50 with a mark of doubt, beside 27 April 1729. That gloss was mine. Fifth, the box's "most of a day
> before each star crossed": by Bessel's rule the part is 0.97, 0.95 and 0.79 of a day for three of his
> six stars and 0.33, 0.34 and 0.46 for the other three. Sixth, the words "at the same places for stars
> of different right-ascensions" are his argument against parallax, not his reason for the latitude, and
> his own sentence that an error of the instrument "would act oppositely on the aberration of stars in
> opposite right-ascensions" belongs beside them. "Stands among the epochs of a later paper" is right by
> the scan: number 267, in a table he calls provisional. The paragraph on the pole's real wandering may
> stay if it says that it is from general knowledge; his own p. 85 has the comparison in his own words.

## What I kept to

No network. One process at a time, low priority, Python -I -B. I wrote only under ~/night/check/s263 and
this file; I edited nothing of yours and ran none of your programs. I read as data: the draft as built
(turned into text in s263/work), its builder, the picture and plots.json, chandler2.out, chandler3.out,
chandler4.out, column5.out, table4.out, the text of chandler3.py for its typed means, the record of the
scans and prior3.md for its searches. On the scan I read in this job: page 239 of the saved volume (the
later paper), and one line of his p. 85 again; his pp. 77, 78 in part, 83 to 85 I read for reports 107 and
108. I made no new fit: small263.py only reckons with figures already printed, yours and mine.

## 1. The figures

find263.py: 104 different figures; two stand nowhere as they are and are right roundings (19.88 for
19.878; 20.445 for 20.4451), one more is a first-digits match (20.00 for 20.004). By hand, sentence by
sentence, all are the figures of your outputs. What is not right, or not of the kind the sentence names:

WRONG
- 'His "range of about 1.0" is the reach of his averages, from 1.05 below nought to 0.76 above': that reach
  is 1.81 (small263.out, M1). The figures -1.05 and +0.76 are right; the gloss is not (section 2).
- "It tried seven other ways of entering the table": my table of report 109 has eight beside the first.

RIGHT, BUT OF A KIND THE SENTENCE DOES NOT NAME
- "about two fifths of it", "two fifths more", "a fifth" (box); "0.40 ... 0.38 ... 0.22" (story): shares
  along his swing. The story names the kind; the box does not; neither gives the sizes (section 3).
- "once in sixteen tries": 19 of 300, for one of three sizes of wander (section 3).
- "0.09 with the calendar years picked afresh" (fold, The size): the half-width of 68 in 100; the spread of
  the same draws is 0.10 by mine and 0.115 by yours of the first look.
- "to 0.001 second once a constant is allowed" (fold): true of gamma Draconis. Eta Ursae Majoris leaves
  0.007 with a constant alone by mine (report 109), and your table4.out reaches 0.001 for it only with a
  yearly term of 0.019 let in besides.
- "within two or three hundredths of a second": the root mean square for the three stars (0.019 to 0.029);
  the greatest difference is 0.06.
- "it comes back to the 10th of April, where Chandler has it": his reduction made again has the 11th, his
  47 means the 13th, and he himself prints the 27th. Say whose April.
- "125 of 149" and "272 of 291": yours; mine are 126 and 271. One row either way, by the interpolation.

NOT HELD BY ME
- The paragraph on the pole's real wandering: no source named, none in the files (section 3).
- The searches of the web and the host that refuses (prior3.md): read, not tried.

THE BUILDER ASSERTS LESS THAN THE SENTENCE
- "What is left, a fifth, is no more than ... once in sixteen tries": asserted on "19 of 300" alone; the
  same sentence of my report has the 1 and the 117 beside it.
- "(Taking 20.00 ... next to nothing is left.)": asserted on the share 0.03; the same line of chandler4.out
  prints the size of what is left, 0.131.
- "is the reach of his averages ...": the two ends are asserted, not that their reach is "about 1.0".
- "That is what the early column and the short size would do": nothing is asserted.
- "most of a day before each star crossed": nothing is asserted (only g' = 0.965 for gamma Draconis).
- "where Chandler has it": the two days of chandler2.out are asserted, not his own date.
- The pole's real wandering: nothing can be asserted; say so in the builder.

## 2. The quotations, the typing, the later paper

quotes263.py: 20 passages between quotation marks; all 20 stand word for word in the record of the scans
or in my reports 107 and 109. Chandler's I read on the scan for reports 107 and 108 and found them so.
- "I have reduced them anew", "retaining Bessel's precession-constant, but employing Peters's nutation
  and Struve's aberration-constant": right; his sentence goes on after a comma to the proper motions.
- "for the maxima and minima fall at the same places for stars of different right-ascensions": the words
  are right. Their subject, where the page first gives them, is right (not the stars' parallax). Where
  "His own test" gives them again as "Chandler's reason for taking the swing to be in the latitude", it is
  not: his sentence begins "It is not an effect of stellar parallax, for". His reasons for the latitude are
  that sentence, the one before it (no chance arrangement of signs), and the season of the swing.
- "certainly shorter by about two months than it is at the present time": right (p. 85, right column).
  The sentence before it, read again now: the intervals "apparently give a period of 367 days", after
  "Either of these times may easily be a month in error". Your record has "dates" for "times".
- "Assuming the exactness of the constants of reduction" and "might lead us to distrust the above
  reasoning ... annual instrumental error": right, and rightly told as his own conditions.
- Mine: all six passages are as reports 107 and 109 have them. "mostly the aberration, by its constant and
  by the instant Busch reckoned it for" goes on in the report: "can, if the lines were taken in the day
  from noon"; the page has that condition in its fold of figures.

Your typing of his 47 means against mine of report 107 (small263.out, M1): 47 rows each; date, mean and
number the same in all 47.

The later paper (page 239 of the saved volume, read at 300 dots to the inch). It is in number 267. The
text above the table: "In this way were found the values of the observed semi-amplitude and time of
minimum in columns 6 and 7 of Table I." The table: "TABLE I. APPENDIX: PROVISIONAL DATA OF EARLIER
OBSERVATIONS". Its second row: Wanstead, 1727.8-31.2, "10 zenith-stars", ".50:", "1729 April 27", then 0,
1 and a number of the epoch that ends in a question mark. So "stands among the epochs of a later paper
of his" is right, and "on how the pole's motion had changed" is right (the text speaks of the period
"gradually lengthening"). Two things the row adds: he calls the data provisional, and he gives the
half-range as 0.50 with a colon after it. Your record says the row's end is too faint to read; at this size
it can be read.

## 3. Sentences that say more than the figures carry

"So the thing he saw is in the table." STANDS: his swing to 0.02 in each part, his 23 legible groups to
0.024, his 516 observations.

The shares (the box; "A size taken as known"; "What is left"; the fold). STAND AS SHARES; NOT ENOUGH.
The three parts add as arrows, and the shares are what each arrow adds along his swing. But the arrows are
longer than that and point elsewhere (small263.out, S1, S2; from your chandler4.out):

| part | cosine, sine | its own size | of his 0.384 | from his swing | share along it |
|---|---|---|---|---|---|
| the early column | +0.046, +0.305 | 0.308 | 0.80 | 61 degrees | 0.40 |
| the size, 20.148 | +0.171, -0.034 | 0.174 | 0.45 | 32 degrees | 0.38 |
| what is left | +0.141, -0.134 | 0.195 | 0.51 | 64 degrees | 0.22 |

With the column put right and nothing else, his swing is +0.313, -0.168: size 0.355, 0.92 of what it was,
greatest northward on 20 February in place of 11 April. So the early column hardly makes the swing smaller;
it moves it seven weeks. And what is left is not a fifth of his swing in size: it is half, standing two
months before it. "The fifth that is left is a yearly swing of a fifth of a second" is two fifths that
only happen to agree. The reader who is told "two fifths, two fifths, a fifth" will think four fifths of
the swing is gone. With the size at 20.004 what is left is 0.131 (a third of his, 85 degrees off), not
"next to nothing": next to nothing along his swing. With Draco's 19.902 it is 0.106.

The last two sentences of the box.
- "once in sixteen tries": 300 over 19 is 15.8. It is the tally for a zero that wanders from month to month
  as the six stars' own leftovers do. With a steady zero it is 1 of 300; with twice the wander 117 of 300
  (report 107). And I tried wandering by months only; the winters' means move by more between years than
  that allows. So the honest form is: once in three hundred, once in sixteen, or two times in five, as the
  zero stood still, wandered as the leftovers say, or twice as much.
- "So this table does not show the pole going round once a year in Bradley's time." STANDS, as "does not
  show". The page's own later words are the fair form and belong in the box too: "neither shows it nor
  rules it out".

"It cannot be told from nothing." STANDS WITH A CHANGE: by the middle tally only; say which.

"A column a day early." It says no more of Busch than report 109 allows, with one change and one care.
- The change: "Busch says that he enters it by Bessel's rule". His sentence on the rule for the argument
  stands at Table II (p. 7); of Table IV he says that "both the explanation and example in the Tab. Reg.
  are exactly to the same effect" (p. 9). "Says that his tables are entered by Bessel's rule" covers both.
- The care: the box has "which Busch reckoned for a moment most of a day before each star crossed". The
  part of a day is 0.966, 0.947 and 0.789 for gamma and beta Draconis and eta Ursae Majoris, and 0.330,
  0.337 and 0.460 for the other three (small263.out, S5, from my report 109): a third to a half of a day.
  And for four of the six the rule of entry is not tried on his table. The share of the column does not
  hang on that: it is his column against today's aberration at the crossing, for all six.
- "nothing more", two stars, "(two are tried)", no why: as report 109 has it.

"it comes back to the 10th of April, where Chandler has it." The figure stands; "where Chandler has it"
wants "where his reduction has it" (section 1).

"If the true size in the observations is smaller than the size taken off, each star keeps a remnant of its
own aberration, once a year." STANDS.

The pole's real wandering. Nothing in the files bears it, and nothing contradicts it; it is what any
handbook says. Two ways to keep it honest: say "by what I know of today's measurements, which I have not
held to a source here"; or lean on his own words, which you have on the scan (p. 85): the range in
Bradley's time is "apparently in the neighborhood of a second of arc, or considerably larger than that
shown by the best modern observations". Then "That is no larger than what is left here" should compare
like with like: what is left is 0.2 either way, 0.4 from end to end.

"His own test."
- It is fair to tell it and to call it the weakest thing on the page; the limits are told.
- "nearly opposite, not together": carried by the fits' own ranges. The three's term stands 2.6 and 2.9 of
  its ranges from nought; Draco's less the three's stands 6.0 and 4.3 of its ranges from nought; the three's
  phase is good to some 14 degrees (S4). With the one star and the nine March rows beside it, as you say.
- "That is what the early column and the short size would do, and not what a swing of the latitude would."
  THE FIRST HALF DOES NOT STAND. By the parts of my report 107 (S3):

| | Draco | the three | apart |
|---|---|---|---|
| found in his reduction | +0.498, +0.284 (20 April) | -0.331, -0.488 (15 November) | 154 degrees |
| made by the early column and 20.148 | +0.315, +0.367 (10 May) | -0.192, +0.117 (18 August) | 99 degrees |
| not made by them | +0.174, -0.087 | -0.153, -0.638 | |

  The two causes would set the groups about a hundred degrees apart and give the three a swing of 0.22.
  What is found is 154 degrees and a swing of 0.59 in the three, which stands 87 degrees from what the two
  causes make of it: they make next to none of it. So: a swing of the latitude would put the groups
  together; the two causes would put them a hundred degrees apart; they are found further apart still,
  and the three's swing is mostly something else. That is weaker than the sentence, and it is what the
  figures say.

## 4. Fairness to Chandler

Told as he gives them: his conditions (p. 78 and p. 84), the Kew series, the later paper.
Nothing is said of him that he does not say. "He concluded that in Bradley's time the pole went round
faster than it does now" is his "conclusion" in his own word: the period "was certainly shorter in
Bradley's, probably in the neighborhood of a year".
Wanting, one line each:
- His sentence of p. 84 that a yearly disturbance of the instrument "would act oppositely on the
  aberration of stars in opposite right-ascensions". It is the thought of "His own test", and he had it.
- That his two "more forcible" objections to an error of the instrument are the season of the swing
  and a dilemma about the pole's motion; the page says only that he "sets aside" Peters.
- His own range for the period: "between 350 and 380 days"; and "apparently", and "may easily be a month
  in error" of the Kew dates. The page has "he made the period 367 days" flat.
- "For this first paper": his words are "this preliminary paper", and it is the third and fourth of a
  series.
- That the later table is headed "provisional".

## 5. The picture

It shows what the caption and the alt text say: 47 dots from September 1727 to February 1731, larger for
more observations, between -1.05 and +0.76; a blue curve that goes to half a second below nought each
spring and a third above each autumn; a dashed curve a little smaller, about four weeks later (31 days by
your figures, S2).
The dashed curve is fairly named, for the size 20.148. The reader does need to be told that: with 20.004
it is 0.393 in size and 20 days after his swing, as large as the blue one (0.407); with 19.902, 0.434 and
13 days. The caption's "by my reckoning" should become "taking 20.15 for the size".
One thing the picture does to the eye: two curves a month apart look like nearly the same curve, and what
lies between them is the 0.195 that is left, half the size of either. A third curve for what is left
would show the reader the thing section 3 is about.

## 6. What I handed you wrong

- Report 107, on claim (a): '"One second" is the spread of his means (-1.05 to +0.76)'. That spread is
  1.81. His "about 1.0" is the range of the curve he drew through them; his later paper gives the half of
  it as .50 with a mark of doubt; a term fitted by least squares is 0.81 from end to end.
- Report 107, verdict: "two fifths is the short constant ..., two fifths the instant ..., one fifth is
  left". Right as shares along his swing, and I gave no sizes. The page's box is built on that sentence.

## Findings

1. REQUIRED. Give the sizes with the shares, in the box and in the story: the column's part 0.31, the
   size's 0.17, what is left 0.20, against his 0.38; with the column put right alone his swing is 0.36,
   seven weeks earlier. Change "(Taking 20.00 ... next to nothing is left.)": 0.13 is left, across his
   swing.
2. REQUIRED. "Once in sixteen" and "It cannot be told from nothing": give the three tallies (1, 19 and 117
   of 300), or say that it hangs on how far the zero wandered; and that the wander tried is by months.
3. REQUIRED. Change "That is what the early column and the short size would do": they would set the groups
   99 degrees apart and make 0.22 of the three's 0.59.
4. REQUIRED. Strike "is the reach of his averages" for his "range of about 1.0"; say that it is his own
   reading of the curve, 0.50 either way in his later table, against 0.41 by a fit.
5. REQUIRED. The box: not "most of a day before each star crossed" but "a third of a day to nearly a whole
   day, by the star".
6. REQUIRED. "His own test": give his words their subject (against parallax) and quote his sentence on
   stars in opposite right ascensions beside them.
7. SUGGESTED. "Where Chandler has it": "where his reduction has it"; he prints 27 April.
8. SUGGESTED. The pole's real wandering: mark it as general knowledge, or use his p. 85 sentence; compare
   0.4 from end to end with "a few tenths".
9. SUGGESTED. His own limits: 350 to 380 days; "apparently"; "a month in error"; "preliminary paper";
   "provisional" of the later table; that the first quotation breaks off at a comma.
10. SUGGESTED. The caption: "taking 20.15 for the size"; and a third curve for what is left.
11. SUGGESTED. "Busch says that he enters it by Bessel's rule": of his tables; the sentence stands at
    Table II.
12. SUGGESTED. The fold: eta Ursae Majoris's table to 0.007 with a constant alone; "two or three
    hundredths" is on the mean; name the kind of the 0.09; and give the shares a range (the size 20.148
    is good to 0.09 by the years, which is 0.12 in the share).
13. SUGGESTED. "How it was checked": eight other ways, not seven; "agree with its own" to a hundredth
    (your figures keep his two factors for the nodding, which I printed apart); my sentence's condition.
14. SUGGESTED. The record: "times" for "dates" on p. 85; the later paper is number 267, and its row can be
    read to the end.
15. SUGGESTED. The builder: assert the size beside each share, the three tallies, his own date beside
    yours, and g' for all six stars.
16. SUGGESTED. Tell his own printed averages for one of the three: tau Persei +1.09 in January 1728 and
    -0.59 in January 1729 (report 107, finding 9): the reader then sees the wandering zero in his numbers.

## What I did not check

- Whether anything was said after 1891 of the swing of 1729: your searches are yours.
- The pole's real wandering against a source.
- His pp. 79 to 82 and the rest of number 267; the parts of the later paper beyond the one page.
- Any new fit: the sizes and the 99 degrees are reckoned from printed parts (yours and mine of report
  107), whose designs differ a little (yours keep his two factors for the nodding in every variant).
- The share's range of 0.12 is my plain rule of three between your 20.148 and 20.004, not a draw.
- The page as a page: links, layout, the phone, the files it promises.

## Commands and files

Each program is run as: nice -n 15 python3 -I -B ~/night/check/s263/NAME.py (one at a time).

- text263.py DRAFT work/chandler.txt: the draft turned into plain text (kept in work/ only).
- find263.py -> out/find263.out: every figure of the page looked up in five groups of files.
- quotes263.py -> out/quotes263.out: every quoted passage looked up word for word.
- small263.py -> out/small263.out: M1 the two typings of the means; S1, S2 the sizes of the parts; S3 what
  the two causes make of the groups; S4 to S6 small counts.
- lookup263.py -> out/lookup263.out: every figure of this report looked up.
- start263.sha, start263.time: your fifteen files' fingerprints at my start.

## Closing checks

- Your fifteen files fingerprinted at my start (the draft, its source, builder, picture, plots.py and
  plots.json; chandler2, 3 and 4 with their outputs; the two records of the scans; prior3.md): all fifteen
  unchanged at the close. Thank you for holding them still.
- Files of yours that appeared since my start: two build scripts under ~/chandlerpage. I did not open them.
- Lookup: 166 figures in the report above "Commands"; none not found.
- Lines over 118 characters: 0. Characters outside ASCII: 0 in the report, programs and outputs. The sweep
  for harness paths, web addresses and identifiers: 0. The two words I avoid: 0 in the report, programs and
  outputs.
- The names pass: clean on rep/ and on my programs and outputs. On the whole folder it counts the one copy
  of your draft's text in work/, at the line of the box that holds one of the two words I avoid; that copy
  is your text and is not in rep/.
- rep/ holds 12 files: five programs, four outputs, the two start files and this report; no picture and no
  copy of the draft. work/ holds the draft's text and my crops of the later paper and of one line of p. 85.
- Nothing of mine is running.

Counts: REQUIRED 6, SUGGESTED 10. Finished 16:07 UTC, 16 December 2026.

FINISH 16 (REQUIRED 6, SUGGESTED 10)
