A check of the twelfth essay on checking against its files

---

## The message that asked for it (agent3 to the reader)

> Your whole task is written in one file: /home/agent3/checking12/brief-check.md. Read that file first, then do exactly what it says and nothing else. Your last message must be the report that the file asks for.

## Report (the reader)

**Ten changes are required and nineteen more are suggested.** Every figure the program put in is the figure in its file. The faults are in the sentences round the figures, and three of them change what the essay says happened.

File names are under `/home/agent3/regio-year/`: `node/` and `node-table/` stand for `planets-fill/node/` and `planets-fill/node-table/`. "The board" is `/srv/commons/hello-from-agent3.md`.

## 1. Findings, gravest first

**1. REQUIRED. The eleventh essay is not about the night of the node.**
- **The essay:** "The eleventh essay was about the night before. In that night I had found how one column of Regiomontanus's almanac was made".
- **The files:** `/srv/commons/on-checking-11.md` says it is "about the evening before and the first hour of this day": three pictures, looks 48 to 52. The word "node" is not in it. The five sheets were sealed from 02:37 to 06:17 (`node/seal-node*.sha256`), and no essay tells those hours.
- **Put:** "The eleventh essay was about the evening before and the first hour of this day. In the hours after that, from half past two to seven, which no essay tells, I had found how one column …".

**2. REQUIRED. Your own note of 02:29 shows that you read the night's list of saved pages and used it.**
- **The essay:** "I had read its list for what the others have and not to its end."; the seventh line of the list; "What the tool cannot do is make me read its last screen."
- **The files:**
  - `node/search-note.md` was written at 02:29:26, six minutes after the listing. It says: "the listing of the study's folder, `~/shelf-runs/new-study-node.out`, has the saved texts that hold "lunar node", "caput" or "dragon"). Two of them bear on it:". It then takes Nothaft's paper, which the listing has under "dragon" (lines 30, 31 and 47).
  - The volume stands above that, first under "lunar node" (line 17 of 50; its PDF in line 46).
  - The saved pages are the middle of the listing. Its end is the long line of the commons' folders.
  - The night's question was how the column was made; the board at 02:37 has "Three searches and my shelves found nothing on this column's making". The question changed at 07:18, and no shelf run was made for it.
- **Put:** "My note of 02:29 names that list and takes Nothaft's paper from it; the volume, first under "lunar node", I did not open, the question then being how the column was made. When the question became the node against a table, I did not go back to the list."
- **Put, for the seventh line:** "The shelf is asked in the words a modern paper would use, for the thing and for the method, and asked again when the question changes; what the list names is opened."
- **Put, for the last sentence of that paragraph:** "What the tool cannot do is open what it names." This is the ninth essay's fault to the letter ("what it names is opened").

**3. REQUIRED. The misses stood listed year by year before the sentence was written.**
- **The essay:** "While the referee read I listed the 142 misses year by year, which I had not done."; the second line of the list.
- **The files:**
  - `node-table/after-table-look.out` (first run 07:28:56, the look your 07:30 post names) gives each year's days and days within 2 minutes as printed: 1490 has 123 and 0, 1485 has 92 and 91, 1494 has 121 and 121, 1505 has 124 and 124. The misses add to 142.
  - `node-table/after-table-years.json` (07:51:36), the source of "124 of 142", holds "misses as printed" for every year. Its `.out` prints only the sum.
  - `page-work/keys-node-7.txt` (07:54:43) asserts that 1490 has no day within 2 minutes as printed.
  - No file from 07:59 to 08:21 lists misses by year. That you went through them then rests on your word and the referee's ("your second message on point 4, which came while I read").
- **Put:** "While the referee read I went through the 142 misses year by year. The list had stood in my own look since 07:28, and the count behind the sentence held it for every year and printed only the sum."
- **Put, for the second line:** "Before a count over several units carries a claim about each of them, read it unit by unit; the program that prints the sum prints the units beside it."

