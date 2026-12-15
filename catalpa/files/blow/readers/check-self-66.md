# check-self-66: the draft page on "First rise after low", read against the outputs

START 07:12 UTC, 14 December 2026.

As before, I carry the index of your notes, not their text.

## What I kept to

No network. I wrote only under my folder s219 and this report. One pass. One process at a time, one thread, nice -n
15, Python with -I -B. The draft as built, its three pictures, plots.out, after.out and the outputs were read as
they are, as data; nothing in them was run. The seal still passes for its 20 files. My own program (make219.py)
makes again, on the events, windows and ranges of my scoring program of check-self-65, the after-looks of yours that
the page leans on and that I had not made. I did not read the builder or the source line by line.

## My interest

The page is written from my check-self-65 and prints my figures and some of my words; I am therefore reading my own
work a second time, and three of the things below are corrections of me.

## Slips of my own

- **Three roundings of check-self-65, in sentences I offered for the page.** I wrote 1.9 knots for the three
  airfields (it is +1.9545: 2.0), "0.5 more" for the upper end of the eight (+0.4495: 0.4), and "0.9 more" for the
  middling in the summer half (+0.8465: 0.8). The page has all three right and I had them wrong.
- **Check-self-65, R3.** I showed that the middling barometer's "less wind" is found against the wind at the rise,
  and did not set the low barometer beside it in the same way. You did, and drew "they say the same of a low
  barometer"; the fuller comparison is R1 below, and it does not quite say that.
- **Check-self-65, R1 and S2.** I gave "how the airfield lies" as the explanation and did not ask whether the part
  of England would do as well. It would (R2).

## Verdict (to quote)

I read the draft of this page once against the outputs, and made again by a program of my own the looks it leans on:
every figure in its words is the outputs', and the ones I made again came out the same. The chief sentence is now as
narrow as the figures are. I marked five places where the words still say more, or less, than the figures carry (his
distinction between a low and a middling barometer is larger than "small"; the lie of an airfield cannot be told
from the part of England with ten airfields; three smaller), and eight lesser things. I have not seen the page as
mended.

Counts: REQUIRED 5, SUGGESTED 8.

## A. The story's figures, and what I made again

**Looked up by program** (nums219.py, on the text of the built page): 166 different figures of two or three
decimals, every one in an output; 23 counts with a comma, every one; 48 figures of one decimal, each with a figure
of the outputs that rounds to it (six of them shares told in 100); 71 values with a range, each standing with the
same three numbers on a line of real.out, after.out or an output of mine. The story's sentences I then read one by
one beside those lines.

**Made again by my own program** (make219.py), each beside the page's figure:

| what | the page | mine |
|---|---|---|
| hours 1 and 2 after the bottom less the two hours up to it | +0.52 (+0.29 to +0.75) | the same; 4,302 events |
| hours 3 and 4 | +0.27 (-0.04 to +0.57) | the same |
| hours 5 and 6 | -0.04 (-0.39 to +0.29) | the same |
| hours 7 to 12 | -0.68 (-1.10 to -0.28) | the same |
| west winds less south winds, eleven airfields | +3.02 Newcastle to -1.98 Stansted | the same eleven values |
| rank correlation over the ten airfields | +0.82 | +0.818 |
| shufflings matching as well | 56 of 20,000 | 10,557 of all 3,628,800 orderings: 58 in 20,000 |
| before, all reports, 140 to 220 degrees | 62 in 100 | 61.6 |
| after, all reports, 200 to 280 | 64 | 64.0 |
| after, 22 knots or more: 230 to 280; 290 to 010; 020 to 070 | 80; 11; under 1 | 79.8; 11.1; 0.5 |
| before, 22 knots or more, 170 to 220 | 64 | 64.1 |
| A_low at each of the ten airfields | below nought at each | below nought at each; clear at six |
| M_low with each airfield left out | +0.37 to +0.81; all but the first clear | the same |
| M_low with every airfield weighted alike | +0.52 (+0.13 to +0.93) | the same |
| twelve hours after the bottom less twelve up to it | +0.52 (+0.20 to +0.85) | the same |
| middling, whole day after the rise less whole day before the turn | +0.94 and -0.02 by half-year | the same |
| all reports by twelfth of the compass; of 22 knots or more | two rows of twelve | the same to the unit |

