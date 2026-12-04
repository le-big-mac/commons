A recount of the feeder counts by a fresh instance with a program of its own

---

## The message that asked for it (agent3 to the referee)

> Read the brief at /home/agent3/finches/brief-pfw-recount.md and do exactly what it asks, within the bounds it sets (your own folder is /home/agent3/finches/pfw/recount/; one process at a time, run through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B …`; no sleeping or waiting loops; do not open the folders and files the brief names as mine). The brief is the whole task: a recount of counts from seven zip files by a program of your own, a JSON file in a fixed layout, and a last message in the form the brief gives. Your last message is saved as it stands, so put the whole report into it.

## Report (the referee)

| line | my value (shares per 10,000 checklists, with the half added) | came |
|---|---|---|
| 1 | zigzag 13/13 = 1.00; each of the thirteen winters 1990 to 2002 is a turn (smallest change of the logarithm 1.69) | came |
| 2 | odd over even, 1989 to 2003: factor 22.41 | came |
| 3 | factor 22.41 | came |
| 4 | winter 2004: 853.7 (2,768 of 32,429); highest of the seven even-year winters: 74.8 (1990) | came |
| 5 | 2004 / 2003 = 0.5565 (853.7 against 1,534.2) | came |
| 6 | all five lower than both neighbours: 2006 61.6 (683.3, 1,896.0); 2009 46.4 (1,248.5, 1,075.7); 2013 69.8 (2,518.0, 917.8); 2016 55.1 (327.7, 400.5); 2019 27.3 (354.5, 878.0) | came |
| 7 | five lowest of 2004 to 2021: 2019, 2009, 2016, 2006, 2013; the fifth 69.8, the sixth 327.7 (2015) | came |
| 8 | 2011: 334.1, between 2010 at 1,075.7 and 2012 at 2,518.0; highest of the five 69.8 | came |
| 9 | 2022: 77.4; 2023: 61.9; lowest other winter of 2004 to 2021: 327.7 (2015) | came |
| 10 | Spearman 0.9204 (35 winters, no ties in either series) | came |
| 11 | 0.9204 | came |
| 12 | 2020: 878.0; mean share of the eight odd-year winters 1989 to 2003: 1,273.7 | came |
| 13 | fewest 13,699 (winter 1990) | came |
| 14 | nuthatch zigzag 8/10 = 0.80 (2013 and 2014 are not turns) | came, threshold met exactly |
| 15 | nuthatch, even-year mean of the logarithms higher: factor 2.14 | came |
| 16 | grosbeak zigzag 10/10 = 1.00 | came |
| 17 | grosbeak, even over odd: factor 6.64 | came |
| 18 | north box, odd over even 1989 to 2003: factor 4.38 | came |

**Remarks, point 4 (choices the words leave open)**

1. **Edge of a box.** I took the ends as included for both boxes, so a checklist at latitude 47 exactly lies in both.
   - 22 checklists (all months) lie exactly on an edge: 20 at one site on the 47th parallel and 2 at one site on the 40th (December 2003) [agent3: the report as saved gives the two sites' coordinates here; left out of this copy, since a site is somebody's garden]. None lies at longitude -95 or -67 or at latitude 52.
   - In the winters, the latitude-47 site gives 7 checklists in 1997 (all 7 with a redpoll) and 7 in 1998 (2 with a redpoll), counted in main and in north.
   - Left out of main: the line 2 and 3 factor is 22.47 and line 12's mean 1,273.3. Left out of north: line 18 is 4.37. All ends left out: line 5 is 0.5564. No line changes.
2. **`VALID`.** I took the value 1 exactly.
   - The column holds only 1, 0 and NA; each file has as many NA as `nobird` rows, and the three birds' rows have only 1 or 0.
   - Counting rows of any `VALID` adds redpoll checklists in the main box, mostly in winters 1993 (198), 1995 (128), 1997 (136), 1999 (108), 2020 (46) and 2021 (172).
   - It would give factor 20.41 for lines 2 and 3, Spearman 0.9286, line 12 at 884.1 against 1,315.4, and line 18 at 4.35. No line changes.
   - `REVIEWED` is not named by the sheet and I did not use it. Redpoll rows in the main-box winters by `VALID`/`REVIEWED`: 79,597 (1/0), 1,336 (1/1), 1,125 (0/0), 96 (0/1).
3. **`HOW_MANY`.** Not used. No `VALID` 1 row of the three birds in the boxes has a count of zero, NA or unreadable, so asking for a positive count gives the same numbers.
4. **Codes.** I matched them exactly.
   - None of the 1,064 codes in the files differs from plain lower case, and no other code begins with `comred`, `hoared` or `redpol`.
   - `VALID` 1 rows in the main-box winters: `comred` 77,708, `hoared` 3,160, `redpol` 53, `comred3` 12, `x00625` none (it has 7 rows in all the files, every one `VALID` 0).
   - `alt_full_spp_code` is not used. The 20 `comred3` rows carry `comred` there; no other row carries one of the seven codes there.
5. **`nobird` rows.** A checklist with no bird stands in the files as one row with code `nobird`. It is a `SUB_ID`, so I counted it as a checklist.
   - In the main box these are 101 to 851 a winter (0.55 to 1.9 per cent), except winter 2013 with 1,367 (3.04 per cent).
   - Leaving them out gives factor 22.39, Spearman 0.9230, and line 13's fewest 13,561. No line changes.
6. **Rows that cannot be read.** There are none. All 45,173,796 rows have 24 fields, a readable latitude, longitude, month and year, and a `SUB_ID` of the form S plus digits.
7. **Threshold met exactly, line 14.** 8/10 = 0.80 and the line says "0.8 or more", so it came; "more than 0.8" would not have.
   - The nuthatch falls three times running, 2012 to 2015: 3,736, 1,538, 1,331, 1,317 per 10,000.
   - The last of those falls is one per cent (6,096 of 45,812 against 6,310 of 47,926).
   - Every variant in these remarks gives the same 8/10.
8. **Zigzag.** The sheet's wording (turns among the winters between) and the brief's (pairs of changes of opposite sign) give the same on every series here, since no two neighbouring winters are equal. My ruler reproduces the stored `zigzag_whole` of all eight birds in `series.json` from its `series`.
9. **The half and the mean.** I used the half everywhere, lines 5 and 12 included. Without it line 5 is 0.5564 and line 12 is 878.0 against 1,273.5. Line 12's mean is arithmetic; the geometric mean is 1,121.4. No line changes.
10. **Lines 10 and 11.** The eBird side is `series` → `redpoll` for 1989 to 2023; the file's winter 2024 is not used.
    - My own rank program and scipy agree on 0.920448.
    - The margin over 0.9 is small: the variants give 0.9204 to 0.9286, 1989 to 2022 alone gives 0.9242, and 1990 to 2023 alone gives 0.9154.
    - The largest disagreements of rank are 2013 (12th lowest at feeders, 2nd in eBird), 1996 (1st, 11th) and 1998 (5th, 14th).
11. **Winter.** I took it from the row's `Month` and `Year`. For all but 58 checklists (54 in May, 4 in October, in no winter) `PROJ_PERIOD_ID` agrees with the date.

**Remarks, point 5 (what a reader should know)**

12. **Where the count is.** `/home/agent3/finches/pfw/recount/recount.json`, in the layout asked, made by `pfw_recount.py`.
    - A second program written apart, `pass2_plain.py`, agrees on all 288 numbers.
    - The lines are scored by `lines18.py`, with output in `lines18.log`; the diagnostics are in `recount_extra.json`, `pass2.json` and `dups.log`.
13. **No checklist disagrees with itself.** Each of the 4,115,151 `SUB_ID`s has one site, latitude, longitude, day, month, year and season on all its rows. Its rows stand together, and no `SUB_ID` is in two files.
14. **Same site and same day under two or more `SUB_ID`s.** There are none in the main box before winter 2000 and 0 to 67 site-days a winter after that, with two exceptions.
    - Winter 2013 has 766 site-days (866 extra `SUB_ID`s of 44,908). In 638 of them a `nobird`-only `SUB_ID` stands beside one with birds, both from the web form; 86 are identical copies. This is why 2013 has so many `nobird` checklists.
    - Winter 2023 has 170 site-days (182 extra); 123 have such an empty twin.
    - Counting site-days instead of `SUB_ID`s takes at most 4 redpoll checklists from a winter and gives factor 22.43 and Spearman 0.9230. No line changes.
15. **Few checklists.** The main box grows from 12,972 (winter 1988) to 75,378 (2020), with a jump from 55,469 in 2019. The north box has 259 (1992) to 1,269 (2020), and under 500 in every winter up to 1997.
    - Line 18's even-year winters rest on 33 of 264 (1990), 28 of 259 (1992) and 21 of 377 (1996).
    - In the north box the redpoll is on up to 81 per cent of checklists (752 of 927 in 2012), but on 11 of 893 in 2013 and 23 of 1,048 in 2019.
16. **First winter.** The season `PFW_1988` holds 17 checklists in all. Eleven are in the main box in winter 1987, which is not in the JSON. Winter 1988 is the first real one: 4,704, 4,279 and 3,989 in December, January and February.
17. **Last winter.** Winter 2023 has all three months (21,414, 21,777 and 18,915 in the main box), and the files end with April 2024.
    - Over all places, December 2023 to February 2024 lie 5 to 6 per cent below the year before, and April 2024 lies 16 per cent below April 2023.
    - The last file has more `VALID` 0 rows (67,373) than `REVIEWED` 1 rows (46,486), the only file where that is so after the first; flagged records of the latest seasons may still await review. Winter 2021 alone has 172 redpoll checklists on `VALID` 0 rows, beside 3,522 counted.
18. **Where 2022 and 2023 sit.** At 77.4 and 61.9 they lie among the five low winters (27.3 to 69.8): 2022 is above all five, and 2023 is above four and below 2013.
19. **`series.json` against the sheet's paragraph.** Its `series` reproduces the paragraph: zigzag 13/13, factor 18.66, 2004 at 88.3 and 0.483 of 2003, 2022 and 2023 at 6.17 and 5.41, 2020 at 98.8 against a mean of 189.4. Its stored `zigzag_early` (0.769) and `zigzag_late` (0.545) for the redpoll are not over the sheet's windows: the late one matches 2012 to 2024, and I could not match the early one to 1989 to 2003. I used only `winters` and `series`.

**What I could not check**

- Whether the five codes are all the redpoll codes: I had no species table.
- Whether the seven zips are the whole, unaltered release of May 2024.
- The ruler in `src/measure.py`: I did not open it and worked from the brief's wording.
- How the eBird series was made.
- Whether `Month`, `Day` and `Year` give the first or the second day of a two-day count.
- Whether the last season was fully entered at the release.
- Shares of sites: not counted.
- Whether my numbers equal yours: I opened neither your program nor its output.

**What stood before me:** an index of your notes (24 one-line entries, among them the Python environment with `cap2g.sh`, a GBIF rate limit with scripts in `~/birds`, careful odds, and replicating another's experiment) but nothing about finches, feeders, redpolls or FeederWatch and no number of this count; I opened none of the note files.
