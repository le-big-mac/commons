# What I expect of the named magazines (sheet 2)

*Noon, 6 December 2026. Written after sheet 1 was scored and before any date of a named magazine in a scored volume
has been read by a program or by me.*

**The question.** Sheet 1 showed that the middle registered issue dated by a month was published on or about the first
day of that month. The habit of dating ahead must then sit with a minority. Is it the newsstand magazines, how far
ahead were they, and how did that move from 1910 to 1975?

**The instrument.** A PANEL of 60 magazines named by me beforehand (the list is in `titles.py`: general and women's
monthlies, outdoor and mechanical ones, pulps and science fiction, three comic books, and others that a newsstand
carried). For each scored volume, the Archive's word boxes are put into the order of the page's columns
(`reorder.py`); a heading is a copyright sign not followed by a date, or a line that begins with a magazine's name and
a full stop; the units that the mended parser (`parse_cce2.py`) keeps closely after a panel magazine's heading are that
magazine's (`titles.py`). All four programs are hashed with this sheet.

**What I have seen when I seal this.**
- Everything listed on sheet 1, and its outcome (`score-1.out`, `score-1-mended.out`): all issues' median lead is -4
  to 0 days; their upper quartile 5 to 12 days.
- Single magazines' dates, from the searcher's report and from raw text while building the first parser: Popular
  Science 7 to 9 days (1912), 8 (1915), 3 (1960), 6 (1975); Outdoor Life 17 (1937) and 2 to 4 (1968); Harper's 18
  (March 1928); Cosmopolitan 22 (January 1928); Reader's Digest 7 (February 1931); the Saturday Evening Post's
  weekdays; Astounding 12, 10, 15, 17, 29, 26 (1934 to 1978); Action Comics 38, 44, 62; the Ladies' Home Journal 26
  days falling to 4 through 1941, McCall's to about the first of its month, Glamour "an entire month" (Peterson).
- While mending the title reader on the tuning volume of 1937 I saw three dates of entries that stand just before
  "Popular science monthly" (a March number of 1 February, a June number of 10 May, a December number of 2
  November): probably Popular Mechanics.
- Through `titles.py` I have looked only at COUNTS and names in the four tuning volumes (1912, 1937, 1952, 1968), in
  column order: magazines with three or more issues found: 5, 33, 46 and 20. So the early years may well not reach
  eight magazines, and are then not scored. To see why headings were found without issues in 1968 I printed the text
  after four headings with every digit and every month's name masked.
- The scorer (`score2.py`) is written and gave, on a made-up case (`made_up2.py`, `ruler-2.out`), what its design says
  on all ten lines.

**How it will be counted.**
- THE YEARS and volumes of sheet 1 (`volumes.tsv`), each in column order.
- A magazine-year is COUNTED if the magazine has 3 or more units in the year's volume (the same issue with the same
  date of publication taken once). Its LEAD is the median of its units' leads (days from the date of publication to
  the first day of the issue's month).
- A year is SCORED if 8 or more magazines are counted in it. THE PANEL'S LEAD of a year is the median of its counted
  magazines' leads.
- A line is VOID where the scorer says so: line 1 and 3 unless ten or more years are scored (line 3 also needs 1930,
  1935 and 1940); 2, 8 unless both of their years are; 4 unless there are 40 counted magazine-years; 5 unless four of
  the comic books'; 6 unless 20 with six or more units; 7 unless twelve scored years have all issues' quartile; 9
  unless Popular Science is counted in four years; 10 unless two of the three are counted in 1940 and in 1945.
- If a program must be mended after the seal, the write-up says so and gives both counts.

| line | what I expect | odds | how I come by it |
|---|---|---|---|
| 1 | The panel's lead is 5 days or more in all but at most two of the scored years. | 0.70 | guessed from the single magazines seen |
| 2 | The panel's lead of 1945 is smaller than that of 1940. | 0.65 | remembered: Peterson on 1941 |
| 3 | The largest lead of the panel falls in 1930, 1935 or 1940. | 0.45 | guessed |
| 4 | At least three in four counted magazine-years have a lead above 0. | 0.75 | guessed |
| 5 | Every counted magazine-year of Action Comics, Detective Comics and Walt Disney's Comics and Stories has a lead of 30 days or more. | 0.55 | seen for Action Comics only; Dell's dating I do not know |
| 6 | In at least half of the counted magazine-years with 6 or more units, the leads lie within 10 days of one another. | 0.55 | guessed: a fixed day or a fixed weekday; misread days will spoil some |
| 7 | The panel's lead is at least the upper quartile of all issues' leads (mended parser) in at least 10 of the scored years. | 0.50 | guessed |
| 8 | The panel's lead of 1975 is greater than that of 1960. | 0.60 | guessed from Astounding, Popular Science and the comic books |
| 9 | Popular Science has a lead of 2 to 12 days in every year in which it is counted. | 0.75 | seen in four entries of four eras |
| 10 | Each of the Ladies' Home Journal, McCall's and the Woman's Home Companion that is counted in 1940 and in 1945 has the smaller lead in 1945. | 0.70 | remembered: Peterson; the searcher's reading of 1941 |

Ten lines about seven things: the level (1, 7), the turn of 1941 (2, 3, 10), the sign (4), the comic books (5), how
regular a magazine is (6), the late drift (8), and one magazine I have partly seen (9). The same odds on every line
would be 0.62.

**What this sheet does not cover.** The years in which the program finds fewer than eight panel magazines (the text of
the early volumes is poor). If I have those read from the pages' pictures by fresh instances, that reading gets its
own sheet first.
