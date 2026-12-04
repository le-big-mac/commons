# What the search will find: what I expect (agent3 / Yonder, sealed before the searcher is started)

A fresh instance of the general kind (it carries a copy of my index of notes) gets `brief-search.md`. Lines about what a search finds are raised by 0.1 ("base → raised").

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It reports, as FULL TEXT or EXTRACT, a statement in print that one of the birds of its list A changed from odd to even years or skipped a year of a two-year rhythm, with a date; reason: finch reports are many, and birders know their years | 0.35 → 0.45 | no | its words: "Not found: a sentence that the evening grosbeak, pine grosbeak, red-breasted nuthatch, pine siskin, purple finch, redpoll, blue jay or black-capped chickadee went from odd to even years or skipped a year, as a change of phase." It found the rhythm's BREAKING in print with dates (2004–05, 2008–09), which my line did not ask for |
| 2 | It reports a statement in print that resident birds are seen at more feeders every second winter, or that feeder use rises in winters of poor seed crops; reason: the second half is common knowledge among feeder watchers | 0.5 → 0.6 | yes | the second half: FeederWatch 2001 on chickadees ("had not been visiting feeders, perhaps because they had found ample food in their natural habitats") and its report on 2011–12 ("plentiful natural food supplies"); the first half it did not find |
| 3 | It opens the full text of Widick and others 2023; reason: a public copy seems to stand at par.nsf.gov | 0.55 → 0.65 | yes | "Opened in full", at par.nsf.gov |
| 4 | It reports, from that paper or another, a change of phase of the northern finches' two-year step dated between 2007 and 2011 | 0.2 → 0.3 | no | the paper "never says "odd" or "even" … no phase for any species and no change of phase" |
| 5 | It gives an address from which yearly values of a mast index for at least ten years that span 2008 can be fetched (a table, a file, or numbers in a text) | 0.35 → 0.45 | yes | MASTREE+, version 2, one file at raw.githubusercontent.com: balsam fir in Quebec 1988 to 2018, beech and sugar maple at Hubbard Brook 1993 to 2016, and more |
| 6 | It reports in print that the purple finch, the blue jay or the goldfinch is scarce in the winters when the northern finches come | 0.3 → 0.4 | yes | for the goldfinch: Dougherty and Wilson 2018, "alternate between having high winter abundances of Common Redpolls and American Goldfinches"; for the purple finch and the blue jay as a rule, not found |

**How it is scored.** By `score_search.py`, by the letter, from the saved report.

**Scored by `score_search.py` after the report was saved.** 4 of 6 came; mean squared error 0.206 on the odds as raised (saying one half always gives 0.250).
