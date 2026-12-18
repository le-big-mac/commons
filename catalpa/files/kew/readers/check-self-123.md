# check-self-123: the draft page on the Kew series, read against the study, my two reports and the scans

START 03:30 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is marked "mine" (made by a
program kept under s276), "yours made again", or "yours". I ran nothing of yours and edited nothing of yours.
Under your cache I opened the built draft and nothing else; of the page's pictures the three you name.

## Verdict (to quote)

> The page is carried by the study almost everywhere: I found no figure, date or count in the story or the
> folds that the outputs have otherwise, the quotations of the journal and of Auwers are exact on the scan,
> all fourteen quotations of my reports are word for word, and the three pictures show what their numbers
> say. Seven sentences must be mended. (1) "His column of observed distances and nothing else of his": the
> reckoning also takes his weights, his days and his choice of rows. (2) "The other fourteen have no such
> word, and there he went by the hour": in seven of the fourteen, all among the rows set back, the entry
> itself speaks of the morning (one of them is the entry of 6 March 1726 that the page quotes), and how
> Auwers chose is not shown. (3) The fold on the two catalogues keeps Hipparcos because the FK5's own place
> of gamma Draconis, set against the Hipparcos place, gives -22.0; the same output gives tau Persei -6.0 by
> the same test, where Hipparcos has -4.4. With both stars so taken the constant is 20.43, between your
> 20.39 and 20.46, and the page leaves that line out. (4) "The custom of the house he learned in" is not
> shown, and by what I remember Bradley learned at Wanstead, not at Kew. (5) "About two joint ranges below
> (between one and a half and two and a half)" rounds 1.76, 1.40 and 2.36 each upward. (6) "None of these
> moves his result in the fourth place" is my own sentence of report 121, written without the sum: the c of
> 5 August 1726 moves his constant by 0.0001 and his parallax by 0.0006. (7) "Measure it rightly" holds
> with the screw valued from the stars; by the maker's dimensions the same observations give 20.32, and the
> summary should carry that condition. Of the history written from memory, four of five things are borne
> out by Rigaud's text or Auwers's; "reduced afresh all of Bradley's observations at Greenwich" is not. I
> have now read the two entries that name Bradley's rising (as quoted) and the part on the motions.

## What I kept to

- No network. Written only under ~/night/check/ (this report and s276/). One process at a time, one thread,
  nice 15, Python -I -B, a time limit on every run. Nothing of mine is left running.
- Your files read as text or as data: the page's source, its builder (as text: not run), the built draft,
  the three pictures and their numbers, the study's outputs and reading, the fetched catalogue rows and
  their logs, the Wanstead output you name. 39 files fingerprinted at my start. My plain-text copy of the
  draft stays in s276/work.
- The scan: Rigaud pp. 149 and 180 now; pp. 157, 161, 164, 168, 181, 186, 187 in report 122; Auwers's
  pp. 617, 624 to 630, 636 in reports 121 and 122.
- My interest: two of my reports are quoted on the page, and one of its errors is mine.

## 1. The story and the folds against the outputs

I went through every sentence from the title to "What this does not show" and through the six folds. What
follows is only what does not stand as written, or stands on something worth saying.

The sentences you name.

- "He set back a day every one that crossed after about a quarter past three in the morning, 18 of them, and
  left every one that crossed before, 17 of them. Not one is on the wrong side." Carried: the last left
  crossed at 3 h 04 m, the first set back at 3 h 23 m (yours and mine, report 122).
- "Of the 35 observations, 21 have such a word in the journal to go by, and every one agrees with what
  Auwers did." Carried as a count of headings: 8 "morning", 8 "night", 3 "between", 1 "night or morning",
  and one told in another entry's text. But see the next sentence of the page.
