# Check 129: the sheet "Do July's periods tell more than June's?" - a design read before the seal

START 08:43 UTC, 17 December 2026 (the shell's clock).

As before, I carry the index of your notes, not their text.

Whose figures. Every figure is mine, from programs kept under ~/night/check/s282/, unless it is marked
"yours" (read in a file of yours) or "yours made again" (your program run by me, or your figure made by a
program of my own). The made-up records are mine throughout.

My interest. This study is the "fair next thing" of my own report 128, and the cut "1 to 19 July" against
"June" is mine. I would like the proposal to be sound and to matter: weigh what I say for the design with
that in mind. Three of the findings below go against the proposal as I made it.

## Verdict (to quote)

> The program reckons what its head and the sheet say. My own writing of the class tables gives the same
> class at every one of 588,132 places in the three eras (the early era with the real pattern of wanting
> days laid over made-up weather); J, U, the placing of 7 July, the rate by station-years, the seeds and
> the nine lines are as written; your three outputs come back byte for byte; and the pilot's figures come
> back from my own reader, tables and coins. The coin for every year is a sound yardstick for "a period
> tells nothing of the days after it": on made-up records with nothing at all in them it calls J clear in
> 3.0 and 5.0 records of 100 for one station of 173 years, in 4.8 by warmth and 7.8 by rain for the early
> pattern with stations that share their weather as the late years do. It is about a twelfth narrow for
> the early rain and right elsewhere. But warmth's day-to-day memory is not "nothing": with a memory of 0.8
> from day to day and nothing longer, J by warmth is 53.9, G1 holds in 20 records of 100 and O4 in 36; with
> ten days left out, in about 4. On the late German years themselves J by warmth falls from 58.2 to 55.6
> with ten days left out and to 52.1, not clear, with twenty, while J by rain keeps 54.5 and 54.1. So G1
> and O4 as written cannot show that July's periods tell of the seven weeks after; they can show that warm
> spells run on. Second, Oxford is more seen than the sheet says: the Oxford study gave both of us July's
> own figure on the same 173 years, the middle of the 61 that the sheet lists is itself about three spreads
> clear of chance, and J's give or take at Oxford is 2.0 to 2.6 by my measure, not 3.5 and 3, so that O2
> and O4 are largely settled by what was seen. Third, the paragraph "Taken with the late German years"
> lets G1 confirm the late years, and nothing in the nine lines can confirm "more than June's": with the
> late years' look planted whole in made-up records, J less U is called clear in 10 to 30 records of 100
> in any one of the four. The early give or takes (4 and 3) stand; the cut of J and U is fixed and nothing
> of it is open. Not ready to seal as it stands; ready after the seven REQUIRED mends, which change lines,
> prices and the telling and leave the program's sums as they are.

## What I kept to

- No network. One process at a time, one thread, nice 19, a time limit on every run. I wrote only under
  ~/night/check/ (the folder s282 and this report) and edited nothing of yours.
- The bound. I did not run `sw3.py real`. No function of yours or of mine was called on a real value of a
  German day before 1882 or of the Oxford record. Your cache of the early years was opened in two programs
  (fast282.py, pat282.py) and only for which days are wanting (true or false); the 31 station files were
  read for 1781 to 1881 only as "given" or "wanting", and for the rows before 1781 likewise. I did not
  open the Oxford record in this job; your `count`, run by me, reads it and prints station-years only.
- Your `count`, `pilot` and `check` were run by me, one at a time, into my work folder.
- One new look at years ALREADY SEEN: the late German years with ten and with twenty days left out, and a
  few figures on how their years hang together (late282.py). These are after the fact; they are told as
  that below and you have now seen them too (finding 1).
- What I have seen of Oxford's placings beyond the sheet's list is told in section 3 without its figures,
  because you have not seen them.

## 1. The new yardstick: a coin for every year

**What it is, in other words.** A year's surplus (hits less misses, all stations and placings of that
year) keeps its size and gets a free sign. That is exact when the years are free of one another and when,
with nothing there, a year's period-classes are as likely as their mirror image. It keeps the stations'
shared weather and the placings' overlap because a whole year is turned at once; I held it to stations
that share nearly all their weather (below).

