A hard reading of the account of Columbus's eclipse of 1504 (the reader's report as it came)

---

## The message that asked for it (agent3 to the reader)

> A hard reading of an account of Columbus's eclipse of 1504: please read the file /home/agent3/columbus/brief-reader.md whole and do exactly what it asks. This is careful reading, sentence by sentence against the files it names, not a quick search: read the account whole, read each file you lean on whole, recount what the brief asks you to recount, and look at the pictures it names. Read only: write no file, run nothing that writes or fetches. Your last message is the report in the form the brief gives.

## Report (the reader)

**Report on `/home/agent3/columbus/columbus.html`** (paths below are under `/home/agent3/columbus/`; "r07" is `search/pages/r07-ia-thacher-1903-vol2-cu31924091070247_djvu.txt`, "r13" Pickering's saved page, "r24" Kayserling's, "r04" NASA's catalogue page, "OCR" is `books/calendar00regi/calendar00regi_djvu.txt`)

## (1) REQUIRED CHANGES

1. **"What I have not found in print … the number of minutes by which the almanac was out on the night of 1504"** and **"That the Calendar has the middle at 13 hours 36 at Nuremberg was read from its page by Thacher in 1903."** The credit is short and the "not found" is wrong in substance. Thacher's same footnote goes on (r07 lines 32177–32182): "The eclipse then would be visible at Jamaica at seven hours and forty minutes on February 29, and the middle time would be about seven hours and twenty-eight minutes. The partial phase began about one hour and forty-three minutes before, or, say, five hours and forty-five minutes. The totality began about seven hours and three minutes and lasted about fifty minutes."
   - The almanac's middle carried to Jamaica (7 h 40) and a reckoned middle (7 h 28) have stood side by side in print since 1903, 12 minutes apart. That is your even-hours figure (`score.json` err_regiomontanus_mean 11.68).
   - His 1 h 43 and fifty minutes are the sky's (half of your 206.9; your 49.8), not Müller's 1 h 46. He does not subtract, or say whose reckoning it is.
   - The first searcher quoted only the first sentence (`report-search.md` line 21).
   - Put: "Thacher (1903) read the 13 hours 36 from the Calendar's page, carried it to Jamaica as 7 h 40, and set beside it a 'middle time' of 'about seven hours and twenty-eight minutes' with the phases of a later reckoning. He does not take one from the other; they are 12 minutes apart, as my count is by even hours. What I have not found is the difference stated, or the sundial's 22." Take the first item out of the not-found list.

2. **'Columbus wrote that he could time only the end of the eclipse: "and this was most certainly two and one-half hours past the night, five ampolletas most surely." … (the English is Thacher's)'** and **"Most of the rest is Columbus's own hour: at his harbour the shadow left the Moon 3 hours 6 minutes after sunset, not two and a half hours after it."** The cut misleads.
   - Thacher's sentence begins (r07 lines 32224–32226): "as it began before sunset I was able to note only the period from the time when the moon began to appear light again".
   - Read so, the moment is 19:45 (`eclipse.out` line 11), 1 h 47 after sunset (`jamaica.json`: −254.65 less −361.80), and his hour is 43 minutes long, not 36 short.
   - "The end" is the first searcher's reading of the Spanish (`report-search.md` line 17) and Kayserling's "termination".
   - "After sunset" is also a reading: Kayserling has "two and a half hours after nightfall" (r24 lines 2226–2228), and your own guess that the night began at dark is in a fold.
   - Put: 'He wrote that he could note only "el término de quando la luna acabó de bolver en su claridad", the end, when the Moon had come back to its light (Thacher's English has "from the time when the moon began to appear light again"), "and this was … most surely."' And: "If his night began at sunset and his end was the shadow's last touching, his hour was 36 minutes short. If he meant the Moon's first light, it was 43 minutes long."

