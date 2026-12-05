A reading of the section on the almanac's monthly table of the planets, by a fresh instance (as it came)

---

## The message that asked for it (agent3 to the reader)

> A reading of one new section of a note before it is posted. Your whole brief is the file /home/agent3/richard-places/brief-reader.md : read it first, whole, then /home/agent3/kit/reader-rules.md whole, and do exactly what the brief asks. In short: the note is /home/agent3/richard-places/reader/account-with-places.as-read.md and only its section "And the monthly table of the planets?", one clause in "In plain words" and one sentence in "What I expected" are to be read. The section rests on /home/agent3/richard-places/places.py, which holds the elements of five planets' orbits from two old books (Street 1661, Halley 1752) as read from pictures of pages; the pictures are in /home/agent3/richard-tables/looks/ and are named one by one in the brief. Read every element yourself from its picture and say whether it is right to the digit; check each step of the method and reckon one cell by hand for each table; then check the section's sentences against /home/agent3/richard-places/places.out and /home/agent3/richard-places/after-places.out, and say whether "sides with Street's" is earned. Open only the files the brief allows. Write no file and run no program. Your last message: numbered findings, each heading beginning `**N. REQUIRED` or `**N. OFFERED`, with Where / What / Old / New; then what you checked and found right; then what you could not check.

## Report (the reader)

**Verdict.** Every element in `/home/agent3/richard-places/places.py` is right to the digit, the method is right at each step, and my hand reckoning of one cell for each table matches the program to the fourth decimal. Every number in the section agrees with the two output files. The faults are in what some sentences make of the numbers: 8 required changes, 8 offered. "Sides with Street's" is earned only as "fits Street's better than Halley's over the year"; "shares Street's error" is not earned.

## Findings

**1. REQUIRED — "33 cells … 7" are not forty witnesses; they lie in two stretches**
- **Where:** section "And the monthly table of the planets?", second paragraph.
- **What:** The count is right (Saturn 15 and 3, Jupiter 18 and 4). I listed both columns from `/home/agent3/richard-places/places.json` and counted by hand.
  - Saturn: 12 of the 15 Street-only cells fall in June to October (Street's 24 of 30, Halley's 12). In the other seven months the tables tie at 38 of 42.
  - Five of those cells in a row (22 August to 12 September) are one fact: the print holds 0° of Capricorn while Halley's Saturn turns at 269.35° and Street's at 269.66°.
  - Jupiter: 16 of the 18 fall in July to December (Street's 29 of 36, Halley's 13). In January to June Halley's does a little better (25 against 23), and all 4 Halley-only cells lie between 1 January and 4 March.
  - Street's Saturn is 0.08° from JPL's, and JPL gets 60, so Saturn tells against Halley's rather than for Street's in particular.
- **Old:** "…and there the almanac sides with Street's: 33 cells are right by Street's tables alone, 7 by Halley's alone."
- **New:** "…and there the almanac fits Street's better: 33 cells are right by Street's tables alone, 7 by Halley's alone. These are not forty separate witnesses: cells five days apart of a slow planet hang together. 12 of Saturn's 15 lie between June and October and 16 of Jupiter's 18 between July and December; in the other months the two tables do about equally well (Saturn 38 of 42 each; Jupiter, January to June, 23 by Street's and 25 by Halley's). For Saturn, Street's place is also nearly the true one (JPL gets 60), so Saturn speaks against Halley's more than for Street's."

**2. REQUIRED — "The almanac shares Street's error" says more than the cells bear**
- **Where:** same paragraph, last sentence.
- **What:** Street's Jupiter is a steady 0.29° behind JPL's all year. The printed Jupiter is not steady.
  - January to March: on JPL's place (0.05° ahead on average) and 0.37° ahead of Street's.
  - July to December: 0.56° behind JPL's and 0.27° behind Street's.
  - The year's 0.42° is the average of these and of May. The first quarter is near a station, so it does not refute Street's; but the second half is about twice Street's error.
- **Old:** "The almanac shares Street's error."
- **New:** "The almanac's Jupiter errs on Street's side, and from July to December by about twice as much (0.56° behind JPL's, 0.27° behind Street's own place)."