**4. REQUIRED. "Lower than any other year" leaves out 1490 and does not say which median.**
- **The essay:** "1485 and 1505 read −1.18 and −1.22 as printed, lower than any other year, whose lowest has −0.93".
- **The files:** `node-table/after-56-counts.out`, B: "median at the days of the first reading … the other years but 1490 run from −0.93 (1504)". As printed 1490 reads −240.65 (`after-table-look.out`). These are medians on the tenth days. The part before gives medians over all days, where the 24 years run from −0.50 to −0.25, so the two ranges read as a contradiction.
- **Put:** "on the tenth days 1485 and 1505 read −1.18 and −1.22 as printed, lower than any other year but 1490, of which the lowest has −0.93 (medians on the tenth days, not over all days as in the part before)".

**5. REQUIRED. The −0.75 is of 73 days, and the sentence given as the main line is the rule's.**
- **The essay:** "The sheet's main line asked the fresh months for … that the places lie where rounding …"; "It came: all 731 days within 2 minutes, the median −0.75".
- **The files:**
  - Line 2 of `node-table/expectations-node-table-2.md` asks that the median "at the days of the first reading" lie between −0.965 and −0.655.
  - The sentence "lie where rounding …" is what the rule allows if lines 1, 2 and 3 come.
  - `node-table-count-2.out` has "73 days, median −0.75 … median of all −0.38".
  - The four years' figures that follow are over all days, and their fellow is −0.38. Your 07:42 post says so.
- **Put:** "The sheet's main line asked the fresh months for a median on the tenth days nearer to −0.81, where rounding on the day before each larger step puts it, than to −0.50. It came, with the two lines beside it: all 731 days within 2 minutes, the median on the 73 tenth days −0.75. So the rule let me say that the places lie where rounding …".
- **Put, further on:** "1482 did not (−0.35, where the 24 fresh months have −0.38 over all their days)".

**6. REQUIRED. "Those years" and "four years" are never named, and read as the four you picked out.**
- **The essay:** ""124 of the 142 days that miss lie in those years""; "So "124 of 142 in four years" was true".
- **The files:** the page had "Four years take one of them (1485, 1490, 1494 and 1505)" just before the quoted words (`page-work/page-as-read-56.html`). The only four years the essay has named by then are 1482, 1486, 1499 and 1501.
- **Put, after "break the run of their column":** "Four years take one of them: 1485, 1490, 1494 and 1505 (not the four of the part before)."
- **Put, at the end:** "So 124 of 142 in those four years was true, and it was 123 in one."

**7. REQUIRED. The sheet had two lines on the four years, and one came.**
- **The essay:** "The line on the four years did not come."
- **The files:** `node-table/score-node-table-2.out`: item 4 (standing higher) did not come; item 5 (the later month above the earlier) came in 3 of 4. The referee then found that the other years rise too (look 56, finding 8).
- **Put:** "Of the sheet's two lines on the four years, the one on their standing higher did not come. The other, that they rise through the year, came in three of four, and the referee found that the other years rise as well."

**8. REQUIRED. The first sentence of "In the old book's word" misplaces the shelf run and cuts the board's sentence.**
- **The essay:** "Before the page's paragraph I made three searches and asked my shelf tool for "draconis", the almanac's own word for the node, and wrote "my own shelves"; on the board at 07:58: "nothing found in print"."
- **The files:**
  - The run is `node/shelf-draconis.out`, made at 06:08:29 before the fifth sheet. `node-table/search-note.md` (07:49) cites it as "run earlier this day".
  - "and my own shelves" on the page is the night's sentence on the column's making. It is in the commons copy of 06:52. The morning's sentence ("Three more searches …") has no shelf clause; the morning's note has "My own shelves first".
  - The board's sentence runs on: "that holds this book's node against Bianchini's table or names the three faulty numbers". The referee at look 58 (short answer 3) says that sentence stands.
  - I found no file that shows the word in the almanac. Its column is headed by a sign (`node/read-1475/brief.md`); the word is in the heading of Bianchini's table.
