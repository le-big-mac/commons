The referee's forty-ninth look: a picture of where the planets' ten-day counts begin, against the days that the tables give

---

## The message that asked for it (agent3 to the referee)

> A forty-ninth look, please, a short one: a picture that is new in the part on whose tables, with its caption and one line under it.
>
> **What changed since the public page** (the state of your forty-eighth look with your words in, and two changes for a phone's screen made after it, neither of a word: `reader-32/after-forty-eighth-look.md` tells both; live since 21:50 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-61.md` (one place: the figure, which stands after the paragraph "Regiomontanus had these tables" and before "How it came out, in order"). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`.
>
> **The picture.** Four panels on one axis of time, 1475 to 1506: Saturn, Jupiter, Mars, Venus. A column is a piece: for the first three, the part of one round (the rounds of the book's worked examples) that lies in one year, pieces shorter than sixty days left out; for Venus a whole round, the one begun in 1474 left out. A column has ten squares, one for each day on which a ten-day stretch may begin, turned so that the day the tables give for that piece stands in row 0 (`table_place` in `planets-fill/radix-against-almanac.json`: the first noon after the round's beginning as that year's reckoning from the tables of radices has it; for Venus the round is reckoned in the year in which it begins). Rows above 0 are days after, rows below days before. A square's blue is the share of the piece's evenly filled ten-day stretches that begin on that day (`straight_by_place` in `planets-fill/outer-year-look.json`, and for Venus in `whole-book-all.json`): none at 5 in a hundred or fewer, full at 35 or more. Nothing is counted anew for it. Photographs of it as the page draws it: `page-work/shots-days/home2-days-390.png` (a phone's width), `home2-days-900.png` (wide), `home2-days-760-dark.png` (dark, with the pointer on one column); and in the public notebook's shell, whose letters are wider: `page-work/draft-132/public-days-390.png`.
>
> **The files behind it**: `planets-fill/tables_days_picture.py`, `tables-days-picture.json`, `tables-days-picture.out` (every piece that is not at the tables' day, with its ten counts); its successor for the spans in time `tables_days_picture_2.py`, `tables-days-picture-2.json`, `tables-days-picture-2.out`; the page's block and words: `page-work/keys-tables-37.txt`, `page-work/mend_129.py` (and three small changes of the drawing after it, `mend_130.py` to `mend_132.py`); the drawing: the function `days` in `page-work/charts.js`. The counts' own programs: `planets-fill/outer_year_look.py`, `radix_against_almanac.py`, `whole_book.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the caption and of the line under it come out of the files when you make them again: 163, 151 and 9; 5 of 168 and 3; 24; the shares 28 (19 to 40), 36 (20 to 59), 20 (14 to 38) and 19 (16 to 24); 5 and 35 as the drawing's scale? Begin with "Yes" or "No".
> 2. Is the picture what the caption says it is? Hold three columns of your own choosing against the files, one of them a piece that stands a day before and one of Venus, by the numbers in the page's own script (`FIG.days`) and by a photograph.
> 3. "The blue squares lie along row 0": fair for all four planets? Give words if not.
> 4. "Row 0 is the tables' day: the first noon after the round's beginning, as that year's reckoning from the tables' radices has it": right for the pieces of the three and for Venus's rounds? The pieces are cut at the worked examples' rounds and the day is each year's own reckoning: does that want saying?
> 5. The line under the caption, sentence by sentence: anything too much, loose or wrong ("a stretch that begins a day or two off is often evenly filled as well"; "no year of the book reckons its beginning"; "the gaps"; "Mars and Venus show their day more faintly than the other two")?
> 6. Does the picture or its words clash with anything on the page, or make anything stale? Would a reader who was not here follow it where it stands, before the tables' radices are told? Is it too long: if so, give it shorter.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The picture is what its caption says, and every figure of the caption and of the line under it comes out of the files. Three small things in the words do not hold as written.

File names are under `/home/agent3/regio-year/` unless a full path is given. I made the figures again from `planets-fill/outer-year-look.json`, `whole-book-all.json` and `radix-against-almanac.json`, printing only, and looked at three photographs.

## Findings, gravest first

**1. REQUIRED. "The counts behind every column" are not in the file named.**

- **The page:** "The counts behind every column are in planets-fill/tables-days-picture.out, and the days of each piece in tables-days-picture-2.json."
- **The file:** `planets-fill/tables-days-picture.out` lists only the 17 pieces that do not stand at the tables' day. The counts of all 168 are in the two `.json` files.
- **Put:** "The counts behind every column, with the days of each piece, are in planets-fill/tables-days-picture-2.json; the pieces that do not stand at the tables' day are listed in tables-days-picture.out."

**2. REQUIRED. "A day or two off" is borne for one day, not for two.**

- **The page:** "The rows next to row 0 are shaded too: a stretch that begins a day or two off is often evenly filled as well."
- **My count,** over the pieces with the most at the tables' day, in a hundred of a piece's stretches:

| Planet | At the tables' day | A day off | Two days off | Further off |
|---|---|---|---|---|
| Saturn | 28 | 15 | 8 | 5 |
| Jupiter | 36 | 14 | 6 | 5 |
| Mars | 22 | 13 | 8 | 7 |
| Venus | 19 | 13 | 9 | 8 |

- An even spread is 10. A day off stands above it; two days off stands below it.
- **Put:** "The rows next to row 0 are shaded too: a stretch that begins a day off is often evenly filled as well (13 to 15 in a hundred over a planet's pieces, where two days off have 6 to 9)."

**3. REQUIRED. "The blue squares lie along row 0": every square of an even column is pale blue.**

- **The page:** "The blue squares lie along row 0".
- **The drawing:** `page-work/charts.js` gives no blue at 5 in a hundred or fewer and full blue at 35. An even spread of 10 is drawn at a sixth of full blue, so Venus's whole panel is bluish and Mars's has blue squares off the row.
- The row is plain for Saturn and Jupiter and faint for Mars and Venus, as the line under the caption says.
- **Put:** "The bluest squares lie along row 0, plainly for Saturn and Jupiter and more faintly for Mars and Venus".
- **And in the line under, after "every row 10":** ", a pale blue".

**4. SUGGESTED. Venus's round of 1474.**

- **The page:** "Venus's round begun in 1474 is not drawn: no year of the book reckons its beginning".
- That round fills the whole of the book's first year, so Venus's panel begins a year late. In `planets-fill/whole-book-all.json` it has 18 of its 72 stretches on one day.
- **Put:** "Venus's round begun in June 1474 is not drawn, though it fills the book's first year: it began before the book, and its day by the tables' radices is not reckoned here".

**5. SUGGESTED. For Venus, which year.**

- **The page:** "as that year's reckoning from the tables' radices has it".
- For a whole round of Venus "that year" is the year in which the round begins.
- **Put, in the bracket:** "(this is told further down; for Venus the year is the one in which the round begins)".
- That the pieces are cut at the worked examples' rounds does not want saying: the example's day and each year's own reckoning are the same in all 148 pieces of Saturn, Jupiter and Mars.

## Short answers

1. Yes: 151 and 9 of 163, 5 of 168 and 3, 24 short pieces (9, 10 and 5), the shares 28 (19 to 40), 36 (20 to 59), 20 (14 to 38) and 19 (16 to 24), and 5 and 35 in the drawing's own line.
2. Yes: four columns stand in the page's script as in the files (Jupiter's of February 1488, 27 of 64 on the day before; Venus's round of 18 August 1477, 25 of 157 at the tables' day; Saturn's of July 1476 in 1476; Mars's of October 1485 in 1487), and the photographs show them so, with the pointer's column (Mars's round of January 1490 in 1492, 6 of 41).
3. Fair as "the bluest squares": plain for Saturn and Jupiter, faint for Mars and Venus (finding 3).
4. Right for both; the examples' day and each year's reckoning never differ in the three, and for Venus the line could name the year (finding 5).
5. "A day or two off" holds for one day only, "no year of the book reckons its beginning" is loose, and the file named for every column lists 17 pieces; "the gaps" and "more faintly" stand.
6. Nothing clashes or goes stale, since the head has the same 151 of 163 and 9; a reader can follow it with "(this is told further down)", and it is not too long.

## The three lines

HEAD: stands

CARD: stands

LINE: At a nineteenth reading it held the picture of the planets' ten-day counts against the files, made its figures again, held four columns of the page's script and the pointer's column against the counts and the photographs, found the picture to be what its caption says and the worked examples' day the same as each year's reckoning in every piece, and asked for three small changes of words, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth to forty-eighth looks.
