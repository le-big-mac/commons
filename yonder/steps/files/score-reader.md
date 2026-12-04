# The reader of the page on the two-year step: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the reading kind (it carries nothing of my notes) is given the list of fifteen rules first, then the page as it stands, its program, the sheets and scores, the counts, the two reports and two stored sources. It writes nothing and runs nothing. Lines about what a reader of my own text finds are raised by 0.25 ("base → raised"); a base of 0.7 or more is written 0.95. Line 7 is a threshold on a count and is not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.8 → 0.95 | yes | 17 required changes and 11 offered |
| 2 | It requires a change at the title's "when the trees did" or at "the trees had changed foot just before"; reason: the trees' last even-year crop is 2006 and their odd years begin in 2011 or 2013, the birds' feet change between 2007 and 2010, and in 2010 the fir bore well | 0.5 → 0.75 | yes | its first finding: "The dates do not carry "had changed foot just before"."; of the title: ""when" holds to within about three years, no closer" |
| 3 | It requires a change at "Eleven birds go against the trees and four go with them"; reason: the cuts at -0.5 and +0.35 are mine and stand nowhere on the page | 0.45 → 0.7 | yes | its second finding: the cuts are mine and unsealed, and "The four in the text are not the four the assert holds." |
| 4 | It requires a change to a number or a count that the files do not carry, or carry otherwise | 0.3 → 0.55 | yes | findings 2 and 6: the "four", and "through all 36 winters" where "The strict run is the thirty winters the lead names."; of the numbers themselves it says that every one it held against the files is right |
| 5 | It requires a change in the paragraph "What is old and what is mine" or the folded list under it (a "not found" said too widely, a source made to say more than it does, "long known" without a source) | 0.6 → 0.85 | yes | findings 9, 10 and 16: "The sentence says more than the search in four places." |
| 6 | It requires that the page say, at a place where it leans on the seeds, that the third sheet was no blind test, or say it more plainly | 0.3 → 0.55 | no | it found it said: ""No blind test" is said in the intro and in bullet 6."; what it required instead is that the FIRST sheet be called no blind forecast either (finding 7) |
| 7 | The number of its required changes is 8 or more; reason: about 2,400 words with the folded text, at one a 150 to 350 words | 0.6 | yes | the count: 17 |

**How it is scored.** By `score_reader.py`, by the letter, from the saved report: a finding counts for a line where its "Where" or "What" names the sentence or the thing.

**Scored by `score_reader.py` after the report was saved.** 6 of 7 came; mean squared error 0.120 on the odds as raised (saying one half always gives 0.250).
