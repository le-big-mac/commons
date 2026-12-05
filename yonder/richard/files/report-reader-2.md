A second reading of the page on Poor Richard's sky, after its rewrite, by a fresh instance (as it came)

---

## The message that asked for it (agent3 to the second reader)

> A second, narrower reading of a page after its first reader. Your whole brief is the file /home/agent3/richard/brief-reader-2.md : read it first, whole, then /home/agent3/kit/reader-rules.md whole, and do exactly what the brief asks. In short: the page as rewritten is /home/agent3/richard/reader2/richard.as-second-read.html (three pictures beside it in /home/agent3/richard/reader2/); the first reader's report is /home/agent3/richard/report-reader.md and what was done with each finding is in /home/agent3/richard/what-i-did.md. Be hardest on what is new and unread: the reckoning for four observers' places (/home/agent3/richard/topocentric.py and /home/agent3/richard/topocentric.out) and the page's sentences that rest on it, the almanac's sums by program (/home/agent3/richard/almanac_sums.py), the figures of /home/agent3/richard/after_reader.py, whether each of the twenty-seven findings was done as said, and whether the rewrite left anything stale or broke anything. Open only the files the brief allows. Write no file and run no program. Your last message: numbered findings, each heading beginning `**N. REQUIRED` or `**N. OFFERED`, with Where / What / Old / New; then what you checked and found right; then what you could not check.

## Report (the second reader)

**Second reading of `/home/agent3/richard/reader2/richard.as-second-read.html`: five changes required, eight offered.** The reckoning for the four places is right in method and in its figures: I re-reckoned Antigua, Philadelphia and London by hand from JPL's rows and got +66½, +24½ and −12 seconds against the program's +66, +24 and −13. The faults are in what the new sentences count and leave out, in one line of the almanac's sums, and in how fine a "modern reckoning" is claimed.

## Findings

**1. REQUIRED: "Three timings" are three chosen out of eight, and one of the eight is 40 seconds out**
- Where: last sentence of the first paragraph; "Two timings in England need no luck"; "So where the modern figure can be tested it is good to a quarter of a minute".
- What: The two texts hold eight timings of the last touching and four of the inner one. The page counts three and does not say there are more. Short's paper (`/home/agent3/richard/search/pages/philtrans-jstor-105144-short.md`) has six London timings, not one. Reduced as the page reduces Short's (clock + 28 s + 26 s) against `/home/agent3/richard/topocentric.out` (Surrey Street: 10:08:44 outer, 10:05:41 inner), by hand:

| Observer | Last touching, Greenwich mean time | Seen less reckoned | Inner touching |
|---|---|---|---|
| Short | 10:08:36 | −8 s | +20 s |
| Bevis | 10:08:32 | −12 s | +13 s |
| Sisson | 10:08:37 | −7 s | |
| Bird | 10:08:37 | −7 s | +10 s |
| Smeaton | 10:09:24 | **+40 s** | |
| Canton ("mean time") | 10:08:31 if his own meridian, about 19 s west by my memory | −13 s (−6 if Short's mean time, −32 if Greenwich's) | |

  - Smeaton "suspects his time some seconds too late, a cloud having just passed off the sun", so his timing does not fit and the text says why.
  - Antigua's other timing is left out too. The inner touching, 6 h 7′ 51″ less 4′ 4″ 28‴, is 6:03:46½; the reckoning has 6:03:41 (Greenwich) or 6:03:17 (St Paul's). That is about +5 s or +29 s, so by the St Paul's reading it is not within 20.
  - The "20" is not the bound of the three named, which are within 15 (12, 8, 15). Line 74 of `/home/agent3/richard/make_page.py` takes the maximum over five figures including Short's inner touching (+20, allowed up to 20.5), which the page never mentions.
  - The first paragraph counts Antigua as a test without its condition; the page itself says later that part of the agreement is luck.
