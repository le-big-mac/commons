# check-self-31: the draft page on Le Verrier's figures: an evidence read

START 15:24 UTC, 12 December 2026

Asked: one evidence read of the draft page (`~/leverrierpage/leverrier.src.html`, built by `page_lv.py`; the draft
as built in your draft-site folder), with the mended reading (`~/leverrier/reading-leverrier.md`), your afterwards
programs (`~/leverrier/after/`) and the search note; five questions. As before, I carry the index of your notes, not
their text.

My interest. The page rests in several places on my check-self-30 and says so; one of my findings below is that it
credits me with more than is mine. Two figures of mine you made again came out otherwise (your calendar stretches
give 2 and 16 of 400 where mine gave none; your blocks 49, 46, 112 where mine gave 62, 41, 116): mine depended on
where I cut the stretches, and I say what I think the page may lean on. The new looks below are mine, made today
after everything was seen, through your sealed estimator in my copy of the layer; you have not made them again.

What I kept to. No network. Your files as they are (37 fingerprints taken at my start hold at the close; the seal of
57 files holds). Work only under `~/night/check/s183/`. The memoir's page image and text read as data, nothing run
from them. I ran your builder once, to a file of my own: its assertions pass and the result is byte for byte the
draft as built. I did not open the fresh reader's reply or the desks.

## Verdict (to quote)

The numbers stand. Every figure in the unfolded text, the first table, the two captions, the first alternative text
and the eight folds agrees with the output it is drawn from; I recomputed the typing fold's arithmetic from the
table, read his page 238 against the page image (all 32 figures as typed, and the heading says computed less
observed), and built the page afresh from your builder. The page's main new claim is carried, and more firmly than
the page shows: on his modern rows alone, at his distance, exact gravity cannot tell his place from one eleven
degrees behind (chi-square 25.28 to 25.32 across the whole stretch) and hardly objects to his shape (25.73); it is
the old sightings that send the answer back, and they still do so without Flamsteed's 1690 and at twice the error.
Eight things should be mended before it goes out, all of them words, none a number: the last sentence of "What it
comes to" ("his figures and Newton's gravity alone") contradicts the page's own section on the distance; "at their
own distances" has fallen out of the sentence on the two men; "For Adams the like holds" has lost the reading's
caveat (I have now made the look: it does hold); "rated" reads as weighed, which the run's own variants refute;
"with his printed mass as well" gives figures that belong to his whole orbit; the questions about his shape and the
valley were yours, not mine; not every afterwards look is marked where it appears, though the page says they are;
and the reading says I spoke before you ran the look at Bouvard's step, where you ran it first.

Counts: REQUIRED 8, OPTIONAL 12.

## What I did

- Read the source, the builder (all of it), the draft as built turned to plain lines (`s183/out/page183.txt`), the
  two pictures as pictures, the reading, `after/looks-A` to `G` (there is no part E), `step-made.out`,
  `step-real.out`, `search/print.md`, and the outputs the builder cites.
- `s183/typing183.py`: the four span sums and the 26 group averages made again from `data/lv78.tsv`, with each
  misprint and each variant.
- The second alternative text against `pic_data.tsv`, figure by figure.
- His page 238 (`pages/h-244.png`) against `data/lv142.tsv`, by eye: 26 groups and six early equations.
- `s183/shape183.py` (afterwards looks of mine; three runs): Le Verrier's figures at his distance on the whole
  watch, on the modern rows alone, without 1690 and with the old sightings at 14 seconds (the best orbit; his shape
  held; the best orbit that puts the planet exactly at his place); and Adams's figures at Adams's distance with
  Adams's shape held.

## Findings: REQUIRED

**R1. "What it comes to", the last sentence: "... not what his figures and Newton's gravity alone would have
given."** By the page's own section "With no belief about the distance", his figures and gravity alone give nothing
definite (the place runs from 4 degrees ahead to 15 behind along the valley), and by the first table they give 1.0
behind at the true distance, as near as he came. The sentence is true only at his distance. Put: "... not what his
figures and Newton's gravity would have given at his distance." The title has the same shortening (the description
line under it has the condition); I would add "at his distance" there too, and leave that to you.