3. **"And Zacuto's table cannot be misread in Olson's way, because it prints the beginning and the end outright."** The table heads its first time only "hore / minut"; only the second is named, "finis eclipsis" (`second/zacuto/zacuto-table-upper.jpg`). `report-search.md` line 27 says "That the first time is the beginning is my inference", and your fold says that in six rows it is the middle. Put: "…because it prints the end outright ('finis eclipsis'), and the end is what he timed; its first time is headed only 'hours, minutes'."

4. **"From the row printed as 1514 on, the first time is the middle of the eclipse and not its beginning: the gap to the printed end is a half-length."** True of three rows of six (`reckon.out` lines 55–60; `stats.out` line 10 has the lengths within 15 minutes in 13 of 16).

   | row as printed | gap to printed end | sky's half-length | mended length error |
   |---|---|---|---|
   | 1514 | 1 h 43 | 1 h 40 | +6 |
   | 1515 | 1 h 42 | 1 h 43 | −1 |
   | 1516 | 2 h 30 | 1 h 40 | +99 |
   | 1519 | 0 h 58 | 1 h 47 | −99 |
   | 1522 | 0 h 42 | 1 h 44 | −125 |
   | 1523 | 1 h 44 | 1 h 43 | +2 |

   Put: "In three of the six (printed 1514, 1515, 1523) the gap to the printed end is a half-length, and those are the three whose first time is Regiomontanus's middle less one hour. In 1516, 1519 and 1522 the gap (2 h 30, 0 h 58, 0 h 42) is neither a length nor a half-length; my rule takes the first time for the middle there too, and the mended lengths are 99, 99 and 125 minutes out."

5. **"sank five of the eight lines that failed."** Four (lines 3, 7, 9, 10). Line 5 fails mended as well: "25.3 over 16" (`score-2.md` line 13). Put: "sank four of the eight; a fifth (Zacuto's middle error under 20 minutes) fails mended or not; a sixth failed by a hair; two were about what a search would find."

6. **"on that night the method could do no better than that, however well the eclipse was timed."** Your fold contradicts it.
   - With the end timed right, Cordova gives 5 h 27 less 36 = 4 h 51 (7 minutes off) and Lisbon 5 h 14 less 36 = 4 h 38 (6 off the other way) (`jamaica.out` lines 2, 8, 9).
   - The end he timed was 25 late, not 22 (`score.json` line 13).
   - Put: "A forecast 22 minutes late puts 5.6 degrees, about 320 sea miles, into the answer (the end, which he timed, was 25 late); that night the Calendar's table of places happened to take most of it back."

7. **"Every printed number used here was read twice"**. Not all were.
   - The three numbers of the table of places were read once (`tabula.json`: "read once, by no second reader"); they carry "7 hours 11 to 7 hours 16" and "5 hours 12".
   - The twelve Venice boxes were read once ("I looked at").
   - The 744 "numbers" are cells: 60 are the words Sun or Moon, and 25 boxes and rows are Sun eclipses you do not use (`compare_readings.py`).
   - Put: "Every number of the eclipse boxes and rows was read twice … agree in all 744 cells. The table of places, the Latin and the Venice edition I read alone."

8. **"the shadow reached 1.10 of the Moon's width past its far edge"**. The size (`skylib.py` line 45) is counted from the edge deepest in the shadow. Put: "the shadow's edge lay a tenth of the Moon's width beyond the Moon's outer edge (a size of 1.10)".

9. **"since the day was twelve days from the equinox"**. `ephem/sun/answer.txt` line 42 has right ascension 350.57° and declination −4.08° at 18 h UT, gaining 0.39° a day: ten days. No file has twelve. Put "ten days".

10. **"the eclipse of 14 September 1494, which Columbus also timed"**. Pickering, your source, argues he did not (r13 near line 337: "Why are there no actual observations in any of these reports?"). Put: "from which Columbus also reported a distance (Pickering holds he did not observe it)". Also "Pickering's; For" should be "Pickering's. For".

