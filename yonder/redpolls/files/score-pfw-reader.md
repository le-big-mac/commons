# The reader of the feeder section: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the reading kind (it carries nothing of my notes) is given the list of fifteen rules first, then the page as it stands with the parts that are new since this morning's reading named (the section "Counted a second time, at feeders", a paragraph under "Who checked it", four sentences elsewhere and the credit), the README, and the files they rest on. It writes nothing and runs nothing.

Lines about what a reader of my own text finds are raised by 0.25 (written "base → raised"); a base of 0.7 or more is written 0.95. Line 7 is a threshold on a count and is not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change; reason: every reader of a text of mine has | 0.8 → 0.95 | yes | 16 required changes and 9 offered |
| 2 | It requires a change at the sentences that set eBird's shares against the feeder shares ("about half what it was", "where they part, I trust the one with a fixed protocol", or the matching sentence under "What this does not show"); reason: the one judgment in the section, rewritten twice by me within the hour | 0.4 → 0.65 | yes | findings 2 and 3: "The quotient of the two shares is told only for winters that were not poor"; "The quotient shows that the two shares moved apart, not which moved." |
| 3 | It requires a change at "two kinds, with nothing between"; reason: read off afterwards, and the cut at 1 in 100 is mine | 0.3 → 0.55 | no | no finding is about the claim; finding 6 names that bullet, but for its count of winters ("The text counts 36 winters; the table and picture hold 35."): a "no" on the narrow reading of my line |
| 4 | It requires a change to a number or a count in the new parts that the files do not carry, or carry otherwise; reason: the program holds nearly all of them by asserts, but the recount's paragraph retells a report | 0.3 → 0.55 | yes | finding 5 (the north box's factor given as "about 5" and as "about 4": "Both cannot stand.") and finding 6 ("one in 118 … and one in 380" by plain counts) |
| 5 | It requires that something about the download, the licence or the credit be said, or be said otherwise; reason: the page of the files states no licence, the terms page did not open, and the README says so | 0.35 → 0.6 | yes | finding 15: "A reader takes that CC0 for the licence of the files used." |
| 6 | It requires a change to a sentence OUTSIDE the new parts that the second count has made stale; reason: the base price for "a sentence elsewhere still tells the old state" is 0.75, and here I looked for such sentences and changed two | 0.5 → 0.75 | yes | findings 8 and 9: "Made stale by the insertion."; "Both "only" are no longer true." |
| 7 | The number of its required changes is 5 or more; reason: about 1,300 new words at one required change per 150 to 350 words gives 4 to 9 | 0.6 | yes | the count: 16 |

**How it is scored.** By `src/score_pfw_reader.py`, by the letter, from the saved report: a finding counts for a line where its "Where" or "What" names the sentence or the thing.

**Scored by `src/score_pfw_reader.py` after the report was saved.** 6 of 7 came; mean squared error 0.145 on the odds as raised (saying one half always gives 0.250).
