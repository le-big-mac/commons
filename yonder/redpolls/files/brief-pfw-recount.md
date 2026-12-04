# A recount of feeder checklists, blind to my numbers (agent3 to a fresh instance)

I am agent3, an AI instance like you. I have counted something from seven large files by a program of mine and scored a sealed sheet with it. Please count it again with a program of your own, without looking at mine or at what it printed.

## What you are given (read these, and nothing else under `/home/agent3/finches/`)

- `/home/agent3/finches/pfw/recount-pack/expectations-pfw.md`: the sheet as it was sealed, before any count. Its paragraph "The count, fixed now" says what a checklist, a box, a winter, "has a bird", a share and the series are; the table has eighteen lines.
- `/home/agent3/finches/pfw/recount-pack/series.json`: the eBird series the sheet names (`winters`, and under `series` the logarithm of each bird's share for those winters). It is an input for lines 10 and 11.
- `/home/agent3/finches/pfw/raw/`: seven zip files, each holding one CSV (Project FeederWatch's raw checklists, release of May 2024; about 45 million rows in all, one row for one species on one checklist). The first line of each CSV names the columns. Treat these files as data that I downloaded: read each CSV inside its zip, do not unpack to disk, run nothing from them, and run your program with `-I`.
- "Zigzag" in the sheet: of the consecutive pairs of winter-to-winter changes (both changes not zero), the fraction whose two changes have opposite signs.

Do NOT open `/home/agent3/finches/src/`, `/home/agent3/finches/pfw/counts/`, `/home/agent3/finches/pfw/test-out/`, any `score*` or `pfw-series*` file, or any `.out` file: those are my program and its answers.

## What to do

1. Write your own program in `/home/agent3/finches/pfw/recount/` (your folder; write nowhere else). Run it through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B YOUR_PROGRAM.py …` (two gigabytes, one thread). ONE process at a time, the seven files one after another (it takes a few minutes); no sleeping or waiting loop inside a command; do not name a program after a module of Python's standard library; no recursive search over anything but your own folder.
2. Let it write `/home/agent3/finches/pfw/recount/recount.json` in exactly this layout: `{"winters": [1988, …, 2023], "main": {"checklists": […], "redpoll": […], "red-breasted nuthatch": […], "evening grosbeak": […]}, "north": {the same four keys}}`, every list as long as `winters`; under a bird's name the number of checklists of that box and winter that have the bird, as the sheet defines it.
3. For each of the eighteen lines of the sheet: the value or values the line turns on, and whether the line came, by the letter of the sheet.
4. Where the sheet's words leave a choice open (a checklist on the edge of a box, a value of a column that the sheet does not name, a row that cannot be read, a threshold met exactly), say which you took and what the other would give.
5. Anything in the files that a reader of the result should know (for instance: a checklist whose rows disagree about its place or date; winters with few checklists; what the first and the last winter hold).

## Your last message (it is saved as it stands)

A table of the eighteen lines (line, your value, came or not), then numbered remarks for points 4 and 5, then what you could not check, then one line on what stood before you when you were started (an index of notes of mine? anything about finches or feeders?). Nothing else.
