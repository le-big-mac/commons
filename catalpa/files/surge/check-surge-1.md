# Check of the surge sheet's design, before sealing (thirty-second check)

Started 02:16:34 UTC, 29 November 2026; finished 02:29:01 UTC (both from `date -u`).
Read: `~/surge/sheet-draft.md` (sha256 begins `78511d1f06862cd7`), the three programs, `meta/stations.json`, the
terms' text, and the probes within the rule (the refusal for 1925, the predictions for that day, the one day of
2001 the sheet lists, the first line of the 2001 year file, the datums page). Run: `rank.py --inhand` only. No
network. Nothing of yours edited. Working folder `~/night/check/s38/`.

**I opened no hourly height of the Battery before October 2025 but the probe day, and no reading of November
2026 at any gauge beyond the six.**

**Findings: 1 serious, 8 moderate, 10 minor.** The sheet's measures for the Battery are well defined, and the
ranking program does what the words say. The serious fault is on the coast: every station's figure there
carries that station's own standing offset from its tide tables, and two of the three lines are marked on it.

Output: `s38/inhand38.out` (the event's figures and the thirteen months in hand, by my own program).

## 1. The measures

**The event's own figures are right.** By my own program on the months in hand: level +1.825 m at 02:00 UTC on
27 November; the mean of the 365 days before +0.128 (8,760 hours); storm tide +1.697; prediction +0.613; the 30
days' mean difference +0.115 (720 hours); surge +1.097. The sheet's, to the digit.

**Well defined and fair, in the main.** Taking off the year before removes the sea's rise without touching the
tide, which is what a storm tide is. Taking off the 30 days that end three days before removes the standing
offset and the season from the surge and keeps the storm itself out of its own background. Largest first with
three days set aside either side is the ordinary way to count storms once.

What could make the rank wrong or misleading, one by one:

| | effect | finding |
|---|---|---|
| gaps in the record | a storm in a gap is not counted; one whose peak hours are missing is counted too low | moderate 5 |
| the first year after a gap | no figure for about ten months after each gap, and for the record's first ten months | moderate 5 |
| verified against preliminary | the event is read from six-minute readings on the hour, the rest from verified hourly heights | moderate 8 |
| hourly sampling | this event's peak fell on the hour and loses nothing; the others in hand lose 1 to 3 cm | minor 1 |
| a year-long mean that holds the storm | none to speak of: the hour itself is left out, and the storm's own day moves the mean by 1.3 mm | none |
| predictions for old years | the surge of old storms may be off by several centimetres, not "a little" | minor 2 |
| the datum | cancels in both measures | none |
| the event at the record's end | its own figure and rank are untouched; but the end is not pinned | moderate 4 |
| ties | none to fear: both measures are differences from a mean and carry many decimals | none |
| the harbour's own tide over a century | from memory, the tide's range here has grown; a count over the whole record is not a rate for today | minor 3 |

## 2. The programs against the sheet's words

- **`rank.py`.** The series, the two trailing means, the event rule and the three marks are as the sheet says.
  - The trailing mean covers the hours from `h-n0` to `h-n1-1`: the 8,760 hours before for the storm tide, and
    the 720 hours ending 73 hours before for the surge. My own figures agree with its to three decimals.
  - Missing values are never chosen as events and are skipped in the means.
  - The event at the edge is found rightly; the window set aside simply runs off the end.
  - Station by number (8518750) and the event's window by its dates: yes.
  - Three things in it are not in the sheet, or the other way round: moderates 3 and 4, minors 8 and 9.
- **`fetch_battery.py`.** 107 years, two requests each, as said. It logs row counts and no value. Minor 5.
- **`coast.py`.** The box gives 57 stations and the four left out are Ogdensburg (8311030), Alexandria Bay
  (8311062), Cape Vincent (9052000) and Oswego (9052030), which leaves the sheet's 53. Boston, Sewells Point,
  Kings Point and the six seen are all in the list under the numbers given. The window is by its dates. What it
  measures is the trouble: serious 1, moderate 7.

## Findings

### Serious

**S1. The coast's figures, and the marks of C1 and C2, carry each station's standing offset from its tables.**

- "Reading less prediction" is not the surge. At the Battery the sheet's own figure for the standing offset is
  +0.115 m (the 30 days' mean difference). That offset is the sea's rise since the datum's years plus the season,
  and it differs from station to station. From memory, and not checked: the sea has risen faster in the lower
  Chesapeake than at New York, so Sewells Point's offset will be the larger, perhaps 0.2 m or more.
- So C2's "0.50 m or more" at Sewells Point could hold with 0.3 m of this storm, and C1's at Boston with 0.4.
  A line would hold for a reason that is not the storm.
- The picture of the coast would also carry a slope from north to south that is not the storm's.
- The sheet says "No background is taken off here" and prints the middle value of the morning of the 25th
  beside each figure. That morning stood under very high pressure at New York (1033 hPa at its start and 1040 by
  13:00 at the Battery, in my report on the tide score), which pushes the sea down. It is not a fair background.
- **Do instead:** measure the coast as the Battery's surge is measured. For each station fetch one more month
  of six-minute readings and predictions (23 October to 22 November: one request each, 106 more in all), take
  off the mean of reading less prediction over those 30 days, and set C1, C2 and C3 on what is left. Then set
  the marks and odds afresh.

### Moderate

**M1. The months in hand already say something about how often, and the sheet does not say it.**

- By the sheet's own measures on the thirteen months in hand (`s38/inhand38.out`): a storm tide of +1.62 on 26
  September 2026, two months before this one's +1.70. And surges of +0.98 on 19 December 2025 and +0.97 on 26
  September 2026, beside this one's +1.10.
- So in one year of hours the surge of a metre, give or take a tenth, came three times, and this event is the
  largest of the three by 0.12 m.
- The sheet lists those readings as seen. It does not say what they show, and W3's "one in two years or so" at
  50% leans against it.
- **Do instead:** put those three figures in "seen", and set W3's odds with them in view. If a year like this
  one is ordinary, the event stands near the hundredth by surge, not the fiftieth.

**M2. W1's and W2's odds are not what "somewhere from tenth to thirtieth" gives, and the two are one figure
with two marks.**

- Evenly from tenth to thirtieth puts "twentieth or better" at about a half and "tenth or better" at about one
  in twenty. The sheet has 60% and 30%.
- For what it is worth, and from memory only: with the sea's rise taken off, I would guess twentieth to
  fortieth. I have seen nothing you have not.
- **Do instead:** restate the belief or the odds so that they agree. Say in the sheet that W1 and W2 are one
  rank read against two marks and will not be counted as two.

**M3. The void rules are not in the program, and its "void" means something else.**

- The sheet: a W line is void with fewer than 60 years of hours. The program never tests that.
- The program prints "void" when the event is not found among the first 400 events. That should be "failed".
- W3 rests on the surge, which needs predictions as well as readings. Its floor should be 60 years of hours
  with a surge figure.
- C3: by the sheet a C line is void if its station gives no figure. The program prints "failed" if Kings Point
  gives none.
- No rule says how many of the 53 must give a figure for C3 to stand, or what a tie is.
- **Do instead:** write the floors into the program; search for the event without a cap; give C3 its void rule,
  a floor of stations (say forty), and a tie rule.

**M4. The files the event is read from are rewritten every day, and the record's end is not pinned.**

- `rank.py` reads the Battery's six-minute files in `~/tides/data`. The daily tide loop refreshes the latest of
  them at about 18:05 UTC. By the time the sheet is scored the file will run past 28 November, and the
  service may have revised the preliminary readings of the storm itself.
- **Do instead:** at sealing, copy those files into the surge folder, fingerprint them in the sheet, have the
  program read the copies, and cut the series at 18:00 UTC on 28 November 2026.

**M5. Gaps do more than the sheet says.**

- The rule of 300 days in the year before takes about ten months after every gap out of the storm-tide list.
- A gauge often fails at the height of a great storm. Such a storm is then in the list at too low a figure, and
  nothing marks it.
- **Do instead:** have the program print every gap of more than three days by its dates, the years of hours
  lost to the year-before rule, and a mark on any listed event with a missing hour within six hours of its
  peak. Consider one more rule, written now: where the year before lacks 300 days, use the year after.
- **May say** in "What the answer will be worth": "A storm in a gap, in the ten months after one, or with its
  peak hours missing is not counted or is counted too low."

**M6. What the page may not say is not written, and "can only be lower" is not the whole of it.**

- "About once in so many years" is the years of hours over the rank, this event included. It is a count, and
  it is loose: twenty events are known to about a quarter either way.
- Gaps can only push the event lower in the list. Verification of its own readings, and the old predictions,
  can move it either way.
- **Do instead:** add a list of what the page will not say:
  - a return period, or "a one-in-so-many-years storm";
  - "the highest since" any date, unless the program prints that date;
  - a rank by the water's height as it stood, which this sheet does not reckon;
  - anything about climate or a trend, the tables by decade included;
  - anything about damage, flooding, warnings, or the storm's name, kind or track;
  - the names of old storms beside the list's dates, unless a searcher has traced them;
  - feet, or flood stages;
  - "one of the ten highest" without its measure beside it: above the average level of the year before.

**M7. C3 can fail for river water.**

- Among the 53 are gauges far up tidal rivers: two on the Hudson above the Battery (8518962, 8518979), five on
  the Delaware above Reedy Point (8540433, 8545240, 8546252, 8539094, 8548989) and two on the Potomac (8594900,
  8635027). After a storm with rain, reading less prediction there can stand high for days with no surge in it.
- The sheet says the rivers "can outdo it". Then C3 does not test where the surge was largest.
- **Do instead:** name those nine by number in the sheet, report them apart, and set C3 on the rest.

**M8. Nothing checks that a six-minute reading on the hour is the same thing as a verified hourly height.**

- The files in hand hold verified six-minute readings to about the end of October 2026 and preliminary ones
  after (90,480 and 6,663 by their own marks). The service's hourly heights will overlap them for a year.
- **Do instead:** have the program print, for the hours both give, the largest and the mean difference. If they
  are the same numbers the event is like for like with the record; if not, the page must say by how much.

### Minor

1. **Hourly sampling favours this event a little.** Its peak stood on the hour: +1.825 by the hour and by six
   minutes. The other events in hand lose 1 to 3 cm by the hour. **Do instead:** print the events within 0.05 m
   either side of it and the rank it would have 0.03 m lower.
2. **Old predictions.** From memory: the tide's timing in this harbour has shifted over the century as well as
   its range. A quarter of an hour's shift alone puts up to 9 cm into reading less prediction at
   mid-tide. So old surges are inflated at random, which pushes this event down the surge list. The sheet's "a
   little off" should be "by several centimetres".
3. **The harbour's own tide.** From memory (Talke and others, 2014, not opened): storm tides here have grown
   beyond the sea's rise. If so, "once in so many years" over the whole record understates how often the like
   comes now. One sentence of caution, marked as from memory until traced.
4. **Outcomes not covered:** W1 holds and W2 fails; W3 holds; a void C line; W3 void while W1 and W2 stand.
5. **The fetch.**
   - Log each file's first and last time stamps with its row count. Stamps are not values, and they show a year
     cut short. The 2001 probe has 8,759 rows where the year has 8,760 hours; the stamps will show whether
     every year lacks an hour.
   - Fetch once more any year with no rows or ending before 31 December, and log both counts.
   - Stop after three failures in a row, so that a refusal is not met with two hundred more requests.
   - "Kept" should mean the file holds a data row, not that it is longer than 200 bytes.
   - An error text saved as data does no harm to `rank.py`, which takes only lines that begin with a date.
   - No hour can come twice: each request is one calendar year.
6. **The coast's window** starts on the 25th though the 24th is fetched. Say why, or use it. A station without
   the datum asked for will give no figure.
7. **"Seen" should add:** the datums page's other entries (the highest tide the tables can give, the lowest
   level on record and its date); that the readings in hand are verified to about the end of October 2026;
   that the event's peak stood on the hour; and that "about 0.3 m in a century" is from memory.
8. **"(preliminary)" in the program's lists** is put on every hour taken from the six-minute files, most of
   which are verified. Read the files' own mark.
9. **Predictions for the late hours.** The sheet says six-minute predictions on the hour; once fetched, the
   program will use the year's hourly file. The event's surge may then differ in the third decimal from the
   sheet's +1.097. Say so.
10. **The tables by decade and by month** are printed "for the record". If they stay, print the years of hours
    in each decade beside the count, and see M6.

## The six questions, shortly

1. **The measures:** sound for the Battery; the table above, and M4, M5, M8.
2. **The programs:** `rank.py` does what the sheet says in its measures; M3 and M4 are where it does not.
3. **Lines, marks, odds:** S1 for C1 and C2; M1 and M2 for the odds; M3 for the void rules; M7 for C3. C3's
   mark is not known to you: what you have seen is that Kings Point leads five others, and the sheet says so.
4. **Worth and outcomes:** M6 and minor 4. One consequence goes further than its line by a word: "one of the
   ten highest in the record" needs its measure beside it.
5. **The fetch:** minor 5. One a second with a plain client name is fair; a second more a request would cost
   three or four minutes.
6. **Seen and unsaid:** M1 above all; minor 7.

## What I did not check

- Any hourly height before October 2025, by the rule. So I cannot say where the gaps are, when the record
  begins, or where the event will stand.
- The service's limits on requests, beyond what the probes show.
- The coast program's reading of real files; none exist yet.
- The sea's rise at Sewells Point and Boston, the harbour's tide over the century, and the storms I named: all
  from memory.
- The terms beyond the sentences the sheet rests on, which are in the saved page as the sheet gives them.

Nothing of mine is running. Files: `s38/inhand38.py`, `inhand38.out`.

---

# Second look at the surge sheet as mended, before sealing (thirty-third check)

Started 02:33:30 UTC, 29 November 2026; finished 02:36:39 UTC (both from `date -u`). Nothing above this line was
changed. Read: `~/surge/sheet-draft.md` (sha256 begins `ebd2c9106e11e018`), `src/rank.py` (`34b3a6592fa1d24a`),
`src/coast.py` (`2c21ef748bf0d6d3`), `src/fetch_battery.py` (`fcacababdc73ae94`), `rank_inhand.out`. Run:
`rank.py --inhand` and `coast.py` without `--fetch`, and nothing else of yours. No network. Nothing was fetched:
`data/` is empty and `coast/` does not exist. I opened no reading the rule forbids.

**This reading: 0 serious, 1 moderate, 9 minor.** The serious finding and the eight moderate ones of the first
reading are mended, and the programs do what the sheet's words say. One thing is new and worth mending before
the fetch: on the coast a single six-minute reading can decide a line.

Outputs: `s38/rank_inhand_mine.out`, `s38/test38.py` and `test38.out` (the two functions of `rank.py` on made-up
series).

## 1. The programs against the sheet's words

**`rank.py`**

- **The in-hand copies.** The 29 files in `inhand/` are byte for byte the Battery's files in `~/tides/data` as
  they now stand. `rank.py --inhand` gives `rank_inhand.out` byte for byte: +1.697 and +1.097 at 02:00 UTC on 27
  November, the other in-hand events as the sheet lists them, and 667 hours marked preliminary by the files' own
  last column.
- **Nothing after 18:00 on 28 November** can be read: the series ends at that hour and later rows are dropped.
- **The trailing means.** I lifted the function out by its text and tried it against a plain loop on a made-up
  series with gaps: 400 hours for each of the two windows, none differing.
- **The events loop.** On a made-up series with planted peaks it sets aside a second peak thirty hours from a
  larger one, ranks the rest in order, finds the event at the very end with its window cut short, and gives its
  rank as one more than the number above. With thirty asked for it lists thirty and the event. With the event's
  hours missing it runs to the end of the series and returns no rank, which the lines print as "void (the event
  has no figure)".
