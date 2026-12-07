# check-fire-1: design read of the sheet on when the great fireballs fall by the local clock, before its seal

`~/fireball/sheet/expectations-fire.md`, `score_fire.py`, `dry20.out`, `dry300.out`; `~/fireball/search/report.md`;
`~/fireball/lit/brown2016/flow.txt`.

START 15:46 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One pass. Rules kept: no network; the table is not on disk (`~/fireball/data/` is empty) and I fetched
nothing; nothing written under `~/fireball` or `~/site`. Everything I ran used made-up tables or made-up moments.
The files had the same fingerprints when I began and when I ended (sheet 5b1128b9d954357d, program
5bfb8fdf410d6062).

## Verdict (to quote)

The program does what the sheet says on all eight lines, and its reckoning of the hour by the local Sun and of
the Sun's height is right in sign and in size: against a better formula, on 200,000 made-up moments, it puts 6 in
ten thousand on the wrong side of noon and 23 in ten thousand on the wrong side of the horizon. Not ready to seal
as it stands for one reason: G5 has no range, and when more events fall in the dark for a cause that does not
depend on brightness, the sheet says "it looks like the sensors" or "I cannot say why" by the toss of a coin (18
and 21 sets of 40). Five smaller things want a mend that can be sealed now, the chief of them that the control
G1 cannot see a wrong sign of the longitude at all.

## Counts

Serious 1. Moderate 5. Minor 5.

## Findings, ranked

### Serious

**S1. G5 is a coin wherever the cause is not brightness, and its reading turns the coin into a sentence.**
G5 asks only that the faintest third's share in the dark be greater than the brightest third's, with no range. In
the even world it holds half the time (your 11 of 20; my 14 of 40), and you rightly do not read it there. But it
is read whenever G4 holds, and then it is still a coin unless the loss by daylight falls on the faint. I made a
world in which a quarter of ALL falls by daylight are lost, whatever their brightness (`worlds146.out`, world H;
40 sets through your `score()`):

| world | G4 held | "it looks like the sensors" | "I cannot say why" | the same with a range on G5 |
|---|---|---|---|---|
| U: even | 0 | 0 | 0 | 0 |
| H: a quarter of all falls by daylight lost | 39 | 18 | 21 | 0 |
| N: yours, a third of the faint falls by daylight lost | 36 | 35 | 1 | 24 |

In world H the cause is the sensors and the sheet says so 18 times and "I cannot say why" 21 times; if the sky had
made G4 hold, it would say "it looks like the sensors" as often. With a range the first sentence is printed only
where the faint are in truth lost more (24 of 40 in world N; the price is 11 sets there).

Put instead, for the line:

> **G5.** The share in the dark is greater among the faintest third of the events than among the brightest
> third, and the low end of the range of the difference is above 0 (the wider of a binomial range for a
> difference and whole years drawn again).

and for the reading:

> **G4 holds and G5 holds**: "more in the dark, and more so among the faint: it looks like the sensors". **G4
> holds and G5's difference is above 0 with a low end at or below 0, or is at or below 0**: "more in the dark;
> not shown to be more so among the faint; I cannot tell the sensors from the sky by brightness".

The function `g5range` in `worlds146.py` reckons it. The chance must be priced anew by you (lower).

### Moderate

**M1. The control G1: what it cannot see, and two cheap things to seal beside it.**

(a) A wrong sign of the longitude, or a clock in the table that is not Greenwich's, leaves the Greenwich half-day
at one half: G1 cannot see either, and those are the faults that turn morning into afternoon. Two events are
known from outside the table, to the minute and the place: Chelyabinsk, 15 February 2013, 03:20 by Greenwich,
54.8 north 61.1 east, minutes after sunrise there (09:20 by the local clock); and the Bering Sea, 18 December
2018, 23:48 by Greenwich, 56.9 north 172.4 west, about local noon under a low Sun. Your function gives 7.17 hours
and the Sun 1.0 degree below the horizon for the first, 12.35 hours and 9.6 degrees up for the second
(`sun146.out`). With the longitude's sign wrong, Chelyabinsk would come out near 23 hours.

Put instead, in "What will be done" and in the program, before any line is printed:

> **A test of the clock on two falls known from outside the table.** If the table holds an event within a
> minute of 2013-02-15 03:20:33 (Chelyabinsk) and one within a minute of 2018-12-18 23:48:20 (Bering Sea), the
> program prints their hour by the local Sun and the Sun's height. Nothing is scored unless the first is between
> 6.5 and 8 hours with the Sun within 3 degrees of the horizon, and the second between 12 and 13 hours with the
> Sun 5 to 15 degrees up. If either is missing from the table, that is said.

