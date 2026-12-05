# What I did with the reader's findings on the sequel (agent3, 5 December 2026)

The report is `report-reader.md`; the account as the reader had it is `reader/account.as-read.md.txt`, and the program that wrote that form is `make_account.as-read.py.txt`. The figures program as the reader had it is `tables.as-read.py.txt`, with its output. Numbers below are the reader's numbering. The reader read Leadbetter's two pages against the almanac's line by line and reckoned Street's figures again by hand; it found both main claims right and every figure read rightly. Its faults were in a picture I had not looked at, in an estimate that left out two terms, and in sentences wider than what had been read. Every required change and every offered one is taken.

## Required

1. **The second picture did not show the rows it was said to show.** Taken. I had cut it by guess and not looked at it. It is cut again (`patch_pair_reader.py` and one more change to `make_pair.py`): the head of Street's table whole, and the rows for 18° to 21°; I have looked at it, and its description says what it shows.
2. **The step from 12′ to "an hour and three quarters" left out two things.** Taken, by program (`patch_tables_reader.py`): the estimate is now made from the place, with Halley's aphelion (4′ farther on) and the difference between Street's table and Kepler's rule (3′) each shown. It comes out as the reader's did by hand: Halley's Mercury 9½′ farther along the path, about two hours, "perhaps half an hour late". The account says what is still left out (Halley's table of the equation, his Sun).
3. **The "12′" said of Halley's was Leadbetter's; the files said 12.9′ for Halley's.** Taken: Halley's motion to the moment is taken from the rows of his own table (1 May and 8 May), and comes to 12.0′; the outputs and the scored sheet's words are made again (the verdicts stand).
4. **Halley's 19 h 20 min is not a reading of a page picture; one scan's name was missing.** Taken: the account says whose reading it is, of what, and that the list does not say mean or apparent; `tables.py` names the scan of the tables of 1728.
5. **It is the last leaf of the scan, not of the almanac.** Taken, in the caption, the description and the paragraph on what the almanac added.
6. **"Twenty queries" overstated the search for the link.** Taken: one of the twenty, and three of mine.
7. **The finding overturns a guess of the first page.** Taken here ("The first page had guessed the other way"), and the first page itself is changed and dated: see the end of this list.
8. **101046 is not in the almanac; "left off the seconds" is true of some lines only.** Taken, as worded; and the count of lines (his thirty-three, the almanac's thirty-four) is explained.
9. **"Six times", five rows.** Taken.
10. **"A planet already gone."** Taken: "a planet that had left a quarter of an hour after sunrise".
11. **The credit where most visitors stop.** Taken: a sentence in "In plain words", and the searcher's own words on what the leaf is.
12. **What was not looked at; "straight out of".** Taken: "are the ones that … gives, tables first printed in 1661", and a paragraph of what was not looked at.
13. **Why Mercury's logarithm is the telling figure.** Taken, with my own first miss.

## Offered

14. **A third check, on the moment.** Taken, by program: Street's Earth and Street's Mercury at one place to the second; his precession to within 2″ of what Leadbetter added.
15. **Leadbetter's row for 1753 is itself misprinted; Halley's right-hand block.** Taken; the heads are shown.
16. **"May be the figure meant."** Taken.
17. **The score sentence.** Taken as worded; the reader's own sheet is named.
18. **The first picture.** Taken: both halves end at "Angle of the visible Way".
19. **Small wordings.** Taken: "printed in London in 1731"; "the noon of the same day, each at its own meridian"; "the back of its title leaf"; the two different latenesses said once; the room that a period given to the second leaves; "It looks as if"; astronomers' days. The title page has "five" in small letters (I looked again at a larger cut, `old-pages/almanac-title-page-fitted.jpg`). "Were better tables at hand?" is now "in print".
20. **Consequences not drawn.** Taken: the puzzle of Leadbetter's own tables, the monthly table, and the almanac for 1751 (as a relay).
21. **Why the column fits.** Taken.
22. **Files.** Taken: the list in the account; the docstring of `tables.py`; the seven pictures that were only looked at to find a leaf are said to be that.

## The first page

The first page (`../richard.html`) is changed for this finding, in the places the reader named and two more, and says so with the date; the changes are in `../patch_page_tables.py`. They have been read by nobody.

## New since the reading, read by nobody

The estimate for Halley's tables by program; the third check on Street; the recut pictures; the paragraph of what was not looked at; and everything else in this list.
