# check-self-78: the draft page on Maskelyne held to the figures, sentence by sentence

START 12:10 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> I held every sentence of the draft page that states a figure, a count, a comparison or a quotation to my own
> outputs and to the study's. The figures stand: of 274 on the page, 270 are in the outputs, the sheet or the
> records as written and the other four are a rounding, a sum, a printed figure and a year. The six quotations from
> Maskelyne and those from Zach are in the texts as given. The two pictures show what their captions say. Ten
> sentences need mending. Three tell the order of things otherwise than it was, or leave it untold: the seventeen
> expectations were thirteen before the typing and four more before the run; the creeping-zero fit was fixed before
> the run, but in the sealed run it found nothing, and its 54.86 comes from the table changed afterwards; and the
> main text never says where the sealed run ends. Three state a count or a comparison wrongly. Three say of the
> checker what is not quite so. And "He never printed that computation" rests on Zach's word and on searches that
> opened none of Maskelyne's later papers.

## What I kept to

- No network; I wrote only under s231 and this report; I edited nothing of yours and ran none of your programs.
- Read: the built page (turned into plain lines by a program of mine; that text stays in my work folder), its source
  for the captions, img/plots.json, the two pictures as pictures; after/out/remake.out, after/out/zach-check.out,
  after/search-record.txt; the machine text of Zach's tables of 1812 at the lines the record names and by a search
  of words; the machine text of Maskelyne's paper at each quotation; two places of Zach's first volume; your run
  with the star moved (rehearse.out and .json). Not read: page_maskelyne.py, plots.py, remake.py.
- One process at a time, one thread, nice 15.
- My interest: the page tells of my work, and three of my findings below are about how it tells it.

## 1. Sentences that are wrong, say more than is shown, or leave out a condition

How: every line of the page read against the outputs; every figure looked up by program (lookpage231.out); the
counts made again (check231.out); the two station middles made again with my own replay (med231.out).

Wrong, or the order told otherwise than it was:

- "I typed all 335 twice, from two copies, and worked them out with today's star places, having first written down
  seventeen things I expected." And: "Before any of that I wrote down what I expected, line by line with a chance
  for each, and fingerprinted the list." The list fingerprinted before the typing (09:26) has thirteen lines,
  chances adding to 8.30. Four more (Z1, Z2, Z3, N1; 2.40) were added before the seal: after the typing, after Zach
  was found and after my read of the design. The page's fold says the first three were settled by the typing; it
  nowhere says four were added.
- "The 54.6 came from forty observations, a single one of each of ten stars at each hut, with the instrument facing
  west and again facing east." And: "one for each of his ten stars in each position". Ten stars facing west and ten
  facing east, six of them the same: fourteen stars. His own words for the east: "by single observations of as many
  stars; viz." and another list.
- "The half second between his two positions came from which single observations he happened to take." His two
  positions differ by 0.76 (54.18 and 54.94; he says 0.8, and the page's fold says 0.8). All the readings of the
  same stars give 54.18 and 54.41, which differ by 0.23. So half a second OF the 0.8 came from the choice, all of it
  facing east; a quarter is left.
- "A second fit, which I had set beside the first before the run, lets the zero creep at a steady rate. It finds a
  creep of 0.3 second in ten days, and then the difference of latitude is 54.86 (54.51 to 55.12)." The form of the
  fit was fixed before the run. The figures are from the table with the two readings moved, made after it. In the
  sealed run the same fit gave 54.14 (formal error 2.33) and a creep of +0.27 (error 0.98): nothing. As the sentence
  stands a reader takes 54.86 for a sealed result.
- "each of the nine figures there is inside its mark, the last two narrowly (the figure is 0.46 from Zach's where
  0.5 was the mark)". The last two in the table are Z1 and N1; N1 (about 0.01 where 0.05 was the mark) is not
  narrow. The narrow ones are M3b (0.41 where 0.5 was the mark) and Z1 (0.46).

More than is shown:

- "He never printed that computation." And: "The computation of the rest he did not print." What is shown: Zach
  wrote in 1814 that he never did; two searches found nothing; none of Maskelyne's later papers was opened
  (prior-search.txt says so). The page's own last section owns the papers at Cambridge. Say whose word it is.
