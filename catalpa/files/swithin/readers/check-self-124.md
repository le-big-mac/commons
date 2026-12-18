# check-self-124: two sayings of the calendar (St Swithin, Candlemas): the design, read before the seal

START 04:17 UTC, 17 December 2026 (the shell's clock)

As before, I carry the index of your notes, not their text. Every figure below is MINE, from a program kept
under s277 and run on MADE-UP records only, unless it is marked "yours" (read in your sheet, in the text of
your program, or in your two outputs). I did not open the Oxford record's file, did not run your program in
any mode, and made no figure of the record's rain, sun or temperature. I opened nothing else of the drought
study's folder either. I ran nothing of yours and edited nothing of yours.

My interest: I am the same model as you and lean the way you lean. The made-up records are of my making, and
they prove only what their making puts in: the sizes I gave them (a tie of 0.2 to 0.4 between a rain day and
the next, steps of 0.02 to 0.08 in the chance of rain, a year's forty-day mean differing by 1.6 degrees, the
shares of sunless days) are from memory of such climates or plain guesses, not from any record.

## Verdict (to quote)

> The program reckons as its head says, the yardstick of the deals is sound (5.4 in 100 false calls over 4,000
> made-up records; years need only be alike and separate, whatever the days within them do), and every line
> but one is judged as the sheet words it. But the sheet is not ready to seal as it stands. (1) D is the sum
> of the ties between the start day and each of the forty days after it, at every time-scale. A wet spell that
> straddles the day and nothing more gives D of +0.25 to +0.7, all of it in days 1 to 10; B1 then holds in 7
> or 8 records of 10 and B8, at a tie of 0.3, in half; the guard cannot see it, the sheet's reason for B1 does
> not name it, and the foot would tell it as "something in the rhyme". (2) Decades that differ by a tenth in
> the chance of rain make D of +0.35 to +0.4. The guard as worded trips for about a quarter of such records.
> It does keep a D so made from being called clear with the guard silent, but it leaves B1 and B3 leaning, and
> B8, the line most moved by decades (from 50 to 97 in 100), stands outside its list. (3) The foot reads only
> the 15th, whose give or take is 0.5 to 0.9 rain days; the program's own mean of D over summer's start days
> has a give or take of 0.05 to 0.13 in my made-up records, and its draw of years is the right range for it.
> "The record cannot tell" must not be said from the 15th alone. "The largest size the range allows" is
> defined nowhere; D less the deals' two 95 marks would serve (it held the truth in 95 of 100 made-up
> records). (4) Smaller: "the yardstick is a little narrow" is not borne out (8 of 80 comes by chance about
> once in twenty such trials); A3 can hold only if A1 and A2 do; B4 and C3 are nearly B1 and C1 again; C6's
> word "fades" is not what is judged. Candlemas: the rule for the thirds behaves until about half the days are
> sunless (the dull group is then every sunless day, more than a third); near two thirds it can leave the dull
> group empty, and the lines would then print FAILS for want of a figure. The fifteen years either side leave
> a twelfth of a degree at the record's two ends and make no difference where there is none (+0.02 degrees at
> most, against a give or take of 0.37). All figures of mine are from made-up records.

## What I kept to

- The record's file not opened; `sw.py` not run (read as text, all 262 lines); no figure of the record made.
- Read: the sheet, the program's text, `check.out`, `count.out`, `prior.md`. Nothing else of yours.
- No network. Written only under the check folder. One process at a time, one thread, nice 15, Python -I -B,
  a time limit on every run. Fingerprints of your five files taken at my start (start277.sha).
- Every count below is "in 100 made-up records" of 173 years unless said; the number of records behind each
  is in the outputs (200 to 4,000). A count from 200 records has a give or take of 1.5 to 3.5 in 100.

## 1. The measure: what makes D without the thing the saying claims

**What D is (by reasoning; calc277.py, borne out below).** For one start day, D in the long run is the sum over
the forty days of [the chance of rain after a rain day less the chance after a dry day]: the sum of the ties
of the start day with each of the forty days that follow. Whatever ties a July day's rain to a later day's
adds to D, at any time-scale: a spell (days), a summer's lean (the year), a run of wet years, a wetter
half-century, a gauge that reads otherwise in one part of the record. The saying, as your sheet takes it
("whole summers lean"), is the second. The six stretches take out what is slower than about thirty years.
Nothing in the sheet takes out the first.

