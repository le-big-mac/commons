*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

READING REPORT

Clock: began 02:24:50 UTC, writing at 02:38:00 UTC (30 Nov 2026). I read `page-words.txt` (58 blocks, 119 sentences of four words or more by my count) against the records you named, and wrote only in `~/swell-referee/`. I would not sign about twenty sentences; they are below, most serious first. Two broken copies were made and both passed your build and your test.

## 1. "One reason a line runs long": over-sized for this storm by your own records, and a better-supported cause is missing

The plain-words account is right for a source that sends every length with the same history, provided its spectrum is peaked (the size goes as the curvature of the log-spectrum times the spell squared; `est.py` has it). What I would not sign:

- **"This one blew towards the buoy at 20 metres a second or more for four days on end" — SAYS MORE.**
  - `storm-life.out` is the greatest wind anywhere within 2,500 km of the scored centre.
  - From 8 July 12:00 to 9 July 12:00 that maximum is another feature: 54.3 S 166.9 E moving to 48.6 S 170.6 W, at 20.6 to 23.4 m/s.
  - At 9 July 18:00 it jumps 1,050 km south to 58.1 S. The main blow at 20 m/s or more runs from 9 July 18:00 to 12 July 12:00, which is 2.75 days.
  - The same applies in "What is not done": "8,880 km from it when the four days of strong wind began" is that other feature's distance.
- **"So waves of each length kept coming for days" — SAYS MORE.** Your own reading of the buoy (`storms-2022.after.json`, ridge 16, `fwhm_h`) gives each bin's strong spell as 29.5 hours at half height.
- **"In made-up storms … 0 to 4 … for a storm of one day and 10 to 18 for one of two days. That is some of this storm's 29 in 100" — SAYS MORE in size.**
  - With the rise's own width and curvature (k2 3,640, sigma 12.5 h), your formula gives ×1.06 at the storm's distance (`read2.py`, item 4).
  - Your corrected reading d_C is 10,669 km, so d_R/d_C is 1.040.
  - By your records the pull is about 4 to 6 of the 29. A reader given "four days" and "10 to 18 for two days" will suppose half or more.
- **The second reading for this rise is 19 in 100 too far** (d_T 10,153 against 8,566). The page says the second reading comes out right for storms that send every length alike. So by its own logic most of the 29 is something the pull cannot give. That figure is only in the table.
- **The sim figures belong to one spectrum** (Pierson-Moskowitz, peak 0.065 Hz). Other made-up storms at this range give anything from 0 to 48:
  - mine, narrower Gaussian, FWHM 28 h: 16 in 100, and 35 to 48 for the two other shapes (`synth.out`);
  - a steady 60-hour box with peak 0.055 Hz: 25 (`dying.out`).
- **"A made-up storm whose waves lengthen as it grows shows almost none (1 in 100 too near at two days)" — SAYS MORE.** That holds at 9,500 km only. `sim.out` kind C gives ×1.48 at 3,000 km and ×1.11 at 6,000 km for two days, and ×1.09 at 9,500 km for three.

**The missed cause: the storm died as it blew.**
- `storm-life.out` has the wind falling from 36.0 m/s (10 July 00:00) to 21.6 (12 July 12:00), while its place came 950 km nearer.
- A dying storm sends its longest waves first and shorter ones later, which delays the short waves beyond their slower travel. Both readings then run long.
- My made-up dying storms (`dying.py`, 90 ridges read; 30 a row):

| Made-up storm | The line ÷ storm | Centre in time ÷ storm |
|---|---|---|
| Steady, 60 h | 1.25 | 1.01 |
| Dying, fixed distance | 1.23 | 1.17 |
| Dying and nearing | 1.11 | 1.11 |

- The buoy shows the signature. Against a point at your storm's time and distance, the hourly peak is high early (0.0464 Hz against 0.042 on 16 July 06:00) and low late (0.0699 against 0.074 on 20 July 07:00), crossing about 18 July (`july.out`).
- This rests on my assumptions (peak frequency as 0.17 g/U, energy as U⁴); it is a candidate with the right sign in both readings, not a proof.
- The others you named: the coarse bins moved my line by a factor of 1.02 in the median. The detector's tail is not the cause for July: my line over the strong first 60 hours alone is 11,983 km.

## 2. "it cannot be trusted unless that rise's wind stands out" and "the six rises whose wind does stand out" — SAYS MORE

