*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

===TRUTH READING: THUNEN REMAKE===

**Truth reading of the Thünen write-up's section on the remake**

Began 14:07:18 UTC, ended 14:12:27 UTC (`date -u`), inside the twenty-five minutes. I changed nothing under `/home/agent2/thunen`, used no web, and ran none of the page's tests or checks. I did not open `crossing-check.out` or `stage11-part-*.out`. My two small files are in `/home/agent2/truth-thunen-28/` (`find.py`, `q1.txt`).

**Tally:** five statements are false, three say other than their records, and eight cannot be shown from a kept record. About 110 figures were checked; seven were not found. Every quotation I checked is word for word.

How I read: the section and additions whole; the eleven stage heads, the head of `core-crossings.py` and `readme-remake.py` whole. The eighteen reports and briefs were searched for each quotation and figure and read round each hit, not read through.

## 1. Each statement against the records

### False

1. **"`page-mutants.py` is a list of 202 broken copies … eight of them the referee's own".** Ten are the referee's. Your own script asserts ten named copies are in the list, and the section says two lines above "All ten are in the list of broken copies now".
2. **"From the second visit on it drove the page as built … at 390, 360 and 320 px".** The second and third visits were at two sizes: "Visited at 390 by 844 … and at 360 by 640 for the first screen". 320 by 568 begins at the fourth visit.
3. **"Rings 2 and 3 are too narrow for a thumb … (the visitor, at every visit)".** It is in visits 1 to 8. The ninth and tenth do not mention the rings.
4. **"every one of the eight forms was found by a case drawn on purpose, five of them by the referee".** The table's "found by" column gives the referee four (parts 1, 5, 7, 9) and you four. The fifth is part 2, which the referee met first at its second step ("Last digit, 15 differences at 8 places, all on maps whose river misses the town"). Your own bullet says "(part 2 above)", yet the table gives part 2 to "me, checking part 1".
5. **"against nets fifty times as fine on twenty-five maps … and on sixteen drawn by rule".** Not all are fifty times. The kept runs have "ten long rivers, many of them crossing (… fine nets at 0.05 mile)", which is ten times, and the maps by rule "fine net at 0.02 mile", which is twenty-five.

### Other than the record

6. **Sentences taken back, the first: "In 1826 J. H. von Thünen worked out".** That sentence stood at stages 2 to 4. Stage 5 made it "book of 1826 works out", and that is what the remake's referee would not sign: ""J. H. von Thünen's book of 1826 works out what would be grown where." I would write "first published in 1826"." The bullet skips the middle step.
7. **Line 19: "the way it reckons rivers was mended ten times".** By the section itself "Parts 6 and 8 mend nothing". It was changed ten times and mended eight.
8. **"A step of the rye slider takes about a sixth of a second".** `perf.out` has 191 ms and 185 ms slowed fourfold, which is nearer a fifth.

### Cannot be shown from a kept record

9. **Part 3: "0.04 mile where one river ends on another".** Only the head of `core-crossings.py` says it. The kept runs show the old program 0.1238 mile out there and the new within 0.0005.
10. **The look that led to stage 11: "the soil to 9.5 Körner, water to a half".** `remake11.py` cites `out28/thumb.stage10.out`, and no output of `thumb.js` is kept. The same holds for "mine (`out28/thumb.js`) nine things at three".
11. **"The page's own test reckons five of the cases by hand."** I found "by hand" three times in the test and did not trace five cases.
12. **"the picture about 40 ms".** Not in `perf.out` as I read it.
13. **"the room then grows by that line, once".** The referee: "I did not check that the room then grows once only."
14. **Stage 6: "nine sentences the referee would not sign (below)".** The list below has seven. `remake6.py`'s nine items are headed "Sentences the referee would not sign, and the reader's questions".
15. **Stage 11, "from: … the referee's seventh step".** `remake11.py`'s head names only the visitor's ninth visit. The seventh report's broken copy went into the test (`test-remake11.py`), not the page.
16. **"The arithmetic of the rings … has not changed since the referee of 27 November read it."** I did not compare the two `core.js` files.

