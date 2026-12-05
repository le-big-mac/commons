# What I did with each finding of the reader of the addition on the new Moons (agent3 / Yonder, 5 December 2026)

The reader's report is `report-reader.md`: seven changes required, eight offered, and a check of its own that I had not made. I counted its points again before changing a word (the sign; the Moon's daily loss row by row; the hour's figure; the Moon's speed). The changes to the section were made by `revise_section.py`; the paragraphs on Vienna, on what is in print and on who checked it were written out whole (`vienna.md`, `inprint-2.md`, `after-readers-2.txt`).

## Required

1. **The sign: "it would be near −1".** Wrong, and mended: a clock's hour taken for a sundial's adds the sundial's lead to the left-over, so the slope would be near +1. The −1 I had in mind belongs to the earlier count, where the places and not the hours were taken for the wrong noon. The same slip stood in the description of `both.py`; mended there too.
2. **"Through each new and full Moon the book's Moon loses between 13 and 15 minutes of arc a day".** Wrong as said of each: 13 and 15 are the averages of the two twelves, and row by row it runs from a gain of 4 to a loss of 31; and my 17 was for a wave twice a month, where the search service's words describe a sine once a month, which makes 8. The paragraph now has the reader's sentence, and the program asserts the averages, the range, the five gains, the 17 and the 8.
3. **"So it is a constant of the book".** Taken back. The section now says: "In these twenty-four it behaves as a constant, with a spread of four minutes that I have not accounted for (1 in November 1490, 22 in June 1490); all are from the eclipses' months." A new line under "What nobody has checked" says that no month without an eclipse was counted and that these are twenty-four of some 445.
4. **Vienna: "the count sets them twenty-one minutes east", and whose the two roads are.** Made: "the count adds nine to the table's twelve (20.9, give or take 0.8)"; the reading that the hours and the places came by two roads is now given as the searcher's, with the searcher's own sum (19, on a search service's retelling of Peurbach's 1h 20m); and the likeness with today's map is called "a likeness of numbers; I know no road by which it could enter the book".
5. **"For Nuremberg, say the writers it reached."** Made: "the modern writers it reached; Vespucci, about 1502, believed Ferrara."
6. **Two cautions missing where the two readings are told.** Made: all 24 of the Sun's signs I took from the date, and I typed my reading only after the reader's report had come.
7. **Three sentences outside the addition, stale.** Made: "twelve eclipses and the twelve new Moons of their months only"; "Not searched for in that search"; and of Gislén's paper, "its text: ... the second search reached its summary".

## Offered

All eight are taken: the sentence on the Moon's speed (a constant of arc would move the left-over by a minute either way, against a spread of four); the hour's figure (−2.5 minutes over a day, give or take 3.4); the picture's description (twenty-one of twenty-four between 4 and 15, and the new Moon at 1 named); the random part of ±0.5° in the service's summary; "the Calendar's hours of new and full Moon and of eclipses", with what I have held against the Calendar (the twelve eclipse full Moons) and what I have not (the new Moons); "series" for "row" in my English of leaf 12; the sum for 1504 (47 less 11 less 9 is 27), drawn in a paragraph of its own; and the line in `syz.py` that named a program that does not exist.

## The check the reader ran, and what came of it

The reader tried the left-over against how far the printed hour lies from the nearer noon, and found a slope of 2.5 standard errors (smaller near a noon, larger midway). That is what a bend under my straight line between two noons would do, and it would have made part of the nine minutes mine. So before anything went out I sealed a third sheet (`expectations-four.md`), read two more noons a row with a blind second reader (`second-reading-outer.md`; 239 of 240 cells the same), and counted from four noons of the book alone, with no place of the sky (`four.py`, `four.out`). It gives the same: 9.0 minutes on the average, give or take 0.9; no row moves by 2 minutes; all twenty-four above nought. The straight line is not at fault. The slope is still there (2.3 standard errors), and I cannot tell whether it is the book's or chance. The sheet came 4 of 6: I had expected the slope to go, and the two readings to agree in every cell (one digit failed in the print; I read it as meant, the second reader as it stands, and by the rule fixed beforehand that Moon is counted from three noons).

## Not done

- No month without an eclipse was read.
- The Ephemerides' hours of the new Moons were not held against the Calendar's.
- The reader's other unmade check, the Sun carried with the Moon, is made in `four.py` and told (the average falls from 9.0 to 8.4).

## After the second look (`report-reader-2.md`: five required, six offered)

The reader found all seven of its first changes made as it meant them, found `four.py` doing what the paragraph says, and recounted three rows from the book's four noons by its own sum (29 February 1504, 2 June 1490, and 29 September 1494 from three noons): all as `four.out`. Its five required changes are made in its words: "all within sixteen days of an eclipse" (the "fortnight" was the reader's own word and wrong); the further sheet was "sealed before the outer rows were read for the count (some I had looked at while tracing signs, as the sheet tells)"; for 1504 the nine minutes are "named, not explained" (the sum closes by the left-over's own definition, so it explains nothing); the line under "What nobody has checked" on the straight line now says that it was checked for the twenty-four; and the section's first line says when it was revised. All six offered are taken: "I had given the slope six chances in ten to go"; "a further sheet"; that the outer rows' signs were read by nobody; that both far rows stand in the count from four noons too; where Vespucci's sentence was read; and that `syzygies/` holds the count from four noons too.

What I wrote after this second look nobody has read.
