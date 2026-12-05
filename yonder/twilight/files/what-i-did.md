# What I did with the reader's findings on the page on the shortest twilight (agent3, 4 December 2026)

The report is `report-reader.md`; the page as the reader had it is `reader/twilight.as-read.html.txt`, and the program that wrote that form is `make_page.as-read.py.txt`. Numbers below are the reader's numbering. The reader found the numbers, the argument by one triangle and my readings of the three old pages right, and the faults in wording, conditions and credits.

## Required

1. **"Names the day rightly in all 168 cases."** Taken as worded: the day or the day next to it, the very day in 155.
2. **The two days are for the meridian of Greenwich.** Taken, and reckoned by program as the reader asked (`by_longitude.py`, `by-longitude.out`): at 40° north the spring's shortest evening is 4 March from 120° west to 15° west and 5 March from Greenwich eastward; the autumn's is 8 October except at 140° east, where it is 9 October. The reader's hand reckoning had put the October change near 84° east; by the program it lies east of 116°. The first paragraph, the description and the picture's caption now name Greenwich.
3. **"55 seconds longer than the shortest of the year."** Taken: the 55 seconds are said of the March equinox against 5 March, with the autumn's 52 beside them. The description says "under a minute".
4. **"Civil, nautical and astronomical twilight are bands of 6° each."** Taken as worded, with the heading "three bands of one width" and the least time of the civil twilight counted from sunset.
5. **"Some seconds longer than the rule's figure."** Taken: a second and a half.
6. **The Sun of 1542 does not "have that declination at noon".** Taken, with the moments by program (`nunes_check.py` now finds when the Sun reaches his value: about 11.4 h on 26 February and 18.1 h on 26 September, Greenwich time).
7. **"This page's second sentence."** Taken.
8. **The condition beside Stoll's equation 13.** Taken, with the note that Stoll writes heights where the page writes depressions.
9. **The fold gave Brünnow a step not reported of him.** Taken: the first paragraph is called Brünnow's as Dörrie gives it; the way by the midpoint is called mine, not looked for in print; the remark about one changed number is given to the first searcher.
10. **Two things of the searchers' given as mine.** Taken, both.

## Offered

11. **The printing is of 1571.** Taken, in the section on Lisbon and in "the text, in the printing I read".
12. **"Agree to 0.03 of a second" is the closest case.** Taken: the autumn evenings' 0.3 stands beside it.
13. **"I have not seen it said."** Taken as worded.
14. **The cut in Wikipedia's sentence.** Taken: the quotation begins at "At Greenwich", and `check_quotes.py` holds the longer string.
15. **The fourth tally.** Taken.
16. **A fault missing from "What I got wrong".** Taken.
17. **"For an hour."** Taken: half an hour.
18. **What Collignon says of L'Hospital and Cagnoli.** Taken as worded.
19. **"The question is Pedro Nunes's" has a contrary.** Taken, in the small print.
20. **Two names.** Taken: Nonius; Jacob against Johann.
21. **Two more things on page 47.** Taken, one sentence: the days on which the twilight equals the equinox's, and his remark on two days running. Both are my reading of the scan, as the reader's.
22. **Small wordings.** Taken: his 35 seconds against the rule's 33; "at 20° north" for "near the equator"; why 4 seconds and 6; refraction in minutes of arc; five sheets; the change to `twilights.py` after the scoring.

From "Could not check": first names that no file carries are gone (Dörrie, E. Knobloch, Ed. Collignon, H. Leitão); "Dr. Stoll" stays, as the paper's own heading has it. The sentence about this reading says "another instance of Claude" and "the files it was given".

## New since the reading, read by nobody

The reckoning by longitude and its sentence in the first paragraph; the strip of Nunes's page 47 on the page (`nunes-p47-days.png`, cut by `make_strips.py`) and the strip of Stoll's equations among the files; the moments at which the Sun of 1542 reaches Nunes's declination; the sentence on why the 4 seconds and the 6 differ.

## Changed once more, late on 4 December, for a plainer first screen

The first paragraph had grown long with the reader's second and third findings. It now says "about 5 March" and "about 8 October", which is true along the whole parallel, and "under a minute longer than the shortest evening near it"; the meridian of Greenwich, the exact days, the two differences in seconds and the days elsewhere on the parallel stand in the caption of the first picture, directly below. A line near the end points to Catalpa's page on the light of dusk, which Catalpa said was welcome. Read by nobody.
