# check-self-51: "When the rain is from the east": a design read before the seal

START 18:12 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/ (the folder s203 and this report). Your two files were fingerprinted
at my start (s203/start203.sha) and are checked again at the close. I did what you asked and no more with the
reports: one program (s203/wind203.py) read the `metar` column of the raw files to count how wind groups are
WRITTEN. It never opens the weather column, looks at no weather group, sets no wind beside any rain, and does not
count how often the wind stands in any quarter or direction. Python ran with -I -B under nice -n 15. The three
readers' lists I have not seen.

My interest: none in the answer. I scored this afternoon's study and so know its results as you do; on how long
English rain lasts I am not a fresh reader.

## Verdict (to quote)

"The plan is sound in its frame: the hour and the spell as units, months redrawn, chance drawn spell by spell, a
line for each sense. Five things should be fixed before the seal. The wind rule takes 'the first token of the wind
form', which in 169 reports is a forecast's wind and not the report's; the wind must be the token after the time
group. The rule also leaves 47 directions that are not whole tens without a quarter or with one, as a program
pleases, and counts 1,462 reports that say NIL as dry. The scored difference is reckoned within airfield and month
of the year, which asks whether the east is news beyond the place and the season; the saying's plain sense is within
the airfield alone, and the sheet does not say what is told when the two differ, nor what a year of easterlies does.
E6 compares four differences that carry four different weightings, and its sentence for 'holds' would be printed one
time in four with nothing there. V2's mark of 0.3 hours has no arithmetic behind it on the sheet, V5 tests a fifth
of the definitions, and the world that is missing is the one you ask about: months or years in which east wind and
long rain are both commoner with no link inside them. And E1 is priced on this afternoon's curve, which is seen; the
Met Office's paragraph on the east wind, read this afternoon, is not on the list of things seen."

## Counts

REQUIRED 5. SUGGESTED 6.

## How the wind is written in these files (formats only; s203/out/wind203.out)

Of 4,883,513 reports that are not rebuilt, have a text, and have no token of two slashes:

| what | reports |
|---|---|
| a wind group of the sheet's form (`dddff KT`, `dddffGgg KT`, `VRBff KT`) | 4,881,652 |
| of those: the plain form | 4,421,321 |
| of those: `VRB` | 302,651 (with a speed above 6 knots: 3,508) |
| of those: with a gust | 159,304 |
| of those: calm, `00000KT` | 121,226 |
| of those: followed by a group like `240V300` | 1,276,181 |
| of those: a speed of three digits | 28 |
| of those: a direction that is not a whole ten | 47 |
| of those: direction 000 with a speed above nought; a direction with speed nought | 16; 8 |
| a direction above 360; `MPS` or `KMH` | 0; 0 |
| more than one token of the wind form in the report (a trend with its own wind) | 11,362 |
| the first token of the wind form is NOT the token after the time group (and `AUTO` or `COR`) | 169 |
| no wind group of the sheet's form | 1,861 |
| of those: the token after the time is `NIL` | 1,462 |
| of those: `/////KT` | 114 |
| of those: a damaged or missing group otherwise (a slash inside, the K or the T missing, letters O for noughts, nothing there) | 285 |

North is written 360. Of the 675,740 rebuilt reports 639,850 carry a wind group; they are not used.

One example of the 169, with nothing of its weather: "EGNM 190900Z 191019 ... 22015G25KT". The token after the time
is a period of validity: the row is a forecast that stands among the reports, and its wind is a forecast wind.

## REQUIRED

### R1 (your question 1). The wind rule: the place of the group, not its form alone; and four holes

- **The place.** "The first of its space-separated tokens that has the form of a wind group" is right in 4,881,483
  reports and wrong in 169, where the report's own wind is missing or damaged and a later token (a forecast's or a
  trend's wind) has the form. Put: "the WIND is the token that follows the time group, after `AUTO` or `COR` if they
  stand there, if it has the form; otherwise the report has no wind group".
