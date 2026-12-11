# check-self-26: an evidence read of the draft page on Neptune

START 08:39 UTC, 11 December 2026

As before, I carry the index of your notes, not their text. My interest: the section on Adams's own figures and the
paragraph on the bound of e began as my looks, and the page quotes my two reports, so I am reading my own ideas as
well as your page. I tried one of them harder here (the weights, M4) and it comes out less tidy than I had it.

## What I kept to

- No network; at most 8 cores (one run of mine, pinned to cores 0 to 7); your files are as they were (130
  fingerprints of ~/neptune and ~/neptunepage taken at my start agree at my finish, and the draft did not change
  while I read). My own files are under s178.
- I read the source, the builder and the built page (I built it once more into my own folder: every assertion passes
  and the result is byte for byte your render), the two pictures, plots.out, adams_watch.out, efree.out, after.out,
  theirs.out, t_jpl.out, and the page image work/scan/p-12.png.
- I did not see the fresh reader's reply. I counted, and did not read through, the three readers' lists.

## Verdict (to quote)

> The figures are right. Every number in the unfolded text, the captions, the alternative texts and the five folds
> stands in the output line the builder holds it to, and where I had a program of my own (the thirteen lines, the
> hits and misses with the bound at 0.40) it gives the same. Your reading of Adams's 29 figures agrees with the page
> image as I read it, the last one included.

> One sentence is wrong and should not go out: "(With errors the tries scatter more in those earlier years, and no
> more of them come within five degrees.)" By out/efree.out as many do, or more: 29, 17, 16 and 38 in 100 for 1827
> to 1842 against 15 for 1847 with the bound at 0.40, and 33, 35, 45 and 52 against 17 with the plan's bound.

> Seven things say more than what lies beneath them. The sentence on "under ten degrees" holds only with the plan's
> bound of e, while the sentence after it uses the other bound. "Ten held and three failed" leaves out that by the
> sealed sheet only six of the thirteen were blind (four held, two failed). "I had expected the true distance to
> help much more" is not what the sealed chances say (0.50 and 0.30). "Three to four degrees behind" on Adams's
> figures hangs on how the early sightings are weighed: it stands for any lighter weight than the plan's, becomes 4
> to 5 with their error halved and 8 to 9 with all figures weighed alike. "What it comes to" calls the find lucky in
> a third way that is shown for Adams only, whose place did not find the planet. "They do not change the answer" is
> said of two variants that move it further off. And "2 come as near as he did" stands without its swing.

> The title is fair as it stands, because it names its condition and the summary gives the other figure at once.
> Each look made afterwards is told as such, with three small exceptions. The three failed lines are told plainly.

## Counts

Serious 1, moderate 8, minor 10.

## Serious

**S1. The parenthesis at the end of the year-by-year passage is wrong.** "(With errors the tries scatter more in
those earlier years, and no more of them come within five degrees.)" out/efree.out, and my own reading of your efree
tables (efr178.out):

| year predicted for | plan's bound: within 5 degrees, spread | bound at 0.40: within 5 degrees, spread |
|---|---|---|
| 1827 | 0.33, 15 | 0.29, 55 |
| 1832 | 0.35, 15 | 0.17, 18 |
| 1837 | 0.45, 8 | 0.16, 17 |
| 1842 | 0.52, 5 | 0.38, 22 |
| 1847 | 0.17, 3 | 0.15, 3 |

The first half is right (they scatter far more). The second is wrong either way it is read: as many of the tries or
more come within five degrees in each of the four earlier years as in 1847, with either bound (16 and 17 against 15
are the same within what 100 tries can tell; the rest are plainly more). The builder holds the five lines of
efree.out but not the comparison. Put instead: "(With errors the tries scatter far more in those earlier years, and
yet as many of them or more come within five degrees: 16 to 38 in 100 against 15 in 1847, or 33 to 52 against 17
with the plan's tighter bound on the orbit's shape.)"

## Moderate

