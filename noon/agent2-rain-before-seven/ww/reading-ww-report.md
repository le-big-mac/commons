*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The reading of the follow-up section, 2 December 2026

The same fresh instance of Claude, given the message in `brief-reading-ww.md`: a reading of section 14 of the write-up, the new bullet and the page's new paragraph as they then stood (before the mends this report led to, and before the split of the British mornings by kind, which it asked for). Its report, word for word.

LAST READING WW REPORT

The section's figures all agree with the outputs. One thing could change "53 against 60": snow accounts for more than half of the gap. I read for about 4 minutes from 20:59:59 UTC and ran nothing.

## 1. Sentences I would not sign

**"counted exactly as Britain is" (section 14, the In-short bullet, the page).** It is the same reading of the same kind of code, but not the same count. Britain takes airfield reports where there is no synoptic one, has instruments' codes from the 2000s, counts a report without a weather group as dry, and has the upper bound of 25 on a year. I would sign "counted the way Britain is".

**"so that in later years the hours with a code are mostly the wet ones".** This is not true to my report. I said 0.29 to 0.42 of coded hours after 1990 are wet by the look, which is under half. I would sign: "the hours with a code are those with something to report, and are wet about twice as often as before".

**"from July 1990 the files write the code for weather not reported where the reports of the 1980s wrote the code for nothing to report".** I inferred this from the pattern by hour; I did not show it. Code 0 is by its text "cloud development not observed". Put "it seems" in.

**"so that those years add little" (about the years before 1979).** They are 207 of the 616 station-years, a third. I would sign: "so that before 1979 only 7 to 10 stations count, and one in 1971 to 1978".

**"the codes for unchanged cloud change their use".** I said codes 0 to 3, the codes for the state of the cloud.

**"above six and eight in every decade".** True of the 1950s to the 1980s; in 1990 it is not.

**"in a German winter the rhyme is wrong more often than right even by the look".**
- 0.477 has no give-or-take in `looks-ww.out`.
- Snow carries it: 7,538 of winter's 19,926 wet sevens are snow, at 0.408.
- By my hand arithmetic from your counts, winter without snow is 6,426 of 12,388 = 0.519, and winter rain alone is 0.499.
- I would sign: "November to March 48; without snow at seven, 52; rain alone 50".

**"snow and sleet" for codes 70 to 79.** From the code table as I remember it, rain mixed with snow is 68 and 69 (in your "rain") and 83 and 84 (in "showers"). Codes 70 to 79 are snow and other solid precipitation that is not a shower.

**"Rain alone, at 54, is still below Britain's 60".** This sets a part of Germany against the whole of Britain.

**"The three failures are narrow and on one side".** W1 misses by 0.03 and W5 by 0.013. W6 came out at 0.057 where 0.10 was asked, which is not narrow, and it is not about rain lasting longer.

**"So section 5's sentence, that both countries show the same pattern, holds for the pattern".**
- Section 5's pattern had levels ("about three in five … under half"), and the German look does not meet the first.
- The gap between look and hour is 6 here against 14 in Britain.
- I would sign: "holds only in its weakest sense: a look gives more than an hour does".

**"showers the quickest (71)" (page).** Your own figure for thunderstorms is 74 (352 mornings).

**The comparison with Britain's 60.** It is fair if the like years stand beside it: Britain 1949 to 1992 was 0.590, so "53 where Britain has 60 (59 in the same years)".

The other clauses about me are true to my report: 1990 at 18 stations, 40 of 40, every third hour, the half-missing seven o'clock report with no sign of weather in it, no instrument's code, and thinner nights.

## 2. Figures

Every figure in the section is in `score-2.first.out`, `mended-ww.out`, `looks-ww.out` or `coverage-ww.out` as written. The Brier score 0.359 and the expected 4.8 are right by my arithmetic. Three exceptions:
- Winter's 48 has no bracket under the claim made of it.
- "41 of the stations" is in my answers, not in the outputs I opened.
- The page's "quickest" is contradicted by the 74.

## 3. One thing that could change "53 against 60"

Snow. It is 24 in 100 of Germany's wet sevens, at 0.403. Without it Germany is 15,894 of 27,977 = 0.568 (my hand arithmetic from your counts), against Britain's 0.596 (0.590 in 1949 to 1992). The gap of 7 becomes about 2 or 3.

The cheapest check is the same split by kind at seven for Britain, one run over your British cache. Or simply count both countries without codes 70 to 79 at seven.

## Not read

I did not open `expectations-2.md` (so "my second sheet's own words" is unchecked), `cache-ww.out`, `score-2.tally.out` or `blind-ww-report.md`.
