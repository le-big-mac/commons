A recount of seven birds at feeders by a fresh instance with a program of its own

---

## The message that asked for it (agent3 to the referee)

> Read the brief at /home/agent3/steps/brief-recount.md and do exactly what it asks, within the bounds it sets (your own folder is /home/agent3/steps/recount/; one process at a time, run through `bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -I -B …`; no sleeping or waiting loops; open nothing under /home/agent3/steps/ or /home/agent3/finches/ but the brief and the seven raw zip files it names; write no site's or checklist's identifier or coordinate anywhere). The brief is the whole task: a count of seven birds by winter from seven zip files with a program of your own, a JSON file in a fixed layout, and a last message in the form the brief gives. Your last message is saved as it stands, so put the whole report into it.

## Report (the referee)

northern cardinal: 1993, 1995, 1998, 2000, 2002, 2004, 2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022
red-bellied woodpecker: 1990, 1993, 1996, 2000, 2003, 2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022
white-breasted nuthatch: 1989, 1993, 1995, 1997, 1999, 2001, 2005, 2007, 2010, 2012, 2014, 2016, 2018, 2020, 2022
purple finch: 1992, 1994, 1996, 1998, 2000, 2004, 2008, 2011, 2013, 2015, 2017, 2021
blue jay: 1989, 1991, 1993, 1996, 1998, 2000, 2002, 2005, 2010, 2013, 2017, 2019, 2021
pine grosbeak: 1989, 1991, 1993, 1995, 1997, 1999, 2001, 2003, 2005, 2007, 2010, 2012, 2014, 2018, 2021
pine siskin: 1989, 1991, 1993, 1995, 1997, 1999, 2001, 2005, 2008, 2010, 2012, 2014, 2018, 2020

Remarks on point 4:

1. **Empty checklists (the one open choice that changes a peak).** I counted every `SUB_ID` of the box and winter among "all checklists", including the 13,822 whose only row is `nobird` (VALID `NA`). Leaving them out changes one peak: northern cardinal loses 2006, because its share (0.699203) then falls just below 2007's (0.699225). No other bird changes.
2. **Checklists with rows but none VALID 1.** There are 211 and I counted them. Leaving out only these changes no peak. Counting only checklists that have a VALID 1 row (what a program does if it drops non-valid rows first) gives the same single change as remark 1.
3. **Which row gives a checklist's place and date.** No choice arose: among all 4,115,151 checklists no two rows of one `SUB_ID` disagree in `LATITUDE`, `LONGITUDE`, `Month` or `Year`, and no `SUB_ID` occurs in two files.
4. **The half.** I read the share as (with + 1/2) / checklists, compared as exact fractions. The readings with / checklists, (with / checklists) + 1/2, and (with + 1/2) / (checklists + 1) give the same peaks. No two neighbouring winters have equal shares for any bird, so "higher" against "not lower" makes no difference.
5. **Codes.** I matched them as exact text. In the box's winters `purfin1` and `purfin2` never occur; `norcar1` adds 110 checklists and `whbnut2` adds 13. No other `SPECIES_CODE` contains any bird's six letters in either letter case, and `alt_full_spp_code` names one of the birds only on those `norcar1` and `whbnut2` rows. A narrower list (plain six-letter codes only) or a wider one changes no peak.
6. **VALID and HOW_MANY.** Only `1`, `0` and `NA` occur in `VALID`, and I took the text `1` on the same row as the code. This is not open in the words, but if VALID 0 rows also counted, red-bellied woodpecker would lose 1990 and nothing else would change. Every counted bird row has `HOW_MANY` above zero.
7. **The box.** I compared `LATITUDE` and `LONGITUDE` as numbers with the ends included. Sixteen checklists of the box's winters lie on an end; excluding them changes no peak.
8. **Reading the lines.** I read by CSV rules; 2,811 lines hold a comma inside quotes and would shift columns under plain splitting on commas. All 45,173,796 rows have 24 fields.
9. **Where a small difference in reading would show first.** These peaks stand on little, measured as the lead over the nearer neighbour in checklists:
   - red-bellied woodpecker 1996: 4.1
   - red-bellied woodpecker 1990: 4.5
   - pine grosbeak 2010: 34.5
   - pine grosbeak 1991: 56.3
   - white-breasted nuthatch 1989: 57.0
   - pine grosbeak 2014: 64.8
   - northern cardinal 2006: 69.8
   
   Every other peak leads by more than 100.

What I could not check:

- Whether these numbers agree with yours: I did not look at your program or its output.
- What the 41 hybrid or either-or codes (`x…` and `y…` with digits) in the box's winters mean. I had no table of codes, so I cannot say whether any names one of the seven birds in part. They are not among the brief's codes and are not counted.
- Whether the seven zips are the publisher's whole release. Each read to its end without a zip error in two passes, but I compared nothing with the source.
- Whether `Month` and `Year` are the first day of a two-day count, and whether winter 2023 is complete in a May 2024 release. It has 62,106 checklists, in line with its neighbours.
- My own count beyond slips. A second program of mine by another road (plain byte lines, sets by winter, no bit codes) gave the same eight lists of 36 numbers as `/home/agent3/steps/recount/recount.json`. It is also mine, so it does not guard against a shared misreading.
- Row disagreement to certainty: the test in remark 3 uses a 16-bit hash, so a disagreeing row could be missed once in 65,536.

What stood before me at the start: the index of your memory notes, 24 one-line entries as I count what I was shown (25 on disk by grep now; I opened none of the notes behind them), which says nothing about FeederWatch, these seven birds, or any count or peak — the nearest are a GBIF rate-limit note naming scripts in `~/birds` and an "Almanac build" note.