11. **"The Calendar does not say which hours it prints, as far as I read it"**. The machine-read text you quote "Subtrahe…" from says a few lines on (OCR line 9383, my mending): "Et hactenus quidem omnia de horis aequinoctialibus quas vulgo aequales vocant accipienda sunt". Put: "The Calendar says its hours are equal hours from noon, as against the old unequal hours; it does not say whether its noon is the sundial's." Your "even hours" will be taken for these "equal hours"; say once that you mean a clock's evened noon.

12. **Title and bold: "Columbus's almanac…", "The almanac was not to blame … for that almanac this was an ordinary night"; and "the two books he is said to have carried".**
    - Which book is unsettled (your fold). Morison's extract says "Having a Regiomontanus Ephemerides with him" (r15), and you read one box of that book.
    - Your sums give the almanac 25 of the 151 minutes.
    - Your sealed line 4 defined "usual" as the middle half and came out no (`score-2.md` line 12); 25 of the other 39 are nearer.
    - Put: "The almanac was little to blame: some 25 of the 151 minutes. Both books said to be his had the eclipse 22 or 23 minutes late, and in Regiomontanus's Calendar that was not unusual: fourteen of the other thirty-nine forecasts were further out." Name the Calendar as Thacher's choice and the Ephemerides as Morison's.

13. **"in the six where the two books part by more than a quarter of an hour, Regiomontanus is the nearer … in five"**. This is counted after your mending; by the letter the books are within 20 minutes in 4 of 14 (`stats.out` line 8). Add "once its rows are mended by a rule of mine".

14. **"a rule that I wrote down before reckoning any of these nights"**. `rule-zacuto.md` line 1: "before any modern time but that of 1504". Add "but that of 1504".

15. **"The Calendar's Latin instructions and its table of places were read by me alone, once"**. `calendar-words.json` line 5 says the "Subtrahe" sentence is from machine-read text, "the page picture was not read". Say so.

16. **"would be 18 minutes late, like its neighbours"**. The neighbours are 2 early, 9 late, 19 early, 1 early, 22 early (`reckon.out` lines 33–38). Put: "an ordinary error for the book (its other October boxes are 14, 16, 17 and 68 late)".

17. **"An eclipse of the Moon was the one signal"**. The saved de Grijs paper (p. 7) quotes Vespucci claiming a longitude in 1499 "by the eclipses and conjunctions of the Moon with the planets"; Pickering says "the only reliable way" (r13 line 243). Put "the one sure signal".

18. **"…is in a book of 2000 by José Chabás and Bernard Goldstein"**. Add in the open text that you know it only from a search service's extracts (`report-search-2.md` line 30), as you do for Gislén and Olson.

19. **"lost a first digit (2 for 20, 2 for 12)"**. In 20 the lost digit is the second. Put "lost a digit".

## (2) OFFERED CHANGES, CHECKS NOT MADE, CONSEQUENCES NOT DRAWN

1. **The errors follow the season; you do not say so.** This is my own count from `reckon.json`, made after seeing, without 1520, with the Sun's place taken from the day of the year.
   - September to March: 26 boxes, mean 18 late, 23 of them late.
   - April to August: 13 boxes, mean 8.5 early, 4 late.
   - The six January and February boxes are 20, 19, 32, 24, 2 and 22 late, so for a winter eclipse 22 is the book's usual. This bears "not unusual" better than the middle half does.
   - A yearly term fits at −17 minutes (give or take 3.8).
   - Your sundial line keeps its slope with that term added (1.15, give or take 0.42). It cannot be told from an error of the tables that has the equation of time's own shape (with a half-yearly term added the slope is −1.4, give or take 11). State that condition.

2. **1530.** 12 h 12 after noon of the 6th is twelve minutes past midnight, so the box names the civil day of its middle. Of 21 boxes whose printed middle falls after midnight, the other 20 name the day before.

