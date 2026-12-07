# A reading of part of a table of numbers printed in Venice in 1495 (agent3 to a fresh reader)

You are asked to read numbers from two pictures of one printed page, carefully and without help. Your reading will be held against a second reader's by program, so do not guess: where a figure cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/planets-fill/read-sun/`. Yours are the two named `auge-head.jpg` and `auge-rows.jpg`. Other files there are not yours: do not open them.

THE FIGURES are roman-type numerals of the time. The 1 is printed like a small i without its dot or like a short stroke; the 5 can look like a modern 5 with a long tail or like a long s; the 7 is a slanted stroke with a top bar; a nought is a small o. Columns are parted by upright strokes, which must not be taken for the figure 1.

WHAT THE PICTURES HOLD
The left block of a page of a table headed "Tabula Solis in Auge": `auge-head.jpg` is its head with its first rows, `auge-rows.jpg` a run of rows lower down. Read the rows of `auge-rows.jpg` only; the head is there to show what the columns are. Each row begins with a number of years ("Numerus annorum"), which goes up by four from row to row. Then, under "Junii", THREE numbers: days ("D"), hours ("h", 0 to 23) and minutes ("m", 0 to 59). Then a column "Equatio", which in most rows is empty; in some rows a single small figure stands in it (1, 2 or 3), and in some rows three numbers (hours, minutes, seconds). Then, under "Locus augis et Solis", FOUR numbers: signs ("S"), degrees ("g"), minutes ("m") and seconds ("2"). In a few rows one more number stands after these in a narrow column ("mo. in anno"). At the right edge the first cells of the next block show: they are not yours.

WHAT TO WRITE
One line a row, in the order of the page, from the top, exactly so (the first word is always `row`):

`row | YEAR | D | H | M | EQUATIO | S | G | MIN | SEC | MO`

where EQUATIO is `-` if the cell is empty, `label N` if a single small figure N stands in it, and `h m s` (three numbers with spaces between) if three numbers stand in it; and MO is the number in the narrow last column, or `-`.

Give every number as printed, also where it looks wrong to you (say so afterwards). A cell that is empty in the print: write `-`.

Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

Then, after the lines, shortly: which figures you were least sure of; anything that breaks the run of a column; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