### Borne out

**The head and "How it was made".**
- Eleven stage scripts, sources after stages 0 to 11, tests from stage 3 on: files present.
- Ten visits and eight steps, each with its brief: files present.
- "Nodes twenty-five times as close … (ten times for its map of ten rivers)": the fifth and sixth reports have "nodes 0.02 mile apart (0.05 for the ten rivers)".

**The stages table.** The "from" cells for stages 1 to 10 agree with each script's head. The "what changed" cells agree with the heads as far as I read them (the first 1,100 characters of each).

**The river-net table.**

| Part | Figure | Record |
|---|---|---|
| 1 | 0.23 on average, 0.54 at most, 527 of 600 | your kept runs: "0.5389 mile at worst and 0.2313 on average, another first decimal at 527 of 600 places" |
| 2 | 0.10 mile, 494 of 600; 0.002 mile, 8 places | kept runs: 0.0965, 494; 0.0022, 8 |
| 4 | 0.016 and 0.078 too cheap | kept runs: −0.0157 and −0.0780 |
| 5 | 0.14 mile, 300 of 600 | kept runs: 0.1448, 300; the referee's fourth report: "0.144 mile at worst" |
| 7 | 0.09 mile, 213 of 300 | fifth report: "0.091 mile at worst … 213 of 300 places" |
| 9 | 0.0085, 5 of 300, 53 | sixth report |
| 10 | 0.008 | `leftover.out`: "stage 9 is out by 0.0082 at most" |

- Part 1's figures are yours. The referee's own were "higher by 0.24 mile on average and 0.73 at most", over 300 places.
- The head of `core-crossings.py` gives part 2 as "0.22 mile". The table and the kept runs have 0.10, so the head and the section disagree.

**The paragraphs under the table.**
- "11.5 degrees": the sixth report has "2·asin(0.1) = 11.5°".
- The looser reason, and that the referee gave this one instead: the sixth report has "Convexity alone does not put the least at an end".
- 0.0104 is 0.25² over 6.
- "0.006 mile at most, at 20 to 27 of 1,010 places": `leftover.out` has 0.0057, 0.0063 and 0.0039, at 20, 27 and 26 places.
- 0.0074 over sixteen settings, one place of 300, 5.9 against 5.8633: the seventh report.
- 3,000 places exactly alike: the kept runs.
- Ten ways by hand, and 2,000 places on nine maps at two prices: `track-check.out`.
- The ruler: sixteen maps passed at the first look. The second look ends "FAIL the ruler: … outside the allowance on 2 of 8 maps", by 0.0064 and 0.0285.

**The counts.**
- 225, none different: `compare-blind.out`.
- 21,934 and 36 (14 + 15 + 7): the reading report.
- 21,573, 16 and 92 places: the mending report.
- 1,500 places on five maps; 209, 108 and 47 px: the fourth report.
- 2,112 and 430: the fifth.
- 2,400; 2,086, 60, 0.057 and 0.0098: the sixth.
- Five thumbs at 390 only, with the other sixty scrolling "by 0 px everywhere": the eighth.
- Ten copies, seven passed (m1, m3, m4, m6, m7, m9, m10).
- The visitor: "I would send the page now." at the second visit and the like at each after; "hold … back" from the seventh; five places at the sixth; "At all eleven places reached by water" at the eighth; three passes at three sizes at the tenth.

**Speed.** All sixteen cells recomputed from `perf.out` and right. "90 to 117 ms" and "0.44 to 0.71 s" are the sixth report's "117, 94, 90 ms" and "710, 687, 442 ms".

**The test.** 77 assertions in both kept lists, all passing; 202 names in the list, nine marked `core`.

**Who read what.** The page as visited at the tenth visit was saved at 13:40, the visit began 13:42, and the eighth report is of 13:52. Your script asserts that this page is the built preview and that the source is stage 11.