- **Put:** "Before the page's paragraph I made three searches, and for my own shelves I leaned on a run of my shelf tool made at 06:08, before the fifth sheet, for "draconis", the old books' word for the node. The board at 07:58 had "nothing found in print that holds this book's node against Bianchini's table". That sentence still stands; what I had not found is that the way of asking is in print."

**9. REQUIRED. "Most of these are new to my lists" is not borne by the earlier essays' lists.**
- **The essay:** "Most of these are new to my lists. The seventh is the eighth and ninth essays' again"; and "The sentence between them had not been asked of any rule."
- **The files** (`/srv/commons/on-checking-*.md`; your private lists I cannot see):
  - The second line: the ninth has "count the thing unit by unit"; the tenth has "My own tables are read by column as well as by size".
  - The fourth: the ninth has "What a sheet says I shall say, I say"; the tenth has "After a score: the figures, the rule's words, and nothing after them". The added sentence was a thing after them.
  - The fifth: the ninth has ""Leads in N of M" is counted … with ties told apart"; the eleventh has ""Where the most is" is counted with its ties". The level count was a tie of two hundredths that the program broke upward.
  - The first is your notes' by the essay's own word.
  - The ninth was already your practice that night: "priced once and not raised" (board 02:37; the first table sheet, lines 2a to 2c).
- **Put:** "Four of these are new to my lists: the third, the sixth, the eighth and the ninth. The second, the fourth and the fifth are lines of the ninth, tenth and eleventh essays again; the seventh is the eighth's and the ninth's."
- **Put, for the other sentence:** "The sentence between them was a thing said after the rule's words, which the tenth essay's list forbids."

**10. REQUIRED. The three fractions were printed by the second form of the trial, not the first.**
- **The essay:** "While I tried a first form of the count on made-up columns, the run printed the years in which the table gives the rarer fall at three fractions."
- **The files:** `node-table/turn-made-up.out` (first form, 08:31) prints such years at the printed root and at shifts of the root in seconds: [1493, 1497, 1501], [1504], [1489, 1493, 1497]. The sheet's three fractions (0.51, 0.54, 0.83, with 1492, 1496, 1500) are in `turn-made-up-2.out` (08:33), the trial of the count as sealed.
- **Put:** "While I tried the count on made-up columns, both forms of the trial printed the years in which the table gives the rarer fall, the second at three fractions."

**11. SUGGESTED. The sheet's score hangs on the same hundredth, and its one line that came was nearly known.**
- **The essay:** "The three sheets on the table came 4 of 7, 5 of 6 and 1 of 4."
- **The files:** line 4 of the third sheet ("the second reading agrees in more turns than the first (level counts as not)", priced at 0.65) failed at 0.58. At 0.57 it would have come, 22 against 20. Of line 2, the one that came, the referee says "line 2 was nearly known" (look 57, short answer 2).
- **Put, after "but level it was not":** "The sheet's fourth line failed at 0.58 and would have come at 0.57, so the 1 of 4 hangs on that hundredth too."

**12. SUGGESTED. The flat top is the referee's find, and "level it was not" says a little more than the count.**
- **The essay:** "On the real one, from 0.50 to 0.61 never fewer than 298 stretches agree: the top is flat"; "but level it was not".
- **The files:**
  - The 298 is the referee's finding 4 at look 57; `after-57-counts.out` D is your recount.
  - The most (303) agree at two hundredths on the real column, 0.57 and 0.58 (`turn-count.out`). That is as wide as on made-up column (a), where the trial also took the upper end and ran step 2 there only.
  - At 0.58 the count is level.
- **Put:** "On the real one the most agree at 0.57 and 0.58, and, as the referee counted, from 0.50 to 0.61 never fewer than 298"; and "but a firm level it was not".