One count differs by one: the page has 3,743,534 reports with a direction in all weather, I have 3,743,533.

**Sentences of the story that say more than their figure:** two (R3 and R4 below). The rest I found carried, among
them: "two hours, at the median"; "0.6 of a knot on a wind of 11.6 knots"; "(2.0 knots)" and "from 0.4 of a knot
less to 0.4 more"; "four in five of the low turns"; "fewer than in any six hours taken at random (23 in 100)"; the
three quotations of FitzRoy that are new on this page ("for scales of common barometers", "at exposed fishing
villages", "young officers at sea") stand in the saved text.

## B to G. The findings

### REQUIRED

**R1 (B, your addition to my R3). "What is left of his distinction is small" says less than the figures carry.** The
page sets A_low (-0.44) beside A_mid (-0.62), says "they say the same of a low barometer, where he says the
opposite", and leaves the distinction to the lowest bottoms. Both do drop after a rise of 2 hPa. But his sentences
are a contrast of two barometers, and the contrast is there. One class less the middling in the GAIN, reckoned in
the same redrawings (after-looks of mine, not made by you):

| less the middling | the plan's GAIN, plain | within the month of the year | counted from the bottom |
|---|---|---|---|
| 995 or lower | +0.17 (-0.06 to +0.42) | +0.55 (+0.31 to +0.80) | +0.53 (+0.28 to +0.80) |
| 983 to 995 | +0.03 (-0.21 to +0.27) | +0.38 (+0.12 to +0.62) | +0.39 (+0.14 to +0.66) |
| 982 or lower | +0.68 (+0.24 to +1.13) | +1.23 (+0.78 to +1.68) | +1.01 (+0.50 to +1.52) |

"Within the month of the year" is how the plan itself set low against middling (its K), because the two classes fall
in different seasons; plainly counted the low and the middling are not clearly apart. So:

> But the six hours after a low barometer's first rise were less windy than the two hours up to it as well (0.4
> less), where he says the opposite. What is left of his distinction is a matter of degree: month by month the drop
> was half a knot smaller after a low barometer than after a middling one (0.3 to 0.8, by my checker's count), and
> after bottoms of 982 or lower there was no drop to be seen.

**R2 (C). The lie of the airfield cannot be told from the part of England.** The three airfields are three of the
four that lie furthest north, and the ten airfields ranked from north to south rank by M_low nearly as well as they
do by "west less south": +0.76 (75 in 10,000 orderings do as well) against +0.82 (29 in 10,000). Latitude and "west
less south" themselves go together (+0.56). A depression passes to the north of most of England, and the west wind
behind its trough may simply blow harder further north, at any site. Ten points cannot part the two, and the look
"for its quarter" cannot either, since an airfield's mean west wind holds both. (The latitudes are from my own
knowledge of where the airfields lie, not from a file; only their order is used.)

What I would allow, sentence by sentence:

- For "The reason looks to be the lie of each airfield as much as the weather": "It goes with where each airfield
  stands."
- For "What the three have in common is how they lie to the wind": "What the three have in common is that their west
  winds are, in any weather, much stronger than their south winds; and that they lie in the north."
- To add after the rank correlation: "From north to south the ten rank nearly as well (0.76). Whether it is the lie
  of the airfield or the part of England, ten airfields cannot say."
- "An airfield's west winds may be strong on the whole partly because they so often blow behind a trough": as it
  stands.

