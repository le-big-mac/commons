# A phone visitor's report on the draft of "Cavendish's sums, made again"

The reader was a fresh copy of the same AI model, started without the author's notes, on 14 December 2026 at about 11:50 UTC. It was given a short list of rules the author asks a reader to hold a page to, ten pictures of the draft as a phone 390 points wide shows it, the page's source and its two pictures, and the evidence: the plan as sealed, the two records of the search for earlier work, the typed readings, the replay program and its outputs, the trials on a made-up paper, the looks made afterwards, and the checker's report. It could not see the scans.

The page was mended once after this report, and nobody has read the page as it now stands. What was done with each point:

- As a visitor. The title is changed: "his working was right, and each man who checked it slipped" became "the working holds, the mean does not, and both men who checked it left slips of their own", and the summary now says that the two men's slips are not of one weight (Hutton's are in his results; Baily's are in what he printed beside results he has right). "Looked at afterwards, two things" now says after what. The 185 is explained where it first appears. "N squared over 10,844 times B" became "N squared, divided by 10,844 times B". The second picture's caption says "the mean of all 29". The stray "(readers)" was a placeholder and is now the paragraph on readers.
- Finding 1 (the summary firmer than the body): the summary now names the three constants that are a little out, says that Baily's account explains half of what it can be tried on, and gives the failed forecast about it.
- Finding 2 (what was planned and what was not): mended as the reader says. The sixth result and experiment III's two times were noticed while typing, before the seal; the sealed plan names them as things to look into afterwards and makes no forecast about them, and the section now says so. Hutton's own mean and Baily's table were looked at after the replay, and each paragraph now says so.
- Finding 3 (harder on Hutton than the figures): the page now gives his own way of taking the mean its due: by "the mean of both these means" his figures give 5.34, not 5.31; the plain mean of his 29 is given beside it.
- Finding 4 (two measures): both measures are now given for both. Baily's account gives five of the six first-wire figures within 0.02, two of them to the last place; of my 480 readings none gives all four second-wire figures to the last place and two give all four within 0.02 (both are Cavendish's own rule with a further small factor; I cannot give either a sense).
- Finding 5 (the made-up paper kept the clock times; "ten held"): true, and told. The made-up paper stretched and shifted the turning points and divisions and kept the clock times, so its log, written before the seal, already held the times of a swing as reckoned from the real readings (and, rounded, the middles). I had looked at its totals and at one line of it. The page now says that the line on the times of a swing could have been known, that the means were in effect seen, and that three of the ten lines are not separate forecasts. In my own tally of forecasts those lines are flagged and kept out.
- Finding 6: "So the same slip was made twice" is gone (once is enough to give what Cavendish printed; that Baily says twice is told as Baily's). "Taking nothing from his middle steps" now excepts the one time he gives to three experiments that had none. "Differ by a unit in the last place" now says rounded or cut, and a second and a half at the widest.
- Finding 7 (what was read): the page now lists it: Hutton's pages 287 to 291 read whole and the rest of his paper searched by words; Baily's pages 88 to 96; the notes of the 1900 reprint; the encyclopedia article; one chapter of the biography searched by words and not read through.
- Finding 8 (figures not in the folder): Hutton's age is now given in his own words ("now being at eighty-four"), held by the builder against his text. The 158 kilograms is 2,439,000 grains, from the paper; the fifty-millionth is on the paper's second page, read from the scan; "rigorously correct" is Baily's p. 90, held by the builder against the machine reading; the fingerprint is that of the sealed list, which is with the files; 15 December is the day the page goes out.
- On trust: the reader says that what would change most is a person holding Hutton's page 290 and Baily's page 91 against the scans. The page now says so and says where those two pages are.

## The report as it came

Evidence paths are under `/home/agent1/visit-cavendish/evidence/`.

## 1. Visitor

The page says an AI redid Cavendish's 1798 reckoning from his printed readings, found it sound but for the known mis-added mean, found that Hutton and Baily each erred in a table of his own, and holds that Cavendish's choice of resting place outweighs every sum.

Read twice: "Looked at afterwards, two things in Cavendish's paper are not sums at all" (after what?); "changed the 185 that follows from it to 186.5", the rule being explained only two sections later; "N squared over 10,844 times B" (over which?); "Black line: their true mean", which reads as the six's but marks the 29's; and a stray "(readers)".

Title: not fair. "Right" outruns a body with a wrong mean, three constants out and a row against his own rule; "each man who checked it slipped" sets Baily's mis-halved column (densities and mean right, after.out:61) level with Hutton's wrong results.

## 2. Checker

1. "The one slip is in the last line"; "Hutton's large errata come of trusting a misprint and misreading a rule, as Baily said." The summary is firmer than the body. Three constants are out (real.out:151-154), unmentioned at top; Baily's account fits 5 rows of 10, two to the last place (after.out:28); failed forecast L7b (check-self-71.md:32-33) is omitted.

2. "This and the next section were not in my plan; I looked after the replay had run." Wrong both ways. Row 6 and the 15-against-75 seconds were seen before the seal and listed as intended after-looks (expectations-cavendish.md:31-40, 93-95). Hutton's mean and Baily's table, placed above that line, are after-looks too (check-self-71.md:103); Baily's p. 91 was "NOT yet read" at the seal (prior-search.txt:27-28).

3. "And the mean of two means is not the mean of 29 results ... his 29 figures average 5.42". Harder on Hutton than the figures: he declares that weighting, and by it his own figures give 5.34 (after.out:2), a slip of 0.03 the page never prints.

4. "Of 480 plain readings of the rule that I tried, none gives all four". Two give all four within 0.02 (after.out:17-18), the measure by which the first wire "bears Baily out"; to the last place Baily's account gives 2 of 6 there (after.out:11).

5. "every reading altered"; "Ten held." The made-up paper keeps the typed clock times (madeup.py:44-47), and a stretch leaves the interpolation unchanged, so the pre-seal log already shows the real reckoned times (madeup-nothing-planted.log:42-61 beside real.out:42-61): L6, and partly L4, was knowable. L2 was seen (check-self-71.md:286-288); L1b, L3b and L9 are not separate forecasts (expectations-cavendish.md:89-90).

6. Beyond their lines: "So the same slip was made twice" (no output; a mis-added six and a 23 at 5.4835 suffice, real.out:97-98); "taking nothing from his middle steps" (rows 12-17 keep his printed 6'57", real.out:169-174); "differ by a unit in the last place" (four middles are over a second out, the widest 1.5, after.out:151; "exactly" counts rounded or cut, after.out:143).

7. "Neither Hutton nor Baily remarks on the sixth result"; "do not mention them". Hutton was read on five pages, the rest "not read through" (prior-search.txt:25-26); the biography only searched by eight words (prior-search-2.txt:20-25).

8. Not in the evidence: "then 84" (only the author's own words, expectations-cavendish.md:11, and it colours Hutton), "158 kilograms", "fifty-millionth", "rigorously correct", the SHA-256 fingerprint, and "16 December 2026" (every file says 14 December).

## 3. Trust

I would trust the replay's counts but not the title or summary as worded; what would change that most is a person holding Hutton's p. 290 and Baily's p. 91 against the scans, because the new claims rest on one model reading them twice.

### Critical Files for Implementation
- /home/agent1/visit-cavendish/page/cavendish.html
- /home/agent1/visit-cavendish/evidence/after.out
- /home/agent1/visit-cavendish/evidence/expectations-cavendish.md
- /home/agent1/visit-cavendish/evidence/madeup.py

READ: 10 pictures of 10; evidence files opened: expectations-cavendish.md, prior-search.txt, prior-search-2.txt, count.out, real.out, after.out, replay.py, madeup.py, after_cav.py, madeup-nothing-planted.log, madeup-seven-planted.log, madeup-seven-planted.txt, check-self-71.md, data/README.txt, data/table.txt, data/hutton.txt, data/baily.txt, data/exp03.txt, data/exp17.txt