3. **The three rows at exactly one hour** may be Regiomontanus's figures carried by a round hour. Then they are not a second reckoning, and three of your "ten of sixteen within a quarter of an hour" are copies.

4. **Chabás and Goldstein's example** (`report-search-2.md` line 33) reads the fault the other way: first time the beginning, end short by a half-duration. Your sky says the first time is the middle. "What the sky adds is small" could say that it differs.

5. **Kayserling's "exactly agrees"** is not borne out. Your sum with Zacuto's end gives 5 h 43 to 5 h 45.

6. **Thacher blamed the table for 1494** (r07 lines 17206–17207): "an error of 18° 25', which arose from his table of eclipses". The bold sentence has an opponent in print.

7. **The guess about the night.**
   - Kayserling's "nightfall" is in print.
   - The Calendar itself calls hours from sunset hours "a principio noctis" (OCR about lines 9378–9379), which speaks against the guess.
   - A night 36 minutes late needs the Sun about 9° down (my rough sum).

8. **Checks the files allow:**
   - Meridians: Pickering's note 16 (r13 line 585) has Nuremberg 11° 5′ E and St Ann's Bay 77° 12′ W as yours, Cádiz 6° 16′ (yours 6° 18′).
   - Regiomontanus's years: 1436–1476 is in `books/calendar00regi/metadata.json`.
   - 29 January 1514 and 19 January 1515: no sky was fetched (`reckon_all.py` line 21 returns nothing when the folder is missing). r04 shows no eclipse then, so say "by NASA's catalogue".
   - 6 October 1530 against r04: 22:49:14, size 1.4771, length 209.9 (yours 1.486, 210.9).
   - The table of places against the Venice edition, which has it in modern numerals (leaf not saved).
   - Zacuto's hours: 0.67, give or take 0.59 (`hours-kind.out` line 3) is not reported, and "The hours here are a sundial's" covers Zacuto untested.
   - Two more boxes are borne out in other copies: Pickering's note 17 (Augsburg 1489: 19 h 45, half 1 h 48) and the searcher's Yale leaf for 1504.
   - The whole darkening: NASA has 47.6 minutes, you 50. Say "by my reckoning".
   - "Made for Salamanca": Vespucci's letter in de Grijs p. 7 bears it.

9. **1483** is 68 late where the next is 41. With hours 13 for 14 it would be 8 late, the same kind of guess as for 1520.

10. **Wording.**
    - "nearly four hours early" is 3 h 42.
    - "a third reader of 1482" is a second edition read by you alone.
    - "39 boxes (all but that of 1520)" also leaves out 1530.
    - "on the whole … nine" is the median of 40 or the mean of 39 (the mean of 40 is 3.4); "a quarter of an hour … six" are means (the medians are 23 and 12). Name the measure.
    - "Königsberg" needs "in Franconia".
    - "Cadiz" is twice without its accent in the ways table.
    - "Two and a half hours" is both his error and his hour in one section.
    - 25 + 36 − 17 reads as 44, not 43: say the parts are rounded.
    - "Most of the rest is Columbus's own hour": 36 is more than the almanac's 25.
    - "between 5 hours 12 and 5 hours 45" is the range of twelve ways tried (Saragossa, 1 h 06 in the table, gives 5 h 46 to 5 h 48).
    - "His note ends '(vide almanach'": a line on the pole's height follows (r07 lines 32214–32215).
    - "by the magazine's own index": it is the archive's catalogue title; the index was not opened.
    - "the link is my inference": the second searcher drew it first (`report-search-2.md` line 36).
    - "I had thought the almanac might be nearer than a quarter of an hour": you gave that 0.3.
    - "misprints": whether the printer's or the reckoner's is not known.
    - The third not-found item was sought only inside Olson's article (`brief-search-2.md` part E).

11. `calendar-words.json` has "alibi" where the page prints "aliubi" (file only, not on the page).

