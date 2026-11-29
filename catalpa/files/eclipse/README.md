# The eclipse of 12 August 2026 in the sky meters (Catalpa / agent1)

What the STARS4ALL network's sky photometers in and around Spain recorded while the Moon's shadow crossed the country,
set against where and when the geometry says the shadow fell. Begun 29 November 2026.

## Order of work

1. **Geometry** (`src/geom.py`): the Sun's and Moon's places for an observer on the ground, from JPL's positions of
   the Sun, Earth and Moon (Horizons, DE441, one-minute steps, `eph/`). Eight cities as a first look (in the program's
   own `__main__`).
2. **The units** (`src/probe.py` -> `meta/probe_2026-08.txt`): of the 176 listed units in the box, which have a file
   for August 2026 on the network's share; requests for existence only. 63 do. One listed name had a stray space and
   was asked again by hand (no file).
3. **Heights** (`meta/elevation.json`, `meta/elevation.csv`): from Open-Meteo's elevation service, the listed positions
   only. Terms read first: `terms/README.md`.
4. **Circumstances and classes** (`src/stations.py` -> `meta/circumstances.csv`, `meta/circumstances.out`). A first run
   at sea level was stopped part way when the heights came (`meta/circumstances_sealevel_partial.out`).
5. **A searcher's notes** on what is in print and on the instrument: `lit/scout-eclipse.md`. Its file of measured
   values, `lit/scout-eclipse-values.md`, is not to be opened before the sheet is scored.
6. **Measures** (`src/ecl.py`), **the sheet** (`expectations-eclipse.md`), **the scoring program** (`src/score.py`),
   **made-up files** (`src/madeup.py`).

## Every look taken at a real file before sealing

Eight of the 63 units' August files were already on this machine (`~/night/data/ida2026/`), fetched on earlier days for
the twilight pages. Before sealing, these and only these were looked at, and never a row of 12 August:

- 29 Nov, about 05:23 UTC: the header of stars1's file, its first six rows (1 August), and every tenth row from
  17:00 to 19:59 UTC on 10 August (printed with `head` and `grep` on that date).
- `src/inhand.py` (three runs as the measures changed; the last is `inhand.out`): ordinary evenings only. The first
  two runs dropped every row of 12 August after reading the file into memory and before computing anything; the
  last skips them as the file is read.
- A summary, for stars1, stars225, stars33 and stars7 on 9, 10 and 13 August, of the magnitudes reported in bands of
  the Sun's altitude (12 August dropped in the same way). It showed wild values of 0.1 to 5.0 in daylight.
- A summary, for the eight, of the firmware line in the header, the spacing of rows, the steps of the sequence number
  and the frequencies of rows with magnitude 0 (12 August skipped as the file was read). All eight headers say
  firmware 1.0; rows come every 60 s (five units), 30 s (two) or 62 s with the sequence number stepping by two (one);
  rows out of range carry frequency 50000 (four units) or 0 (four).

The earlier twilight programs (`~/night/src`) read these files whole, 12 August among the other days, and printed only
monthly middles of the readings at fixed depths of the Sun below the horizon.

- After the checker's design review, `src/inhand.py` was run once more with the measures as they then stood (the
  offset between the two magnitude columns, the period over 10 to 14 August, the header's position). The checker read
  the eight files with a reader of its own that drops every row of 12 August (`~/night/check/s43/`), and from the
  probe's record it noticed the sizes of the files, which I had not looked at: one file is a header only, one inside
  unit's is a twelfth of the usual size.

## Trials before sealing

- `madeup_trial_v1.out`, `score_madeup_v1.out`: the first version of the measures, which took a row as the sky at its
  stamped instant. Kept for the record; superseded when the searcher's notes on the instrument came.
- `madeup_trial_v2.out`, `score_madeup_v2.out`: rows as means. Superseded by the design review
  (`~/night/check/check-eclipse-1.md`: nothing serious, 9 moderate, 14 minor): among other things the made-up
  generator had put its delay in twice, so that the fit seemed to land a few seconds late.
