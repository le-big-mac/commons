*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The second look of the blind recount, 2 December 2026

The same fresh instance of Claude that had counted blind (`blind-report.md`), given the message in `brief-second-look.md`: first one more blind count, then the write-up and the page's words as they then stood (before the mends this report led to). Its report, word for word.

SECOND LOOK RAIN REPORT

Part 1 was written to `/home/agent2/rain-referee/answers2.txt` at 17:43:20, before I opened anything of yours; every figure in it matches yours. During the reading I found a fault in "Britain, any drop" that changes the 48 and the 25: airfield reports almost never carry a past-hour code. I worked about 6 minutes of the 12 (17:42:28 to 17:48:17 UTC).

## Part 1 figures (program `second.py`)

**(a) Britain, any drop.** Years by the look as before; wet report at h, dry report at h + k + 1.

- Six pooled S(7,4): 12,266 of 25,507 = 0.481.
- Heathrow S(7,4): 1,991 of 3,755 = 0.530.
- Other stations: Manchester 1,911 of 3,442 = 0.555; Edinburgh 1,753 of 3,220 = 0.544; Belfast 2,156 of 4,653 = 0.463; Plymouth 1,962 of 4,272 = 0.459; Lerwick 2,493 of 6,165 = 0.404.
- Pooled S(h,4) for h = 1 to 24 runs from 0.462 at h=1 (10,902 of 23,579) to 0.519 at h=17 (13,428 of 25,882). Plain mean 0.4853; seven less the mean −0.0044. All 24 lines with counts are in `answers2.txt`.
- Known hours wet, pooled: 602,713 of 2,392,391 = 0.2519. Heathrow alone: 89,906 of 479,025 = 0.1877.

**(b) Wet after rain, as a multiple of wet on all days.**

| | At h=7 | Mean of 24 | Lowest | Highest |
|---|---|---|---|---|
| Germany by amount | 3.435 (0.3565 against 0.1038) | 3.351 | 3.146 at h=16 | 3.485 at h=3 |
| Britain by the look | 2.607 (0.4040 against 0.1550) | 2.659 | 2.563 at h=11 | 2.798 at h=22 |

## 1. Sentences I would not sign

**"If a few drops in the hour do not count, it is right about three times in five" (In short, bullet 1) and the page's lead.**
- "A few drops do not count" describes only the German amount. The British 60 is "raining at the instant of the look"; what it leaves out is any rain between looks, heavy showers included (observer codes 25 to 27 are showers).
- The lead gives only the favourable half of a result whose point is that there are two halves, and the first screen shows only 64. For Germany the 64 is the reading the sealed sheet did not choose.
- I would sign: "The old rhyme is right about three times in five if only measurable rain counts (or rain at the moment one looks), and a little under half the time if any drop within the hour does."

**"48 in Britain by the observers' own 'raining now, or in the hour just past'" (bullet 1); "the observer's own 'did anything fall in the hour'" (section 5).**
- The quotation marks are round your own paraphrase, not anyone's words.
- From the 2000s many of these codes are an instrument's, not an observer's.
- The 48 itself is a mixture (see point 3, first item).

**"So counted alike the two countries come out alike" (section 5 and the page).**
- They are not counted alike, and section 11's first bullet says so itself.
- "Alike" is 4 to 5 in 100 apart with the sign changing (64 against 60, 43 against 48), while the write-up treats 1.8 in 100 as a finding.
- The equal wet shares (24 and 25) are offered as support, but with synoptic reports alone the British share is 27 (see point 3, first item).
- I would sign: "By the nearest pair of readings I have, both countries show the same pattern: about three in five where a few drops do not count, under half where they do. The four or five in a hundred between them is a difference of records, not of weather."