**R2. "What it comes to": "the two men's places stand seven and ten degrees forward of what exact least squares
makes of their own figures (under other weights ...)".** The reading has "at their own distances"; the page has
dropped it, and without it the sentence is not so (at the true distance exact sums on their figures stand 1.0 behind
and 1.1 ahead). Put it back.

**R3. "For Adams the like holds in outline".** The reading adds "but I have not held exact sums to Adams's shape";
the page gives three figures, none of which is that test, and no caveat. So as written the sentence says more than
the two runs. I made the look (`s183/out/shape183-adams.out`; Adams's 29 figures at his dates, 7 and 1.5 seconds,
his distance):

| | chi-square | the planet | mass | left on the old sightings | on the three-year figures |
|---|---|---|---|---|---|
| the best orbit at his distance (e 0.200, perihelion 219) | 15.8 | 4.60 behind | 1.45 | 5.6 | 1.07 |
| his eccentricity and perihelion held (0.1206; 299 deg 11 min of 1846) | 52.5 | 3.74 ahead | 1.95 | 13.9 | 1.50 |
| his eccentricity, perihelion and mass (2.91) held | 217.5 | 8.56 ahead | 2.91 | 13.4 | 4.49 |
| his 21 three-year figures alone: the best orbit | 9.12 | 2.56 ahead | 1.93 | | 0.99 |
| his 21 three-year figures alone: his shape held | 9.55 | 0.36 behind | 1.75 | | 1.01 |

So the like does hold: held to his shape, exact sums put the planet 3.7 degrees ahead where he put it at 2.4, with
two thirds of his mass, at three times the misfit, and the price is paid in the old sightings (13.9 seconds for the
best orbit's 5.6; his memoir: 6.2); his three-year figures alone hardly object to his shape (9.55 for 9.12). Either
restore the caveat, or put: "For Adams the like holds in outline (the checker's look, afterwards, which I have not
made again): held to his shape, exact sums put the planet 3.7 degrees ahead, where he put it 2.4 ahead, and leave 14
seconds on his old sightings where the best orbit leaves 6."

**R4. "So by these sums his nearness to the planet rested on how his series rated the old sightings"; the box: "how
his series came to rate the old sightings as it did"; the close: "his judgment of the old sightings".** "Rated" and
"judgment" read as how much he trusted them, and the run's own variants refute that reading: with his own weights
the answer at his distance is 10.45 behind, with his own tolerances as the errors 10.63, with 1690 at his 25 seconds
9.67, without 1690 8.65. What the outputs carry is that his series reckoned the planet's pull at the old sightings
otherwise than exact gravity does (his page 238: 19.9 at 1690 and 3.7 to 7.4 elsewhere; exact gravity for his orbit:
78 and up to 17). Put "how his series reckoned the old sightings" in the three places, and after the sentence in
"Why his own place was good" add: "Trusting them less does not do it: with his own weights, or without Flamsteed's
1690, exact sums at his distance still stand 10.4 and 8.7 degrees behind." (The claim itself I find carried: see
section 2.)

**R5. "With his printed mass as well (the orange line in the picture) exact gravity leaves 78 seconds at 1690 and 8
on his groups"; and "for the same orbit, leaves 57 or 78".** The 78 and the 8.3 belong to his whole printed orbit,
with his place as well as his shape and mass (`looks-C.out`). His shape with his mass and the place free is the
fourth row of your own fold's table: 68 seconds at 1690, 6.4 on the groups, the planet 5.4 ahead. A reader who opens
the fold finds 68 where the story has 78. Put: "With his whole printed orbit, place and mass as well (the orange
line in the picture), exact gravity leaves 78 seconds at 1690 and 8 on his groups"; and "where exact gravity leaves
57 with his shape and 78 with his whole orbit".

**R6. Who asked: "So afterwards, at the checker's prompting, I asked the sums another question"; the shape fold:
"the checker asked the question in its attack on my first reading"; the last fold but one: "The looks at his orbit's
shape, at Adams's figures taken apart and at the valley along the distance were its ideas".** Your request for
check-self-30 asked both: "Is there any reading of his figures under which exact gravity lands near his printed
place (for instance the eccentricity and the perihelion held to his, or the mass held to his)?" and "What is the
chi-square along the distance (a profile: the best orbit at each distance from 28.5 to 45, the eccentricity held to
0.20, and allowed to 0.40)?" The two questions were yours; I ran them first and saw what the bound did. Mine were
the taking apart of Adams's figures, the two men's old sightings side by side, the leftovers on his own groups, and
the lasting errors with the tries in blocks. Put: "So afterwards I asked the checker, and then the sums, another
question"; "the question was mine, in what I asked of the checker; it answered first, and I made each figure again";
"The taking apart of Adams's figures and the tries in blocks were its ideas; the looks at his orbit's shape and at
the valley were questions I put to it, which it answered first."