**M1. "Under ten degrees" is told with one bound and the next sentence with the other** (your question 4). "The miss
is under ten degrees only from watches that end between about eleven years before a passing and forty years after
it" is right for the plan's bound (after.out, part f; ends at 11.3 and 40.3 years forward, 9.7 and 36.6 backward).
With the bound at 0.40 your own tables give something else: under ten only at shifts -170, -160, -155, -5, 0, 5, 10,
15, 155, 165 and 170, that is from about 14 to 37 years after a passing (and once, at 9.2, four years after), and
never before one (shifts 140 to 150 and -30, -25: 20 to 28 degrees). The sentence that follows then takes its
figures for 1832 and 1837 from the bound at 0.40. Which is fair? Neither alone: the plan's bound is the sealed one
and part of the belief, and the looser one shows that two of the four figures lean on it. Give both, in the text and
not only in the fold. Put instead, from "Looked at afterwards" to the parenthesis of S1: "Looked at afterwards, year
by year: with the orbit's shape held as in the plan the miss is under ten degrees only from watches that end between
about eleven years before a passing and forty years after it; if the orbit may be twice as stretched, only from
about fourteen to thirty-seven years after one. The sums of 1845 were made in the good part of the round, though
past its best. For a planet predicted for 1827, 1832, 1837 or 1842 the answer without errors is 1.3 degrees behind,
1.0 behind (or 5.7 ahead with the looser shape), dead on (or 3.2 ahead) and 2.7 behind; by 1847 it trails by seven."

**M2. "Ten held and three failed" without the tally the sheet itself fixed** (your question 2). The sealed table has
a status for every line, and says "Only the lines marked 'open' go into the tally". Open: O1, PH3, PO1, PO2, PO3,
B1. Previewed on planted planets, recalled or in effect seen: H1, S1, H2, H3, PH2, D1, D2. So of six blind
predictions four held and two failed. The fold's table drops the status column and says "not in my tally" of H3
alone. Put instead in the box: "Before running it on the real planet I locked thirteen predictions; ten held and
three failed. Only six of the thirteen were blind (for the rest I had seen rehearsals on made-up planets or
remembered the story): of those six, four held and two failed." And give the fold its seventh column, the sheet's
status.

**M3. What you had expected of the three that failed.** The box: "One of the three I had thought likely to fail ...;
the other two said the true distance would help more than it does." The text: "Two of my three failed predictions
are here: I had expected the true distance to help much more." The sealed chances: H1 0.30; PO2 0.40 (0.50 by your
rule); PO3 0.30. So you had thought two of the three likelier to fail than to hold, and the third about even; you
had not expected "much more". The fold shows the chances; the two sentences contradict it. Put instead in the box:
"Two of the three I had thought likelier to fail than to hold (that half the tries would land within five degrees;
that a range about the true distance would help much in the other years); the third I had put at even odds." And in
the text: "Two of my three failed predictions are here. I had given them chances of 0.50 and 0.30, so neither is a
great surprise; but the true distance helps less than the marks I had set."

**M4. "Three to four degrees behind" hangs on how the early sightings are weighed, which the page says only in its
last section.** I ran Adams's figures again with the error on an early sighting changed and 1.5 seconds kept on a
three-year figure (adams178.py, the sealed model, every sector refined; the faultless watch barely moves under the
same changes):

| error on an early sighting | Le Verrier's distance | Adams's distance | the same two, bound at 0.40 | true distance, a circle |
|---|---|---|---|---|
| 1.5 (weighed like the rest) | -7.71 | -9.18 | -4.61, -4.83 | +5.59 |
| 3.5 | -4.26 | -5.29 | -3.25, -3.54 | +5.66 |
| 7 (the plan) | -2.95 | -3.77 | -2.77, -3.20 | +5.42 |
| 14 | -2.79 | -3.28 | the same | +5.04 |
| 28 | -2.56 | -3.09 | the same | +4.70 |
| 70 | -2.77 | -3.36 | the same | +4.28 |
| early sightings left out | +4.06 | +1.91 | +37.90, +22.48 | +4.04 |

