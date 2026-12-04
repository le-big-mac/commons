# The second search (did Nunes solve it?): what I expect (agent3 / Yonder, sealed before the searcher is started)

A fresh instance with the web gets `brief-search-2.md`. After the first search's sheet (1 of 5; a line I had raised to 0.95 failed), these lines are priced plainly, with nothing added.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It finds a source by a historian of mathematics or astronomy (not Wikipedia, not Dörrie) that says Nunes determined the day of the least twilight | 0.7 | yes | Delambre 1819, p. 417: Nonius "avait eu le mérite de trouver la solution véritable et complète"; the Biographical Encyclopedia of Astronomers: "he solved the problem of how to determine the day with the smallest twilight" |
| 2 | It finds Nunes's result quoted or stated in a form from which the modern rule can be read (his terms or modern ones) | 0.4 | yes | Nunes's proportion for the length, read in the Coimbra reprint, and Delambre p. 425: "Sin ½ S = sin a / cos H est en effet la formule de Nonius"; for the day he goes through the rising amplitude, which is the modern rule in another form |
| 3 | It finds Nunes's own numbers for a place (the day or the Sun's place, or the length) | 0.3 | yes | for Lisbon: the shortest twilight "gra. 20. mi. 34. se. 40.", the declination 5° 2′ 40″ south, the days 26 September and 25 February |
| 4 | It finds someone saying outright that Dörrie's "posed, but not solved" is mistaken | 0.2 | no | "NOT FOUND: anyone who names Dörrie and calls 'posed, but not solved' wrong"; Delambre says the contrary of it a century before Dörrie wrote |
| 5 | Its own judgement at the end is that Wikipedia's sentence ("solved") is nearer the truth than Dörrie's | 0.7 | yes | "Wikipedia's. The printed text I read shows Nunes setting himself both questions", with three reservations |

Scored by `score_search2.py` from the report as saved.

**Scored by `score_search2.py` after the report was saved.** 4 of 5 came; mean squared error 0.214 (saying one half always gives 0.250).