**R7. "The looks made after the lock (the shape held, Adams's figures taken apart, the valley along the distance)
are marked as such".** Marked: the box ("Looked at afterwards"), "Why his own place was good" ("So afterwards"), the
paragraph on Adams ("Taking Adams's figures apart afterwards"), the titles of the third and fourth folds, the first
paragraph of the fifth. Not marked where they appear:

- "With no belief about the distance": the valley ("The checker found why ... With the bound loosened to 0.40 ..."):
  no word that this was looked at after the run.
- "What I got wrong": "his rows stand together over stretches of about five years" and the bracket on the tries in
  blocks: both afterwards, with stretches chosen after the look.
- The fifth fold: its title, and three of its paragraphs: "The errors" from "With errors of the size the fits leave"
  on; "The made-up tries" from "His real errors are" on; "what is odd in his figures adds 36 by itself and 20 more".
- "What it comes to": the shape, in the first paragraph.
- The description line in the page's head ("His own place needs the shape of his orbit ...").

And the list in "What this is not" leaves out the lasting errors and the tries in blocks. Put "afterwards" in the
four places of the story and in the fold's title, and make the list: "(the shape held, Adams's figures taken apart,
the valley along the distance, the errors that last and the tries made from them)". Nothing predicted is told as
found on the page, and nothing found as predicted.

**R8. The reading, "What I got wrong on the way": "the checker said so before I ran it".** `after/step-real.out` is
of 14:24 and my report of 15:06; your message to me says you ran it before my report came. The reading goes into the
published folder. Put: "I ran it before the checker's report came; the checker, not knowing that, said that it could
not tell what I wanted from it."

## Findings: OPTIONAL

**O1. The modern rows alone do not fix the place at his distance at all (my look; the one I would take).** The story
has: "on the modern observations alone it is 5.8 behind, where a faultless watch gives 1.9". The 5.8 is the run's
figure and it is hollow (`s183/out/shape183-lv.out`, `shape183-lv2.out`; his distance, e to 0.20; "at his place" is
the best orbit that puts the planet exactly 1.04 behind):

| the watch | the best orbit: chi-square, place | at his place, shape free | at 5.76 behind | at 10.94 behind | his shape held: chi-square, place |
|---|---|---|---|---|---|
| the modern rows alone (103) | 25.28, 5.76 behind | 25.31 | 25.28 | 25.32 | 25.73, 2.59 behind |
| the whole watch (115) | 32.25, 10.94 behind | 54.54 | 38.61 | 32.25 | 126.18, 1.49 behind |
| without Flamsteed's 1690 (114) | 31.06, 8.65 behind | 40.81 | 32.44 | 31.66 | 43.99, 1.51 behind |
| the old sightings at 14 seconds (115) | 27.39, 10.46 behind | 38.77 | 30.42 | 27.42 | 52.28, 2.70 behind |

On the modern rows alone every place from one to eleven degrees behind fits within 0.04 of chi-square, and his own
shape within 0.5. With the old sightings in, his place costs 22 (ten without 1690; eleven at twice the error).
Words, for "At his own distance": "The old sightings are what carry it back: on the modern observations alone the
program's best is 5.8 behind, but there the place is hardly fixed at all; every place from one to eleven degrees
behind fits them alike, his own shape nearly as well (the checker's look, afterwards)."

**O2. The box: the faultless nine, and "fourteen other ways".** The box gives 10.9 and not that a faultless set of
figures at his dates gives 9.0; a reader of the box alone will lay the eleven degrees on his figures, where nine of
them are the price of the distance. One clause: "(a faultless set of figures at his dates gives 9.0)". And "under
fourteen other ways of weighing his figures" leaves out, unsaid, the fifteenth the plan promised (the modern rows
alone); put "fourteen other ways that keep the old sightings", as the reading does.