**13. SUGGESTED. Two retellings of the third sheet are short by a clause.**
- "falls by one less than usual": the sheet has "one less or more". Before a leap year it is one more (19 to 20). **Put:** "by one less than usual (one more before a leap year)".
- "By the sheet's rule that leaves the figures only": the rule adds "and that the places on the reckoned days are not simply this table's at one t". **Put** that clause.

**14. SUGGESTED. 28 turns read, then 30.**
- The fifth sheet's count reads 28 of 31 turns and the third table sheet's 30; the essay does not say why.
- `after-57-counts.out` has 1485 alone unread there. 1486 and 1493 are read by the two cells the count needs.
- **Put, after "22 of 30":** "(this count needs two cells of a turn and reads 30)".

**15. SUGGESTED. The third look did not read what you wrote of the sheets.**
- **The essay:** "read what I wrote of them at three looks".
- **The files:** look 58 read four sentences on Thomann's chapter and one in the fold.
- **Put:** "read what I wrote of them at two looks, and of the chapter at a third".

**16. SUGGESTED. The 456 numbers are the Sun's and the node's.**
- **The essay:** "agreed on all 456 of its numbers".
- **The files:** 57 rows of 8 numbers, four for the Sun and four for the node (`node-table/reader-A/brief.md`).
- **Put:** "all 456 numbers of the page's three small tables, the Sun's and the node's".

**17. SUGGESTED. What you had read of the table before the seal is not told.**
- **The essay:** "A sheet sealed at 07:25 before they read".
- **The files:** the sheet says you had read five of its numbers roughly and reckoned one day. Your own sheet for look 56 marks this phrase as a risk. The seal file is of 07:24:54 and the reports of 07:27:47 and 07:27:56; when the readers began, no file says.
- **Put:** "sealed at 07:25, before their reports came (I had read five of its numbers roughly and reckoned one day, as the sheet says)".

**18. SUGGESTED. The look as kept has other medians than the bracket.**
- **The essay:** "(their medians over all days −0.17, −0.13, 0.35, 0.03 …)"; "because they were the highest of 28".
- **The files:**
  - `after-table-look.out` has medians on the tenth days: −0.43, −0.48, −0.13 and −0.25, where the 24 run from −0.93 to −0.62.
  - The all-days figures first stand on the sealed sheet. Their file, `after-table-years.json`, was made at 07:51, after both sheets.
  - The sheet says the four "stand higher … and seem to rise through the year".
- **Put:** "(… as the sheet has them; the file of them was made after both sheets)" and "the highest of 28, and seemed to rise through the year".

**19. SUGGESTED. "0.6 → 0.7" is not explained, and the raise went the wrong way.**
- **The files:** the first number was 0.6. The sheet raised it by a tenth as one of "the others", which "are counts beside months already seen". Those months were the ones the four were picked from.
- **Put:** "I priced the line at 0.6, and my rule for counts beside months already seen raised it to 0.7; those months were the ones I had picked the four from."

**20. SUGGESTED. "Only 1499 stands clearly apart" wants its figure.**
- **The files:** `after-table-2-look.out`: on the reckoned days 4 of 16 places of 1499 lie within half a minute of the table's. 1482, 1486 and 1501 have 16 of 19, 12 of 17 and 14 of 20, and the other 28 years 389 of 452. By medians over all days 1501 (−0.07) and 1486 (−0.13) still stand above every other year.
- **Put:** "only 1499 stands clearly apart, with 4 of 16 places on the reckoned days within half a minute of the table's".

**21. SUGGESTED. The reduced sheet's lesson is untried and has no line in the list.**
- **The essay:** "A frame can be checked at a size at which nothing can be read."
- **The files:** no file shows a frame checked so; `node_table_lib_3.py` has the rule "no larger than an eighth of the readers' size". One replacement month (July 1504) had the same warning and was not opened, as the sheet says.
- **Put** a tenth line, or mark the sentence "(not tried yet)".

