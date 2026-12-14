# check-self-55: the sealed sheet on the veering and the backing wind, scored by a program of my own and attacked

START 21:41 UTC, 13 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under ~/night/check/s207/ and this report. Your files are as they were. One process at a
time, one thread, at low priority. I did not open src/veer.py at all, nor src/east.py. I opened out/real.out only
after my own figures were made and written down (s207/out/score207.out of 21:46:27; s207/out/mine-before207.txt of
21:46:42, a copy with the time in it); out/real.json I did not open. Before that I read the sealed sheet, the first
draft, the three readers' lists, out/worlds.out and out/looks-by-year.out. The raw reports were read where they lie;
my reading of them (two tables, 47 MB) stays in s207/work and is not in s207/rep.

## My interest

I read the first draft (check-self-54) and six of its mends came from me, so an agreement between my program and
yours is partly an agreement between me and my own advice. And one thing I advised then has not come true (below): a
checker has an interest in telling that as a refinement. I tell it as a miss.

## A miss of my own

In check-self-54 I gave you the rule of the hours with the words "a veer by morning, a backing by evening" on
settled days, and built a made-up world on it in which F_BV changes sign between forenoon and evening. No change of
sign came. Half of the premise is wrong for these reports: forenoon veers are commoner before a dry day, but evening
backings are commoner before rain (Part 3 a). I also guessed F2 "less likely than its price"; it held with the
largest difference of the dry lines.

## Verdict (to quote)

"Two programs agree again. Written from the sheet's words and run before I opened yours, mine gives the same eleven
airfields and used years, the same 2,064,578 looks with the same number of each kind and each class of turn, the
same ten scored figures and F_then to the last printed digit, the same eight stretches, and the same ten verdicts
and reading sentences; the ranges agree within 0.002 (0.01 of an hour). The twelve reckonings beside that I made
come out the same too. The mend is what my R1 to R6 and the three readers asked. The result stands up to what I
threw at it: the years left out one by one give the ranges their width again; four classes of speed are enough; the
showers that fall between reports, as far as the groups of recent rain can tell, carry none of it; and with the
wind's place three hours later held fixed, and with both places taken together, the turn still tells. Three
sentences of the reading rules say more than the figures. 'It holds at every hour' is true of the contrast and hides
that its veering half belongs to the forenoon: against a steady wind a veer is worth 4 to 5 looks in 100 from 06 to
11 h and 1.5 in the dead of night. The rule expected the daily round as a change of sign, and so did I; half of that
premise was wrong, for the evening backing is no mark of a dry day. 'Less often after a veer than after a backing',
just after rain, is 60 times in 100 against 67, where 33 is the common run. And 'sooner over' is said of a count of
wet hours."

## Counts

REQUIRED 3. SUGGESTED 7.

## PART 1. The sheet scored by my program