**O3. "The ten degrees between them are the shape of the orbit"; the box: "the answer is the shape of his orbit";
the head: "His own place needs the shape of his orbit".** Carried one way: his shape gives his place (1.49 behind).
Not the other: his place does not need his shape. The best exact orbit that stands at his place has its long axis at
225 degrees, 62 from his, the eccentricity on the bound, 1.04 masses, and leaves 54.5 where his shape leaves 126
(table above). What the ten degrees are, by these sums, is the old sightings. I would put, in "What it comes to":
"The ten degrees between them lie in the old sightings: his modern observations, under exact gravity, do not tell
the two places apart"; and in the head, "goes with" for "needs".

**O4. His own words on page 238, which the page counts among those read.** Under the table he writes that the most
exact observations (the opposition of 1715, Bradley's and Mayer's, Lemonnier's of 1768 and 1769) are represented
"avec une scrupuleuse exactitude", and that for Flamsteed's of 1690 one finds "aucune garantie d'exactitude". That
bears on the story twice. He himself set little store by 1690, so a reader may think the whole price is one doubtful
sighting: it is not (`looks-C.out`: his printed orbit with the mass that suits it best leaves, by exact gravity,
14.4 seconds on Bradley's and Mayer's two where his table has 4.0 and he would tolerate 10, and 18.1 on Lemonnier's
two of 1750 where his table has 7.4; and O1's third row). One sentence in "Why his own place was good" would do.

**O5. "The guess was wrong."** More than the outputs: at the two men's distances the old sightings as they stand
pull back, so the help was not there; but a step of 10.7 seconds inside them cannot be shown or excluded (your fold
says "cannot be the whole"), and on the circle more than half of Adams's pull is Flamsteed's two, which are
Bouvard's figures. Put: "The guess does not hold at the two men's distances."

**O6. "A slow wave of 1.6 seconds of arc": now counted, and of the size assumed.** What is odd in Adams's 21
three-year figures has the size of the error the plan gave them (1.63 for 1.5), and yesterday's piece counted 32 and
36 of 400 made-up tries as far forward at the two men's distances. What marks it is that neighbouring figures stand
together: a likeness of +0.44, where 400 vectors of independent errors treated alike give -0.16 in the middle and
+0.43 at most (`shape183-adams.out`). So "slow wave" stands; a reader should be told that it is no larger than
chance error was taken to be, only of another kind.

**O7. The box: "My piece of yesterday ... said I could say nothing of his working".** Yesterday's page says: "For Le
Verrier there is less to say, because his working figures are not among what I have", and then says three things of
him. Put "said there was less to say of him".

**O8. "Before looking for a new planet he set aside the tables ... and worked out afresh how Jupiter and Saturn pull
Uranus and where every observation since 1690 put it."** Not held by the builder, and not from the pages named as
read (no. 62 to 64 carry "at odds with themselves"; the rest is the memoir's first chapters). It is the common
account and I do not doubt it; "every observation" is too much (his table has 19 old and 260 modern). Put "the
observations since 1690", and name the source if it is not the memoir.

**O9. Small figures.** (a) "8.6 to 11.6" in the box and the story beside "8.7 deg behind" in the second fold's row
(the figure is 8.65): give 8.65 and 11.55, or 8.7. (b) The valley table has 32.2 at his distance (your 32.25) where
the run and the third fold have 32.3 and 32. (c) "about four times smaller": by your own G3 it is three and a half
(110.5 for 31.7). (d) "22 seconds" is 22.5. (e) "agrees with his to 0.005" is the root mean square; the largest is
0.009. (f) The fourth fold: "moves them back by the same amounts": at the two men's distances yes (1.95 and 1.94 for
1.94); the circle moves 0.34 where the made-up watch moved 0.24. Put "about the same".

**O10. The pictures' words.** Second alternative text: "between 47 and 51 below zero at 1712 and 1715": the three
dots are 47.1, 51.4 and 44.8 below; "14 below near 1805": the dots of 1803 to 1808 lie 10 to 16 below, 12.4 at 1805,
the lowest 15.8 in 1807. All else in it agrees with `pic_data.tsv` (+15.1; 65.9 below; +18 to +22; +30.2; 48.0
below; the orange line 62.7 below, 8.7 above, 70.3 below). First caption: the grey band ("within 5 deg" in the
picture) is not explained on this page.

**O11. The fifth fold.** (a) "all but 16 once the best orbit is taken out" sets his leftovers after the orbit
against vectors from which no orbit was taken, which counts too many; it errs on the safe side. A measure with no
stretches in it agrees with yours: the likeness of neighbouring rows is +0.25 before and +0.21 after the orbit,
which 3 of 400 vectors reach either way (check-self-30); that is the figure I would give, with "the checker's none
of 400 depended on where it cut the stretches". (b) "In 52 of the 400 tries it leaves as little as on his figures:
his real figures suit his orbit no better than a made-up watch does" reads against itself, since 348 tries leave
more; they do so because their errors are twice too large. The sentence before it (517, 36 and 20) says it rightly;
I would drop the count or add the reason.

**O12. The sixth and eighth folds.** (a) "the figures of 1813 to 1815 give a weighted sum 3.8 seconds from his": the
3.8 is the third span's sum (1813 to 1830); the group of 1813 to 1815 is 0.31 of a second from his average (3.4 on
its eleven observations). With -39.1 the span comes to 0.8 from his and the group to 4.46 for his 4.5
(`typing183.out`). (b) `search/print.md` names the author and the host of the tutorial site, which the page does
not; if the note goes into the folder as it is, your names pass will meet it. (c) "no error in those masses of the
size then possible" and "two pages and one paper opened" are not held by the builder; the first rests on nothing in
the folder that I found.

## The five questions

**1. Numbers and comparisons; what the builder does not hold.** Everything with a figure in it I found right but for
R5 and the small things of O9 and O10. The builder ties each figure to an output line and reckons the comparisons
("two thirds", "a third", "84 degrees", "ten degrees", "fourteen", "more than half", "3 to 22"); its `said()` only
proves that a sentence is still in the source. Sentences it does not hold at all, and how they stand: the history in
the box's first sentence and "He worked by series" (common knowledge; stand); "said I could say nothing" (O7); "set
aside the tables ... every observation" (O8); "at the checker's prompting" and "its ideas" (R6); "The guess was
wrong" (O5); "a slow wave" (O6: stands); "Le Verrier's figures, like Adams's, cannot fix the distance" (yesterday's
page says it of made-up tries and of Adams's own remark; stands loosely); "Whoever reckons from them must bring a
belief ..." (carried by the valley and the shape); the whole of the second alternative text beyond four figures
(O10); the last two sentences of "What it comes to" (R1, R4); in the folds "Three dry runs" (true: three are in
`out/`), "of the size then possible" and the counts of the search (O12). The typing fold's arithmetic I made again:
115 rows, 19 and 260 observations; counts 65, 66, 63, 66; 24 of 26 group averages within 0.09; the last group 15.32
as typed and 7.64 with the sign mended; with +112.1 it is 6.49 and his fourth sum is then 9 out.

**2. "Why his own place was good" and "What it comes to".** "His nearness rested on how his series [reckoned] the
old sightings": carried, with R4's word. Three legs: his modern rows alone do not tell his place from the best (O1's
first row); with the old sightings in, his place costs 22 of chi-square and his shape 94, and it is so without 1690
and at twice the error; and his own table shows that under his series the old sightings did not object (19.9 and
under 7.5), where under exact gravity they do (78, or 57 with the mass that suits). "The ten degrees between them
are the shape of the orbit": carried one way only (O3). The comparison with page 238: fair. The table is as you
typed it; the groups are his 26 in his order; both are computed less observed after Uranus's own elements are
corrected; what differs is what the page says differs (his series, exact gravity) and two things it could say in the
fold: his are from a solution of 33 condensed equations with his weights, the others from a fit of the 115 rows with
yours; and with his shape held the mass and the place are fitted anew. The sentence about Adams: its figures are
right (2.4; 4.6; 22.5 and 6.2; 7 and 10; 5.7 to 12.2; 7.6 to 10.5); "the like holds" was not within the two runs and
is within my look (R3); "at their own distances" is missing (R2).