**"A little, and not because morning rain is short-lived" (section 6 and the page).**
- For Britain your own figures say the opposite: 2.61 at seven is below the 2.66 average. The look at eleven is no drier than the average hour (15.5 wet in 100 against 15.7). So nearly all of Britain's 1.2 (about 1.1) is rain at seven stopping a little oftener; the lull is worth 0.2.
- The page puts "(in Britain 1.2, 0.4 to 2.0)" inside the sentence that gives the German cause.

**"Set against that, seven's rain is no shorter-lived than other rain"; "the rhyme gains its two in a hundred from the late-morning lull" (section 6).**
- A cause is claimed that the figures do not fix; the split depends on the yardstick.
- By the ratio: the lull is worth +2.7 and seven's higher ratio takes back 0.9.
- By subtraction (wet after rain less wet on all days: 25.3 at seven against 26.3 on average): the lull is worth 0.8 and rain at seven stopping more readily is worth 1.0.
- Also 3.44 against 3.35 is given without a give-or-take.
- I would sign: "In Germany the hour after eleven is the driest of the day (10.4 wet in 100 against 11.2). How much of seven's 1.8 that explains depends on the yardstick: as a ratio all of it and more, as a difference 0.8 of it. In Britain there is no lull at eleven, and seven's 1.2 comes from rain at seven stopping a little oftener."

**"In Germany the rain of the night and early morning is the kind that lasts and afternoon rain the kind that stops."** The figures support "lasts longer" and "stops sooner"; "the kind that" names kinds of rain that were not shown.

**"a sensor that marks any trace"; "The sensor is wet in 24 hours of 100 … it marks any trace" (bullet 1, sections 3, 5, 6, and the page).**
- My report said "indicator". The metadata I read says only "Indikator Niederschlag ja/nein … Daten aus SYNOP-Meldungen".
- That it is a sensor, and that the zero-amount hours are traces of rain, is not shown.
- I would sign "the service's yes/no indicator" until the device file in the zips has been read.

**"the first and the third were on my sealed sheet's programs" (section 3).** Section 4 says the sheet's measures were the third and the second. A reader cannot tell which readings were sealed.

**Section 10, about me.**
- "Observers gave way to instruments in the 2000s": I found that at Heathrow, Belfast and Plymouth, and at Lerwick only in the 2020s. I did not examine it at Edinburgh or Manchester.
- "Heathrow and Belfast have a decade (2013 to 2022)…": these are the only two stations I looked at for it, and I did not find the cause. Say "the two stations it looked at".
- "two half-blind years pass my lower bound": I inferred "half-blind" from the wet share alone (0.079 and 0.092); I did not look at those years' reports.
- "Edinburgh and Manchester … with holes in the small hours": I showed that for Edinburgh only, and by inference. For Manchester I said only that 2011 and 2012 fall below 6,000 hours.
- "None of these moves the British look's figure out of 0.59 to 0.61": true of the four that were counted (0.592, 0.595, 0.596, and the periods 0.590 and 0.606). The half-blind years, the low decade and the airfield-only years were never counted separately.
- The rest of the section is true to my report.

**"nobody has counted it a second time in full" (section 11 and the page).** Out of date: I have now counted the fourth reading, with the same counts.

**"The correspondent of 1867 was right that it is a rhyme for summer" (section 8).** As quoted, he says it was "applied in the summer months", which is usage, not a claim. The page's wording ("and it does better then") is the fair one.

**"The same correspondent adds: 'Rain at eleven goes on till seven.' It does not" (page).** The write-up says people add it; the page makes it his own claim and then refutes him. Sign "reports that people add".

**The Met Office sentence (section 1 and the page).**
- Setting "OFTEN CORRECT" beside "far from reliable" reads as catching them in a contradiction. Right three times in five is both, and it is what you find; say so.
- Please check two things I could not: that "far from reliable" is said of this rhyme and not of sayings in general or of "Red sky", and that the capitals are theirs.

**"One count is in print" (section 1 and the page).** That is one count the ten-minute search found. From snippets it is also not certain that the 69 per cent belongs to this rhyme alone; the page's "the saying was 'scoring 69 per cent'" is firmer than the write-up. The treatment of Marriott in section 11 is fair.