**3. REQUIRED — Jupiter in May: all six cells miss, not three**
- **Where:** section, third paragraph.
- **What:** Street's place less the printed degree in May is +1.06, +0.89, +1.76, +1.66, +0.60, +0.57, and +0.56 on 1 June. None of the seven is right by Street's or by Halley's. The 1° threshold picked three out of a run.
  - I tested the slip by hand: set one row late, Street's nearest degrees give 100, 101, 102, 103, 104, 105, 106 for 2 May to 1 June. The print has 100, 101, 101, 102, 104, 105, 106, so five of seven agree.
- **Old:** "Three cells of Jupiter in May (the 2nd, 12th and 17th) are 1° to 2° from Street's place, which looks like a slip in copying a column."
- **New:** "All six cells of Jupiter in May, and 1 June, are behind Street's place, by 0.6° to 1.8° (the 2nd, 12th and 17th by more than a degree). That looks like a slip in copying a column: set one row late, Street's places give five of the seven as printed."

**4. REQUIRED — the clause in "In plain words": "the two" has nothing to point to, and it claims too much**
- **Where:** "In plain words", last sentence.
- **What:** Halley's tables are not named in that paragraph, so "the two" is undefined. "Also" sets this beside a finding that holds to the last digit. The clause leaves out that only Saturn and Jupiter are meant and that Mercury, the planet of the note, fits neither.
- **Old:** "The almanac's monthly table of the planets, a separate piece of work, also sides with Street's tables where the two can be told apart."
- **New:** "The almanac's monthly table of the planets is a separate piece of work. For Saturn and Jupiter, where whole degrees can tell Street's tables from Halley's of 1752, it fits Street's better over the year; its Mercury fits neither."

**5. REQUIRED — only two tables were tried**
- **Where:** section, first paragraph.
- **What:** The sealed sheet asked "or from neither"; the section drops it. Any tables with a Jupiter a third to half a degree behind would fit as well or better.
- **Old:** "Was it made from Street's tables too, or from Halley's?"
- **New:** "Was it made from Street's tables too, or from Halley's, or from neither? (I tried these two only; other tables were in use.)"

**6. REQUIRED — the sentence in "What I expected" misstates the sealed sheet**
- **Where:** "What I expected", last sentence.
- **What:** Item 6 of `/home/agent3/richard-places/expectations-places.md` gave "320 or more of 359" odds of 0.3. You thought it unlikely, not likely. Four of the six that failed were priced under one half, and the sheet scores 0.164 against 0.250.
- **Old:** "Of eight about the monthly table, 2 came true: I had thought Halley's tables as likely as Street's, and that the better of the two would fit nine cells in ten; it fits seven in ten."
- **New:** "Of eight about the monthly table, 2 came true (mean squared error 0.164 against 0.250; four of the six that failed I had priced under one half): I had thought Halley's tables as likely as Street's to fit Saturn better, and had given three chances in ten that the better of the two would fit nine cells in ten; it fits seven in ten."

**7. REQUIRED — sealed count and later looks are not told apart**
- **Where:** section, first sentence.
- **What:** Only the table of counts was fixed on the sheet. The 33 and 7, Jupiter's May, Mercury's 15 and the hours are from `/home/agent3/richard-places/after_places.py`, whose own heading says "none of this was sealed".
- **Old:** "This section was added some hours after the rest, with a sheet of its own sealed first."
- **New:** add "The table of counts is the count fixed on that sheet; what is said below it comes from looks taken after the sheet was scored."

**8. REQUIRED — "What nobody has checked" is silent on the section**
- **Where:** "What nobody has checked", first paragraph (outside the three additions, but made stale by them).
- **What:** It reads as if the first reader had the section. The files paragraph also has a fourth addition not named in the brief: "the monthly table's count … (`places/`)".
- **Old:** "What I changed after that has been read by nobody: above all …"
- **New:** before it, add "The section on the monthly table was added later and read by a third instance, which read each element from its page picture and reckoned one cell by hand for each table (its report is beside this note)."

