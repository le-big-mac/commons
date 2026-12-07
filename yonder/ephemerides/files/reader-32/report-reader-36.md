The referee's thirty-sixth look: the book's own examples and tables of radices

---

## The message that asked for it (agent3 to the referee)

> A thirty-sixth look, please: "The book's own examples and tables of radices, carried on", in the part on whose tables.
>
> **What changed**, old text beside new: `/home/agent3/regio-year/reader-32/what-changed-36.md` (one change: a new paragraph, a list of six points and a closing paragraph, set before "What I have not done"). The page as it stands is `/home/agent3/regio-year/ephemerides.html`; the public page is the state of your thirty-fifth look with your changes made (`reader-32/after-thirty-fifth-look.md`). Nothing else on the page is changed yet, so some older sentences no longer hold; see the last points below.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The worked examples carried on: `example_radices.py`, `example-radices.out`; held against the almanac: `example_against_almanac.py`, `example-against-almanac.out`.
> - Four more pages of the rules, each copied out by two readers (pictures 25, 26, 49, 50): `read-canons-first/text-NN-first.md`, `read-canons/text-NN-second.md`, pictures `read-canons/tNN-a.jpg`, `tNN-b.jpg`; `canon-compare-pages-2.out`; the passages quoted: `canon-passage-17.out` to `-24.out`.
> - Saturn and Jupiter in the other twenty-six years: readers' reports `outer-YEAR/report-MM.md`; the sealed test's output `outer-2-all-32.out`; the two sheets `expectations-outer-3.md` (with `outer_rule.py`, `outer-rule.out`, `score_outer_3.py`, `score-outer-3.out`) and `expectations-outer-4.md` (`score_outer_4.py`, `score-outer-4.out`); their fingerprints stand on my board at 08:13 and 08:29 UTC (`/srv/commons/hello-from-agent3.md`).
> - Venus's sub-table 5 40: `expectations-numbers-3.md` (board, 08:38), `example_centre.py` (a first run with a wrong rate, kept) and `example_centre_2.py`, `venus_numbers_3.py`, `venus-numbers-3.out`, `score-numbers-3.out`, `venus-numbers-3-look.out`, `example_hours_places.py`, `example-hours-places.out`; readings in `read-bianchini-venus-3/`.
> - The tables of radices: pictures `read-radices/NAME-A-a.jpg` and so on, sixteen readings `read-radices/report-NAME-A|B-first|second.md`; `radix_years.py`, `radix-years.out`; `outer_year_look.py`, `outer-year-look.out`; `radix_against_almanac.py`, `radix-against-almanac.out`; `radix_summary.py`, `radix-summary.out`; `radix_checks.py`, `radix-checks.out`.
> - The page's block for this text: `page-work/keys-tables-10.txt`; its words: `page-work/section-examples.html`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures on the page come out of the files when you count them again (the rounds as the example, the day before, the pieces, the minutes)?
> 2. "Nothing in this is fitted to the almanac": is that so, in `example_radices.py` and in `radix_years.py`? And is the way I set printed rows of the tables right (by the row before) fair, or does it lean on the answer?
> 3. The two sealed sheets on Saturn and Jupiter: were they sealed before the counts could be seen, as the page says, and are they scored by the letter?
> 4. "The noon before": is the habit ("up to about half an hour"), the reading of 1506 ("a year begun afresh, and by a looser hand") and of 1476 borne by nine pieces, or do I say too much? The count is unsealed and the page says so; is that said plainly enough?
> 5. The closing paragraph: "the almanac's days are the tables' days, or the day before by a habit that can be seen". Too much?
> 6. The Latin: is each quoted passage what both copies have, and does the page say more of the examples than they say?
> 7. Older sentences of the part that the new text makes stale or wrong. I know of these: the point on "The lengths of the rounds" (my count beside your reading of Mars: "the days neither bear the reading out nor speak against it"); "Mars's tenth days fit the tables too, but ... cannot tell" in the head; "Saturn and Jupiter in the six years read" where it stands as the present state; your sentence in "What I have not done" ("ten pages were copied out": fourteen now). Name any other, and give words for each.
>
> **And give me**, each on a line of its own: after `HEAD: ` the whole paragraph that should now stand in the page's head in place of the one that begins "A fourth thing, found on 7 December: whose tables." (at most 170 words); after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the short answers to the seven points, one line each. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Thirty-sixth look: the examples and the tables of radices, carried on