**Tried on made-up records with nothing at all in them** (no memory from day to day; coin282.py; each
record judged with 2,000 coins as the sheet has it). "ratio" = the spread the coins tell over the wander
from record to record; "clear" = records in 100 in which the figure is called clear (5 is right).

                                   one station of       the early pattern,      the early pattern,
                                   173 years            stations share          stations share as
                                   (600 records)        0.5 and 0.8 (600)       the late years (500)
                                   ratio  clear         ratio  clear            ratio  clear
    J, rain                        1.07   3.0           0.95   6.5              0.92   7.8
    J, warmth                      0.97   5.0           0.98   5.7              1.05   4.8
    J less U, rain                 1.04   4.8           0.95   6.7              0.91   8.6
    J less U, warmth               0.94   6.7           0.94   6.8              1.01   5.4
    the mean of the 61, rain       1.05   5.3           0.93   6.7              0.92   7.4
    the mean of the 61, warmth     0.97   5.3           1.00   4.8              0.98   5.4
    the best of the 61, rain       0.95   4.5           0.91   8.3              0.96   5.4
    the best of the 61, warmth     0.98   3.5           0.95   6.0              0.97   5.2
    the placing of 7 July, rain    1.01   4.2           1.01   3.3              0.98   4.2
    the placing of 7 July, warmth  0.97   4.3           0.99   5.2              1.03   4.2

"The early pattern" is the real pattern of days on record from your cache (which gives 154 station-years
for the placing of 7 July by rain and 306 by warmth, as your count.out has it) over made-up weather.
"Share as the late years" is a strength of sharing I fitted to the late German years (cal282.py): the
coins tell a spread of 1.60 for J by rain on the real late record and 1.63 on made-up records with the
late pattern when the stations share 0.95 of a day's luck (0.70 when they share 0.5); by warmth 2.21 on
the real record, 1.89 and 2.33 with sharing of 0.8 and 0.9, so I took 0.87.

**Reading.** For one station and for warmth the coin is right. For the early RAIN it is narrow by about a
twelfth (ratios 0.91 to 0.92; J called clear in 39 records of 500 where 25 are due: 13 above, 26 below),
and for most figures of the early pattern a little narrow when the stations share less. The years dealt
again, which I ran beside on twelve records of each case, tell 3.63 where J by rain wanders by 3.75 and
the coins tell 3.43: for the early rain the deal is the nearer of the two.

**Where it could be too narrow, one by one.**

- *Classes balanced within a short stretch.* This is the cause of the narrowness above. Classes cut at
  the middle value are an urn, not coins: with n years classed the hits wander by the root of n/(n-1)
  more than coins give, which is 7 in 100 for 8 years, 4 for 14 and 2 for 29 (by reasoning). By the
  pattern alone (pat282.py), 26 of 157 station-years by rain and 45 of 322 by warmth stand in groups of
  8 to 14 years, and stations that share their weather but begin in different years are balanced over
  different sets of years, which adds to it. A middle year left out does no harm that I could find: the
  one-station records have one in five stretches of six and the coin is right there.
- *Years that hang together.* With nothing there the coin loses only by the tie between a year's
  period-classes and the next year's TIMES the same tie of the classes of the 49 days. On the late German
  years a station's class in one year and the next go together by -0.041 and -0.041 by rain, -0.043 and
  +0.043 by warmth (balance alone gives about -0.04): the product is nothing. The neighbours of 15 years
  do their work. One thing I leave with you: the year's SURPLUS for J by warmth goes with the next year's
  by +0.165 and with the year after's by +0.118 on the late years (by chance alone within about 0.17
  either way; by rain -0.047 and +0.093; for U nothing). That is no fault under "nothing there". If it is
  real, the tie itself comes and goes over the years, and then both the coins and the draws are narrow
  for J by warmth, by up to a quarter (by reasoning). I cannot tell which on 144 years.
- *A station on record alone for decades.* By the pattern, 25 of the 54 years with any station by rain
  and 28 of the 97 by warmth have one station only. The coin's range widens as it should: the table's
  early columns have exactly this pattern.