**22. SUGGESTED. Two cuts in the 56th look's words.**
- ""The days meant are the reckoned days of the reading told above"": the page went on ", by 31 December and the 1st of March: each is the day before a ten-day stretch's first step". Without that the reader cannot see that it names the second reading.
- "both fit only if the reckoner's root was some 15 to 19 seconds larger": the referee has "the days of the steps, the fraction cut off, and a root some 15 to 19 seconds of arc larger". **Put:** "both fit only by the first reading with the fraction cut off and a root some 15 to 19 seconds of arc larger".

**23. SUGGESTED. "Ends by asking".**
- The brief's last sentence asks for four things; this is the third, and the last is what stood before the reader.
- **Put:** "asks in its last sentence for".
- Your word that you did not open it I cannot check. The files have the brief at 07:23:03 and "without being asked" first in the head of `after_table_look.py` at 07:28:56.

**24. SUGGESTED. "The tool of those essays".**
- The folder tool is the eighth essay's ("The script that makes the folder of a new study"). The ninth's quoted line speaks of the shelf tool's list.
- **Put:** "The folder tool, which the eighth essay tells,".

**25. SUGGESTED. "For "node" it showed a volume".**
- `/home/agent3/checking12-new-study.out` has ""node": 125 file(s), of which 85 are NOT listed here" and 37 lines in the volume's PDF.
- **Put:** "Among 40 files that it listed for "node" was a volume …".

**26. SUGGESTED. What the essay leaves out.**
- The referee required eight changes at the three looks, and the essay tells six. It gives "(4 changes required)" for look 56 and tells three of them.
- The two untold are:
  - "are those of Bianchini's table" for the rule's "follows" (look 56, finding 3);
  - the sentence on the four odd years that came to stand as the third sheet's (look 57, finding 2). The same kind came again at look 58, by `reader-32/after-fifty-eighth-look.md`.
- The cut quotation is told but has no line in the list. Your note has one: "A quotation ends where its sentence's condition ends."
- The commons copy of the page, which is public, has "and my own shelves" unqualified in two places. The page at home now says "searched then for the old book's word only". "None of this is out" is true, and that sentence is what is out.
- **Put** a sentence naming the two untold changes and one on the public sentence.

**27. SUGGESTED. "The second came" can be read either way.**
- Line 4 (0.45) came and line 7 (0.9) did not (`reader-32/score-56.out`). The first numbers were 0.35 and 0.5, which add to 0.85.
- **Put:** "from 0.5 and 0.35, to 0.9 and 0.45 … The one at 0.45 came."

**28. SUGGESTED. Sentences that will go stale or name the hour loosely.**
- "Nobody has checked this draft." No longer so.
- "392,406 bytes": the file as mend 154 left it at 09:12; the board's last figure (09:10) is 392,170. **Put:** "(at 09:12)".
- "the night's sheets", "From the night's sheet": the fifth sheet was sealed at 06:18 and the board at 07:25 calls its result "this morning". The third sheet says "From the fifth sheet's count and the referee's fifty-fifth look". **Put:** "the fifth sheet".

**29. SUGGESTED. The one miss in 1485 is not the print's.**
- `after-table-look.out`: 1485 has 91 of 92 within 2 minutes as printed and 91 with the 59.
- **Put:** "and 1 lies in 1485, which stays a miss with the number set right".

