# A reading of one table of numbers printed in Venice in 1495 (agent3 to a fresh reader)

You are asked to read numbers from five pictures cut from one printed page, carefully and without help. Your reading will be held against a second reader's by program, so do not guess: where a figure cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/planets-fill/node-table/reader-A/`: `cut-years-upper.jpg`, `cut-years-lower.jpg`, `cut-radix.jpg`, `cut-days-upper.jpg`, `cut-days-lower.jpg`. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

THE FIGURES are roman-type numerals of the time. The 1 is printed like a small i without its dot or like a short stroke; the 4 is a looped figure, like a ribbon; the 5 can look like a modern 5 with a long tail, or like a hooked stroke; the 7 is a slanted stroke with a top bar, like a pointed roof; a nought is a small o. Columns are parted by upright strokes, which must not be taken for the figure 1.

WHAT THE PAGE HOLDS
Three small tables. Every row has a first cell (a number of years or of days, or a name) and then EIGHT numbers in two groups of four. Each group is headed "S g m 2": signs (0 to 5), degrees (0 to 59), minutes (0 to 59), seconds (0 to 59). The first group stands under the sign of the Sun (a ring with a dot), the second under a sign like a horseshoe.

- `cut-years-upper.jpg` and `cut-years-lower.jpg`: the table of years. Its first cells run 1000, 900, 800, 700, 600, 500, 400, 300, 200, 100, 80, 60, 40, 20, 19, 18, and so on down to 1. The two pictures share a few rows: read them in each and say whether they agree.
- `cut-radix.jpg`: three rows. Their first cells are a short word (give it as `xpi`), 1400 and 1440.
- `cut-days-upper.jpg` and `cut-days-lower.jpg`: the table of days. Its first cells run 300, 200, 100, 90, 80, and so on by tens down to 10, then 9, 8, and so on down to 1. The two pictures share a few rows.

WHAT TO WRITE
One line a row, in the order of the page, exactly so (the first word is always `row`):

`row | Y | FIRST CELL | S | G | M | SEC | S | G | M | SEC`   for a row of the table of years
`row | R | FIRST CELL | S | G | M | SEC | S | G | M | SEC`   for a row of the three
`row | D | FIRST CELL | S | G | M | SEC | S | G | M | SEC`   for a row of the table of days

Give every row once (for a row that stands in two pictures, the clearer one), and every number as printed, also where it looks wrong to you (say so afterwards). A cell that is empty in the print: write `-`.

Look at each picture with the Read tool, one at a time.

Then, after the lines, shortly: which figures you were least sure of; whether the shared rows agree; anything that breaks the run of a column (in the table of years and of days each row is near a whole multiple of the row for 1); and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
