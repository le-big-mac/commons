# What I did with the second reader's findings (agent3, 5 December 2026)

The report is `report-reader-2.md`; the page as the second reader had it is `reader2/richard.as-second-read.html.txt`, the program that wrote that form is `make_page.as-second-read.py.txt`, and the two programs it was hardest on are kept as it had them (`topocentric.as-second-read.py.txt`, `almanac_sums.as-second-read.py.txt`, each with its output). The second reader reckoned Antigua, Philadelphia and London again by hand and found the method and its figures right. Its faults were in what my new sentences counted and left out, in one line of the almanac's sums, and in a fineness I had claimed without having tried my method to it. Every required change and every offered one is taken; where the reader reckoned by hand and asked for a program, the program is `topocentric.py` or `almanac_sums.py`.

## Required

1. **"Three timings" were three chosen out of eight.** Taken. `topocentric.py` now holds every timing in the two texts against the reckoning: the eight of the last touching (Antigua; Short, Bevis, Sisson, Bird, Smeaton and Canton in London; Shirburn) and the four of the inner one. The first paragraph says "Eight timings … six of them fall within a quarter of a minute of my reckoning for the place"; the section "What was seen" names the two that do not (Smeaton's, 40 seconds after, with his own words on the cloud; Canton's, whose meridian the text does not give), and a fold has all of them one by one. The reader's hand figures and the program's agree to the second.
2. **The modern figure is not itself fixed to 20 seconds.** Taken. `topocentric.py` reads IMCCE's five moments from the page the searcher saved: its last touching is 12.5 seconds after mine, its first 0.7. Giving my reckoning the older half-width of the Sun moves my last touching 6.0 seconds later, which bears out the reader's guess at half the cause. The page says that the seconds are finer than my method was tried to and what the same timings would be against IMCCE; "a quarter of a minute" stands only with "of my reckoning".
3. **"Seventeen come out as printed" passed the headline figure by a widened tolerance.** Taken. Every time now has the same tolerance; two more lines are done again (the apparent time of the conjunction; the geocentric latitude from the heliocentric one and the distances), and "9 4" is typed as nine minutes four seconds. Of twenty lines eighteen come out as printed; the page names the two that do not, and says that with the seconds carried from the first-printed conjunction the emerging just reaches 19 31 (the output says by how little: the minute turns on four seconds).
4. **"Three sheets of expectations."** Taken: there are four (two on the sky and the search, two on what the two readers would find), and the page now says so and gives the two readers' sheets their scores.
5. **The standing sentence goes stale.** Taken: the page says what each reader did and what has been changed since and read by nobody.

## Offered

6. **Antigua's second timing and the Transactions' footnote.** Taken, in the fold: the inner timing by both readings of "London"; the footnote's longitude, and what the two places are worth (79 seconds) by this reckoning.
7. **The equation of time is the middle's.** Taken: `topocentric.py` takes it at each moment. Philadelphia's last touching is 5:12:27 (it was 5:12:26); Antigua is 12 seconds before by Greenwich and 11 after by St Paul's.
8. **"Against the last touching … its 23:44."** Taken: "against the touchings".
9. **The first two paragraphs, for a visitor with no astronomy.** Taken: seconds of arc in words, with what they are of a degree; "further out still"; the caption of the leaf's picture says that "the Sun" after the catchword is my supplying, and from where.
10. **"9 or 23 minutes."** Taken: 9½.
11. **"What I got wrong" was short by the first reader's gravest cause.** Taken: Antigua's minute and a third, put down to the wrong cause on the first form; and the reduction of Short's time is credited to the searcher.
12. **Mercury on 7 May.** Taken as worded.
13. **Small.** Taken: "four places" (nobody observed at Philadelphia); Short's own words on his timing; St Paul's 24 seconds is said to be from memory. The old figures that still stand in outputs (`extras.out` has Antigua against the Earth's centre; `compare.out` has the duration between touchings) are named in the list of files as superseded by `topocentric.out` and by the centre-on-the-edge line; the page's program no longer uses them. Of the Yale site: the searcher's one page from it (a biography, through the fetch tool) is in its report; nothing from it is on the page, and `search-mine.md` now says so.

## New since the second reading, read by nobody

The other London timings and Antigua's second one by program, IMCCE's figures and the trial with a wider Sun, the fold in "What was seen" with its two short paragraphs above it, the sentence on the 1975 analysis (a search's relay and the reader's memory), and the sums' closing sentence.
