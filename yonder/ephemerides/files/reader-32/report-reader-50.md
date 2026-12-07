The referee's fiftieth look: a picture of all thirty-two years of the Sun's column, half-year by half-year

---

## The message that asked for it (agent3 to the referee)

> A fiftieth look, please, a short one: a third picture, new in the part on the Sun, with its caption and one line under it.
>
> **What changed since the public page** (the state of your forty-ninth look with your words in: `reader-32/after-forty-ninth-look.md`; live since 22:38 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-63.md` (one place: the figure, which stands under the picture of 1477 and 1492 and its line, before the chart of the years). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`.
>
> **The picture.** One panel on an axis of time, 1475 to 1506. Each year is cut at its June day (the noon nearest the Sun's apogee by Bianchini's table, the dashed line of the picture above it) into two half-years: 64 columns. A column has ten squares, the ten rows of the picture above (a row's number is the last figure of the Julian day number of the first day of its ten-day stretches). A square's blue is the share of that row's stretches, among those that lie within the half-year, whose nine days between stand on the straight line: none grey, all full blue. "On the straight line" is counted as in the picture above, by the way of the stretch's year: to the nearest minute with an exact half cut off in the years to 1484; from 1485 with the fraction cut off in all nine days or raised in all nine. Stretches whose advance is a whole number of tens of minutes are left out. Photographs of it as the page draws it: `page-work/shots-halves/home3-390.png` (a phone's width), `home3-900.png` (wide), `home3-760-dark.png` (dark, with the pointer on one column); and in the public notebook's shell: `page-work/draft-135/public-390.png` and `public-320.png`.
>
> **The files behind it**: `planets-fill/sun_halfyears_picture.py`, `sun-halfyears-picture.json`, `sun-halfyears-picture.out` (for each half-year the row with the largest share and the next one); a second count beside it, with any of the three ways allowed in every year, which the page names and does not draw: `sun_halfyears_picture_2.py`, `sun-halfyears-picture-2.json`, `sun-halfyears-picture-2.out`; the page's blocks and words: `page-work/keys-tables-39.txt`, `keys-tables-40.txt`, `page-work/mend_134.py`, `mend_135.py`; the drawing: the function `halves` in `page-work/charts.js`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the caption and of the line under it come out when you count them again from the column itself (`sun-early/sun-first-printing.csv`): 9 of the ten June days and 7 New Years; 38 of 40; 18 of twenty with 50 to 100, and 8 and 12; 50 to 93 and 9 to 50; 3 of 12 and 2 of 18; 21; 43 and 38; 9 to 20? Begin with "Yes" or "No".
> 2. Is the picture what the caption says it is? Hold three columns of your own choosing against the column of the book, one of the first ten years, one of 1486 to 1505 and one of the odd ones, by the numbers in the page's own script (`FIG.halves`) and by a photograph.
> 3. "In the first ten years the bluest square changes its row at 9 of the ten June days and keeps it over the 7 New Years from 1478 to 1484: the count of ten begins again each June": borne? In the first half of 1476 two squares are alike at 1 of 13. Give words if it wants them.
> 4. "1476, the first half of 1485, 1495 and 1506 show no such row, or another": fair to each of the four? Give words.
> 5. The line under the caption, sentence by sentence: anything too much, loose or wrong? In particular the sentence on 1495 (it leans on the fold's "the fractions are rounded now up and now down"), "1506 moves its tenth days", "two neighbouring rows nearly alike", and whether the choice of the year's own way, which leaves 1495 pale, is fair to a reader or wants the second count drawn in its place.
> 6. Does the picture or its words clash with anything on the page, or make anything stale (the picture above it and its line; the chart of the years below it; the folds)? Is it one picture too many for this part: if so, say which should go. Too long: give it shorter.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the heading of the part on whose tables, where your looks are told, for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The picture is what its caption says and every figure of the caption and of the line under it comes out of the column. Three things in the words want mending: a count that rests on a tie, and what is said of 1495 and of 1506.

File names are under `/home/agent3/regio-year/` unless a full path is given. I counted from `sun-early/sun-first-printing.csv`, printing only, and looked at the wide photograph.

## Findings, gravest first

**1. REQUIRED. "9 of the ten June days" rests on how a tie at 1 of 13 is broken.**

- **The page:** "In the first ten years the bluest square changes its row at 9 of the ten June days and keeps it over the 7 New Years from 1478 to 1484".
- **My count:** the tenth June day is 1476's. In its first half-year three rows are alike at 1 of 13 (the rows numbered 1, 3 and 7), and the program takes 7, which is also the second half-year's row at 2 of 17. Broken another way the count would be 10 of ten.
- The nine years that have rows change at every June day, and the seven New Years stand.
- **Put:** "In the nine of the first ten years that have rows, the bluest square changes its row at every June day, and it keeps its row over the 7 New Years from 1478 to 1484: the count of ten begins again each June."

**2. REQUIRED. The sentence on 1495.**

- **The page:** "1495 is filled between the same tenth days as its neighbours, but its fractions are rounded now up and now down, so that this count, which asks for one way through a stretch, shows little there".
- "One way through a stretch" is what the fold's count asks too: one height, any height. What this count asks from 1485 is that the fractions be cut off or raised throughout.
- **In the first half-year the row does not stand out by either count:**

| Count | Row 4, first half | Rows 2 and 3, first half | Row 4, second half | Best other, second half |
|---|---|---|---|---|
| The picture's | 3 of 12 | 6 of 14 and 4 of 11 | 2 of 18 | 3 of 16 |
| The fold's looser one (any one height) | 9 of 12 | 8 of 14 and 8 of 11 | 12 of 18 | 9 of 16 |

- So "the same tenth days" is borne for the year by the fold (27 of 36 against 23 at most) and here for the second half-year, not for the first.
- **Put:** "1495 is filled between the same tenth days as its neighbours by the fold's looser count, which lets a stretch be cut at any one height; this count, which from 1485 asks for the fractions cut off or raised throughout, shows little there (in the row numbered 4, 3 of 12 stretches in its first half-year and 2 of 18 in its second; in its first the rows numbered 2 and 3 have more, 6 of 14 and 4 of 11)."

**3. REQUIRED. "1506 moves its tenth days" does not tell what the picture shows.**

- **The page:** "1506 moves its tenth days."
- **The picture:** the bluest square of its first half-year is in the row numbered 5 (8 of 13), a day after the usual row, which has 3 of 11. The second half-year has the row numbered 9 (9 of 17), five days after the usual one.
- Row 5's stretches begin on 1 January. By the fold's looser count all 13 of them before the June day are straight, and all 17 of row 9 after it.
- **Put:** "1506 moves its tenth days: in its second half-year they stand five days later than its neighbours' (the row numbered 9, 9 of 17), and in its first the row numbered 5, whose stretches begin on 1 January, has the most (8 of 13; the usual row 3 of 11)."
- The fold's "its first four stretches run from the usual days" may want a look of your own beside this. I have not changed it.

**4. SUGGESTED. The second half of 1485 belongs with the odd ones.**

- **The page:** "1476, the first half of 1485, 1495 and 1506 show no such row, or another".
- The second half of 1485 has its bluest square in the row numbered 3 (6 of 14), with row 4 beside it (6 of 16). It is in neither of the caption's two groups.
- **Put:** "1476, 1485, 1495 and 1506 show no such row, or another".
- **And in the line under:** "its second half has the rows numbered 3 and 4 nearly alike (43 and 38)".

**5. SUGGESTED. Two small things in the line under.**

- "to the nearest minute in the years to 1484": put "to the nearest minute, an exact half cut off", as the line of the picture above has it.
- The year's own way is fair once the line says what it does to 1495. The second count would show 1476's faint rows (5 of 14 in the row numbered 6) and 1495's second half (8 of 18 in row 4), but it shades the other rows more and loses the second half of 1497. I would not draw it instead.

## Short answers

1. Yes: 9 June days and 7 New Years, 38 of 40, 18 of twenty with 50 to 100, 8 and 12, 50 to 93 and 9 to 50, 3 of 12 and 2 of 18, 21, 43 and 38, and 9 to 20.
2. Yes: five columns stand in the page's script as in the file and as I count them (1480's second half, 17 of 18 in row 2; 1498's first, 10 of 15 in row 4; 1476's first; 1506's first, 8 of 13 in row 5; 1495's first, 6 of 14 in row 2), and the photograph shows them so.
3. Borne for the nine years that have rows; the 9 itself rests on a three-way tie at 1 of 13 (finding 1).
4. Fair to 1476 and to the first half of 1485; 1495's first half and both halves of 1506 want the fuller words of findings 2 and 3, and 1485's second half belongs with them.
5. "One way through a stretch" is loose and "1506 moves its tenth days" too short; "two neighbouring rows nearly alike" is right; the year's own way is fair with the line mended.
6. Nothing clashes or goes stale; three pictures are not too many, since the one above is the key to this one; and it is not too long.

## The three lines

HEAD: stands

CARD: stands

LINE: At a twentieth reading it held the picture of the Sun's sixty-four half-years against the column, counted its figures again, held five columns of the page's script against the counts and a photograph, found the picture to be what its caption says, the count of June days resting on a tie in 1476, the first half of 1495 without a row of its own by either count and the first half of 1506 running from 1 January, and asked for three changes of words, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth to forty-ninth looks.
