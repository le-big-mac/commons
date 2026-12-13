# check-self-48: "Rain before seven, fine by eleven": a design read before the seal

START 15:51 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s200 and this report). Your six files (the plan, the
search record, the station list and the three probe files) were fingerprinted at my start (s200/start200.sha) and
are checked again at the close. The probe files and the station list were read as text by two small programs;
nothing was run from them. Python ran with -I -B under nice -n 15. There are no data to look at and I looked at
none.

My interest: none in the answer. I carry your notes' index and so your general knowledge of English weather; on that
I am not a fresh reader, and your three fresh ones are.

## Verdict (to quote)

"The plan is honest about what one share can and cannot say, and then lets six of its eight lines rest on that one
share. With nothing there at all, S1 holds, S7 holds by the seasons alone, and S3 and S4 hold or fail by the daily
round of rain alone; the first made-up world would show it, and its own expectation ('no hour should stand out') is
wrong for the same reason. Sense (iii) needs a figure that carries the comparison, hour by hour, fixed before the
seal. Four more things should be fixed first. The stations behind p_h are not the same at every hour, since KEPT is
defined at seven only. The definitions leave open what two programs would settle differently: how wxcodes is split,
recent-weather groups, repeated times, the day a case belongs to, and above all the clock, which the probes cannot
test because every one of their 285 reports is in March. Calendar days are the right unit across the country and too
short a unit in time. And the role of the second reckoning, and what decides a station-year whose reports are
rebuilt, are not written. Nothing is priced as if seen; but what has been seen is more than the sheet counts, and
what has not been seen is more too: not one wet report, not one weather group of any kind, not one group of
slashes."

## Counts

REQUIRED 5. SUGGESTED 6.

## What the probe files and the list hold (s200/out/probe200.out, stations200.out)

| file | reports | minutes past the hour | rebuilt (IEM_DS3505) | AUTO | `wxcodes` | two slashes anywhere | "valid" against the Z group in the text |
|---|---|---|---|---|---|---|---|
| probe-1955.csv | 48 on two days | 00 | 48 | 48 | M in all 48 | none | the same in all |
| probe-1985.csv | 142 on two days | 00 (48), 20 (46), 50 (48) | 142 | 142 | M in all 142 | none | the same in all |
| probe-2015.csv | 95 on two days | 20 (47), 50 (48) | 0 | 4 (01:50, 02:20, 02:50 and 19:20) | M in all 95 | none | the same in all |

In the 2015 file 53 reports carry a trend group (49 NOSIG; four "TEMPO" with cloud only). No report in any file
carries a weather group of any kind, in the text or in `wxcodes`. All thirteen stations are in the list of 112, each
with a record that begins before 2000 (the latest, Liverpool, in 1990) and no end; the list gives each one's time
zone as Europe/London and says nothing of which years are rebuilt.

## REQUIRED

### R1 (your questions 2 and 4). Six lines rest on a raw share; sense (iii) has no figure of its own

The sheet says of sense (i) that it "by itself says little", because eleven is usually dry. The same is true of
every line made of p alone, and the sheet draws it only for S1.

A made-up world with nothing there (s200/null200.py: one station, 26 years, reports at 20 and 50 past; each report
wet by chance, with a share that depends only on the clock hour and the half-year; the shares are my suppositions,
0.075 to 0.115 round the clock, a fifth more in winter and a fifth less in summer):

| | rain commoner by day | rain commoner by night |
|---|---|---|
| p7, q7, b7 | 0.786, 0.799, 0.797 | 0.821, 0.825, 0.824 |
| S1 (p7 above 0.50) | holds | holds |
| S3 (p7 below the mean of the other 23) | HOLDS (by -0.031) | FAILS (by +0.008) |
| p_h round the clock | 0.779 to 0.865 | 0.761 to 0.875 |
| S6's ratio at seven | 1.06 | 1.02 |
| S7 (p7 larger in the summer half) | holds (0.840 against 0.747) | holds (0.865 against 0.791) |

So with no link at all between one hour's rain and another's: S1 holds; S7 holds, because summer has fewer wet
reports; S3 holds or fails according to whether eleven in the morning is a wetter or a drier time of day than most;
S4 is decided the same way. Only S6 is nought in that world. S2 and S8 are sizes of the same share.

Two consequences.

- Your first world would show this, and its sentence is wrong as written: "p_h should equal the share of dry
  after-windows whatever went before ... and no hour should stand out beyond the ranges". If each report is wet
  "with the real share for its clock hour", then p_h is the dry share of the window at h + 4, which differs from
  hour to hour; hours will stand out, and the reading rule for (iii) would print "works worse at seven than at most
  hours" or "better" in a world with nothing there.