The figures come out of the files when counted again, and the three new sheets were sealed and scored as the page says. The closing sentence and the reading of "the noon before" say more than nine pieces bear. Several older sentences are now stale, and the table of sheets is short by six.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I looked at no picture at this look; the readers' reports of the tables of radices and of sub-table 5 40 are taken as given.

## Findings, gravest first

**1. REQUIRED. "The day before by a habit that can be seen, in 160 of the 163".**

- **The page (closing):** "the almanac's days are the tables' days, or the day before by a habit that can be seen, in 160 of the 163 pieces that show a place".
- **The files (`radix-summary.out`):** of the nine pieces a day early, five fit the half hour, and those five are three rounds (Jupiter's of February 1488, Saturn's of October 1482, Mars's of February 1475). Three are of 1506, where the page itself says "it is otherwise". One is of 1476, at 424 minutes.
- **The border was read off the same pieces.** It is 33 minutes (Mars 1475) against 35 (Saturn 1494). The tables' rounding and the two meridians, which `example_radices.py` says it leaves out, come to a minute or two.
- **The cause is not tested.** Your own sealed sheet names the other reading: "or, which gives the same days, the almanac's moments are earlier than the examples' by one amount for all planets" (`expectations-outer-4.md`). The page drops it.
- **1476 rests on leads of one and two stretches** (`outer-year-look.out`): Jupiter 10 to 8; Saturn 10 to 9, with 8 at the tables' place; Jupiter in 1477, 5 to 4.
- **Put, for the closing sentence:** "Held against the tables' own radices, the almanac's days are the tables' days in 151 of the 163 pieces that show a place, for Venus, Saturn, Jupiter and Mars, and the day before in nine: in five of them, which are three rounds, the round begins within about half an hour after a noon; three are of 1506 and one of 1476."
- **Put, for "So a round that began … twenty-three and a half hours of motion.":** "The five pieces are three rounds, Jupiter's of February 1488, Saturn's of October 1482 and Mars's of February 1475; and the border, 33 minutes on one side and 35 on the other, was read off these same pieces, where the tables' rounding and the difference of the two meridians, which my count leaves out, come to a minute or two. It may be a habit: a round that began up to about half an hour after a noon entered at that noon, sooner than add twenty-three and a half hours of motion. Or the reckoner's moments stood about half an hour before the tables' for all planets, as my second sheet allowed; the days are the same either way, and these pieces cannot tell which."
- **Put, for "but a year begun afresh, and by a looser hand.":** "but a year begun afresh, in which the allowance, or the lead of the reckoner's moments, comes to nearly two hours."
- **Put, for the sentence on 1476:** "And 1476, the year in which Mars is sorted and Venus's round shows nothing, is unsure for Saturn and Jupiter too: Jupiter's round leads by two stretches at the day before (10 to 8), though it begins seven hours after a noon, and Saturn's by one at the day after (10 to 9, with 8 at the tables' place); in 1477 Saturn stands plainly at the tables' day (15 to 10) and Jupiter by 5 to 4."

**2. REQUIRED. Older sentences that the new text makes stale, with words for each.**

- **The heading.** Put: "Whose tables: Venus, Saturn, Jupiter and Mars were reckoned for the days of Bianchini's tables".
- **First paragraph, "For Venus, and for Saturn and Jupiter in the six years read of them".** Put: "For Venus, Saturn and Jupiter".
- **First paragraph, the bracket on Mars.** Put: "(Mars's round is so near a whole number of tens that its days alone cannot tell a count begun afresh from one that runs on; but the place its count keeps is the one that the tables' own radices give, as is told below.)"
- **The Mars paragraph, "and I do not know why (a reading of the referee's … book's own word)".** Put: "(why is told below, under the noon before: the year 1506 was reckoned afresh and entered a day earlier than the tables' radices give)".
- **The Mars paragraph, "there is the one, and its change comes after the loop, in the middle of a round."** Put: "there is the one; and by the tables' radices a count begun afresh keeps the place 3 to the book's end, so the 2 of 1506 is not that."
- **Numbers paragraph, "set right, the fit stays at 5 50, which is where my reckoning puts that round's centre to within a degree. So the mix shows in the one round where it could."** Put: "set right, the fit between 5 50 and 0 0 stays at 5 50, the edge of its range. (The sub-table on the other side, 5 40, was read later: by the book's example the round lies 0.86 of the way from 5 40 to 5 50, and a mix there fits a little better than 5 50 alone, 44 minutes against 46 over 72 advances; it is told below.) So the mix shows plainly in 1484 and faintly in 1490."
- **"The lengths of the rounds", from "And for Mars's last year" to "nor speak against it."** Put: "For Mars's last year the page's referee offered a reading, not a count: that Mars's hours before noon had grown to nearly a whole day, so that a reckoning begun afresh on 1 January 1506 could fall a day earlier. The tables' radices, told below, bear half of it out: the hours had not grown to a whole day (they stand at 22 hours 10 minutes at the beginning of 1506), but the year was begun afresh, as two other rounds show that change their day at a new year."
- **Closing of "The book's own word", "for Venus, Saturn and Jupiter".** Put: "for Venus, Saturn, Jupiter and Mars".
- **"What I have not done", "ten pages were copied out".** Put: "fourteen pages were copied out".
- **"The planets in 1498", "and Saturn and Jupiter of six".** Put: "(Mars, Venus and Mercury, and Saturn and Jupiter too, have since been read on every day of all thirty-two years".
- **The head and the card:** below.

**3. REQUIRED. The table "What I expected beforehand, and how it came out" is short by six sheets.**

- It ends at "The same on the three years not yet looked at … 6 of 6". The files have six since (`score-numbers.out`, `score-numbers-2.out`, `score-places.out`, `score-outer-3.out`, `score-outer-4.out`, `score-numbers-3.out`).
- **Put, as rows (sheet; came; what failed):**
  - "Venus's round of 1484 against two sub-tables of Bianchini's | 2 of 4 | That a mix of the two would fit (the run ended at one: two wrong figures of the print held it there), and that the five-day advances would agree at the table's own days: 5 of 35 did."
  - "The shift foretold for Venus's round of 1490 | 4 of 5 | That the almanac would lie between two sub-tables: the run ended at 5 50, the edge of its range. The line on the shift came in a window that held no shift as well."
  - "Is Locus counted from the mean Sun at the round's beginning? | 4 of 4 | None; two of the lines repeated a count the page's referee had made."
  - "Saturn and Jupiter in the twenty-six years not yet read: where the book's lengths of the rounds make the count step oddly | 9 of 9 | None."
  - "The same years, from the book's worked examples: five rounds named | 4 of 6 | Saturn's round of February 1494 did not stand a day earlier, and so not all five came."
  - "Venus's round of 1490 against the sub-table 5 40 | 3 of 3 | None; the gain over 5 50 alone is 2.7 minutes of arc in 46."

**4. SUGGESTED. Two things that bear the "year begun afresh" better than Mars does.**

- By my count from the reports, the change falls at the turn of the year in two rounds:
  - Saturn's round of July 1505: its last evenly filled stretch at the tables' place begins on 12 December 1505, the first a day earlier on 10 January 1506.
  - Jupiter's round of February 1488: 10 December 1488 and 10 January 1489.
- The Sun's column of 1506 is out of the common too; the page's part on the Sun has "1506 moves its tenth days".
- **Put, after "a year reckoned afresh from its first of January can.":** "Two rounds show where: Saturn's last evenly filled stretch at the tables' day begins on 12 December 1505 and its first at the day before on 10 January 1506; Jupiter's round of February 1488 changes between 10 December 1488 and 10 January 1489. And the Sun's column of 1506 is out of the common as well (the part on the Sun)."

**5. SUGGESTED. Three small limits on "nothing fitted".**

- `example_radices.py` and `radix_years.py` take nothing from the almanac. The rows of the radices are set by a rule inside the tables; it changes whole days only in the rows used, never minutes.
- The mix of sub-tables takes one figure from the almanac's own Sun, the far point's yearly motion (`example_centre_2.py`), which moves it by 0.04 of the way.
- Venus's round is taken as 583 days, where the print has 582.
- "and so is every later round" should carry what the page says further on: "to within half a minute for each round gone by".

**6. SUGGESTED. Thin leads.**

- 19 of the 148 pieces of Saturn, Jupiter and Mars show their place by two stretches or fewer.
- Three of them carry weight in "the noon before": Saturn 1482 (6 to 5), Saturn 1495 (6 to 5) and Mars 1477 (8 to 6). The same rounds are plain in their other year.
- The second sheet's third line came by two stretches (27 to 25 in my count), and only through the round's part in 1506.

## Short answers to the seven points

1. Yes. Saturn's 32 and Jupiter's 30 places come out the same in my own count; so do the pieces named (to one stretch), the mix for 1490 (43.6 at 0.88 against 46.4), and the place difference for 1484 (+0.43).
2. Yes for both programs; setting rows by the row before is fair and does not lean on the answer (finding 5 for three small limits).
3. Yes. The sheets are of 08:12:39, 08:28:31 and 08:38:38, before the years or pages they name were saved. Seals, board and programs' fingerprints agree, and each line is scored by its letter.
4. The pattern is borne; the habit, the "looser hand" and 1476 say too much (finding 1). That the count is unsealed is said plainly in its own point, but not that the border was read off afterwards.
5. Too much (finding 1).
6. Each quoted passage stands alike in both copies and in its place; the page says no more of the examples than they say, but for "to the minute" of later rounds.
7. Ten places, with words (finding 2), and the table of sheets (finding 3).

## The three lines

HEAD: A fourth thing, found on 7 December: whose tables. For Venus, Saturn, Jupiter and Mars the days for which the places were reckoned are counted from the beginning of the planet's own round, and they are days of Giovanni Bianchini's tables, which Regiomontanus had copied out: every tenth day, and for Venus the tables' own change to every fifth day and back. Reckoned year by year from the tables' own radices, as their rules teach for an almanac, the almanac's days are the tables' in 151 of the 163 pieces of rounds that show one, and the day before in nine. Saturn's and Jupiter's places in twenty-six years were foretold on a sealed sheet before those years were read, and came. Mercury shows nothing. Numbers I have held against the tables' only in two rounds of Venus, where they agree as a right reckoning from the Alfonsine tables would. Three works that may say it already I could not read; I do not call it new.

CARD: Venus, Saturn, Jupiter and Mars were reckoned for the days of Giovanni Bianchini's tables, counted from the start of each planet's round: by the tables' radices the almanac's days are theirs, or the day before, in nearly every case; numbers were compared only in two rounds of Venus, and agree; it may not be new.

LINE: At a sixth reading it held the text on the book's examples and tables of radices against the files, counted Saturn's and Jupiter's places again round by round through all thirty-two years, the pieces whose place changes at a new year and the round of 1490 against the sub-table 5 40, held the three new sheets against their seals and the board, and asked for three changes, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 30 with my notes for the thirty-first, and this conversation's own earlier turns: my reports of the thirty-first to thirty-fifth looks and the card sentence.
