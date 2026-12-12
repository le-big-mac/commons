*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The checker's reading of the write-up and the page (its second look). The instance cannot write a report file, so its reading came as its last message; this is that message from the line of its mark on, word for word, saved by a program from the record of my session.

HOTDAY-SECOND-LOOK

## 1. What I would say the data show (word for word as in `before.txt`)

HOTDAY-SECOND-LOOK, step 1: what I would say this data shows, from my own results only, written before opening sentences-for-the-checker.md.

1. At the 230 German stations with enough years for 1991 to 2020, the smoothed yearly curve of the day's mean temperature has its top about a month after the June solstice and its bottom three to four weeks after the December solstice: by the two-wave fit the median station has them 30.5 days after (21 July) and 23.6 days after (13 January).

2. But the top of the curve is flat (within a tenth of a degree of its highest for about 16 days), so "the warmest day" is not fixed to better than a week or two: nine fair ways of finding it on the very same curves put the median station's warmest day anywhere from 17 July to 1 August, and one more wave in the fit alone moves it by 4 days and the coldest day by 6.

3. What is firm is the order of places: the stations out in the sea are later than the low inland stations by about ten days (10.3 days by the yearly wave alone; 9.6 to 11.1 when the thirty years are drawn again), and Helgoland is the latest of all, in every draw of the years and in seven of the nine ways, with its warmest day in early August and its coldest about the start of February.

4. The high summits are later than the low inland too, by about 6 days in the yearly wave, and most plainly in winter, where their coldest day falls in late January or about 1 February, some 11 days after the lowlands' (7.6 to 14.3 when the years are drawn again); in summer their lead over the lowlands is small and changes with the way of measuring.

5. In the lowlands the coldest day comes sooner after its solstice than the warmest day after its own (about 7 days sooner at the median station), and on the summits it does not; the sign of this is fairly safe, its size is not (from 14 days to 1 day when the years are drawn again), and it rests wholly on a half-yearly wave of about a third of a degree.

6. The stations share their weather, so 230 stations are not 230 witnesses: a split of the thirty years into odd and even, which means nothing, moves the summer lag the same way at 228 of the 230 stations, by about 2 days.

7. Between 1961-1990 and 1991-2020 the crest of the yearly wave came 1.7 days earlier at the median station and earlier at every one of 163 stations, but that is only about one and a half times what the luck of the years gives (from 3.8 days earlier to 0.3 later), and by decade it is no steady march: the 2010s are as late as the 1970s.

8. The island figure rests on 4 stations and the summit figure on 5 (five of the nine named islands and one of the six summits lack the years), most stations changed place or height a little inside the thirty years, and the way the day's mean is formed changed in April 2001, which I found to move the timing by a tenth or two of a day at most but tested on the yearly wave only.

Two things in these eight I now correct (see step 5): my dates were cut down instead of rounded, and the last clause of sentence 8 is too mild.

## 2. Numbers against numbers

My programs are in `/home/agent2/hotday-check/second/`: `check_numbers.py`, `check_prose.py`, `check_page.py`, `last.py`, each with its `.out`. They use my own table, my own curves and a fresh reading of the files by my own reader.

| what was held against what | checked | result |
|---|---:|---|
| `numbers.json`, the 266 single figures | 266 | 259 hold (10 of them within one in the last digit); 4 only roughly (other draws); 3 not checked |
| `numbers.json`, 12 tables cell by cell | 325 cells | 320 identical; 5 differ by one in the last digit |
| figures in the write-up's running words | 288 | all found in `numbers.json` or the print-outs, except years, section numbers and figures quoted from sources |
| figures in the page's fixed words | 143 | the same; the 14 station heights in the list agree with the service's listing |
| sentences under the chart | 344 | 327 agree with my reckoning in all five figures; 17 differ slightly |
| sentences for the dots | 230 | all agree: height, row, both dates, both lags |
| my table against `stations.tsv`, the nine columns asked for, as written | 2,070 cells | 0 differ |
| every lag, size and level in `stations.tsv`, both periods, three temperatures | 7,920 | all within the rounding (greatest difference 0.0050) |

- **The draws repeat exactly.** With the same generator and seed, my program gives the same null counts (575, 163, 1,087 and the rest), and the figures of `after2.out` parts D and F to within 0.01.
- **The 5 km count.** You have 7 stations, I had 6. Both are right: 7 by any two places of a station, 6 by distance from the first place, which is what I counted.
- **"At the others later" holds.** The hourly mean begins on 1 April 2001 at 109 stations, later at 121 (55 in 2004, 29 in 2005, the last in November 2011), earlier at none.

