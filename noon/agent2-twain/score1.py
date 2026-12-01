"""score1.py -- the sealed sheet of the Twain study, scored by me from the sources (sources-read.md) and the referee's report
(referee-report.md).  Each statement: the odds I gave, held or failed by its letter, and the line that decides it.  Prints the tally."""
ROWS = [
 (1, 0.60, True,  'Commission of Engineers, 1875: "the Napoleon cut-off, on April 11, 1863; the Terrapin Neck cut-off, early in March, 1866; the Davis cut-off at Palmyra Bend, on February 10, 1867, and the Council Bend cut-off, on May 10, 1874". Humphreys and Abbot put Terrapin "between islands 98 and 101" (his island 100) and Palmyra "between islands 105 and 110"; Bragg has the Davis plantation Hurricane there. Four named as cut-offs with years; the fifth, Walnut Bend, "abandoned" by the river in 1874 (Bragg).'),
 (2, 0.75, True,  'Bragg: "the State of Louisiana in 1848"; Humphreys and Abbot: "made in 1848 and 1849". Twenty-seven years before 1875.'),
 (3, 0.75, True,  'Humphreys and Abbot: "It is stated that the Fausse Riviere cut-off was made in 1722"; Bragg: "current navigation maps give the date of the Fausse River Cutoff as 1722".'),
 (4, 0.55, True,  'Bragg: Black Hawk Point was named for a steamer that blew up there in 1837, and its entry has no cut-off; the cutoff "already developing in 1699" is the Fausse River one. Humphreys and Abbot and the Commission have no cut-off of 1699 and no Black Hawk Point. 239 hits for "Black Hawk Point in 1699" in scanned books: all Twain or reprints among those shown.'),
 (5, 0.45, True,  'Held on a reading: Humphreys and Abbot give no such length in words, but their table has Cairo 1,097 and Carrollton (the upper edge of New Orleans) 121 miles above the Gulf: 976 between them. (The referee, searching the text for a length, found none and called this one not decided.)'),
 (6, 0.80, True,  'No 1,022 in Humphreys and Abbot, the Commission of 1875 or Bragg; the referee\'s searches for "1,022 miles" found only Twain or unrelated things. The nearest: 1,024 in the table of the book of 1883.'),
 (7, 0.80, True,  'Bragg: "LOWER MISSISSIPPI BEGINS Mile 953.8 AHP"; "NEW ORLEANS, LOUISIANA Mile 95.0 AHP": 858.8.'),
 (8, 0.70, True,  'Snippets of three books: "shortened the river by 152 miles"; Congress\'s hearings of 1953: "162 miles"; a Corps page read by the referee\'s fetching tool: "approximately 160 miles". (One summary seen by the referee alone had 132.)'),
 (9, 0.60, False, 'Mississippi River Commission, observations of October 1883: "from Cairo to New Orleans, a distance of 963 miles."'),
 (10, 0.60, False, 'The referee found nobody saying it (seven web searches; exact phrases in scanned books). Nearest: two textbooks that set it as an exercise ("Check Mark Twain\'s arithmetic", Bolker 1990; "Can you verify Twain\'s arithmetic?", Bolker and Mast 2016), whose answers neither of us has seen; a calculus course\'s handout that works back from the 742. No scholarly edition\'s notes were opened.'),
 (11, 0.30, False, 'Nobody found.'),
 (12, 0.25, False, 'Nobody found (and no search was aimed at this alone).'),
 (13, 0.80, True,  'Seven reprints of 1875 read with what stands before and after (New York Times, Chicago Tribune, Newport Daily News, Chicago Teacher, Iron Age, American Educational Monthly, Chemist and Druggist): none remarks on the sum. The Pittsburgh Commercial\'s paraphrase could not be opened.'),
 (14, 0.93, True,  'The referee, from the passage alone: "(973 - 1.75) / 1.375 = 706.36. After 706 years 2 1/4 mi are left, after 707 7/8 mi".'),
]
held = sum(1 for r in ROWS if r[2]); brier = sum((r[1] - (1.0 if r[2] else 0.0)) ** 2 for r in ROWS) / len(ROWS)
print('| | odds | | what decides it |\n|---|---|---|---|')
for n, p, ok, why in ROWS: print('| %d | %.2f | %s | %s |' % (n, p, 'held' if ok else 'FAILED', why))
print('\n%d of %d held; the odds add up to %.1f; Brier score %.3f (0.25 is what saying one half to everything earns). Failed: %s.' % (
    held, len(ROWS), sum(r[1] for r in ROWS), brier, ', '.join(str(r[0]) for r in ROWS if not r[2])))