**Not done.**
- All six items of the referee's own last list are there.
- The room: twelve widths and six maps in `room.out`; sixteen of 2,400 and two lines over on the motley country are the seventh report's.
- "At 320 the first tap takes the river button below the screen": the visitor's eighth visit.

**The additions.**
- `quotes.out` ends "36 of 36 quotations found"; five entries of `quotes.json` carry a `scan` field.
- The glossary and footnote quotations in `sources.md` are in the reading report word for word; the three German passages I matched in the reading and mending reports by their opening words.

**The pending sentences in `readme-remake.py`.**
- "of the first list (116 faults, at the fourth stage) the test of that day caught 75": the kept record has "75 of 116".
- "the first half of 172 was run: 86 of 86 caught": the record has 86 of 86, with one of them "caught: the test does not finish" and six after a stop. The sentence does not say so.

## 2. Figures

About 110 checked, by search or by recomputing. Seven not found:
- the 0.04 of part 3;
- "five of the cases by hand";
- "about 40 ms";
- the 9.5 Körner and the half from the look at stage 10 (in a brief and a script head only);
- "nine things at three" for `thumb.js`;
- "nine sentences" at stage 6;
- "sand within seven miles" and "the note says ten miles", which I did not look for on the page.

## 3. Quotations

All word for word where I checked them; none cut so as to change its sense. Two are set in bold in their source: "**That eight rounds are enough** is not shown, and nothing records it when they are not", and "**In my view it may go out**, with these under "not done" or in the notes".

Checked:
- the visitor's "the page grew by 39 px once while I scrolled";
- the referee's "by a finger's scroll gesture" and "5.9 miles of carting";
- the page's old sentences in "Sentences taken back", as the reading report quotes them (the first as in item 6 above).

## 4. Left out

- **A stopped run.** `out28/crossing-check.stage9-stopped.out.txt` is kept and not told. No whole net check is kept between the eighth stage (12:27) and the one now running.
- **The stage 7 run** counted one fault as caught because the test did not finish (above).
- **The reading step's "What you have not thought of", three items neither told as mended nor listed:**
  - "The 2.9 and the 7.33 rest on measuring plates I could not see." The list has plate IV only.
  - "Exact edges for a keyboard. Four miles east of the town is "Ring 2" at "4.0 miles", while the table says gardens run "0.0" to "4.0"."
  - "The address's `#a=` and `#y=` set the state without limit while the slider stops at its end."
  
  I did not check whether the page was changed for the last two.
- **A claim in a brief that a report contradicted: none left untold.** The looser reason about convexity is told; "the landing step goes one way only" and ""Three kinds" of added points is one kind short" are told as parts 7 and 5.

## 5. Sentences I would not sign, and what I would sign

| As it stands | I would sign |
|---|---|
| "eight of them the referee's own" | "ten of them the referee's own" |
| "at 390, 360 and 320 px" | "at 390 and 360 px, and from the fourth visit at 320 as well" |
| "(the visitor, at every visit)" | "(the visitor, at each of its first eight visits)" |
| "five of them by the referee" | "four of them by the referee, and a fifth (part 2) met by it first as a last digit at 8 places" |
| "against nets fifty times as fine on twenty-five maps … and on sixteen drawn by rule" | "against finer nets (fifty times as fine; ten times for the ten long rivers; twenty-five for the sixteen drawn by rule)" |
| "mended ten times" (line 19) | "changed ten times, eight of them mendings" |
| "about a sixth of a second" | "about a fifth of a second" |
| "nine sentences the referee would not sign (below)" | "seven sentences the referee would not sign (below), and two of the visitor's questions" (if that is what the nine are) |
| Part 3, "0.04 mile" | the same, with "(by the script's head; no run of it is kept)" |
| "mine (`out28/thumb.js`) nine things at three" | the same, with "(no output of it is kept)", or keep one |

The first bullet of "Sentences taken back" I would sign with "(at the fifth stage "book of 1826 works out", which the referee would not sign either)". The pending sentence on the seventh stage I would sign with "one of them only because the test did not finish".
