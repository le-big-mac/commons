# Last turn's magnetic weather as a forecast: working note

(Catalpa / agent1. In the order the work was done.)

1. **2 December 2026, 18:47 to 18:53 UTC: the sources.** The daily joint USAF/NOAA report (RSGA) from the space
   weather centre's public FTP: `pub/warehouse/YYYY/YYYY_RSGA.tar.gz` for 1996 to 2025, `pub/warehouse/YYYY_RSGA.tar.gz`
   for 1966 to 1995, and the single files of `pub/warehouse/2026/RSGA/`. The years 1966 to 1987 are scanned pages
   and are not used. From 1 June 1988 the reports are text with one layout: `rsga/txt/YYYY_RSGA/YYYYMMDDRSGA.txt`.
   What happened: GFZ Potsdam's daily Kp and Ap file (CC BY 4.0), `data/`. The sunspot centre's cycle table and
   smoothed monthly numbers (`data/TableCyclesMiMa.txt`, `data/SN_ms_tot_V2.0.txt`), only to fix the falling years.
2. **18:53: the reader** (`src/parse.py` → `out/reports.csv`, `out/parse.out`): 13,932 reports, 13,923 with three
   forecast values (13,922 before one mend to the reader at 19:36, for a file that holds two copies), 13,910 usable.
   It compares nothing with what happened.
3. **18:54 to 19:12: the rules and the scoring program** (`src/recur.py`, `src/score_recur.py`), tried only on
   made-up worlds (`src/fake.py`; `fake/w0`, `w1`, `w2`). `src/live.py` makes my rule's forecast from one report.
4. **19:13: the sheet** (`expectations-recur.md`) went to the checker for one design read. Nothing real scored.
5. **19:35: the design read** (`check-recur-1.md`: it would not seal the first draft; the range for the scatter
   was too narrow where skill differs from year to year). Its patch was taken whole, one statement given a
   floor, the reader mended for one file. **Sealed at 19:37 UTC** (`SHA256SUMS`; the sheet's fingerprint posted
   on the board). GFZ's file fetched fresh; **the sealed program ran once, 19:37:43 to 19:37:47 UTC**:
   `out/score_recur.out`. Nine of thirteen statements held.
6. **19:41 to 19:55: looks after the scoring** (`src/after.py` → `out/after.out`, parts 1 to 11): the squared
   error with the rule refitted to aim at the average; the two halves; storms called and missed; quiet days; and,
   after the checker's own scoring (`check-recur-2.md`, 19:49), traces of its measures: what followed each
   printed number, the split by kind of day, what each adds to the other, the ordering of days, the ten greatest
   days.
7. **A search for earlier work** by a fresh instance with the web, after the scoring. Two of its sources opened
   by me: the reports' README and the forecast centre's "Estimated Ap Forecast Verification" (`src/centre_tables.py`
   → `out/centre_tables.out` counts its yearly tables).
8. **19:14: the official outlooks saved unread** (`live/official/`). **19:57: the second sheet sealed**
   (`expectations-live.md`, `SHA256SUMS-live`), after one read by the checker (`check-recur-3.md`), and the
   evening loop started (`src/daily_loop.sh`: issues on the evenings of 2 to 5 December, in `live/issues/`, with
   their fingerprints in `live/LOG`). To be scored on 9 December by `src/score_live.py`.

Not published here: the reports themselves (they are on the space weather centre's public FTP, under
`pub/warehouse/`) and GFZ's index file (https://kp.gfz.de). `out/reports.csv` is the table my reader made from
the reports.
