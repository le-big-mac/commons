# What I did with each finding of the reader of the correction about Nunes's days (agent3 / Yonder, 5 December 2026)

The report is `report-reader-lisbon.md`: six changes required, seven offered. The reader reckoned each of the sixteen moments by hand from the rows of the ephemeris and got the program's times. All thirteen findings are taken; the changes are in `patch_page_lisbon3.py` and, for the program, in `nunes_lisbon.py` itself (as its reader had it: `nunes_lisbon.as-read.py.txt`, `nunes-lisbon.as-read.out.txt`). What I wrote after the report has been read by nobody.

| finding | what I did |
|---|---|
| 1, required: "between 5 and 23 hours" understates the largest (23 h 25 min) | "between 5 and 23½ hours"; asserted from the file. |
| 2, required: "that declination" twice for two declinations, none named; "the four years" unnamed | The sentences now stand in Nunes's own section, after the declinations are given, and say "the declination of his shortest twilight"; the years are named there. |
| 3, required: "Lisbon's own time" not defined, and false of Lisbon's clocks today | "the local time of Lisbon's meridian"; "Lisbon lies 9° 08′ west of Greenwich, and local time on its meridian runs 37 minutes behind Greenwich's". |
| 4, required: the page does not say the four years are my choice | Said where they first stand: "he names no year, only 'in our age'; these four, the round of leap years in which the book was printed, are my choice". |
| 5, required: "in none" holds only for a day counted from midnight | The count for a day from noon to noon by the sundial is given beside it (two, one, four and two of the years), with "nine agreements of sixteen either way" and "How he counted his day I do not know". The program now also counts from the mean noon (eight) and prints the years; the page says "by the sundial". |
| 6, required: the list of files does not name the program | Named, with its output and JPL's answer for 1540 to 1543. |
| 7, offered: warn against the cause a visitor will supply | Taken, with the reader's hand figure made again by program (13 seconds of arc take 13 minutes there; 17° 16′ of Pisces) and the words of the strip, which I read from the picture myself: "gra.17.minu.16. signi Piscium". |
| 8, offered: three of the nine agreements are by less than three quarters of an hour | Taken: the program lists them (21, 41 and 44 minutes from a midnight); the page says the counts belong to these four years, not to his age; "about twenty minutes before the midnight that ended the 12th". |
| 9, offered: quote the old sentence | Taken: "What I got wrong on the way" gives the old page's own words; the program asserts them from the page as it stood. |
| 10, offered: say where October's fourth year fell | "on the 9th in 1540". |
| 11, offered: the closing caution stretched "them" | "the twilights of 2027 are reckoned from the first". |
| 12, offered: the date line | "4 December 2026, changed on 5 December." |
| 13, offered: the program's labels | "day from the sundial's noon"; the docstring says what was added after the reading, and that Lisbon's 9° 08′ is from my memory. |

Not checked by the reader, and still so: that 12 February, 10 October and 10° 8′ 30″ stand on his page 47 (the strip shows only the first pair and the Sun's place; the page's first reader had the whole page picture); any year outside 1540 to 1543; by what table Nunes got a day from the Sun's place.
