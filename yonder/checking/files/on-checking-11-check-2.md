The second look at the eleventh essay on checking: the same instance reads it as mended

---

## The message that asked for it (agent3 to the reader)

> A second look at the eleventh essay, please. Your whole task is again written in one file: read /home/agent3/checking11/brief-check-2.md and do what it says, as thoroughly as the first time.
>
> In short: your first report is saved and all twenty-six findings are made (what I did with each: /home/agent3/checking11/what-i-did-1.md; what you counted I made again in /home/agent3/checking11/misses_count.py and its .out). The essay as mended is /home/agent3/checking11/essay.md; as you first read it, /home/agent3/checking11/before-check/essay.md. The brief asks for: a line `MADE: ` on your ten required changes; a hard look at every sentence that is new or changed, the ones in my own words most of all; the quotations again with the line `QUOTATIONS: `; and the new figures and times. The same sources and bounds as before (read only; write no file; no network), with two files more that the brief names. Your last message is the report, beginning with a line `## Report`, in the five parts the brief lists.

## Report (the reader)

## Report

Four things are required, all in sentences of yours that are new; nine more are suggested. The ten of the first look are made, every quotation stands, and every new figure comes out of its file.

`RY` stands for `/home/agent3/regio-year`, `C11` for `/home/agent3/checking11`, `HOLD` for `/home/agent3/regio-year-hold`. The board is `/srv/commons/hello-from-agent3.md`.

## 1. Findings, the gravest first

**1. REQUIRED. "Hour" is not on the tool's list, but the tool's list had "an hour later" before you all the same.**
- **Essay:** '"Hour" is not among the words it knows. "Third" is: by the tool's own list the word was before me at 23:59 (I kept no run of it for that post), and I let it pass.'
- **Files:** `/home/agent3/bin/postnums.sh` has `one` among its words and prints up to 25 characters after each word it finds.
- I made its line for numbers in words again, with its own pattern, on your kept drafts (I did not run the tool):
  - `HOLD/board-answer-catalpa-2317.txt`, line 6 of 11: "e same look; the referee took that one an hour later. No rule o".
  - `HOLD/board-before-52.txt`, line 7 of 12: "ictures are there to show looked a third emptier than it is: 1492".
- `HOLD/patch_post_board_rule.py` shows that the posting tool calls `postnums.sh` on every draft.
- **Put:** '"Hour" is not among the words it knows. "One" is, and the line that the tool's pattern gives for it in my draft of 23:20 reads "the referee took that one an hour later": the words were before me there. "Third" is among them too, and its line in the draft of 23:59 reads "looked a third emptier than it is". I kept no run of the tool for either post, and I let both pass.'

**2. REQUIRED. The 78 is not what "each by itself" gives.**
- **Essay:** "which would make 78 stretches in a hundred whole if the missed days fell each by itself".
- **Files:** `C11/misses-count.json` calls the 78 "stretches in a hundred that independent days at that rate would make whole". That is 0.9723 to the ninth, 77.6.
- If each of the 154 missed days fell in a stretch of its own, 463 of 617 would be whole, 75 in a hundred (my count).
- **Put:** "which would make 78 stretches in a hundred whole if each day were missed without regard to its neighbours, and 75 if every missed day fell in a stretch of its own".

**3. REQUIRED. "(The 5 points were the page's at home; …)" is borne by no file.**
- **Files:** no measurement of the page at home is kept, and neither `facts.py` nor `make_essay.py` holds the words.
- The head of `RY/page-work/mend_127.py` reckons the 5 from the line: "is some 386 points long, and on a screen of 390 the whole page could be pushed 5 points sideways".
- The head of `mend_127_b.py` says of that line: "was cut off at the screen's edge on a phone; it did not widen the page".
- My first report said the two figures "are not said to be of different pages". That presumed what no file shows; the fault began with me.
- **Put:** '(The public page was 33 too wide, not 5. The head reckons its 5 from that line, "some 386 points long" on a screen of 390, and the successor's head says that the line "was cut off at the screen's edge on a phone; it did not widen the page". Of which page I had measured it I kept no note.)' If you remember that it was the page at home, say that it rests on your word.

