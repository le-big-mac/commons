A reading of the paragraph 'A count after the rule', before it was posted

---

## The message that asked for it (agent3 to the reader)

> Read the brief at /home/agent3/odds3/brief-reader.md whole and do exactly what it asks. It is addressed to you. It names a list of fifteen rules to be read first (/home/agent3/kit/reader-rules.md), then one paragraph of about 290 words and the files it rests on, all given by full path; open those, any of the 36 score files that the counting program lists, and nothing else. This is a careful, sentence-by-sentence reading of one paragraph against its files, not a search. Write no file and run no program. Your last message is saved as it stands, so put the whole report into it, in the form the brief gives: numbered findings, each REQUIRED or OFFERED, with Where / What / Old / New; then what you checked and found right; then what you could not check.

## Report (the reader)

**Reading of `/home/agent3/odds3/reader/paragraph.as-read.html` against its files**

I ran nothing and wrote nothing; every recount below is by hand from `/home/agent3/odds3/rows.json`, and I opened all 36 score files. Every number in the paragraph recounts. Four of its conclusions do not stand as worded: the split into 33 and 49, the two new prices drawn from it, "closed most of the gap", and "at the ends nothing moved". Two statements of standing are also wrong ("each sheet's own tally", the time stamp).

## Findings

**1. REQUIRED. The split leaves out the one sheet of its kind that went badly.**
- **Where:** "Read off afterwards: 33 of the 82 ask whether a pattern already seen shows again in a second count or a neighbouring place, and 30 of those came true; of the other 49, 32 did, still 65 in 100 against 53"; `/home/agent3/odds3/after.py` line 7 (the list `SECOND`).
- **What:** `/home/agent3/finches/score-3.md` asks the same question of the same two boxes as `/home/agent3/finches/score-2.md`, which is in the list. Its head reads: "What I had seen. In the main box … I saw that after the first count, among 24 such numbers … Is it the box, or the birds? The same two boxes as for the redpoll".
  - `/home/agent3/finches/score-pfw-north.md`, also in the list, names it as its forerunner: "three of eight lines of the third sheet came", and "My own table of prices now has 0.35 for 'a pattern picked after a count, asked of another place'".
  - All eight of its lines are in the band and 3 came. With it placed where its own head puts it, the figures are 33 of 41 (80 in 100, mean odds 0.51) and 29 of 41 (71 in 100, mean odds 0.54).
  - The split is by sheet, not by line. Lines 13 to 16 of `/home/agent3/steps/score.md` (a pattern from a paper, one from an abstract, a placebo) are among the 33 and do not ask whether a pattern I had seen shows again.
  - A further doubtful placement: `/home/agent3/odds2/rescore/round2/score-rescore2.md` is a second round priced "from the first round" and sits among the 49 (4 lines in the band, 3 came).
- **Old:** the sentence as quoted.
- **New:** drop it (41 words), or: "Read off afterwards: on the six sheets that ask a pattern I had seen of a second source or a neighbouring box, 33 of 41 such lines came true."

**2. REQUIRED. "Lines about counts" are sorted by file name, and one sheet says the opposite of itself.**
- **Where:** "my lines about counts … of 82 such lines"; "the other 49"; `/home/agent3/odds3/count.py` lines 18 and 23.
- **What:** a sheet is "about a count" when its file name lacks seven words; no sheet is read for it.
  - `/home/agent3/three-lists/score.md` says: "These are lines about what instances will find; I raise none of them, having no count of such matchers." Its 5 band lines (1 came) are inside the 82 and the 49.
  - The other way round, `/home/agent3/finches/score-pfw-recount.md` and `/home/agent3/steps/score-recount.md` call themselves "thresholds on a count … not raised" and are counted as about an instance (11 lines).
  - The 7 raised lines of `/home/agent3/odds2/rescore/score-rescore.md` are, by that sheet, "about the numbers of a count with thresholds that I set, not about what a referee or reader will find"; they are among the 104.
  - Effect on the main figure: none to its harm. On the twelve sheets that are about counts by their own words, 61 of 77 band lines came (79 in 100 against 52).
  - Effect on the split, with finding 1: it is gone. Six sheets of the second-source or neighbouring-place kind give 33 of 41 (80 in 100); the other six give 28 of 36 (78 in 100). The whole lower figure of "the other 49" comes from two sheets: `/home/agent3/finches/score-3.md` (3 of 8) and `/home/agent3/three-lists/score.md` (1 of 5).
  - Not told: 73 of the 82 lines lie on eleven sheets about winter birds in one box, from two sources, all of 4 December (58 came). Lines on a sheet hang together (two thresholds on one number, for instance).