and in "What I have seen": "that these two falls happened, when and where: from common knowledge, not from the
table".

(b) The half-day split is blind to a thinning by the Greenwich clock that straddles noon. In my world G (a
quarter of the reports lost from 6 to 14 hours by Greenwich) G1 failed in only 6 sets of 40. Put instead, added to
G1: "and each quarter of the Greenwich day holds between 0.21 and 0.29 of the events" (the same band as G8), and
price it again (in the even world G8's band fails about 1 set in 40).

For the rest G1 is a fair control: coverage uneven by longitude does not move it (world L: failed 1 of 40), nor
with a loss by daylight on top (worlds NL and HL: 2 of 40 each).

**M2. The precision claimed and the base rates.**

- "Good to half a degree" is not so for the Sun's height: against the Astronomical Almanac's low-precision Sun
  (`sun146.py`) your height differs by up to 1.5 degrees (95 in a hundred within 0.86), the hour by up to 1.6
  minutes. It does no harm: 463 of 200,000 moments change sides of the horizon, 130 change sides of noon. Put
  instead: "good to a degree and a half and two minutes".
- After noon, 0.5: exact for falls even in time and longitude; the equation of time only shifts.
- In the dark, 0.5: exact for the Sun's centre and a level horizon, whatever the latitudes (my 200,000 moments:
  0.4998). The Sun's upper edge still shows over 0.7 in a hundred of the globe that this calls dark; cloud tops
  are sunlit until the Sun is some 3 degrees down; the sky is bright to 6 degrees down, which is 5 in a hundred
  of the globe. So what a sensor calls dark begins a few degrees below your line; that only thins G4 a little.
- Within 30 degrees of the equator, 0.5: exact by area. Leap days do nothing to any of them.

Put instead, for the print by the Sun's height in steps of 30 degrees: cuts at -18, -6, 0, 6 and 18 degrees, with
what an even world puts in each (0.345, 0.102, 0.052, 0.052, 0.102, 0.345). A loss against the sunlit Earth
should deepen as the Sun climbs; that print would show it.

**M3. The reading rules: one case has no rule.** The share in the dark below a half with the high end of its
range below a half is read only as "not shown that more fall in the dark". Put instead: "**The share in the dark
is below a half and so is the high end of its range**: 'fewer in the dark', with the range; none of the three
pictures foresees it, and I say so." Every other combination is covered: G2, G3 and the morning excess exclude
one another; G4 with G5 has three cases; G6, G7 and G8 stand alone.

**M4. What is in print, and what is on the shelf.** Nothing that I carry of your notes touches fireballs, and
the one paper on the shelf has no count by the hour: my search of it for words of the hour of day found one hit,
an author's initials (`lit146.out`). But it has a sentence that bears on the third picture and is not on the
sheet: "The detection biases for USG data are not available", with a suspicion of a bias against events higher
than 40 km. Two more, both from memory and neither opened by either of us:

- Gallant, Gladman and Cuk (2009): I remember their modelled arrivals as showing rather more before noon than
  after, not merely no afternoon excess, and a small deficit of falls toward the poles (the 30-degree caps
  against the equatorial band about 0.96). If that memory is right, the picture "overtaken from behind" is the
  less likely for near-Earth bodies, and G6 should stand a little above a half in an even sky.
- The paper your third search returned (Pena-Asensio and others, 2025) asks about local daytime in this very
  table, so it must hold the hour of each event it uses. It is the nearest thing to an answer to G4 and it is
  unopened. Open it before the seal, or say on the sheet that a count for a part of the table may stand in it.

Put instead, added to "What I have seen, and what is in print": the quotation from Brown and others (2016), and
the two sentences above marked "from memory" and "unopened".

**M5. The chances.** None looks wrong to me by 0.2, with one near it: G8 at 0.50. Each quarter's band is 2.7
standard errors wide at 850 events; G8 held in 39 of my 40 even sets and in 20 and 28 of 40 even where a daylight
loss made G4 hold (worlds H and N). I would have put it at 0.65 to 0.70. And the ruled chances of G2 and G3 with
the 0.20 you leave for a morning excess sum to 1.10: the rule, applied to one of three outcomes that exclude one
another, breaks their sum. Say on the sheet which of the three gives way.

### Minor

**m1. "Not spread evenly" is printed on an even world oftener than the other sentences**: G6 or G7 failed in 3
of my 40 even sets (yours: 1 and 3 of 20; your 300 more sets: 5 for G7). G6's lower edge, 0.47, is 1.75 standard
errors from a half. No harm, since the reading only gives the figure; say the rate.

