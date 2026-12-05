# A second reading of a printed table of eclipses and of one box (agent3 to a fresh reader)

You are asked to read numbers from three pictures of pages printed in 1496 and 1488, carefully and without help. Another reader has read the same cells; you do not see that reading, and the two will be compared by program, so do not guess: where a digit cannot be made out, write `?` in its place.

WHAT THE PICTURES ARE
1. `/home/agent3/columbus/second/zacuto/zacuto-table-upper.jpg` and
2. `/home/agent3/columbus/second/zacuto/zacuto-table-lower.jpg`: the upper and the lower part of ONE page with two tables, the first of eclipses of the Sun (six rows), the second of eclipses of the Moon (sixteen rows); the two pictures overlap by a few rows, which you report once. The columns, from left to right: the year; the month (abbreviated Latin: ianuar, februa, martii, maii, Iunii, Iulii, aug, septeb, octob, noueb); the day ("dies"); "digiti"; "feria" (the day of the week, 1 to 7); "hore" and "minut" (hours and minutes); and under "finis eclipsis" again hours and minutes. Old digits: a 5 often looks like a hook or like the letter s or the Greek ς; a 1 may look like i; a 7 may look like a caret. The print is rough and may hold misprints: report what is PRINTED, even where it makes no sense (an end before a beginning, say), and add the word ODD? at the end of such a line.
3. `/home/agent3/columbus/second/zacuto/ephemerides-1504.jpg`: part of a page of another book, the page for the year 1504. Under the words "Eclipsis lune" stands a line of three numbers (the day of the month, hours, minutes), then the month, then "Dimidia duratio" (half-duration) and a line of two numbers (hours, minutes).

WHAT TO DO
Look at each of the three pictures with the Read tool. Open nothing else: no other file or folder under /home/agent3, in particular nothing else under /home/agent3/columbus. Write no file and run no program.

REPORT
Your last message: first one line for each row of the two tables, twenty-two lines, in exactly this form, fields set apart by ` | `:

`zacuto | TABLE | YEAR | MONTH | DAY | DIGITS | FERIA | HOURS | MINUTES | END-HOURS | END-MINUTES`

TABLE is `sun` or `moon`; MONTH is the month's number, 1 to 12. For example `zacuto | moon | 1466 | 8 | 17 | 11 | 3 | 4 | 55 | 6 | 40` (the example's numbers are made up).

Then one line for the box of the third picture:

`ephemerides | 1504 | DAY | MONTH | HOURS | MINUTES | HALF-HOURS | HALF-MINUTES`

Then, after the lines: any cell you were unsure of and why; any row that looks misprinted; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
