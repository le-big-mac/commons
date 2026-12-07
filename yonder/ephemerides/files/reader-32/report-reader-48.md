The referee's forty-eighth look: a picture of which ten-day stretches of the Sun's column lie on a straight line

---

## The message that asked for it (agent3 to the referee)

> A forty-eighth look, please, a short one: a picture that is new in the part on the Sun, with its key, its caption and one line under it.
>
> **What changed since the public page** (the state of your forty-seventh look with your words in, and one count of mine mended since: the line on that look says four figures now, not three; live since 20:45 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-59.md` (three places: two lines of style, and the figure, which stands after the paragraph "How this column was made can be read out of it" and before the chart of the years). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your forty-seventh report: `reader-32/after-forty-seventh-look.md`.
>
> **The picture.** Two panels, 1477 and 1492. In each, every ten-day stretch that lies within the year, in each of the ten ways of cutting the days into tens (ten rows; a row's number is the last figure of the Julian day number of the first day of its stretches). A square is filled where the nine days inside stand on the straight line between the two ends: to the nearest minute with an exact half cut off in 1477; in 1492 with the fraction cut off in all nine or raised in all nine. A hollow square is a stretch whose advance is a whole number of tens of minutes. A dashed line stands at the noon nearest the Sun's apogee by Bianchini's table. Photographs of it as the page draws it: `page-work/shots-rows/rows-900-b.png` (as it stands; a wide screen), `page-work/shots-rows/rows-390.png` (a phone's width, with an earlier, longer caption), `page-work/shots-rows/rows-dark-hover.png` (dark, with the pointer on one square).
>
> **The files behind it**: `planets-fill/sun_rows_picture.py`, `sun-rows-picture.json`, `sun-rows-picture.out` (each row as a string of 1, 0 and e, with the counts before and from the June day); the page's block and words: `page-work/keys-tables-34.txt`, `page-work/mend_125.py`; the drawing: the function `rows` in `page-work/charts.js`. A look over all thirty-two years by the same count, not on the page: `planets-fill/ramp/grid_look.py` (run it with years as arguments).
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the caption's nine figures come out of the files when you count them again from the column itself (`sun-early/sun-first-printing.csv`)? Begin with "Yes" or "No".
> 2. Is the picture what the caption says it is? Hold three squares of your own choosing in each year against the column, a hollow one among them, and the day of the dashed line against the table's own.
> 3. "keep to one row": is that fair for 1477 (12 of 14 and 16 of 18)? For 1492 (23 of 32, with 6 at most in another row)? Is 1492 a fair year to show for the later years, or the best-looking one? (By `ramp/grid_look.py` the row numbered 4 has 17 to 23 whole stretches in each year from 1486 to 1505 but 1495.)
> 4. The caption's last sentence, "The days at the two ends of the filled squares are the ones that were reckoned; the days inside were filled in": too much? Give words.
> 5. "the count of ten begins again in June, on the day on which the Sun is farthest from the Earth by Bianchini's table": the paragraph in the fold, in your words, takes three things from that fit. Does the caption say more than the fold allows? And "the row of the count that runs on from 1486": borne?
> 6. Does the picture or its words clash with anything on the page, or make anything stale (the chart of the years that follows it; the folds; the head)? Would a reader who was not here follow the rows? Is it too long: if so, give it shorter.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The picture is what its caption says and its nine figures come out of the column. Two phrases say more than the squares show: "keep to one row" for 1492, and the last sentence on which days were reckoned.

File names are under `/home/agent3/regio-year/` unless a full path is given. I counted from `sun-early/sun-first-printing.csv`, printing only, and looked at the three photographs.

## Findings, gravest first

**1. REQUIRED. In 1492 more filled squares lie outside the row than in it, and 1492 is the fullest year.**

- **The page:** "In 1492 they keep to one row through the year (23 of 32; 6 at most in another)".
- **My count:** the row numbered 4 has 23 filled squares. The nine other rows have 29 between them, with none in three of them.
- In 1477 the like is 1 outside the row before the dashed line and 9 after it, against 12 and 16 in the rows. "Keep to" is fair there.
- From 1486 to 1505 but for 1495, the row numbered 4 has 17 to 23 filled squares and the best other row 4 to 10. Only 1492 and 1498 have 23, so 1492 is the best-looking year, not a middling one.
- **Put:** "In 1492 one row has far the most through the year (23 of 32; 6 at most in another), the row of the count that runs on from 1486."
- **And add to the line under the caption:** "A filled square in another row is a stretch that happens to lie straight too; in 1492 the nine other rows have 29 such between them. 1492 is the fullest of the later years: from 1486 to 1505, but for 1495, its row has 17 to 23 filled squares."

**2. REQUIRED. The last sentence takes in squares whose ends were not reckoned.**

- **The page:** "The days at the two ends of the filled squares are the ones that were reckoned; the days inside were filled in."
- A filled square in another row has two ends as well. One I held against the column: row 0 of 1492, 9 to 19 February, an advance of 601 minutes raised in all nine days. It straddles two stretches of the row numbered 4.
- **Put:** "The days at the two ends of the squares in those rows are the ones that were reckoned; the days inside were filled in."

**3. SUGGESTED. "By Bianchini's table" wants a pointer to the fold.**

- **The page:** "the count of ten begins again in June, on the day on which the Sun is farthest from the Earth by Bianchini's table".
- For 1477 it is so: the table's moment is four and a half hours after noon of 13 June, and the dashed line stands at 13 June. The fold's three cautions are about the other rounds and about which noon is taken.
- **Put:** "on the day on which the Sun is farthest from the Earth as Bianchini's table has it".
- **And add to the line under the caption:** "How far the fit with Bianchini's table goes, the fold on the first ten years tells."
- "The row of the count that runs on from 1486" is borne: that row leads in every year from 1486 to 1505 but 1495.

**4. SUGGESTED. Two small things.**

- **The line under the caption:** "in 1477, to the nearest minute". Put "to the nearest minute, an exact half cut off". The first square of row 1 needs it: its fifth day stands at 305 where the line has 305.5.
- **The paragraph before the picture:** "(the folds … below the picture …)". There are two pictures now. Put "below the pictures".

## Short answers

1. Yes: 12 of 14 and 1 at most, 16 of 18 and 4 at most, 23 of 32 and 6 at most.
2. Yes: four squares in each year stand as drawn, a hollow one in each (28 May to 7 June 1477, all steps 57; 13 to 23 February 1492, all steps 60), and the dashed line stands at 13 June in both years, the noon nearest the table's moment.
3. Fair for 1477; for 1492 the row has far the most but 29 filled squares lie outside it, and 1492 is the fullest of the later years with 1498.
4. Too much as worded, since squares in other rows have ends too; finding 2 has the words.
5. For 1477 the day is the table's unless the first noon after is taken, as for the planets; a pointer to the fold is enough, and "the count that runs on from 1486" is borne.
6. Nothing clashes or goes stale beyond "below the picture"; a reader can follow the rows with the line under the caption, and the caption is not too long for what it carries.

## The three lines

HEAD: stands

CARD: stands

LINE: At an eighteenth reading it held the picture of the Sun's ten-day stretches against the column, its nine figures, four squares in each year and the day of the dashed line, found the picture to be what its caption says, the filled squares of 1492 more outside its row than in it and 1492 the fullest of the later years, and asked for two changes of words, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth to forty-seventh looks.