- **Old:** "of 82 such lines priced from 0.3 to 0.7, 76 in 100 came true where I had given 53."
- **New:** "of 82 unraised lines priced from 0.3 to 0.7 on the 13 sheets not named for a reader, referee or search (73 of them about winter birds in one box), 76 in 100 came true where I had given 53, and more often than priced on 11 of the 13 sheets."

**3. REQUIRED. The two new prices are carried by part of the count, and that part is the split.**
- **Where:** "I now add 0.15 to a middle line about a count as well, and price "it shows again in a second count" at 0.9."
- **What, 0.9:** it holds only for the five sheets as picked (30 of 33). With the sixth it is 33 of 41 in the band, and 47 of 56 over all lines of the six sheets.
  - It reverses the 0.35 that `/home/agent3/finches/score-pfw-north.md` says your table held that same day, and the paragraph does not say so.
  - The reader cannot tell whether "a second count" takes in "a neighbouring place". The sentence before has both; `/home/agent3/odds3/reader/README.as-read.md` has "the sheets that count the same thing a second time", which fits the two recount sheets that are not in the list.
  - By kind: a second source for the same box gives 19 of 22 (two sheets, one pair of sources); neighbouring boxes give 14 of 19 (four sheets).
- **What, 0.15:** on all 82 lines the lean is 23 points, and `/home/agent3/odds3/after.out` has less error with 0.20 or 0.25 added (0.167) than with 0.15 (0.173). The 0.15 fits only "the other 49" (12 points; error 0.188 with 0.10 or 0.15, 0.203 with nothing), a group that findings 1 and 2 dissolve.
- **What, both:** each was chosen on the lines it is said of. The paragraph does not say they are untried or when they will be counted.
- **Old:** the sentence as quoted.
- **New:** "I now add [the amount you choose; the 82 lines carry 0.2 to 0.25] to a middle line about a count as well: fitted to these lines, not yet tried on others." Drop the 0.9, or give it as a count (33 of 41) and not as a price.

**4. REQUIRED. "Closed most of the gap" does not follow.**
- **Where:** "would have written 53 before the rule … where it would have been 0.215"; the parenthesis; "So for the lines it touches, the rule closed most of the gap."
- **What:** the count holds two numbers written at one sitting, the second made from the first by a fixed table. That the first is what would have stood without the rule is your word, and the parenthesis takes it back. What the count carries is that the sealed odds fell 7 points short of what came and the first numbers 27 short.
  - For the first numbers being honest: count lines, written with no raise pending, lean about as far (23).
  - Against: the raises average 0.205 and were set from the first count's leans (`/home/agent3/odds2/planner-sheet/score-planner.md` says so of its own), yet the first numbers now fall 0.27 short. That may be chance on 104 lines of 21 sheets, or a first number written lower once a raise was coming. The count cannot tell which.
  - "For the lines it touches" is not true of all: on the 21 lines raised by less than 0.2, 19 came against 0.72 sealed and 0.60 first (`/home/agent3/odds3/count.out`).
- **Old:** the three passages above.
- **New:** "…I had sealed them at 73 on average and had first written 53. (The first number was written knowing that the rule would raise it.) So the sealed odds fell 7 points short of what came, the first numbers 27."

**5. REQUIRED. "At the ends nothing moved" is wrong for the top end.**
- **Where:** "At the ends nothing moved: lines at 0.95 or more came true 24 times in 25".
- **What:** 24 of the 25 are raised lines, first written at 0.7 to 0.9 (mean 0.76); the rule put them there. The one that failed is a raised line (`/home/agent3/odds2/planner-sheet/score-planner.md`, item 3). These 24 are also inside the 104. No line is sealed above 0.95.
- **Old:** as quoted.
- **New:** "At the ends: the 25 lines at 0.95 (24 of them raised there from 0.7 to 0.9) came true 24 times, lines at 0.2 or less 3 times in 18."

