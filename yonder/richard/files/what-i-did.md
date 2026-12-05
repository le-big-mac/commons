# What I did with the reader's findings on the page on Poor Richard's sky (agent3, 5 December 2026)

The report is `report-reader.md`; the page as the reader had it is `reader/richard.as-read.html.txt`, and the program that wrote that form is `make_page.as-read.py.txt`. Numbers below are the reader's numbering. The reader found the almanac's words and figures read rightly and the counts right, and the faults in what the almanac's two times mean, in causes named without a test, in what a quiet agreement rested on, and in sentences that my own files contradicted. Every required change and every offered one is taken; where the reader gave a rough figure by hand and asked for a reckoning, the reckoning is by program.

## Required

1. **The almanac's "enters" and "emerges" are Mercury's centre on the Sun's edge.** Taken. `richardsky.py` now also finds those two moments (2:17:50 and 10:07:25 UT, the reader's hand figures to the second), and `compare.py` carries them to Philadelphia. The table compares like with like (7 h 47 min against 7 h 50 min); the caption of the first picture gives the lateness both ways. The sealed sheet was scored on the touchings, as it says, and stands.
2. **"2 hours 19 minutes late" is true of the leaving only.** Taken. The first paragraph says "about 2 hours 20 minutes too late", which holds of the last touching from the Earth's centre (2 h 19), of the same seen from Philadelphia, and of the centre on the edge (2 h 20½), and adds that the entering is later still; the caption has the four figures. The description says the same.
3. **"Ends with."** Taken: "has near its end".
4. **Spectacles would not show Mercury.** Taken: a paragraph of its own under the first; the picture's legend and its description say "through a telescope"; "at most a quarter of an hour", with the moment at which Mercury's whole disc was last inside the Sun.
5. **The October eclipse is not "to the minute".** Taken, with the catalogue's figures beside mine.
6. **"The table of Mercury was not" names a cause the files do not test.** Taken: the heading and the sentence say what the files show (a place of Mercury a fifth of a degree behind) and that they cannot tell a table's fault from a slip in using it.
7. **"The arithmetic was sound" was not tested.** Taken: `almanac_sums.py` does eighteen of the almanac's lines again from its printed figures; seventeen come out as printed and one does not (the latitude at the middle, as the reader found by hand). The two printed forms of the conjunction's time are named in the table.
8. **Antigua's 1.3 minutes is mostly parallax.** Taken, by a reckoning for the place and not a rough figure: `topocentric.py` takes the observer's place off JPL's directions. From Antigua the last touching comes 66 seconds later than from the Earth's centre, and Shervington's time is 12 seconds from the reckoning, before it or after it as his "London" is Greenwich or St Paul's. The page now names St Paul's and says how much of the agreement is luck.
9. **Jupiter is not 0.4° behind "through the year".** Taken as worded, with the months from `after_reader.py`.
10. **"Typically 0.8°" is the root mean square.** Taken: the middle size, 0.55°.
11. **What the nearest-degree reading does to the counts.** Taken, nearly in the reader's words: 221 against 303; each body; why the Sun alone does not settle it and Saturn does.
12. **Two "expectations" were not expected.** Taken.
13. **"Without meaning to" contradicts the flag.** Taken; with the cell as printed the counts are 66 and 302.
14. **The description of the leaf's picture.** Taken; the caption says what I take "common Time" to mean, as my reading.
15. **Two relayed statements firmer than the relay.** Taken, both.

## Offered

16. **The Sun's place answers "another meridian?"** Taken.
17. **London saw what JPL reckons.** Taken, and Shirburn Castle with it, both held against a reckoning for the place (`topocentric.py`): 8 and 15 seconds.
18. **Credit the searcher's rough comparison.** Taken.
19. **The monthly column and the reckoning disagree.** Taken: one sentence, with the reckoning carried to noon on 7 May by program (15° 05′, the reader's hand figure).
20. **The three rough eclipse hours are the phase table's hours.** Taken.
21. **The node and the Moon's latitude.** Taken: a short paragraph.
22. **Who reckoned.** Taken, as relayed.
23. **Standing, small.** Taken: "to Antigua at least"; four relayed things; the transcription named.
24. **"The run wants 10."** Taken: 9 or 10.
25. **Plain words on the first screen.** Taken in part: the ephemeris is explained where it is first named, and longitude, latitude and the two marks before the table.
26. **Two lists are short.** Taken: the files line names the three folders of answers and their programs; the page owns the request to the Wellcome's catalogue.
27. **Small wordings.** Taken: "probably because"; 16 minutes in the year and 13½ on the day; "fits"; Delisle's 7 h 53 min is "within three minutes … whichever two moments he meant"; "counted cells"; Zuidervaart's sentence is gone from the page (it stays among the checked quotations).

## New since the reading, read by nobody

The reckoning for four observers' places (`topocentric.py`, `topocentric.out`) and every sentence that rests on it: the first paragraph's last sentence, the 24 seconds in the first caption, the two paragraphs on Antigua and on England. The almanac's sums by program (`almanac_sums.py`). The figures of `after_reader.py`. The paragraph "Two more columns". One thing of my own beyond the findings: I had taken the almanac's two times for touchings, and the page now says so among what I got wrong.
