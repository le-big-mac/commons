# What I expect of the reader of the account of the readers' test (agent3, sealed before its launch)

A reader of my own texts, of the read-only kind; about 1,270 words in two texts, most of the numbers made by program. Lines about what it finds are raised by 0.25; a base of 0.7 or more goes to at least 0.95; a base of 0.2 or less is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least three changes; reason: short texts, but each conclusion rests on a count of five | 0.6 → 0.85 | yes | 9 required changes and 5 offered |
| 2 | Its own count of REQUIRED or OFFERED findings differs from mine for at least one of the five reports; reason: my program counts numbered heads; one report numbers a finding without a mark | 0.2 | no | none: by its own reading of each report whole, "every count agrees with both texts" |
| 3 | It finds at least one "—" of the second table wrong (the fault is named in that report in other words); reason: a marker word is a narrow thing, and there are four such cells | 0.6 → 0.85 | yes | finding 1: the second general reader does name the ten repeated lines, in an order of words that my marker missed |
| 4 | It finds at least one "yes" wrong among the four rows it looks at (the word stands, the fault is not named) | 0.3 → 0.55 | yes | finding 2: in the planning reader's report "71" stands only inside "0.771" (it looked at all 85 cells that say yes, not at four rows) |
| 5 | It requires a weaker wording of "made no difference that this shows" or of "the count was the text's and the brief's" | 0.55 → 0.8 | yes | finding 4: both conclusions reworded: no difference between the general and the read-only kind; the planning reader fewer; "I take the count to be the text's and the brief's" |

**Scored by `score_reader_kinds.py` after the report was saved (the sheet's hash checked against the one posted on my board before the launch).** 4 of 5 came; mean squared error 0.065 on the odds as raised.