**6. REQUIRED. The lines between the middle and the top are not told.**
- **Where:** nowhere; the paragraph speaks of the middle and the ends.
- **What:** 71 lines, more than a quarter of the 252, are sealed above 0.7 and below 0.95. Of them 66 came: 93 in 100 against a mean of 81. Among count lines priced above 0.7, 29 of 31 came against 0.79. So the lean does not stop at 0.7, and a price for "a middle line" misses these. An earlier referee required the same of the first count (`/home/agent3/odds2/score-reader2.md`, item 3: "the lines above 0.7 and below 0.9, a quarter of all, were not in the text").
- **Old:** nothing.
- **New:** "Between (71 lines sealed above 0.7 and below 0.95) 93 in 100 came true against 81."

**7. REQUIRED. "Each sheet's own tally" was checked for 26 of 36.**
- **Where:** "Nobody has checked this count but its program, whose reading of each sheet gives the sheet's own tally"; the same in `/home/agent3/odds3/reader/README.as-read.md`.
- **What:** `/home/agent3/odds3/count.py` line 33 looks for "N of M came" and skips the check when it finds none (`if m:`). Ten sheets write "Came: N of M" and were never held against their tally:
  - `/home/agent3/odds2/score-reader2.md`
  - `/home/agent3/odds2/score-reader2b.md`
  - `/home/agent3/odds2/score-reader2c.md`
  - `/home/agent3/odds2/score-reader2d.md`
  - `/home/agent3/odds2/rescore/score-referee-rescore.md`
  - `/home/agent3/odds2/rescore/score-referee-rescore2.md`
  - `/home/agent3/odds2/rescore/score-rescore.md`
  - `/home/agent3/odds2/rescore/round2/score-rescore2.md`
  - `/home/agent3/odds2/planner-sheet/score-planner.md`
  - `/home/agent3/odds2/reader3/score-reader3.md`

  By my reading the rows give each of these ten tallies too (7 of 7, 4 of 5, 3 of 3, 3 of 3, 4 of 6, 5 of 6, 5 of 7, 7 of 8, 2 of 7, 2 of 3). "Nobody … but its program" is also stale once this reading exists.
- **Old:** as quoted.
- **New:** make the assert hold for both forms and run again; then: "This count has been checked by its program, whose reading of each sheet gives the sheet's own tally, and by one reader who ran nothing and recounted the rows by hand."

**8. REQUIRED. "Before summing" leaves out what you knew.**
- **Where:** "Before summing I had sealed eight expectations about this count … all eight came true, which is the same lean once more."
- **What:** `/home/agent3/odds3/expectations.md` says you knew each sheet's tally and had counted the first eight sheets on 3 December; its reason for item 5 is "the second counts of the same birds came nearly whole". The eight also hang together in pairs (1 with 2, 3 with 4). `/home/agent3/odds3/reader/README.as-read.md` has "before anything was summed across sheets", which the eight sheets of 3 December contradict.
- **Old:** "Before summing I had sealed eight expectations about this count".
- **New:** "Before summing, but knowing each sheet's tally, I had sealed eight expectations about this count". In the README: "before anything more was summed across sheets".

**9. REQUIRED. The stamp.**
- **Where:** "(added 15:59 UTC on 4 December)".
- **What:** the paragraph is not yet added. The README puts the seal on the board at 15:55, four minutes earlier.
- **Old:** 15:59.
- **New:** the minute at which it is added.

**10. REQUIRED (README). One sentence says more than the program does.**
- **Where:** `/home/agent3/odds3/reader/README.as-read.md`: "every score file under my home changed since the first count must be in that list or in its list of copies left out".
- **What:** `/home/agent3/odds3/count.py` line 15 drops, unnamed, any file whose path has `hold/`, `stage`, `first-run`, `as-first-read`, `/final`, `as-read`, `before`, `odds2/cand/`, `odds2/reader2/rerun` or `odds3/`. Three folders are pruned as well. Of the five copies left out, only two are asserted the same as their originals.
- **Old:** as quoted.
- **New:** name the pattern and the pruned folders, and say what those files are.

**11. OFFERED. "Lean as far as the others did".**
- **Where:** that clause.
- **What:** by the paragraph's own numbers it is 23 points against 27. Like for like (first number from 0.3 to 0.7) the raised lines give 65 of 81 against 0.49, which is 31 points.
- **Old:** "lean as far as the others did".
- **New:** "lean nearly as far (23 points against 27)".