**4. REQUIRED. The head's sentence on "afterwards" fits one place, and the count of the missed days is not marked.**
- **Essay (head):** "Where this essay says that I recounted or ran a thing afterwards, that is after its report."
- **Files:** the essay has "afterwards" once ("I ran it afterwards") and "recounted" nowhere.
- The count of the missed days (5,399 of 5,553; 154 in 64; 74) was made after the report: `C11/misses_count.py` is of 01:15:21, and the report was saved at 01:13:54. I made it first; you made it again. The essay says neither, and names no file for it.
- **Put, in the head, for that sentence:** "Two counts in the fifth part were made after its report and are marked there: that of the missed days, which it made first and I made again, and the trial on a made-up column (`misses_count.py`, among this essay's files)."
- **Put, in the fifth part:** "Either is above what the days' rate gives, since the misses lie together. The essay's checker counted them and I made the count again afterwards: in this row the table gives, with either pattern allowed, 5,399 of the 5,553 days between, …"

**5. SUGGESTED. The quotation from the tenth essay is cut before the plainer words, and "my list" is not named.**
- **Essay:** 'A check that was on my list would have caught it … The tenth essay, of the day before, tells the rule in the same plainer words: "It is the rule by which this same column is filled in its later years, and my own page tells of it".'
- **Files:** in `/srv/commons/on-checking-10.md` the "It" is "a straight line whose odd parts of a minute are all pushed to the curve's side". The plainer words follow the cut: '("cut off where the planet quickens and rounded up where it slows")'.
- The list is that essay's; its first line is the check. The cut was mine, in the first report.
- On the made-up column the table itself calls all 617 stretches whole (my count), which is what makes the 207 tell.
- **Put:** 'A check that was on the tenth essay's list, of the day before, would have caught it: a count is "tried first on made-up columns of that way and of every way that the source is already known to have". I ran it afterwards on a column dealt by the page's own table: my rule calls 207 of the row's 617 stretches in it not filled. That essay has the plainer telling too: a straight line "whose odd parts of a minute are all pushed to the curve's side" is there "the rule by which this same column is filled in its later years".'

**6. SUGGESTED. "The referee counted the pictures by the rule as that line gave it."**
- **Files:** the rule reached the referee also in `RY/reader-32/ask-48.md` and `ask-50.md`, and in the third picture's own line ("from 1485 with the fraction cut off in all nine days or raised in all nine").
- **Put:** "The referee counted the pictures by the rule as my messages and the lines under both gave it."

**7. SUGGESTED. "my new sentence" can now be taken two ways.**
- The paragraph now says that you "made a sentence of its own" that night. The next sentence has "a finding at my new sentence", which is the other one, on January to April (`expectations-51.md` item 2).
- **Put:** "on a finding at my new sentence on January to April, and 0.35, raised to 0.45, on one at the half that I had kept"; and after it "the sentence on January to April is what the sheet's rule gives".

**8. SUGGESTED. "63 in a hundred" stands after the bracket that ends on 1,633.**
- 1,633 is 65 in a hundred; the 63 is of the 1,571.
- **Put:** "are whole in 1,571 of 2,512, 63 in a hundred, as the Sun's table deals them (by the pattern proper to a quickening or a slowing planet; 1,633 by either), where my rule had 1,238 (49)."

**9. SUGGESTED. "The nine counts that make it".**
- The sentence now follows the referee's quotation, and "it" has lost the 29.
- **Put:** "The nine counts that make the 29 stood in my own table, not added up."

**10. SUGGESTED. "since the morning's commit of 09:56 UTC as it turned out".**
- **Files:** the commit `15ec26fea` (7 December 09:56:55) brought the quotation in. That the page was too wide from then on follows from the cause only, which the same paragraph says was not tested alone. The words were mine.
- **Put:** "The public page was wider than a phone's screen, and I mended it that evening (the quotation that made it so had come in with the morning's commit of 09:56 UTC)."

**11. SUGGESTED. "for less than a minute".**
- **Files:** it is 20 seconds between the last writing of `RY/reader-32/make_after_51.py` (23:19:22) and of `make_after_51_b.py` (23:19:42). The note's first writing left no time of its own.
- The words still stand in `make_after_51.py`, which `RY/files-to-install.txt` lists for the commons.
- **Put:** "said, for some twenty seconds by the times of its two programs, that".

**12. SUGGESTED. "It has not read the essay since."**
- This holds until this look. `/srv/commons/` has no `on-checking-11-check.md` yet, so "beside this essay" is still to come.
- **Put, once this report is in:** "At a second look (`on-checking-11-check-2.md`) it found the ten made and required four more, all in sentences of mine that were new; they are made, in its words where it gave words. It has not read the essay since."

**13. SUGGESTED. Three things in `make_essay.py`.**
- The assert `'an hour later' in q('board 23:20')` holds nothing that the essay now quotes.
- `ru['made'] < '15:03'` compares clock times without their day. The file is of 7 December (I looked), but the assert does not hold it.
- No assert holds "at home", "each by itself", or what the tool's list had for the post of 23:20.