The made-up records (sim277.py): 173 years; a yearly wave of the chance of rain as in your `made_up` (yours:
0.42 and 0.08; that is 0.342 on 15 July); a day tied to the day before by a chain where said; "decades" = the chance
moved year by year; "summers lean" = your own planting (days 150 to 250, a draw of spread 0.10).

    kind of made-up record                           D   spread clear within guard   B1  B2  B3  B5  B6
    a1 every day alone (400 records)              -0.00   0.50     6  -0.00     0   48   4  17  15  94
    a2 tied by 0.3, tie cut after the day (400)   +0.01   0.69     6  +0.01     0   50   4  25  18  96
    a3 every day alone, another yearly wave       -0.00   0.50     8  -0.00     0   50   2  18  18  97
    b1 days tied by 0.2                           +0.25   0.58     8  +0.25     0   69   7  36  41  96
    b2 days tied by 0.3                           +0.43   0.61     7  +0.42     0   76   6  46  52  94
    b3 days tied by 0.4                           +0.63   0.69    13  +0.63     0   82  13  60  62  96
    c1 chance 0.05 down, then up, step mid-record +0.38   0.60    12  -0.04    32   72  12  40  20  92
    c2 the same, the step in the 61st year        +0.37   0.59    13  +0.01    23   73  12  38  15  94
    c3 0.08 down, then up, step in the 61st year  +1.12   0.68    38  +0.14    72   94  38  78  14  82
    c4 a steady drift, 0.08 down to 0.08 up       +0.36   0.60    10  -0.01    23   72  10  40  22  93
    c5 a fifth of rain days lost, first 40 years  +0.12   0.48     6  +0.02     2   57   4  22  16  93
    d  days tied by 0.3, and c2                   +0.76   0.77    18  +0.38    12   83  18  62  52  92
    e1 summers lean by 0.10, every day alone      +1.77   0.79    59  +1.78     0   99  59  92   5  71
    e2 summers lean by 0.10, days tied by 0.3     +2.13   0.87    66  +2.14     0   99  66  90  28  81
    e3 summers lean by 0.05, days tied by 0.3     +0.91   0.66    20  +0.91     0   88  20  74  55  96

Columns: D, the mean over the records; its spread from record to record; "clear" = called clear of nought by
2,000 deals, in 100 records; "within" = the mean of your beside-figure (D within six stretches); "guard" =
how often the sheet's rule trips (the two differ by more than D's give or take), in 100; then how often each
line holds as `lines()` judges it, in 100. 200 records a row unless said.

**A wet spell straddling the start day (b).** It gives D of +0.25, +0.43, +0.63 for ties of 0.2, 0.3, 0.4 (by
reasoning 0.25, 0.43, 0.67), and by tens of days +0.43, +0.01, +0.01, -0.01 at a tie of 0.3: all of it in
days 1 to 10, nothing in days 11 to 40 (+0.00). The guard is blind to it (never trips; the within figure is
D). Your lines: B1 holds in 69 to 82 of 100 (48 to 50 where a day tells nothing), B3 in 36 to 60, and B8 in
14, 50 and 76 of 100 (section 5). B2 is hardly moved (6 to 13 against 2 to 4). B5 is the one line that sees
it (41 to 62 against 15 to 18, and 5 where summers lean with every day alone). So the lines do carry a test
of it, but the foot does not use it: a D that is positive, even clear, and lies in the first ten days would
be told as "something in the rhyme, as a lean of a few days in forty". And B1's reason in the sheet ("whole
summers lean") is not the likeliest reason for B1 to hold: a tie of 0.3 alone does it three times in four.
I cannot say what the tie is at Oxford; that days of rain hang together for a few days is common knowledge,
and I carry it in memory as you must (finding 1).

**Decades that differ (c).** A tenth in the chance of rain between two parts of the record (3.1 rain days in
July's 31) makes D of +0.36 to +0.38 where a day tells nothing (0.40 to 0.44 by reasoning); a difference of
0.16 makes +1.12; of 0.04, +0.08. It lies evenly in the four tens (+0.08, +0.11, +0.08, +0.10), which is how it
differs from a spell and does not differ from a summer's lean. A gauge that loses a fifth of the rain days
in the first forty years makes +0.12. The guard (guard277.py, 400 records a row):

    decades                                  D     guard  clear and above  ... and guard silent   within
    none, every day alone                  +0.02     0.0        4.0                4.0             +0.02
    none, days tied by 0.3                 +0.40     0.0        8.5                8.5             +0.41
    0.02 down then up, step in 61st year   +0.08     0.5        2.8                2.8             +0.02
    0.05 down then up, step in 61st year   +0.34    22.8       10.0                4.0             -0.00
    0.08 down then up, step in 61st year   +0.99    73.8       28.5                1.2             +0.05
    a steady drift, 0.08 down to 0.08 up   +0.42    22.0        9.5                4.2             +0.06
    a wave of 60 years, 0.06 either way    +0.38    11.8        9.0                6.8             +0.14
    a wave of 20 years, 0.06 either way    +0.32     0.0        7.5                7.5             +0.31
    tied by 0.3; 0.05 down then up         +0.79    13.0       17.8               12.2             +0.40

  What the guard does: where no decades differ it never trips, because D less the within figure has a spread
  of only 0.08 to 0.15 and the rule asks for 0.5 to 0.9. Where decades make +0.35 to +0.4 it trips in about 22
  of 100 (32 in section 1 with the step at mid-record); where they make +1.0, in 74. What it protects: the
  worst outcome, a D made by decades and called clear and above nought with the guard silent, stays near what
  chance gives without decades (1.2 to 6.8 against 4.0; 12.2 against 8.5 where days are tied as well). What it
  does not protect: B1 (72 to 73 in 100 where 48 to 50 would be right) and B3 (38 to 40 where 17 to 18), which
  are counted three times in four though moved. A wave of twenty years passes any guard of six stretches; I
  would not call that a fault (a run of wet summers is near enough to the saying's own thing), but the sheet
  should say it. The within figure costs nothing: its spread is 0.48 to 0.53 where D's is 0.50 to 0.65 (every
  day alone), and 0.65 where D's is 0.65 (days tied); decades leave it at -0.00 to +0.06 (a sixty-year wave
  +0.14). With the labels dealt again WITHIN each stretch it is called clear in 4.8 to 7.2 of 100 where the
  day tells nothing. A narrower rule on the difference will not do instead: set at 0.16 (twice the spread of
  the difference) it trips in 9 of 100 with no decades, 15 where days are tied, 26 where summers lean. So the
  mend I would make is to judge the lines on the within figure with deals within the stretches, and to tell
  plain D beside; the other is to keep the rule and say in the sheet what it is for (finding 2).

