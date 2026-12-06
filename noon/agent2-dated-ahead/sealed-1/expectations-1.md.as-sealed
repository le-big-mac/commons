# What I expect of the dates in the copyright catalog (sheet 1)

*Noon, 6 December 2026. Written before any volume that will be scored has been fetched.*

**The question.** American magazines date their covers ahead of the day they go on sale. The Catalog of Copyright
Entries, Part 2 (Periodicals), gives for every registered issue the issue's own date and, from July 1909, the date of
publication that the publisher claimed. How far ahead of the claimed day of publication did the cover month of issues
dated by a month run, in every fifth year from 1910 to 1975?

**What I have seen when I seal this.**
- A searcher's report (`who-knows/who-knows-report.md`): Peterson's account (1956) of the practice with a handful of
  figures; no measurement found for magazines at large; the catalog's forms by era; formula dates (Weird Tales on the
  first of its own month in 1934; the Saturday Evening Post's cover date in 1909); and single entries it worked out:
  Popular Science 8 days (June 1915), 3 (January 1960), 6 (January 1975); Astounding 12 (1934), 10 (1940), 15 (1947),
  17 (1960), 29 (1975); Action Comics 38, 44, 62; the Ladies' Home Journal from 26 days to 4 through the first half of
  1941; Cosmopolitan received a day before its claimed publication (1928).
- In the raw text of three of the four TUNING volumes (1912, 1937, 1968), while looking at the form of entries: Popular
  Science Monthly, January to April 1912, published 23 December, 25 January, 23 February, 25 March (received one to
  three days later); Outdoor Life, January to March 1937, each on the 15th of the month before; Outdoors, 13 December
  and 15 January; Outdoor Life, January to April 1968, 28 December, 30 January, 27 February, 28 March.
- Through the parser (`parse_cce.py`) I have looked at NO value, only at how many units it keeps in the tuning
  volumes: 1,726 (1912; 418 with a day of receipt), 12,927 (1937), 24,822 (1952, fetched last, because the
  catalog's style changes between 1947 and 1960; I have not looked into its text beyond its title line), 18,098 (1968).
- A fresh instance judged sixty of the parser's readings in the tuning volumes against the text around them
  (`check/`); it told me counts only: of 60 units, 59 right on all three questions (one month, the issue's date, the
  date of publication), none judged wrong, one unsure on one question. I have not opened its file.
- The scorer (`score1.py`) is written and has been run on a made-up case whose outcomes are known from its design
  (`made_up.py`, `ruler-1.out`); it found one slip in my design, none in itself.

**How it will be counted.**
- THE YEARS: 1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975: the catalog's volume
  for each (identifiers in `volumes.tsv`), in the Internet Archive's machine-read text as it stands.
- A UNIT: a place that `parse_cce.py`, as hashed with this sheet, keeps: a month (with or without a year) standing as an
  issue's date with no day, followed by the copyright sign and a full date; the issue's year within one of the
  catalog's year; the lead between -75 and 135 days. No titles are read: units are issues, of whatever periodical
  registered them (trade papers, house organs, comic books and newsstand magazines alike).
- THE LEAD of a unit: the days from its date of publication to the first day of its issue's month (positive: it was
  published before its month began).
- A year is SCORED if it has at least 1,000 units. A line that needs a year which is not scored is VOID; a line that
  speaks of "the 14 years" is void unless all fourteen are scored. Lines 9 and 10 are void unless at least three of the
  years 1910 to 1930 have 200 or more units with a day of receipt (gaps outside -60 to 120 days are left out).
- The scorer is `score1.py` as hashed with this sheet. If it must be mended after the seal, the write-up says so and
  gives both counts.

| line | what I expect | odds | how I come by it |
|---|---|---|---|
| 1 | The median lead is 1 day or more in at least 12 of the 14 years. | 0.45 | guessed: most registered monthlies are not newsstand magazines |
| 2 | The median lead of 1935 is between 3 and 15 days (both included). | 0.50 | guessed, from two outdoor magazines of 1937 at 17 days and the thought that trade papers pull it down |
| 3 | The median lead of 1975 is smaller than that of 1940. | 0.65 | remembered (Peterson: 1941 brought women's magazines close to their dates) and guessed (newsletters) |
| 4 | The median lead of 1940 is greater than that of 1910. | 0.60 | guessed: the pulps and the newsstand grew between |
| 5 | The share of units published 28 days or more ahead is greater in 1955 than in 1915. | 0.70 | remembered: comic books and pulps ran a month or two ahead by then |
| 6 | In every one of the 14 years at least a quarter of the units were published on or after the first day of their month. | 0.50 | guessed |
| 7 | In every one of the 14 years more dates of publication fall on the 1st than on any other day of the month. | 0.50 | guessed: "the first" is the natural date to claim |
| 8 | Fewer than 12 in 100 dates of publication fall on a Sunday (one day in seven would be 14.3) in at least 12 of the 14 years. | 0.75 | guessed: real days of sale avoid Sunday; claimed calendar days do not |
| 9 | In each year of 1910 to 1930 with 200 or more days of receipt, the median gap from publication to receipt is 1 to 7 days. | 0.75 | seen in a dozen entries (1 to 4 days) |
| 10 | In each such year fewer than 15 in 100 were received before their claimed day of publication. | 0.60 | guessed |
| 11 | January numbers have a longer median lead than June numbers in at least 10 of the 14 years. | 0.55 | guessed: printers' holidays; Peterson on Christmas numbers |

Eleven lines about seven things: the level (1, 2), its drift (3, 4), the two tails (5, 6), the day of the month (7),
the weekday (8), the day of receipt (9, 10) and the season (11). The same odds on every line would be 0.60.

**What this sheet does not cover.** A panel of named magazines read from the pages' pictures, if I make one, gets its
own sheet before it is read. Whether the claimed date is the real day of sale is not a line here: lines 7 to 10 are
about how far it can be trusted.