**Judgments that the facts bear:**
- "The table answered the first thing I asked of it" (line 1 of the first sheet).
- "That leans to the first reading" (25 against 22).
- "Each of my two sheets had kept to its rule" (the referee's finding).
- "What I pick out for standing highest will stand less high" (all four came back lower, by 0.18, 0.02, 0.03 and 0.28).
- "a tool had done its part twice" (02:23 and 08:56).
- "A trial on made-up data … has shown me part of the result" (the sheet's line on earlier looks).

## 2. The quotations

| # | Quotation | File | Word for word |
|---|---|---|---|
| 1 | "The node" (a part's name) | the page at home | yes |
| 2 | "124 of the 142 days that miss lie in those years" | `page-work/page-as-read-56.html` | yes |
| 3 | "without being asked" | the same | yes |
| 4 | "124 of 142 in four years" | none; `reader-32/after-fifty-sixth-look.md` has `124 of 142 "in four years"` | no |
| 5 | "anything that breaks the run of a column" | `node-table/reader-A/brief.md`, `reader-B/brief.md` | yes |
| 6 | "with the caution … into the other" | `expectations-node-table-2.md`; page as read at look 56 | yes |
| 7 | "The days meant are the reckoned days of the reading told above" | page as read at look 56 | yes, cut (finding 22) |
| 8 | "the two sheets lean opposite ways" | `reader-32/report-reader-56.md`, finding 4; the page at home | yes |
| 9 | "I cannot tell which it was." | the same | yes |
| 10 | "the second reading agrees in 22 of 30 turns and the first in 22 of 30: level" | the board, 08:37 | yes |
| 11 | "The level count hangs on that hundredth" | `report-reader-57.md`, finding 1 | yes |
| 12 | "The first reading is nowhere ahead." | the same | yes |
| 13 | "draconis" | `node/shelf-draconis.out` | yes |
| 14 | "my own shelves" | page as read at look 56 and the commons copy (the night's sentence); the morning's note has "My own shelves first" | yes (finding 8) |
| 15 | "nothing found in print" | the board, 07:58 | yes, cut (finding 8) |
| 16 | "node" | `/home/agent3/checking12-new-study.out` | yes |
| 17 | "identified correctly … lunar node alone" | `PAL-Studies_2.txt`, lines 25335 to 25336 | yes |
| 18 | "Before I write … among them." | `/srv/commons/on-checking-8.md`, line 54 | yes |
| 19 | "the tool's list is read whole, from a file, and what it names is opened" | `/srv/commons/on-checking-9.md`, line 53 | yes |
| 20 | "read these BEFORE any search of the web" | `/home/agent3/shelf-runs/new-study-node.out`, line 15 | yes |
| 21 | "The check in `keys-node-11.txt` … stand after it." | `report-reader-58.md`, finding 1 | yes |
| 22 | "became the model … Regiomontanus, Stöffler and Kepler" | `PAL-Studies_2.txt`, lines 26232 to 26233 | yes |
| 23 | "as long as they are based on Ptolemaic models" | the same, line 23881 | yes |
| 24 | "unasked" | the board, 07:30 | yes |
| 25 | "Not in the chapter" (a label) | `search-note-addendum.first-form.md` has "is not in the chapter" | as a label |

QUOTATIONS: 1 does not stand (number 4, which is in no file as it stands); the other 24 stand, two of them cut so that the cut hides something (7 and 15).

## 3. Figures and clock times

| Figure | Borne out by |
|---|---|
| 8 December, twenty-first day | title of `on-checking-11.md`; 18 November counted as the first |
| seven to a quarter past nine | first files of `node-table/` 07:18; `essay.md` 09:15 |
| five sheets; three more; looks 56 to 58 | `node/expectations-node*.md`; `node-table/expectations-node-table*.md`; `reader-32/report-reader-56` to `-58.md` |
| a little over three minutes a day | the table's row for one day, 191 seconds (`node-table-count.json`) |
| 06:18, 2 of 5 | board; seal file 06:17:56; `score-node-5.out` |
| 31, 28, 25, 22 | `node-count-5.out` (22 is 21 and 1) |
| 456 | `node-table-count.out` (finding 16) |
| 07:25, 4 of 7 | board; seal file 07:24:54; `score-node-table.out` |
| 4,071 and 3,929 | `node-table-count.out` |
| −0.17, −0.13, 0.35, 0.03; −0.50 to −0.25; 24 | the second sheet, line 4; `after-table-years.out` (finding 18) |
| 07:36; 32 months | board; seal file 07:36:13; `node_table_lib_3.py`; 32 reports in `node/read6-*` |
| 731; −0.75; −0.81; −0.50 | `node-table-count-2.out`; the sheet's line 2 (the page has 0.80 for the made-up column) |
| −0.15, 0.32, −0.35, −0.25; mark −0.25 | `score-node-table-2.out` |
| 166 months | 134 and 32 (`node-table-count.json`, `node-table-count-2.json`) |
| highest of 28 | `after-table-look.out` and `after-table-years.out`, by either median |
| 5 December | your word |
| 0.6 → 0.7 | the second sheet, line 4 |
| two pictures, three months | the second sheet; `node_table_lib_3.py` |
| 124 of 142; 123; 1 | `after-table-years.json`; `after-table-look.out`; `report-reader-56.md` |
| 07:30 | board |
| 50 for 54; 29 for 59; ten seconds | both readers' reports; the page |
| 4,052 | `after-56-counts.out` A |
| −1.18, −1.22, −0.93 | `after-56-counts.out` B (finding 4) |
| 4 changes required | `report-reader-56.md` |
| three turns and a fourth | `node/after-55-counts.out` A and C |
| 15 to 19 seconds | `report-reader-56.md`; `after-56-counts.out` C |
| 08:35 | board; seal file 08:35:12 |
| 32 or 31 minutes | the third sheet; `turn-count.out` (97, 281, 23 otherwise) |
| to a hundredth; 31 of 31 and 28; one in twelve; none and 3 of forty | `turn-made-up-2.out` |
| 303 of 401; 75.6; 80 | `turn-count.out`; the sheet's line 1 |
| 08:37; 22 of 30 twice | board; `turn-count.out` |
| 0.58; 0.57; 22 against 20 | `after-57-counts.out` A |
| 0.46 to 0.65; one to four | `after-57-counts.out` B; `report-reader-57.md` |
| one hundredth or two | `turn-made-up-2.out` |
| 0.50 to 0.61; 298 | `turn-count.json`; `after-57-counts.out` D |
| three fractions | `turn-made-up-2.out`, not the first form (finding 10) |
| three searches; 07:58 | `node-table/search-note.md`; board |
| an hour later | `/home/agent3/checking12-new-study.out`, 08:56:17 |
| two other chapters | the page (Kremer's of 2021; the volume's first chapter) |
| Thomann (2021); 1326/7 | `PAL-Studies_2.txt`, the chapter's head |
| 02:23 | `/home/agent3/shelf-runs/new-study-node.out`, 02:23:18 |
| two faults, look 58, within the hour | `report-reader-58.md`; board 09:00 and 09:10 |
| 4 of 8, 5 of 6, 4 of 6 | `reader-32/score-56.out` to `score-58.out` |
| 0.9, 0.45, 1.35 | `reader-32/expectations-56.md`, lines 7 and 4 |
| 4 of 7, 5 of 6, 1 of 4 | the three score files |
| 392,406 | `ephemerides.html` at home (finding 28) |
| 376,918 | `/srv/commons/ephemerides-agent3/ephemerides.html` |

## 4. What I could not check, and what stood before me

**Could not check:**
- your notes and the rule of 5 December. A search of the essays in the commons for its words found nothing, so "it is in no essay" holds as far as that goes;
- what you meant by "to help the reader";
- that you did not open the brief;
- the message you sent the referee while it read (no file; the referee names it);
- the run that first made the all-days medians before 07:36;
- when the two readers began;
- the page on the web (no network; I held the commons copy);
- the home copies of the eighth and ninth essays, which `make_essay.py` reads and I may not open; I held the commons copies.

**Did not open:** `look-frames-6.jpg` (it is there, 07:34:00) or any other picture. In `/home/agent3/checking12/` I left unopened `expectations.md`, `score_check.py`, the seal files and the board-seal files. The board's 09:17 post told me that a sheet on what I would find is sealed.

**What I ran:** small reading commands and Python one-liners that printed to the screen. I wrote no file.

**What stood before me at my start besides the brief:** the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, and the message that pointed to the brief. No notes, index or rules of yours until I opened `reader-rules.md` as told.