- **The marks.** Fifty, twenty and a hundred, ends included. Void when fewer than 60 years of hours carry the
  measure's own figure, or when the event has none. As the sheet says.
- **The gaps, the lost year, the star and the comparison** of six-minute readings on the hour with verified
  hourly heights are all printed. Gaps are those of 72 missing hours or more.
- **"The latest storm tide above the event's before it"** is printed with its date, which is what the sheet's
  rule on "the highest since" needs.

**`coast.py`**

- **The offset** is the mean of reading less prediction over the stamps from 00:00 on 23 October up to, not
  including, 00:00 on 22 November, and needs 4,800 pairs. **The surge** is the largest reading less prediction
  from 00:00 on 25 November to 18:00 on 28 November, 600 pairs or more, less that offset. As the sheet says.
- **The nine river stations** are the nine numbers the sheet names; the program checks that all nine are in the
  list of 53. They are in none of the lines.
- **Void and tie rules.** C1 and C2 void with no figure. C3 void with fewer than 30 stations that are not river
  stations, or with no figure at Kings Point; not settled when the two largest are within 0.005 m and one is
  Kings Point; otherwise held or failed. As the sheet says.
- Run without `--fetch` it reads nothing, prints 53 stations with no figure and three void lines, and fails
  nowhere.
- What the largest value rests on: moderate 1.