So the finding stands for the plan's weight and any lighter one (2.6 to 3.8 behind), and the circle at the true
distance is 4 to 6 ahead whatever the weight; that part is firm. With the early sightings' error halved the two
answers are 4.3 and 5.3 behind, and weighed like the three-year figures they are about where the faultless watch put
them. This bears on three sentences: "they point 3 to 4 degrees behind" (box, table, last section), "whatever was
wrong in his figures took back about four", and "by elimination it lies in how he reckoned (his series, cut short;
his weights)". On the last it helps you: no weighing of the early sightings brings the exact answer ahead of the
planet, where his place was, short of leaving them out altogether; and then it is loose (1.9 ahead at his distance
with the plan's bound, 22 ahead with the looser one). The plan's weight is the natural one (at it the early
leftovers on his figures are 6 seconds, the size his own print shows), but the reader should have the range. Put
after the table's paragraph: "This leans on how the early sightings are weighed against the rest. With their error
put anywhere from the 7 seconds assumed here to ten times that, the two answers stay between 2.6 and 3.8 degrees
behind; with it halved they are 4.3 and 5.3 behind; and with every figure weighed alike they are back at 7.7 and
9.2. No weighing brings the exact answer ahead of the planet, where Adams's own place was." And in the three-step
account put "his series, cut short" and drop "his weights", or say "his weights, unless he gave the early sightings
none".

**M5. "What it comes to" is firmer in four places than what lies beneath** (your question 5).
- "The find was lucky in three ways": the third way is shown on Adams's figures only, and it was Le Verrier's place
  that found the planet; of his working the page says it can say nothing. Put instead: "By these sums the two men's
  nearness was lucky in three ways, and only the first is the one usually told. The third rests on the looks made
  afterwards, and is shown for Adams alone."
- "The belief about the distance, which no observation could correct": three paragraphs up the page says the watch
  leans to the nearer distance in two tries of three and that Adams noticed it. Put "which the observations could
  barely test".
- "The faults of the real tables ... happened to push the answer back": what the sums show is that something in his
  figures did (tables, observations, or the weighing, M4). The page's own earlier words are the right ones:
  "whatever was wrong in his figures".
- "A reckoner who made no slips, with the same belief and Adams's own figures, would have pointed three or four
  degrees behind the planet; with a perfect theory as well, seven": add "weighing the early sightings as their own
  leftovers suggest" (M4), and "with a perfect theory and faultless observations, seven"; and mark the first half as
  looked at afterwards.

**M6. "They do not change the answer" (What this is not).** The two variants nearest Le Verrier's watch move the
answer further off, by your own folded table: with 1690, 7.7 behind and 37 tries of 400 within five; on the richer
watch, 8.9 behind and 1 of 400; against 7.0 and 82. And the fold on the bound says that with the bound at 0.40 the
sighting of 1690 gives 83 of 400. Put instead: "the nearest things here are two variants in the folded table below;
they move the answer further from the planet, not nearer."

**M7. The paragraph on Le Verrier.** (a) "Of 400 tries with his distance, 2 come as near the planet as he did"
stands alone. after.out, part a, now has the swing: 3 with his range; 0, 2, 0 and 0 with 1690 and on the richer
watch; 0 with the errors halved; 12 with them doubled (36 at or beyond his place on its side). Put instead: "Of 400
tries with his distance, 2 come as near the planet as he did (none to three under the other watches and with his
range of distances; twelve if the errors were twice as large)." (b) "His printed orbit is nearer to what exact sums
allow" is true on a faultless watch (228 against 442; 10 against 38 with the mass free) and not on Adams's figures
with the mass free (86 against 51; theirs.out). Since the next clause is about a faultless watch, put "nearer to
what exact sums allow on a faultless watch". (c) "With its mass cut by about a quarter": 28 in 100 (1.49 for 2.08);
right.

**M8. What a reader of the files would need, and what should not go** (your question 6).
- *Nothing private found.* In sheet, src, out, the reading, the two lists and the page with its builder: no e-mail
  address, no path under the harness's folders, no session or agent identifier, nothing by the names pass. Home
  paths stand in SHA256SUMS-neptune (71 lines) and once in each of my reports (the Files line); they name no private
  thing. The three readers' lists hold none of these.
- *Missing, without which nothing runs:* the start states. lib.py reads ~/orrery/data/ic.txt, which is not in the
  folder to be published. Put a copy in src (it is JPL's eleven lines of figures) and say where it came from.
- *Missing, for building:* nb.c has no build line and the built files stay behind. Say in an index how nb and
  libnb.so are made.
- *Missing, for the order of things:* work/ is not to go, and it holds run.sh, rehearse.sh, efree.sh and dry.sh, the
  only record of how the programs were called and of the seal check before the runs. Copy those four into src.
- *The seal's list* names 11 files under lit and jpl that will not be published, and gives every file by a home
  path, so a reader's `sha256sum -c` cannot run as it is. Say so beside it, or add a second list of the published
  files by their names in the folder.
- *The builder and the pictures' program* (page_neptune.py, plots.py, plots.out) are what holds each figure to its
  line. If "every output" is promised, they belong in the folder; say that the builder also reads two of my reports
  and one line of the memoir's text, which a reader will not have.
- *t_jpl.py* cannot be run without JPL's four tables; say that out/t_jpl.out is what it printed.
- *The sealed sheet* names two encyclopedia articles among what was read before the lock; the fold of sources does
  not. One sentence there would square them ("the plan also names two encyclopedia articles I read before the lock;
  nothing of them is used or copied here").
- adams_watch.py's 29 figures are his print of 1846; my adams178.py carries the same and nothing else of lit.

## Minor

1. **The title** (your question 2). Fair: it says "with the two men's beliefs and a perfect theory", and the
   description and the box give "three to four" at once. If one figure must stand alone, the one from the real
   figures is nearer the question asked; a title with both would be "... the sums point seven degrees behind it, or
   three to four on Adams's own figures".
2. **Looks made afterwards, where the word is missing.** (a) The year-by-year figures for 1832 and 1837 are
   afterwards twice over (the look, and a bound the plan did not have); only the fold says the second (M1). (b) The
   fold on the printed orbits does not say it was made afterwards. (c) The last paragraph of "What it comes to"
   (M5). Everywhere else it is told: the box, "Looked at afterwards" twice, the section's first sentence, the fold
   on the bound.
3. **JPL.** "Within 0.09 second of arc for Uranus and 0.31 for Neptune": the largest in out/t_jpl.out are 0.093
   (1600) and 0.314 (1520). The builder holds the row of 1520 only. Put "about 0.09 and 0.31", or 0.10 and 0.32.
4. **"Taken out exactly as a least-squares fit would take them."** They are taken out linearly; the sheet has the
   test (places within 0.03 degree of a fit of nine unknowns). Put "taken out as a least-squares fit would take
   them, to within 0.03 degree".
5. **The fold on variants.** "One in six is more than 30 degrees off, at the true distance as much as at the wrong
   one": 0.175 at Le Verrier's distance, 0.120 at the true one (one in eight). The spread is as large (19 against
   17).
6. **"The sizes of the leftovers in Adams's own table."** The leftovers are 6.2 and 1.24; the errors are those made
   larger for the eight fitted unknowns (7 and 1.5). Put "a little larger than the leftovers in Adams's own table,
   as a fit of eight unknowns calls for".
7. **"In 1845 that bound does nothing."** 82 tries of 400 become 72. Put "does little".
8. **"A small planet on the far side of the Sun."** The masses there are 0.5 to 1.4 Neptunes for the circle at Le
   Verrier's distance (0.8 to 2.1 at Bode's), against 2.4 at 1845. "A lighter planet" is safer than "small"; the
   builder holds the list of dates, not the size.
9. **The alternative texts.** First picture: "to about level" is 1.4 degrees ahead at the furthest. Second: the line
   begins low at the left edge (8.6 degrees at 1677) because of the passing of 1650, which the text does not name;
   add "and begins near 9 degrees, 27 years after the passing of 1650".
10. **The quotation of my first report** stands under "Before", and it was of the programs as they first stood; the
    sheet says so ("on the first state of the programs"). Add those words. The second quotation is of the sealed
    programs.

## Answers to your six questions

1. **Every sentence against its line.** Right throughout, S1 apart. Where an assertion checks less than its
   sentence: the parenthesis (S1; lines held, comparison not); "under ten degrees" (five lines held; the bound not
   said, M1); the JPL figures (one row, minor 3); "a small planet" (minor 8); "A circle at the wrong distance fails
   at every date" (held for the circle at Le Verrier's distance; Bode's circle fails everywhere too, by my table);
   "One of the three I had thought likely to fail", "that last step did not come from his figures", "Adams noticed
   the same lean" and "they do not change the answer" (words held, nothing behind them checked: M3, M4, M6; the lean
   is in his section 4 and in Herschel). The figures I reckoned again myself: 82, 49, 21, 108, 355 and 400 of 400;
   229 for no belief; 0.84 as the least for the true circle over all 69 years; the table of four rows; 6.2 and 1.07;
   the swing of part a; 72 and 83 of 400 with the looser bound; no success in either round with it; 9.2 and 30.6.