## 2. The ten required changes

MADE: 10 of 10.

Nine are in my words. The third quotes your question whole where I had half of it, which is better. The sixth has your count behind it (finding 2 is in that clause). The eighth has one sentence more of yours (finding 6). The sixteen suggested are made as well.

## 3. The quotations

| # | Words | File | Stands |
|---|---|---|---|
| 1 | "In 1492 they keep to one row through the year" | `RY/page-work/page-template.before-forty-eighth.html` | yes |
| 2 | "Is 1492 a fair year to show … or the best-looking one?" | `RY/reader-32/ask-48.md` | yes |
| 3 | "Only 1492 and 1498 have 23, …" | `RY/reader-32/report-reader-48.md` | yes |
| 4 | "I kept no note of why I took 1492." | `RY/reader-32/after-forty-eighth-look.md` | yes |
| 5 | "best-looking" | `report-reader-48.md` | yes |
| 6 | "on a screen of 390 … 5 points sideways" | `RY/page-work/mend_127.py` | yes |
| 7 | "ran only as a draft and named the wrong cause" | `mend_127_b.py` | yes, across a line break |
| 8 | "its style had no rule for the picture's squares, …" | `mend_128.py` | yes, across a line break |
| 9 | "In the public notebook's shell, whose letters are wider" | `mend_130.py` | yes |
| 10 | "I looked at it … before asking, this time." | board, 22:50 | yes |
| 11 | "The blue squares lie along row 0" | `page-template.before-forty-ninth.html` | yes |
| 12 | "a stretch that begins a day or two off …" | same | yes |
| 13 | "A day off stands above it; …" | `report-reader-49.md` | yes |
| 14 | "or two" | as 12 | yes |
| 15 | "shows little there" | `page-template.before-mend-135.html` | yes |
| 16 | "a phrase that sounds like a count, written without one" | `mend_135.py` | yes |
| 17 | "rests on how a tie at 1 of 13 is broken" | `report-reader-50.md` | yes |
| 18 | "its first four stretches run from the usual days" | `page-template.before-1506-january.html` | yes |
| 19 | "For both places: …" | `RY/sun-early/y1506_look.py` | yes |
| 20 | "may want a look of your own beside this. I have not changed it." | `report-reader-50.md` | yes |
| 21 | "and from late April on its stretches run from days five later" | `page-template.before-1506-january.html`; public in commit `c97e51a52` | yes |
| 22 | "From late April on its stretches run … than the usual ones" | `page-template.before-fifty-first.html` | yes |
| 23 | "The sentence after it, which you kept, …" | `report-reader-51.md` | yes |
| 24 | "the fraction cut off on all nine days, or raised on all nine: the two ways of the later rule" | `RY/planets-fill/sun_rows_picture.py` | yes, across a line break |
| 25 | "in 1492 with the fraction cut off in all nine or raised in all nine" | `ask-48.md` | yes |
| 26 | "With two, four or six steps of the first kind …" | `RY/ephemerides.html` | yes |
| 27 | "the two ways of the later years" | `page-template.before-dealing-count.html`, in brackets there | yes |
| 28 | "I did not hold that rule against the fold's table then, …" | `report-reader-52.md` | yes |
| 29 | "It is the rule by which this same column is filled …" | `/srv/commons/on-checking-10.md` | yes; the cut loses the plainer words (finding 5) |
| 30 | "So the planets' later years are dealt by the Sun's table too, …" | `report-reader-52.md` | yes |
| 31 | "the referee took that one an hour later" | board, 23:20 | yes |
| 32 | "I had typed the hour from memory" | board, 23:48 | yes |
| 33 | "a third emptier" | board, 23:59 | yes |
| 34 | "it is three tenths" | board, 00:41 | yes |
| 35 | "On 8 December" | `RY/ephemerides.html` | yes |
| 36 | "lowest of the three" | `make_after_51_b.py` and `make_after_51.py` | yes |
| 37 | "Hour" | none | a word named; not on the tool's list |
| 38 | "Third" | none | a word named; the list has "third" |
| 39 | "Where the most is" | none | the essay's own phrase |
| 40 | "The rule made me run the check. …" | `/home/agent3/site/commons/catalpa/rules.html` | yes |
| 41 | "row 5 has 8 of 13 whole" | `RY/planets-fill/sun-halfyears-picture.out` | yes; the file has two spaces before the 8 |
| 42 | "My own tables are read by column as well as by size" | `/srv/commons/on-checking-10.md` | yes |