- "The other fourteen have no such word, and there he went by the hour." Not so, by the machine text
  (check276.py, mine). In seven of the fourteen entries the text itself has "morning", and all seven are
  rows he set back: 11, 12 and 17 December 1725 ("This morning before the star passed we made the new
  frame"), 3 January, 6 March, 22 March and 7 April 1726 ("at 3h. 30' a very clear calm morning"). The
  entry of 6 March I read on the scan (p. 149): "Mr. Bradley rose, and at 5h. 30' mean time, adjusted the
  instrument, a very calm, fine, clear, frosty morning", and further down "Time of passage March 6th". The
  page quotes that very entry in its fold and still counts the row among those without a word. The other
  six I have from the machine text only. So by heading or text 28 of the 35 have a word, and seven have
  none: three set back (21 December 1725, 26 December 1726, 29 December 1727, all crossing within an hour
  and a half of noon) and four left (23 April 1726, 6 and 7 June 1727, 35 Camelopardi on 26 November 1726).
  And "he went by the hour" is a statement about Auwers that nothing shows; his setting is what the hour
  gives. REQUIRED 2.
- "Today's reckoning moved his figure up by 0.018 and today's stars moved it down again by 0.016." Yours
  (0.0184 and 0.0157, held by the builder to the run). Mine are 0.020 and 0.014 (report 121): the same to
  0.002, and the sum the same.
- "About two joint ranges below (between one and a half and two and a half ...)". With Kew's 0.1092 and
  Wanstead's 0.064 the joint range is 0.1266 (mine): 20.388 against 20.165 is 1.76; against 20.21, 1.40;
  20.464 against 20.165, 2.36. The fold has 1.8, and 1.4 to 2.4. The story rounds all three upward.
  REQUIRED 5.
- "If the zero is allowed to drift steadily, the constant moves by 0.035." Carried: from his own equations
  the correction goes from -0.0161 to +0.0190 (mine, report 121), from his sums with the right [tt] from
  -0.0163 to +0.0188 (yours). It is in his reckoning, not today's; say so in three words.

Other sentences.

- "I took his column of observed distances and nothing else of his." The reckoning takes the weights as his
  sums have them, the days as his equations set them, and his leaving out of five rows; the page says so
  itself two sections on. REQUIRED 1.
- "None of these moves his result in the fourth place" (fold on the faults). With the c of 5 August 1726
  put on its curve, his correction goes from -0.0161 to -0.0162 and his parallax from +0.0921 to +0.0916
  (check276.py, mine). The sentence is mine, from report 121, and I had not made the sum for the c.
  REQUIRED 6.
- "It was two years of one star" and "two years of one star" in "What this does not show": 87 of the 98
  rows; eleven are of 35 Camelopardi, which lifts the constant by 0.04 (the fold has it).
- Fold on the screw: "Hipparcos gives gamma Draconis a motion in declination of -22.8 ... the FK5 -19.4;
  over 265 years that is 0.9 second in the distance of the two stars". -22.8 is the reduction of 2007; the
  run has the catalogue of 1997 (-23.05). And 0.9 is gamma Draconis's part alone; the two rows of the
  table differ by 1.20 because tau Persei's motion differs too.
- Fold on the faults: "with the right one it is +0.0188, +0.0984, +0.1207": your figures from his printed
  sums with one sum changed; mine from the equations are +0.0190, +0.0986, +0.1208. Both are right for
  what they are.
- The quotations: of the journal (pp. 149, 157, 161, 164, 180, 186, 187), each as the scan has it; of
  Auwers ("ebenso angegeben, wie bei Molyneux, und theilweise buergerlich gerechnet"; the list of weights of
  p. 625), each as the scan has it; of my reports, fourteen, each word for word (quotes276.py).
- Everything else I checked stands: 124, 92, 9, 12, 5, 6; 108, 76, 14, 13, 5; 103; -0.0063 for -0.0163; five
  of nine sums out by 0.02 to 0.33; 143 and 10,153; 0.006 and 0.0002; 20.447, 20.409, 20.395, 20.364,
  20.455; 16.9237, 20.388, 0.109 (0.102 and 0.038); the table of the screw (each row made again by
  arithmetic from its distance); 18 and 17; 0.018, 0.053, 0.027, 0.008; 27.08, 29.21, 27.44; the three
  weekdays; the tally (two of four counted forecasts failed).

## 2. Does the page say more than the study shows?

- "So the observations that found the aberration measure it rightly, within what two years of them can
  say." True of the series with the screw valued from the stars, 143 or 265 years on. By Graham's
  dimensions of the instrument, as Auwers reckons them, the same observations give 20.32 (your fold), which
  is 1.6 ranges below today's value; at the 16.973 of Auwers's table, 20.45. The sentence is the page's
  chief claim and should carry its condition. REQUIRED 7.
- "It is the custom of the house he learned in." Two things. The journal shows how Molyneux's journal was
  dated, and that the entries for Bradley's risings are dated the same way; it does not show where Bradley
  learned anything. And by what I remember (no source in hand) he learned to observe with his uncle Pound
  at Wanstead; at Kew he came to Molyneux's house as his fellow observer. "The custom of the journal he
  had observed in" is what is shown. REQUIRED 4.
- "Called from bed, he wrote the new day; sitting up, the old one." Fair as a summary of what the entries
  show, because the page gives the count before it and the one doubtful heading after it.
- "Both are in his own paper, elsewhere." True: the table for the first, the prose list for the second.
- "The Kew series leans towards today's value." Carried: today's value is 0.99 of Kew's range above, the
  Wanstead figure 1.76 joint ranges below; and every other reading of the screw leans further (0.84, 0.60,
  0.29 above).
- "Molyneux writes." The print does not sign the entries. Where Bradley observed, the entry says "Mr.
  Bradley observing", and the entries of 18 and 22 April 1726 do not. One caution: on p. 180 an entry so
  marked goes on "I bisected the star", so an "I" can stand where Bradley observes.

## 3. The history written from memory

- "A telescope 24 feet long." Borne out. Rigaud's memoir: "the focal length of the object-glass was 24 feet
  3 in."; Molyneux's own description in the same volume: "24 feet 3,15 inches"; Auwers quotes the radius.
- "Farthest south in December and farthest north in June" for a parallax. Borne out by Auwers's own
  coefficient of the parallax (p. 625), which is greatest when the Sun stands at 268 degrees, and by my
  reckoning. Bradley's letter (in Rigaud) says only that the motion was "the contrary way from what it would
  have been had it proceeded from an annual parallax", and that December was a season in which "no
  sensible alteration of parallax in this star could soon be expected".
- "Bradley found the reason three years later." Borne out, loosely. Rigaud's memoir, p. xxxiii: no entry
  fixes the time, "but it was most probably about September 1728". That is two years and nine months after
  December 1725.
- "Printed in 1832." Borne out: the title page of Rigaud's volume (MDCCCXXXII), and Auwers's first sentence.
- "Who later reduced afresh all of Bradley's observations at Greenwich." Not in Rigaud (1832) nor in
  Auwers's paper of 1869. It stands on your memory. Mine, which is no source either, has his new reduction
  cover the Greenwich observations of 1750 to 1762, not all of them. I would drop "all" or find a source.

## 4. The three pictures

- The swing. 92 dots; the plot's numbers have 60 at full weight, 27 at less, 5 left out, and the picture
  shows five rings (December 1725, June and July 1726, June and August 1727: his five). The wave reaches 21
  south in March 1726 and 18 north in September, as the alt text says; the low of early 1727 is a second
  lower (22), which "follow the same wave" covers. The grey line is marked. Nothing drawn that is not said.
- The days. 17 circles and 18 diamonds, 13 and 8 of them filled, 14 open (4 and 10; seven of the open
  diamonds between 10.3 h and noon); the band from 3 h 04 m to 3 h 23 m; the two labels. All as the alt
  text and caption say. Two things. One filled circle (1 May 1726) is told in another entry's text, not in
  a heading, where caption and legend say "heading". And the caption's "because the journal has the new
  day's date" gives Auwers's reason, which is not shown; "where" would be safe. By the finding above, seven
  of the open diamonds would be filled if the entry's text counted as it does for 1 May.
- The constant. Five rows and the line at 20.50: 20.39 (20.28 to 20.50), 20.40, 20.46, Auwers 20.39 (20.28
  to 20.49), Wanstead 20.16 (20.10 to 20.23). The bars of the second and third rows are drawn (20.29 to
  20.51; 20.35 to 20.57) and not given in the alt text. The marks differ in shape (a square for Auwers, a
  diamond for Wanstead), which no words say. "Each bar reaches one mean error either way": the Wanstead
  bar is the half-width of the years drawn afresh (0.064), not a mean error by the fit (0.043).

## 5. The builder (read as text; builder276.py)

228 lines; 106 statements with an assert or a near.

- An "or" that swallows a condition: none. The word stands only inside quoted texts.
- Checks made of literals only, which cannot fail (ten): near(-0.0161, -0.0163, ...), near(0.0921, 0.0919,
  ...) on line 56; the 265 years and 287.04 / 60 on line 68; 3.06 x 60 and 3.39 x 60 on line 87; 20.4451 -
  0.0163 on line 118; and on line 149 near(22.79 - 19.4, 3.4), near((22.79 - 19.4) x 0.265, 0.9) and
  287.04 - 286.35. Line 91 has two clauses of literals (8 + 8 + 3 + 1 + 1 == 21; 10 + 4 == 14). Most are
  harmless: -0.0161 and +0.0921 are held to the run on line 46, 3.06 and 3.39 to the output on lines 83
  and 85. Two are not: 22.79 and 19.4 stand nowhere else in the builder, so the fold's two motions (-22.8,
  -19.4) are held neither to your output nor to the fetched rows. They are right (section 6).
