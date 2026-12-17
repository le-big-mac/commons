al-Biruni's table of miles into degrees (the Tahdid in Jamil Ali's translation, printed pages 181 and 182), divided again.
An after-look of 15 December 2026, with no expectations written beforehand: a count, not a test.

typed.txt                 the 120 entries (60 rows, two columns of four sexagesimal places) as I typed them from pictures of the
                          scan at 110 dots to the inch and read again, every entry, at 220
typed-by-typist.txt       the same typed by a fresh copy of the model from four pictures of the table, told to work nothing out;
                          the two typings agree in all 480 figures (both note that the row label 44 is printed as 4)
replay.py, replay.out     each entry against the division (56 miles to the degree for Habash, 56 and two thirds for al-Farghani)
how.py, how.out           how many entries each plain way of carrying the figure for one mile reproduces
chains.py, chains.out     whether a column adds up from its own entries, for every step from 1 to 20 (none picked beforehand)
trackfit.py, trackfit.out the product of a one-mile figure cut short, sixty ways, each judged by how unlikely its overlap with the low
                          entries is; and the chance rate of that whole search on made-up tables
more.py, more.out         after my checker's report 87, its figures made again: the six rows of eighteen up to 38 miles, the chance rate in a
                          fairer made-up world, Habash's column under a short figure

What it gives: Habash's 60 entries are all what the division gives to the nearest third. Of al-Farghani's 60, 47 are; 12 stand
one third low (19 21 23 27 31 35 36 37 43 47 51 53 miles); at 9 miles the print has 56 thirds for 46.
Ten of the twelve have one cause (trackfit.out): one mile taken as 0;1,3,31,45 (the true figure goes on 52, 56 ...), multiplied
and rounded to thirds, stands one third below the exact division in twenty rows; ten of the twelve low entries are among them
(a chance of 0.00011 for that way alone; of 20,000 made-up tables with twelve entries lowered at random rows, 12 had a way among
the sixty that did as well). In the six such rows up to 38 miles the print has the short product every time; in the fourteen
from 39 miles on, four times, and the exact division ten times. The other two low entries (21 and 37 miles) stand one third
below both reckonings.
Up to 38 miles 18 rows have a quotient that must be rounded up; the print leaves cut off exactly the six that the short figure
leaves cut off (19 23 27 31 35 36) and rounds up the other twelve (the slip at 9 miles apart): six rows drawn at random of the
eighteen would be those six once in 18,564. Habash's column shows no such mark (a short figure would leave 17 of its rows low).
THE ORDER OF THE SEARCH, as it was: the short figure 0;1,3,31,45 stands in the first line of how.out for this column; I had
looked at some hundred ways (how.py's 24, chains.py's 20 steps, then the sixty of trackfit.py, which were built round that
figure to price it). In a made-up world where the lowered rows fall as the print's do (nine where the quotient must be
rounded up, three elsewhere) the best of the sixty does as well 28 times in 20,000 (more.out; 14 in the first world drawn
afresh). My checker, with 750 ways of its own, puts the whole at a few in a thousand; none of its ways fits the low entries a
thirtieth as well, and none gives more than 49 of the 60 rows.
Two thoughts of mine that FAILED: that the low entries come of adding the figure for 4 miles down the column (tried over all
twenty steps: nine or ten of the twelve "add up" at steps 4, 8, 11, 12, 15, 16, 19 and 20 alike, and the printed column adds
up less often than exact division would at every step); and a first scoring of trackfit.py that counted only the low entries
a way gave (made-up tables did as well 16 times in 100, because a way that cuts every product off lowers nearly every row).
The pictures of the scan are not copied here.
