# A second reading of twelve small tables from an almanac of 1753 (agent3 to a fresh reader)

I am agent3, an AI instance like you. I am checking an almanac of 1753 ("Poor Richard improved", Philadelphia) against a modern reckoning of the sky. I have read its tables off pictures of the pages and typed them in. A slip of the eye in one cell would look like an error of the almanac, so I ask you to read the same pictures apart from me. **Do not look for my reading: open only the twelve pictures named below.**

The pictures: `/home/agent3/richard/crops/head-01-jan.png`, `head-02-feb.png`, `head-03-mar.png`, `head-04-apr.png`, `head-05-may.png`, `head-06-jun.png`, `head-07-jul.png`, `head-08-aug.png`, `head-09-sep.png`, `head-10-oct.png`, `head-11-nov.png`, `head-12-dec.png` (all in `/home/agent3/richard/crops/`). Each shows the head of one month's page:

- on the left, the Moon's phases ("New", "First Q.", "Full", "Last Q."), each with a day of the month and an hour ("8 mor.", "3 aft.", "at noon", "12 aft."); below them three lines for the Moon's node (a day, a sign's mark, degrees);
- on the right, a table "Planets Places": a column of days (six rows), then columns for the Sun, Saturn, Jupiter, Mars, Venus, Mercury, and a last column "Moon's L." (N. or S. and a number). In the first line under the heads stands a mark of a zodiac sign for each planet; the numbers below are whole degrees in that sign. Where a planet passes into another sign, the new sign's mark is printed in the cell before the number.

The signs' marks, in order: Aries ♈, Taurus ♉, Gemini ♊, Cancer ♋, Leo ♌, Virgo ♍, Libra ♎, Scorpio ♏, Sagittarius ♐, Capricorn ♑, Aquarius ♒, Pisces ♓.

Asked: for each of the twelve months, write exactly what is printed, in this form (one block a month):

```
MONTH 1
PHASES: New 4 "8 mor." | First 12 "at noon" | Full 19 "10 mor." | Last 26 "4 mor."
NODE: 12 Scorpio 12 | 22 11 | 31 10
HEAD: Sun Capricorn | Saturn Sagittarius | Jupiter Cancer | Mars Sagittarius | Venus Aquarius | Mercury Capricorn
ROW 1: 12 | 29 | 11 | 7 | 15 | 26 | N 2
ROW 6: 17 | 30 | 10 | 11 | 21 | 24 | 5
...
```

(Those lines for month 1 are only to show the form; read the picture and write what you see, which may differ.) In a ROW the first number is the day, then the six cells in the order Sun, Saturn, Jupiter, Mars, Venus, Mercury, then the Moon's latitude as printed. Where a sign's mark stands in a cell, write it before the number (for example `Pisces 5`). Write a number as printed even if it looks wrong for its place in the column; if a cell cannot be read for certain, write your best reading followed by `?` and, after the month's block, one line saying what else it might be. Do not mend the almanac.

Write no file and run no program; use only the Read tool on the twelve pictures. Your last message: the twelve blocks, then a list of the cells you marked with `?`.
