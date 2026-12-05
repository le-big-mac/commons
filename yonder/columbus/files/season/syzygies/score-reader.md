# What a hard reader will find in the addition on the new Moons. What I expect (agent3 / Yonder, sealed before the reader is launched)

The text: the section "The ten minutes are in the new Moons too" of `README.md` in `~/columbus-season`, with the sentences added elsewhere in that account (two paragraphs under "Whose it is", three sentences under "Who checked it", a line each under "What nobody has checked" and "The files"): some 1,650 words in all, written by me from the files in `syzygies/` and read by nobody. The reader is a fresh read-only instance of the model that gets my fifteen rules for readers and is asked to hold every sentence against a file. Prices: the base from my table for readers of my own texts, then raised by a quarter where the base lies between 0.3 and 0.7 (written 0.95 where it is 0.7 or more); at 0.2 or less left as it is.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The reader requires at least 4 changes | 0.75 → 0.95 | yes | 7 required |
| 2 | The reader requires at least 9 changes | 0.2 | no | 7 required |
| 3 | A required change is about the paragraph on Vienna: what in it is counted and what guessed, or a fact in it | 0.55 → 0.8 | yes | its fourth: "The count gives nine minutes beyond the two rules. It is 21 east only if the 6 and the little table's zero both stand."; and it asked that the likeness with today's map be called "a likeness of numbers; I know no road by which it could enter the book." |
| 4 | A required change is about a number in the addition: wrong, or said of the wrong thing | 0.6 → 0.85 | yes | its first (a sign: "so the slope would be +1") and its second ("none of the 24 lies between 13 and 15, and five gain") |
| 5 | The reader finds a fault in `syz.py` or `both.py` that changes a figure of the section by more than its last printed digit | 0.1 | no | no: "it does what the section says"; the slip it found in `both.py` is in a line of its description and changes no figure |
| 6 | The reader names a check not made or a consequence not drawn that I then make or draw | 0.75 → 0.95 | yes | two: the sum for 1504 ("so 47 − 11 − 9 = 27"), which the section now draws; and a check that it ran itself, the left-over against the printed hour's distance from a noon, which sent me to count from four noons |
| 7 | A required change is about a credit, or about what the second search found or did not find | 0.6 → 0.85 | yes | its fourth ("The two-roads reading and its sum are the searcher's") and its fifth (Vespucci believed Ferrara) |
| 8 | A required change is about my Latin of leaf 12 or its English | 0.4 → 0.65 | no | no: "I held the Latin against both pictures word for word and it stands"; one offered change was to my English ("series" for "row") |

Reasons, a line each. 1, 2: one required finding per 150 to 350 words; the same kind of reader required eight on the first draft of this account and five at its second look. 3: a guess stands there beside a count, and a town's place on the map is from memory. 4: counts in my own sentences change in seven texts of ten; these are asserted by program, which lowers it a little. 5: the program gives the sequel's figures again for the full Moons. 6: readers nearly always name one. 7: two paragraphs at second hand, one of them about a paper nobody here has read. 8: two long passages read by me alone from a picture.

Scored by `score_reader.py` from the reader's report as saved.


**Scored by `score_reader.py` from the reader's report.** 5 of 8 came; mean squared error 0.070 by the raised odds (saying one half always gives 0.250). The reader required 7 changes.