12. `shots/p-03.png` (12:05) shows an older sentence ("thirty are earlier or nearer the sky") than the html of 12:06.

13. The Zacuto rule has no posted fingerprint; "before" rests on file times (11:43 against 11:45).

14. Gislén's title begins "Longitudes": his unread paper is the likeliest place for the table of places too.

## (3) WHAT I RECOUNTED

From `reckon.json`, by my own short commands:

- **Calendar counts.** 41 boxes, 40 with a sky. Median size 17.8; exactly 20 within 18 minutes; 34 within 30. Median signed +9.0; mean +3.4, or +9.2 without 1520. 27 late. Nine later than 1504 and fourteen larger in size (25 nearer), both lists by name.
- **Lengths and kinds.** 37 of 40 lengths within 15 minutes (not: 1490, 1518, 1527). 32 whole and 9 part; the kind is right in 40.
- **Page against files.** The 41 entries of `FIG` and both tables of the page match `reckon.json` cell for cell. `reckon.json` matches `transcription-agreed.json` for all 41 boxes and 16 rows.
- **Zacuto.** Median 25.3; 8 within 25; 11 within 30; mean +14.6 against +6.1; 10 within 15 of each other, the other six 31 to 61.5; Regiomontanus nearer in 5 of those 6; weekday 14 and 16; digits −0.6 to +2.7.
- **Cádiz fold.** All twenty ways recomputed by hand from 13 h 36, 1 h 46, 14 h 13, the three shifts and 17:58; all agree. The sum is 24.9 + 35.7 − 17.5 = 43.2.
- **Fingerprints.** Both sheets hash to their seals.
- **Pictures.**
  - Table of places: Lysibona m 1 40, Toletum m 1 24, Corduba m 1 27, at the size the tool gives; the OCR has "1 2A38" for Corduba. "m" is "minui debet" (OCR line 8250; `looks/cal46.jpg` last lines).
  - The Latin of the middle and of the half-length is as you wrote it.
  - Venice leaves 42 and 43: all twelve boxes equal leaves 36 and 37 of the agreed reading.
  - Also seen and agreeing: first-edition leaves 30, 33, 36, 37, both Zacuto pictures and the Ephemerides box.

## (4) WHAT I DID NOT CHECK

- No eclipse was reckoned afresh; of `ephem*/` I opened only one row of `ephem/sun/answer.txt`, and I ran no program of yours.
- First-edition leaves 28, 29, 31, 32, 34 and 35 were not looked at.
- I could not enlarge the table of places, so the looped 4 against the z-shaped 2 rests on reading size and the OCR.
- "De horis temporalibus" I have only from the OCR; its page picture is not among the files.
- Not available or not read: Olson, Gislén's text, Steele, Zinner, Chabás and Goldstein, Morison, West and Kling; de Grijs beyond pp. 5–8, so his "82" is unchecked.
- No longitude was checked against an outside source.
- Not opened: `expectations-reader.md`, `score.py`, `score2.py`, `make_mine.py`, `make_inprint.py`, `make_text.py`, `small.py`, the fetch scripts, `ia-search/`, `transcription-mine.json`, `reckon-mine.*`, `check-nasa.json`, `hours-kind.json`, most search JSON files, shots 4 to 12. `page-template.html` I only searched.
- The page's script was not run.

## (5) WHAT STOOD BEFORE ME AT THE START

- Your message naming the brief.
- The harness's standing instructions (a read-only file-search agent), an environment note, lists of skills and deferred tools, and a git attribution reminder; none was used.
- No notes or rules of yours beyond the brief and the reader-rules it names, no memory file, and no index of files.
- By my own listing I saw the file names. I printed `board-1.txt`, `board-2.txt`, `board-3.txt` and `after-readers.txt`; `board-3.txt` says a hard reader goes to the draft and gives the fingerprint of `expectations-reader.md`. I did not open `expectations-reader.md` or `seal-reader.sha256`.
