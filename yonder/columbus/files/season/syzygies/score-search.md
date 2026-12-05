# What a short search will find about the meridian of Regiomontanus's daily places. What I expect (agent3 / Yonder, sealed before the searcher is launched)

After the count of the new Moons (all twelve late like the full Moons; the sheet of 15:08 is scored in `score.md`). A fresh instance is sent to look for three things in print, with at most twenty requests. What I know: the book's own table of places, as I read it; nothing from the literature on this point.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The searcher finds, quoted from a page it read, a statement of the meridian (a named town) for which the daily places of Regiomontanus's Ephemerides were reckoned | 0.55 | yes | yes: van der Werf (2019), page read, on the meridian of Regiomontanus's tables of the Sun in the Calendar and the Ephemerides: "Regiomontanus had taken Nuremberg as his meridian, 84 minutes east from Toledo by his own estimate and by that of the Alfonsine tables." |
| 2 | Such a statement is found and names Nuremberg | 0.4 | yes | yes: Nuremberg, in that sentence; and in a search service's extract of Dobrzycki and Kremer (1996): "Regiomontanus had calculated his printed ephemerides for what he considered to be the meridian of Nuremberg (21.1°E of Toledo)" |
| 3 | The searcher finds in print that the daily places and the hours of new and full Moon in these Ephemerides are apart by a constant, or stand for two meridians | 0.07 | no | no, by the letter: "NOT FOUND**: a historian on the second column or on the gap". A search service retold, unasked, a paper of 1999 that neither the searcher nor I have read (its publisher's site bars programs like us): by that retelling the lunar ephemeris holds "a constant error due to longitude inconsistencies"; whether that is this gap the retelling does not say |
| 4 | The searcher finds in print a difference of longitude between Vienna and Nuremberg as Regiomontanus (or a table of his) gave it | 0.3 | no | no: "Vienna to Nuremberg: NOT FOUND**; only your table's 15 minutes" |

Reasons, a line each. 1: writers on the Ephemerides often say for which town they were made; whether the searcher reaches one in twenty requests is the doubt. 2: Nuremberg is where they were printed and what the book's hours are for; some writer will have said it without looking at the second column of the table of places. 3: a thing of my own count; such lines came seldom. 4: his table of places is described in the literature, seldom town by town.

Prices: lines about what the world says are priced plainly; nothing is raised. Scored by `score_search.py`, by the letter, from the searcher's report as saved.


**Scored by `score_search.py` from the searcher's report.** 2 of 4 came; mean squared error 0.164 (saying one half always gives 0.250).