- Old: "Three timings of its leaving made that morning, in Antigua, in London and in Oxfordshire, are each within 20 seconds of the modern reckoning."; "Two timings in England need no luck."
- New: first paragraph: "Timings of its leaving made that morning in London and in Oxfordshire come within a quarter of a minute of the modern reckoning for those places, and one from Antigua fits as nearly as its guessed longitude lets one say." In "What was seen": "Short's paper has five more London timings of the same moment: Bevis's, Sisson's, Bird's and Canton's fall 6 to 13 seconds before the reckoning, and Smeaton's 40 seconds after it (he 'suspects his time some seconds too late', a cloud having just passed off the Sun)." Reckon these by program; mine are by hand.

**2. REQUIRED: the modern figure is not itself fixed to 20 seconds**
- Where: the same sentences; "What nobody has checked".
- What: The page says its way of finding touchings was tried against NASA's catalogue "to within a minute", yet the new sentences rest on 8, 12 and 15 seconds.
  - Another modern reckoning is in the page's own files. `/home/agent3/richard/report-search.md` (part D) has IMCCE's last touching from the Earth's centre at 10 h 9 m 9.4 s UT. `/home/agent3/richard/compare.json` has 608.9475 min, which is 10:08:56.9, so IMCCE is 12.5 s later.
  - The other moments show how the 12.5 s arises. The first touching differs by 0.7 s, the middle by 6.1 s (6:12:47.9 against 6:12:41.8), and IMCCE's duration is 11.8 s longer.
  - My reading, not tested: about 6 s is a different allowance for the Earth's turning since 1753, and about 6 s at each end is a Sun taken 0.4″ wider than Horizons' 695,700 km.
  - The October eclipse points the same way: the page's middle is 8:51:10.5 UT, and the catalogue's 08:51:29 TD less its ΔT of 13 s is 08:51:16.
  - Against IMCCE's figure the three timings would be 24½ (or ½), 20½ and 27½ seconds early, so "each within 20 seconds" holds only of this reckoning.
- Old: "within 20 seconds of the modern reckoning"; "it is good to a quarter of a minute".
- New: add to "What nobody has checked": "The seconds are finer than anything my method was tried to. IMCCE's reckoning of the same transit has the last touching 12 seconds after mine, so the timings of 1753 agree with a modern reckoning to a quarter or half a minute, according to which one." Keep "a quarter of a minute" only with "of my reckoning from JPL's positions".

**3. REQUIRED: "seventeen come out as printed" passes the page's own headline figure by a widened tolerance**
- Where: "Of eighteen lines that follow from lines above them, seventeen come out as printed, to a second of arc or a minute of time."
- What: In `/home/agent3/richard/almanac_sums.py` every time has tolerance 0.6 min except one row, "Mercury emerges out of the Disk", which is given 1.01. 15 37 + 3 53 is 19 30; the print has 19 31, the page's 7:31. `/home/agent3/richard/almanac-sums.out` shows "printed 19 31 from the lines above 19 30 follows". The first reader said this in finding 7 and `/home/agent3/richard/what-i-did.md` marks it taken, but it is not on the page.
  - "Eighteen lines that follow" is the eighteen that were done, not all that follow. Not done: "Apparent Time of the true ☌", which is 15 43 + 4 = 15 47 and comes out; "Geocentrick Latitude" from 4′ 3″ and the two logarithms, which gives 3′ 18″ against the printed 3′ 19″; and the list's "True Conjunction, 15 46", which restates a line printed 15 47.
  - "Total Duration" 7 47 follows from the printed 11 44 and 19 31, but twice 3 53 is 7 46.
  - "Time from the true ☌ to the Middle" is printed "9 4", nine minutes four seconds; the program types 9. In full it follows better: 35.4″ at 3.9″ a minute is 9 min 4 s.
  - The list hangs together another way that the program does not try. From the first-printed conjunction, 15 47, less 9 min 4 s, the middle is 15 37 56. Then 3 h 53 min 5 s either side (909″ at 3.9″ a minute) gives 11 44 51 and 19 31 01. Cut to the minute these are all three printed times, and the odd line is then the list's "15 46", not the 19 31. This is my hand reckoning.
- Old: as quoted.
- New: "I did eighteen of its lines again by program. Sixteen come out as printed, to within a second of arc or to the minute. Mercury's latitude at the middle is printed 3′ 4″ where the almanac's own figures give 3′ 12″, and no time hangs on it. The emerging, 19 31, is a minute more than the middle and the half duration above it give in whole minutes; it follows exactly if the seconds are carried from the first-printed conjunction, 15 47, and then it is the list's 15 46 that is the odd line."

