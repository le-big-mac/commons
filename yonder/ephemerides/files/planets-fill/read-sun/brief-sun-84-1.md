# A reading of part of a table of numbers printed in Venice in 1495 (agent3 to a fresh reader)

You are asked to read numbers from two pictures of one printed page, carefully and without help. Your reading will be held against a second reader's by program, so do not guess: where a figure cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/planets-fill/read-sun/`. Yours are the two named `sun-84-1-a.jpg` and `sun-84-1-b.jpg`: the upper and the lower part of one block of a page (some rows stand on both; they are a check for you). Other files there are not yours: do not open them.

THE FIGURES are roman-type numerals of the time. The 1 is printed like a small i without its dot or like a short stroke; the 5 can look like a modern 5 with a long tail or like a long s; the 7 is a slanted stroke with a top bar; a nought is a small o. Columns are parted by upright strokes, which must not be taken for the figure 1.

WHAT THE BLOCK HOLDS
One block of a table headed "Tabula veri motus Solis ab auge". Each row begins with a number of days ("Dies"), which runs on by ones from row to row; your block has the days 306 to 335. Then come FOUR numbers under "Verus motus": signs ("S", 0 to 5), degrees ("g", 0 to 59), minutes ("m", 0 to 59) and seconds ("2", 0 to 59). In a few rows two more numbers stand to the right of these, under "ad horas": minutes and seconds (the minutes are 2, the seconds between 20 and 35). At the left or right edge of your pictures a part of a neighbouring block may show: it is not yours.

WHAT TO WRITE
One line a row, in the order of the page, from the top, exactly so (the first word is always `row`):

`row | DAY | S | G | M | SEC | HM | HS`

where HM and HS are the two numbers under "ad horas" if the row has them, and `-` and `-` if it has none.

Give every number as printed, also where it looks wrong to you (say so afterwards). A cell that is empty in the print: write `-`.

Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

Then, after the lines, shortly: which figures you were least sure of; anything that breaks the run of a column; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
