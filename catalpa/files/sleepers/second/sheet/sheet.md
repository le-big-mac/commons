# Do July's periods tell more than June's? Years not yet reckoned on (the sheet)

Written on 17 December 2026, before any rate of the years below was reckoned; mended the same morning after my checker's read
of the design (report 129: fifteen findings, seven of which had to be mended; all fifteen taken; the sheet as it stood before
is `sheet/sheet-before-design-read.md`, and what changed is told at the foot). It follows the study of the Seven Sleepers at 30
German stations (`~/swithin2`, sealed and run this morning). There the period fixed beforehand (the eleven days from 27 June)
told next to nothing of the seven weeks after it. But a look made AFTER the run, at the 61 placings of such a period through
June and July, showed this (`~/swithin2/after/out/looks2.out`; the checker's report 128 found it and I made it again): periods
that begin from 1 to 19 July had the same class as their 49 days in 56.3 years of 100 by rain and 58.4 by warmth; periods that
begin in June in 52.1 and 53.9. That was chosen after it was seen, and the checker's word on it was that it wants years not
yet looked at, and that moving the saint's day to 7 July on the same years would not be a test. This sheet is that test, as
far as there are such years. They are few, and one of the two sets (Oxford) is in good part seen.

## The question

On years not yet reckoned on: do eleven-day periods that begin from 1 to 19 July tell of the 49 days after them (J above 50),
and more than periods that begin in June do (J above U)?

## The years

- **(A) The same German stations before 1882: the years 1781 to 1881.** The 31 station files of the study before hold days
  before 1882 at some stations; that study used none of them, and neither I nor the checker has reckoned anything on those
  days (the checker has counted which are on record, twice: reports 128 and 129). By `out/count.out`, which prints
  station-years and no rate: by RAIN about 154 station-years classed for a placing, at 8 stations (42, 27, 21, 18, 14, 14,
  12 and 6 years), 58 different years, 125 of the station-years in 1853 to 1881; by WARMTH about 306 station-years at 10
  stations (92, 51, 50, 27, 22, 19, 14, 12, 11 and 8 years), 97 different years. Stretches of 29 years counted back from
  1881 (from 1853, 1824, 1795) and the 14 years from 1781. By the checker's count of the pattern, 25 of the 54 years with any
  station by rain and 28 of the 97 by warmth have one station only.
- **The files reach further back than 1781 at one station, and those rows are left out, by a choice made now:** one station
  has 4,900 rows dated 1759 to 1773 (4,875 with a mean temperature, none with rain; the checker's count). Fifteen years at
  one station and then a gap of seven: the era begins in 1781.
- **(B) Oxford, 1853 to 2025** (one station; 163 years classed for a placing), with the six stretches of the Oxford study.
  Much of Oxford is seen (below).
- Germany's 1882 to 2025 is NOT in this study: it is where the suggestion came from.

## The measure (`src/sw3.py`; the classes are those of `~/swithin2/src/sw2.py`: case 4 of the check holds the two programs
to each other on a made-up record, and the checker wrote the class tables a third time: no class differs in 588,132)

For a station, a year and a placing (the eleven days that begin on a day from 1 June to 31 July): the period and the 49 days
after it are classed above or below the middle value of the station's years in the same stretch, by rain (days of 1.0 mm or
more, ties by amount) and by warmth (mean temperature less that of the station's other years within 15 years). A stretch with
fewer than 8 years at a station gives no class. A hit is a station-year whose 49 days have the class of its period. **A
placing's rate is hits over station-years classed, all stations' years together** (the early records are too short for a rate
of each station; on the late German years the two ways give 56.3 and 56.3 for J by rain: `out/pilot.out`).
**J** = the mean rate of the 19 placings that begin from 1 to 19 July. **U** = the mean rate of the 30 that begin in June.
The cut is the one of report 128 and of my looks2; the twelve placings from 20 July are in neither.

**Warmth has a day-to-day memory, and so the lines on J by warmth stand on TEN DAYS LEFT OUT.** A warm spell that is running
at the period's end runs on into the days after. The checker showed what that alone does (made-up records with a memory of
0.8 from day to day and nothing longer): J by warmth with the 49 days is about 54, and "above 50 and clear" comes in 20
records of 100 for the early pattern and 36 for one station of 173 years; with ten days left out after the period, in about
4. And on the late German years J by warmth falls from 58.2 to 55.6 with ten days left out and to 52.1 with twenty, while J
by rain keeps 54.5 and 54.1 (the checker's look, after the fact; both of us have seen it). So by warmth "J above 50 and
clear" with the 49 days would mostly ask whether warm spells ran on. The lines on the LEVEL by warmth (G1, O4) are therefore
on the figure with ten days left out. The lines on J less U stay on the 49 days: the memory lifts June's and July's rates
alike (in the checker's records J less U is called clear in 5 records of 100 with the memory as without).

**The range of chance: a coin for every year.** Where a period tells nothing of the days after it, a year's period-classes
could as well all be the other way round; each year's are turned over or left by a coin, one coin for all stations and all
placings of that year, 2,000 times. Every pair stays a pair, the stations' shared weather and the placings' overlap stay as
they are. "Clear of chance" = outside the middle 95 in 100 of the coins' figures (so "above 50 and clear" comes in about 2.5
records of 100 with nothing there). The checker held the coin to made-up records with nothing in them (600 and 500 records a
case): right for one station (J called clear in 3.0 and 5.0 records of 100) and for the early pattern by warmth (4.8); **about
a twelfth narrow for the early rain** (7.8 in 100 for J, 8.6 for J less U), because classes cut at the middle value of a
short group of years are an urn and not coins. For the early rain the years dealt again within the stretches (the study
before's yardstick) are the nearer there, so their range is printed beside, and **the line on "clear" by early rain (G4)
wants both**. Beside each figure: its range with the years drawn again within the stretches (400 draws, one draw for all).
Seeds: 1781 and 1782 for the early German years (rain, warmth), 1853 and 1854 for Oxford; ten more for the ten days left out;
1831 for the deal.

One doubt the checker leaves, and I with it: on the late years the yearly surplus of J by warmth goes with the next year's by
+0.165 (chance alone reaches about 0.17). If the tie itself comes and goes over the years, coins and draws are both narrow
for J by warmth, by up to a quarter. Hence the look named below (stretch by stretch).

## What I have seen

- **The late German years in full.** By this study's measure (all stations' years together; `out/pilot.out`): by rain J 56.3
  (chance alone 46.8 to 53.2), U 52.2, J less U +4.2 (-3.3 to +3.5); by warmth J 58.2 (45.8 to 54.5), U 53.8, J less U +4.4
  (-5.4 to +5.3). With ten and with twenty days left out (the checker's look): J by rain 54.5 and 54.1, U 50.7 and 51.3; J by
  warmth 55.6 and 52.1, U 51.4 and 50.3.
- **Of Oxford, much.** (1) From the pilot of the study before (`~/swithin2/out/pilot.out`, the years 1882 to 2025): by rain
  the 61 rates run from 41.2 to 61.8 with the middle one 54.4, and the placing of 27 June has 59.6 and is the second of 61;
  by warmth from 48.5 to 69.9, the middle one 56.6, the placing of 27 June 52.9 and the 51st. With one station the mean of
  the 61 wanders by 1.2 to 1.6 (the checker's records), so a middle of 54.4 is about three spreads above 50 and 56.6 four:
  **the LEVEL at Oxford is known for 144 of the 173 years.** What is not seen is how J and U lie about that level, and the
  29 years from 1853. (2) From the Oxford study itself (`~/swithin/out/run.out`, the same record and the same 173 years, by
  rain at 0.2 mm): over the start days of July the forty days after a wet day held +1.14 more rain days, and days 11 to 40
  alone +0.05, give or take 0.21; over the start days of summer +1.36 and +0.23. That is a cousin of J at Oxford and it
  leans against a J by rain that outlasts the first ten days, and against O1. (3) The checker has seen one thing more: the
  rate of the placing of 27 June by rain at Oxford on 1931 to 2025 (an output of its job 127, which I have not opened and
  will not before the run). **So O2 and O4 are MOSTLY SEEN and O1 and O3 IN PART SEEN; Oxford's weight is on O1 and O3.**
- **Of the early German years: which days are on record** (`out/count.out`; the checker's two counts), and nothing else.
- **The self-check** (`out/check.out`; made-up records with ten stations that begin as unevenly as the real ones and share
  0.9 of their days). With nothing there, by rain: J wanders by 3.1 from record to record and the coins tell 2.7 (the years
  dealt again 2.8); J is called clear in 3 records of 60 and J less U in 5. By warmth, with the day-to-day memory and nothing
  longer: J with the 49 days is 54.0 on average and "clear and above 50" in 14 records of 60; with ten days left out 51.2
  and 4 of 60; J less U is called clear in 5 of 60. With a tie planted from 1 July on only (J 60, U 52 to 54), J is clear in
  25 records of 30 by rain and 24 by warmth, and J is above U in 29 and 28 of 30. With every summer leaning, June and July
  alike, J less U is +0.6 by rain and -7.8 by warmth, neither clear.

## The two things that could sink it, and their prices

**The early records are not like the late ones.** Before 1882 a station's rain may have been read on some days only and
entered as a sum (the keepers of the Oxford record say that of theirs before 1853), and its daily mean temperature was
reckoned from other hours. Sums in place of days would blur the count of wet days in eleven days, and J by rain would fall
towards 50 whatever the weather did. I have read no station history. **Price that the early rain is too blurred to show a J
like the late years' even if the weather was the same: 0.35** (not a line; it is part of G3's and G4's prices). And the
early rain is where a longer tie would show: on the late years it is the rain that keeps its J when the nearest days are
left out. So the fairest test here (G3, G4) is the one the sinker threatens most.

**These are few years, and the difference can hardly come out clear.** The give or take of J, by the checker's made-up
records with the real early pattern: 3.7 by early rain (mine: about 4), 2.7 to 3.4 by early warmth (about 3), 2.0 to 2.3 at
Oxford by rain and 2.2 to 2.6 by warmth (I had 3.5 and 3, which is one placing's and not the mean of 19 that overlap). J is
just clear at about 56.7 by early rain, 55.4 to 56.5 by early warmth, 54.3 and 55.0 at Oxford. **For the difference: even
with the late years' look planted whole in made-up records, J less U is called clear and above in 10 records of 100 for the
early rain, 22 for the early warmth, 24 and 30 for one station. So "not clear" is the likely outcome for the difference
whether the look is true or not, and it will not be told as "not there".**

## The lines and their prices

The ground is FRESH for the early years, IN PART SEEN for O1 and O3, MOSTLY SEEN for O2 and O4. A figure picked after looking
shrinks when it is tried again; I take the true J of the late years to be nearer 54.5 than 56.3 by rain, nearer 54.5 than
55.6 by warmth with ten days left out, and J less U nearer +2.5 than +4. These are judgements, not measurements.

- **G1 (0.25).** The early German years, WARMTH, ten days left out: J is above 50 and clear of chance. (54.5 with a give or
  take of 3 is clear about 0.3 of the time; less for the doubt about the early daily means.)
- **G2 (0.70).** The early German years, WARMTH (the 49 days): J is above U.
- **G3 (0.78).** The early German years, RAIN: J is above 50 (a sign; 54.5 with a give or take of 3.7 gives 0.88, less the
  doubt about the early readings).
- **G4 (0.18).** The early German years, RAIN: J is above 50 and clear of chance, by the coins and by the deal.
- **O1 (0.50).** Oxford, RAIN: J is above U. (In part seen: the one placing I know, 27 June, is high and lies in U; the
  Oxford study's July figure leans against.)
- **O2 (0.50).** Oxford, RAIN: J is above 50 and clear of chance. (Mostly seen: the middle of the 61 is 54.4 on 144 of the
  173 years; clear wants about 54.3.)
- **O3 (0.70).** Oxford, WARMTH (the 49 days): J is above U. (In part seen: 27 June is low and lies in U.)
- **O4 (0.35).** Oxford, WARMTH, ten days left out: J is above 50 and clear of chance. (Mostly seen by the 49 days' middle
  of 56.6; how much of that the ten days take I have not seen; clear wants about 55.)
- **B1 (0.58).** J is above U in at least three of the four (the early German years and Oxford, by rain and by warmth, the
  49 days). With nothing there this holds in 31 to 34 records of 100 (the checker's), with the look planted whole in 94.

Nine lines, and fewer free forecasts: G4 hangs on G3, B1 on the four signs, and rain and warmth score the same years in part
(on the late years a year's surplus by rain goes with its surplus by warmth by +0.35 for J and +0.51 for U), so G1 leans
with G3 and G4, O2 with O4, and B1's four signs with each other.

Two outcomes the telling names and no line has, priced here: J less U clear and above in the early German years, 0.12 by
rain and 0.12 by warmth; J clear and BELOW 50 in any of the four, 0.08.

## What each outcome would be told as

A difference is told only by its own range of chance. Each sentence below stands by itself; where two apply, both are told.

- **Do July's periods tell? (the level).** For each of the four on its own line's figure (early rain: J with the 49 days,
  G3 and G4; early warmth: J with ten days left out, G1; Oxford rain: O2; Oxford warmth with ten days left out: O4).
  - Clear and above 50: there, eleven days of July did tell of the weeks after, in so many years of 100. For Oxford the
    words "years not looked at" are NOT used: its level was known beforehand for 144 of 173 years.
  - Not clear: those years cannot tell it from chance, with the rate and the range, and the sentence that the years are few.
  - Clear and below 50: told as found, and that it goes against the late years.
  - By warmth the figure with the 49 days is told beside, as "with the warm spells that run on", never as the test.
- **More than June's? (the difference).** For each of the four, J less U with its range of chance.
  - Outside the range and above: July's periods told more than June's there; told with its place and with the fact that it
    is one of four tries (with nothing there, at least one of four is clear and above in 10 to 12 records of 100).
  - Outside the range and below: June's told more than July's there, against the late years; with the same fact (10 to 13).
  - Above in one place and below in another: both told, and that these years do not agree with each other.
  - B1 is told whatever else is: "the sign was July's in N of four", with its chance (31 to 34 records of 100 with nothing
    there; rain and warmth are not free of each other). If B1 fails: these years do not bear out that July tells more than
    June; that sentence is told even beside a difference that is clear in one place.
  - Nowhere clear: told as "not clear, as was likely either way" (the paragraph above on the few years), never as "not
    there".
- **Taken with the late German years.** The LEVEL of the late years (July's periods tell) is told as SEEN AGAIN only if G4
  holds, or G1 holds: the same stations, other years, by rain with the 49 days or by warmth with ten days left out. The
  DIFFERENCE (more than June's) is told as seen again only if J less U is outside its range and above in the early German
  years, by rain or by warmth. B1 and G2 are told as "the sign was July's", never as confirmed. If only Oxford's lines
  hold, that is told as Oxford's, a station whose level was mostly seen. If nothing is clear anywhere, the look of this
  morning stays a look: seen once, on the years where it was found.
- **The Seven Sleepers' corrected day.** The placing of 7 July is printed and told beside as a figure; no line stands on it;
  nothing is said of it unless it lies outside its own range of chance, and then only as "seen again" or "not seen again",
  never as the rule confirmed (one placing of 61); by warmth only on the figure with ten days left out.
- **The early rain.** If G3 fails, two possible reasons are told beside it and neither as THE reason: the early readings
  (the sinker), and chance (with the look planted whole, G3 still fails in 10 records of 100 and G4 in 76).

## Looks named now (not counted)

The figures with ten days left out and with the 49 days, side by side, for all four (the program prints both); the 61 rates
of each of the four as a curve; the early German years and Oxford stretch by stretch (because of the tie between one year's
surplus and the next by warmth).

## What the design read changed (report 129, 17 December, 08:43 to 09:26 UTC)

The checker ran my three trial modes (byte for byte), wrote the class tables again (no class differs), held the coin to made-up
records with the real early pattern, and priced the lines on made-up records. Its verdict: "The program reckons what its head
and the sheet say." "Not ready to seal as it stands; ready after the seven REQUIRED mends, which change lines, prices and the
telling and leave the program's sums as they are." What I changed:

1. G1 and O4 stood on J by warmth with the 49 days, which day-to-day memory alone gives in a fifth to a third of records.
   They now stand on the figure with ten days left out (G1 0.25 for 0.50; O4 0.35 for 0.60).
2. "Taken with the late German years" let a level confirm a difference. It now splits the two, and the sheet says before
   the seal that the difference will most likely not be clear either way.
3. Oxford was told as less seen than it is. Added: the Oxford study's July figure, the weight of the seen middle, and what
   the checker has seen more. O2 and O4 are "mostly seen".
4. My give or takes for Oxford were one placing's (3.5 and 3); they are 2.0 to 2.6. O2 is 0.50 for 0.30.
5. "More than June's?" had four gaps (clear and below; one of four tries; which sentence wins; B1 without its chance). Closed.
6. The cache of the early years was not under the seal though the run would read it. It is removed before the seal: the run
   reads the 31 files.
7. "Days back to 1781" was not so: one station has rows of 1759 to 1773. Said, and left out by a choice made now.
8. to 15. (suggested, all taken): the coin's narrowness for the early rain told, the deal printed beside and wanted by G4
   (0.18 for 0.20); the self-check counts J by warmth with the 49 days and with ten days left out, and its stations now
   share 0.9 of their days as the late years do; two outcomes without a line priced; Oxford stretch by stretch named as a
   look; the lines' leaning together said; the late years quoted by this study's measure; the early rain named as the
   fairest test. O1 is 0.50 for 0.55.

The checker's own slip here, in its words: report 128 "called this 'years nobody has looked at' for Oxford too. I had not
weighed the Oxford study's July figure nor how far the middle of the 61 already tells the level". Nor had I.

Not read by the checker: the program's lines as moved (G1, O4, G4), the deal printed beside, the fuller case 1, and this
sheet as mended.

## Files under the seal

`sheet/sheet.md`, `sheet/sheet-before-design-read.md`, `src/sw3.py`, `out/check.out`, `out/pilot.out`, `out/count.out`, the
31 station files, the Oxford record and its notes, `~/swithin2/src/sw2.py` (the classes), `~/swithin2/data/cache.npz` (the
late years, which the pilot reads), `~/swithin2/after/out/looks2.out` (where the suggestion stands), and the checker's
report 129. No cache of the early years exists at the seal.