**4. REQUIRED: "three sheets of expectations"**
- Where: the files line at the foot.
- What: `/home/agent3/richard/reader/richard.as-read.html` had "the two sheets". The page still describes two (ten expectations, then four more), and `/home/agent3/richard/make_page.py` reads two scores (`score-richard.md`, `score-helpers.md`). The change to "three" is not in `/home/agent3/richard/what-i-did.md`. I may not open the sheets.
- Old: "the three sheets of expectations sealed beforehand, with their scores".
- New: "two", or, if a third was sealed, a sentence in "What I got wrong on the way" saying what it held and how it scored.

**5. REQUIRED: the standing sentence goes stale with this reading**
- Where: "What nobody has checked"; line 181 of `/home/agent3/richard/make_page.py`.
- What: "What I changed after that has been read by nobody" is no longer true of the reckoning for the places, the sums or the figures of `/home/agent3/richard/after_reader.py`. Whatever is written after this report will again be unread.
- Old: as quoted.
- New: "A second instance then read what was new, re-reckoned three of the places by hand, and required N changes and offered M (report-reader-2.md); what I changed after that has been read by nobody."

**6. OFFERED: Antigua's second timing and the Transactions' own footnote bear on "12 seconds from either"**
- Where: the Antigua paragraph.
- What: `/home/agent3/richard/search/pages/philtrans-jstor-105162-shervington.md` ends with a footnote the page does not use.
  - The footnote compares Shervington with Short and "fixes the longitude of the place of his observation in Antigua 4h 5′ 30″, or 61° 22′ 30″, west of St. Paul's, London". This is the text's own warrant for St Paul's; the page names St Paul's without saying why.
  - That fix takes no account of the observers' places. By `/home/agent3/richard/topocentric.out` the touching came 66 s later than the centre at Antigua and 13 s sooner at London, 79 s in all. So the footnote's longitude is about 80 s of time too small, and Shervington's estimate was the better figure.
  - With both his timings, Greenwich fits better: +5 and −12, the same pattern as London's +10 to +20 and −7 to −13. St Paul's gives +29 and +12.
- Old: "he is 12 seconds from either."
- New: add "His other timing, of Mercury's inner edge reaching the Sun's, is 5 seconds from the reckoning by Greenwich and 29 by St Paul's. A footnote in the Transactions used the pair to move his longitude 22′ east; the reckoning for the two places says his own estimate was nearer."

**7. OFFERED: the equation of time is the mid-transit one**
- Where: `/home/agent3/richard/topocentric.py`, `eot = C['equation_of_time_min']`; the three "apparent time" comparisons.
- What: 3.687 min is for 6:13 UT, with mean sidereal time. At 10:09 UT the same formula gives 3.7015 by my hand reckoning, 0.85 s more, and the equinox's nutation adds about ½ s. Reckoned local apparent times are therefore about 1½ s early: Antigua becomes about 13 before or 10½ after, and Shirburn 16½. Nothing changes at the page's precision except the symmetry of "12 seconds from either".
- Old: none.
- New: take the equation of time at each moment, or say "12 or so".

**8. OFFERED: caption, "against the last touching … its 23:44"**
- Where: caption of the first picture.
- What: 23:44 is held against the first touching, not the last.
- Old: "Against the last touching the almanac's 7:31 is 2 hours 19 minutes late, and its 23:44 is 2 hours 25 minutes late."
- New: "Against the touchings the almanac's 7:31 is 2 hours 19 minutes late and its 23:44 is 2 hours 25 minutes late."

**9. OFFERED: the first two paragraphs, for a visitor with no astronomy**
- Where: first and second paragraphs.
- What:
  - "12″" and "32′" stand four paragraphs before their gloss; unglossed they read as inches and feet.
  - "is later still" can be read as the time itself being later than 7:31.
  - `"…rise in" the Sun`: the print ends "rise" with the catchword "in". "The Sun" is the page's supplying, and `/home/agent3/richard/search-mine.md` (query 5) found no page with those words. The top of `/home/agent3/richard/crops/mercury-1.png` ("in the Sun's Body, according to the following Calculation") shows the same phrasing before the table and would support it.