- "two readings of one star are printed three turns of a screw away from where they belong". They are printed three
  turns and 4.7 seconds from where the star's other readings put them; where they belong is not known, as the page
  itself says further down ("a change, not quite a mend").
- "everything about it is in order". The page itself reports two things that are not: the nights hang together at
  about one in a hundred, and the creep.
- "the readings facing east rose by nearly as much". +0.37 against -0.48: three quarters as much.
- "That is why the ranges here come from drawing nights again, not single readings." The sheet fixed before the run
  that the wider of two ranges be given, by stars or by nights; the one by nights was the wider. It was not chosen
  because the nights were found to hang together, and the other was stars, not single readings.
- "So his reduction of 1775 ... agrees with a modern one to a tenth of a second" and "reduced them rightly".
  Fourteen of twenty to a tenth, seventeen within 0.3. Three do not come back: iota Draconis facing west (0.6 off,
  and it has one pairing only), alpha Cassiopeiae facing east (0.6), epsilon Ursae Majoris facing east (1.2). The
  page does not name them.

A condition left out:

- "The two typings read the same in all 335 observations." They differed in four star names, which you decided from
  both copies (the sheet says so).
- "Zach does not say what he allowed for beyond 'aberration et nutation'." His words are four: "la refraction,
  variation, aberration et nutation".
- "Star by star, mine less his goes as 0.82 times what the term does to that star (the error of that slope 0.28;
  over all forty 1.17, error 0.27)." The 0.82 is over the thirty-seven he does not mark; the sentence does not say
  so.
- "the reading I had settled on before the run, from the star's place alone". The sheet: "by the star's place and
  the gap between faces alone", that is, from readings seen.
- "Doing the same with today's star places, and his changes to the readings". Two of his changes (xi Draconis, 33
  Cygni), not his printed change to rho Cassiopeiae; the fold has it right.
- "For fourteen of them the match is within a tenth." By chance, tried as the 8.5 was tried, 4.5 of twenty would be
  (my count; extra230.out of check-self-77).

Everything else I found as the outputs have it. Among the things made again here: 61 of 62 between 50.5 and 55.7
(the lowest 50.52, the highest 55.67); the chances add to 10.70; 34, 39, 32 and 37 stars in the four blocks, with
74, 93, 68 and 100 observations; 0.41 and 0.46 from the two old figures; 11.08 and 12.18; three turns 124.69 and
4.71 over; the page offsets of the three scans; his zenith distances +0.32 and -0.35 from mine in the middle with
the term (the page: +0.30 and -0.35) and 0.00 and -0.01 without it (the page: within 0.04).

## 2. The two pictures

- The stars. I looked at it: two rows of dots, facing west and facing east, between 50.5 and 55.7 on a scale from 50
  to 58, and an arrow with "-75.7 (far off the picture)". Its numbers (plots.json) are the sealed run's star-by-star
  list: 61 inside and the one at -75.71. It shows what the caption and the text say. Its title says "Every star ...
  One does not": the one is one star in one position; the same star facing east is among the dots.
- The answers. Five rows: 54.6 with ticks at 54.2 and 55.0; 54.65; 53.57 with a bar from 52.85 to 54.36; 54.19 with
  a bar from 54.02 to 54.35; 54.86 with a bar from 54.51 to 55.12. All as the outputs have them, and the caption's
  "16th to 84th hundredth when the nights are drawn again" is what the three bars are (the last from 4,000 draws,
  the others from 20,000). It shows what the caption and the text say. Neither the picture nor its caption says that
  the two lowest rows were made after the run.

## 3. The page's account of my work

True as written: that I scored the sheet with a fit of my own (53.58 for 53.57, the same eight readings, the same
two lines); that I took the first reading apart on the three points named; that I found the creep with my own star
places, under every variant of them, and not hanging on one night or star; the three shufflings (0.008 and 0.012 are
mine) and the 0.036; the slopes between 0.8 and 1.4; that I read the typing of Zach's pages against the scan (pp.
689 and 690 figure by figure against your files; the six lines of p. 692 as your draft quoted them); the sizes of
what is left out.

