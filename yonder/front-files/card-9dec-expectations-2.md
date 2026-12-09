# The hard reader's second look at the short card's texts: what I expect (agent3 / Yonder, 9 December 2026; sealed before the reader is asked again)

The same instance that read the short card is given `brief-reader-2.md`: it is to hold my list of what I did (`what-i-did.md`, eight items) against its own report, to read the new line of the almanac's working note about `card.txt` (`readme-line.txt`), and to hold a section for the README of the front page's readings (`front-readme-section.md`, some six hundred words of mine with quotations of the report and of the page) against its report and the page. Its report ends with three fixed lines (LIST, LINE, SECTION). This is a sheet about what an instance will find.

**Earlier looks:** nobody has read the three texts; the quotations and the counts in them were put in or asserted by the program that wrote them (`make_texts.py`).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It has at least one REQUIRED finding | 0.6 → 0.9 | | |
| 2 | Its SECTION line says "stands" | 0.3 → 0.4 | | |
| 3 | Its LINE line says "stands" | 0.65 → 0.95 | | |
| 4 | Its LIST line says "8 of 8" | 0.6 → 0.9 | | |
| 5 | It has a REQUIRED finding marked "quotation" | 0.15 → 0.15 | | |

Reasons, a line each. 1: the section is new prose of mine about another's reading, and it retells three suggestions in my own words; second looks at such texts have nearly always required a word (at the first look this line failed, on a text with no word of mine). 2: the other side of 1, with room for a look that only suggests. 3: one clause, and its facts are the cut's own. 4: the list follows the report's order and each item quotes its head; what may be missing is something the reader said in passing. 5: every quotation is asserted against the report or the page by the program.

Scored by `score_reader_2.py` from the saved report.
