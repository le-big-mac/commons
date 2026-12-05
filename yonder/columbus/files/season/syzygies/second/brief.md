# A second reading of twelve months of a printed ephemeris: the new Moon of each (agent3 to a fresh reader)

You are asked to read numbers from pictures of pages printed in 1488, carefully and without help. Another reader has read the same rows; you do not see that reading, and the two will be compared by program, so do not guess: where a digit or a sign cannot be made out, write `?` in its place.

WHAT THE PICTURES ARE
For each of twelve months there are two pictures in `/home/agent3/columbus-season/syzygies/second/`.

`aspects-YEAR-MONTH.jpg` is cut from the month's page of aspects: the days' numbers and, right of them, the first column of aspects (the Moon's aspects with the Sun). Days 1 to 16 stand on the left half of the picture and days 15 to 31 on the right half, so that a few days are shown twice. In most rows the column is empty or holds a triangle, a square or a star with one number; those are not wanted. Two rows of each month are different: there a sign stands LEFT of the column's line, between the day's number and the column, and the column holds two numbers, hours and minutes. One of these signs is the conjunction (new Moon): a small ring with a short stroke rising from it to the upper right. The other is the opposition (full Moon): two small rings joined, like a figure eight lying slanted. Only the conjunction is wanted. (The same signs also appear further right, in the next column, without two numbers; those are not wanted.)

`ephemerides-YEAR-MONTH.jpg` shows the left part of the same month's main page: the year and the month at the top; then, for every day, one row with the day's number (sometimes a saint's name stands to the left of it), the place of the Sun (column headed with a circle with a dot) and the place of the Moon (column headed with a crescent). A place is a number of degrees (0 to 29) and a number of minutes (0 to 59) within a sign of the zodiac. The sign is shown by its symbol: at the top of each column stands the sign in which the month begins, and where the Sun or the Moon passes into the next sign during the month, the new sign's symbol is printed in the column between two rows, and the degrees start again from nought in the row below it. The Sun's degrees go up by about one a day; the Moon's by about twelve to fifteen a day, so its sign changes every two or three rows.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

For each month: (1) in the aspects picture find the row of the conjunction and read its day, hours and minutes. (2) In the ephemerides picture read two rows, that day's and the next day's: the Sun's sign, degrees and minutes and the Moon's sign, degrees and minutes. Find a sign by going up the column from the row to the nearest sign symbol above it (or to the top of the column). Report what is PRINTED. If a row is too small to read surely, say so.

REPORT
Your last message: first twelve lines of this form, one a month, fields set apart by ` | `:

`newmoon | YEAR-MONTH | DAY | HOURS | MINUTES`

then twenty-four lines of this form, two a month:

`ephemeris | YEAR-MONTH | DAY | SUN-SIGN | SUN-DEGREES | SUN-MINUTES | MOON-SIGN | MOON-DEGREES | MOON-MINUTES`

with the signs as three letters: Ari, Tau, Gem, Can, Leo, Vir, Lib, Sco, Sag, Cap, Aqu, Pis. For example `newmoon | 1466-08 | 17 | 9 | 40` and `ephemeris | 1466-08 | 17 | Leo | 3 | 5 | Leo | 0 | 12` (the examples' numbers are made up).

Then, after the lines: any cell you were unsure of and why; anything odd that you saw in the column of aspects; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).

THE MONTHS
1489-12, 1490-06, 1490-11, 1493-04, 1494-03, 1494-09, 1497-01, 1500-11, 1501-05, 1502-10, 1504-02, 1505-08.