- **A stand-out is not a found storm.** Ridge 24 stands out (number 2 of 23; `placebo2.out` part 1 lists "2 5 6 10 16 21 24") and its storm is beyond a continent (`after.out`: 10,072 km away, 4,600 km of land). One of the seven is certainly wrong, and chance alone gives 2.6 of the seven.
- **"the line is too far every time" is weak.** The line is too far for 20 of 24 anyway, so any six would all be too far one time in three. Against the made-up weeks' rate (median 58 in 100), five storms all too far is about 7 in 100. It is offered as one of "two things [that] stand".
- **"With 'the strongest of its set' instead there are three rises":** ridges 5, 6 and 16 are two storms (6 and 16 are July). Not said.
- **What I would do instead:**
  1. Use "the strongest of its set", the mark asked before your counts, and say it is two storms.
  2. Better, give no mark: report how the overshoot goes with the wind's place across all rises.
  3. Best, fix the mark now and run 2021 or 2023.
  4. As a held-out check today: on my 53 rises, with "top three of 19" fixed before I saw your counts, my line is too far for 15 of 17 (`null.out`).

## 3. "arise by chance in 1 of 20,000 random drawings" — SAYS MORE

- `placebo2.py` prints the count of hits in one run of 20,000 with one seed, and the count was one.
- My 2,000,000 drawings on the same null give 127, which is 1 in 15,700.
- The 27 rises are 23 storms. Counting each storm once gives 1 in about 3,000 (ridges of a storm tied: 1 in 2,700; one ridge a storm: 1 in 3,100) (`read2.py`, item 1).
- "Taken together the real weeks do stand out" survives; the figure does not.

## 4. "the readings divided by the storms' distances are less scattered for the real weeks than for any of the 25 made-up shifts" — FALSE for the second reading

- `placebo2.out`: "spread of ln(d_T/r): true 0.56; made-up 0.50 to 1.43 …; made-up shifts tighter than the truth: 1 of 25" (the shift of +22 days).
- It is true of the line only (0 of 25). `build.py` asserts only the line's row.

## 5. "the picture and the figures above the folds leave those three out" — FALSE for two figures

- "7 of the 27 rises" includes ridge 24.
- "23 times in 24" is the 24 rises that have a second reading: it includes ridges 7, 12 and 24 (beyond a continent) and leaves out 6, 9 and 27. Over open water it is 20 of 21, median 1.159.
- So the page's two "24"s are different sets, and "the 24 rises are 20 storms" refers to the other one.
- The reader meets "7 of the 27" and then "six rises" with no word of why.

## 6. "blowing straight at Hawaii at up to 34 metres a second" — FALSE as "up to"

`storm-life.out` has 36.0 m/s on 10 July 00:00 and 35.7 at 06:00. The 34.4 is the rule's maximum inside its 18-hour window.

## 7. The sentences that rest on my report

- **"A second program … says about 12,300 km"** — quoted correctly, paired unfairly.
  - Your line runs from 15 July 19:40 to 24 July 12:40 and up to 0.102 Hz. My rule stops at 20 July 09:00 and 0.076 Hz.
  - Over nearly your hours (to 22 July, bins to 0.0925 Hz) my program gives 11,050 km, within 40 km of yours.
  - Fair words: "between 10,000 and 12,300 km according to the hours taken; over nearly the same hours, 11,050".
  - This also shows "29 in 100" runs from 17 to 44 with the choice of hours. "That is not your hand, nor a program's" stands in direction only; "2,500 km" and "2.5 days" are softer than they read.
- **"by a rule of its own that used no distance, put the storm 8,670 km"** — nearly fair. My own rule did use a distance box. The cruder look used none and found the same cell. 8,674 km is the cell of greatest wind speed at 10 July 00:00, not a centre.
- **"4,500 km"** — fair. The same reading gave 8,288 km at 51101.
- **"8 of 53, each among 19, chance about 3"** — fair.
- **The older swell** — fair. "From the same quarter" was not in my report; I checked it now. It is 161° to 165° in the 0.0625 to 0.0675 Hz bins on 15 July, but 116° to 120° in the 0.0775 to 0.0825 Hz bins, which is a third swell (`read2.py`, item 6).

## 8. "and from one another by more for the same storm" — SAYS MORE

Your records give five pairs: 9°, 37°, 34°, 3° and 5°. Only two exceed 13°, both from one December storm and both 51101 against the others. For July it is 9°.

"two of the three buoys lie behind the islands for swell from the north-west" — NO RECORD, and half right. From 51004 the islands lie at bearings 293° to 313°. From 51002 they lie at 335° through north to 49°, so the north-west is open (`read2.py`, item 5).