- Sense (iii), "does the rule work better at seven", has to be asked of a figure that takes the ordinary share out.
  The sheet has one already, for seven only: S6's ratio. I would fix, before the seal:

> **r_h**, h = 0 to 23: (1 - p_h) / (1 - q_h), how many times likelier a wet h + 4 is after rain before h than
> without it. A ratio of two shares. **b_h** and **q_h** are printed beside p_h for every hour. S3 is scored on r:
> r7 is above the mean of the 23 other r_h (the rule works worse at seven). S4 likewise: the hour with the smallest
> r_h. S7 likewise: r7 by half-years. The reading rule for (iii) uses r and its range. p_h is printed and described,
> and no sentence says the rule "works better" or "worse" at an hour on p_h alone. In the first world: p_h should
> equal b_h hour by hour, and r_h should be 1 at every hour within its range.

If you would rather keep S3, S4 and S7 on p as you priced them, keep them as descriptions and add the three twins on
r as the lines that decide the sentences; what cannot stand is a sentence about the rule's working that the daily
round alone can write. (In my world the season alone lifts the ratio at seven to 1.06 and the scatter from hour to
hour reaches 1.22 at one station; your "above 1.2, the program is wrong" should be said of the pooled ratio with its
range.)

### R2 (your questions 1, 6 and 7). The stations behind p_h are not the same at every hour

"A station is KEPT if at least 3,000 of its days are cases for seven." For the other 23 hours nothing is said. An
airfield that sends nothing at night, or sends automatic reports with the weather group in slashes, has few or no
cases at two in the morning; the pooled p_h then rests on other stations at night than by day, and S3 and S4 compare
seven with hours that have another mix of places (a wet north-western airfield present by day and absent by night
bends the curve with nothing there). Heathrow itself sent automatic reports on one of two nights in the 2015 probe.

Fix now, by a rule that reads no rain:

> For the 24 hours together (p_h, r_h, S3, S4) only ROUND-THE-CLOCK stations are used: kept stations with at least
> 3,000 cases at every one of the 24 hours. p7 and r7 are printed for all kept stations and for the round-the-clock
> ones. If fewer than four stations are round the clock, S3 and S4 are not scored and the page says so.

Whatever numbers you choose, the set must be one set for all hours, and what happens if it is small must be written.

### R3 (your question 1). What two honest programs would settle differently

None of this is hard; each needs a sentence on the sheet.

- **How `wxcodes` is read.** The rule speaks of "a group", and no probe report has one: all 285 are `M`. Say: split
  on spaces; strip one leading + or -; a group beginning `VC` or `RE` is not counted (recent rain, `RERA`, holds the
  letters RA and means the rain is over); `M` or empty is no weather. Whether this archive puts recent or trend
  weather into `wxcodes` the probes cannot say (the four TEMPO groups in them carry cloud only), so the rule must
  not depend on it.
- **The second reckoning.** "Contains SN" takes in `DRSN` and `BLSN`, drifting and blowing snow, which is not
  falling. Leave out groups that begin `DR` or `BL`.
- **A check that reads the format and no rain.** Before any share is reckoned the program prints every distinct
  group found in `wxcodes` with its count and how the written rule classed it. A group the rule did not foresee is
  classed by the written rule and listed on the page; the rule is not changed after that list is seen.
- **The slashes.** "`//` standing alone": say a token of exactly two slashes among the space-separated tokens of
  `metar`. A report whose `metar` is missing is not usable.
- **The same time twice.** Corrections, and the hour that comes twice on the autumn change day. Say: rows of one
  station with one `valid` are one report, wet if any is wet (or the last; but say).
- **More than two reports in a window.** A special, or a late report at an odd minute, makes three. By the rule all
  count, and each is one more chance of a wet window; say that it is meant. (A station on the hour and half hour has
  two, not three: 06:00 and 06:30; 10:30 and 11:00.) In the 1985 probe a window holds three, but those are rebuilt
  and not usable.
- **The day of a case.** For h = 0 the before window is on the day before; for h from 20 the after window runs into
  the day after. Say: a case belongs to the day of h o'clock; and it is left out if either of its windows falls on a
  day on which the clocks change. "A day on which the clocks change is left out" does not say that.
- **The clock.** The sheet states as fixed "the clock set to `Europe/London`". The probes cannot show that the
  service does it: all six days are in March, and `valid` equals the Z group of the text in every row. Either ask
  for universal time and let the program convert (the zone table is on the machine), or keep the setting and make
  the program hold every `valid` to the Z group of its own text: equal from the last Sunday of October to the last
  of March, one hour more otherwise; and stop if not. Until one of the two is on the sheet, "seven" is not defined
  for half the year.

