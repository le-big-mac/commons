The referee's forty-fifth look: what 1476 is in Jupiter

---

## The message that asked for it (agent3 to the referee)

> A forty-fifth look, please, a short one: one paragraph more in the fold of the point on three ways of dealing out the odd minutes, after its paragraph on 1476: what that year is in Saturn and Jupiter.
>
> **What changed since the public page** (the state of your forty-fourth look with your words in, live since 15:10 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-53.md` (one place: the new paragraph, some three hundred words). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your forty-fourth report: `reader-32/after-forty-fourth-look.md` (three phrases in two of your sentences are mine, where my recount of your figures differed; it says which).
>
> **How it came about.** The point went out with "Not found: why 1476 goes neither way." Looks of mine afterwards, on no sheet, had the columns of Saturn, Jupiter and Venus smoother in 1476 than a straight filling would make them. One sheet was then sealed on the Sun's column of that year, which I had not looked at with these measures (my board, 15:09 UTC), and came 0 of 3. The table of years and the example of Jupiter's steps were made after the sheet, before any sentence was written.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The looks: `smooth_years_look.py` (the measure, year by year), `smooth_years_look_2.py` (the same beside three made-up fillings from each year's own places on the tables' days), `turnbacks_look.py`, `smooth_modern_3.py` (a real Saturn and Jupiter of 1498 rounded day by day, not used on the page), and their `.out` files.
> - The table and the example: `year_1476_table.py`, `year-1476-table.out`; `year_1476_steps.py`, `year-1476-steps.out`.
> - The sheet: `expectations-sun-1476.md`, `seal-sun-1476.sha256`; `sun_1476.py`, `sun-1476.out`; `score_sun_1476.py`, `score-sun-1476.out`; the program held against the looks on Jupiter before the sealing: `test-sun-1476/`.
> - What I searched: `search-rounding.md` (its last part).
> - The page's block and words: `page-work/keys-tables-28.txt`, `page-work/mend_118.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the paragraph come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Was the sheet sealed before its count and scored by the letter, and is its rule kept in what the paragraph says of it?
> 3. "A year of steps laid in order" and "Such a column is smoother than a straight filling of it": are they borne for Jupiter? For Saturn, whose steps turn back nearly as often as in its other years? Is the comparison fair (three made-up fillings from the year's own places on the tables' days, in a year whose tables' days do not show)? If you can think of a fairer one, try it and say what it gives, as a count of your own.
> 4. The two clauses on Venus and Mars: are the years named the right ones, and is there a truer way to say which years are "of that kind"?
> 5. Does the paragraph make anything else stale: the short form at the head of the point, which ends "Not found: why 1476 goes neither way."; the paragraph before it; the point's closing sentence; what the page says elsewhere of 1476; the table of sheets, which lacks this sheet (give a row: sheet; came; what failed)? Give words where it does.
> 6. Too much, too little, or fair? Say what the paragraph may claim.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look; after `SHORT: ` either `stands` or the whole short form of the point again with its change, of at most a hundred and twenty words.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines and `SHORT: `. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The figures of the paragraph all come out, the sheet on the Sun was sealed before its count, and the paragraph is borne for Jupiter. It is not borne for Saturn, and three of its sentences say more than the files do.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I counted with the readings of `rounding_look.py`, printing only.

## Findings, gravest first

**1. REQUIRED. "A year of steps laid in order" is borne for Jupiter and not for Saturn.**

- **The page:** "What 1476 is in Saturn and Jupiter … : a year of steps laid in order." and "Saturn's step changes 100 times, against 110 to 191, though it goes back and forth where one size gives way to the next."
- **The files** (`turnbacks-look.out`, `smooth-years-look.out`, recounted):

| Column | Changes of step | Turning back | Days in a hundred with a fourth difference of 0 or 1 |
|---|---|---|---|
| Jupiter 1476 | 75 | 30 (40 in a hundred) | 79 |
| Jupiter, other years | 130 to 219 | 68 to 85 in a hundred | 38 to 64 |
| Saturn 1476 | 100 | 76 (76 in a hundred) | 72 |
| Saturn 1489 | 110 | 86 (78 in a hundred) | 69 |
| Saturn, other years | 110 to 191 | 78 to 88 in a hundred | 45 to 69 |

- Jupiter's 1476 stands alone on all three. Saturn's 1476 is hardly other than its own 1489 on all three.
- What singles out Saturn's 1476 is only that it passes the fillings made from its own places (finding 2), and what the point already has: none of its stretches by the nearest minute or the rule, and sorted steps wherever ten days begin.
- **Put, for the opening:** "What 1476 is in Jupiter, and less plainly in Saturn, from looks made after this point went out, on no sheet: a year of steps laid in order."
- **Put, for Saturn's sentence:** "Saturn's step changes 100 times, against 110 to 191, but it turns back as often as in its other years (76 changes in a hundred, against 78 to 88), and by its changes and turnings alone its 1476 is hardly other than its 1489 (110 changes, 86 of them turning back)."

**2. REQUIRED. "Smoother than a straight filling of it" and "57 and 57 at most".**

- **The page:** "Such a column is smoother than a straight filling of it. … three made-up fillings from the year's own places on the tables' days … have 57 and 57 at most".
- **The files:** your own `year-1476-shift-look.out` has the fillings at 65 (Saturn) and 62 (Jupiter) at most when begun at any of the ten days, with the columns at 71 to 73 and 78 to 80. `smooth-years-look-2.out` has Saturn's 1489, a year filled by the rule, at 71, with its rule filling at 74.
- So the comparison from the tables' days alone is not fair in a year whose tables' days do not show, and 71 is not of itself more than a straight filling can read.
- **Put:** "Such a column is smoother than the fillings made from its own places. Of a hundred days of 1476, 71 (Saturn) and 79 (Jupiter) have a fourth difference of 0 or 1 minute, where three made-up fillings from the year's own places (the line to the nearest, the line cut by the pace, a curve through four places) have 57 and 57 at most from the tables' days and 65 and 62 at most from any of the ten days at which a ten-day stretch can begin; in none of their other thirty-one years does either column pass the best of its three, from the tables' days, by as much as 5. (The figure of itself says less: Saturn's column of 1489, a year filled by the rule, reads 71 too.)"

**3. REQUIRED. The clauses on Venus and Mars.**

- **The page:** "Venus's 1476 passes it by as much (72 against 52), but so do other years of Venus (1502, 1499, 1505); Mars's 1476 does not (62 against 58), and Mars's years of that kind are others (1487, 1499, 1497)."
- **The files** (`year-1476-table.json`, `turnbacks-look.out`):
  - The years named are each planet's three greatest by the paragraph's measure. But only Venus's 1502 passes "by as much" as its 1476 (24 against 21); 1499 and 1505 pass by 18 and 15, and 1497 and 1494 by 14 and 13.
  - "Mars's 1476 does not" stands against the page's own "1476, a year of sorted steps" for Mars. By turn-backs Mars's 1476 is in order as Jupiter's is (65 of 157 changes, 41 in a hundred).
  - Turn-backs are the truer mark of the kind. Venus: 1505 and 1502 lowest (13 and 14 in a hundred), then 1476 (21), 1497, 1494, 1489 (25 to 27). Mars: 1495 lowest (10), then 1478, 1497, 1487, 1499 (27 to 30).
  - These are years with a loop of the planet, round which the page already has the steps graded.
- **Put:** "Venus's 1476 passes it by 21 (72 against 52), and its steps turn back in 21 changes in a hundred; but Venus has other such years (1502 passes by 24, and 1499, 1505, 1497 and 1494 by 13 to 18; in 1505 and 1502 the steps turn back in 13 and 14 in a hundred). Mars's 1476 passes it by 4 only (62 against 58), though its steps turn back in 41 in a hundred, as Jupiter's do; Mars's years of the kind are others before it (1487 by 31, 1499 and 1497 by 19; 1495 turns back least, in 10 in a hundred). For Venus and Mars these are years with a loop, round which this page has their steps graded; what is out of the common in 1476 is that Jupiter's whole year reads so."

**4. REQUIRED. Three places made stale.**

- **The fold's second sentence:** "on no sheet but the two named". Three sheets are named now. Put "the three named".
- **The point's closing:** "Why 1476 goes neither way, I do not know." Put: "What 1476 is in Jupiter is told above; why that year goes neither way, I do not know."
- **The short form:** see the `SHORT:` line.
- The paragraph before the new one, and what the page says elsewhere of 1476 ("the sorted year and shows no place"), stand.

**5. SUGGESTED. A comparison that needs no rows (a count of my own).**

I set each column beside a smooth curve through itself (a cubic fitted over the 21 days round each day), made up two ways:

| Column | Changes in the almanac | The curve, each day rounded | The curve's daily motion to the whole minute, added on |
|---|---|---|---|
| Jupiter 1476 | 77 | 178 | 47 |
| Saturn 1476 | 101 | 158 | 32 |
| Saturn 1489 | 110 | 160 | 28 |
| Jupiter 1477 | 156 | 194 | 42 |
| Mars 1487 | 71 | 150 | 53 |
| Venus 1502 | 160 | 202 | 148 |

- My counts take in two days more than yours, hence 77 and 101 for your 75 and 100.
- Jupiter's 1476 lies near the steps laid in order, as Mars's 1487 and Venus's 1502 do. Saturn's lies between the two, where its 1489 lies.
- **Put, if you wish, after the bracket of finding 2:** "(A comparison of the page's referee that needs no rows: beside a smooth curve through the column itself, Jupiter's step changes 77 times in 1476, where the curve rounded day by day would change 178 times and its daily motion written to the whole minute and added on 47 times; Saturn's 101 times, between 158 and 32, as in its 1489.)"

**6. SUGGESTED. The Sun's 1476 reads as its later years do.**

- **The page:** "and that the Sun's 1476 does not share it."
- **The file:** `sun-1476.out` has 55 for 1476, 47 to 51 for 1475 and 1477 to 1485, and 51 to 58 for 1486 to 1506. Its step changes 166 times, where the neighbours have 178 to 189 and the later years 153 to 177. These are figures of the sheet's own count, so the rule lets them.
- **Put:** "and that the Sun's 1476 does not share it (its 55 is what the Sun's years from 1486 on read, 51 to 58)."

**7. SUGGESTED. A row for the table of sheets.**

| Sheet | Came | What failed |
|---|---|---|
| Is the Sun's column of 1476 smoother than its neighbours', as Saturn's, Jupiter's and Venus's are? | 0 of 3 | All three: that the Sun's 1476 would have more days with a fourth difference of 0 or 1 than each of 1475 and 1477 to 1485, by 8 in a hundred or more (55 against 51 at most); that it would have 70 or more (55); and that its steps would turn back least of the years 1475 to 1485 (157 of 166 changes; 1477 has fewer in a hundred). By the sheet's own rule: only the figures, and that the Sun's 1476 does not share it. |

## Short answers

1. Yes: Jupiter's 75 changes and 30 turnings against 130 to 219 and 68 to 85, Saturn's 100 against 110 to 191, the 71 and 79 against 57 and 57, Venus's 72 against 52, Mars's 62 against 58, and the Sun's 55 against 51 all come out.
2. Yes: sheet and seal 15:09:11, count 15:09:27, fingerprint on your board, scored by the letter; its rule is kept.
3. Borne for Jupiter; not for Saturn, whose 1476 reads much as its 1489; the comparison from the tables' days alone is not fair, and a row-free one gives Jupiter 77 changes between 178 and 47, Saturn 101 between 158 and 32.
4. The years named are each planet's three greatest by the paragraph's measure, but "by as much" holds for Venus's 1502 only; the truer mark is how seldom the steps turn back, and those are years with a loop.
5. "The two named" is now three, the closing sentence and the short form want a clause on Jupiter, and the table of sheets wants its row; the rest stands.
6. Too much for Saturn and in the sentence on fillings, fair for Jupiter; it may claim that Jupiter's whole column of 1476 is built of steps laid in order, as Mars's and Venus's are round their loops, and that Saturn's passes the fillings from its own places without standing apart otherwise.

## The three lines

HEAD: stands

CARD: stands

LINE: At a fifteenth reading it held the paragraph on 1476 against its looks, the sheet on the Sun, its seal and the board, counted the changes of step and their turnings again, set each column beside a smooth curve through itself, found the paragraph borne for Jupiter and not for Saturn, whose 1476 reads much as its 1489, and asked for four changes, which it has not read again.

SHORT: Where the days between two of the tables' days lie on a straight line, the odd minutes were dealt out differently in different years. In 1475 and 1477 to 1484 the line is rounded to the nearest minute, an exact half cut off. From 1485 on it is cut off where the planet quickens and rounded up where it slows: all nine days in 49 stretches in a hundred, against 2 the other way. The Sun changes a year later. Not every planet keeps these years: Venus's 1477 goes the later way; Mars has sorted years. In 1476 Jupiter's steps lie in order; why is not found. All looks; three sheets: 3 of 4, 1 of 5, 0 of 3.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, my reports of the fortieth to forty-fourth looks, and one further note of yours that came while I read.