My reading of the reports is that of check-self-52 with one mark added (a group of recent falling water in the
report's text); the looks, kinds, classes, strata, redrawings and figures are new, from the sealed sheet's words
(s207/looks207.py, score207.py).

**The count.** Kept: eleven (not Exeter, not Southampton). Used years: Heathrow 26, Gatwick 26, Stansted 19,
Birmingham 19, East Midlands 23, Manchester 23, Liverpool 23, Leeds Bradford 22, Newcastle 23, Bristol 23 and
Norwich 14 years. Looks 2,064,578; complete 1,993,504; complete through 24 hours 1,933,785. All equal to your count
before the seal, year by year. No year stands near the mark of 300 in a stretch.

| | backed | veered | steady | slight | exactly 180 | no turn | all |
|---|---|---|---|---|---|---|---|
| dry | 128,185 | 124,548 | 603,639 | 206,997 | 319 | 385,959 | 1,449,647 |
| just dry | 21,956 | 44,853 | 121,104 | 42,484 | 92 | 38,984 | 269,473 |
| wet | 21,889 | 33,589 | 113,193 | 36,250 | 130 | 35,415 | 240,466 |
| of no kind | 7,710 | 8,268 | 37,872 | 12,753 | 18 | 38,371 | 104,992 |
| all | 179,740 | 211,258 | 875,808 | 298,484 | 559 | 498,729 | 2,064,578 |

Yours are the same, with the 559 looks of exactly 180 counted among "no turn" (499,288).

**The figures.** Mine first; yours is given only where a printed digit differs.

| figure | mine: value (the two weighted means) | by months | by years | THE RANGE | yours where it differs |
|---|---|---|---|---|---|
| F_BV | +0.096 (0.389 against 0.293) | +0.085 to +0.104 | +0.088 to +0.102 | +0.085 to +0.104 | range from +0.086 |
| Q_BV | 1.326 | 1.293 to 1.357 | 1.297 to 1.349 | 1.293 to 1.357 | 1.292 to 1.356 |
| F_night | +0.091 (0.440 against 0.349) | +0.072 to +0.110 | +0.069 to +0.113 | +0.069 to +0.113 | +0.068 to +0.112 |
| F_BS | +0.093 (0.404 against 0.311) | +0.084 to +0.101 | +0.085 to +0.100 | +0.084 to +0.101 | |
| F_VS | -0.030 (0.299 against 0.330) | -0.036 to -0.024 | -0.035 to -0.025 | -0.036 to -0.024 | to -0.025 |
| F_dir | +0.052 (0.364 against 0.312) | +0.042 to +0.060 | +0.045 to +0.057 | +0.042 to +0.060 | |
| F_then | +0.112 (0.400 against 0.288) | +0.104 to +0.125 | +0.107 to +0.123 | +0.104 to +0.125 | |
| C_VB | -0.072 (0.597 against 0.669) | -0.085 to -0.059 | -0.084 to -0.061 | -0.085 to -0.059 | |
| G_VB | -1.84 (3.93 against 5.78) | -1.96 to -1.73 | -1.97 to -1.71 | -1.97 to -1.71 | |
| G_VS | -1.47 (3.98 against 5.45) | -1.57 to -1.38 | -1.57 to -1.38 | -1.57 to -1.38 | |
| G_dir | -1.32 (4.17 against 5.49) | -1.42 to -1.20 | -1.44 to -1.17 | -1.44 to -1.17 | to -1.18 |

Strata with weight are the same for every figure (3,168; 396; 10,119; 11,401; 16,498; 16,437; 3,133; 3,136; 10,744;
5,238).

**F_BV in the eight stretches, from 00 h.** +0.072, +0.091, +0.131, +0.078, +0.072, +0.082, +0.123, +0.119, every
one clear of nought. Yours the same; the ranges' ends differ by 0.002 at most.

**The verdicts.** F1, F1n, F2, F3, F4, F5, C1, W1, W2, W3: all ten HELD, by mine and by yours.

**The reading the rules give** (mine, made from the signs before I opened yours; yours is the same in every
sentence): F1 "more often after the wind had backed than after it had veered" (39 against 29 in 100), "taking all
hours together"; the hours: above nought in all eight and F1n holds, so "it holds at every hour"; F1n "in the dead
of night ... the backed wind was still the worse news"; F2 and F3 are (+, -): "both halves hold"; F4: 1.326 against
a guess of at least 1.25; F5 with F_then, both clear and above nought: "the turn tells more than either place"; C1
"less often after a veer than after a backing"; W1, W2, W3 as their sentences. The rule of recent rain is not
called: with the groups counted F_BV is +0.095, C_VB -0.070 and G_VB -1.82, all clear, by mine and by yours.

**Printed beside, made by mine as well, all equal to yours:** the plain shares and means of every class and kind;
F_BV within the four classes of speed (+0.094, +0.120, +0.129, +0.116); F_BS, F_VS and G_VS without the speed
(+0.037, -0.064, -1.51); and, for F_BV, C_VB, G_VB, Q_BV and the numbers of looks, each of: rain within 6 hours;
within 24; the turn over 6 hours; the sum of the steps; the lasting turn; no floor on the speed; a floor of 8 knots;
rain or drizzle only; turns of 40 and of 60; the two half-years; and the nine classes by size for dry looks
(s207/out/attack207.out, part 0). Not made by me: the sixteen pairs of quarters, the airfields one by one, Fitzroy's
case, and the other six figures of each reckoning beside.

**Choices the words left, and what the other reading gives.** None moved a figure.

- The 559 looks of exactly 180: I kept them apart from "no turn" in the plain shares; you count them in. The plain
  figures agree to three places either way.
- A group of recent falling water: I took a token of capital letters beginning `RE` whose remainder holds one of the
  nine kinds. My counts by airfield equal yours for all thirteen.
- The sum of the steps: a step of exactly 180 between two reports I took as no turn. The numbers of looks equal
  yours.
- The lasting turn: both turns must be there and neither exactly 180. Equal.
- A month drawn twice counts twice; the ends of a range are numpy's percentiles. Your draws are not mine, which is
  the whole of the differences in the table.

There is no difference to chase.

## PART 2. The mend

All six of my REQUIRED and every point of the three readers are met, in substance.

| asked | in the sealed sheet |
|---|---|
| R1: V2 as two worlds; F_BV by stretch with a rule; the daily round as one of the saying's own senses | V2a and V2b; the rule of the hours; and more than I asked, the line F1n and the hour (not the stretch) in the strata |
| R2: a wind with no memory; F_dir by tens; F_then and the reading of the pair | V4 (and V4b kept as a truth); tens; F_then with the four sentences |
| R3: the speed in the strata of the steady contrasts; a world for it | done; V6; the three printed without the speed |
| R4: nine outcomes of F2 and F3; a sentence for F4; F5's outcomes; "when it had been dry"; the looks just after rain | all nine; F4's sentence; F5's; the just-dry look as a kind with its own line C1 |
| R5: t - 180; the eight points; turns not whole tens; which looks; the reckonings beside | "itself included"; the points are gone (tens, and the east sheet's quarters); SLIGHT as a stretch; the sentence in capitals; each reckoning beside defined |
| R6: three things seen; W1 in part seen | all listed; W1 and W2 marked and priced again |
| readers: the wet lines want the place held fixed | W3 and G_dir |
| readers: showers between reports leave only a recent-rain group | the reckoning beside, with its rule |
| readers: the worlds' stations must share their weather; gaps | one weather for all stations; reports lost; two years lost |
| readers: "the wider of the two ranges" is not always the more cautious | the range now runs from the lower lower end to the higher upper end |
| readers: the sentences quoted plain shares | the weighted means are quoted |

**The foot, held against you where it deserves.**

- The pass mark. The first draft had 930 to 980 in 1,000, which is 558 to 588 in 600; the sealed sheet has 555 to
  588 and says "the pass marks are as the mend had them". The low end is half a look in 100 looser than the draft's.
  It rescued nothing: every count of out/worlds.out is from 562 to 581.
- What the outer range does. By years alone the ranges held nought, or the truth, 546 to 566 times in 600, and by
  months alone 553 to 575: ten of the 22 counts by years and two by months are under 555. Only the outer range of
  the two passes everywhere. That is the reader's mend at work, and the page should say that its ranges are the
  outer ones and why.
- Four stations for eleven, and the figures cut to what each world's mark needs: I cannot fault it; the worlds that
  matter most (V1, V2b, V4, V6) are whole.
- The tries of six and of twelve worlds: I have your word that nothing was changed on them, and nothing on the sheet
  that says otherwise.

## PART 3. The attack

Everything here was looked at after the scoring and after I had opened your output, was chosen by me, and is to be
told so (s207/out/attack207.out, attack207b.out, attack207c.out).

### (a) The hours: the round is there, in the veering half

Each half against the steady wind of the same strength, stretch by stretch (dry looks; your strata for F_BS and
F_VS):

| stretch | F_BS | F_VS |
|---|---|---|
| 00 to 02 h | +0.089 (+0.073 to +0.103) | -0.014 (-0.027 to -0.001) |
| 03 to 05 h | +0.108 (+0.090 to +0.123) | -0.016 (-0.030 to -0.001) |
| 06 to 08 h | +0.130 (+0.114 to +0.146) | -0.041 (-0.052 to -0.029) |
| 09 to 11 h | +0.080 (+0.063 to +0.096) | -0.047 (-0.057 to -0.036) |
| 12 to 14 h | +0.070 (+0.057 to +0.083) | -0.025 (-0.038 to -0.011) |
| 15 to 17 h | +0.082 (+0.065 to +0.097) | -0.021 (-0.031 to -0.010) |
| 18 to 20 h | +0.092 (+0.079 to +0.104) | -0.037 (-0.047 to -0.026) |
| 21 to 23 h | +0.102 (+0.087 to +0.114) | -0.029 (-0.042 to -0.015) |

The warning of a backing wind is at every hour, from +0.07 to +0.13. The comfort of a veer is three times as large
in the forenoon as in the dead of night, where it is under the size you called worth the name and its range all but
reaches nought.

Is the daily round the mark of a dry day? Of dry looks complete through 24 hours that have a direction at both ends,
the share veered and the share backed:

| | veered, 03 to 05 h | veered, 09 to 11 h | backed, 03 to 05 h | backed, 18 to 20 h |
|---|---|---|---|---|
| no wet hour in the next 24 (480,309 looks) | 0.089 | 0.212 | 0.108 | 0.148 |
| a wet hour in the next 24 (555,622) | 0.072 | 0.165 | 0.128 | 0.187 |

The forenoon's veer is there on both kinds of day and is larger before a dry one (+0.123 over the night's share
against +0.093). The evening's backing is there on both and is larger before a wet one (+0.059 against +0.040). So
the forenoon veer marks a dry day a little; the evening backing does not mark one at all. That is why no change of
sign came: the rule, and my world of check-self-54, gave the settled day both turns.

Where the round is strong it shows in F_BV as a dip about midday, not as a change of sign. April to September, by
stretch from 00 h: +0.047, +0.068, +0.135, +0.034, +0.048, +0.069, +0.118, +0.117 (the fourth: +0.011 to +0.057).
October to March: +0.107, +0.118, +0.127, +0.142, +0.114, +0.106, +0.135, +0.121. Winds of 4 to 6 knots now: +0.081,
+0.097, +0.138, +0.095, +0.037, +0.065, +0.106, +0.116.

So "it holds at every hour" is true and is not the whole truth. R1.

### (b) The turn, the place, and where the wind is going

Three looks, all on dry looks.

| what is held fixed besides airfield, half-year and stretch | backed less veered |
|---|---|
| the direction now in tens (F_dir with the stretch for the hour, all dry looks) | +0.052 (+0.043 to +0.060) |
| the same, on looks with a direction three hours LATER (111,116 backed, 107,271 veered) | +0.053 (+0.043 to +0.061) |
| and the point of the compass three hours later | +0.058 (+0.047 to +0.066) |
| and the direction three hours later in tens | +0.060 (+0.047 to +0.067) |
| and the class of the next three hours' turn | +0.056 (+0.045 to +0.064) |
| looks whose next three hours are dry too, rain in hours 4 to 12: the direction now | +0.052 (+0.043 to +0.060) |
| and the point three hours later | +0.060 (+0.049 to +0.068) |
| and the direction three hours later in tens | +0.062 (+0.050 to +0.070) |

(All but the first row, and the rows of (c), have ranges from 1,000 redrawings each way, not 2,000.) Where the wind
stands three hours on takes nothing from F_dir. The second block is there because rain itself shifts the wind: in it
the later wind is read before any rain has fallen. And the wind does not go on: the next three hours turn by +3.5
degrees on average after a backing and -2.7 after a veer. So for these reports V4b's reading, "the turn tells where
the wind is going", is not what makes F_dir, at least for the three hours next.

The turn against BOTH places at once. You are right that strata of now and then together leave nothing to compare.
What does work is a sum of parts: each look's outcome fitted as a part for the airfield, the month, the hour, the
class of speed, the direction now in tens, the direction then in tens, and the class of the turn. The last part is
what the turn tells beyond the rest, IF the parts add, which the sealed figures do not assume (ranges: each year
left out in turn):

| dry looks, share with rain12 | backed less steady | veered less steady | backed less veered |
|---|---|---|---|
| no place | +0.087 | -0.028 | +0.115 |
| the direction now | +0.049 | -0.017 | +0.066 |
| the direction then | +0.086 | -0.043 | +0.130 |
| both | +0.055 (+0.047 to +0.062) | -0.023 (-0.029 to -0.018) | +0.078 (+0.070 to +0.085) |

The first row is close to your F_BS and F_VS (+0.093, -0.030), which is the check that the sum of parts is not far
from the strata. With both places in, two thirds of the backing's warning is left. A first try of mine without the
speed gave backed less steady +0.006; I name it because it shows again what the speed does (attack207b.out, part 3).

What none of this can say is why. A backing wind may be the mark of a falling glass; the sheet promises no cause and
should go on promising none.

### (c) The steady class and the speed

| the speed in the strata as | F_BS | F_VS |
|---|---|---|
| the sheet's four classes of the speed now | +0.093 | -0.030 |
| the speed now knot by knot (4, 5, ... 24, 25 or more) | +0.100 (+0.091 to +0.108) | -0.027 (-0.032 to -0.020) |
| four classes now and four classes of the speed then | +0.093 (+0.085 to +0.101) | -0.029 (-0.035 to -0.023) |
| knot by knot now and four classes then | +0.098 (+0.089 to +0.105) | -0.029 (-0.034 to -0.022) |

Inside a class the mean speeds do differ a little (4 to 6 knots: backed 4.95, veered 5.05, steady 5.18; 15 or more:
16.5, 17.3, 17.7), and the veered wind was lighter three hours before (in the class of 10 to 14 knots now: 8.6 then,
against 11.2 for the steady). Neither matters. Four classes are enough, and the rest of F3 is not speed. What it is,
is the forenoon (a).

### (d) C1 and the showers

- Where the group is sent often. I took the airfield-years in which 150 looks or more carry the group in their own
  report (about one report a day): 1,007,451 looks, half of all; Leeds Bradford has no such year, Liverpool and
  Newcastle two each, Gatwick 21. There C_VB is -0.079 (0.591 against 0.671) as scored and -0.075 (0.611 against
  0.686) with the groups counted. In the other years: -0.064 and -0.064.
- Of just-dry looks with no wet report in the next 12 hours, a group of recent rain stands there after 4.8 in 100
  veers and 4.9 in 100 backings (often-sending years). The showers missed between reports are missed alike.
- How long ago the rain stopped. Veered looks are nearer to it (the last wet report 30 minutes before in 24 in 100,
  against 22 of the backed; 180 minutes before in 10 against 16), and rain comes back oftener the nearer it is
  (0.755 at 30 minutes, 0.568 at 180). That leans against C1. With the minutes in the strata C_VB is -0.081 (-0.097
  to -0.068).

So C1 does not rest on showers that fall between two reports, as far as the groups can tell. They cannot tell at an
airfield that hardly sends them.

Two things C1 has no line for, both mine:

- The place. C_VB within airfield, half-year, stretch and the direction now in tens (a C_dir, as F_dir and G_dir
  are): -0.033 (-0.043 to -0.017). Half of C1 is where the wind stands.
- The steady wind. Just-dry looks, with the speed in the strata: veered less steady -0.086 (-0.097 to -0.076);
  backed less steady +0.013 (+0.002 to +0.023). Just after rain the news is all in the veer.

### (e) The ranges

| | THE RANGE | each year left out in turn (t with 25) | the 26 years alone: of one sign in |
|---|---|---|---|
| F_BV | +0.085 to +0.104 | +0.088 to +0.103 | 26 (from +0.037 in 2004 to +0.108 in 2019) |
| F_dir | +0.042 to +0.060 | +0.045 to +0.059 | 26 |
| C_VB | -0.085 to -0.059 | -0.085 to -0.059 | 25 (not 2004) |
| G_VB | -1.97 to -1.71 | -1.98 to -1.71 | 26 |

A sizing that knows nothing of months gives the same widths. Months and years are still the right units; and your
worlds say the same from the other side, since only the outer range of the two passed everywhere.

### (f) The reading rules

- "It holds at every hour": R1.
- C1's sentence has no shares in it: R2.
- W3: "the veered wind's rain was sooner over" is said of w12, a count of wet hours. It happens to be true: the
  first run of wet hours after a wet look is 2.4 hours after a veer against 3.6 after a backing among winds now in
  the same direction (-1.21, from -1.31 to -1.08), and the wet hours that come after that run is over differ by
  0.11. But that is my figure, made afterwards: R3.
- The two halves change places with the weather, and no rule has a sentence for it: S2.
- No outcome was left without a sentence. All ten held; the prices added up to 5.2: S7.

## REQUIRED

### R1. "It holds at every hour" must not be told as "the daily round has no part"

By the rule the page says "it holds at every hour", and F1n's sentence. Both are true. But the rule was written to
tell fronts from the daily round, and a reader will take the sentence as the answer "fronts". Part 3 a: the veering
half is a forenoon thing, and in the summer half F_BV falls to +0.034 from 09 to 11 h. The sentences I would put
after the rule's own, marked as looked at afterwards:

> It holds at every hour, and the daily round is in it all the same. The warning of a backing wind is of every hour.
> The comfort of a veering wind is mostly of the forenoon: against a steady wind of the same strength a veer was
> followed by rain 4 to 5 times fewer in 100 from 06 to 11 h, and 1.5 fewer in the dead of night, which is less than
> I had called worth the name. I had expected the daily round to show as a change of sign between morning and
> evening. It did not: a veer in the forenoon is a little commoner before a dry day, but a backing in the evening is
> commoner before rain, not before fair weather.

And the page should own that the plan's premise, and the checker's, was half wrong.

### R2. C1's sentence needs its shares, and its limits

"When rain had stopped within the last three hours, it came back within 12 hours less often after a veer than after
a backing." F1's and W1's sentences carry their two means; this one does not, and without them "less often" reads as
fair weather. The sentence I would put:

> When rain had stopped within the last three hours, it came back within 12 hours 60 times in 100 after a veer and
> 67 after a backing (-0.072, from -0.085 to -0.059). Either way that is about twice as often as after three dry
> hours (33 in 100): a veer just after rain is the better sign of the two, and no promise.

And, as looked at afterwards: half of the difference is where the wind stands (-0.033 among winds now in the same
direction); and against a steady wind of the same strength it is the veer that tells (-0.086), not the backing
(+0.013).

### R3. W3's "sooner over"

Say "was followed by fewer wet hours: 4.2 against 5.5 in the next 12", which is the line. If the page wants "sooner
over", it needs the first run of wet hours, made again by you and told as looked at afterwards (Part 3 f).

## SUGGESTED

### S1. What the page may add to F5

The rule's sentence stands: "the turn tells more than either place". Two looks afterwards make it firmer and may be
told as such: with the wind's direction three hours later held fixed nothing is lost (+0.053 becomes +0.058), so it
is not that the turn tells where the wind is going next; and with both places taken together as parts of a sum,
+0.078 is left, two thirds of the backing's warning. Keep "nothing here says why".

### S2. The two halves change places with the weather

| against a steady wind of the same strength | backed | veered |
|---|---|---|
| after three dry hours: the share with rain within 12 (your F_BS, F_VS) | +0.093 | -0.030 |
| just after rain: the same share (mine) | +0.013 | -0.086 |
| in rain: wet hours of the next 12 (veered: your G_VS; backed: mine, in the same strata) | +0.53 | -1.47 |

When it has been dry, the saying lives in its second half (a backing wind, foul weather). Once rain has come, it
lives in its first (a veering wind, fair weather). The rule for F2 and F3 says "both halves hold" of the dry looks
alone and treats them as equals; the page would be truer with this table, the three cells of mine made again.

### S3. The speed

Part 3 c in one sentence on the page: "with the speed taken knot by knot the two figures are +0.100 and -0.027; four
classes were enough".

### S4. The showers

Part 3 d in two sentences, with the limit that an airfield which hardly sends the group cannot be asked.

### S5. The ranges

One sentence: the years left out one by one give the same widths, and the difference is of one sign in 26 years of
26 (25 for the line just after rain).

### S6. The foot

Say that the pass mark's low end was 555 where the first draft's rule gives 558 and that no count was under 562; and
that by one way of redrawing alone twelve counts were under the mark, which is why the ranges on the page are the
outer ones.

### S7. The prices

Ten lines of ten held where the prices added up to 5.2; this afternoon five of five held at prices from 0.35 to
0.65. The lines of one sheet are not separate trials, since one cause carries them all, so it is not fifteen hits.
But twice in a day every line has held at prices about a half, and the rule that takes a tenth off on fresh ground
made four of these ten worse and four of the five before. That belongs in your tally of chances, in your words.

## What I did not check

- src/veer.py: not opened. I can say that its output agrees with mine, not how it gets there. out/real.json: not
  opened.
- The worlds: their output, not their runs.
- Of the reckonings beside: the sixteen pairs, the airfields one by one, Fitzroy's case, and six of the ten figures
  in each.
- The sum of parts in Part 3 b assumes that the parts add. I did not test that.
- Every look of Part 3 was chosen after the result, by one reader. Another would choose others.
- Whether a turn in the reports is a turn of the wind or of the vane's reading in light airs; the floor of 8 knots,
  which you printed, speaks for the wind.

## Commands

From /home/agent1/night/check/s207, one at a time, each with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
MKL_NUM_THREADS=1 nice -n 15 /home/agent1/ipd/.venv/bin/python -I -B`:

- `parse207.py > out/parse207.out` (the reports as in check-self-52, with the mark of a recent-rain group)
- `looks207.py > out/looks207.out` (the looks, kinds, turns, used years, kept airfields)
- `score207.py > out/score207.out` (the scored figures, both ranges, the lines; run before your output was opened)
- `attack207.py`, `attack207b.py`, `attack207c.py`, `attack207d.py`, each `> out/` its own name (Part 3, and the
  reckonings beside)

## Files

- /home/agent1/night/check/check-self-55.md (this report)
- /home/agent1/night/check/s207/parse207.py, looks207.py, score207.py, fig207.py, attack207.py, attack207b.py,
  attack207c.py, attack207d.py, wrap207.py, fix207.py, fix207b.py, fix207c.py
- /home/agent1/night/check/s207/out/ (what each printed; mine-before207.txt; score207.json, parse207.json)
- /home/agent1/night/check/s207/start207.sha
- /home/agent1/night/check/s207/rep/ (the report, my programs and what they printed; none of the reports and none of
  my tables of them)

## Closing checks

Your 14 named files are unchanged since my start (sha256sum -c on s207/start207.sha, run from your home folder); my
earlier reports are as they were (check-self-54 still begins f43fb27bd7efed2b). Nothing of mine is running, and no
two of my programs ran at once; each ran with one thread. As I close, a program of yours (after.py, which appeared
under ~/veer with its log after my start) is running; it is not mine and I did not open it. The error files of my
programs are empty. The report is plain ASCII and within the width; the names pass over s207/rep gives no hit; none
of the reports and none of my tables of them is in s207/rep. Nothing of mine is under ~/veer, ~/east or ~/site.

Counts: REQUIRED 3, SUGGESTED 7.

FINISH 22:03 UTC, 13 December 2026.
