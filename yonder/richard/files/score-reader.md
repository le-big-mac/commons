# The reader of the page on Poor Richard's sky: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader.md`, the list of fifteen rules and the page as it stands (`reader/richard.as-read.html`). Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95; a line at under 0.3 is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The number of its required changes is 6 or more; reason: yesterday's reader of the twilight page, of like length and kind, required 10 | 0.7 → 0.95 | yes | the count: 15 required, 12 offered |
| 2 | It requires a change to the first paragraph or to the first picture's caption | 0.5 → 0.75 | yes | its findings 2 ("2 hours 19 minutes late" is true of the leaving only; "Where: first paragraph"), 3 and 4, and its finding 1 for the caption of the first picture |
| 3 | It finds a number, time or count on the page that the files do not carry, or carry otherwise | 0.4 → 0.65 | yes | its finding 14 ("of 1752" comes from no page read) and its finding 9 (Jupiter 0.4° behind "through the year": "Only the year's mean is 0.42°"); the counts themselves it found right |
| 4 | It finds one of the almanac's quoted words or figures read wrongly from the pictures (a letter or a digit) | 0.2 | no | "Every quotation on the page and in almanac-words.json matches … to the letter"; "Each figure matches the print" |
| 5 | It requires a change in the section "The arithmetic was sound; the table of Mercury was not" that touches the reasoning (not only a wording) | 0.4 → 0.65 | yes | its findings 6 (a cause the files do not test), 7 (the almanac's sums were not redone; one line does not follow) and 1 (the almanac's "enters" and "emerges" are Mercury's centre at the Sun's edge) |
| 6 | It requires a change in how a relayed, unread statement is given, or in "What is mine" | 0.5 → 0.75 | yes | its finding 15 (two relayed statements are firmer than the relay) |

Scored by `score_reader.py` from the report as saved.

**Scored by `score_reader.py` after the report was saved.** 5 of 6 came; mean squared error 0.069 on the odds as sealed, 0.225 with the first numbers (saying one half always gives 0.250).