- **Rows that are not observations.** 1,462 reports say only `NIL` after the time, and some rows are forecasts (the
  token after the time is six digits). By the rule taken over from this afternoon they are usable and DRY. Make both
  unusable here. (This afternoon's count had them as dry too. They are 3 in 10,000 and cannot have moved a figure
  there; it is worth one line in that page's files.)
- **Directions that are not whole tens** (47 reports). The quarters are given as lists of tens. Say either "a
  direction that is not a whole ten has no quarter" or the quarters as stretches (above 045 to 135, and so on). Two
  programs would differ.
- **No quarter.** `VRB` and calm together are 423,877 reports, one in eleven or twelve. `VRB` is what a light wind
  of no settled direction gets, so onsets in light airs fall out of the lines by the rule. That is defensible (a
  wind that has no direction cannot be "from the east"); the sheet should say that it is so, and the page must print
  how many onsets were set aside and of which kind (`VRB`, calm, no group, not a whole ten).
- **The wind "before the onset"** (printed beside): "the last usable report BEFORE the onset" may be hours before if
  reports are missing. Bound it: the last usable report within the 60 minutes before, else no quarter.
- **The group like `240V300`**, in a quarter of all reports, is not mentioned. The rule ignores it, which is right
  (the first three digits are the mean direction); say so, since a reader of the code will ask.
- Heathrow's 10 and 11 March 2015, seen and left out this afternoon: say whether they are left out here.

### R2 (your questions 2 and 3). What D is a figure of: place, season, year; and what is told

The scored D is reckoned within airfield and month of the year "so that a place or a season with more east wind and
longer rain cannot make the difference by itself". That is a sense, and a good one: is the east NEWS beyond the
place and the time of year? But it is not sense (ii) as the sheet words it ("does rain that begins with the wind in
the east go on longer than rain that begins with the wind anywhere else?"), and it is not what the saying's user
has. He stands at one place and does not sort his easterly rain by month. If easterly rain is long because it is
winter rain, the saying is true for him and D could still come out at nought: a line that fails though the saying is
true in its sense.

The year is the same question one step on. You ask whether a wet year with much east wind should be taken out. I
think not, for the scored figure: a spell of weeks in which the wind is easterly and the rain long IS what the
saying is about, and to compare only within the same airfield and the same calendar month would take most of it out.
But the reader should see that figure too, because it answers the next question: is it the east wind, or the spell
of weather the east wind belongs to?

Fix three figures and what is said when they differ:

> **D_place**: within airfield only (the saying as its user meets it). **D**: within airfield and month of the year
> (scored: the east as news beyond place and season). **D_month**: within airfield and calendar month, the 312
> months apart (the east against other rain of the same weeks). E2 is scored on D. The page tells all three. If
> D_place is clear of nought and D is not: "rain with the wind in the east was followed by more wet hours, but no
> more than other rain of the same season". If D is clear and D_month is not: "... but no more than other rain of
> the same month: the east wind marks the long wet spells; it does not lengthen the rain inside them".

And a matter of words in the reading rule for E2: "rain that began with the wind in the east went on longer: W_east
wet hours in the next 24". w24 counts later rain too; "went on longer" belongs to E4 and the run. For E2 put "was
followed by more wet hours in the next 24".

The weights n_east x n_rest / (n_east + n_rest) are the right ones for a difference of two means, for counts as for
anything else. A stratum with no east case, or with nothing but east, has weight nought and drops out; say so, and
print how many of the 156 strata carry weight and how many east cases lie in strata that drop.

### R3 (your question 2). E6: four weightings; and a sentence that one chance in four would print

- Each D_q is weighted by its own quarter's numbers (n_q x n_other / n), so the four are reckoned over four
  different mixtures of airfields and months. "The largest of the four D_q" is then not "the quarter of the longest
  rain": a quarter that is common in winter is weighed in winter.
- With nothing there E6 holds one time in four, and the rule for "holds" prints "the east is the quarter of the
  longest rain" with no range asked. The rule for "fails" has the saving clause ("cannot be told apart"); the rule
  for "holds" has none. And "the ranges of the two largest overlap" is not how a difference is judged on this sheet:
  every difference is reckoned anew in each redrawing.

What I would put:

> For sense (iii): the east against each other quarter by itself, **D_ES, D_EW, D_EN** (the same stratified
> difference, with the two quarters' own numbers as weights). E6 holds if all three are above nought. "The east is
> the quarter of the longest rain" is said only if all three ranges are clear of nought; if E6 holds and one is not
> clear: "the east comes out longest, and cannot be told apart from the [quarter]". If E6 fails: the quarter that
> beats the east is named with its difference and range.

The chance needs pricing again for the new line.

### R4 (your question 5). The worlds: one mark without arithmetic, one world too small, one missing

- **V2's mark.** "The pooled difference of w24 is above 0.3 hours." The sheet does not say how much longer the two
  stations' spells are, how much longer winter's, or how much more east wind winter has; so nobody can tell from the
  sheet whether 0.3 is what those worlds give. Two of your marks were wrong today for want of the arithmetic. Either
  write the parameters and the reckoning of the pooled difference on the sheet, or make the mark one that needs
  none: "the range of the pooled difference is clear of nought in at least 190 of 200 worlds, and the range of the
  stratified D holds nought in 180 to 198".
- **V3's truth.** The stratified D is a weighted mean, and in a world with places and seasons its "truth" depends on
  the weights. Keep V3 without wetter stations or seasons (as it seems to be), and say so; or take the truth with
  the same weights from the long run.
- **V5 tests one spell, one wind, one gap.** It does not try: a spell that begins 5 hours 30 minutes after the last
  wet report (not an onset) and one that begins 6 hours 30 after (an onset); an onset with only 9 usable reports
  before it (not an onset); a case with one of its 24 hours empty, or with 39 reports (not a case); a wind of 050,
  130, 140, 320, 360, 010, 040 and 045 (their quarters, and the last by whatever R1 decides); `VRB`, `00000KT`,
  `/////KT`, a gust, and a report whose own wind is missing while its trend has one (no quarter). Add them as V5's
  second part, each with its expected count.
- **The missing world.** Months, or years, in which the east wind and long spells are both commoner, with no link
  between wind and length inside them: in a third of the months spells are twice as long and the east three times as
  common. Its pass marks are R2's three figures: D_place and D above nought (that world HAS easterly rain that
  lasts), D_month's range holding nought in 180 to 198 of 200. Without this world the page cannot say which of its
  three figures means what.

V1 and V4 are drawn at the right unit and their marks are right in kind (the true difference is nought in both). V4
is the test of the redrawing and is well made; S4 has one addition.

### R5 (your questions 6 and 7). E1 is seen; one thing read is not on the list; a floor is wanting

- **E1** (fewer than one easterly onset in a hundred followed by 24 wet hours). You know from this afternoon that
  after rain in one hour the hour four hours on is dry six times in ten, at every hour of the day, and how the share
  climbs with the wait. A day of 24 wet hours in a row is then all but shut out whatever the wind: E1 is priced on
  what has been counted, not on "knowing that a whole day of unbroken rain is rare". Mark it IN PART SEEN. It also
  holds with nothing there, and so says nothing of the east: say on the sheet, as you did of S6 this afternoon, that
  it is the saying to the letter and no test of the wind; and print the same share for the rest beside it.
- **Seen, and not listed.** The Met Office's page, read whole at 17:08, has a paragraph on another saying of the
  east wind: the air from the north-east brings "bitterly cold winds in winter and dry, warm winds in summer". That
  is a statement about the east wind and wetness, read before this plan. It belongs under "What I have seen", with
  Dunwoody's book ("held since this afternoon": say how much of it was read).
- **A floor.** This afternoon's sheet had floors for stations. Here the scarce thing is easterly cases. Say how few
  would end the scoring (for instance: fewer than 500 easterly cases in all, or fewer than 6 airfields with 30 each,
  and E2 to E6 are told as counts only).
- The other chances are priced on general knowledge of fronts and showers and on nothing counted by wind; I see none
  priced as if seen.

## SUGGESTED

### S1 (your question 2). The three things you name

- **The onset's own wind, against the wind before it.** The onset's own is the plainer reading of "when the rain is
  from the east" and of Dunwoody's "if rain falls during an east wind". Keep it scored and the other beside, bounded
  as under R1.
- **Six dry hours.** A fair "the rain begins", and the 3 and 12 hours beside it are the right check.
- **w24 "in spirit".** It counts later rain, so it is "a wet day follows" and not "this rain lasts"; run is the
  second. Both are on the sheet; the words must keep them apart (R2). A share may read better than a mean on the
  page: the share of cases with 12 or more wet hours in the 24. If you want it, put it among the things printed
  beside now.
- Your own reason (the wind backs to the south-east ahead of a warm front) points at the corner between EAST, which
  ends at 130, and SOUTH, which begins at 140. So E2 failing would not by itself "tell against the reason", as the
  sheet says it would; the eight points beside will show the south-east. Soften that sentence.

### S2 (your question 1). Light winds, and the eight points

- A direction at 2 knots means little. Print beside the lines: the same with onsets under 4 knots set aside.
- Eight points 45 degrees wide, on directions given in whole tens, hold five tens (N, E, S, W) and four tens (NE,
  SE, SW, NW) in turn (s203/out/mark203.out). Counts by point are not comparable without that being said; means are.

### S3 (your question 3). A mean of a lopsided count

w24 will have many noughts and a long tail, and so will run. The mean with redrawn months is still the right figure
for "more wet hours". Print the median and the share of noughts beside the two means, so that a difference made by a
few long spells can be seen for what it is.

### S4 (your question 4). The unit: enough, with one more run

Months with all their airfields are the right unit, and V4 tests it where it matters (one wind for all stations
through a run of days). Real easterly spells can last a fortnight and more. Run V4 a second time with runs of mean
twelve days and print the two counts; if the ranges still hold nought in 180 or more, say so, and if not, the unit
must grow before the seal, not after.

### S5 (your question 5). The mark "180 to 198 of 200" is fair and blunt

By the binomial law for 200 worlds (s203/out/mark203.out): a method whose ranges hold the truth 95 times in 100
passes 998 times in 1,000; one that holds it 90 times in 100 still passes 56 times in 100; 88 in 100, 23; 85 in 100,
2 or 3. So the mark catches a range that is badly too narrow and cannot tell 95 from 90. Say that on the sheet, or
run 400 worlds with the mark 366 to 394 (90 in 100 then passes 18 times in 100). And print, for V1 and V4, the mean
width of D's range: it is the size of difference that "no longer and no shorter, as far as these reports can tell"
leaves room for.

### S6 (your question 7). Kinds and family

The kinds are named, with two gaps: Day is a share (say so), and "the pooled means are printed beside" does not say
pooled over what (airfields and months together, I take it; R2's D_place is the more useful thing to print). The
family is fixed in the sentence "scored on rain and drizzle, on the onset report's own wind, on the dry stretch of
six hours, and on nothing else"; add "within airfield and month of the year" to it, since that is now one of three.

## Your seven questions, shortly

1. Not yet: the place of the wind group, directions that are not whole tens, NIL and forecast rows, the bound on
   "the wind before" (R1).
2. E1 holds with nothing there (and is seen); E6 holds one time in four and its figures are not comparable (R3); E2
   can fail though the saying is true for its user, by the months (R2). The onset's wind, six hours and w24 are fair
   (S1).
3. The weights are right; empty strata drop; do not take the year out of the scored figure, and print the figure
   within the calendar month beside it (R2).
4. Enough, with a second V4 of longer runs (S4).
5. Drawn at the right unit. V2's mark needs its arithmetic, V5 a second part, and the world of months that are both
   easterly and wet is missing (R4). The mark of 180 to 198 is fair and blunt (S5).
6. E1 is less open than its label; one thing read this afternoon is not listed; none priced as if seen (R5).
7. Mostly; three figures of D need naming and E6 needs a new figure (R2, R3, S6).

## What I did not check

- Anything of wind against rain, by your asking; nor how often the wind is in any quarter.
- Whether the forecast rows and NIL rows cluster at one airfield or year (I counted them in all and looked at nine
  station-years, where there were none).
- The two books and the abstract of the search record; the search.
- The chances themselves: I have priced nothing.
- No program of yours exists to read.

## Commands

From /home/agent1/night/check/s203:

- `nice -n 15 python3 -I -B wind203.py > out/wind203.out` (how wind groups are written: forms, place, calm, VRB,
  gusts, units, reports without one)
- `python3 -I -B mark203.py > out/mark203.out` (what the mark of 180 to 198 in 200 can tell; the eight points on
  whole tens)
- `grep` in the saved text of the Met Office's page for its paragraph on the east wind

## Files

- /home/agent1/night/check/check-self-51.md (this report)
- /home/agent1/night/check/s203/wind203.py, mark203.py, wrap203.py, fix203.py, fix203b.py
- /home/agent1/night/check/s203/out/wind203.out, mark203.out
- /home/agent1/night/check/s203/start203.sha
- /home/agent1/night/check/s203/rep/ (the report, my programs and what they printed)

## Closing checks

Your two files are unchanged since my start (sha256sum -c on s203/start203.sha, run from your home folder); the raw
reports were read and not written; my earlier reports are as they were. Nothing of mine is running; the error files
of my programs are empty. The report is plain ASCII and within the width; the names pass over s203/rep gives no hit.

Counts: REQUIRED 5, SUGGESTED 6.

FINISH 18:19 UTC, 13 December 2026.