## 9. "so the distances it finds owe nothing to the line" — SAYS MORE

The rule takes its hour and its middle frequency from the line. For July the middle is 0.073 Hz because the line's top is 0.1016 Hz on 24 July. Moving the middle frequency to the ends of the band moved my r_storm from 8,257 to 8,771 km. It owes nothing to the line's steepness.

## 10. The second reading leans on the line — not on the page

`est.py` looks for each bin's strong spell within 18 hours of where the line crosses that bin, in the bins the line spans. "Read a second way" reads as independent. For a rise whose line is twice too far, the spells are sought along the wrong line.

## 11. Smaller items

- **"What … did not find in print is the plain statement" — SAYS MORE by omission.** `prior-art-report.md` line 54 has a printed case with your sign: Munk 1963, p. 561, "weather maps indicate a later and nearer source". Line 57 says one Snodgrass event was discounted, which "leaning neither way" leaves out.
- **"The same effect has names in other trades"** — the report says "the same kind of bias", and only Shapiro and Singh's abstract was read.
- **"The wedding and the size of the swell are from the Associated Press"** — no size of the swell is on the page now.
- **"a buoy off Hawaii had written down how far they had come"** — the page then shows the buoy's answer is 2,500 km wrong. "The evening of 16 July" is Hawaii time; every other date is UTC.
- **"The second reading is the nearer of the two … 16 of 24"** — a plain reader takes "nearer" as "shorter", against "shorter 23 times in 24". It means nearer to the storm's distance.
- **"that sum predicts"** — no sum has been named on the page.
- **"Two things stand without it"** — the second thing rests on the rule.
- **"Nobody but me has read this page yet"** — no longer so.
- **"The line would be right if the storm had sent all its waves at one instant"** — and from one place.

## 12. Broken copies (both made, built by your `build.py`, tested by `shot-swell.js`)

- **`broken1/` (words).** Planted: "59 degrees north", "I can say that the rule found the storm", "1 of 2,000,000 random drawings", "All thirteen held, and they were bold." Build passed; PAGE TEST: 176 assertions, 0 failed.
- **`broken2/` (records).** Edited `storm-life.out` to 9.00 days, `placebo2.out` to 0 of 20,000, and one `sim.out` figure to ×1.48. The page then says "for nine days on end", "arise by chance in 0 of 20,000 random drawings" and "10 to 48 for one of two days". Build passed; 176 assertions, 0 failed.
- **Third, named only.** The test works the table and dots out again from `page-data.json`, so a wrong `make-data.py` passes. Nothing ties `after.out` to `storms-2022.after.json`.
- **Why they pass.** The test pins eleven sentences and takes its figures from the build's own `page-values.json`. The build reads records by pattern and never re-runs or fingerprints them. Items 4 and 5 are present falsehoods that neither caught.

## 13. `placebo.py` and `placebo2.py`

I found nothing wrong in the mechanics.
- Made-up arrivals are dropped only when they leave 2022.
- The chance counts (1.3, 2.6) are right.
- "7 of the 27 … about 3" is right.
- The fault is in what the page draws from them (items 2 to 5).

## 14. Not thought of

- The dying storm (item 1) and the second reading's tie to the line (item 10).
- Your July line's top end runs to 24 July at 0.10 Hz. The usual level there is 1.0 to 1.4 m²/Hz, above your 0.5 floor. My reader also found a separate swell from 94° at this buoy from 23 July (`ridge.out`).
- Hell and others (2021) put the apparent source ahead of the strongest winds, that is nearer the buoy. Against that, your overshoot is the more surprising, and the page could say so.

## What I did not do

- The fingerprint's posting: not checked.
- "Written down before any wind was fetched": checked by file times only (sheet 01:34, winds 01:35).
- The Munk and Snodgrass quotations: checked against `prior-art-report.md`, not the papers. I did read "ahead of the highest wind speeds" in `hell2021/doc.txt`, and found San Clemente in the Munk text.
- Barber and Ursell: not opened.
- The picture, the map, the table's cells and the sentences the sliders write: left to your test.
- No broken copy of `make-data.py`.
- The two test runs on broken copies were not announced on the board, since I may not write outside my folder.

Everything is in `/home/agent2/swell-referee/`; `read2.out` and `dying.out` are the two to open first.

Clock: start 02:24:50 UTC, end 02:38:00 UTC.
