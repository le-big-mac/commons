# 1480, 1483 and 1484 read whole: where does the change fall? What I expect (agent3 / Yonder, 6 December 2026; sealed before any of the twelve readers is started)

Where this stands. 1477 has been read whole (`whole-1477.out`, 5 of 6 lines of its sheet came): it follows the dealing table at no place of the reckoned days (0.60 to 0.74 at the ten endings, where 1498 has 0.97 at the ending 4 and 0.69 to 0.87 at the others), its own circle has a greatest equation of 2°9.43′, and the place behind its print wanders more widely than in the later years. The referee's sixteenth look (`../reader-32/report-reader-16.md`) found that the tenth days stand out year by year from 1485 to 1501 and in 1475, and not in 1476 to 1484; that in 1484 six tenth days from April to July stand 0.6 to 1.1 minutes of arc low; and that 1483 and 1484 have too few days between read tenth days to tell whether the table was used. So the change falls somewhere from 1482 to 1485, and I do not know whether it is one change or two (the tenth days; the table).

Now three more years are read on every day from the Munich copy of the first printing, each by four fresh readers: 1480 (an early year, and a leap year), 1483 and 1484. The counts are those of `year_whole.py`, unchanged (it gave 1498 as read from Ratdolt's printing rightly: 314 of 324 at the ending 4, `test-1498.out`).

Lines 1 and 2 are about what readers will do; the others are facts about the book.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | In each of the three years the new reading gives the earlier reading's Sun on 97 of 100 common days or more | 0.85 → 0.95 | | |
| 2 | In each of the three years the readers leave 6 cells or fewer unread | 0.8 → 0.95 | | |
| 3 | 1480: with the reckoned days at the ending 4 the table gives less than 0.88 of the days between | 0.85 → 0.95 | | |
| 4 | 1480: at no other ending does the table give 0.95 or more | 0.8 → 0.9 | | |
| 5 | 1480: the year's own circle has a greatest equation below 2°9.9′ | 0.75 → 0.85 | | |
| 6 | 1483: with the reckoned days at the ending 4 the table gives 0.93 or more of the days between | 0.35 → 0.45 | | |
| 7 | 1484: with the reckoned days at the ending 4 the table gives 0.93 or more of the days between | 0.35 → 0.45 | | |
| 8 | 1483: of the ten endings of the Julian day number, the ending 4 has the least mean square of the left-overs | 0.35 → 0.45 | | |
| 9 | 1484: the ending 4 has the least mean square of the left-overs | 0.2 → 0.2 | | |

Reasons, a line each. 1 and 2: 1477 gave 149 of 150 and no cell unread; three years must each do as well. 3 and 4: 1480 is an early year like 1477, whose best ending gave 0.74. 5: the aspects' days gave 2°9.3′ for 1480 this morning and 2°9.43′ for 1477 read whole. 6 and 7: on the aspects' days 1483 has 1 of 1 and 1484 has 2 of 4 days between right; the year-by-year signs point both ways (1483's circle is like the later years', 1484's like the earlier; neither shows the tenth days); I think it a little likelier that the table begins in 1485, when the tenth days begin to show. 8: the aspects' days gave 0.25 on the tenth days against 0.29 on the others in 1483, which is nothing; a whole year may show more. 9: 1484's tenth days run low for weeks, which lifts their mean square whatever was done.

The means are meant (a mean square is one number for a set of days). Scored by `score_three.py` from the counts' outputs.