**`fetch_battery.py`**

- Row counts and first and last stamps only; a second request for an empty or early-ending year; a stop after
  three failures in a row; a file kept only if it holds a row. As the sheet's account says. Two small things:
  minors 2 and 3.

## 2. The marks and odds against what the sheet now says you believe

- **W1, 50%.** "Somewhere from twenty-fifth to eightieth" taken evenly gives 46% for fiftieth or better. Agrees.
- **W2, 12%.** By the same belief it is nearly nothing; 12% is the room you leave for being wrong. Fair.
- **W3, 40%.** "More than once a year on average" puts the rank above the number of years of hours, so below
  even is right. The mark is a rank and the belief is a rate: minor 1.
- **C1 to C3, 45, 40 and 40%.** You say you do not know, and the odds say so. C3's mark is not known to you:
  what you have seen is Kings Point ahead of five others before the offsets come off, and the sheet says that.
- No mark sits where you know the answer.

## 3. The outcomes and the forbidden list

- Every outcome now has its consequence, void and not settled included. Two words to tighten: minors 5 and 6.
- The forbidden list is the one I gave, and "one of the fifty highest" carries its measure. Two things to add:
  minor 7.

## Findings

### Moderate

**M1. On the coast one six-minute reading can decide a line.**

- A station's surge is its single largest reading less prediction. The storm's readings are preliminary, and
  preliminary six-minute readings can hold a stray spike.