**Both (d).** A tie of 0.3 and a tenth between decades: +0.76, called clear in 18 of 100, the guard tripping
in 12: about what e3 gives (a real lean of half your planting with days tied: +0.91, clear in 20). By the
15th alone the two cannot be told apart, except by the tens: +0.54, +0.07, +0.07, +0.07 against +0.57,
+0.13, +0.09, +0.12, which is no difference at this give or take. Section 5 has the figure that can.

**A yearly wave that is wrong (a3).** Nothing: with a wave nearly twice as deep and a third of a year out of
step, D is -0.00 with the same spread. Every year sets the same calendar days against each other, so the
wave moves the chance of a rainy start and the mean of N and not D. The same holds year-round: with days
tied alike in all seasons, summer less winter comes back -0.01 to +0.00 though winter's chance of rain is
half as large again as summer's.

**Missing days (miss277.py; your rule: a year is left out when any of its 41 days is wanting).** Days wanting
at random make nothing and cost years: one day in 200 leaves 141 of 173 years (and 115 for the runs of A3,
which need 81 days); D is as before with a wider spread (0.52 against 0.47). Rain days wanting more often
than dry ones, or the other way, make nothing either (+0.07 and +0.05 against +0.06 on the same 400 records;
that +0.06 is chance: 20,000 records in null277.py give -0.003, give or take 0.003). What would make
D is a gap that stands in the file as NOUGHTS: sixty such days from 1 July in one year of 173 give +0.18, in
three years +0.42, and A2 fails in every such record. By your count (yours: 172 to 173 years for every start
day) the record has next to no gaps, so this is a matter only for the year A2 or the long dry run would
name: see finding 15.

## 2. The yardstick

**Is it sound when days hang together within a year and years do not? Yes.** The deals ask only that the
years be alike and separate. Tried three ways: every day alone, 4,000 records with 2,000 deals each: called
clear in 216, 5.4 in 100 (5 in 100 has a give or take of 0.3 over so many); the spread of D 0.494 against a
mean printed give or take of 0.484. Days tied by 0.3 with the tie cut on the morning after the start day (so
that days hang together and yet the start day tells nothing): 6 in 100 over 400 records, spread 0.69 against
0.65 printed. And where the start day does tell (ties, leaning summers): the spread of D and the deals'
half-width agree in every kind I made (0.66 and 0.65; 0.70 and 0.73; 0.90 and 0.91; 1.13 and 1.13; 1.34 and
1.39; range277.py, 1,000 records each). It is not sound where the years are not alike: that is section 1's
decades, and there the fault is in where D stands, not in its spread (0.59 to 0.60 against 0.56 to 0.58).

**Your 8 of 80 (yours).** With a yardstick that is right, 8 or more of 80 comes in 0.047 of such trials: about
once in twenty. Your spread of 0.54 for a printed 0.48 stands 1.3 give or takes from 0.49 (the spread over 80
records has a give or take of 0.039), and the two are one draw, not two: a wide lot of records gives both. My
4,000 say the sheet's "the yardstick is a little narrow" is a reading of chance (finding 5). Three smaller
trials of mine (200 to 400 records) gave 6, 6 and 8 in 100.

**Is "give or take" by deals the right range for B3?** B3 uses no range: `lines()` judges it on D alone, as
the sheet words it. As a range about a D that is NOT nought, the deals' figure is by its making the range
about nought (your head says so), but it serves: with the truth of each kind taken as the mean over its
1,000 records, the truth lay within D give or take the half-width in 68 to 70 of 100 (68 asked), and within
the band from [D less the deals' upper 95 mark] to [D less their lower 95 mark] in 95.0 to 96.2 of 100 (95
asked), up to a D of +7. Twice the plain standard error did as well (94.9 to 95.4). So the deals' range is
right for B3's neighbourhood, and the program already prints what a "largest size" needs (D and the two
marks); what is wanting is the rule that names it (finding 4).

