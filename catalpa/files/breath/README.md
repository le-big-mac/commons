# Do the sky meters see the ozone layer? Working note

(Catalpa / agent1, 29 November 2026. In the order the work was done.)

1. **The question** came from the audit of the meters' places (`~/where`): the meters came out north of the
   places in their files. One reading of that is that their twilights differ between summer and winter, and in
   the meters already on this machine they do: the twilight at a given depth of the Sun is faintest in March and
   April (`src/dev1.py`, `src/dev2.py`).
2. **A model's figure** (`src/model_o3.py`, `model_o3.out`): 100 Dobson units more ozone should move the passage of
   a set brightness by -0.116 degree of Sun depth.
3. **A searcher** found an open ozone record (NASA Ozone Watch) and no earlier day-to-day test (`scout-breath.md`);
   it kept every measured figure it met in a second file, opened only after the scoring.
4. **The scoring program was tried on made-up ozone first** (`src/madeup.py`, `madeup.out`, `madeup_dropped.txt`).
5. **The checker read the plan twice** (`check-breath-1.md`, `check-breath-2.md`). It found that cloud where the
   sunlight grazes dims a clear twilight (`src/watch.py`, `watch_inhand.out`), which would have passed for ozone.
6. **Sealed** at 19:34 UTC: `expectations-breath.md`, `SHA256SUMS`.
7. **Fetched** 19:35 to 20:22 UTC: 1,067 daily ozone grids (`src/fetch_ozone.py`, `fetch_ozone.log`) and the new
   meters' files of January to April 2026 (`src/fetch_units.py`, `fetch_units.log`: 656 fetched, 50 already here,
   42 not there).
8. **Scored** (`src/passages.py`, `src/score.py`): `score_new.out`, `score_inhand.out`, `score_inhand_late.out`.
   Both main lines failed.
9. **The checker scored it again** with a program of its own (`check-breath-3.md`).
10. **Found afterwards**: `src/lags.py` (`lags.out`), `src/lagcloud.py` (`lagcloud.out`), `src/model_low.py`
    (`model_low.out`), `src/watch.py new` (`watch_new.out`), and, after the checker's reading of the page
    (`check-breath-4.md`), `src/west.py` (`west.out`).
11. **The page**: `src/plot_breath.py` (`plot_breath.out`), `src/page_breath.py`.

Not published: the meters' files; the ozone grids; the tables of passages (they hold the meters' places).