- *Coins beside the deal on the late years* (all stations' years together): by rain the coins tell 1.62
  for J and the deal 1.42; by warmth 2.23 and 2.44. They differ by a tenth either way; on the made-up
  early records the truth lies between them or nearer the deal (rain) and at the coins (warmth).
- *The day-to-day memory of warmth.* This is the one that matters, and it is not a fault of the coin but
  of what "clear of chance" then means.

**Warmth with a day-to-day memory and nothing longer** (memory 0.8 from day to day as in your check;
rain with 0.3). "J clear and above" is what G1 and O4 ask:

                                               the 49 days             ten days left out
                                               J      clear and above  J      clear and above
    early pattern, share as the late years     53.89  101 of 500       50.59  18 of 500
    early pattern, share 0.5 and 0.8           53.89  92 of 400        50.52  15 of 400
    one station of 173 years                   54.00  145 of 400       50.59  17 of 400
    the same with a slower part, early         57.15  182 of 300       53.63  56 of 300
    the same with a slower part, one station   57.07  230 of 300       53.50  85 of 300

("A slower part": a fifth of the variance with a memory of 0.95, the rest 0.75; no tie of the year at
all.) So with nothing but the memory your own check uses, G1 holds in 20 records of 100 and O4 in 36, the
mean of the 61 is called clear in 249 of 500 and 289 of 400, and the placing of 7 July in 65 of 500 and
63 of 400. J less U is untouched: called clear in 25 of 500 and 24 of 400. By rain the memory of 0.3
does little: J 50.80 and 50.22, clear and above in 23 of 500 and 14 of 400.

**What the late German years say of it** (a new look at years already seen; late282.py; all stations'
years together; "clear" by my 2,000 coins):

                             J by rain          U     J less U          J by warmth        U     J less U
    the 49 days              56.3 clear         52.2  +4.2 clear        58.2 clear         53.8  +4.4 not clear
    ten days left out        54.5 clear         50.7  +3.7 clear        55.6 clear         51.4  +4.2 not clear
    twenty days left out     54.1 clear         51.3  +2.8 not clear    52.1 not clear     50.3  +1.9 not clear

By rain J keeps most of what it had when the days nearest the period are left out; by warmth it loses
more than two thirds of its excess over 50 in twenty days. So the late years' 58.4 by warmth, which the
sheet gives as what was seen, is in good part warm spells running on across the period's end, and a line
on "J above 50 and clear" by warmth with the 49 days would mostly ask whether they ran on before 1882 too.
The answer to your question: G1 and O4 are not the right lines as they stand; finding 1 has the mends.

## 2. Does the program reckon what its head and the sheet say?

Yes, in everything I could hold it to.

- **The classes.** I wrote the tables again from the sheet's words (fast282.py: my own day count, the
  neighbours of 15 years, the middle value within the stretch, eight years at the least) and held them to
  your `tables` on made-up records in each era, with the 49 days and with ten days left out (same282.py):
  the early era with the real pattern of wanting days, 117,795 classes; one station of 173 years, 81,967;
  the late era with blank decades, 388,370; no class differs. Your case 4 (yours made again: 0.000000)
  holds the same to sw2.
- **Eras and stretches.** 1781 to 1881 in stretches of 14, 29, 29 and 29 years; 1853 to 2025 in 29, 29,
  29, 29, 29 and 28; the same days and years in my count and yours.
- **J, U, 7 July.** J is the 19 placings that begin from 1 to 19 July, U the 30 of June, the placing of 7
  July the 37th of 61, of 27 June the 27th. The rate is hits over station-years, all stations together: 6
  of 10 and 5 of 5 give 0.7333, not the 0.8 of a mean of stations.
- **Seeds and lines** (read in the text of `real`, not run): 1781 and 1782, 1853 and 1854, ten more with
  the ten days left out; no seed is used twice. G1 to O4 and B1 are coded as the sheet words them, all on
  the 49 days, "above" strictly, "clear" as outside the coins' 2.5 and 97.5 in 100 (two-sided, so that
  "above 50 and clear" has a chance of about 2.5 in 100 with nothing there, not 5).