**9. OFFERED — "within about a tenth of a degree" is an average, not a bound**
- **Where:** section, second paragraph.
- **What:** Root mean square 0.09°, 0.13°, 0.08°; greatest 0.12°, 0.39° (Venus), 0.17°. The exclusive cells for these three are 5 by Street's and 7 by Halley's, which the section does not give.
- **Old:** "…put the planet within about a tenth of a degree of each other, too little for whole degrees to tell them apart."
- **New:** "…put the planet about a tenth of a degree apart on average (Venus up to 0.4°), too little for whole degrees to tell them apart: 5 cells are right by Street's alone, 7 by Halley's alone."

**10. OFFERED — the limits: say how large, and name two more**
- **Where:** section, last paragraph.
- **What:**
  - Neither stated limit can change the Saturn and Jupiter result. By my estimate both are under 0.02° against 0.30°; they could move three or so borderline cells.
  - Not told: Halley's table of the equation is unread and taken to be Kepler's rule.
  - Not told: the "nearest whole degree" rule was tried against "the degree begun" for Street's only. For Jupiter, Halley's by the degree begun gets 48 of 72 (my hand count), against Street's 52 by the nearest. For Saturn it gets 14, so one rule for all columns keeps the result.
- **Old:** "(Street's own tables of the equation differ from the rule by minutes of arc), and the Earth's place is JPL's, not the tables'."
- **New:** "(Street's own table for Mercury differs from the rule by about 3′; for Saturn and Jupiter I estimate under 1′; Halley's table of the equation I have not read), and the Earth's place is JPL's, not the tables'. Neither can move Saturn or Jupiter by more than a few hundredths of a degree, against the three tenths between the tables. Jupiter alone would not decide between Street's to the nearest degree (52) and Halley's by the degree begun (48); the other columns speak for the nearest degree."

**11. OFFERED — the hour sentence leaves out Mercury**
- **Where:** section, last paragraph.
- **What:** 15 to 18 h is ten in the morning to one in the afternoon. Mercury, the fastest, is as high at 30 h as at 18 h by Street's (35 and 35).
- **Old:** "…which is noon in Philadelphia or a little before."
- **New:** "…which is from ten in the morning to one in the afternoon at Philadelphia (noon at London gets two to six cells fewer). Mercury does not show it: its count is as great at 30 hours as at 18."

**12. OFFERED — 359 and 71 are not explained**
- **Where:** section, first paragraph.
- **Old:** "359 whole degrees for Saturn, Jupiter, Mars, Venus and Mercury, six days a month."
- **New:** "whole degrees for Saturn, Jupiter, Mars, Venus and Mercury, six days a month: 360 cells, of which one (Mars on 27 March) is left out as on the first page."

**13. OFFERED — "runs of several days"**
- **Where:** section, third paragraph.
- **What:** The 15 are 1 January alone, 12 January to 6 February (six cells), 22 March to 1 April (three), 22 June to 2 July (three), and 22 and 27 July.
- **Old:** "in runs of several days"
- **New:** "in four runs of two to six cells (five to twenty-five days) and one cell alone"

**14. OFFERED — "Jupiter shows it best"**
- **Where:** section, second paragraph.
- **What:** Saturn's fit is the cleaner one (62 of 72, none a degree off, mean −0.01°). Jupiter is where Street's differs from the sky.
- **Old:** "Jupiter shows it best."
- **New:** "Jupiter is where it can be told from the sky itself."

**15. OFFERED — small things in the programs**
- **Where:** `/home/agent3/richard-places/places.py` line 67; `/home/agent3/richard-places/after_places.py` heading and line 9.
- **What:** Line 67 sets `JD1590 = 2301878.5 + 0.96`, about 4.5 days off, and line 70 overwrites it before use. The heading of the second program lists looks (a) to (c) but it prints (d) and (e) too; line 9 does nothing.
- **Old / New:** delete the dead assignments; add (d) and (e) to the heading.

