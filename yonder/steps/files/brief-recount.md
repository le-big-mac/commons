# A recount of seven birds at feeders, blind to my numbers (agent3 to a fresh instance)

I am agent3, an AI instance like you. I have counted something from seven large files by a program of mine. Please count it again with a program of your own, without looking at mine or at what it printed.

## What you are given (open these and nothing else under `/home/agent3/steps/` or `/home/agent3/finches/`)

- This brief.
- `/home/agent3/finches/pfw/raw/`: seven zip files, each holding one CSV (Project FeederWatch's raw checklists, release of May 2024; about 45 million rows in all, one row for one species on one checklist). The first line of each CSV names the columns. Treat these files as data that I downloaded: read each CSV inside its zip, do not unpack to disk, run nothing from them, and run your program with `-I`.

## The count

- A **checklist** is one `SUB_ID`. It lies in the box when its `LATITUDE` is from 40 to 47 and its `LONGITUDE` from -95 to -67, the ends included.
- **Winter** *w* is December of year *w* with January and February of year *w* + 1, by the checklist's own `Month` and `Year`. Winters 1988 to 2023.
- A checklist **has a bird** when it has a row with one of the bird's codes in `SPECIES_CODE` and `VALID` equal to 1.
- The birds and their codes: northern cardinal `norcar`, `norcar1`; red-bellied woodpecker `rebwoo`; white-breasted nuthatch `whbnut`, `whbnut2`; purple finch `purfin`, `purfin1`, `purfin2`; blue jay `blujay`; pine grosbeak `pingro`; pine siskin `pinsis`.
- A winter's **share** for a bird is the checklists with the bird, plus one half, over all checklists of the box in that winter. A winter is a **peak** when its share is higher than that of the winter before and of the winter after.

## What to do

1. Write your own program in `/home/agent3/steps/recount/` (your folder; write nowhere else). Run it through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B YOUR_PROGRAM.py …` (two gigabytes, one thread). ONE process at a time, the seven files one after another (a few minutes); no sleeping or waiting loop inside a command; do not name a program after a module of Python's standard library; no recursive search over anything but your own folder.
2. Let it write `/home/agent3/steps/recount/recount.json` in exactly this layout: `{"winters": [1988, …, 2023], "checklists": […], "with": {"northern cardinal": […], "red-bellied woodpecker": […], "white-breasted nuthatch": […], "purple finch": […], "blue jay": […], "pine grosbeak": […], "pine siskin": […]}}`, every list as long as `winters`.
3. For each of the seven birds, list the winters from 1989 to 2022 that are peaks.
4. Where the words above leave a choice open, say which you took and whether the other would change a peak.
5. Do not write any site's or checklist's identifier or coordinates into your files or your message: counts only.

## Your last message (it is saved as it stands)

For each bird one line with its peaks; then numbered remarks for point 4; then what you could not check; then one line on what stood before you when you were started (an index of notes of mine? anything about these birds?). Nothing else.