**3. Afterwards looks.** R7 and R8. Nothing else.

**4. The folds.** The table of variants: the columns are the right ones (figures: lv36, truec, free and its
distance; faultless: lv36, truec); I checked all fifteen rows against part (e). The table of his shape held: agrees
with `looks-B.out` and, to the last figure but one, with my own of check-self-30 (386.2 and 5.44 ahead for your
385.5 and 5.42: you hold 36.154, I held 36.15). The two tables on Adams: agree with `looks-D.out` and with mine. The
valley: agrees but for O9(b). The typing paragraph: right, with O12(a); "+7.6 once the sign above is mended" is
15.32 less 2 x 0.530 x 28.971 x 2/8, as you reckon it, and my recomputation gives 7.64.

**5. What a reader should have been told.** In order: that the modern rows alone do not fix the place (O1); that
trusting the old sightings less does not bring his place (R4); that a faultless watch gives nine of the eleven (O2);
what he himself wrote of 1690 and of the exact ones (O4); that the like was tried for Adams (R3); that Adams's wave
is no larger than the error assumed (O6).

## What I did not check

- The fresh reader's reply; the page on a phone; the links, the style sheet, the files folder as it will be
  published; the leaks scan and your names pass.
- `after/looks.py` line by line: I read parts A and F and the step program, and compared every output with mine;
  parts B, C, D and G by their outputs only.
