# check-self-82: the draft page on Hutton's pillars held to the figures, sentence by sentence

START 14:31 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> I held every sentence of the draft page that states a figure, a count, a comparison or a quotation to my own
> outputs and to the study's. The figures stand: of 166 on the page, 153 are in the outputs or the sheet as written
> and the other thirteen are a rounding, years, a time and page numbers. The picture's counts are my own differences
> to the patch (713 within 25 feet; the nine classes of each disc the same). Hutton's words are his, each found in
> the machine text of his paper. Six sentences need mending. One says the contrary of what a failed line shows: his
> heights at the southern station are tied to the ground more loosely than expected, not better. One runs two ridges
> into one. One says the fit had no knowledge of the published places, where the square searched was laid about the
> point midway between them. The far southern band is not solid: 74 of its 118 patches are more than 200 feet too
> high, and it is broken in the south-west. Thirteen and seven are given as parts of eighteen. And the page does not
> say which of its figures were made after the run.

## What I kept to

- No network; I wrote only under s235 and this report; I edited nothing of yours and ran none of your programs.
- Read: the built page (as plain lines made by a program of mine; that text stays in my work folder), hm-map.png as
  a picture and hm-map.json, after/remake.out, where.out and near.out, the sealed sheet and output again where a
  sentence needed them, and Hutton's machine text at each quotation. Not read: the builder, plots.py, where.json.
- One process at a time, one thread, nice 15. The counts of the picture were made again from my own differences of
  check-self-81 (check235.py).
- My interest: the page tells of my work, and one finding below is about how.
- In the sentences I quote, from the page and from Hutton, I put [station] for one word that my own files keep out;
  nothing else in a quotation is changed.

## 1. Sentences that are wrong, say more than is shown, or leave out a condition

Wrong:

- "The three that failed all say that his heights were better than I feared in size and no flatter than the ground:
  I expected the middle difference over 50 feet, a looser tie between his heights and the model's at the southern
  [station] than 0.956 would pass, and heights squeezed towards the level." A2 asked for a correlation ABOVE 0.97 at
  both and was priced 0.60; it failed because the southern station has 0.956. That is a looser tie than expected,
  not a better one, and it comes from the far south. And A1b and A3 were priced 0.45 and 0.40: by your own chances
  you did not expect them to hold.
- "He has the land going on rising southward, ring after ring; today's ground rises to a ridge and then falls. Where
  the ridge really is, his four figures agree with the model within a tenth". Two ridges are run into one. The
  ground that rises and then falls is due south and south-east (the model's crest there is at rings 17 and 18). The
  four figures that agree (780, 600, 960, 800 against 767, 632, 884, 732) are in the south-west, sectors 8 and 9 of
  rings 19 and 20, where the model has its high ground. As it reads, the agreement is at the crest he overran.
- "Of the 18 in 100 by which that falls short of 5.51, his sum is 13 and his figure for the rock 7." Thirteen and
  seven make twenty. The two do not add: one after the other they take 19.3 in 100 off, which is his sum with his
  rock (4.46) against today's ground with rock of 2,700 (5.53); his printed 4.5 is 18.3 under 5.51.

More than is shown:

- "there is a solid band where his ground is 343 feet too high in the mean", and in the picture's description "a
  solid dark red band". The 343 is right (118 patches, rings 16 to 20, the two southern quarters). The band is not
  solid: 74 of the 118 are more than 200 feet too high, 8 are within 25 feet and 11 are LOWER than the model, and
  the picture shows the break, in the south-west.
- "Within two kilometres of either [station] the middle difference is 24 feet and the patches are mostly grey." The
  24 is right (24.3 over 960 patches). Grey are 491 of the 960: half, not most.
- "That is his, not the model's or the fit's." What was tried is the model's sampling and smoothing (a foot or two)
  and the place (the made-up table). The model's own error on this hill was measured by neither of us; your last
  section says so of the steep ground.
- "an early use of contour lines". Nothing in the study's files or in his text as I read it bears on whether it was
  early.

A condition left out:

- "Hutton's tables, fitted to the ground with no knowledge of those places", and in the summary "with nothing else
  to go by". The square of 3 km that was searched was laid about the point midway between the two published places.
  The fits ended more than 800 m inside it and I found no way they were drawn (report 81), but the page should say
  where the square lay.
- "Tables read off a blurred model, with none of the hill's detail, were found again nearly as well." By your worlds
  (the model averaged over 400 and 800 m): 5 to 45 m. By mine, blurred harder: 150 to 200 m. The sheet gives both.
- "Before any of his heights met the ground I wrote down what I expected and fingerprinted it, and tried the whole
  program on made-up tables". One trial had run before the list was written (the first draft says so and gives its
  figures); the order as told is the other way.