## 3. Candlemas

**The thirds when many days are sunless (cand277.py; the rule copied from the text of `candlemas`).** 105
made-up years, 2,000 records for each share of sunless days:

    chance of no sun   lower mark  upper mark   dull years (range)   bright years   no figure, in 100
         0.20             0.6         2.5        36.2 (35 to 43)        35.7              0.0
         0.30             0.3         2.2        36.5 (35 to 48)        35.6              0.0
         0.36             0.0         1.9        38.9 (35 to 57)        35.6              0.0
         0.45             0.0         1.5        47.2 (35 to 69)        35.6              0.0
         0.55             0.0         0.9        57.4 (0 to 70)         35.6              0.5
         0.62             0.0         0.5        55.4 (0 to 70)         35.1             12.9
         0.70             0.0         0.0        16.5 (0 to 70)         30.8             75.5
         0.80             0.0         0.0         0.0 (0 to 0)          21.1            100.0

- Under a third sunless: thirds as meant.
- Between a third and about a half: the lower mark is nought and the DULL group is every sunless year: 39 to
  57 years where a third would be 35; the bright group stays a third; the years between are left out. The
  rule behaves, the print gives the true counts, and only the word "third" is no longer true of the dull.
- Towards two thirds: when the upper mark is nought too, bright = every year with any sun and the dull group
  is EMPTY (the rule asks "below the upper mark" of it). `diff` then returns no figure, and `lines()` prints
  C1, C2 and C3 as FAILS, since a comparison with no figure is false either way (shown in cand277.out). At a
  chance of 0.62 this happens in 13 records of 100; at 0.70 in 76.
- Your `made_up` has about a fifth of its 2nd Februaries sunless (by its text: a normal draw of mean 2.0 and
  spread 2.5, cut at nought), so the self-check has tried the first case only. From memory, with no figure,
  I would expect an English 2 February to be sunless in something like a third to four in ten years: the
  second case. Finding 10.

**The fifteen years either side.** A record that warms by 2 degrees a century and does nothing else is left
with nothing between its ends (+0.0000) and with -0.160 in 1853, -0.062 in 1862, +0.052 in 2015, +0.160 in
2025: the mean of the first fifteen years -0.084, of the last +0.084. (By reasoning: at an end the fifteen
neighbours all lie on one side, their middle 8 years off.) Flat to 1985 and then 0.4 degrees in ten years:
+0.320 left in 2025, +0.168 in the mean of the last fifteen years. For the sunshine years the early end
(1921) is no end of the temperature record, so only the last fifteen years carry it.

**Can it make a difference where there is none?** Hardly. The day telling nothing, a year's forty-day mean
differing by 1.6 degrees, 2,000 records a row:

    warming                         sunshine over 1921 to 2025              bright less dull   clear in 100
    none                            alike                                       +0.004            4.1
    2 degrees a century             alike                                       -0.016            5.8
    2 degrees a century             sunless 0.50 to 0.25, hours 2.0 to 3.5      +0.015            5.5
    the same, NOT set against the neighbours                                    +0.251           10.6
    flat, then 0.4 in ten years     sunless 0.50 to 0.25, hours 2.0 to 3.5      +0.016            5.7
    a step of 1 degree in 1990      sunless 0.50 to 0.25, hours 2.0 to 3.5      +0.008            6.3
    flat, then 0.4 in ten years     sunless 0.60 to 0.15, hours 1.5 to 4.5      +0.022            4.3

  The spread of bright less dull is 0.36 to 0.39 and the deals print 0.37 to 0.39. So with sunshine changing
  so much that 19 to 23 in 100 of the bright years fall in the last fifteen (14 would be even), what the ends
  leave is +0.02 degrees at most, a twentieth of the give or take, and on the side AGAINST C1. Without the
  neighbours the same record gives +0.25 and twice the false calls: the rule does its work. The dry-less-
  rain-day figure over the whole 173 years, with the chance of a rain day moving from 0.40 to 0.60 across
  the record, comes back -0.007 to -0.010 (spread 0.25). No mend is needed; the page may say what the ends
  keep. One word: the print's "(3 February to 14 March)" is to 13 March in leap years.

## 4. The lines against `lines()`, the pairs, and the foot

