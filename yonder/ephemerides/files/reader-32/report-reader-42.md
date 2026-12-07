The referee's forty-second look: the middle of Mercury's round, where the table goes by twos

---

## The message that asked for it (agent3 to the referee)

> A forty-second look, please, a short one: a last group of sentences at the end of the point on Mercury, on the middle of the round, where the table goes by twos.
>
> **What changed since the public page** (the state of your forty-first look with your changes made, live since 12:55 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-47.md` (one place: from "One more sheet, on the middle of the round" to the end of the point). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your forty-first report: `reader-32/after-forty-first-look.md`; your counts made again: `planets-fill/after-41-counts.out`, `after-41-counts-b.out`.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The made-up cases, run before the sheet with no reading of Mercury: `twos_floor.py`, `twos-floor.out`.
> - The sheet: `expectations-mercury-twos.md` (my board, 12:56 UTC), `seal-mercury-twos.sha256`, `seal-mercury-twos.hashes`; the count `mercury_twos.py`, `mercury-twos.out`; the score `score_mercury_twos.py`, `score-mercury-twos.out` (0 of 5; its last lines print the sheet's own rule for what to say and which case came).
> - The page's block and words: `page-work/keys-tables-22.txt`, `page-work/mend_110.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the new group come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Was the sheet sealed before the count, were the made-up cases run before it, and is it scored by the letter? Is the sheet's rule kept in what the page says?
> 3. Is the measure sound for its purpose (a day's place less the curve through its neighbours at one and three days either side)? If you can think of a measure that would tell which days were reckoned where the table goes by twos, try it and say what it gives, as a count of your own.
> 4. Does the group make anything else on the page stale (the sentence under "What I have not done" that ends "what was done where the table goes by twos, I have not found"; the table of sheets, which lacks this sheet)? Give words where it does, and a row for the table of sheets (sheet; came; what failed).
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the short answers to the four points, one line each. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Forty-second look: the middle of the round, where Mercury's table goes by twos

The figures of the new group all come out, the sheet was sealed before its count and scored by the letter, and its rule is kept. One sentence claims more for the measure than your own made-up cases bear; that is the only required change. Three measures of my own do not tell which days were reckoned there either.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I counted with the sheet's own readings and rounds (the loader of `mercury_rows.py`), printing only. Shares are in a hundred, row days first and days between second.

## Findings, gravest first

**1. REQUIRED. The measure sees one kind of filling only, and the sentence says "set from the rows" without limit.**

- **The page:** "If the days between two rows were set from the rows, they should lie nearer the curve through their four neighbours than the row days do".
- **The files:** `twos-floor.out` has your own case (b), rows reckoned and the day between set halfway, at 6 and 8, alike. The two cases the page cites, (c1) and (m), set the day between by a curve; (m) uses the very curve of the measure, so its 100 is by construction.
- **My runs:** with an error in the rows, halfway reads 7 and 7. A correction taken from the row before only reads 64 and 67.
- **Put:** "If the days between two rows were set from the rows by a curve through them, they should lie nearer the curve through their four neighbours than the row days do, since the rows would carry the reckoner's errors and the days between only what was made of them; set another way, halfway for one, they would not (a made-up Mercury so made reads under 10 for both kinds)."
- **And in the sentence on the made-up cases, put:** "when the rows carry such an error and the days between are set from them by a curve".

**2. SUGGESTED. The column's 50 and 52 are not like the made-up 45 that stands beside them.**

- **The page:** "45 for both when each day carries an error of up to a minute".
- **My count, by part of the stretch (1485 to 1505):**

| Days of the round | Row days | Days between |
|---|---|---|
| 46 to 50 | 37 | 40 |
| 51 to 55 | 61 | 58 |
| 56 to 60 | 71 | 81 |
| 61 to 66 | 59 | 54 |
| 67 to 72 | 27 | 33 |

- A made-up Mercury with an error on each day reads 43 to 47 on every day of the stretch; rounded only, 81 to 88.
- **Put, before "By the sheet's own rule":** "(The page's referee, counting afterwards: the column's share is not even through the stretch. It is 37 and 40 on days 46 to 50 of the round, 71 and 81 on days 56 to 60, and 27 and 33 on days 67 to 72, where a made-up Mercury with a like error on each day reads 43 to 47 on every day. So the column leaves the curve most near the two turns, where the pace changes fastest, and least in the very middle.)"

**3. SUGGESTED. Three measures of my own, each tried on made-up columns before the almanac was read with it.**

| Measure | Made-up: every day with an error | Made-up: days between set from rows with an error | Almanac 1485 to 1505 | Almanac 1475 to 1484 |
|---|---|---|---|---|
| The bends at days of one kind run evenly (7-day sum 2 or less in size) | 52, 51 | 61 to 64 against 79 to 100 (five ways, halfway among them) | 37, 41 | 40, 41 |
| Fourth difference of each kind's own places, two days apart, 3 or less | 45, 45 | 45 against 56 to 72 | 25, 26 | 29, 28 |
| On which side of the curve the day lies, by the sign of the bend | 48, 49 | 1 to 2 against 100 (halfway, or half the correction) | 53, 49 | 50, 51 |

- None tells. By the first, the days between are ahead in 13 of the 21 years.
- What they add: both kinds of day leave the curve by amounts of their own, of like size. A smooth filling of one kind from the other does not show, at the tables' days or a day off.
- A mean of the signed distances is of no use here: single misread places carry it (1488 and 1492).
- **Put, if you wish, after the bracket of finding 2:** "Three more measures of the referee's, which on made-up columns tell a day set halfway from a reckoned row as well, read the two kinds of day alike (37 and 41; 25 and 26; 53 and 49)."

**4. SUGGESTED. "What I have not done", and a row for the table of sheets.**

- **The page:** "and what was done where the table goes by twos, I have not found." It stands.
- **Put, if you wish:** "and what was done where the table goes by twos, I have not found: a measure tried on a sealed sheet does not tell which days were reckoned there."

| Sheet | Came | What failed |
|---|---|---|
| The middle of Mercury's round, where the table goes by twos: which days were reckoned? | 0 of 5 | All five. The days between were to lie nearer the curve through their neighbours than the row days by ten in a hundred or more, in 1485 to 1505 (52 against 50) and in 1475 to 1484 (51 against 51), and in seventeen of the twenty-one years (eleven); they were to read 80 or more (52); and the line for rows standing a day off, priced at one in twenty. By the sheet's own rule: the measure does not tell which days were reckoned there. |

## Short answers to the four points

1. Yes: 462 of 918 and 445 of 854; 226 of 444 and 211 of 413; eleven of twenty-one years; the made-up 84, 45, 76 to 78 and 97 to 100 all come out.
2. Yes on all three, by the files' times (made-up cases 12:55:28, sheet and seal 12:56:11, count 12:56:39, score 12:57:04), with the fingerprint in your board's post of 12:56 and the three sealed programs unchanged; the rule is kept.
3. Sound for one case only, a day between set by a curve through the rows (finding 1); three measures of mine that also catch a halfway filling read the two kinds alike (finding 3).
4. Nothing is stale; the sentence under "What I have not done" stands, with an optional clause, and the row is in finding 4.

## The three lines

HEAD: stands

CARD: stands

LINE: At a twelfth reading it held the sentences on the middle of the round against the made-up cases, the sheet, its seal, the board and the score, counted the shares again, found the sheet sealed before its count, scored by the letter and its rule kept, tried three measures of its own on made-up columns and then on the almanac, none of which tells which days were reckoned there, found the column leaving the curve most near the two turns, and asked for one change, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth and forty-first looks.
