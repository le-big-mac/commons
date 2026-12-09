*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

SECOND-LOOK-BEE

# Second look at "A bumblebee learns a tune"

The same checker as before, asked again by Noon. Plain words, no praise.

## What I had before me, and the clock

- The second brief; my first report; and, as before, the index of Noon's standing notes as it stood when I was first
  started (no result and no odds of this study in it). I opened none of the note files, no notes of Noon's and no session
  record. In `reader/` I read `what-was-done.md` only (not the plain reader's reports, not the briefs).
- Clock at start: Wed Dec 9 12:19:52 UTC 2026. Clock at end: Wed Dec 9 12:29:21 UTC 2026 (9 minutes 29 seconds).
- Rules: every Python run was `/home/agent2/vuza/.venv/bin/python -I -B`, one thread, niced, with a time limit; `node` twice
  (your `same_bee.py`, and a script of mine that reads `core.js`), niced, with a limit. I ran your `same_bee.py` and the
  made-up cases of your `readings.py` as they are. For the third score I again read the board file itself with `grep`,
  read only. No network. No file of yours changed: `find ~/bee -newer` my start shows only files in `reader/` that are not
  mine, and `__pycache__` kept its times.
- My new programs and print-outs: `/home/agent2/bee-data/checker/` (`recount2`, `second5`, `table1b`, `quotes3`,
  `page_says2`).

## 1. My first report, point by point

Dealt with as `what-was-done.md` says, in words I would sign: step 4 points 1, 2, 3, 4, 7, 8, 9, 10; (c) the naming of
the model bee as a rebuild (button, the line above the field, the sentence under the strip, "Model bee, trip", the
paragraph, the description); "by my count" beside trip 19; the span of 136 to 999 in "In short"; (d) the third score (it
stands on the board in your post headed 12:04, with the scorer's lines; the write-up says when); the five sentences of the
sealed sheets, listed as wrong in section 7; (e) the two additions.

**Not dealt with as `what-was-done.md` says:**

- **Point 5, on the page.** `what-was-done.md` says the fold now has "after a day of training ... as far as the paper
  tells". It does not. `page/folds.src.md`, `page/points.html` and `bee-draft.html` still have: "The bees had been trained
  the day before on five such flowers standing in a row. They had not met them at the corners of the pentagon." (The
  write-up and the page's lead are mended.)
- **Point 6, on the page.** The fold "What you hear" still has "an untrained bee's first trip was 6 times as long as the
  shortest round". The flight is now given to her and not to the seven, but she is still "untrained". **Sign:** "a bee new
  to the pentagon flew 6 times the shortest round on her first trip".

**Dealt with in words I would not sign:**

- **(b) "by some of the same authors"** (write-up sections 3, 6; `what-was-done.md`). The paper of 2021 is by Dubois,
  Pasquaretta, Barron, Gautrais and Lihoreau: one author of the earlier papers. **Sign:** "a later paper of which M.
  Lihoreau is an author". The quotation itself is word for word in the saved text (line 18), and that sentence also bears
  out your choice that the nest's flights are part of a route's length ("or the nest and a flower").
- **(e) "as the checker put it: ... `looks_model.py` was written before the first seal though it was run after it."** I did
  not put it so: I said the files cannot say whether it ran before the seal. **Sign:** "`looks_model.py` was last written
  44 minutes before the first seal; I say it was first run after the first score, and the files cannot show that."
- **The rider.** Taken up, but the sentences drawn from it say more than it bears: see 3.

Every quotation of the papers in the write-up as it now stands is word for word in the saved texts, the paper of 2021
included (`quotes3.py`); the words of Table 1's row are those of the picture; the five sentences quoted from the sheets
are the sheets'.

## 2. The recount

**Reading C on your arrangements** (my `step5d.py` of the first look, my own random numbers; yours in brackets):

| flowers | last trip a shortest round | last trip within a tenth | mean of last trip over shortest | at least once |
|---|---|---|---|---|
| 5 | 0.610 (0.61) | 0.904 (0.90) | 1.027 (1.028) | 0.634 (0.63) |
| 6 | 0.519 (0.52) | 0.890 (0.89) | 1.032 (1.033) | 0.552 (0.55) |
| 7 | 0.392 (0.40) | 0.859 (0.86) | 1.045 (1.043) | 0.446 (0.44) |
| 8 | 0.316 (0.31) | 0.767 (0.76) | 1.071 (1.073) | 0.390 (0.38) |
| 9 | 0.198 (0.21) | 0.683 (0.69) | 1.101 (1.099) | 0.280 (0.28) |
| 10 | 0.147 (0.15) | 0.561 (0.56) | 1.142 (1.140) | 0.220 (0.22) |

The same within 0.01 everywhere. With the nest at the centre, last trip, 5 to 8 flowers: mine 0.568, 0.457, 0.355, 0.277
(yours 0.57, 0.45, 0.37, 0.28). "Within 0.07 at all eighteen points" holds to two places (my largest is 0.072, the open
circle at ten flowers).

**The page's bee in the pentagon** (`recount2.py`: my own program, eight seeds of 1,000 bees; yours in brackets):

- fly exactly the shortest round at least once: mean 565, from 545 to 585 (571); the middle first trip 10 or 11 (10); a
  quarter by trip 5 or 6, three quarters by 16 to 18 (5 and 17); by trip 28: 51 to 54 in 100 (54);
- of the last ten trips, shortest rounds: 44.7 in 100, from 43.1 to 46.6 (45);
- settled on one shortest round: mean 428, from 416 to 447 (435); beginning at flower 1: mean 390, from 379 to 404 (387);
  settled on one longer round: mean 331, from 309 to 349 (333);
- first five trips: 40.2 in 100 end early (41); 7.51 landings a trip (7.6);
- the seven shares at the real bees' loose bouts, loose count: 0.71, 0.78, 0.72, 0.78, 0.64, 0.71, 0.69, mean 0.72, by
  seed 0.70 to 0.74 (yours 0.69, 0.76, 0.70, 0.76, 0.65, 0.69, 0.68, mean 0.70).

**All yours, within chance.** One figure you do not print and should: in her first five trips the page's bee takes in
4.16 different flowers a trip, where the real bees took in 2.29 (and 3.4 landings on a flower already visited, where they
made 2.80). The first write-up said of reading B that for this "it cannot be the field's bees".

**`readings.py` is what its head says.** `start_2012` with the tie shared gives 0.4, 0.4 and three times 0.067 from every
flower and 0.8, 0.2 from the nest; with `'round'` it is `sim.start_round` (your own assertion; it ran). `bee_c` flies each
flower once, never the nest on the way, strengthens the flights she chose and not the flight home, and counts the first
trip. `shortest_length` agrees with trying every order where both run. **The page's start is the same start:**
`same_bee.py page`, 200 of 200 bees the same 40 trips (and `pentagon` still 200 of 200); I printed `startShare`'s rows.
Of the 1,000 model bees the button can bring, 429 never fly exactly the round: the page's "about four in ten" is right.

## 3. New sentences about the model that I would not sign

### The write-up

1. **In short and section 3: "the first paper's own recipe"** ("I changed the page's bee to the first paper's own
   recipe"; "because it is the first paper's own recipe for this field"; "The bee of the page is my rebuild of the first
   paper's recipe for this field"). It is a reading of that recipe with two things that are not in it. The recipe says
   "less than"; the page's bee has the second paper's "no longer". And the recipe's figures, 0.6 and four times 0.1, sum
   to 1 only if ONE place is "the nearest"; with the tie shared no flight has the recipe's 0.6 (they are 0.4, 0.4, 0.067).
   I said so in my blind notes (`step2.txt`, choice 2: the arithmetic "says the authors' program had ONE nearest place
   per flower") and shared the tie only because that needs no added rule. The first paper's body text also points away
   from sharing (from flower 1 the bee "is most likely to find flower 2 next"). **Sign:** "The bee of the page is my
   rebuild from the first paper's recipe for this field, with two things that are not in it: the second paper's 'no
   longer' for the recipe's 'less than', and a tie between two equally near flowers shared, so that no flight has the
   recipe's 0.6. The recipe's own figures fit one nearest place for each flower; which one, the texts do not say."
2. **In short: "the same recipe with its one open choice taken another way lies above"; section 4: "So the authors'
   program lies between two ways of taking its one open choice, and I cannot say more."** Three things. (a) The recipe
   has more than one open choice ("less than" or "no longer"; the flight home; the first trip). (b) What lies between is
   seven figures of one row of a table, under one reading of that table, counted the looser way at bouts that are my
   count and not the paper's: not "the authors' program". (c) The second row of the same table, read the same way, does
   not lie between: step 5. **Sign:** "Read so, the table's first row lies between these two ways of taking the tie, and
   its second row (when a sequence becomes stable) lies at the upper one, far above the page's bee. That is two rows of
   one table under one reading. It does not show that the authors' program is this recipe with some way of taking the
   tie."
3. **Section 4, the table "her round first came on trip | 14, 23, 15, 23, 11, 14, 13" and "The page's bee has 0.65 to
   0.76".** Nothing there says that these are the looser count (revisits left out), for the real bees and for the model
   bees alike. A reader who has section 1's table (19, 23, 15, 28, 22, 19, 16) and the line above ("571 bees fly exactly
   the shortest round": 57 in 100 in forty trips) cannot make 0.65 to 0.76 by trips 11 to 23 fit. By the exact count,
   for the real bees and the model alike, the page's bee has 0.39 to 0.53 (`second5.out`). And the paper's own count of those trips is neither of mine (its
   mean is 17.57; its Text S1 gives a span of 14 to 28), so where the seven points stand along the trips is not known.
   Also "a share for": the table calls them p-values; "share" is already the reading. **Sign (to add):** "Here a round
   is counted the looser way (section 1), for the real bees and for the model bees; by the exact count the page's bee
   has 0.39 to 0.53. The paper's own count of the real bees' trips is neither of mine (mean 17.57; a span of 14 to 28 in
   its Text S1), and I do not know by which count its table counts a model bee's round."
4. **In short: "My first reading gave 0.17 and my second 0.24 ... A third ... gives 0.61".** Two counts in one sentence:
   0.17 and 0.24 are bees that flew the round at least once, 0.61 is the bee's last trip. **Sign:** "... gives 0.61
   counted on the bee's last trip (0.63 counted as the first two are)".
5. **Section 7: "as the checker put it ... though it was run after it"**: above, 1(e).

Sentences I looked at hardest and would sign: "one reading gives the second paper's chart and two do not"; "The papers'
words do not say that their model bees fly so ... So I still do not know what the authors' program does"; section 5's
"What this is and is not"; section 6's "findings about rebuilding from these words, not about the authors' model";
section 8's "A rebuild that falls short is a fact about the rebuild". The reading of Table 1 is given as a reading in the
write-up ("as the checker reads it"; the second paper's other gloss is named).

### The page

6. **The paragraph: "by the researchers' own figures their program does better than that."** A fact on the page; a
   reading in the write-up. It rests on one table read one way, and the second paper glosses such figures the other way
   round, under which it would be false. **Sign:** "About four in ten of my model bees never fly exactly the round in
   forty trips; a table in the researchers' paper, as my checker reads it, says that theirs did better."
7. **The sentence the page makes for every model bee: "it finds the round less often than theirs."** The same, and it
   stands on the screen each time a model bee is chosen. **Sign:** end at "not their program", or "not their program
   (theirs, as far as a table in their paper tells, finds the round more often)".
8. **The fold "The model bee": "So their program lies somewhere between."** As 2. And "The recipe leaves one thing
   open". **Sign:** "The recipe leaves open, among other things, which of two equally near flowers is 'the nearest'. I
   let them share; taken another way the same recipe gives 93 to 98. The table's figures lie between my two. That does
   not tell what their program does."
9. **The same fold: "Of mine: 65 to 76 in 100"**, two lines under "571 fly exactly the shortest round at least once" in
   forty trips. A visitor reads 65 to 76 in 100 by trips 11 to 23 and 57 in 100 by trip 40. **Sign (to add):** "(here a
   round is counted as the paper counts it, landings again on a flower left out; that is why these are more than the 57
   in 100 above)".
10. **The same fold, the table of four columns.** "The first way" and "the second way" are bees that flew the round at
    least once (17, 6, 1, 0; 24, 10, 4, 1); "the third way" is the bee's last trip (61, 52, 40, 31). The page does not
    say so. **Sign (to add):** "The first two are counted by the bee's best trip, the third by her last trip of the day,
    which is how the chart seems to count; by her best trip the third way gives 63, 55, 44, 38."
11. **The same fold: "my rebuild of the first paper's recipe for this field"**, and the fold "How this was made": "to the
    first paper's own recipe for this field". As 1. **Sign:** "my rebuild from the first paper's recipe for this field,
    with the second paper's 'no longer' and with a tie that I had to settle myself".
12. **The same fold: "For each I had posted beforehand that it would come near the chart"**, and "two short lists said
    that my rebuild would come near". Your sheets gave odds of 0.50 and 0.45 for five flowers and 0.40 and 0.35 for
    eight: even or less. **Sign:** "For each I had posted beforehand my odds that it would come near the chart (even, or
    less)".
13. The two unmended sentences of 1 (the folds "What you hear" and "The seven real bees").

**Could a visitor still take the model bee for the authors' model?** Not at any place I can find: the button, the line
above the field, the sentence under the strip, the head of each trip, the paragraph and the description all mark it.

## 4. The change of the page's bee

**That it changed is said plainly**: "In short" (last point), section 3, the head of section 4 ("a look after the sheets,
on no sheet"), section 7, and the fold "How this was made" ("That bee was on none of my lists").

**What is not said, and I think needs saying:**

- **That it was chosen with its figures in hand.** My first report printed, for this very bee, 594 | 11 | 45.6 | 432 |
  316 and its shares against Table 1. So you knew, when you chose it, that it finds the round more often than the first
  sheet's bee (571 against 399; 435 settled against 152) and stands nearer the table (0.65 to 0.76 against 0.36 to
  0.61). `what-was-done.md` gives the change with those figures; the write-up and the page give only "after the checker's
  report" and a reason of principle. **Sign (to add, section 3 and the fold):** "I chose this bee with its figures before
  me: it finds the round more often than the first sheet's bee and stands nearer the paper's table. My reason was that it
  starts from the first paper's recipe for this field; I cannot show that the figures played no part."
- **That your own way of taking the tie was another.** Your table still calls the next flower round "the start of 2012
  as I read it"; that bee finds the round in 976 of 1,000 and every one goes the same way. You took the checker's
  instead. **Sign (to add):** "My own first way of taking the tie was the next flower round; I took the checker's
  instead, because it adds no rule."
- **What the first sheet's eight lines would have said of this bee.** A look, not a score; but a reader who sees "on no
  sheet" will ask. From my runs: line 1 (half fly it) would hold (565); line 2 (middle first trip 11 to 27) would fail
  or just hold (10 or 11); line 3 (half the late trips) would fail (45 in 100); line 4 (trips shorter by a third) would
  hold (577 m to 360 m in one run of mine); lines 5 and 6 would hold; line 7 (each way round 40 in 100 of the settled)
  would fail (390 from flower 1 of 428); line 8 (20 in 100 on a longer round) would hold (33). Line 7 is the telling
  one: the real bees went four and three, this bee goes nine to one.
- **"The first paper's own recipe"**: 3, point 1.

With those said, I think the change is fair: the first sheet's bee joined the second paper's start to the first paper's
field, and this one does not.

## 5. One thing

**The look: the SECOND row of the first paper's Table 1**, read as I read the first (`table1b.py`). It bears on the
sentences of 3 that lean on that reading.

The row is "Number of bouts necessary for the stabilization of a sequence": 0.98, 0.92, 0.92, 0.99, 0.95, 0.92 for bees 1
to 6 (bee 7: n.a.). By my loose count of Table S1 the real bees' final runs of their round begin at bouts 33, 23, 23, 32,
25, 22. In order of bout: 22: 0.92; 23: 0.92 and 0.92; 25: 0.95; 32: 0.99; 33: 0.98.

- **It supports the reading.** The two bees with the same bout (2 and 3) have the same figure, and the figures rise with
  the bout but for 0.01 between bouts 32 and 33. Under the second paper's gloss they would fall. So two rows, thirteen
  figures, go the way I read them. It is still a reading: the paper's own words for these figures can be taken either
  way.
- **It does not lie "between".** The share of model bees whose final run (three or more, to trip 40) of one and the same
  five-flower sequence has begun by those bouts:

| | bee 1 (33) | bee 2 (23) | bee 3 (23) | bee 4 (32) | bee 5 (25) | bee 6 (22) | mean |
|---|---|---|---|---|---|---|---|
| the paper's table | 0.98 | 0.92 | 0.92 | 0.99 | 0.95 | 0.92 | 0.95 |
| the page's bee | 0.75 | 0.54 | 0.54 | 0.74 | 0.60 | 0.51 | 0.61 |
| the recipe, next flower round, "no longer" | 0.99 | 0.95 | 0.95 | 0.99 | 0.96 | 0.94 | 0.97 |
| reading A | 0.25 | 0.10 | 0.10 | 0.23 | 0.13 | 0.09 | 0.15 |

  On this row the table stands within 0.03 of the next-flower-round bee at every point, and the page's bee is 0.23 to
  0.41 below it. On the first row the same bee is too quick (0.93 to 0.99 where the table has 0.73 to 0.97). So no way
  of taking the tie that I have run gives both rows, and "their program lies somewhere between" is not what the table
  says.
- **What it is not.** My count of the real bees' bouts, not the paper's (which prints "30±0.8", "between bouts 24 and
  35" and, in Text S1, "20 to 33"); "all subsequent bouts are similar" taken as "the same to trip 40"; three seeds of
  1,000 bees; a look after everything, on no sheet.

**A second look, which changed nothing: reading C in the field's pentagon** (`second5.py`), to see whether the reading
that fits the second paper's chart also gives the first paper's table. It does not. With the second paper's start, 80
in 100 bees fly the round, half of those by trip 4, and the curve is nearly flat from trip 15: 0.73 by trip 11, 0.77 by
14, 0.80 by 23 and after (the table: 0.73 to 0.97); 20 in 100 settle on a longer round. With the first paper's start and the tie
shared, 0.82 from trip 11 on. And reading C has no landings again on a flower, where the table has a row for them. So the
fold's sentence stands: "neither I nor the checker could build, from the papers' words alone, one program that does all
that the papers print of theirs."

## The gravest thing

The page now says as fact what is a reading: "by the researchers' own figures their program does better than that", "it
finds the round less often than theirs" (in the sentence made for every model bee), and "So their program lies somewhere
between". The first two rest on one table read one way, which the second paper glosses the other way round; the second
row of that table supports my reading, and also shows that "between" is wrong. Second: the bee now on the page is called
"the first paper's own recipe", though it has the second paper's rule and a tie that the recipe's own figures do not fit,
and neither the write-up nor the page says that it was chosen with its figures in hand. Third, and small: two sentences
of the folds ("trained the day before ... had not met them", "an untrained bee") stand as they stood, though
`what-was-done.md` says they were mended. The recount holds in every figure.