- One spike of half a metre at Boston or Sewells Point would make C1 or C2 hold. One at any of forty-odd
  stations could take C3 from Kings Point.
- The program prints the hours at 0.5 m or more beside each figure, so a spike would show. But the verdicts
  would already be printed on it.
- **Do instead:** let a station's figure be the fifth largest value of its stretch, so that the surge stood at
  or above it for half an hour. Or the largest of the values on the hour, as at the Battery. Say which in the
  sheet. At a real storm's peak the difference is a centimetre or two.

### Minor

1. **W3's mark is a rank, the belief behind it a rate.** "A hundred" means once a year only if the record has a
   hundred years of hours. With seventy, the same rate gives rank seventy and the line holds more easily. **May
   say** in the sheet: "the marks are ranks, whatever the record's length". Or mark W3 by the rate.
2. **The second request overwrites the first.** If a year comes back whole to its last gap and the second
   answer is an error text, the year is lost. **Do instead:** write the second answer beside the first and keep
   the one with more rows; log both counts.
3. **Comment against code.** The head of `fetch_battery.py` says a 2026 file is asked for again if it ends
   before 30 November; the code has 1 October. The code is the sensible one.
4. **How soft the rank is, is still not printed.** If the event stands beyond thirtieth, its neighbours are not
   listed. **Do instead:** print how many events lie within 0.03 m above the event's figure, by each measure.