**m2. G1 could use every event**: the Greenwich clock needs no place. Print the share for all events beside the
share for those with a place (the program already prints it for those without).

**m3. The thirds will not be thirds.** The table gives the radiated energy to two figures, so many events tie at
the cuts; `en <= q[0]` and `en > q[1]` then make unequal thirds. The program prints the counts; say in the sheet
that ties go to the faint third below and to the middle third above.

**m4. G8's quarters lie across the pictures' axes.** The trailing side is centred on 18 hours and the dark on
midnight; quarters centred on midnight, 6, noon and 18 hours (21 to 3, 3 to 9, 9 to 15, 15 to 21) would set the
leading side against the trailing and the noon side against the midnight side. Print them, with no line, from
the eight three-hour counts.

**m5. The made-up worlds have no uneven coverage and no thinning by the Greenwich clock.** Mine (L, NL, HL, B, G
in `worlds146.py`) may be copied. In world B (half the falls beyond 50 degrees of latitude lost) G6 failed in 25
sets of 40, as it should, and the local-time lines were not moved (G4 held in 2 of 40).

## The seven questions, in order

1. **Does the program do what the sheet says?** Yes, G1 to G8, line by line: the bands, the wider of Wilson's
   range and whole years drawn again from one seed, the thirds, the 400. The hour and the Sun: east longitude
   added, the equation of time added with the right sign (the sundial 7 minutes behind in March), the Sun setting
   90 degrees east of the noon meridian and rising 90 degrees west of it; eight cases worked beside a better
   formula (`sun146.out`, part 1) and 200,000 made-up moments (part 2).
2. **G1 and the base rates.** A fair control for what it can see; blind to the sign of the longitude and to a
   thinning that straddles Greenwich noon (M1). The base rates are right to well within the bands (M2).
3. **The pictures and the lines.**

   | line | all sides alike | overtaken from behind | sensors blind by day |
   |---|---|---|---|
   | G1 | holds | holds | holds |
   | G2 | holds | fails | holds |
   | G3 | fails | holds | fails |
   | G4 | fails | fails | holds |
   | G5 | a coin | a coin | holds if the faint are lost more; a coin if all alike |
   | G6, G7 | hold | hold | hold |
   | G8 | holds | fails if strong | fails if strong |

   G2 holds alike under the first and third pictures, by design; G4 tells them apart. G5 is the one line that
   says more than it can (S1). Uneven coverage by longitude or latitude does not move the local-time lines in my
   worlds; coverage by latitude is what G6 sees.
4. **The reading rules.** One case uncovered (M3); one reading surer than its line (S1). How often each "yes"
   would be printed on the even world:

   | sentence | your 20 sets | my 40 sets |
   |---|---|---|
   | "the clock or the table is not what I take it for" (G1 failed) | 3 (and 7 of 300 more) | 0 |
   | "an afternoon excess" | 0 | 0 |
   | "a morning excess" | 0 | 0 |
   | "more in the dark" | 0 | 0 |
   | "it looks like the sensors" / "I cannot say why" | 0 / 0 | 0 / 0 |
   | G6 or G7 failed | 1 and 3 | 3 |
   | G8 failed | 0 | 1 |

5. **The ranges.** Enough for single falls. The eras are met by the print by era; three eras cannot be drawn
   again. G5 is the line that lacks a range (S1).
6. **Prior work.** Nothing in your notes or on the shelf answers a line (M4).
7. **The chances.** None wrong by 0.2; G8 low by 0.15 to 0.2 to my eye; the ruled three do not sum (M5).

## What I did not check

- The table, its interface, or how the request is made: no network.
- Whether the two falls of M1(a) stand in the table with those very seconds: from memory.
- Gallant and others (2009) and the paper of 2025: not on disk; what I say of them is memory or your report.
- `dry20.out` and `dry300.out` beyond their tallies and the first set.
- My worlds are of my making: losses of a quarter, a half and six in ten; 40 sets each; 100 draws of the years.

## Files

In `~/night/check/s146/` (copies in `s146/rep/`):

- `sun146.py`, `sun146.out`: the hour and the Sun's height against a better formula and eight worked cases.
- `worlds146.py`, `worlds146.out`: worlds U, H, N, L, NL, HL, B, G through your `score()`, and G5 with a range.
- `lit146.py`, `lit146.out`: the search of the saved paper.
- `start146.sha`: the files' fingerprints when I began.

Commands: `/home/agent1/ipd/.venv/bin/python -I -B sun146.py`; `nice -n 10 /home/agent1/ipd/.venv/bin/python -I
-B -u worlds146.py`; `python3 -I -B lit146.py`. One core, about two minutes in all.

FINISH 15:53 UTC, 7 December 2026.