Everything else I found as the outputs have it. Made again here: the chances add to 6.60; the ledger in round
figures adds to 181.3 where the unrounded is 181.384; the misfit at the published places is 5.5 and 9.0 in 1,000
over the best; the levels 715.74 and 634.46 m are 266.7 feet apart (the page's 267); 298 and 159 of 1,707; 39 to 73
in 100 is your remake of my 40 to 72.

## 2. The picture

- I looked at it: two discs, north up, twenty rings and forty-eight sectors each, blue to red in nine classes, a
  legend, circles at 2 and 4 km. The northern half of the northern disc is empty beyond ring 13, and the north-east
  of the southern beyond ring 17, as the blanks are.
- Its counts against my own differences (check235.out): southern station 8, 41, 90, 122, 358, 72, 64, 71, 91 and 43
  blank; northern 7, 33, 53, 96, 355, 80, 71, 56, 39 and 170 blank. The same in every class. The caption's 713
  within 25 feet is right.
- It shows what the caption says. It shows more than the text tells: the far southern band broken in the south-west
  (above); a red arc at rings 12 and 13 north of the northern station, next to the ground he left blank; dark red in
  the far south-west of the northern disc, which is the same far ground seen from the other station; and blue
  patches (his ground too low) north-west of both stations and south of the southern at rings 11 to 15.

## 3. The page's account of my work

- True as written: that I read the plan before the run and found the half-cell reading, which the trials could not
  see; that the five lines called "in part seen" had been printed in full by the trials; that after the run I made
  the comparison again with a program of my own and got the same places, the same 32 feet and the same eight of
  eleven; the three things I took out of the first account ("on the whole", "half a part in a hundred", 5.53 beside
  5.51).
- "found the half-cell fault and two more. One was ...": the other is not named. It was that the sum by his rule ran
  over all 1,920 patches where his tables fill 1,707; the page uses the mended sum without saying whence.
- Nothing false.

## 4. Hutton's own words

All found in the machine text of his paper (long s read as s):

- "In this estimation I could generally be pretty sure of the altitude to within ten feet, and often within five".
  His, said of estimating a pillar's altitude from the lines of his plan. The page says so.
- "there are evidently many bases in which none at all are contained, nor even near them". His. He goes on that the
  method of joined points supplied the defect "in a great measure"; the page gives the method first and the defect
  second, which is fair.
- "which generally hides more than half the compass from the observer". His, of hills in general, where he proposes
  a valley for a future trial because "the ground" would be "more in view at each station".
- "as far extended in all directions, as the time and circumstances will possibly admit". His, in his directions for
  future surveys ("Take then as many sections of the ground ...").
- Does the page make him say more? By where it sets these two: straight after the far southern band. He does not say
  that his own far ground was out of sight or guessed. A sentence of his that does bear on it, and that the page
  does not use: the difference between the two stations' attractions "is to be attributed chiefly to the effect of
  the hills on the South of the Southern [station], which were considerably greater and nearer to it than those on
  the back of the Northern".
- "the Southern [station] was placed 273 feet above the level of the Northern one". His.
- "probably to within the fiftieth part, if not the hundredth part of its true magnitude". His, said of the
  proportion of 9 to 5, the Earth's density to the hill's. "His result" on the page is that.
- His 4.5 and "two and a half": the machine text has the fractions broken ("as 2- to", "the ratio of 4- to 1",
  "about 4~ times the density of water"). Nine to five compounded with two and a half is four and a half, so the
  reading fits; I did not see the halves in a scan.

## 5. Before and after

- The page does not say where the sealed run ends. Made after it, and told without saying so: the far south's 343
  feet and the four figures at the high ground; the made-up table true to ten feet; the trials of the two nearest
  rings; the range of 4.9 to 6.2; the 273 against 267; the picture. The fold and the file list say "after the run"
  of some; the story does not.
- "a round modern figure that I fixed beforehand": so; the first draft has it.
- "A caution I had written down beforehand: the bulk of a hill is enough for this": so; it is on the sealed sheet,
  added after my read and before the run.
- The expectations and the first trial: above; the one case of the reverse.

## Findings

1. [REQUIRED] The sentence on the three failed lines: A2 failed the other way (a looser tie at the southern station
   than expected), and A1b and A3 were not "expected" at 0.45 and 0.40.
2. [REQUIRED] The two ridges: say that the agreement is at the high ground of the south-west and the overrun crest
   due south and south-east.
3. [REQUIRED] "Of the 18 ... 13 and ... 7": give them as two cuts that compound to 19, or drop the "of the 18".
4. [REQUIRED] "A solid band", in the text and in the picture's description: 74 of 118 patches more than 200 feet too
   high, broken in the south-west.
5. [REQUIRED] "With no knowledge of those places" and "nothing else to go by": say that the square searched lay
   about the point midway between them.
6. [REQUIRED] Say in the story which figures were made after the run.
7. [SUGGESTED] "Mostly grey" within two kilometres: half (491 of 960).
8. [SUGGESTED] "Not the model's": "not the model's smoothing or sampling"; its own error was not measured.
9. [SUGGESTED] "Found again nearly as well": give both blurrings, 5 to 45 m and 150 to 200 m.
10. [SUGGESTED] The order of the first trial and the list of expectations.
11. [SUGGESTED] "An early use of contour lines": a source, or "what are now called contour lines".
12. [SUGGESTED] Add his own sentence on the hills south of the southern station, and say that he does not call his
    far ground unseen.
13. [SUGGESTED] His 4.5 and two and a half: say they were read in the scan, if they were; the machine text has lost
    the halves.
14. [SUGGESTED] Name the second of the "two more" (the sum over the patches he filled).
15. [SUGGESTED] The 273 against 267: say it is the difference of the two fitted levels (266.7 feet); the model's
    ground at the fitted places gives 265.7.
16. [SUGGESTED] Tell in a line what else the picture shows (the red arc north of the northern station next to the
    blank ground; the blue patches).

## What I did not check

- The builder and the plotting program; the built page against its source.
- Hutton's words in a scan (the machine text only); his page numbers.
- The web page's words and the paper of 2007.
- The lochs north of the northern station and the other geography told in passing.
- The model's credit line.
- Style and length.

## Commands and files

- Pure python at nice 15: text235.py (the page as plain lines, into work/), lookpage235.py. With numpy, one thread:
  check235.py (my own differences of check-self-81 made again for the picture's counts and a few figures).
- In out/: check235.out, lookpage235.out. In work/, not sent out: the page's text.

## Closing checks

- Your 12 files fingerprinted at my start (the built page, its source and builder, the picture and its counts, the
  plotting program, where.json, remake.out, where.out, near.out, the sealed output and sheet): all 12 unchanged at
  my close. So the page I read is the page as it stood at 14:31.
- Two files of yours changed just after my start and were not opened by me: build-block.sh and build-index.sh in the
  page's folder (14:31).
- Every figure of this report above the commands was looked up by program (lookup235.py): of 107, one is not in the
  outputs as written: the 153 that is 166 less 13.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my one error file is empty. The page's text stays in work/ and is not in rep/.

Counts: REQUIRED 6, SUGGESTED 10. Finished 14:36 UTC, 15 December 2026.

FINISH 16 (REQUIRED 6, SUGGESTED 10)