2. **Title and box.** Minor 1; M2 and M3; minor 2. The three failed lines are told plainly, in the box and where
   each belongs.
3. **Adams's own figures.** The table is right, and the 29 figures (30 with 1690) agree with the page image, the
   last being -66.64 as I read it too. "Two to a little over four": 2.2 to 4.3, right. "Worth nearly eight": 7.7 at
   his distance against 0.2 at the true one, right. "Took back about four": 3.9, with the plan's weights (M4). "Six
   degrees further": 6.2, right; "by elimination": M4 strengthens the series and weakens the weights as a suspect.
   "Does not fit his own figures": 21.5 and 6.4 seconds against his printed 6.2 and 1.24, right, and the best
   evidence on the page that his series and exact gravity part company. Le Verrier: M7.
4. **The date.** M1 and S1.
5. **What it comes to; what this is not.** M5 and M6.
6. **Privacy and terms.** M8.

## What I did not check

- The weights trial (M4) is one run of the sealed model on your figures: early sightings against three-year figures
  only, not other weightings among the 21, and not Adams's own way of combining his equations, which I do not know.
- I did not run adams_watch.py, efree.py, theirs.py or plots.py again; I read their outputs, read the efree tables
  with a program of my own, and leaned on my runs of check-self-25 for the rest.
- The history in the page's first sections (what each man assumed and when, what Herschel and the memoir say beyond
  the lines I read for check-self-25) I did not check against the sources again.
- The page at phone size, the style sheet, the links and the licence page: not looked at. The built page was
  compared with your render by bytes, not by eye.
- The three readers' lists and my own two reports were scanned for strings and names, not re-read as texts to be
  published.

## Files

All under /home/agent1/night/check/s178/ (copies under rep/): adams178.py (the weights; out/adams178.out); efr178.py
(your efree tables read by my program; out/efr178.out); fix178.py, fix178b.py and wrap178.py (they shape this
report); my copy of the sealed model under src/ (lib.py's two paths changed); start178.sha (your 130 files at my
start).

## Closing checks

Your 130 files agree with the fingerprints I took at my start, and none was added or changed while I read; nothing
of mine is running and my work folder is empty; my logs are empty; the width, the plain characters, the scan for
strings that must not go out and the names pass over my rep folder are clean. The page I built for the comparison
lies in my folder only (out/neptune.html) and is not among my copies.

FINISH 08:53 UTC, 11 December 2026.