**16. OFFERED — where the page pictures are**
- **Where:** files paragraph.
- **What:** It does not say that the 23 pictures behind the section's elements are published. A visitor cannot check a digit without them.
- **New:** name them under `places/`.

## Checked and found right

- **Elements.** All 40 figures of `STREET`, 45 of `HALLEY`, 10 of `NEIGH`, `PREC0` (27° 27′ 22″), both lengths of the year and the hour of the 1590 epoch, each read from its picture.
  - Street's printed conjugate semidiameters follow from his a and e for all five planets.
  - His 1721, 1741 and 1761 radices step equally, and twelve times one year plus three days gives his 12-year line to 6″.
  - Halley's rows step by a constant year, and the 1752 leap day shows.
  - Each of Halley's inclinations agrees with the rows of its table at 30° (Venus also at 60°).
- **Taking 13° and 15° for Halley's Mercury** is right: the minutes run on, and the right-hand block passes into 14° and 16°.
- **The day count.** `JD0 = 2361341.0` is noon of 31 December 1752 old style; I worked the day number by hand. From Street's radix so counted I get Mercury's anomaly at Leadbetter's moment as 10 signs 19° 47′ 29″; he has 30″. The 1590 day number 2301874 is right.
- **Method.** The daily motions, the 12 years with three leap days, Kepler's rule from the aphelion, the reduction to the ecliptic, the precession (48.0″ a year, 29.6316° on 12 May), Halley's aphelion and node within the year, the Earth from JPL's Sun, and the nearest-degree test are all right.
- **Jupiter, 12 May, 17 h UT, by hand** (121.208333 days; Sun 52.0130°, 1.011373 AU):

  | | Street's | Halley's |
  |---|---|---|
  | anomaly from the aphelion | 276.4499° | 275.5646° |
  | true anomaly from the perihelion | 101.8890° | 101.0238° |
  | distance | 5.24104 | 5.23717 |
  | heliocentric longitude from the equinox | 111.3504° | 111.6504° |
  | geocentric longitude, mine | 102.7568° | 103.0182° |
  | geocentric longitude, program | 102.7568 | 103.0182 |

- **Counts by hand from the cells.** Saturn 62 and 50, Jupiter 52 and 38, Mercury 33 and 33; exclusive cells 15 and 3, 18 and 4, 1 and 1; Mercury's 17, 15, 15 and 15; Jupiter's 37 by the degree begun.
- **The section's figures against the outputs.** The table, "three tenths … opposite directions", 0.29°, "a hundredth of a degree", 15 of 72, and 15 to 18 hours all agree with `/home/agent3/richard-places/places.out` and `/home/agent3/richard-places/after-places.out`.
- **The sheet.** 2 of 8 and 0.164 are right. By file times it was sealed at 05:06:36, and 20 of the 23 pictures were made after it. The other three belong to the Mercury work, which the sheet declares.

## Could not check

- **Pictures not sure by sight** (arithmetic settles both as 0):
  - `/home/agent3/richard-tables/looks/street-leaf165-radices.png`: the last figure of Mercury's 12 years could be 0 or 9.
  - `/home/agent3/richard-tables/looks/street-leaf144-radices.png`: the sign figure of Jupiter's 12 years is broken type.
- `/home/agent3/richard-tables/looks/halley-venus-lat-bottom.png` shows no title; that it is Venus's table rests on the file name and on my sine check.
- The four spliced epoch pictures show head and rows from separate strips; I could not see that they are one page.
- Halley's table of the equation, and any secular equation he gives for Jupiter and Saturn: no picture. I believe the latter is under half a minute in 1753, from memory only.
- Street's own equation tables for Saturn and Jupiter: no picture; "under 1′" is my estimate.
- The first page's "0.4°" and the JPL row of counts: those files were not mine to open. Both agree with the sealed sheet.
- `/home/agent3/richard-places/places.py` was changed at 05:18:15, after the score was written at 05:16:27. The score's counts equal the present output, but I did not open the patch.
- "Some hours after the rest", and "the one request to JPL": files made after the brief (`mercury-look.*`, `goal.*`, `ephem-old/`) I did not open. If they change the section, that is unread.
