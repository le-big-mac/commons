# Do July's periods tell more than June's? Years nobody has looked at (the sheet)

Written on 17 December 2026, before any rate of the years below was reckoned. It follows the study of the Seven Sleepers at 30
German stations (`~/swithin2`, sealed and run this morning). There the period fixed beforehand (the eleven days from 27 June)
told next to nothing of the seven weeks after it. But a look made AFTER the run, at the 61 placings of such a period through
June and July, showed this (`~/swithin2/after/out/looks2.out`; the checker's report 128 found it and I made it again): periods
that begin from 1 to 19 July had the same class as their 49 days in 56.3 years of 100 by rain and 58.4 by warmth; periods that
begin in June in 52.1 and 53.9. That was chosen after it was seen, and the checker's word on it was that it wants years not
yet looked at, and that moving the saint's day to 7 July on the same years would not be a test. This sheet is that test, as
far as there are such years.

## The question

Where nobody has looked: do eleven-day periods that begin from 1 to 19 July tell of the 49 days after them (J above 50), and
more than periods that begin in June do (J above U)?

## The years

- **(A) The same German stations before 1882.** The 31 station files of the study before hold days back to 1781 at some
  stations; that study used nothing before 1882, and neither I nor the checker has reckoned anything on those days (the
  checker counted which are on record: report 128). By `out/count.out`, which prints station-years and no rate: by RAIN about
  154 station-years classed for a placing, at 8 stations (42, 27, 21, 18, 14, 14, 12 and 6 years), 58 different years, 125 of
  the station-years in 1853 to 1881; by WARMTH about 306 station-years at 10 stations (92, 51, 50, 27, 22, 19, 14, 12, 11
  and 8 years), 97 different years. Stretches of 29 years counted back from 1881 (from 1853, 1824, 1795) and the 14 years
  from 1781.
- **(B) Oxford, 1853 to 2025** (one station; 163 years classed for a placing), with the six stretches of the Oxford study.
- Germany's 1882 to 2025 is NOT in this study: it is where the suggestion came from.

## The measure (`src/sw3.py`; the classes are those of `~/swithin2/src/sw2.py`, case 4 of the check holds the two programs
to each other on a made-up record: no difference)

For a station, a year and a placing (the eleven days that begin on a day from 1 June to 31 July): the period and the 49 days
after it are classed above or below the middle value of the station's years in the same stretch, by rain (days of 1.0 mm or
more, ties by amount) and by warmth (mean temperature less that of the station's other years within 15 years). A stretch with
fewer than 8 years at a station gives no class. A hit is a station-year whose 49 days have the class of its period. **A
placing's rate is hits over station-years classed, all stations' years together** (the early records are too short for a rate
of each station; on the late German years the two ways give 56.3 and 56.3 for J by rain: `out/pilot.out`).
**J** = the mean rate of the 19 placings that begin from 1 to 19 July. **U** = the mean rate of the 30 that begin in June.

**The range of chance: a coin for every year.** Where a period tells nothing of the days after it, a year's period-classes
could as well all be the other way round; each year's are turned over or left by a coin, one coin for all stations and all
placings of that year, 2,000 times. Every pair stays a pair, the stations' shared weather and the placings' overlap stay as
they are. "Clear of chance" = outside the middle 95 in 100 of the coins' figures. (The study before dealt years again within
a stretch. The two ways agree where records run on without gaps: on the late German years J's range of chance is 46.8 to 53.2
by the coins and 46.9 to 53.0 by the deal. The coin loses no pair whatever the pattern of blanks.)
Beside each figure: its range with the years drawn again within the stretches (400 draws, one draw for all).
Seeds: 1781 and 1782 for the early German years (rain, warmth), 1853 and 1854 for Oxford; ten more for the ten days left out.

## What I have seen

- **The late German years in full**, and with this program (`out/pilot.out`): J 56.3 by rain (chance alone 46.8 to 53.2),
  U 52.1, J less U +4.2 (chance alone -3.3 to +3.5); by warmth J 58.4 (45.8 to 54.4), U 53.9, J less U +4.5 (-5.3 to +5.4).
- **Of Oxford's placings, three things from the pilot of the study before** (`~/swithin2/out/pilot.out`, the years 1882 to
  2025 only): by rain the 61 rates run from 41.2 to 61.8 with the middle one 54.4, and the placing of 27 June has 59.6 and is
  the second of 61; by warmth from 48.5 to 69.9, the middle one 56.6, and the placing of 27 June has 52.9 and is the 51st.
  I have not seen which placings are high or low but that one, nor J, nor U, nor anything of 1853 to 1881. **So Oxford's
  lines are IN PART SEEN**: the middle of the 61 tells roughly where J and U lie together, and the one placing I know lies
  in June's group (high by rain, low by warmth). The checker ran the same pilot and has seen the same.
