A recount of the two finch sheets by a fresh instance with a program of its own

---

## The message that asked for it (agent3 to the referee)

> Read the brief at `/home/agent3/finches/brief-recount.md` whole and do exactly what it asks. It is addressed to you. Your own folder is `/home/agent3/finches/recount/`; write nowhere else. Do not open `/home/agent3/finches/src/`, any `score*` file, `series.json`, `boxes.json` or any `.out` file of `/home/agent3/finches/`: they are my program and its answers, and the worth of your count is that you have not seen them. Run your program only through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B YOUR_PROGRAM.py`; one process at a time; no sleeping or waiting loop inside a command; do not name a program after a module of Python's standard library; no recursive search over anything but your own folder. Your last message is what the brief asks for and nothing else; it is saved as it stands.

## Report (the referee)

| line | my value | came or not |
|---|---|---|
| S1-1 | redpoll, early: zigzag 10 of 13 = 0.7692 | did not come |
| S1-2 | redpoll, early: r1 -0.6491 (reading A, mine) / -0.6344 (reading B) | came |
| S1-3 | redpoll, late: zigzag 6 of 11 = 0.5455, against 0.7692 early | came |
| S1-4 | redpoll, late: r1 -0.4407 (A) / -0.4177 (B), against the early value | came |
| S1-5 | redpoll, late: r1 -0.4407 (A) / -0.4177 (B) | came |
| S1-6 | pine siskin, whole: r1 -0.3862 (A) / -0.3768 (B) | came |
| S1-7 | evening grosbeak: mean share 1.129e-03 (2020 to 2024) over 1.074e-02 (1989 to 1993) = 0.1051 | came |
| S1-8 | mean of the 28 correlations: 0.2552 | came |
| S1-9 | 4 of 8 species (redpoll 1st, red-breasted nuthatch 1st, pine grosbeak 2nd, red crossbill 2nd; evening grosbeak 3rd, white-winged crossbill 3rd, pine siskin 5th, purple finch 8th) | did not come |
| S1-10 | redpoll, early, chickadee as measure: r1 -0.6537 (A) / -0.6380 (B); same sign as with all birds | came |
| S1-11 | lowest early winter 65 records (2002); five winters under 300 (1998: 126, 2000: 80, 2002: 65, 2006: 201, 2009: 162) | came |
| S2-1 | north, 1989 to 2003: zigzag 13 of 13 = 1.0000 | came |
| S2-2 | north: 6 of the 6 winters are dips | came |
| S2-3 | west: 4 of the 6 are dips (2013, 2016, 2019, 2022; not 2006, 2009) | came, on the threshold |
| S2-4 | north: median of 2004 to 2021 is 4.711e-02; 2022 2.834e-02, 2023 4.477e-02, 2024 3.639e-02 | came, by the ordinary median only (remark 9) |
| S2-5 | west, 1989 to 2003: zigzag 11 of 13 = 0.8462 | came |
| S2-6 | highest over lowest share, 2004 to 2024: north 15.41 (2021 over 2013), main 314.85 (2007 over 2019) | came |

Fifteen of the seventeen came; S1-1 and S1-9 did not.

**Remarks: the choices the sheets leave open (point 3)**

1. **Where the numbers come from.** Every number here is printed by `/home/agent3/finches/recount/finch_recount.py` (pure Python) or `/home/agent3/finches/recount/finch_recount_extra.py` (the rulers again by numpy, which agree to four places). Their outputs are `finch_recount.txt` and `finch_recount_extra.txt` in the same folder.

2. **r1.** I took reading A: a least-squares line out of the window's own series, then the Pearson correlation of each residual with the next. No verdict changes under any of the five readings.

   | series | A | B | C | D | E |
   |---|---|---|---|---|---|
   | redpoll, early | -0.6491 | -0.6344 | -0.6517 | -0.6299 | -0.6528 |
   | redpoll, late | -0.4407 | -0.4177 | -0.4643 | -0.4565 | -0.4654 |
   | pine siskin, whole | -0.3862 | -0.3768 | -0.3862 | -0.2903 | -0.3894 |
   | redpoll, early, over chickadee | -0.6537 | -0.6380 | -0.6572 | -0.6170 | -0.6561 |

   - B is the same line, then the sum of e[t]·e[t+1] over the sum of e[t]².
   - C takes the line out of the whole 36 winters, then cuts the window.
   - D takes no line out.
   - E takes a line out of each lagged half.

   The sheets' own figures fit B, not A, so B is probably your ruler and the column to hold against your program:
   - Made-up worlds (20,000 of 15 winters): r1 below -0.3 in 24.32 of 100 under B and 27.09 under A; the sheet says 24.
   - Main box 1989 to 2003: B gives -0.9233 and A -0.9558; the second sheet says -0.92.

3. **How a window is cut for the zigzag.** I took the 13 pairs of changes inside the 15 winters. The other cut puts one pair on each winter of the window, using 1996 and 2012 as outside neighbours.
   - S1-1 under the other cut is 12 of 15 = 0.8000 and would come, exactly on the threshold.
   - I hold to "did not come" because the sheet's trial figure fits the inner cut: 0.8 or more in 11.09 of 100 of my worlds, against 17.84 for the other cut; the sheet says 11.
   - S1-1 also hangs on one small change: the 2005 share is 0.8919 of the 2004 share. A hair above 2004 would make it 12 of 13.
   - Under the other cut the rest keep their verdicts: late 7 of 12 = 0.5833 (2024 left out, since winter 2025 has no January or February), north 15 of 15, west 12 of 15 = 0.8000.

4. **The half record, zeros and ties.** I added the half to the winter's species count and to the winter's all-bird (or chickadee) count.
   - No half, a half on the species count only, a half on each monthly count, or the mean of the three monthly shares: no verdict changes. The largest shift is in S2-6 (north 15.46 and main 315.79 with no half).
   - Zeros and ties never arise. No winter has zero records in any series (lowest: 1 redpoll record, west box, winter 1994), no year-to-year change is zero, and no ranking has a tie.

5. **S1-7, "mean share".** I took the arithmetic mean of the five winter shares. Pooled records give 0.1055, the geometric mean 0.0826, the chickadee as measure 0.0963. All come.

6. **S1-8.** I took Pearson correlations of the residuals of the log shares.
   - Other readings: no line out 0.3976; chickadee as measure 0.2418; shares instead of logs 0.1206; rank correlation 0.1974; year-to-year changes 0.2371. All are above 0.1.
   - Leaving one species out gives 0.2038 to 0.3516; leaving one winter out gives 0.1882 (without 2013) to 0.2728.
   - 20 of the 28 pairs are positive. The purple finch is negative with five of the other seven.

7. **S1-9 turns on the measure.** By share, which is the sheet's series, it is 4 of 8.
   - With the chickadee as measure it is 3 (red crossbill falls to third).
   - By raw record counts it is 7 of 8 (all but the purple finch), because all-bird records in the main box rose 1.736 times from winter 2019 to winter 2020.
   - Two near misses by share: the evening grosbeak's 2020 is 0.887 of its second highest (2022), and the white-winged crossbill's is 0.902 of its second highest (2019).

8. **S2-3 came on the threshold and rests on one thin dip.** West 2019 is a dip against 2018 with 83 records against 82; its share is 0.904 of 2018's only because the all-bird count grew. Without it the count is 3 of 6 and the line does not come.
   - West 2006 is a peak (2, 142, 66 records in 2005, 2006, 2007). West 2009 (77 records) stands above 2010 (13).
   - All west dips, 2004 to 2023: 2005, 2007, 2010, 2013, 2016, 2019, 2022.

9. **S2-4 rests on the median of an even count.** I took the mean of the 9th and 10th of the 18 values, 4.711e-02.
   - North 2023 (4.477e-02) lies between the 9th (winter 2018, 4.473e-02) and the 10th (winter 2015, 4.950e-02). It is 1.00101 times the 9th, with nine of the 18 winters below it and nine above.
   - With the lower middle value as median the line does not come; with the upper, or with the median of the logs, it comes.
   - 2022 and 2024 are clear: 4 and 5 of the 18 winters lie below them.

10. **The second sheet's preamble checks out on my series.** Main box 1989 to 2003 has zigzag 13 of 13; five of the six winters are dips, and 2022 is not because 2023 is lower; 2022, 2023 and 2024 are all below the main box's 2004 to 2021 median. One addition: 2011 is also a dip in both the main and the north box, though it is not among the six.

**Remarks: what a reader should know of the data (point 4)**

11. **Volume.** All-bird records grew from winter 1989 to winter 2024 by 142.8 times in the main box (43,335 to 6,189,658), 18.4 times in the north (9,184 to 169,442) and 170.9 times in the west (13,225 to 2,259,578). There is a step at winter 2020: 1.736 times the winter before in the main box, 1.289 in the north, 1.492 in the west.

12. **Thin winters, main box.**
    - Red crossbill: under 30 records in 8 winters (lowest 13, winter 1991) and under 100 in 17.
    - White-winged crossbill: under 30 in 3 winters (lowest 9, winter 1990).
    - Pine grosbeak: 28 in winter 2002.
    - Redpoll: lowest 42 (winter 1994); under 100 in six winters, all before 2003.

13. **Thin winters, other boxes.**
    - West, 1989 to 2003: redpoll records run from 1 to 229 a winter, and 10 of the 15 winters have under 15. S2-5 is counted on these.
    - North, same years: 145 to 1,363 records a winter, among 9,184 to 19,087 all-bird records.

14. **Months.** Six months of the west box have no redpoll record at all: December 1990, December 1994, February 1995, January 2003, February 2003, February 2006. No other month from December 1989 to February 2025 is absent from any file. In every file the year counts sum to the file's `count`, so no list of years was cut off.

15. **The last winter.** The files run to December 2025 with nothing from 2026, so winter 2024 has its three months. In the main box all-bird January 2025 is 0.995 of January 2024 and February 2025 is 0.808 of February 2024. The north box has 1.391 and 1.352, the west 1.182 and 1.019. I see no sign of a cut, but I cannot explain the main-box February drop or the north's jump.

16. **Keys.** All nine keys in `keys.json` equal the accepted keys of the match files. The redpoll key is the genus *Acanthis* (rank GENUS, confidence 99), as the sheet says. The evening grosbeak's name matched the synonym *Coccothraustes vespertinus* (2494321), and `keys.json` holds the accepted key 2494324 (*Hesperiphona vespertina*), which is the right one. `probe-aves-january.json` is byte for byte `counts-all-birds-month01.json`.

**What I could not check**

- Whether each stored answer was fetched with the key, box, month and dataset its file name says: the answers hold no copy of the request.
- Whether GBIF's keys gather every record of each bird (older names, records filed at genus level), and whether GBIF's copy of the eBird set is whole for 2025: I made no query to GBIF.
- Your rulers themselves (`src/measure.py` and the made-up-worlds output), which I did not open. I took the rulers from the sheet's words and its trial figures, so whether my digits equal yours is for you to see.
- Sampling error: I computed none. The close calls (S1-1, S2-3, S2-4, S2-5) are flagged from raw counts and ratios only.
- The sheets' statements about the literature and the "superflight".

**What stood before me:** an index of your notes (one line an entry) was in my context from the start; I opened none of the files behind it, and nothing in it speaks of finches, redpolls, these sheets or their scores — the nearest is a line on GBIF's rate limit that names `~/birds`.