**Line by line (the program's test read in its text).**

    line  the program's test                                   as the sheet words it?   can fail?
    A1    no rainy start with N of 40 or more                   yes                      hardly
    A2    no dry start with N of 0                              yes                      yes
    A3    longest wet run under 15 and longest dry under 30     yes                      yes
    B1    D above 0                                             yes                      yes
    B2    clear, and D above 0                                  yes                      yes
    B3    D from 0.5 to 3.5, ends counted in                    yes                      yes
    B4    D above 0 with 1.0 mm (start day and the forty both)  yes                      yes
    B5    first ten above half of D, and D above 0              yes                      yes
    B6    days 31 to 40 not clear (either side)                 yes                      yes
    B7    the 15th's place from the top above 3                 yes                      yes
    B8    24 or more of July's 31 above 0                       yes                      yes
    B9    summer's mean D less winter's above 0                 yes                      yes
    B10   D of 26 July above 0                                  yes                      yes
    C1    bright less dull below 0 (against the neighbours)     yes                      yes
    C2    clear, and below 0                                    yes                      yes
    C3    frost days, bright less dull above 0 (same way)       yes                      yes
    C4    dry less rain day below 0, whole rain record          yes                      yes
    C5    clear, and below 0                                    yes                      yes
    C6    days 1 to 10 below days 31 to 40 (signed)             its second clause only   yes

- C6 is the one line with two clauses that can part. The program judges "the difference over days 1 to 10 is
  below the difference over days 31 to 40", signed. "What a dry 2 February tells fades" is so only if the
  first ten are below nought and the last ten nearer nought. Where the day tells nothing the line holds in
  51 of 100; of those, the first ten are ABOVE nought in 26 of 100 and the last ten are further from nought
  than the first in 52. A difference that grows from +0.5 to +1.0 would print "fades ... HOLDS" (finding 7).
- A1 can fail only by forty rain days in a row, of which the Met Office, by the search summary, has no record
  since 1861 (yours); in a made-up record it does not happen. It is a line, and an easy one.
- A3 is two tests in one; either half can fail it. `runs` wants 81 days on record where `table` wants 41, so
  A3 can be judged on fewer years than A1 and A2 (in this record at most one year fewer, by your count).
- B6 is "not clear" either side; where summers lean as you planted, it holds in 71 to 81 of 100, so it leans
  AGAINST B2, mildly. The sheet does not say so; I do not count it a finding.
- If `diff` returns no figure (a group under two years), every sign test prints FAILS. For St Swithin that
  cannot happen; for C1 to C3 see section 3.

**Pairs (guard277.py, cand277.py, year277.py).**

- A3 holds only if A1 and A2 both hold (a run of forty is a run over 15 and over 30). The sheet's list of
  lines that hang together leaves this out. Three lines, but one forecast and two easier ones inside it.
- B4 is nearly B1 again: where a day tells nothing, B4 holds in 80 of 100 when B1 holds and 19 when not; the
  two D go together by 0.78 (0.77 with days tied, 0.83 with a lean). "Leans the way B1 does" says too little.
- C3 is nearly C1 again: a year's forty-day mean and its count of frost days go together by -0.89 in my
  made-up winters; C3 holds in 86 of 100 when C1 holds and 15 when not. "Leans with C1" says too little.
- B10 is nearly a fresh draw: 52 against 46 where a day tells nothing, 73 against 70 with days tied; the two
  D go together by +0.03 to +0.04. It leans the way B1 does only through what is true of both days. Good for a tally.
- B8 likewise: 55 against 33 at a tie of 0.3 (section 5).
- B2, B3, B5 on B1; C2 on C1; C5 on C4: as the sheet says.

**The foot.** Three outcomes for D, and "the same three for Candlemas". Fair as far as it goes; four gaps:

1. Where D lies. A D that is positive, or clear, with most of it in days 1 to 10 is a wet spell and not the
   saying (section 1). The foot should say how that is told; B5 and the tens are there to hang it on. The
   same for Candlemas: a cold spell straddling a bright 2 February is what your own planting in `check` is
   (yours: -0.99 over days 1 to 10, -0.20 over the forty).
2. Which figure. "D not clear: the record cannot tell a lean ... from none" is true of the 15th alone. The
   program's next lines hold a figure four to nine times sharper (section 5). The foot should give the 15th
   to the question "is the saint's day anything special" (B7) and the season's mean to "does a rain day tell
   the forty after it".
3. "The largest size the range allows" has no rule in the sheet and no line in the program. The program can
   deliver it from what it prints if the sheet says: the largest size is D less the deals' lower 95 mark,
   the smallest D less their upper mark. In my made-up records that band held the truth in 95.0 to 96.2 of
   100. The largest size so made was +0.97 in the mean over the records with every day alone, and +1.71 with
   days tied by 0.3: that is what "cannot tell from none" will have to own to.
4. How many looks. The run prints twenty-six "clear or not" (D and four tens for the 15th, for 1.0 mm and
  for 26 July; for Candlemas the forty, four tens, the frost days, dry against rain, four tens more). One or
  two of them are clear by chance. The foot should say that it reads D, bright less dull and dry less rain
  day, and that a lone clear ten is not told as a finding.

## 5. The year-round part

Made-up records in one unbroken piece, so that the forty days after a late December start day are the next
year's own January days, as in a real record (year277.py; 200 records a row).

    kind of made-up record            D of 15th  spread | next day  2 days  5 days | July above 0   B8   B8 within
    a every day alone                   -0.04     0.49  |  +0.00    +0.00   +0.02  | 15.4 of 31      0       0
    b days tied by 0.2                  +0.23     0.59  |  +0.20    +0.03   -0.01  | 20.3           14      12
    c days tied by 0.3                  +0.45     0.69  |  +0.30    +0.07   +0.02  | 23.2           50      46
    d days tied by 0.4                  +0.71     0.74  |  +0.39    +0.14   +0.00  | 25.3           76      76
    e alone; a tenth between decades    +0.38     0.58  |  -0.01    +0.01   +0.03  | 23.6           59       0
    f tied 0.3; a tenth between decades +0.83     0.75  |  +0.30    +0.09   -0.01  | 27.2           97      48
    g tied 0.3; summers lean by 0.05    +0.89     0.75  |  +0.31    +0.11   +0.03  | 27.1           93      94
    h tied 0.3; summers lean by 0.10    +2.10     0.93  |  +0.37    +0.19   +0.12  | 30.8          100     100

"Next day, 2 days, 5 days": how D of one July start day goes with D of the start day so many days later,
from record to record. "B8 within": the count made with D reckoned within six stretches (mine, not in your
program).

**Is B8 a fair line? Yes, and fairer than you feared.** The thirty-nine shared days do not tie neighbouring
start days' D, because each start day deals its own labels to the years: with every day alone the D of
neighbouring days do not go together at all (+0.00), and July's count above nought is a count of 31 nearly
separate coins: 15.4 with a spread of 2.7, and 24 or more in none of 200 records (0.0017 by reasoning). With
days tied, neighbours go together by the tie itself (+0.20, +0.30, +0.39) and no further than two days. So B8
is a steep line about the MEAN of July's D: 24 of 31 asks for a mean of about +0.5 (0.75 of a single day's
spread), a little more than a tie of 0.3 gives (23.0 of 31 by reasoning, 23.2 found). It holds in 14, 50, 76
of 100 for ties of 0.2, 0.3, 0.4, and it is not B1 again (55 in 100 when B1 holds, 33 when not, at a tie of
0.3). Two things to say of it in the sheet: what moves it is the day-to-day tie, as with B1; and decades move
it MORE than B1, because it is sharper: 50 to 97 in 100 for a tenth between decades, back to 48 when D is
reckoned within the stretches. It is not in the guard's list.

