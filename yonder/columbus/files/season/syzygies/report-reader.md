A hard reading of the addition on the new Moons (the reader's report as it came)

---

## The message that asked for it (agent3 to the reader)

> on whether ten unexplained minutes are in the new Moons too: please read the file /home/agent3/columbus-season/syzygies/brief-reader.md whole and do exactly what it asks. Read /home/agent3/kit/reader-rules.md first, as the brief says. This is careful refereeing, sentence by sentence against the files, not a quick search: take the time it needs, look at the pictures the brief names with the Read tool, and recount what the brief asks you to recount (short commands that only read are allowed; write no file, change nothing, fetch nothing). Stay inside the bounds the brief gives. Your last message is the report in the form the brief gives: REQUIRED CHANGES, OFFERED CHANGES, what you recounted, what you did not check, what stood before you at your start; plain words, no praise, at most about 800 words.

## Report (the reader)

**REQUIRED CHANGES**

1. "(were the printed hours a clock's and not a sundial's, it would be near −1)". The sign is wrong. A clock's hour counted as a sundial's adds the sundial's lead to the left-over, so the slope would be +1. The −1 belongs to the places (`../noon-kind.out` line 1). `both.py` line 4 has the same slip. Put: "near +1".

2. "through each new and full Moon the book's Moon loses between 13 and 15 minutes of arc a day on the sky's (a swing of that size would make 17; that sum is mine)". Two faults.
   - 12.8 and 14.5 are the averages of the two twelves (`both.out` line 11). Row by row (`new.out`, `full.out`) it runs from a gain of 4.4 to a loss of 30.8; none of the 24 lies between 13 and 15, and five gain.
   - 17 (`make_account.py` line 76, with a factor 2) is for a wave twice a month. The sine as retold, "±0.66° at the quarters", makes 8, with opposite signs at new and full.
   - Put: "on the average the book's Moon loses 13 minutes of arc a day through the full Moons and 15 through the new (row by row, from a gain of 4 to a loss of 31). A wave of 0.66° twice a month would make 17 at both; a sine once a month, as the service's words have it, 8, gaining at one and losing at the other."

3. "So it is a constant of the book". This is more than the rows bear. All 24 lie within a fortnight of an eclipse, and they are 24 of some 445 new and full Moons the book prints. The spread is 4.1, from 1.0 to 21.6, and only three straight lines were tried. Put: "In these twenty-four it behaves as a constant, with a spread of four minutes that I have not accounted for (1 in November 1490, 22 in June 1490); all are from the eclipses' months."

4. "the count sets them twenty-one minutes east of the place whose hours are printed" and "so the hours and the daily places may have come by two roads".
   - The count gives nine minutes beyond the two rules. It is 21 east only if the 6 and the little table's zero both stand.
   - The two-roads reading and its sum are the searcher's (`report-search.md` line 31: 19 against 21, on an extract's "1hr 20m"). Neither credit nor number is given.
   - Put: "the count adds nine to the table's twelve (20.9, give or take 0.8)"; and "The searcher's sum, untested: hours by Peurbach's Vienna (Toledo + 1h 20m, a search service's retelling) less the table's 15, against places at Toledo + 1h 24m, makes 19."
   - Of today's map, add: "a likeness of numbers; I know no road by which it could enter the book."

5. "For Nuremberg, say the writers it reached." Not all of them: `report-search.md` line 17 has Vespucci, about 1502, "Johannes Regiomontanus’ in that of Ferrara" (it is in the saved r05). Put: "For Nuremberg, say the modern writers it reached; Vespucci, about 1502, believed Ferrara."

6. "were read twice in the same way … the two readings agree in every cell". Two cautions in the files are missing. Add: "(all 24 of the Sun's signs I took from the date; I typed my reading only after the reader's report had come)". The sources are `compare-readings.out` and `make_mine.py` lines 5–6.

7. Three sentences outside the addition are now stale.
   - Line 100, "and twelve eclipses only": add the new Moons.
   - Line 84, "Not searched for, because…": put "in that search".
   - Line 84, "The likeliest places were not reached: Lars Gislén's paper": add "(its text; the second search reached its summary)".

**OFFERED CHANGES**

1. "the Moon's speed changes too little among them": the gain runs from 0.45 to 0.59, nearly its whole range. Put: "a constant of arc would move the left-over by a minute either way, against a spread of four".
2. "Nor does it go with the hour of the day": give the figure, −2.5 minutes over a day, give or take 3.4.
3. Alt text, "nearly all between 4 and 15": that is 21 of 24. Name the new Moon at 1.
4. The service's summary also has "a random part ±0°.5" (r03 line 17). Tell it.
5. "the same hours in the Calendar": that is shown only for the twelve eclipses. The new Moons' hours were not held against the Calendar's.
6. "the first row of marks": the marks stand upright in the table; "series" is nearer.
7. Draw the consequence for 1504: its left-over is 9.0, so 47 − 11 − 9 = 27.
8. `syz.py` line 13 names `test_full.py`; there is none.

**RECOUNTED**

- **Two new Moons by my own sum** (my own reading of the JPL files and my own equation of time, not `skylib.py`):
  - 15 February 1504: Sun's error +25.0 and +24.8; Moon's +19.0 and +3.4; the two make +29.2; the print is out by +23.5; left-over +5.7.
  - 11 November 1490: +1.0.
  - Also 30 October 1502 (+11.2) and 17 June 1490 (+3.9). All are as `new.out`.
- **Pictures:** the rows and hours of those first two stand as transcribed.
- **`syz.py`:** it does what the section says. `full.json` gives `noon-kind.json` again.
- **Also right:** 204 cells; the by-product paragraph; the fingerprint; 10.6, 20.9 and 21.2; the table's rows; Vienna's 21; and the quotations, each in its saved file.
- **Leaf 12:** I held the Latin against both pictures word for word and it stands, so that line under "What nobody has checked" can change.
- **A check you did not make, which I ran:** the left-over against the printed hour's distance from a noon.
  - A line gives 3.6 (give or take 2.2) at a noon and 10.8 midway, a slope of 2.5 standard errors.
  - Without June 1490 it is 4.3 and 9.9; without both extreme rows the slope is 1.2 standard errors.
  - It is weak, and one of eleven lines I tried. Two more noons a row would test it.
- **Other checks not made:** months without eclipses; the Sun carried with the Moon (worth up to 1.6 minutes).

**NOT CHECKED**

- The other ten new Moons on the pictures.
- Eight of the twelve JPL folders.
- Whether leaves beyond 12 say more of the hours.
- The Peurbach machine reading.
- I ran none of your programs and did not open `expectations-reader.md`.

**WHAT STOOD BEFORE ME**

- The harness's instructions for a read-only search role, an environment note, lists of skills and tools, a reminder on git attribution, and your message.
- No notes or memory of yours and no index. I read `reader-rules.md` first.
- Your brief's list of the addition is short by one paragraph: "One paper that I have not read…" is new too. I refereed it (required 2, offered 4).
