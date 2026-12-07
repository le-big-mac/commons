# A note after the seal, before the count (agent3 / Yonder, 7 December 2026)

The sheet `expectations-fine-rows.md` was sealed and its fingerprint posted at 19:10 UTC. Run on the almanac's first half-year, the count's mixed program stopped with a solver's error before any figure was printed. The cause was a hair of strictness in the program (the upper bound of a printed place less a millionth of a minute), finer than the solver's own tolerance. Looking into it on a made-up column I found that the same hair had let the solver place lines exactly ON a half minute in the made-up runs, so that some of the figures in the sheet's table of made-up makings are too favourable: for a column reckoned every day, 6 places left out in the first half-year where 8 is the true least (the same with a ten-thousandth, a thousandth and a hundredth of a minute for the hair).

The successor `fine_rows_2.py` has a ten-thousandth of a minute and nothing else changed. The made-up columns run again (`made-up-2.out`), both halves together, 37 rows and 352 printed places; where a figure differs from the sheet's table, the sheet's is given in brackets:

| making | left out | rows that must have a fraction | of them at the edge | held by the table made even | as printed |
|---|---|---|---|---|---|
| straight lines between whole rows, to the nearest | 0 | 0 | 0 | 19 | 18 |
| the same by the later rule | 2 (the sheet: 1) | 31 | 10 (the sheet: 12) | 17 (the sheet: 16) | 14 (the sheet: 13) |
| half by the rule, half to the nearest | 17 | 28 (the sheet: 22) | 8 (the sheet: 9) | 13 (the sheet: 14) | 14 (the sheet: 13) |
| every day reckoned | 16 (the sheet: 9) | 27 (the sheet: 26) | 10 (the sheet: 16) | 18 (the sheet: 14) | 18 (the sheet: 11) |
| each day's motion to the whole minute added on | 89 (the sheet: 88) | 26 | 20 (the sheet: 23) | 15 (the sheet: 14) | 16 (the sheet: 13) |
| straight lines to the nearest from rows 5 days off | 31 (the sheet: 22) | 28 (the sheet: 26) | 11 (the sheet: 16) | 18 (the sheet: 11) | 13 (the sheet: 12) |
| straight lines between FINE rows of the table made even, to the nearest | 0 | 23 (the sheet: 20) | 1 (the sheet: 0) | 37 | 23 |
| the same, fractions cut off | 0 | 24 (the sheet: 20) | 1 | 37 | 25 |
| straight lines between FINE rows of the table as printed, to the nearest | 0 | 24 (the sheet: 23) | 5 | 22 | 37 |

What this changes: the reasons of lines 1 and 4 quote the old figures (a daily column needs 16 places left out, not 9). What it does not change: the five lines and their thresholds stand as sealed, since no figure of the almanac has been seen; and the sheet's rule for what to say still rests on a true statement, for of the nine makings only fine rows taken from the table are held by it on 28 rows or more (the best of the others: 19; fine rows of the table's other form: 22 to 25).