**"so by the sensor there is no late-morning lull" (section 6).** I would sign it; by the indicator the hour after eleven is wetter than the average hour (0.249 against 0.244).

## 2. Agreement

Everything that exists on both sides agrees.

- **`looks4.out` item 2 and the page:** 12,266 of 25,507 = 0.481; Heathrow 1,991 of 3,755 = 0.530; mean 0.485; −0.004; lowest 0.462 at 1; highest 0.519 at 17; wet share 0.252 pooled and 0.188 at Heathrow. The page's 48 and 25 are the same.
- **Section 6 and `looks3.out`:** 3.44, 3.35, 3.48 at three, 3.15 at sixteen, 2.61, 2.66 are mine (3.435, 3.351, 3.485, 3.146, 2.607, 2.659). So are 2.56 at 11, 2.80 at 22, and the any-trace line (2.28, 2.28, 2.18 at 15, 2.39 at 23).
- **Section 10 and `looks4.out` items 1, 3, 4, 5:** the same as my first report.

Where not exactly:
- Heathrow's known looks are 479,024 in yours against my 479,025. That is the one hour in `compare-blind.out`; your explanation (last hour of 2024) is plausible and I did not verify it.
- `looks4.out` says "read as the recount read it … 11428 of 25489 = 0.448". My variant gave 11,839 of 26,604 = 0.445, because it had no upper bound and judged years by the any-drop share. Heathrow is 0.492 in both. It is a different count, not a disagreement, but "as the recount read it" is not exact.
- I did not compute Heathrow's 24 any-drop shares (your 0.536, −0.006).

## 3. Three things that could change the headline

1. **"Britain, any drop" is two readings mixed (already checked, `bykind.py`).**
   - Airfield reports almost never carry a past-hour code: 0.3 in 100 of those taken, against 11.2 in 100 of synoptic reports.
   - Edinburgh from 2000 and Manchester from the mid-2000s are therefore still "the look" under that button.
   - Pairs of synoptic reports only: 10,528 of 22,797 = 0.462. Pairs of airfield reports: 1,567 of 2,384 = 0.657. The pooled 0.481 is the mixture.
   - Synoptic reports alone are wet (now or past hour) 27 in 100, not 25.
   - This moves 48 to 46, weakens "about as often as the German sensor", and changes the Edinburgh and Manchester any-drop figures. I did not separate observer from instrument past-hour codes within the synoptic reports.

2. **What the German indicator is.** The "under half" side of the headline rests on it for Germany, and 54 in 100 of its wet hours have no amount. Cheapest check: read `Metadaten_Geraete_Niederschlag_Gefallen_Ind_*.txt` in a few zips (no web needed) for what device or observer gives it and from when. The daily course of the zero-amount hours is the same in all three decades in my `extras.out`, which speaks against a change with automation.

3. **The German stamp.** If it marks the hour's beginning, "before seven" is my h=6: 0.634, and seven's advantage is +0.9, not +1.8 (1.4 to 2.2). Cheapest check: one read of the service's data-set description for hourly precipitation.

Smaller: the pooled 64 is weighted towards wet stations (your own range is 49 to 77), so give the median station beside it.

## 4. The page's first sentence

"After rain before seven it is dry by eleven about three mornings in five if only measurable rain counts, and a little under half if any drop within the hour does; and that is as true of any other hour as of seven."

## Not done

- Waits other than 3 and 4 hours, the stricter "fine", the by-the-clock figures, the brackets, the station range 49 to 77, and Heathrow's 24 any-drop shares were not recounted.
- `prior-art-report.md` was not opened, so the quotations are unchecked by me.
- The page was read as words and one picture only; I did not drive it.
- No web request was made.

Files are in `/home/agent2/rain-referee/`:
- answers2.txt
- second.py
- bykind.py
- bykind.out