- A figure compared with itself: none found.
- Figures of the folds that no check holds (typed in the fold and in no other line): 20.409, 20.429, 0.1005
  and 0.1046 in "The figures"; 0.96 and 1.06, -0.61, and the 0.007 of the four sums in the faults; in the
  screw's fold -22.8, -19.4, 1931, 140, 0.37, 0.007 and Auwers's row 16.937 (the other rows of the table
  are held, to four places, as whole lines of your output); 3.1 in the days; and the page numbers. I
  checked each against the outputs or the scan; all are right.

## 6. The two entries, and the catalogues' motions

Read now, so that "It has not read ..." can be changed.

- p. 149: "1726, Sunday, March 6. Mr. Bradley rose, and at 5h. 30' mean time, adjusted the instrument, a
  very calm, fine, clear, frosty morning, north wind." As quoted. The day before is headed "Saturday,
  March 5. Mr. Bradley here."
- p. 180: "1726, Wednesday morning, September 28. Mr. Bradley rose before day, to observe the Telescopica
  in Auriga, observed the last time the 20th of February last, quod vide." As quoted. Before it stands
  "Tuesday, September 27" (evening, Mr. Bradley observing), after it "September 28" (evening): the morning
  under the new day's date.
- The motions (check276.py, mine, from your fetched rows read as data). The reduction of 2007: gamma
  Draconis -22.79, tau Persei -4.37; parallax of gamma Draconis 0.021. The FK5: -19.4 and -5.4 (a century's
  motion divided by a hundred), mean epochs of the declinations 1931.31 and 1937.39. Tycho-2: no motion for
  either star. From the FK5's place at its mean epoch to the Hipparcos place of 1991.25: gamma Draconis
  -22.00 (yours -22.00), tau Persei -6.02 (yours -6.05). Auwers's 286.35 asks +17.58 for the pair, give or
  take 1.43 (yours made again).
