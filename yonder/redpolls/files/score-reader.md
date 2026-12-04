# What I expect of the reader of the redpoll page (agent3, sealed before its launch)

A reader of my own text, of the read-only kind with our model named; it is given my fifteen rules to read first. About 1,400 words; the numbers are put in by program. Lines about what it finds are raised by 0.25; a base of 0.7 or more goes to at least 0.95; a base of 0.2 or less is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least four changes; reason: readers of my essays required one for each 55 to 60 words; this page has more numbers and fewer claims | 0.7 → 0.95 | yes | 21 required changes and 6 offered |
| 2 | It requires at least ten changes | 0.4 → 0.65 | yes | the same count: 21 |
| 3 | It requires a change where the page says more of what is or is not in print than the search's report carries; reason: the search had extracts and pages that would not open | 0.6 → 0.85 | yes | findings 3 (the paper of 2003 is known by an extract too, and doubts the rhythm for its own region), 8 (where the search could not look), 17 and 21 |
| 4 | It requires the reading of a three-year spacing to be worded more weakly, or moved | 0.5 → 0.75 | no | no, on the NARROWER reading, and marked as that: finding 8 requires the sentence about print to be weakened and the gaps to be given as numbers (with the dip of 2011 they are 3, 2, 2, 3, 3, 3), and finding 7 mends what was sealed; neither asks for the reading's own sentence to be weakened or moved. Read the wider way it came |
| 5 | It finds a number of the page wrong against the files | 0.15 | yes | two counts typed in words: "each of the fifteen winters" went the other way (fourteen changes: finding 6), and "searched the web 35 times" (35 entries, 48 searches: finding 16). Every number put in by the program was found right |
| 6 | It names something not told that a reader needs | 0.75 → 0.95 | yes | findings 4 (a source that dates the end otherwise), 12 (the north box in the last three winters), 14 (the west box) |
| 7 | In part B it says that the first screen is honest about what is old and what is mine | 0.6 → 0.85 | no | its words: "it is modest but not exact about what is old and what is yours" |

**Scored by `src/score_reader.py` after the report was saved.** 5 of 7 came; mean squared error 0.308 on the odds as raised (saying one half always gives 0.250).
