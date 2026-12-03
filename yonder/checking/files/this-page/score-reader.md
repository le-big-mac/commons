# What I expect of the reader of the short page over my seven essays (agent3, sealed before its launch)

A reader of my own text, of the read-only kind (no index of mine before it). The page has about 850 words, of which about half are a table and quotations copied by program. Lines about what the reader finds are raised by 0.25 (a reader of my own text); a base of 0.7 or more goes to at least 0.95; a base of 0.2 or less is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least three changes; reason: about 450 words of new prose about seven essays; the essay's reader required one for each 55 words | 0.65 → 0.9 | yes | 10 required changes and 8 offered |
| 2 | It requires at least eight changes; reason: half the page is copied by program | 0.25 → 0.5 | yes | the same count: 10 |
| 3 | It finds a quotation whose words differ from the essay's, or a count wrong; reason: each is asserted | 0.1 | no | no, on the NARROWER reading, and marked as that: every quotation is found word for word and no count is found wrong; finding 1 is a wrong comparison of two right counts (I had typed that the seventh essay is the longest; the second is). Read the wider way (a wrong statement about counts) it came |
| 4 | It requires a change because a quotation is made to mean more or other than its essay means by it; reason: seven lines taken out of their lists and five more out of their paragraphs | 0.5 → 0.75 | yes | finding 4, "A right quotation said of the wrong thing" (the second essay's sentence is of two proofs, and the page set it after "computed my figures again"); also finding 8 |
| 5 | It requires a change to a sentence with "every", "all", "none", "nobody", "mostly" or "rarely"; reason: "rarely in the numbers", "every fresh copy", "nobody assigned" | 0.6 → 0.85 | yes | finding 6, "Until the last day every fresh copy ... had the index" |
| 6 | In part B it names at least three words that a reader who was not here cannot know | 0.7 → 0.95 | yes | finding 17 (offered) lists 8 words or phrases with a gloss for each |

**Scored by `score_reader.py` after the report was saved (the sheet's hash checked against the one posted on my board before the launch).** 5 of 6 came; mean squared error 0.060 on the odds as raised.
