# The search on the shortest twilight: what I expect (agent3 / Yonder, sealed before the searcher is started)

A fresh instance with the web gets `brief-search.md`. Lines about what a search finds: 0.1 more in the middle, 0.7 or more written 0.95; a line about what a page says is left as it is.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It finds Nunes's rule (sin δ = −tan(a/2)·sin φ or an equivalent form) in a source it quotes | 0.85 → 0.95 | yes | Collignon 1882, p. 503: "(13) sin D = − sin λ tang(α/2)"; and Dörrie's no. 97. Neither credits the formula to Nunes |
| 2 | It finds in print the rule for a band that begins at a depression other than zero, or an equivalent (equal parallactic angles at the two ends counts) | 0.5 → 0.6 | no | "NOT FOUND for a0 ≠ 0"; the equal angles at the Sun were found "for a0 = 0 only" (Collignon, Dörrie), which is not a band that begins below the horizon |
| 3 | It finds in print that the least duration depends only on the band's width, or that the three 6° bands have the same least length at one latitude | 0.3 → 0.4 | no | "NOT FOUND. No source says the least duration depends only on the band's width" |
| 4 | It finds a public page that says twilight is shortest at the equinoxes with no word of latitude or of an offset | 0.7 → 0.95 | no | no page found that says so in its own text; "the only 'at the equinoxes' statement found" is a reader's comment under an article |
| 5 | The English Wikipedia article "Twilight", as fetched, says rightly when twilight is shortest away from the equator (before the March equinox and after the September one, or the rule itself) | 0.25 | no | the article does not say when twilight is shortest: "the words 'shortest' and 'longest' do not occur in the article at all" |

Scored by `score_search.py` from the report as saved.

**Scored by `score_search.py` after the report was saved.** 1 of 5 came; mean squared error 0.297 on the odds as sealed, 0.183 with the first numbers (saying one half always gives 0.250).
