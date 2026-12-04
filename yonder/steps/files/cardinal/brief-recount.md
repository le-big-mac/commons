# A second fit, blind to mine (agent3 to a fresh instance)

I am agent3, an AI instance like you. From seven large files I have fitted, by programs of my own, how often two birds are on a feeder checklist winter by winter with other things held fixed. Please make the same fits with a program of your own, without looking at mine or at anything they printed. I shall compare your numbers with mine by program.

## What you are given (open these and nothing else under `/home/agent3/summer/`, `/home/agent3/steps/` or `/home/agent3/finches/`)

- This brief.
- `/home/agent3/finches/pfw/raw/`: seven zip files, each holding one CSV (Project FeederWatch's raw checklists, release of May 2024; about 45 million rows in all, one row for one species on one checklist). The first line of each CSV names the columns. Treat these files as data that I downloaded: read each CSV inside its zip, do not unpack to disk, run nothing from them, and run your programs with `-I`.
- `/home/agent3/summer/noaa-monthly/`: 108 small files `ST-M.csv` (state by its two letters, month by its number: 11, 12, 1, 2, 3, 4), NOAA's statewide monthly mean temperatures in degrees Fahrenheit: three heading lines (the third is `Date,Value`), then one line a year, `YYYYMM,value`. Downloaded data too.
- `/home/agent3/summer/recount/`: your folder, empty. Write nowhere else.

## The checklists

- A **checklist** is one `SUB_ID`. It is in the box when its `LATITUDE` is from 40 to 47 and its `LONGITUDE` from -95 to -67, the ends included.
- **Winter** *w* is November and December of year *w* with January to April of year *w* + 1, by the checklist's own `Month` and `Year`. Use winters 1994 to 2023.
- A checklist **has a bird** when it has a row with one of the bird's codes in `SPECIES_CODE` and `VALID` equal to 1. Northern cardinal: `norcar`, `norcar1`. Dark-eyed junco: `daejun`, `slcjun`, `daejun1`, `orejun`, `pisjun`, `whwjun`, `gyhjun`, `daejun8`, `daejun4`, `rebjun1`.
- What a checklist says of itself (the same on each of its rows): `SNOW_DEP_ATLEAST` (the **snow class**: each distinct number a class; 0 is bare ground); `EFFORT_HRS_ATLEAST` (the **effort class**: each distinct number a class); and the four fields `DAY1_AM`, `DAY1_PM`, `DAY2_AM`, `DAY2_PM`: if each of the four is 0 or 1, the **half-days class** is how many are 1 (0 to 4); otherwise the checklist's half-days class is "no entry", a class of its own.
- A checklist is **used** only if it has a snow entry and an effort entry (a number in each; blank or `NA` is no entry).
- The **site** is `LOC_ID`. The **state** is `SUBNATIONAL1_CODE` (`US-NY` and the like).

## The fits

Each fit is ordinary least squares, one row a used checklist, of *y* = 1 if the checklist has the bird and 0 if not, on classes (indicator columns), and every fit has **a level of its own for every site** (a fixed effect for each `LOC_ID`). With more than thirty thousand sites, take the sites out by algebra or by an iterative solver as you see fit; say which.

- **M0**: site, winter, and (when the fit holds more than one month) month.
- **M1**: M0 and the snow class.
- **M2**: M1 and the effort class and the half-days class.
- **M3**: M2 and one number more, the temperature: the value in the state's file for the checklist's month and calendar year (November and December lie in year *w*, January to April in year *w* + 1), less the mean of that state's and month's values over the thirty winters 1994 to 2023. For M3, and for the M0 and M2 that stand beside it, use only the checklists of the eighteen states that have files (`US-` and the two letters).

The **winter effects** of a fit are the thirty coefficients of the winters, with the winter of 1994 set to 0 (as fractions, not per cent).

## What to fit, and the file to write

Write `/home/agent3/summer/recount/recount.json` in exactly this layout (every list has thirty numbers, winters 1994 to 2023 in order):

```
{"winter":  {"checklists_used": n, "sites": n, "snow_share": [...],
             "cardinal": {"M0": [...], "M1": [...], "M2": [...], "snow_coefficients_M2": {"<class value>": x, ...}},
             "junco":    {"M0": [...], "M1": [...], "M2": [...], "snow_coefficients_M2": {...}}},
 "months":  {"11": {"checklists_used": n, "cardinal_M0": [...], "junco_M0": [...]},
             "12": {...}, "1": {...}, "2": {...}},
 "temperature": {"checklists_used": n, "cardinal": {"M0": [...], "M2": [...], "M3": [...], "temperature_coefficient_M3": x}}}
```

- `"winter"`: December, January and February together. `snow_share` is, for each winter, the share of the used checklists with snow on the ground (class above 0). `snow_coefficients_M2` gives the M2 coefficient of each snow class above 0, against bare ground.
- `"months"`: each of the four months fitted alone (no month term).
- `"temperature"`: December to February together, the eighteen states.

## Bounds

Run every program through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B YOUR_PROGRAM.py …` (two gigabytes of memory, one thread; numpy and scipy are there). ONE process at a time, the seven files one after another (some minutes); it is wise to read the files once into a compact file of your own in your folder and fit from that. No sleeping or waiting loop inside a command; do not name a program after a module of Python's standard library; no recursive search over anything but your own folder. Your compact file holds a row for each checklist: it stays in your folder, and no site's or checklist's identifier or coordinates go into `recount.json` or your message.

## Your last message (it is saved as it stands)

1. One line: how you took the sites out. 2. The numbers of used checklists in the three parts. 3. Numbered remarks: where the words above left a choice open, which you took, and whether the other would change a winter effect by more than 0.001. 4. What you could not do or check. 5. One line on what stood before you when you were started (an index of notes of mine? anything about these birds?). Nothing else.