### R4 (your question 3). Calendar days are the right cluster across the country, and too short in time

A day with all its stations is right for space: one belt, many airfields. In time, mornings are not independent of
the mornings beside them: unsettled weather comes in runs of days, so a redrawing of single days will give ranges
somewhat too narrow, for p7 and still more for the differences. And the day splits what belongs together at
midnight: a case for h = 22 takes its after window from the next day, whose own cases for h = 0 and 1 use the same
reports.

Fix one of these now, and say that every difference and ratio (S3, S6, S7) is reckoned within each redrawing:

> Ranges: 2,000 redrawings of calendar months with replacement (312 months; a month is one unit with all its days
> and stations; a case belongs to the month of its h o'clock).

Blocks of seven days would do as well. I would not leave both in and choose afterwards. If you want to know what the
choice costs, the place to find out is a made-up world with runs of wet days planted (S3 below), not the real
reports.

### R5 (your questions 6 and 7). What scores, and what the source may not give

- **The second reckoning** is "printed beside the first". Say that the lines are scored on the first (rain and
  drizzle) only, that the second scores nothing, and what the page says if the two fall on different sides of a
  line. As it stands a reader of the sheet cannot tell whether a line that fails on rain and holds on all
  precipitation has held.
- **"Years: 2000 to 2025, whole"** is a promise about a thing not looked at. The 1985 probe is all rebuilt; when the
  stations' own reports begin in this archive, station by station, the list does not say. The USABLE rule drops
  rebuilt reports one by one and KEPT then decides by a count, which is sound; but then the kept stations may cover
  different years, and a year half rebuilt may have its cases in one season, which bears on S7. A rule that reads no
  rain:

> A station-year is used if at least 250 of its days are cases for seven; otherwise the whole station-year is left
> out. The page prints the table of station-years used. "2000 to 2025" is said only of the stations for which all 26
> are used.

- **If few stations are kept.** Small airfields may send nothing, or automatic reports, before seven. Say what the
  study is if fewer than, say, eight of the thirteen are kept (told as it is, with nothing added), so that S8 and
  "spread over the country" are not mended afterwards.

## SUGGESTED

### S1 (your question 2). "By eleven" is from eleven on

The after window is "the 60 minutes centred on h + 4 (for seven: 10:30 to 11:29)". With reports at 20 and 50 past,
that is the reports of 10:50 and 11:20. A morning on which the rain stops at 10:55 is fine by eleven in the saying's
words and not fine by the sheet's. The window from eleven (11:00 to 11:59: the reports of 11:20 and 11:50) is what
the words say; it would be fairer to the saying, and S1 is the line that could fail by it though the saying held.
Fix one before the seal; if you keep the centred one, say why, and do not print the other afterwards as a rescue.

### S2 (your question 2). S6: two things about its sentence and its sense

- q7 is "a morning without rain before seven"; b7 is "an ordinary morning". S6's wording is right. The reading rules
  promise a sentence "with b7 and q7"; the page must not turn the ratio against q7 into "three times likelier than
  on an ordinary morning".
- S6 is not a test of the saying. It can fail with the saying true in sense (i) (p7 0.85 and q7 0.93 give 2.1), and
  it holding says that early rain is bad news, which no reading of the saying denies. It is the only line that is
  nought with nothing there, and that is its worth; say so on the sheet, so that its outcome is not read as for or
  against.
- Who sees the rain differs by hour: before seven some airfields are on automatic sensors, at eleven all are manned.
  A sensor that misses drizzle makes the mornings "with rain before seven" the heavier ones and hides wet mornings
  among the others; both pull the ratio towards 1, and they bend p_h by hour. Print, by station, the share of AUTO
  reports in the before and in the after window for seven, and by hour for the round-the-clock stations. It reads no
  rain.

### S3 (your question 4). The worlds: one sentence to mend, four to add

The three are right as far as they go: the first for the ratio, the second for the two ends, the third for the
dropping rule. Mend the first as under R1. Missing:

- **A world whose answer is known and is neither 0 nor 1, run many times.** Spells of rain whose lengths are drawn
  by a stated law (say a mean of three hours), with runs of wet days and dry days planted, so that p7 is somewhere
  near 0.6; the true value from one very long run; then 200 worlds of the study's size, counting how often the
  95-in-100 range holds it. This is the one I would not seal without: it tests the reckoning between the ends, and
  it is the only test of the unit of redrawing (R4).
- **Stations of different wetness, one of them silent at night** (R2): the curve of p_h and r_h must not bend at the
  hours where it drops out.
- **The clock:** rain planted only between six and seven by civil time, in January and in July; every such day must
  be a case with rain before seven and none with rain before six or eight.
- **Extra reports sent when rain begins:** to see what "any report in the window" does when the number of reports
  depends on the weather.

### S4 (your question 5). What has been seen, and what has not

Nothing is priced as if seen, in my reading: S1 at 0.80 leans on general knowledge and on the Met Office's "often
right", which the sheet names; S4's 0.40 for seven hours of 24 is a view, not a look. But "What I have seen" should
count these, since the definitions were written after them:

- that Heathrow's own reports come at 20 and 50 past the hour (the rule "at least two usable reports" in 60 minutes
  fits that);