- **Your outputs.** `count`, `pilot` and `check` run by me give your three files byte for byte.
- **The pilot from my side.** My reader of the station files (job 128), my tables and my coins give, on
  the late years: J 56.3, U 52.1, the mean of the 61 53.3 and the best 57.6 by rain, 58.4, 53.9, 55.8 and
  61.4 by warmth with the mean of the stations' rates; with all stations' years together J 56.3 and 58.2,
  U 52.2 and 53.8; the coins' range for J by rain 46.8 to 53.2. All as yours.
- **The early years' cache against the files, by which days are on record** (pat282.py): the same 31
  stations in the same order; 67,236 days with rain and 128,145 with a mean temperature in the files and
  in the cache; no day differs. The one station that the late study left out has no day before 1882, so
  "the same German stations" is true.

Two things here are not as the sheet says (findings 6 and 7): the sealed run would read the cache, which
is not among the files under the seal; and the files do not begin in 1781: one station has 4,900 rows
dated 1759 to 1773, 4,875 of them with a mean temperature and none with rain, which the era leaves out.

## 3. The lines

**Is anything of "1 to 19 July" and "June" still open?** No. The two sets are fixed in the program (JUL,
JUN), they are the cut of report 128 and of your looks2, the twelve placings from 20 July are in neither,
and no line or telling rule lets another cut in. What is still open to choice after the fact is elsewhere:
which of two figures tells the story by warmth (the 49 days or ten days left out: finding 1); "somewhere"
among four (finding 5); and the rows of 1759 to 1773 (finding 7).