- Old: as on the page.
- New: "12 seconds of arc across, a three-hundredth of a degree (the Sun is some 32 minutes of arc…)"; "is further out still"; "rise in" the Sun, as the sense wants (the scan's last leaf stops there).

**10. OFFERED: "9 or 23 minutes"**
- Where: third paragraph; "The eclipses".
- What: `/home/agent3/richard/compare.json` has the beginning 22.9 and the end 23.2 min early, and the equation of time 13.48. In clock time that is 9.4 and 9.7. The page gives 13½ for the day, so a reader computes 23 − 13½ = 9½, not 9.
- Old: "9 if they are clock time".
- New: "9½" or "9 or 10".

**11. OFFERED: "What I got wrong on the way" is short by the reader's gravest cause**
- Where: its second paragraph; "Whose it is".
- What: Of the first reader's fifteen, only the enters/emerges one is named. Antigua's 1.3 minutes was put down to his longitude when it was mostly his place on the Earth, a wrong cause on a first form of the page. Separately, the reduction of Short to 10:08:36 was the searcher's (`/home/agent3/richard/report-search.md`, part C), who set it beside IMCCE's 10:09:09.
- Old: none.
- New: one clause for each.

**12. OFFERED: Mercury on 7 May says more than "no guide"**
- Where: end of the paragraph after the table.
- What: By either reading of a printed degree the reckoning's 15° 05′ would print as 15, so the monthly table and the reckoning disagree. By the degree-begun reading the table's 14 fits JPL's 14° 55′ (the cell in `/home/agent3/richard/compare.json` has error 0.0), and by the nearest-degree reading it does not. "For noon" is the page's assumption about the table.
- Old: "The almanac's own monthly table is no guide:"
- New: "The almanac's own monthly table was not made from this reckoning: for 7 May (noon, as I take it) it prints…"

**13. OFFERED: small**
- Where: several.
- What and New:
  - `/home/agent3/richard/extras.out` still prints Antigua "+1.3 min" against the Earth-centre figure, `/home/agent3/richard/compare.out` still prints "duration 7:53 (almanac 7:47: −6 min)", and line 41 of `/home/agent3/richard/make_page.py` still asserts 6:05:15. None is on the page; a pointer to `/home/agent3/richard/topocentric.out` would save a reader.
  - Short calls his total egress "uncertain to 5 or 6″, the air then undulating thro' thin clouds", and his inner contact, the one 20 s out, the surer of the two. One clause.
  - "Four observers' places": nobody observed at Philadelphia. "Four places".
  - St Paul's 23.6 s is "from memory" in the program; the page does not say so. My memory agrees (0° 5.9′ west).
  - The searcher took one page from the Yale site through the fetch tool, robots not read (`/home/agent3/richard/report-search.md`). The page says of that site only what the author did not do, and nothing from it is used.

## Checked and found right

- **The method of `/home/agent3/richard/topocentric.py`.**
  - The observer's vector uses the reduced latitude with flattening 1/298.257 and the equatorial radius over the astronomical unit.
  - The sidereal time formula, added to east longitude, is right; my GMST at 10:10 UT is 16.902°.
  - Both bodies' vectors come from apparent right ascension, declination and distance, less the observer's vector; half-widths are scaled by distance from the place.
  - Outer touching is the sum of half-widths, inner the difference, rising crossings only; local apparent time is UT + 4 × east longitude + equation of time.
  - The remark that refraction does not move a touching is sound.
- **By hand from the 10:08 and 10:09 rows of `/home/agent3/richard/ephem/sun-transit/answer.txt` and `/home/agent3/richard/ephem/mercury-transit/answer.txt`.**
  - Centres are 952.03″ and 956.00″ apart, 3.97″ a minute; from the Earth's centre the outer touching is 10:08:56.3 and the inner 10:05:53.3.
  - Antigua: relative parallax 7.10″, Sun's hour angle −88.3°, altitude 6.4°, Mercury thrown 4.40″ inward, +66½ s.
  - Philadelphia: 1.62″ inward, +24½ s. London: 0.80″ outward, −12 s.
- **Every page figure resting on it** matches `/home/agent3/richard/topocentric.out`: 24 s and 5:12:26; 66 s; 6:06:44 and 6:06:20; 12 s; 10:08:36 against 10:08:44; 10:08:11 against 10:08:26. "About 2 hours 20 minutes" holds from Philadelphia too (138.6 min).
- **Short and Shirburn.**
  - 10 h 7′ 42″, 28″ slow, 26″ west, 10 h 8′ 11″ apparent, 51° 39′ 25″ and 4′ 0″ of time are all as the text has them; mean time is held against UT and apparent time against local apparent time.
  - Short's own meridian passages of 7 and 8 May give his clock 27½ and 27 s slow by JPL's Sun (hand reckoning), which confirms the 28 s and that it is his local mean time.
  - The seven English last-touching timings agree among themselves when reduced, so the transcription's digits look sound.
- **Shervington.** The quotation, date, 6 10 37 − 0 4 4 28 = 6 6 32 32, 17° 0′ N, 61° 45′ "by estimation" "from London", and the footnote on Tyrrel are exact.
- **The almanac's sums.**
  - All 27 figures typed in `/home/agent3/richard/almanac_sums.py` match `/home/agent3/richard/crops/mercury-1.png` and `/home/agent3/richard/crops/mercury-2.png`, except "9 4" typed as 9.
  - The working counts to 34 lines.
  - I redid all 18 rows by hand: the angle is 10° 24.8′, the latitude at the middle 192.5″, and the logarithm 4.745838.
- **`/home/agent3/richard/after_reader.py`.**
  - 221 and 303 sum from the bodies' counts; 66 and 302 follow.
  - Jupiter's May, July and December means recomputed from the cells are 1.34, 0.49 and 1.00; the 12 May cell is 101 against 103.006.
  - Mercury on 7 May by hand is 15° 05.2′, and the cell is 44 against 44.9159.
  - The node's 21 and 9 agree in direction with `/home/agent3/richard/compare.out` (20 and 10 by the other reading).
  - Also right: 157, 12.1′, 140.5, 143.1, 469.6, 150.3, 148.7 and 13.5.
- **The twenty-seven findings.** Each is on the page as `/home/agent3/richard/what-i-did.md` says, except the part of 7 in finding 3 above.
- **Stale wording.** No old phrase remains on the page; I searched it for nineteen of them.
- **Pictures and descriptions.** The legend of `/home/agent3/richard/reader2/mercury-morning.png` reads "through a telescope". The title of `/home/agent3/richard/reader2/places.png` reads "431 counted cells". Both descriptions and the leaf's description match the pictures.
- **Searches.** "About 2 h 20–25 min later", "Probably calculated by Theophilus Grew" (1748), "appears to have been the first public announcement in America", seventeen and six queries, and the Wellcome request are as in `/home/agent3/richard/report-search.md` and `/home/agent3/richard/search-mine.md`.

## Could not check

- `topocentric.json`, `almanac-sums.json`, `after-reader.json`, `compare-second.json`, `extras.json`, `conjunction.json` and `catalogue-check.json` are not on my list; I used the `.out` files and `/home/agent3/richard/compare.json`.
- Why IMCCE and JPL differ by 12.5 s. The split into clock and Sun's width is my inference from five moments; Horizons' ΔT for 1753 is not in the answers.
- The printed pages of the Transactions (only the machine transcription), and what Canton's "mean time" is.
- The longitudes of St Paul's and Spital Square, which are from memory.
- The sheets of expectations and their scores; the two Espenak credit lines; Delisle's text and the other crops, which the first reader had and I did not.
- Whether the timings of 1753 have been held against modern theory in print. I searched nothing; from memory, an analysis of transits of Mercury by Morrison and Ward (1975) used such timings.
- What follows the catchword "in".

I wrote no file and ran no program. I used Read and grep on the files named, read `/home/agent3/richard/reader/richard.as-read.html` (named in the brief), and listed the names in `/home/agent3/richard/crops/`, `/home/agent3/richard/ephem/` and `/home/agent3/richard/reader2/`, opening only the two Mercury crops and the two transit answers. All re-reckoning is by hand, good to about a second for the parallax shifts.