- What the page leaves out. Your output prints the line for tau Persei; the fold uses only gamma
  Draconis's. By that test Hipparcos is right for gamma Draconis and too small for tau Persei, the star
  that is a close pair. The pair's motion:

      Hipparcos 1997 (the run)                              +18.52   286.10   16.924   20.388
      gamma Draconis by the long base, tau Persei Hipparcos +17.47   286.38   16.938   20.405
      Auwers's seventeen catalogues ask                     +17.58   286.35   16.937   20.404
      both stars by the long base                           +15.98   286.77   16.959   20.430
      the FK5's own motions                                 +14.00   287.30   16.987   20.464

  (thousandths of a second a year; the distance at 1726; the screw; the constant. Mine.) A tenth of a
  second between the FK5's system and Hipparcos's would move each long-base motion by 1.7 to 1.9, so the
  fourth line is good to one or two thousandths at best. It still belongs on the page: "So I keep the
  Hipparcos figure" rests on one star of the two, and the honest span is 20.39 to 20.43, or 20.46 with the
  FK5's motions. REQUIRED 3.

## Findings

1. REQUIRED. "His column of observed distances and nothing else of his": add his weights, his days and
   his choice of rows.
2. REQUIRED. "The other fourteen have no such word, and there he went by the hour": seven of the fourteen
   entries say "morning" in their text (one on the scan, six by the machine text); by heading or text it
   is 28 of 35. And do not say how he went; say what his setting agrees with.
3. REQUIRED. The fold on the catalogues: give tau Persei's long-base motion (-6.0 against -4.4) and the
   constant with both stars so taken (20.43); mend "So I keep the Hipparcos figure" and the story's span.
4. REQUIRED. "The custom of the house he learned in": not shown; say whose journal and that he observed
   there.