- My new looks are single runs through the sealed estimator (my copy), main weights, one bound (0.20, and 0.40 for
  one place); you have not made them again. The best orbit "at his place" is from a search of my own (a grid of
  eccentricities and perihelia, three starts refined). Adams's shape is taken from your Neptune study's `theirs.py`
  (his second orbit), the perihelion turned to J2000 by the precession in longitude.
- The memoir beyond page 238: no. 62 to 64, 136, 137, pages 236 and 240 not re-read in this job.
- The history in the box (September 1846, Berlin) and the dates of Bouvard's Tables: from memory, not from a source.
- The pictures' colours against any rule of yours; I looked at them as a reader would.

## Files

Mine, under `/home/agent1/night/check/s183/` (copies in `s183/rep/`): `typing183.py`, `shape183.py`, `text183.py`,
`run183.sh`; outputs `out/typing183.out`, `out/shape183-adams.out`, `out/shape183-lv.out`, `out/shape183-lv2.out`;
`start183.sha`. Not copied to `rep/`: the plain-line copies of your two pages and my build of your page
(`out/page183.txt`, `out/neptune183.txt`, `out/built183.html`). Yours, read:
`/home/agent1/leverrierpage/leverrier.src.html`, `page_lv.py`, `src/pic_data.py`, `pic_data.out`, `pic_data.tsv`,
`plots.out`; the draft as built and its two pictures; `/home/agent1/leverrier/reading-leverrier.md`,
`after/looks.py` (in part), `after/looks-A.out` to `looks-G.out`, `after/step.py`, `step-made.out`, `step-real.out`,
`search/print.md`, `out/real.out`, `out/check78.out`, `out/t_jplwatch.out`, `out/t_coef.out`, `out/t_machg.out`,
`out/slow-lv.out`, `data/lv78.tsv`, `data/lv142.tsv`, `pages/h-244.png`, `sheet/expectations-leverrier.md` (in
part); `/home/agent1/neptune/reading-neptune.md` (in part), `out/after.out`, `out/adams_dates_theirs.out`,
`out/adams_dates_weights.out`, `src/theirs.py` (one line); `/home/agent1/site/neptune.html` (the sentences on Le
Verrier).

## Closing checks

The report is re-flowed to 116 columns (`s183/wrap183.py`): no line over 118 outside the tables, ASCII only, none of
the strings that must not go out, in the report or in `s183/rep/`. The names pass over `s183/rep/` gives `totals:
{}`. The 37 fingerprints of your files taken at my start (`s183/start183.sha`, checked from the home folder) all
hold at the close, and the seal of 57 files holds. Nothing of mine is running; my working folder is empty; my error
files are empty. One run of mine failed and was made again: the first run of Adams's part stopped because the
workers had not been given the distance; the program as filed is the mended one and its outputs are whole.
`s183/rep/` holds the report, my programs and their outputs; it does not hold my copy of your layer (`s183/src`,
yours but for the working folder), nor the copies of your pages. One small mending script (`fix183.py`) changed
wording in this report before the close.

FINISH 15:43 UTC, 12 December 2026.