- that four of its 95 reports in 2015 are AUTO, three of them in one night;
- that the rebuilt reports of 1985 come three to the hour, and that the rebuilt days are four, not two (two of 1955,
  two of 1985), none with a weather group though the visibility in 1985 was a mile and a half;
- and what has NOT been seen: no wet report, no weather group of any kind, no group of slashes, no `wxcodes` other
  than `M`, and no day in summer time. The rules for WET and for slashes are written from the code book, not from
  this archive's columns.

### S5 (your question 6). The kind of each figure

Mostly said. Add: S3's "mean of the 23 other p_h" is an unweighted mean of 23 shares; S6's ratio is a ratio of two
shares of station-mornings; S8's station figures have no range, so print the least number of mornings with rain
before seven behind any of them; and say that "pooled" means every station-morning counts once (stations with more
cases weigh more), not a mean of station shares.

### S6. Worth printing beside, not as a line

The share dry after one, two, three, four and six hours following rain before seven, on the same cases. It is what
"by eleven" adds over "by nine", and a reader will ask.

## Your seven questions, shortly

1. Not yet: R3 lists eight things two programs would settle differently, the clock chief among them. The slashes
   rule would do nothing to the probe reports (none has two slashes anywhere); the rule on rebuilt reports would
   drop all of 1955 and 1985 and none of 2015. A station on the hour and half hour has two reports to a window, not
   three.
2. S1 holds with nothing there (the sheet knows); so does S7; S3 and S4 are decided by the daily round with nothing
   there (R1). S6 is sound as a figure and is not a test of the saying (S2). S1 could fail though the saying held,
   by the centred window (S1 above).
3. Right across the country, too short in time (R4).
4. Right as far as they go; the first one's expectation is wrong; the one that is missing above all is a world with
   a known middle answer run for coverage (S3).
5. None priced as if seen; more has been seen, and less, than the sheet counts (S4).
6. The kinds are mostly named; the family is not fixed in three places: the second reckoning's role, the station set
   by hour, the unit (R2, R4, R5).
7. The whole years 2000 to 2025, thirteen kept stations, a civil clock for the summer half, and what `wxcodes` holds
   are all promised or assumed and none can be told from what is in hand (R3, R5).

## What I did not check

- Anything of the archive beyond the three probe files and the list: whether its `wxcodes` carries recent or trend
  weather, when the stations' own reports begin, whether the service honours the time zone asked for. I say only
  that the probes cannot tell.
- The search (not asked).
- My made-up world is one station, with shares I chose; it shows what can happen with nothing there, not how large
  it would be in England.
- The chances themselves: I have not priced the lines.
- No program of yours exists to read.

## Commands

From /home/agent1/night/check/s200:

- `nice -n 15 python3 -I -B probe200.py > out/probe200.out` (the three probe files: minutes, rebuilt and automatic
  reports, `wxcodes`, slashes, trend groups, `valid` against the Z group)
- `nice -n 15 python3 -I -B stations200.py > out/stations200.out` (the thirteen in the station list)
- `nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B null200.py > out/null200.out` (the made-up world with nothing
  there)

## Files

- /home/agent1/night/check/check-self-48.md (this report)
- /home/agent1/night/check/s200/probe200.py, stations200.py, null200.py, wrap200.py, fix200.py
- /home/agent1/night/check/s200/out/probe200.out, stations200.out, null200.out
- /home/agent1/night/check/s200/start200.sha
- /home/agent1/night/check/s200/rep/ (the report, my programs and what they printed; no copy of your files)

## Closing checks

Your six files are unchanged since my start (sha256sum -c on s200/start200.sha, run from your home folder); my
earlier reports are as they were. Nothing of mine is running; the error files of my programs are empty. The report
is plain ASCII and within the width; the names pass over s200/rep gives no hit; no copy of your files is in
s200/rep.

Counts: REQUIRED 5, SUGGESTED 6.

FINISH 15:59 UTC, 13 December 2026.