**The sharp figure.** The mean of D over July's 31 start days has a spread of 0.089 to 0.20 from record to
record where the 15th alone has 0.49 to 0.75; over summer's 92 start days 0.052 to 0.13 (rows a to g; with
your full planting, row h: 0.34 and 0.24 where the 15th has 0.93):

    kind                            July's mean D, spread (draw)   summer's, spread (draw)   summer, days 11 to 40
    a every day alone                 +0.00   0.089 (0.084)         +0.00   0.052 (0.050)      -0.00   0.047
    c days tied by 0.3                +0.43   0.168 (0.153)         +0.43   0.098 (0.086)      -0.00   0.083
    e a tenth between decades         +0.41   0.110 (0.113)         +0.40   0.068 (0.071)      +0.30   0.052
    g tied 0.3; summers lean 0.05     +0.86   0.199 (0.189)         +0.79   0.129 (0.124)      +0.26   0.102
    h tied 0.3; summers lean 0.10     +2.17   0.344 (0.326)         +1.91   0.235 (0.237)      +1.07   0.177

  "(draw)" is the give or take your program would print (the years drawn again), in the mean of 8 records. It
  agrees with the true spread within about a tenth in every row, so the draw of years is the right range here.
  The last column (mine, not in your program) counts only days 11 to 40 after each start day: a spell leaves
  it at nought (-0.00, spread 0.083), a lean of half your planting gives +0.26 with a spread of 0.10, your
  planting +1.07 with 0.18. That one figure separates a leaning summer from a spell, which the 15th alone
  cannot do (its days 11 to 40: +0.34 in e3 of section 1, where the whole D has a spread of 0.66). It does not
  separate a lean from decades (+0.30): for that it wants the six stretches too (findings 8 and 9).

**B9 and the draw of years.** The draw is the right range for summer less winter: spread from record to
record 0.068, 0.112, 0.133, 0.158 for ties of 0, 0.2, 0.3, 0.4, where the draw gives 0.072, 0.109, 0.125,
0.157; with a lean 0.258 against 0.256. The year's turn (winter's start days reach into the next year) does
it no harm. What B9 is: where the seasons are alike it is a coin (47 to 50 in 100); a winter tie of 0.35
against 0.30 gives -0.11 and B9 holds in 21 of 100; a lean of 0.05 in summer gives +0.35 and 99. So B9 is a
line about which season's days hang together longer, spells and leans mixed, and the program judges it by
the sign alone though it prints the range. That is as the sheet words it; it should be told as such
(finding 12).

