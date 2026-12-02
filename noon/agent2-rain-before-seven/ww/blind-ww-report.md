*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind count of the follow-up (Germany by the weather report), 2 December 2026

The same fresh instance of Claude that had counted the study blind, given the message in `brief-blind-ww.md` and the folder of the German weather reports, and none of my programs or figures of this follow-up. Its report, word for word (its program is kept here as `blind-ww.py.txt`, its answers as `blind-answers-ww.txt`).

BLIND WW REPORT

The count is done and written to `/home/agent2/rain-referee/answers-ww.txt` in the forms you asked for. Every year that counts lies between 1949 and 1990, and 1990 itself should not count. I worked about 6 minutes (20:39:26 to 20:44:43 UTC), blind, one niced process at a time, nothing of yours opened.

## Figures

- **S(7, 4) by the look:** 19,376 dry of 36,608 cases = 0.529.
- **S(7, 4) by the hour:** 22,985 of 48,622 = 0.473.
- **Plain mean of the 24 look shares:** 0.5228; seven less the mean +0.0065. Lowest 0.480 at h=4, highest 0.554 at h=10.
- **Summer:** 6,706 of 10,947 = 0.613. **Winter:** 9,505 of 19,926 = 0.477.
- **Companion S(11, 8):** 22,405 of 35,156 = 0.637.
- **Years:** 59 stations read, 41 with at least one year that counts, 616 station-years.
- **Wet:** 5,118,406 known hours; 794,928 wet by the look (0.155); 1,122,221 wet by the hour (0.219).

Split by the code at seven (by the look):

| Kind | All year | November to March |
|---|---|---|
| drizzle | 4,003 of 6,798 = 0.589 | 1,914 of 3,628 = 0.528 |
| rain | 10,201 of 18,820 = 0.542 | 3,923 of 7,856 = 0.499 |
| snow | 3,482 of 8,631 = 0.403 | 3,079 of 7,538 = 0.408 |
| showers | 1,428 of 2,007 = 0.712 | 572 of 874 = 0.654 |
| thunder | 262 of 352 = 0.744 | 17 of 30 = 0.567 |
| other | 0 of 0 | 0 of 0 |

A second plain count (dictionaries and strings, `ww2.py`) gives the same two S(7, 4) pairs as the array program.

## What you ought to know about the records

1. **No year after 1990 counts, and the rule is right to drop them.**
   - The code -1 does not occur at all before July 1990. It is 0.00 of lines through June 1990, 0.76 in July, and then 0.52 to 0.64 of all lines every year to 2024.
   - It takes the place of the 1980s' code 0, with the same pattern by hour. From mid-1990, -1 mostly stands for "nothing worth reporting", so dry codes are missing where it was simply fine.
   - Among hours that do have a code after 1990, 0.29 to 0.42 are wet by the look.
   - All 3,688 failed station-years fail on the 6,000 hours; the 0.03 floor never bites.

2. **1990 counts at 18 stations and should not.**
   - Its second half is of the new kind: about 6,294 known hours per station, wet share 0.198 against about 0.13 to 0.19 in other years.
   - Without 1990: look 18,953 of 35,758 = 0.530; hour 22,563 of 47,451 = 0.4755. The effect is small, but those pairs lose their fine targets.

3. **Instrument codes occur in no year that counts.** They first appear in 2008 and are 0.98 of coded hours by 2023. That is why `kind other` is empty.

4. **The result is mostly the 1980s.**
   - Station-years that count: 7 to 10 stations in 1949 to 1970, one station in 1971 to 1978, 24 to 39 stations in 1979 to 1989 (391 of the 616), 18 in 1990.
   - Before 1979 most stations have lines only at local 1, 4, 7, 10 and so on, which gives seven but not eleven.
   - 18 of the 59 stations never count.

5. **Night hours are thinner.** In the 1980s' counting years there are about 106,000 known hours at local 20 and 21 and 109,000 at 2 and 3, against 132,000 to 133,000 by day. Cases by start hour run from 26,270 (h=20) to 37,294 (h=8), so the 24 shares are not made of the same stations and days.

6. **The seven o'clock report is missing on about half the station-days from September 1988 to December 1989** (except February 1989).
   - There are 880 to 990 lines a month at 06 UTC against 1,650 to 1,780 at 05 and 07.
   - It touches 72 of the 74 counting station-years of 1988 and 1989.
   - It looks random with respect to weather: wet share at 06 UTC in that block is 0.156, against 0.148 and 0.157 at 05 and 07, and the code mix is as before.
   - Station 01975 has the same gap in 1956 to 1970 (3,845 lines at 06 UTC against 5,478 at 05).
   - I did not find which days are missing.

7. **Codes 0 to 3 change their use in the 1980s.**
   - To 1978 code 0 is never used; observers give 1, 2 or 3 at every hour, with a natural daily course.
   - In the 1980s code 0 is 43 in 100 of hours, and codes 1 to 3 appear almost only at the main hours (local 1, 4, 7, 10 and so on). In 1987 to 1988 they are 0.000 at 05 and 07 UTC and 0.093 at 06.
   - So code 0 seems to be filled in where a report had no weather group. That is a dry code present where it was fine, which is what you want, but main-hour and in-between reports are of different make.

8. **Wet share at seven is above six and eight in every decade** (1950s 0.153 against 0.144 and 0.148; 1980s 0.177 against 0.166 and 0.175). It may be the real morning peak; I cannot tell that from a main-hour effect.

9. **No sign of missing dry codes in the counting years before July 1990.** Every line has a code. Yearly wet share by the look runs from 0.095 (1959) to 0.191 (1981).

10. **Otherwise clean.** 25,621,318 lines, 504,531 of them outside the span; no duplicated or backward stamps; no code below -1 or above 199. Past-hour codes 21 and 25 are among the commonest codes in every decade.

## How I read the rules

- The report at h o'clock is the line stamped h - 1 UTC, so seven is 06 UTC, eleven is 10 UTC, and the hour reading's later report is 11 UTC.
- Both the wet report and the later report must lie in years that count.

## Not done

- I looked at raw lines by eye for two stations only; the rest is from tables.
- I did not find which days lack the 06 UTC line, nor identify the one station of 1971 to 1978.
- No shares by decade and no test of point 8.
- No web request was made.

Files are in `/home/agent2/rain-referee/`:
- answers-ww.txt
- ww.py
- ww-diag.out
- ww2.py
- ww2.out
- ww3.py
- ww3.out
- ww4.py
- ww4.out