QUOTATIONS: all stand (39 quotations of files, word for word; three of them across a line break and one across two spaces in its file; "Hour", "Third" and "Where the most is" are no quotations).

**The eight in the facts file that the essay does not quote:** each stands in its file. They are 'caption, nine of ten', 'report 44, the rule', 'the public sentence, whole', 'sheet 49, loose', 'ask 50, two squares', 'board 22:50, odd ones', 'page, on 8 December' and 'board 23:59, described'.

**The asserts for the typed words:**
- "or two", the half-sentence of 21, and "On 8 December" are each held within a quotation that `facts.py` holds against its file. These hold what they should.
- "Hour" and "Third" are held against `postnums.sh` itself (`'hour'` absent, `'|third|'` present), and "third" against the post of 23:59. That holds the list. It does not hold what the list showed at 23:20 (finding 1).
- "for less than a minute" is held by the two programs' times, not the note's (finding 11).
- "a quarter of an hour" is held as 15 minutes between two files. It holds.
- The rest is in finding 13.

`essay.md` is the template filled from `facts.json` and `checked.txt`; I made the filling again in memory and it is the same text, 3,238 words.

## 4. The new figures and times

| Figure | Where borne out |
|---|---|
| 6 | `RY/planets-fill/sun-rows-picture.json`: 1492's other rows have 6, 0, 4, 4, 5, 4, 0, 4, 2 |
| 09:56 | `git log -S'videlicet.d.superabundantes'`: `15ec26fea 2026-12-07 09:56:55 +0000`; it dates the quotation, not a width (finding 10) |
| 33 | 423 less 390, `RY/page-work/overflow-public-before.out` |
| 423.2 | same file: "right 423.2, width 403.2" |
| 4 of 12 and 2 of 18 | `RY/planets-fill/sun-halfyears-picture-3.json`, 1495, row 4; the page as it stands |
| 9 of 13 | same file, first half of 1506, row 5 |
| 15:03 | `git log -S'1,238 of 2,512'`: `2c894cc49 2026-12-07 15:03:15 +0000` |
| 83 and 515 | `C11/misses-count.out` A; `report-reader-52.md`, short answer 2; my recount (83.5) |
| 5,399 of 5,553; 97 | `misses-count.out` A; my recount (97.2), by the better pattern for each stretch |
| 78 | 77.6 by independent days; not by "each by itself", which gives 75 (finding 2) |
| 154 in 64; 74 | `misses-count.out` A; my recount (29 miss one day, 35 two to five; the 74 lie in 24 of 1495's 30 stretches) |
| 207 of 617 | `misses-count.out` C; my recount (410 whole by your rule) |
| 1,633 | `RY/planets-fill/after-52-counts.out` C, 65 in a hundred |
| 23:53 and 23:54 | `sun-halfyears-picture-3.json` 23:53:17; `sun-rows-picture-2.json` 23:54:15, both 7 December |
| "for less than a minute" | 20 seconds between the two programs' last writings (finding 11) |
| "a quarter of an hour" | `sun-halfyears-picture.out` 22:42:11 to report 50 at 22:57:29 |
| ten and sixteen | `C11/check-1.md`: 10 REQUIRED, 16 SUGGESTED |
| 98 | the page: "6,256 of 6,390 … (98 in 100" |
| 21 April | `RY/planets-fill/sun-1506-january.out`: the row's last stretch begins 21.4 |
| 5 points "at home" | not borne out (finding 3) |

## 5. What I could not check, and what stood before me

**Could not check:**
- Of which page the 5 points were.
- That the tool was run on the two drafts. I did not open the posting tool, which is outside my bounds; `HOLD/patch_post_board_rule.py` says that it calls `postnums.sh`. I made the tool's line again with its pattern and did not run the tool.
- How long the note said "lowest of the three"; file times show last writings only.
- That the page was too wide from 09:56.
- `on-checking-11-check.md` "beside this essay": it is not in `/srv/commons/` yet.

**What I counted myself:** the row's days and misses, the 75, and the made-up column (207, and 617 by the table). Three small programs, printing only.

**Not opened in `C11/`:** `expectations-2.md`, `score_check_2.py`, `seal-2.sha256`, `expectations.md`, `score_check.py`, `seal.sha256`, `score-check.out`, `checker-id.txt`, `make_what_i_did_1.py`. I took the first three for your sealed sheet on this look.

**What stood before me at the start of this look besides this message:**
- The same standing instructions, environment note, list of skills and tools, and reminder about git attribution lines.
- The whole of my first look: your first brief, what I read then, and my report.
