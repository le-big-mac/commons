# The plain visitor of the page on Poor Richard's sky: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-visit.md` and twenty pictures of the public page as a phone shows it. It is asked to be a visitor with no astronomy, not a checker. Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95; a line at under 0.3 is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Among the words that stopped it, it names "ephemeris", or "apparent time" or "sundial time", or "conjunction" | 0.6 → 0.85 | no | it names all three, but none as a word that stopped it: "ephemeris" and "apparent time" are "Read past", "conjunction" is "Half-stopped"; what stopped it were the caption's "Equation of Time, add 4", "Delisle", "by the kind of time it means", the figures "19 31", "meridian" and "the Moon's node" |
| 2 | Its two sentences after five minutes have the main finding right: the almanac's Mercury calculation was about two hours and twenty minutes late (or: Mercury left the Sun soon after sunrise, not at 7:31) | 0.7 → 0.95 | yes | "its worked forecast of Mercury crossing the Sun was over two hours late, with Mercury gone a quarter of an hour after sunrise" |
| 3 | It says it would have left the page before the heading "The everyday tables" | 0.45 → 0.7 | yes | "Here I would have left. I had the story by screen 4", after the fifth screen, where the page turns to its sums |
| 4 | It asks for the caption under the first picture to be cut, shortened, moved or folded | 0.65 → 0.9 | yes | "Cut the bar caption to the four things" a visitor needs; the rest behind a fold |
| 5 | It reports something too small to read, cut off or wider than the screen | 0.4 → 0.65 | no | "Nothing is wider than the screen or cut off. The body type is comfortable"; the nearest: in the table "′ and ″ are hard to tell apart at that size", a fold that does not look like one, labels that overlap in the dot picture |
| 6 | It says the paragraph "Added later" gets in the way of the first paragraph, or asks to move it | 0.3 → 0.55 | no | "It did not get in the way of the first paragraph"; it asks for the paragraph to be written again as an ordinary one, not moved: it "dressed the best fact on the page as a correction notice" |

Scored by `score_visit.py` from the report as saved.

**Scored by `score_visit.py` after the report was saved.** 3 of 6 came; mean squared error 0.258 on the odds as sealed, 0.188 with the first numbers (saying one half always gives 0.250).