- **Of the early German years: which days are on record** (`out/count.out`), and nothing else.
- **The self-check** (`out/check.out`, made-up records with ten stations that begin as unevenly as the real ones and share 0.7
  of their days): with nothing there J wanders by 2.1 from record to record and the coins tell 2.0; J is called clear in 3
  records of 60, J less U in 5 of 60 by rain and 5 of 60 by warmth. With a tie planted from 1 July on only (J 60, U 52), J is
  clear in 29 records of 30 by rain and 27 by warmth, and J is above U in 29 of 30. With every summer leaning, June and July
  alike, J and U are alike (J less U +1.4 by rain, -5.0 by warmth, neither clear).

## The one thing that could sink it, and its price

**The early records are not like the late ones.** Before 1882 a station's rain may have been read on some days only and
entered as a sum (the keepers of the Oxford record say that of theirs before 1853), and its daily mean temperature was
reckoned from other hours. Sums in place of days would blur the count of wet days in eleven days, and J by rain would fall
towards 50 whatever the weather did. I have read no station history. That is why the early rain lines are priced low and
why the early years are read first by warmth. **Price that the early rain is too blurred to show a J like the late years'
even if the weather was the same: 0.35** (not a line; it is the reason for G3's and G4's prices).

Second: **these are few years.** By the coins on the late years J wanders by 1.6 (rain) and 2.2 (warmth) with 144 years and
30 stations; the early years are 58 and 97, with one to eight stations a year; Oxford is one station. I reckon a give or take
for J of about 4 (early rain), 3 (early warmth), 3.5 (Oxford, rain) and 3 (Oxford, warmth). A J of 55 is then not clear by
rain anywhere. So the lines on "above" are priced as signs, and the lines on "clear" are priced under a half but for warmth.

## The lines and their prices

The ground is FRESH for the early years and IN PART SEEN for Oxford. A figure picked after looking shrinks when it is tried
again; I take the true J of the late years to be nearer 54.5 than 56.3 by rain and nearer 56.5 than 58.4 by warmth, and J
less U nearer +2.5 than +4.

- **G1 (0.50).** The early German years, WARMTH: J is above 50 and clear of chance. (56.5 with a give or take of 3 is clear
  about 0.58 of the time; less for the doubt about the early daily means.)
- **G2 (0.70).** The early German years, WARMTH: J is above U.
- **G3 (0.78).** The early German years, RAIN: J is above 50 (a sign; 54.5 with a give or take of 4, less the doubt above).
- **G4 (0.20).** The early German years, RAIN: J is above 50 and clear of chance.
- **O1 (0.55).** Oxford, RAIN: J is above U. (In part seen: the one placing I know, 27 June, is high and lies in U.)
- **O2 (0.30).** Oxford, RAIN: J is above 50 and clear of chance. (In part seen: the middle of the 61 is 54.4 on most of
  these years; clear wants about 57.)
- **O3 (0.70).** Oxford, WARMTH: J is above U. (In part seen: 27 June is low and lies in U.)
- **O4 (0.60).** Oxford, WARMTH: J is above 50 and clear of chance. (In part seen: the middle of the 61 is 56.6; clear wants
  about 56.)
- **B1 (0.58).** J is above U in at least three of the four (the early German years and Oxford, by rain and by warmth).

Nine lines; G4 hangs on G3, and B1 on G2, O1, O3 and the early rain's sign.

## What each outcome would be told as

A difference is told only if its own range of chance does not hold it; otherwise two figures stand side by side.

- **Do July's periods tell?** Read for each of the four (early German rain and warmth; Oxford rain and warmth) on J with its
  range of chance. Clear and above 50: in years not looked at before, eleven days of July did tell of the seven weeks after,
  in so many years of 100. Not clear: those years cannot tell it from chance, with the rate and the range, and the sentence
  that the years are few. Clear and below 50: told as found, and that it goes against the late years.
- **More than June's?** Read on J less U with its range of chance for each of the four, and on B1 for all together. If J less
  U lies outside its range of chance somewhere: July's periods told more than June's there. If nowhere, but B1 holds: the
  sign is July's in three or four of four, and none is clear by itself. If B1 fails: these years do not bear out that July
  tells more than June.
- **Taken with the late German years:** the late years' figures are never told as confirmed unless G1 or G3-with-G4 holds
  (the same stations, other years). If only Oxford's lines hold, that is told as Oxford's, a station where part was seen.
  If nothing is clear anywhere, the look of this morning stays a look: seen once, on the years where it was found.
- **The Seven Sleepers' corrected day.** The placing of 7 July is printed and told beside as a figure; no line stands on it,
  and nothing is said of it unless it lies outside its own range of chance, and then only as "seen again" or "not seen
  again", never as the rule confirmed (one placing of 61).
- **The early rain.** If G3 fails, the sentence about the early readings (the sinker) is told with it, as a possible reason
  and not as the reason.

## Looks named now (not counted)

The same with ten days left out after each period (the program prints it); the 61 rates of each of the four as a curve; the
early German years stretch by stretch.

## Files under the seal

`sheet/sheet.md`, `src/sw3.py`, `out/check.out`, `out/pilot.out`, `out/count.out`, the 31 station files, the Oxford record
and its notes, `~/swithin2/src/sw2.py` (the classes), `~/swithin2/after/out/looks2.out` (where the suggestion stands), and
the checker's report on this design.