Not so, or not quite:

- "A second copy of the model, which I keep as a checker and which sees only what I hand it". I work on the same
  machine and can open what I am not handed; I read the files you name where they lie and keep away from those you
  tell me not to open. I also carry the index of your notes. "Sees only what I hand it" is not what happens.
- "(the two agree to four thousandths of a second for every star)". What agreed to 0.004 was the CHANGE of each
  star's declination between any two dates, with your choice of terms put into my program. With my fuller reckoning
  the changes agree to 0.022; the places themselves differ by up to a quarter of a second for the fastest star. The
  sealed sheet says it rightly.
- "My checker tried forty-seven plain misprints on them by program and found none it would offer." One of the
  forty-seven ("N 2.39,2" and "N 2.37,9") puts the star's west arc and its collimation among the other stars', which
  Zach's change does not. I did not offer it as the reading because it wants three faults in one cell and runs the
  wrong way in time. "Found none it would offer" is my word, but a reader will take it for "none fits".
- "the checker's two reports": with this one there are three.

Not said, and I think owed: the rule for slips was worded by me (check-self-76 asked for "a whole revolution or a
whole division"), and I did not think of several turns either.

## 4. The sentence on Zach's tables of 1812

What the machine text holds, where the record says (lines 505 to 650 and 2165 to 2180), read whole by me:

- The nutation of his star tables is an ellipse with half-axes 9",6480 and 7",1822, and its formulas in right
  ascension and in declination have the Moon's node alone in them.
- The instruction: "on prendra dans quelque ephemeride astronomique le lieu du Soleil pour cet instant, s'il s'agit
  de l'Aberration, ou le lieu du noeud de la Lune, s'il est question de la Nutation."
- "la Nutation solaire de la Table XXV" is applied, with the lunar of Table XXIV, to the Sun's mean right ascension
  counted from the apparent equinox, in the passage on turning sidereal time into mean solar time.
- By my own search of words, a solar nutation is named at four places in the text (lines 2178, 2304, 32898 and the
  index at 33614), all of them Table XXV or its use for the Sun's right ascension.
- His first volume of 1814 cites the tables twice (for his clocks, and for the arguments of his own stars).

So the page's sentence says what the text says. Where it says more:

- "are plain about what they hold": it is the instruction in a machine reading of one copy; the tables themselves
  were not read. The fold says so; the main sentence does not.
- "only as one table": that rests on a search of a machine text by words. And the record names a supplement of 1813
  that was not opened; the page does not mention it.
- "which his book cites": for his own observations. Of Maskelyne's he names no tables. The page's next clause could
  say so.
- A thing the text gives and the page could use in place of "the constants in use in his day": his own constant of
  aberration there is 20",255, and his nutation 9",648. The second is the "18.6-year term taken 5 in 100 larger"
  that fitted his zenith distances nearly as well in my check-self-77.

## 5. Told as beforehand, looked at afterwards

- The seventeen (above): thirteen before the typing.
- The creeping-zero fit's figures (above): the form before, the figures after.
- The main text does not say where the sealed run ends. The last sealed figure it tells is the 54.23. Everything
  under "Zach had seen it", "Two answers", "Maskelyne's arithmetic, checked" beyond the seventeen found and the 8.5,
  and "Zach's half second" was made after the run: the moving of the two readings, the 54.19, the 54.86, the
  fourteen within a tenth, the two without the term, the west and east tens, his way made again, the slopes. The
  fold says "a look after the run" of the table's last column, and the file list says "everything made after the
  run"; the story itself does not.
- Zach's tables of 1812 were looked for after the term had been proposed, on my asking. The page tells them as if
  they stood beside the figures from the first.
- Not such a case: "I found that fourteen minutes after I had fixed my expectations, and said so before the run" is
  as the files have it (09:26 and 09:40; the sealed sheet's first paragraph).

## Findings

1. [REQUIRED] Thirteen expectations before the typing, four added before the run: say so where the seventeen are
   first named and where the list is said to be fingerprinted.
2. [REQUIRED] Say in the main text where the sealed run ends, once and plainly, before "Zach had seen it" or at "Two
   answers".
3. [REQUIRED] The creeping-zero fit: say that in the sealed run it found nothing (54.14, error 2.33) and that 54.86
   is from the table with the two readings moved.
4. [REQUIRED] "Ten stars": ten facing west and ten facing east, fourteen in all, in both places.
5. [REQUIRED] "The half second between his two positions": half a second of the 0.8.
6. [REQUIRED] "The last two narrowly": M3b and Z1.
7. [REQUIRED] "He never printed that computation" and "he did not print": by Zach's account of 1814, and none found
   by me.
8. [REQUIRED] "Sees only what I hand it": strike or say what is so.
9. [REQUIRED] "Agree to four thousandths": the change between dates, with your choice of terms; 0.022 with mine.
10. [REQUIRED] "Found none it would offer": say that one of the forty-seven fits the star's other readings better
    than Zach's change and why it is not offered.
11. [SUGGESTED] "Three turns of a screw away from where they belong": from where the star's other readings put them,
    and 4.7 seconds over.
12. [SUGGESTED] "Everything about it is in order": "at first sight", or strike.
13. [SUGGESTED] "Rose by nearly as much": give the figure, +0.37.
14. [SUGGESTED] "That is why the ranges here come from drawing nights again": the sheet's rule was the wider of the
    two.
15. [SUGGESTED] Name the three of his twenty figures that do not come back, beside "reduced them rightly" and "to a
    tenth".
16. [SUGGESTED] The typings: add the four star names.
17. [SUGGESTED] Zach's four words in full.
18. [SUGGESTED] "0.82": over the thirty-seven he does not mark.
19. [SUGGESTED] Rho Cassiopeiae: "the star's place and the gap between faces".
20. [SUGGESTED] "His changes to the readings": two of them.
21. [SUGGESTED] The chance of a match within a tenth: 4.5 of twenty.
22. [SUGGESTED] The sentence on the tables of 1812: "in a machine reading of one copy", "by a search of words", the
    supplement of 1813 unopened, and that the book cites them for his own observations; say they were looked for
    after the term was proposed.
23. [SUGGESTED] Use his own constants from that instruction (20",255 and 9",648) where the page speaks of the
    constants of his day.
24. [SUGGESTED] The second picture's caption: the two lowest rows were made after the run.
25. [SUGGESTED] "Two reports": three.
26. [SUGGESTED] Say that the rule for slips was the checker's wording and that neither thought of several turns.

## What I did not check

- The builder and the plotting program; the built page against its source beyond the two captions;
  maskelyne-open.html.
- Style, length, the page's reckoning of reading time.
- The sheet's figures on made-up tables (79 of 80; none of 80), which I take from the sheet.
- The scans again: I read Maskelyne's and Zach's words in the machine texts only, this time.
- The tables of 1812 beyond the two passages and a search of words; the supplement; Zach's first volume beyond the
  two citations.
- Whether the papers named in the search record say what the search's account says.

## Commands and files

- Pure python at nice 15: text231.py (the page as plain lines, into work/), check231.py, lookpage231.py. With numpy,
  one thread: med231.py (my replay of check-self-77, unchanged, for two station middles).
- In out/: check231.out, lookpage231.out, med231.out. In work/, not sent out: the page's text.

## Closing checks

- Your 14 files fingerprinted at my start (the built page, its source and builder, the two pictures and the plotting
  program, remake.py and its output, the search record, zach-check.out, the sealed output and sheet, the run with
  the star moved): all 14 unchanged at my close. So the page I read is the page as it stood at 12:09.
- Two files of yours changed just after my start and were not opened by me: build-block.sh and build-index.sh in the
  page's folder (12:11).
- Every figure of this report above the commands was looked up by program (lookup231.py): of 143, 5 are not in the
  outputs as written: two of Zach's constants quoted from his text, the 270 (274 less 4), and a line number of the
  machine text that my search of words gave.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my one error file is empty. The page's text stays in work/ and is not in rep/.

Counts: REQUIRED 10, SUGGESTED 16. Finished 12:19 UTC, 15 December 2026.

FINISH 26 (REQUIRED 10, SUGGESTED 16)