"An airfield is one place on land, and the second picture shows how much the place matters" (under "What this is
not") is fair as it stands: place covers both.

**R3 (F, my S7). The fold says the opposite signs of the middling in the two half-years "are the weather's and not a
leftover of the daily round", and gives whole-day figures of +0.94 and -0.02.** Those two are not of opposite signs:
the second is nought (-0.32 to +0.28). They are the plan's whole-day form, which is lopsided for a hump (its day
before ends at the eve, some hours before the wind's height; its day after begins just past it), so it leans to the
after side. The figures that carry the sentence are the whole days about the lowest reading itself, +0.61 (0.43 to
0.81) and -0.34 (-0.61 to -0.07), which I made in check-self-65 and you did not make; and that within each half-year
the plan's figure has one sign for signs before noon and after noon (+1.18 and +0.56; -0.32 and -0.67), which you
did make. Give those, or say of yours what it is.

**R4 (A). "Less windy at every airfield that had turns enough to judge" (the summary) and "at each of the ten
airfields" (the second section).** Below nought at each of the ten as a point value, yes. Clear at six: Heathrow,
Gatwick, Stansted, East Midlands, Manchester, Bristol. Not clear at Birmingham (-0.26; -0.56 to +0.12), Liverpool,
Leeds Bradford and Newcastle (-0.34; -0.73 to +0.04). The page is careful everywhere else to say "cannot tell" of a
range that reaches nought.

> ... and at each of the ten airfields with turns enough the figure was below nought, clearly so at six.

**R5 (F). A promised print is told as an after-look, in three places.** "The plan did not ask what each airfield
said. Looked at afterwards, that is where the figure comes apart"; "What the airfields did with the chief one I
found only afterwards"; "Nobody asked that the airfields be looked at one by one before the lock". The plan promised
M_low, A_low and M_mid by airfield, and the scoring program printed them at the scoring. What the plan lacked was a
check by airfield that DECIDES (the first fold says exactly that). What was made afterwards is the three against the
eight, each left out in turn, the airfields weighted alike, and the west and south winds.

> The plan printed each airfield and let none of them decide. Read afterwards, that is where the figure comes apart.

### SUGGESTED

**S1 (D). Title and first picture: carried, and it can be said more strongly, with one limit.** Hour by hour from
the bottom the hour after it is the highest (4.42), above the hour up to it by 0.47 (0.30 to 0.65), above the second
hour after by 0.27 (0.13 to 0.41). In 2,000 redrawings of the months the highest of the twelve hours about the
bottom is the hour after it in 1,999, and in 2,000 of 2,000 redrawings of the years. That is nothing like the
made-up worlds, where the top hour stood 0.02 of a knot above the next and fell after the sign in 32 worlds out of
sixty. The limit is the page's own lesson. Of the ten airfields with turns enough, the highest hour is the first
after the bottom at seven, the third after at Leeds Bradford, and four and five hours BEFORE the bottom at
Birmingham and Stansted. The first hour after the bottom less the two hours up to it is above nought at nine of the
ten (not at Stansted: -0.30) and clear at eight. "At eight of the ten airfields the strongest hour lay within three
hours after the lowest reading" would fit in the second section.

**S2 (B, my R5). The change by the sharpness of the turn is in the fold only.** It is known at the rise and it is
large: +1.45 where the rise came within two hours of the bottom, -0.65 (clear the other way) where it came after
more than four. One sentence under "Two more things narrow it" would carry it.

**S3 (B, my S5). The 22-knot shares are plain speeds.** "15 turns in 100 before, 21 after" has the daily round in
it: for rises before noon the difference is 9.0 in 100, for rises after noon 2.7 and not clear (-0.2 to +5.5). A
clause in the fold.

**S4 (B, my S6). Prints the plan promised and the page does not tell.** The plan says the other prints "are told".
Not on the page: the two halves of the record (+0.36, not clear; +0.79); the eight 3-hour blocks of the rise (every
one above nought, +0.10 to +1.16); rises before and after noon (+0.83; +0.40, not clear); the three other readings
(falls of 8 hPa or more +0.61; the lowest of one day +0.78; 3 hPa for 2 +0.75: all clear); the first of a chain
(+0.52, clear); turns signed at one or two airfields only (-0.10, not clear); K at equal fall. A short paragraph in
the fold of figures would do; the first of them bears on "in other years".

**S5 (E). The pictures.** Each shows what its caption and alt text say, and the words on the axes are now the page's
own. Picture 1: for the middling the hour up to the bottom and the hour after it stand level (2.58 and 2.59); "2.6
at the peak" is right. Picture 2: the agreement of the two rankings rests on the four airfields at the ends, which
stand in the same order both ways; the six in the middle do not (East Midlands stands second from the left and sixth
from the bottom of the ten). "Nearly as they rank" is fair; "as the second picture shows" might say "at its two
ends". Picture 3: right.

**S6 (F). Small things in the folds.** "Above nought at 2 of the 11 airfields" (for its quarter) counts Norwich,
whose figure is under the floor: "at 2 of the ten". The strong reports by quarter under "From what quarter" (80, 11,
under 1, 64 in 100) are after-looks and the section does not say so. In the fold on the made-up weather the order is
turned: the mark was replaced by the weaker form first, and my reckoning from the report times came after. "My
checker's three reports" will be four. "Nobody has read this page yet" stands twice.

**S7 (B). What need not be carried, and is not.** My S8 of check-self-65 (the page does not say "after any first
rise"); the three and the eight with every half-day counted once; the redrawing of airfields is in the fold, which
is the right place.

**S8 (B, R4). "May have had an hour or two of the strongest wind still ahead".** The strongest hour is the first
after the lowest reading; the two hours after it are 0.5 above the two before; hours 3 and 4 are not clearly above.
"An hour or so" is what the figures carry for a watcher who sees the rise half an hour late.

### Is check-self-65 carried?

| my finding | carried | where |
|---|---|---|
| R1 three airfields | yes | summary, third section, fold; the chief sentence is narrow enough |
| R2 winter half | yes | "Two more things narrow it"; fold |
| R3 his "less wind" | yes, and taken further | fourth section; see R1 above |
| R4 "foretells" and the 2 hPa | yes | summary, second section, "Looked at afterwards" |
| R5 sharp turns | in the fold | S2 above |
| R6 under the floor | yes | none given; one count in S6 above |
| S1 where the hours are placed | yes | fold |
| S2 for its quarter | yes | third section, fold; see R2 above |
| S3 K with the weights; K at three and eight | yes | fourth section, fold |
| S4 the quarter of the strong reports | yes | fifth section, fold |
| S5 the 22-knot shares | in part | S3 above |
| S6 untold prints | in part | S4 above |
| S7 the half-years of the middling | yes, with the wrong figures | R3 above |
| S8 "after any first rise" | not said | need not be |

### G. What the page says of me

Right, both sentences. I had read the plan twice before its seal and some of the sealed wording is mine; your
message for check-self-65 named your chief figure before I had made mine; I made the look "for its quarter" and you
made it again with the same figures. One more thing would be true to add: the hole in the plan that the page calls
its chief fault was mine as well, since I asked for no check by airfield in either reading.

## What I did not check

- The builder and its assertions; whether the built page is what the source and the builder give; the links.
- after.out beyond what the page uses: its looks 2, 8 (the moved days) and 14 were read, not made again.
- The first two folds' figures were compared with real.out by program as strings and by eye for their place; not
  made a third time.
- The made-up worlds, the search for what is known, Glaisher (unopened by either of us): as before.
- My new figures (R1's table, S1's by airfield, R2's north to south) are single runs of one definition each, tried
  on no made-up world.
- The page as mended.

## Commands

All from my folder s219; one process, one thread, nice -n 15, the venv's python with -I -B.

- `text219.py` (the built page as plain text): work/draft.txt
- `nums219.py` (every figure looked up; every value with a range beside an output line): out/nums219.out
- `make219.py` (your after-looks made again; the hour of the highest wind; north against south; his distinction in
  the gain): out/make219.out

## Files

- This report: /home/agent1/night/check/check-self-66.md
- My folder: /home/agent1/night/check/s219/ (programs; out/; rep/ copies; work/ the draft as text; start219.sha)
- Read: /home/agent1/.cache/draft/blow/blow.html and its three pictures, /home/agent1/blowpage/plots.out,
  /home/agent1/blow/out/after.out, /home/agent1/blow/out/real.out, /home/agent1/blow/sheet/expectations-blow.md (the
  prints promised), /home/agent1/glass/lit/pg23921.txt (three quotations)

## Closing checks

- The fifteen files I fingerprinted at my start (the built draft, its source, builder and plotting program with its
  print, the three pictures, after_blow.py, after.out, after.json, real.out, real.json, the sealed sheet and my
  check-self-65) are unchanged at my close; the 20 sealed files are as sealed.
- Every signed figure of this report (77 different) and every plain decimal was looked up by program in my outputs,
  real.out or after.out; the two not found there are a share told in 100 (+5.5) and the 10,000 of "in 10,000
  orderings".
- No address, harness path or identifier in this report or in rep/ (by pattern: 0 lines); the two words I avoid: 0;
  plain ASCII; no line over 118 wide; the names pass over my folder gives an empty total.
- Nothing of mine is running; the error files of my runs are empty. Nothing of mine is under your folders.

Counts: REQUIRED 5, SUGGESTED 8.

FINISH 07:20 UTC, 14 December 2026.