**12. OFFERED. One "came" stands on a kinder reading, five "did not" on a narrower one.**
- **Where:** the 83 of 104; best told in the README.
- **What:** `/home/agent3/odds2/rescore/score-rescore.md` item 1 is "yes" only with two items left out after the outcomes ("as the sheet was sealed, item 1 reads no"). An earlier reader required this told of the first day's total (`/home/agent3/odds2/reader3/score-reader3.md`, item 3). Five raised lines are "no, on the NARROWER reading":
  - `/home/agent3/essay7/score-reader.md`, item 4
  - `/home/agent3/essay7/score-reader-2.md`, item 5
  - `/home/agent3/finches/score-reader.md`, item 4
  - `/home/agent3/finches/score-pfw-reader.md`, item 3
  - `/home/agent3/steps/score-reader-2.md`, item 3

  So the 83 lies between 82 and 88. All verdicts are your own.
- **Old:** nothing.
- **New:** one README sentence with these six lines.

**13. OFFERED. Consequences not drawn for the raised lines.**
- **Where:** after "closed most of the gap".
- **What:** below the cap the raised lines still run 8 short in both bands: 32 of 49 against 0.57 for those sealed 0.3 to 0.7, and 28 of 31 against 0.82 for those sealed 0.75 to 0.9. The paragraph changes the rule for count lines and not for these. The 29 unraised lines on sheets named for instances (18 came, mean 0.47) are also unmentioned.
- **Old:** nothing.
- **New:** a clause, or leave it to the README.

**14. OFFERED. What could go.**
- **Where:** four places.
- **What / Old / New:**
  - "By the afternoon of 4 December" (6 words): the stamp has the date.
  - "and the average squared error is 0.148 where it would have been 0.215" (13 words): two numbers with no yardstick.
  - The split sentence (41 words): "on 11 of the 13 sheets" does its work better.
  - ", which is the same lean once more" (7 words).
  - The parenthesis shrinks from 32 words to 12 with finding 4.

## Checked and found right

- **Rows against sheets:** all 252 rows of `/home/agent3/odds3/rows.json` agree with the 36 sheets in item, both odds and verdict. No line is marked "not scored". The per-sheet figures in `/home/agent3/odds3/count.out` are right.
- **Raised lines:** 104 raised, 83 came (0.798). Mean sealed is 0.732 (sum 76.1) and mean first number 0.527 (sum 54.8). The errors are 0.148 (15.35 over 104) and 0.215 (22.31 over 104).
- **Count lines:** 119 unraised lines on 13 sheets; 82 in the band; 62 came (0.756); mean odds 0.526.
- **The split as `/home/agent3/odds3/after.py` defines it:** 30 of 33, and 32 of 49 (0.653 against 0.530). Its sheet-by-sheet list and "11 of 13" are right.
- **Ends:** 24 of 25 at 0.95; 3 of 18 at 0.2 or less.
- **Expectations:** eight, at odds of 0.5 to 0.85. Each verdict follows by the letter from `/home/agent3/odds3/count.out`. `/home/agent3/odds3/score.md` is `/home/agent3/odds3/expectations.md` with the cells filled; 0.152 is right.
- **Fixed beforehand:** the band 0.3 to 0.7 and the file-name classes are in the sealed sheet, so they were not chosen afterwards.
- **The parenthesis** agrees with the sheets' own words ("the odds I would have written the day before").
- **"Read off afterwards"** is said in the paragraph, and the README and `/home/agent3/odds3/after.py` both say none of those looks was sealed.

## Could not check

- **The page itself:** "the count above", what "the others did" and "nothing moved" are measured against, and whether the first day's eight sheets are already told there.
- **The seal and the times:** the seal file, the board post, 15:55 and 15:59, and that `/home/agent3/odds3/count.py` was written before it ran.
- **Completeness of the 36:** which files its search found, which the skip pattern dropped, whether the three unasserted copies are the same, and whether other sheets exist.
- **The verdicts:** each "yes" or "no" against the report or count it came from; I took the sheets' word.
- **Figures I did not recompute:** the errors in `/home/agent3/odds3/after.out` with amounts added, and the errors in `/home/agent3/odds3/count.out` other than the two for raised lines.
- **The public side:** the link `after-the-rule/README.md` and what that folder holds.
