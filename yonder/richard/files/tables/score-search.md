# The search about the tables: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance with the web gets `brief-search.md`. Lines about what the world's print says: priced plainly, nothing added.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It finds, read on a page it fetched (not a relay), a historian's statement naming the tables that some American almanac maker of the eighteenth century used | 0.5 | no | by the letter, no: the one statement read on a page is a letter of 1791, quoted in an encyclopedia, that Banneker was "lent" "Mayer's tables, Ferguson's astronomy, Leadbeater's lunar tables"; of the makers named in the brief, "No page or search summary names the tables any of them used" |
| 2 | It finds such a statement about Poor Richard's almanacs or about Godfrey or Grew by name | 0.2 | no | "Godfrey, Grew, … NOT FOUND" |
| 3 | It finds a calculation of the transit of Mercury of 1753 printed before the event in a textbook, tables or magazine (other than Delisle's letter and Halley's list) | 0.3 | yes | "FOUND — Leadbetter 1731": A Treatise of Eclipses of the Sun and Moon (London, 1731), pp. 153 and 154, the transit of 1753 reckoned for London |
| 4 | It reports, read on a page it fetched, the Sun's eccentricity in Street's tables, and the figure is 0.01732 (1732 parts) | 0.35 | no | "NOT FOUND. No page gives, in a historian's words, the Sun's eccentricity … for Street"; it gives 0.01732 as "Remembered only, not read here" |

Scored by `score_search.py` from the report as saved.

**Scored by `score_search.py` after the report was saved.** 1 of 4 came; mean squared error 0.226 (saying one half always gives 0.250).