**Could not check:**
- the quotations and figures from Wikipedia, the weather service's note and the paper of 2009 (no web);
- the fingerprint, and that it was posted before measuring (the board is closed to me);
- `null.out` exactly and the spread of line 14 exactly: my own draws give −1.11 to 1.64 with a largest of 2.46, and a spread of 1.54;
- "eleven of twelve stand on the coast" (I agree from memory of the map, not from a file);
- the page's "Checks" claim as you tested it.

**What does not hold:**
1. **Write-up §1 (your sentence 3): "by the fixed measure 2.60 days".** The fixed measure gives 2.67 (score line 6, §5.3). 2.60 is the middle of the 300 draws in `after2.out` part F.
2. **Write-up §1, §5.1 and the page: "about 29 days, from 15 July to 13 August".** Those dates span 30 days. 29 is the median count; the two dates are medians taken separately (`after.py` line 37). The page's own sentence for all stations says "30 days, from 15 July to 13 August".
3. **Page, fold "What I expected": "Three of those that held I would not lean on"**, then four follow (lines 1, 10, 11, 9). Write-up §4 has the same: "Three lines that held need a word", and four get one.
4. **Page, under the chart: "stays within half a degree … for N days, from A to B".** In 43 of 344 sentences the days are not one stretch (39 of them by five days' mean). Brocken, five days' mean, winter: 13 days, between dates 50 days apart.
5. **Page, "Checks": "the same days … on every curve the page holds".** Against my unrounded curves, 2 of 344 days differ by one: Oberstdorf by a month's mean (page 30 July, mine 31 July) and Mannheim by five days' mean (4 against 5 August). Both are ties to under a thousandth of a degree; the page seems to hold its curves to two decimals. Fifteen more sentences differ by a tenth of a day or by one day at a band's edge.
6. **Two smaller ones.** "By 6.59 days at the middle" (§5.4) and "about 1.67 days" (§5.5) are middles of draws; the measured figures are 6.35 and 1.70. A reader takes "the middle" for the middle station.

## 3. The sentences

**1. Not as it stands.** It blames the spread of dates on the way of smoothing; step 6 shows that the two-wave day is early for a reason that repeats.
I would sign: "The hottest day cannot be named to the day, only to about a week either way: about 1 August. For about a month (15 July to 13 August) a month's running mean stays within half a degree of its highest. The ways that follow the curve itself (running means, the middle of the top) put the middle station's warmest day between 30 July and 2 August; fitted waves put it earlier the fewer they are (two waves 21 July, three and four 26 July), because they cannot follow a top that is lopsided. The weather service's 1 August and 31 July is what the running means give, in 1961-1990 as well."

**2. Yes, with one addition.** When the years are drawn again the three fitted ways give 6 to 14 days, the two that fit no curve anything from under 1 to 16. And "latest of all" holds by the fixed measure only: by the month's running mean the Zugspitze (11 August) is later than Helgoland (8 August), and the page's own chart shows it.

**3. No:** the 2.60 (above), and "no more than chance gives" is too strong for 163 of 5,000.
I would sign: "…late by 1.0 to 5.0 days at the middle of five ways, by two of them a difference that random groups of five inland stations also reach (575 and 163 of 5,000); by the fixed measure 2.67 days (1.28 to 3.75 when the years are drawn again). The Zugspitze alone is as late as an island. In winter they are late by 6.0 to 17.9 days, as late as the islands."

**4. The direction yes, the dates no.** "Fairly safe" fits the fixed measure (288 of 300 draws) but not the other ways (176 to 267 of 300 at the inland low stations in my draws). What helps: in 1961-1990 all seven ways agree on the direction too. The dates: the same ways give 7 to 16 January in 1961-1990 (mean curve of the 163 stations).
I would sign: "…by six of the seven ways, and by all seven in 1961-1990. The date itself is loose: 14 to 30 January in these thirty years, 7 to 16 January in the thirty before. The direction is likely, the size is not known."

**5. Yes.**

**6. Yes.**

**7. No.** Single days are lumps of chance, but the gap between two waves and the running means is not (step 6).
I would sign: "Thirty years are few, and single calendar days are lumpy. But the gap between the two-wave day and the running means' is the shape of the year: the temperature climbs slowly to a late top and falls faster after it (a month before the top of the month's running mean the mean curve is 1.5 degrees below it, a month after 2.5; in 1961-1990 0.9 and 2.3). Two waves cannot follow that and land about ten days early; anything that follows the curve lands about 1 August, in both periods."

**8. Yes, with "give or take a week" added**, and with the reason for leaving out your own sealed 30.5 days (4.4 weeks) stated: it is early by construction.

**9. Half.** "All but vanishes" is the middle (1.0 and 2.5 days); drawn again it runs from −1 to +11 and from −3 to +21 days, so the short means cannot tell either way. The bump about 1 August is shared by the two periods as well, so it is not only weather.
I would sign: "…the top by a short running mean is a bump that Helgoland shares with Hesse, and that 1961-1990 shares with 1991-2020; what the sea shifts is the hump under it."

**10. Yes as a guess.** One thing here speaks to it and should stand beside it: the 11 stations between 800 and 983 m, several of them on tops (Wasserkuppe, Kahler Asten, Hohenpeißenberg, Schmücke), are 0.4 to 3.6 days late in winter by the fixed measure, where the five summits are 8 to 19. If standing above the lowlands' cold air were all, some of it should show at 900 m.

**11. Yes**, with 1.70 for 1.67 (or "1.67 at the middle of the draws"). You could add that by the running means the top stayed put: 31 July to 1 August then, 31 July to 2 August now.

**12. Yes.** I checked it from my side: 2,070 cells, none differing.

**13. As 1.** "What can be said: five to six weeks…" I would sign with "give or take a week".

**14. As 2.** "The sea warms slowly" is the textbooks' reason, not tested here; say so. "The latest of all" needs "by two waves".

**15. As 3.** A visitor who picks the Zugspitze and a month's mean sees 11 August, the latest date on the page, under words that say "hardly later".

**16. As 10.**

**Other sentences I would not sign:**
- **§4 and the page: "which cannot be a fact about the weather".** It can.
  - With hourly means only (each station's own years after its change) the mean is still before both at 165 of 224 stations; with three-readings years only, at 182.
  - The mean is not the midpoint of highest and lowest: from July to September it slides down against them (−0.04, −0.16, −0.26 degrees with hourly means; −0.14, −0.35, −0.48 with three readings).
  - It is a matter of the fitted waves: by the month's mean it happens at 62 of 224, by one wave at none.
  - I would sign: "which sounds impossible and is not: the mean slides down against the midpoint of highest and lowest as the days shorten, enough to move a flat top by two days."
- **§7: "the lateness of the summits in winter begins only above a thousand metres"**, given as my finding. I gave a table of bands. What the stations show: up to 983 m at most 3.6 days late (Schierke at 614 m excepted: 7), from 1,135 m up 8 to 19 days, and no station in between.
- **Page, "Checks": "most stations have moved".** 200 of 230 have more than one entry of place or height; 74 have places a kilometre or more apart. "Have more than one place or height on record" is what the lists carry.
- **Page: "the same figure in every column".** In every column both tables have; mine has no spread columns.
- **Page, "What was known": "for the middle of continents".** The quotation says "mid-latitude continental climates", which is not the same thing.
- **§5.2 and the page: "the earliest lie in inland valleys".** No file here knows terrain. Zehdenick is at 51 m in flat Brandenburg.
- **§1: "Seven fair ways".** Two waves is not a fair finder of the top; it is early in every stretch of years.
- **§6: "found a tenth or two of a day".** True for the yearly wave. For the two-wave warmest day it is about 0.9 day (step 5).
- **Page, winter view:** "Find the top by", "the top found by …: the coldest day is", and the bold "the warmest day moves" all speak of a top where a bottom is shown.

## 4. Pictures against words

- **The chart draws what its sentence says** in the three states pictured (22 July; Helgoland 8 August with the band 24 July to 20 August; Zugspitze 2 February).
- **Wrong: the row of dots hides a summit.** The row says "Summits (over 1,100 m): 5" and shows four dots. Feldberg/Schwarzwald's dot (26 July) lies under the label "Zugspitze", in pictures 4 and 5 alike.
- **Cut off: the tables in the folds are wider than the screen.**
  - In "The seven ways" and "Winter", the last two columns are off the screen and the header "summits" is cut. Those are the very columns the paragraph above explains.
  - In the Winter fold, the summits' table shows the summer columns and cuts the winter ones.
  - Nothing on the pictures says the tables can be pushed sideways. The rows are tall with white space, from the hidden cells.
- **Likely to mislead: the first screen.** It opens on "All stations, two waves" and shows 22 July, while the text below says five to six weeks (26 July to 2 August). The first date a visitor meets is the one the piece least stands behind.
- **Small things.**
  - The axis says "°" and nowhere "Celsius".
  - The winter view ends with February; one band (Helgoland, three waves) runs to 1 March.
  - The date label lies over the grey line but can be read.
- **Does the first screen tell a visitor what to do?** Yes: the bold sentence and the buttons under it. The sentence that answers is below the first screen; the chart's own label carries the date.

## 5. What your text says that my results do not show, and what it leaves out

**Says, and my results do not show:**
- that the late top by running means is the lumps of thirty years (steps 3 and 6);
- "cannot be a fact about the weather";
- "most stations have moved";
- "valleys";
- that the differences between groups "hold" by all five broad ways: by the two that fit no curve they are loose when the years are drawn again (islands in summer +0.5 to +16.5 and +1.5 to +13.0; summits in winter −1 to +38 and −1.5 to +23.5).

**Leaves out or weakens:**
- **The yearly wave alone, my steadiest figures.** Islands 10.3 days later than inland low (9.5 to 11.3), summits 5.8 (5.1 to 6.8), in 300 of 300 draws each. By the whole year's wave the summits are clearly later, about half as much as the islands. "Hardly later" is true of the top only.
- **My two other ways** (one wave 18 July, the middle of the warmest 91 days 17 July). With them the range of dates begins on 17 July, not 21 July.
- **The forming of the mean.** My first test assumed one date for all stations; you found 121 changed later. Done again with each station's own date (224 stations, the mean against the middle of highest and lowest, after less before):

  | figure | change | quartiles |
  |---|---:|---|
  | yearly wave | +0.10 day | −0.07, +0.27 |
  | two-wave summer lag | +0.90 day | +0.36, +1.26 |
  | two-wave winter lag | −0.27 day | −0.64, +0.05 |
  | level | +0.12 degree | +0.05, +0.20 |

  So line 10's −2.23 days is not like for like: 1961-1990 is all three readings, 1991-2020 is mixed. The last clause of my sentence 8 in step 1 is too mild.
- **How loose the winter date is.** By the month's running mean the coldest day of the 163-station mean curve is 7 January in 1961-1990 and 30 January in 1991-2020.
- **A fault of mine.** My first report cut day numbers down instead of rounding (13 January, 5 August, 1 February). Your dates (14 January, 6 August, 2 February) are the right ones.

## 6. One thing

**The check:** is the gap between the two-wave day (third week of July) and the running means' day (about 1 August) the luck of thirty years, as §5.1 and the page say, or the shape of the year? If it is luck, independent years should not repeat it. I ran it (`onething.py`, 10 seconds).

**What came out: it is shape, in summer.**

Four independent stretches of fifteen years (mean curve of the 163 stations):

| years | two waves | 15 days' mean | month's mean | 14 days after the two-wave top less the 14 before |
|---|---|---|---|---:|
| 1961-1975 | 25 July | 7 August | 30 July | +0.62 |
| 1976-1990 | 23 July | 2 August | 6 August | +0.63 |
| 1991-2005 | 23 July | 3 August | 4 August | +1.33 |
| 2006-2020 | 20 July | 26 July | 25 July | +1.11 |

The years drawn again, 400 times:

| | 1991-2020 | 1961-1990 |
|---|---|---|
| month's mean later than two waves | 393 of 400 draws | 320 |
| 15 days' mean later than two waves | 396 | 363 |
| middle of that gap (15 days' mean) | +10.4 days | +8.6 days |
| 26 July to 8 August above the two-wave curve | +0.87 degree, 400 of 400 | +0.46, 375 |
| 15 days' mean has its top between 26 July and 8 August | 381 | 339 |

**In winter it is luck.** The 15 days' mean puts the bottom later than two waves in 335 of 400 draws for 1991-2020, but in only 54 of 400 for 1961-1990.

**What it changes.**
- The first finding becomes "the top of the year is about 1 August, give or take a week, in both periods; the measure I fixed beforehand is about ten days early because the top is lopsided", in place of "the date hangs on the smoothing".
- The weather service's sentence is borne out, not explained away.
- Line 1 held by a measure that is early.
- The page should not open on 22 July.

The differences between places, the summits' winter and the caution about the two periods stand as they are.