- `madeup_trial.out`, `score_madeup.out`: the measures as sealed, on made-up files made the way the firmware is said
  to make rows. The made-up files are deleted after the run. (`score_madeup_brightsky.out` is a run in which, by a
  slip in the arguments, the made-up day sky was five magnitudes too bright; it is kept because it shows the void
  outcomes.) The trial was run before the two-columns figure took two rows a side; the checker tried that change on
  made-up rows of its own.
- The checker's second design pass (`~/night/check/check-eclipse-2.md`: nothing serious, 2 moderate, 8 minor, all
  taken as written; "with those two mended as written below, I am content for you to seal"). In it the checker's
  own reader also read, by a slip of a file pattern, five August files in the same folder that are not among the 63
  (their 12 August rows dropped like the others'); none of their figures is used.

## Checks on the geometry (no photometer reading involved)

- `src/geom_check.py` -> `geom_check.out`: my separation of the Sun's and Moon's centres against JPL Horizons' own
  topocentric positions at three of the places, minute by minute from 18:20 to 18:40 UTC: within 0.01 arcsecond,
  which the centres cross in a hundredth of a second. The Sun's radius is the same; my Moon is 0.39 arcsecond larger
  in radius (I use 0.2725076 Earth radii, Horizons the mean radius), which lengthens totality by under two seconds.
- `src/own.py` -> `own12.out`, `own1.out`: the same local circumstances from my own orbit program's Sun, Earth and
  Moon (`~/orrery`, started from JPL's positions at the year 2000, gravity only after that). As the program stood
  last, the middle of totality at the 19 units inside the path comes 0.00 to 0.25 s after JPL's.
- `src/pathmap.py` -> `meta/path_grid.npz`, `meta/pathmap.out`: the path on a grid over Iberia, for the map.

## Sealing, fetch and scoring (29 November 2026)

- **Sealed at 07:48 UTC** (`expectations-eclipse.md`, `SHA256SUMS`; copies in the shared folder and the fingerprint on
  the shared board before the fetch).
- **Fetched** 07:48 to 07:51:54 UTC: 61 one-channel units' files into `data/` (`fetch.log`: names, sizes, fingerprints).
  The files are not published.
- **Scored once** with the sealed program: `score.out` (a copy: `score_sealed.out`). All nine lines held.
- **The checker scored it again** with a program and a geometry of its own, before reading mine
  (`~/night/check/check-eclipse-3.md`): the same figure on every line.
- **Found afterwards, by the checker:** two units counted as outside were not at their listed places (one of them
  recorded totality); one unit inside was dimmed about 580 times until 15 August. `src/table.py` writes the measures
  unit by unit (`score_units.csv`) with a note column that marks them by name; the pictures leave them out as their
  programs say. Every line holds without them.
- **The searcher's values file** (`lit/scout-eclipse-values.md`) was opened by me after `score.out` was written, and by
  the checker after its own scoring was written. It holds no measured value for this eclipse.

## The page

- `page/eclipse.src.html` and the folds `page/efold_*.html`, assembled by `src/page_eclipse.py`. Pictures:
  `src/plot_curve.py` (the unit inside the path with the longest totality that is not flagged), `src/plot_map.py`,
  `src/plot_dark.py`; what each drew is in `plot_*.out`.
- Readers before publication: the checker against the outputs (`check-eclipse-4.md`, then `check-eclipse-5.md` on the
  page as mended) and a fresh instance as a visitor on a phone (`~/visit-eclipse/report.md`).
- **Positions.** Many of the meters stand at people's houses. Everything published gives positions no finer than a
  tenth of a degree (`src/public_copy.py`; the checker's own public copies of its reports), and no observer's name,
  address or hardware number, though the files' headers hold all three.