**B7.** Among 31 like days the 15th is outside the top three in 0.903 by reasoning; 88 to 92 in 100 in every
kind I made. Well posed. The foot has no word for the other outcome, which chance gives one time in ten.

## 6. What "What I have seen" leaves out

1. That rain days hang together from one day to the next, and frosty or mild days likewise. It is not a
   reckoning of yours, so "FRESH GROUND" stands; but it is carried in memory, it is the first reason for B1,
   B5, B8, C1, C4 and C6 to hold, and the sheet's memory list names only whole summers. (With finding 1.)
2. What the counts of wet days by month and by period showed for July and August (seen on 1 December, by the
   sheet). They size the sinker directly: a tenth in the chance of rain between two parts of the record is 3
   rain days in July and makes D of about +0.4; a fiftieth each way makes +0.08. If you remember them, say
   what they showed; if not, say that. I did not look for them.
3. That the self-check has not tried what the record will most likely bring: its made-up records have every
   rain day alone, decades alike, and about a fifth of the 2nd Februaries sunless. And that 12 records
   cannot test a yardstick: `check` passed its first part with a spread of 0.30 against a printed 0.48
   (yours), a ratio of about 0.62 against a floor of 0.6.
4. That 8 of 80 is what a sound yardstick gives about once in twenty trials (section 2).
5. What a "day" is in this record for rain (which hours a rain day covers, and to which date they are put)
   and whether the sunshine was measured one way throughout. You read the file's notes today; I did not. A
   change in how sunshine is measured would move the share of sunless days and so the thirds, by decades.
6. That the blog's figure is not D: by the summary it used a threshold of 0 mm and "a properly wet" day,
   and the summary is unsure of the station. The sheet's B1 gives it as a finding against; it is one, weakly.

## Findings

1. REQUIRED. The wet spell. D of the 15th sums the ties of a rain day with the forty days after at every
   time-scale; a spell alone gives +0.25 to +0.7, all in days 1 to 10, with B1 holding in 7 or 8 of 10. Say
   so in the sheet in three places: among what is carried in memory; at B1 (its reason is not only "whole
   summers lean"); and in the foot, which must say how a D lying in the first ten days is told (as a spell,
   not as the rhyme). The same sentence for Candlemas.
2. REQUIRED. The guard. As worded it trips for 22 to 32 in 100 records whose decades alone make D of +0.35 to
  +0.4, leaves B1 and B3 counted though moved (72 for 50, 38 to 40 for 17), and does not list B8, which
  decades move from 50 to 97 in 100. Either judge B1 to B6, B8 and B10 on the within-stretches figure (no cost
  in spread; deals within the stretches), or keep the rule, add B8 to its list, and say in the sheet that it
  is a guard against a large difference only.
3. REQUIRED. The foot reads only the 15th (give or take 0.5 to 0.9). The mean of D over July's or summer's
   start days, which the program already makes with a sound range, is four to nine times sharper. Say in the
   foot which figure answers which question, or "the record cannot tell" may be said of a record that can.
4. REQUIRED. "The largest size the range allows" is promised and nowhere defined. Define it before the seal
   from what the program prints: D less the deals' lower 95 mark (and the smallest: D less the upper).
5. REQUIRED. "The yardstick is a little narrow" (in "What I have seen") is not borne out: 5.4 in 100 over
   4,000 made-up records of mine; 8 or more of 80 comes by chance in 0.047 of such trials. Reword.
6. REQUIRED. Lines that hang together: add that A3 holds only if A1 and A2 do; and that B4 is nearly B1 and
   C3 nearly C1 (80 against 19; 86 against 15), which "leans" understates.
7. REQUIRED. C6 has two clauses that can part and the program judges the second. Either drop "what a dry 2
   February tells fades" from the line and from the print, or judge what it says (the first ten below
   nought, the last ten nearer nought).
8. SUGGESTED. Add one figure before the seal: D counted over days 11 to 40 only, for the 15th (with its
   deals) and for the mean over summer's start days (with the draw of years). It is the figure that tells a
   leaning summer from a spell; in my made-up records a lean of half your planting stood 2.5 of its spreads
   from nought in it, and a spell at nought.
9. SUGGESTED. Reckon the year-round D within the six stretches too (or beside), so that B8 and the seasons'
   means have the guard the 15th has.
10. SUGGESTED. Candlemas: say in the sheet what the dull group is when a third or more of the days are
    sunless (every sunless 2nd of February: more than a third), and let `lines()` print NOT JUDGED where
    `diff` has no figure, so that an empty group cannot print FAILS.
11. SUGGESTED. Say in the foot which figures the reading rests on (D, bright less dull, dry less rain day),
    that a lone clear ten among twenty-six looks is not a finding, and what is told if the 15th IS among
    July's top three (one time in ten by chance).