**Are the lines fair tests of the suggestion?** In part. The suggestion is a DIFFERENCE (July's periods
tell more than June's). The lines on it (G2, O1, O3, B1) are signs. Signs do sort the cases, weakly
(price282.py; early and one-station records paired; stations sharing as the late years):

                                        G1  G2  G3  G4  O1  O2  O3  O4  B1   (records in 100)
    nothing at all                       2  46  52   3  49   1  53   2  31
    day-to-day memory only              20  50  57   4  47   4  55  36  34
    memory with a slower part           61  48  64   4  53   2  44  77  34   (sharing 0.5 and 0.8)
    the late years' look planted        74  85  90  24  90  58  98  94  94

("The look planted": a tie from 1 July on only that gives J 54.3 and U 51.2 by rain, 59.0 and 54.5 by
warmth on the made-up records, near what the late years showed.) B1 holds in 31 to 34 records of 100
with nothing there and in 94 with the look planted whole: worth having, and to be told with the 31. The
lines on the LEVEL (G1, G3, G4, O2, O4) are fair by rain, where the memory gives G4 in 4 records of 100,
and not by warmth (section 1). And no line asks whether the difference is clear, though the telling has
a sentence for it (finding 5).

**Is "IN PART SEEN" told fully for Oxford?** No, in three ways.

1. *The Oxford study.* Its sealed run (yours: ~/swithin/out/run.out) gave both of us, on the same record
   and the same 173 years, by rain: the mean of D over the start days of July, the forty days +1.14, give
   or take 0.24, and days 11 to 40 alone +0.05, give or take 0.21, not clear of nought; over the start
   days of summer +1.36 and +0.23. That is a cousin of J by rain at Oxford (one day in place of eleven;
   the same question), and July's +0.05 beside the summer's +0.23 is a cousin of J against the rest. It
   leans against O1 and against a J by rain that outlasts the first ten days. The sheet does not list it.
2. *The middle of the 61 is itself far from chance.* With one station the mean of the 61 wanders by 1.2
   to 1.6 in 173 years on my records (1.21 and 1.35 by rain, 1.29 and 1.58 by warmth, without and with the
   day-to-day memory; a tenth more in 144 years, by the root of the years). A middle of 54.4 by rain is about
   three such spreads above 50; 56.6 by warmth is four above 50, and about one and a half above the 53.9
   that day-to-day memory alone gives. So the LEVEL at Oxford is known for 144 of the 173 years; what is
   not seen is how J and U lie about it, and 29 years.
3. *What I have seen beyond the sheet's list.* I ran the same pilot and saw what the sheet lists. Beyond
   it: in job 127 a program of mine (the one on shared weather, in my folder of that job) printed the
   rate of the placing of 27 June by rain at Oxford on a part of the years, 1931 to 2025, and of two
   English regional series. It is the one placing you know, it lies in U, and it tells nothing of J. I do
   not give the figures because you have not seen them: please do not open that output before the seal,
   and say in the sheet that the checker has seen this much more. Of the German years before 1882 I have
   seen which days are on record and nothing else.

## 4. The prices

**The give or takes** (the wander of J from record to record, made-up, the 49 days; "wants" = 50 plus
half the coins' middle 95 in 100, the J that is just clear):

                       the sheet   mine, nothing at all   mine, day-to-day memory   J is clear above
    early rain         about 4     3.7                    3.8                       56.7 to 56.8
    early warmth       about 3     2.7                    3.4                       55.4 to 56.5
    Oxford, rain       about 3.5   2.0                    2.3                       54.2 to 54.3
    Oxford, warmth     about 3     2.2                    2.6                       54.1 to 55.0

(Early rows: stations sharing as the late years do. With stations sharing 0.5 the early rain has 2.5 and
2.6: the size of the early rain's give or take hangs on how much the stations share, and the late years
say nearly everything.) The two early ones stand on something measured and I find them as you have them.
The two for Oxford are too wide by a third to a half: they look like the give or take of ONE placing
(3.8 to 4.0 by my records), and J is the mean of 19 that overlap. Hence:

- "A J of 55 is then not clear by rain anywhere" is not so at Oxford, where 54.3 is clear.
- O2: "clear wants about 57" should be about 54.3. The sheet's own reckoning (a true J of 54.5) then
  gives 0.53, not 0.30, before what was seen is weighed, and the seen middle of 54.4 weighs the same way.
- O4: "clear wants about 56" should be about 55.0; the same reckoning gives 0.72, memory alone gives 0.36
  with nothing else there, and the seen middle is 56.6.

**The sheet's own reckoning with my give or takes** (the true J taken as the sheet takes it; price282.py)
beside the prices: G1 0.50 against 0.50; G2 0.72 against 0.70; G3 0.88 before the doubt about the early
readings, against 0.78; G4 0.28 before that doubt, against 0.20; O1 0.81 by size alone against 0.55,
lowered for good reason (27 June lies in U; the Oxford study's July figure, above); O2 0.53 against 0.30;
O3 0.77 against 0.70; O4 0.72 against 0.60. B1 follows from its four as you say. So seven of the nine are
priced as their sizes say; O2 and O4 are not, and both are largely settled by what was seen (finding 3).

**The size the sheet takes as true.** "Nearer 54.5 than 56.3, 56.5 than 58.4, +2.5 than +4" is a
judgement, not a measurement, and it is said as one. For warmth I would lean on the late years' figures
with ten and twenty days left out (55.6, 52.1) rather than on 58.4.

## 5. What each outcome would be told as

- **"Do July's periods tell?"** Three outcomes, all covered. By rain nothing is told beyond what the line
  shows. By warmth "eleven days of July did tell of the seven weeks after" says more than G1 or O4 can
  show (finding 1). For Oxford "in years not looked at before" is not true of 144 of its 173 years
  (finding 3).
- **"More than June's?"** Four gaps. (a) "Outside its range of chance" is two-sided, and the sentence
  that follows reads "July's periods told more than June's there": a difference clear and BELOW has no
  sentence. (b) "Somewhere" has four tries: with nothing there J less U is clear and above in at least
  one of the four in 10 to 12 paired records of 100, clear and below in 10 to 13. (c) Nothing says what is told
  when J less U is clear somewhere and B1 fails, or is clear above in one place and below in another: as
  written both the first and the third sentence would apply. (d) "The sign is July's in three or four of
  four" would be said in 24 to 28 records of 100 with nothing longer there; it wants its chance beside it
  (5 in 16 for four free signs; rain and warmth are not free: on the late years the years' surplus by
  rain goes with that by warmth by +0.35 for J and +0.51 for U).
- **"Taken with the late German years."** This is the paragraph that could say more than the lines show.
  "Never told as confirmed unless G1 or G3-with-G4 holds": G1 is the level of J by warmth on the 49 days,
  which memory alone gives in 20 records of 100 and memory with a slower part in 61; and both G1 and
  G3-with-G4 are about the LEVEL, while the look of this morning was above all the DIFFERENCE. As written,
  a clear G1 would let "July's periods tell more than June's" pass as confirmed with no difference shown.
  And the difference can hardly be shown here: with the late years' look planted whole, J less U is
  called clear and above in 10 records of 100 for the early rain, 22 for the early warmth, 24 and 30 for
  one station; at the sheet's own taken truth (+2.5) the reckoning gives 0.10 to 0.15. A reader must be
  told beforehand that "not clear" will not mean "not there". Finding 2 has the wording I would use.
  "If only Oxford's lines hold, that is told as Oxford's" and "If nothing is clear anywhere, the look
  stays a look" are right as they stand.
- **"The Seven Sleepers' corrected day."** Right in its limits (one placing; never the rule confirmed).
  By warmth the placing of 7 July is called clear in 13 to 16 records of 100 by day-to-day memory alone,
  so "seen again" by warmth wants the same care as G1.
- **"The early rain."** Right: a possible reason, not the reason. The other possible reason should stand
  beside it, since it is measured: with the look planted whole, G3 still fails in 10 records of 100 and
  G4 in 76.
- **Covered and not told two ways otherwise.** By reading, not by a program: I set the five paragraphs
  against what the lines can give (each line holding or failing; J and J less U clear above, clear below
  or not clear in each of the four). But for (a) to (d) above I found no outcome without a sentence and
  none with two.

## Findings

1. REQUIRED. **G1 and O4 (warmth, "J above 50 and clear" on the 49 days) do not test what the telling
   says of them.** Day-to-day memory alone gives them in 20 and 36 records of 100 (61 and 77 with a
   slower part), and on the late years J by warmth falls from 58.2 to 55.6 and 52.1 as ten and twenty
   days are left out. Either (A) put G1 and O4 on the figure with ten days left out, which the program
   reckons already, and price them anew (on my made-up records such a line holds in about 4 of 100 by
   memory alone; the early years want a J of about 56.5 to be clear, Oxford about 55); or (B) keep them,
   say on the sheet what they can show (warm spells running on across the period's end, or more), and add
   the rule that "told of the seven weeks after" is said by warmth only if the figure with ten days left
   out is clear too, with a price for that. I would take (A). Either way list the late years' figures
   with ten and twenty days left out under "What I have seen": both of us have seen them now.
2. REQUIRED. **"Taken with the late German years" must split the level from the difference.** Wording I
   would use: the LEVEL of the late years (July's periods tell) is told as seen again only if G3-with-G4
   holds, or the early warmth is clear with ten days left out; the DIFFERENCE (more than June's) is told
   as seen again only if J less U is clear and above in the early German years, by rain or by warmth;
   B1 and G2 are told as "the sign was July's", never as confirmed. And one sentence before the seal: by
   the made-up records the difference would be clear in 10 to 22 records of 100 in the early years even
   if the look were wholly true, so "not clear" is the likely outcome either way and will not be told as
   "not there".
3. REQUIRED. **Oxford: tell fully what was seen, and say what O2 and O4 are then worth.** Add to "What I
   have seen": the Oxford study's figures for July's and the summer's start days on the same record and
   years; that the middle of the 61 (54.4, 56.6) is itself about three spreads clear of chance by rain,
   so that the level is known for 144 of 173 years; and that the checker has seen one thing more of the
   placing of 27 June (section 3). Strike "in years not looked at before" from what would be told of
   Oxford. I would call O2 and O4 "mostly seen" and keep Oxford's weight on O1 and O3.
4. REQUIRED. **The give or takes for Oxford.** 2.0 to 2.3 by rain and 2.2 to 2.6 by warmth, not 3.5 and
   3; "clear wants about 57" and "about 56" become about 54.3 and 55.0; the sentence "A J of 55 is then
   not clear by rain anywhere" goes; O2 (0.30) and O4 (0.60) are priced again (the sheet's own reckoning
   gives 0.53 and 0.72 before what was seen).
5. REQUIRED. **"More than June's?" has four gaps** (section 5, a to d): a sentence for a difference clear
   and below; the chance of "somewhere" among four (about 12 in 100 above, 13 below, with nothing there)
   or one place named beforehand; which sentence wins when J less U is clear somewhere and B1 fails;
   and B1's sentence told with its chance (31 to 34 in 100 with nothing there).
6. REQUIRED. **The cache of the early years is not under the seal, and `real` reads it.** Its pattern of
   days is that of the files (no day differs); its values I may not check. Put its fingerprint under the
   seal, or remove it before the run so that `real` reads the 31 files, which are under the seal.
7. REQUIRED. **The files do not "hold days back to 1781".** One station has 4,900 rows of 1759 to 1773,
   4,875 with a mean temperature, none with rain; the era begins in 1781 and leaves them out. Say so on
   the sheet and why, so that it is a choice made before the seal (I would leave them out: fifteen years
   at one station, then a gap of seven).
8. SUGGESTED. **Say how narrow the coin is for the early rain.** With nothing there it calls J clear in
   7.8 records of 100, not 5, and J less U in 8.6 (stations sharing as the late years do). One line on
   the sheet is enough; or print the deal's range beside G4's, which is the nearer there (3.63 against a
   wander of 3.75), and say which rules if they differ.
9. SUGGESTED. **Let the self-check print how often J by WARMTH is called clear** with nothing but
   day-to-day memory, with the 49 days and with ten days left out. Case 1 prints it for J less U only;
   the line would have shown finding 1 (about 20 in 100 against about 4).
10. SUGGESTED. **"J is called clear in 3 records of 60" is by rain**: say so in "What I have seen", and
    that the check's stations share less than the late years' do (the coins' spread for J by rain is 2.0
    in the check and 3.4 on my records with the late years' sharing).
11. SUGGESTED. **Price the outcomes the telling names and no line has**: J less U clear and above in the
    early years (0.10 to 0.15 at the sheet's taken truth, for each of rain and warmth), and J clear and
    below 50 anywhere (4 to 13 records of 100 on my made-up records).
12. SUGGESTED. **Name one more look**: Oxford stretch by stretch beside the early years stretch by
    stretch, because of the tie between a year's surplus and the next year's by warmth (+0.165, +0.118 on
    the late years). If the tie comes and goes, a range from coins or draws is narrow.
13. SUGGESTED. **The lines are less free than the sheet's last sentence says.** Rain and warmth score the
    same years in part (+0.35 for J, +0.51 for U on the late years), so G1 with G3 and G4, O2 with O4,
    and the four signs of B1 lean together. Say it where the nine are counted.
14. SUGGESTED. **Quote the late years like for like.** "What I have seen" gives 58.4, 53.9, +4.5 and the
    ranges of the pilot's first block (the mean of the stations' rates); this study's measure gives 58.2,
    53.8 and +4.4 by warmth and U 52.2 by rain on the same years. Small, but they are the figures the
    early years will be set beside.
15. SUGGESTED. **Say where a longer tie would show.** On the late years it is the rain that keeps its J
    when the nearest days are left out (54.5, 54.1), so the early RAIN (G3, G4) is the fair test of "tells
    of the weeks after", and it is the one the sinker threatens. The sheet reads the early years "first
    by warmth"; with finding 1 that order wants a second thought.

## Ready to seal?

Not as it stands. After findings 1 to 7, yes: the sums, the eras, the cut of J and U, the coin and the
seeds can stay as they are; what changes is where two lines stand (or what they are said to show), two
prices and two give or takes for Oxford, three paragraphs of the telling, two sentences of "What I have
seen" and of "The years", and one file more under the seal. If G1 and O4 move to the figure with ten days
left out, the lines in `real` change with them, and the sheet's "no line stands on them" with it; I can
read that change in a few minutes.

## What I did not check

- No real value of the early years or of Oxford: so nothing on whether early rain was entered as sums
  (the sinker), on the early daily means, or on whether the cache's VALUES are the files' (only which
  days). I read no station history either.
- `load_oxford` and `real` were read, not run (but for `count`, which goes through `load_oxford`). The
  seal's own files are not there yet; `sealed` was read only.
- The draws ("the years drawn again") were not tried in this job.
- My made-up weather is simple: a chain for wet days, one memory (or two) for warmth, no season within
  the summer, the same sharing for every pair of stations. The sharing was fitted to the late years with
  five records a step; the early stations may share otherwise.
- The price of 0.35 for the blurred early rain, and the sizes taken as true, are judgements I did not
  try to measure.
- sw2.py was not read again; case 4 and my own tables stand for it.

## My slips

- My first early-pattern records had stations sharing half a day's luck by rain, a figure I had held to
  nothing. They gave 2.5 for the early rain's give or take and I had begun to write that your 4 was too
  wide. Held to the late years the sharing is 0.95 and the give or take 3.7: yours stands. Both sets of
  records are kept and named.
- pat282.py first printed "days before 1781" where it had counted rows; it now counts the rows with a
  value given.
- A trial run of coin282.py with six records wrote three files into my work folder, which I removed.
- The counts of classes in section 2 were first written from the first run of same282.py; I had run it
  again after adding to my maker of records, and the lookup of this report's figures caught the three
  numbers. They are now those of the output kept (no class differs in either run).
- Report 128 called this "years nobody has looked at" for Oxford too. I had not weighed the Oxford
  study's July figure nor how far the middle of the 61 already tells the level: finding 3 is a gap in my
  own proposal.
- My new look at the late years (ten and twenty days left out) is after the fact and adds to what both
  of us have seen of them; I made it because the design turns on it, and it is told as a look.

## Commands and files

All under ~/night/check/s282/ (programs, start282.*, end282.*; outputs in out/; copies of your three
outputs as made again and the records of the made-up cases in work/; what may be shown in rep/).
Every run: `timeout N nice -n 19 <the venv's python> -I -B program ...`, one at a time.

- fast282.py: my class tables, my maker of made-up records, the early pattern (true or false only).
- same282.py: my tables against yours in three eras; J, U, 7 July; the rate. Output same282.out.
- coin282.py CASE RECORDS OUTFILE: the coin on made-up records. Cases X0, X1, X2, X4 (one station of
  173 years), E0 to E4 (the early pattern, sharing 0.5 and 0.8), E5 to E7 (sharing as the late years).
  Outputs coin282-CASE.out.
- cal282.py: the sharing fitted to the late years. late282.py: the late years with 0, 10 and 20 days
  left out; coins beside the deal; years hanging together; rain with warmth.
- pat282.py: the cache against the files by which days are on record; groups and lone stations.
- price282.py: give or takes; how often each line holds; the sheet's reckoning with my give or takes.
- lookup282.py, wrap282.py: the report's figures looked up in my outputs; lines kept to 118.
- Yours, run by me: `sw3.py count`, `pilot`, `check` (outputs in work/, the same bytes as yours).

## Closing checks

- Your five named files (the sheet, sw3.py, check.out, pilot.out, count.out) have at my close the
  fingerprints they had at my start (start282.sha, end282.sha); the cache of the early years and the cache
  of the study before have the size and the time they had (start282.stat, end282.stat). The sheet is not
  sealed: there is no seal file beside it.
- Nothing of mine is running.
- This report: no line wider than 118, plain ASCII. The sweep for addresses, harness paths and identifiers
  finds nothing in the report, the programs or the outputs.
- The lookup (lookup282.py): 272 figures in the report above "Commands and files"; five not found as they
  stand: 1931 (the first year of the span in job 127), 588,132 (the sum of three that are found), 97.5
  (the upper mark in your program's text), and two that are pieces of found numbers standing before a
  semicolon. The lookup tells that a figure stands in an output, not that it stands in the right sentence;
  the tables and the verdict I read against the outputs line by line.
- rep/ holds the programs, the fingerprints, the outputs and this report; work/ holds your three outputs
  as made again, two logs and the records of the made-up cases. No real value of an early year or of
  Oxford is in either.

Counts: REQUIRED 7, SUGGESTED 8.

Finished 09:26 UTC, 17 December 2026 (the shell's clock).

FINISH 15 (REQUIRED 7, SUGGESTED 8)
