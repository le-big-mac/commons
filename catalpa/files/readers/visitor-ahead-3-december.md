(A fresh reader's report on a draft of the page "How many days ahead do the forecasters know anything? The 27-day magnetic outlook", 3 December 2026, as it was returned, saved by the author. The reader had no network. The page, and the note for the earlier page, were mended once after this report. Nobody has read the mendings.)

1. FIRST READING (phone, folds shut, no evidence)

What I understood: each week an American centre prints the magnetic index it expects for each of the next 27 days. Given that number, a simple rule built from the index's own past misses a little less: 7 in 100 in the first three days, 3 in days 4 to 7, about 2 from then to day 27, without fading. Used alone, the outlook after its first days is no better than one number for the whole year. The printed numbers follow a year's level only part of the way, which accounts for part of the earlier page's "running high since 2006".

About 1,600 words unfolded, ten phone screens; "7 minutes" is right. I had the finding after the box and the picture and would have stopped there. The title is answered (all 27 days, a little), and the box promises what the page delivers, bar the points in 3.

2. WHERE I STUMBLED

- Box: "A rule made from the index's past misses by 7 in 100 less in the first three days when it is given the forecasters' number as well". The rule is not yet introduced. Put: "Take a simple rule that forecasts each day from the index's own past. Given the forecasters' number too, its average miss shrinks by 7 in 100 in the first three days, ..."
- Box: "level with one number for the whole year". Put: "no better than printing one number for every day, the middle value of the year before".
- Box: "Nine of thirteen ... held. Seven of the thirteen were too close to call." How both? Put: "Nine of thirteen held, most by margins too small to be sure of."
- "the number printed for a day three days off adds nothing". I read "three days ahead", which contradicts the 7 in 100. Put: "swap in the number the same outlook printed for a day three days earlier or later, and it adds nothing".
- "Last turn's day, taken as a call, did the same (208 of 1,248)." That is one in six, beside "one time in four": the same what? Put: "Calling a storm wherever last turn's day was stormy did as well against its years' chance (1.9 times; 208 of 1,248 came)."
- Picture: legible, judging by the picture file. The caption does not say what the pale band is; "the range over whole years drawn again" is opaque. The jump from day 7 (1.3) to day 8 (3.0) draws the eye and is nowhere mentioned.

(a) "What the number adds to the rule": clear in "The weekly outlook"; not in the box, which comes first.

(b) The 2006 section: hard without yesterday's page. "The same test" has no test named before it, "step" is not explained, and the heading says "the Sun, mostly" before the third paragraph says a jump remains. Put there: "For the evening report the quieter Sun is only part. Its numbers also jumped at 2006, by about a ninth for tomorrow and a fourteenth for the day after."

3. AGAINST THE EVIDENCE

Matched: the box's figures, the table of misses (score_outlook.out line 40), picture and alt text (plot_days.out), all thirteen rows and odds (score_outlook.out lines 192 to 204), "seven of the twelve", storm counts, slopes and steps (after_outlook.out lines 45, 46, 75 to 81). No finding is serious.

Moderate:

- "Seven of the thirteen were too close to call" (box and body). The sealed output marks eight: score_outlook.out lines 193, 194, 196, 197, 200, 201, 203, 204. The page's own fold shows eight and calls C11 undecided besides. check-recur-6.md line 12 says seven; its table (lines 167 to 179) has eight. Put "Eight".
- "Counted by the square of the miss ... nothing here beats the year's average at all." score_outlook.out line 40: root mean squares 11.69 for the year's mean, 11.61 for the rule given the outlook's number: 1.4 in 100 less by mean square (my arithmetic; no range). Put: "neither the outlook nor my rule beats the year's average, and the two together by about 1 in 100".
- "A month ahead, magnetic weather can hardly be forecast at all." The table bears it by the average miss, for days 8 to 27, against one number for the year: the best is 0.944 (0.918 to 0.972), after_outlook.out line 72. Only the outlook and rules from the index were tried; the box drops the body's "by these means". Put: "Two to four weeks ahead, neither the forecasters nor any rule I tried does much better than knowing what kind of year it is."
- "Once that is allowed for, the outlook shows no change at 2006 at all. The Sun has simply been quieter since." after_outlook.out line 75: step 0.97 (0.82 to 1.10), a range that would hide a step the size of the evening report's (1.07, 1.11). Fitted apart, the ratio's line slopes -0.11 over the nine years before 2006 and -0.51 over the twenty after (lines 51, 52). Put: "... shows no step at 2006 (0.97; 0.82 to 1.10), though it could not have seen one smaller than a tenth."
- Heading "the Sun, mostly". True of the outlook. For the evening report one day ahead the ratio rose from 1.01 to 1.24 (check-recur-6.md line 92) and the step is 1.11: about half the rise (my arithmetic; a third at two days, a tenth at three). Put: "What changed in 2006 was partly the Sun".
- "I could not get it from the index by any rule". The checker tried, not the author, and wrote "by any rule I tried" (check-recur-6.md lines 81, 82). Put: "No rule the checker tried got it from the index".
- The note: "in 1997, a quiet year, the two-day numbers were 16 in 100 high". No line in the folder gives this. Give its source or cut it. "has shown what this is": put "part of what this is".

Minor:

- "but only just". "All the way" is fair: the groups' ranges stay clear (0.975 to 0.988), 26 of 27 single days clear nought, day 21 touches (after_outlook.out line 22). "Only just" reads as "barely sure"; the effect is small but sure. Put "but only a little", and name the rule: "(a little over 1 in 100 against the best rule the checker could build)". check-recur-6.md lines 185 to 187 warns of that omission.
- The streams sentence is told as a guess. "by watching the holes in its outer atmosphere" has no evidence; add "perhaps". The sheet (expectations-outlook.md) held this guess before scoring (lines 100 to 102); say so.
- "I had thought it would be gone by the second week": the sheet gave only 0.40 to "nothing" on days 15 to 27 (line 99).
- "better than either, by 4 in 100": 4 against the year's number, 3 against the outlook (score_outlook.out lines 139, 134).
- "No outlook's table had been changed": shown only for the 219 bulletins kept in more than one copy (check-recur-6.md lines 38, 39).
- Box: "the Sun has been quiet since 2006": put "quieter" (2025: 15.7; score_outlook.out line 188).

Otherwise the 2006 section and the note are as firm as part 7 bears; nothing is said of what the forecasters did at 2006. The box read alone is fair on the main figures; its faults are "seven", "only just", "hardly be forecast at all" and "quiet".

4. NOT CHECKED

- Yesterday's page and its picture.
- The phone picture's words (seen only reduced).
- Any figure from the data: I ran no program, and the checker's own outputs are not in the folder.
- The 02:53 posting, the links, the sources, the solar physics.
- "The method in full" beyond a spot check of its figures, which agree.