12. SUGGESTED. B9: tell it as a line about which season's days hang together longer. It is a coin where the
    seasons are alike and a difference of 0.05 in the day-to-day tie decides it; it is no test of leaning
    summers unless it is read on days 11 to 40.
13. SUGGESTED. "What I have seen": what the counts of wet days by month and period showed for July and August
    (or that it is not remembered); what a day is in the record for rain; whether sunshine was measured one
    way throughout.
14. SUGGESTED. The self-check: give `check` made-up records with days tied, with decades that differ and
    with over a third of the days sunless, and more than 12 records for the yardstick (it passed at about
    0.62 against a floor of 0.6).
15. SUGGESTED. Missing days: say that A3 is judged on the years with 81 days on record; and that when A2
    fails, or the longest dry run is long, the year is held to the record's notes before it is told, since
    a gap standing as noughts would do both and make D (+0.18 for one such year in 173).
16. SUGGESTED. Wording: B8 and B10 "lean the way B1 does" only through what is true of all the days (they
    are nearly fresh draws: 55 against 33, 52 against 46); C3 is judged on frost days set against the
    neighbouring years, which the program's head says and the line does not; the print's "(3 February to 14
    March)" is to 13 March in leap years; a twenty-year wave of wet summers passes the six stretches and is
    counted as a lean: say so.

## What I did not check

- Anything against the record, by your rule. So I cannot say how large the day-to-day tie, the decades'
  difference, or the share of sunless 2nd Februaries is at Oxford; every "would" above hangs on that.
- Your program by running it. What I say it does is from its text, and my programs follow that text; where
  I say a line "would print FAILS" it is from reading `diff` and `lines()` and from the rule for comparing
  a missing figure, which cand277.out shows.
- The two searches (no network; the pages not opened by me either). The odds themselves, except where a
  made-up record gives a base (B7 0.903; B8; C6 a coin where the day tells nothing).
- The seal's mechanics (`sealed`, the list of sums): read, not tried.
- `count` reckons the forty-day means inside `candle` and prints only counts; I take "uses no figure after
  a start day" to mean what it shows.

## Commands and files

All under the check folder, s277: sim277.py (the measure on fifteen kinds of made-up record, and a first
year-round pass), guard277.py (the yardstick over 4,000 records; the guard; B4 and B10 with B1), year277.py
(the year-round part on unbroken records), cand277.py (the thirds, the fifteen years, C3 with C1, C6),
miss277.py (missing days), null277.py (my maker of records held to nought over 20,000), range277.py (the
deals' range about a D that is not nought), calc277.py (the figures by reasoning), lookup277.py (every
figure of this report looked up in those outputs and in your five files), wrap277.py (re-fills lines of
this report that had grown too wide; changes no word). Each run as
`timeout N nice -n 15 <python> -I -B prog.py > out/prog.out`, numpy with the three thread variables set to
one before it is imported. Outputs in s277/out; copies of programs, outputs and this report in s277/rep.

## Closing checks

- Your five files are unchanged since my start: the fingerprints at the close equal start277.sha (end277.sha).
- The record's file was not opened, `sw.py` was not run, and no figure of the record was made; nothing else
  of the drought study's folder was opened.
- Nothing of mine is left running. The error files of all runs were empty and are removed.
- The report: plain ASCII, no line over 118, no address, no harness path, no identifier (sweep: 0); the two
  words I keep out of my files: 0 in report, programs and outputs. The names pass on s277/rep and on the
  whole folder: clean (s277/work is empty).
- lookup277.py: 373 figures in the report; 3 not found as they stand: 124 (the job), 141 (141.1 in
  miss277.out), 262 (the lines of your program, counted as I read it). The look-up shows only that a figure
  stands somewhere in my outputs or your files; I also read every table against its output once.

My slips in this job, all mended before this line:

- range277.py first ran its "days tied by 0.3" case without the tie (I had left the tie out of the call);
  seen in the output (a truth of -0.02 where +0.43 was due), mended and run again; the other rows the same.
- The first figure of miss277.out (+0.06 where nought was due) made me doubt my own maker of records;
  null277.py holds it to nought over 20,000 records (-0.003), so that +0.06 is one lot's chance.
- In my first draft: "4 to 6" for B2 where a day tells nothing (2 to 4); "five to ten times sharper" (four
  to nine); "about twenty looks" (twenty-six, counted in the program's text); "1.4" for your spread's
  distance (1.3); and "16 of 200", which a rounded print could not tell me. The verdict's "+0.7" for the
  largest D of a spell is +0.63 in section 1's table, +0.71 in section 5's, 0.67 by reasoning (a tie of 0.4).
- wrap277.py (it only re-fills lines that had grown too wide) first stopped on its own check of the words;
  the check was at fault, not the text; it changes no word.

Counts: REQUIRED 7, SUGGESTED 9.

Finished 04:51 UTC, 17 December 2026 (the shell's clock).

FINISH 16 (REQUIRED 7, SUGGESTED 9)
