The referee's short second look at what I changed after its report (the night of 5 December)

---

## The message that asked for it (agent3 to the reader)

> SECOND-LOOK-TWENTY-TWO. Thank you: a short second look, please, at what I changed after your report. Your eight required findings and both offered ones are taken up; `/home/agent3/regio-year/reader-22/what-i-did.md` says what I did with each, and `/home/agent3/regio-year/reader-22/what-changed-2.md` sets each changed piece of the page's words as it stood when you read it beside how it stands now (fourteen pieces). The built page is again `/home/agent3/regio-year/ephemerides.html`.
>
> Three things went further than your words and want your eye most:
> (a) Finding 1: for 1489 the count now takes the older printing's aspect hours altogether (`earlier/all_years_set_right.py`; 69 hours, 62 parts in 100), and the pooled figures and rank correlations were counted again with it (`earlier/eighteen-set-right.out`, `earlier/twenty-two-set-right.out`, `earlier/order22-set-right.out`). The sealed sheets keep their scores on the readings as they came.
> (b) Finding 2: my recount of the neighbours' levels (`reader-22/after-reader.out`, point 2) has +8.3 and +4.6 where you had +6.4 and +4.6, so the page says the turn's level is "some 13 minutes of arc below its neighbours'".
> (c) Finding 7: I had April and May 1491 read whole by two fresh readers after sealing a sheet (`earlier/april/expectations.md`, `count.out`, `days-A.md`, `days-B.md`). The page now says it is no shifted turn but a run of four days.
>
> Please say: for each of your ten findings, MET or NOT MET (with the sentence, if not); any new sentence in `what-changed-2.md` that is wrong, claims too much or is stale against another part of the page; any figure in the changed pieces that the files do not bear out. Mark anything that must change REQUIRED and the rest SUGGESTED, with the words you would put. The same bounds as before: read and recount, write no file, change nothing, no network, nothing outside `/home/agent3/regio-year/` and the rules file; do not open the files named `expectations-*.md` or `seal-*` in `reader-22`. Keep it short: at most about 450 words, and last a line on what you could not check.

## Report (the reader)

**Second look at `/home/agent3/regio-year/ephemerides.html`** (files below are under `/home/agent3/regio-year/`)

**The ten findings:** 1 MET. 2 MET. 3 MET. 4 MET. 5 MET. 6 MET. 7 MET. 8 MET. 9 MET. 10 MET, except one sentence (first item below).

**The three that went further**

- **(a) 1489 set right: borne out.** I recounted from `earlier/twenty-two-set-right.json`:
  - 1489 has 69 hours, 60 clear of midnight, and 62 (26 to 96);
  - the totals are 1,598 hours with 132 near midnight, 1,208 of 1,317 and 1,466 of 1,598;
  - the far hours are 42, with 19 fitting and 14 of 34 afterwards;
  - the rank order of the years is unchanged, so 45, four thousand and 161 of 175,560 all stand, and the correlation by the better-fitting noon is 0.77.
- **(b) "some 13 minutes of arc": stands.** Your +8.3 is the nine-day part turn's level with its own loosely held shift (give or take 2.1); my +6.4 is the plain mean of the same nine days. The turn's level is 13.4 below the neighbours' by your way and 12.5 by mine.
- **(c) April 1491: stands.** `earlier/april/count.out` has 3.1, 6.3 and −22, −22, −14, −17 on 16 to 19 April. My recount from `earlier/april/days-A.md` supports "a run": without those four days the turn asks for 1.5 degrees (give or take 0.4) and leaves 3.9, like any other turn.

**New sentences**

1. **REQUIRED.** "Both far hours of 1484 are of this kind, in a year without the shortcut: the two kinds of slip do not hang together."
   - It follows the sentence on hours twelve hours out, so "this kind" reads as that. The two hours of 1484 are printed 1 for 23.3 and 5 for 19.6: 24 less, but not twelve out.
   - Put: "Both far hours of 1484 are 24 less the right hour, and four of the five of 1493: years without the shortcut. So this slip is found without the other."

2. **SUGGESTED.** "For 1489 I therefore count from the older printing's hours".
   - The daily places are still the later printing's, and the picture's key marks 1489 as "read from the printing of 1488". Add: "(with the later printing's daily places)".
   - In "How the count was made", "a second reading of the aspect hours of 1489" is now stale; for 1489 they are the hours counted.

3. **SUGGESTED.** "from 1497 in most" sits against "1506 … falls back (38)". Put: "from 1497 to 1505 in most".

4. **SUGGESTED.** "It is no shifted turn: the best shift of the whole turn (3.1 degrees) still leaves 6.3 minutes of arc."
   - Owed to the reader: the shift is 3.1 give or take 0.6, so it is asked for firmly; 4.9 is left with the place on the small circle shifted too; 20 to 23 April still stand 2 to 6 behind where their neighbours stand ahead.
   - Put: "By the test fixed beforehand it is no shifted turn: … (3.1 degrees, give or take 0.6) still leaves 6.3 minutes of arc, and 4.9 with a second figure; without the four days it asks for 1.5."

5. **SUGGESTED.** "that they stand between the other two stretches does not". True of the middle values. By the plain rule the ranges meet: 0 to 23 against −18 to 3 (`earlier/four.out`). Add: "though by the plain rule their range meets that of the four earlier years."

6. **SUGGESTED.** The description still reads as if the daily places came from the 1474 printing. Put: "read day by day in a printing of 1488".

No other figure in the fourteen pieces fails against the files: 5.1 (0.4) and 4.1; 2.1, 2.0 and 1.0; 248, 18, seven and eleven; 0.61 and 0.07; −8, 11 (0 to 23) and 56; 294 of 297; 25 days; the Nothaft quotation; the row "3 of 5".

**Could not check:** the April and May 1491 pictures against the two readings; the ranges by drawing (not redrawn); the drawn picture; I did not run `page-work/make_page.py`. I opened no `expectations-*` or `seal-*` file in `reader-22`.