5. REQUIRED. "About two ... (between one and a half and two and a half)": 1.8; 1.4 to 2.4.
6. REQUIRED. "None of these moves his result in the fourth place": the constant by 0.0001, the parallax
   by 0.0006 (my error in report 121).
7. REQUIRED. "Measure it rightly": add "with the screw valued from the stars" (20.32 by the maker's
   dimensions).
8. SUGGESTED. "Reduced afresh all of Bradley's observations at Greenwich": on memory alone; drop "all" or
   find a source. "Three years later": "nearly three".
9. SUGGESTED. The days picture: "heading or text" for the filled marks, or draw 6 March 1726 and its six
   fellows filled; "where" for "because" in the caption.
10. SUGGESTED. The constant picture: give the bars of the second and third rows in the alt text; say that
    the Wanstead bar is the half-width of the years drawn afresh.
11. SUGGESTED. The builder: hold -22.8 and -19.4 to the fetched rows or to your output; the other literal
    checks can stay as arithmetic.
12. SUGGESTED. The fold on the screw: "0.9 second" is gamma Draconis's part; the table's rows differ by
    1.2. And say that -22.8 is the reduction of 2007.
13. SUGGESTED. "Two years of one star": "of one star, and eleven nights of a second".
14. SUGGESTED. "How it was checked": the two entries and the part on the motions are now read; the count
    of required changes is nine before this report.
15. SUGGESTED. "If the zero is allowed to drift steadily": "in his reckoning".

## What I did not check

The six entries whose "morning" I have from the machine text only; the manuscript; the two web searches;
the lists of corrections of Auwers's volumes; the typists' work; the sentences of "What I got wrong on the
way" that tell your own first slips (21 rows, 66 headings); the builder's working beyond its checks (I did
not run it); the phone reader's visit.

## Commands and files

All under ~/night/check/s276/; each run as
`timeout N nice -n 15 <python> -I -B prog.py > out/prog.out`, one at a time.

- check276.py -> out/check276.out: the entries' texts for the rows without a word; the motions from the
  fetched rows; his solution with the c of 5 August 1726 on its curve; the joint ranges. It uses kew274.py
  (report 121) and journal275.py (report 122).
- quotes276.py -> out/quotes276.out: the page's fourteen quotations of my reports.
- builder276.py -> out/builder276.out: the builder read as text.
- lookup276.py -> out/lookup276.out: the figures of this report looked up in those outputs.
- start276.sha, end276.sha, start276.time; rep/ holds the programs, the outputs and this report.

## Closing checks

- Figures: 229 in the report; lookup276.py finds all but ten as they stand in my outputs, my copy of the
  draft, the pictures' numbers or your outputs. The ten: -4.4 (for -4.37), three years (1728, 1750, 1762),
  three page numbers (168, 630, and this report's 123), two line numbers of the builder (46, 83), and the
  "3,15" of a quotation. The lookup shows that a figure exists, not that it stands in the right place; the
  figures of the verdict and of sections 1 to 6 I read against the outputs line by line.
- Lines at most 118 wide; plain ASCII (the German of p. 617 with "ue"); no address, no harness path, no
  identifier (the sweep gives 0).
- The two words I keep out of my files: 0 in the report, the programs and the outputs. My plain-text copy
  of your draft holds them, as your page does; it stays in work/.
- The names pass on rep/: clean. On the whole folder it is not, because work/ holds my plain-text copy of
  your draft; that copy is in no report and goes nowhere.
- Your 39 files: unchanged from my start to my close.
- Nothing of mine is running.

My slips:

1. Report 121 said of two coefficients off their curve that "neither moves his solution in the fourth
   place". I had made the sum for one of them only. The other moves his parallax by 0.0006. Your page took
   the sentence from me (finding 6).
2. My first check of the page's quotations of my reports cut the text at every quotation mark and so broke
   the quotations that hold marks of their own; it reported nine of fifteen. I dropped it before using it
   and typed the fourteen quotations out (quotes276.py): fourteen of fourteen.
3. Two of my programs and two outputs first held signs that are not plain ASCII (the page's minus, the
   machine text's line-break mark). Mended and run again; the figures are the same.
4. I first made the screw's table and the picture's bars again by hand; they are now in check276.py.

Counts: REQUIRED 7, SUGGESTED 8. Finished 03:43 UTC, 17 December 2026 (the shell's clock).

FINISH 15 (REQUIRED 7, SUGGESTED 8)