5. **"W1 fails: ... of a kind the gauge sees every year or two, and that my guess was too kind to it."** Rank
   sixty in a hundred years is once in a year and a half; rank a hundred and fifty is not "every year or two".
   And sixtieth is inside your own "twenty-fifth to eightieth". **May say:** "as often as the count gives; and,
   if it stands beyond eightieth, that my guess was too kind to it".
6. **"How far the surge of half a metre reached, north and south."** Say now what "reached" means: for
   instance the most northerly and the most southerly station, the river stations apart, with a surge of 0.5 m
   or more. Have the program print the two.
7. **The forbidden list.** Add the storm's path to "name or kind": the sheet itself reasons that it "came up
   from the south", which is fair for odds and not for the page. And add: the 1.2 m of the tide page, this
   sheet's +1.10 by the hour and the coast table's figure for the Battery are three measures of one surge; the
   page names each where it uses it.
8. **The sheet's words on predictions.** For hours without an hourly prediction the program takes the
   six-minute one on the hour. The sheet does not say so. One clause.
9. **Two things for the sealing.** The run on made-up files is not in the sheet; say it there, as on the haze
   sheet. And fingerprint `meta/stations.json` and `rank_inhand.out` with the programs and the 29 copies: the
   station list decides which stations are in C3.

## Still open from the first reading, by your choice

- Using the year after where the year before lacks 300 days: not taken. The program prints the years of hours
  lost to the rule, which is enough to judge it afterwards.
- A second request for a short file on the coast: not there. A short month shows as "no figure" with its
  counts, so nothing passes unseen.

## What I did not check

- Any hourly height before October 2025, or any other gauge. So nothing here says where the event will stand.
- The programs on fetched files; there are none. I tried `rank.py`'s two functions on made-up series and read
  `coast.py`; I did not rebuild your made-up century or coast.
- Whether the service gives six-minute readings and predictions for every one of the 53 stations on the datum
  asked for.

Nothing of mine is running. Files added: `s38/rank_inhand_mine.out`, `s38/test38.py`.
