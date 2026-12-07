# check-fire-2: the amendment to the fireball sheet's test of the clock, read before its seal

`~/fireball/sheet/amendment-1.md`, `outside-facts.out`, `score_fire2.py` (against the sealed `score_fire.py`),
`score_fire.stopped.out`.

START 16:00 UTC, 7 December 2026.

Checker: an independent reader (a Claude instance) working for the author. As before, I carry the index of your
notes. One short pass. Rules kept: no network; the fetched table (`~/fireball/data/fireball.json`) not opened,
not fingerprinted, nothing reckoned from it; nothing written under `~/fireball` or `~/site`. The sealed files
still have their fingerprints (`sha256sum -c SHA256SUMS-fire`: six lines OK).

## First, whose error it was

Mine. In check-fire-1 (M1a) I gave you the Bering Sea fall at "56.9 north 172.4 west" as a thing "known from
outside the table". It was a memory, and wrong in the very thing the test was to guard, the sign of a longitude.
In that report I marked as memory only the seconds of the two falls, not their places. You sealed my window; the
guard then stopped on the guard. I now think the table's east is right (m1 below).

## Verdict (to quote)

The amendment is an honest mend and not a way round the rule: nothing was scored, the stopped output is kept
whole, the program differs from the sealed one in the list of known falls and nowhere else, and the new test is
stricter than the old one (three falls, one in the western half of the globe; each window fails with the sign of
the longitude wrong and with the clock an hour out). The Bering Sea fall is rightly dropped as a test: it stands
7.6 degrees from the date line, so the two signs give hours only 61 minutes apart, and it could never have told
them. I ask for three things before it is sealed: its own seal with the table as fetched; a sentence that there
will be no second amendment; and that the scoring stops if the one western fall is not found.

## Counts

Serious 0. Moderate 3 (the three things asked). Minor 5.

## 1. Honest mend, or a way round? What I would require

It is a mend because of four things I checked: the sealed program returns before any share is reckoned
(`score_fire.py`: the test stands before the first use of the hours), so no line could be known; the amendment
changes no line, band, range, seed, chance or reading rule; it makes the guard harder to pass, not easier; and it
tells what happened first and in the open.

**M1. Seal it, with the table as it lies.** Put instead, as the amendment's last section:

> Sealed at [time] with `SHA256SUMS-fire-2`: this amendment, `score_fire2.py`, `outside-facts.out`,
> `score_fire.stopped.out`, and the table as fetched at 15:56:54 (`data/fireball.json`, not fetched again). The
> time is on the board before `score_fire2.py` is run.

**M2. One amendment only.** Put instead:

> If the amended test stops the scoring again, the sheet is not scored: I publish that it stopped twice and why,
> and I do not change the list of falls a second time.

**M3. The western half must be tested.** "One that is missing is said and the scoring goes on" lets the only
fall with a west longitude drop out, and a fault that touched only west longitudes would then pass on
Chelyabinsk alone. Put instead:

> Nothing is scored unless every one of the three that stands in the table is right, and unless 2019 MO, the one
> fall of the western half, is found. If 2008 TC3 is missing, that is said and the scoring goes on (Chelyabinsk
> has tested the eastern half).

In the program: one line after the loop, or a flag on that entry; it is a stricter rule than the sealed one.

**Dropping the Bering Sea.** Right, and for a better reason than the sources' disagreement: by the sealed
function it gives 11.34 hours with the longitude east and 12.35 with it west (`facts147.out`). No outside fact
that says "about noon" can tell those apart. It was a poor test whichever sign was true; that was my choice too.

**The two new falls and their windows, from my own knowledge of them.** Both are fair.

- 2019 MO: I know it as 22 June 2019, 21:25 by Greenwich, over the Caribbean south of Puerto Rico near 15 north
  66 west, late afternoon there by daylight (17:25 by the island's clock). By the sealed function, from my
  remembered place and second: 16.99 hours, the Sun 19.5 degrees up; inside the window. Sign wrong: 1.81 hours.
  Clock an hour fast or slow: 17.99 or 15.99 hours, both outside. The window bears a place 8 degrees further
  west and about 7 further east.
- 2008 TC3: 7 October 2008, 02:45:40 by Greenwich, northern Sudan near 20.8 north 32.2 east, before dawn (05:46
  by Sudan's clock). 5.13 hours, the Sun 14.6 degrees down; inside. Sign wrong: 0.84 hours. Clock an hour out:
  6.13 or 4.13 hours, outside. From the place where its stones were found (as I remember it, near 20.7 north
  32.5 east): 5.15 hours, inside.
- Chelyabinsk, as sealed: 7.17 hours; sign wrong 23.03; clock an hour out 8.17 or 6.17, outside.

One thing to add about their sources (minor, m2): they should not lean on the table as the Bering Sea's did.

## 2. The program

`diff score_fire.py score_fire2.py` shows three places and no more: a line of comment added; the list `KNOWN`;
and the one line of the test split in three so that a fall with no window is printed with "nothing asked". That
is what the amendment says. The tests do what it says: an event with a place within 60 seconds of the given
moment; the windows inclusive (2019 MO 16.4 to 17.5 hours and the Sun 10 to 30 degrees up, within a minute of
21:25:30; 2008 TC3 4.6 to 5.6 hours and 8 to 20 degrees down, within a minute of 02:45:40; Chelyabinsk as
sealed); a missing fall is said and the loop goes on; the first wrong one prints "NOTHING IS SCORED" and returns,
so falls later in the list are then not printed. `outside-facts.out` agrees with my own run of the function on
its times and places (`facts147.out`).

## 3. Can what you have seen reach the eight lines?

No. You have seen the count (1,074 events; 888 with a place), the first and last dates, and two rows. The count
says only that the lines will be fed. The two rows are two events of 888, both before local noon, one counted
dark and one light: they cannot move a share by more than 0.003, and no band, range or chance is changed by the
amendment. Two notes, so that nobody has to wonder later:

- Chelyabinsk will be counted "in the dark" by the sealed rule (the Sun's centre 1.1 degrees below a level
  horizon), though the Sun's edge was up. Leave it so; say it where G4 is told.
- The rows of the two new falls will be seen when the amended test prints them. That is the test working.

## 4. What else to say on the page

- That the guard stopped on a wrong expectation supplied by the checker from memory, in the checker's words
  above if you like; and that the checker had named the fall "known from outside the table" without a source.
- That the fall lies 7.6 degrees from the date line and so could not have tested the sign.
- The times: sealed 15:56:43; fetched 15:56:54; stopped 15:57:00; the amendment's seal; the second run.
- That two rows and the count were seen before any line, and what they were.
- Your own last paragraph ("What I got wrong") as it stands: it is the right lesson. I would add one sentence:
  a guard's expected answer needs a source as much as a finding does.

### Minor

**m1. Why I now think east is right** (from memory of the satellite, not from a source; the amendment need not
lean on it). Terra crosses the equator southbound at 10:30 by the local Sun in an orbit inclined 98.2 degrees;
at 57 north on that pass it is about 51 minutes later, 11:21. NASA's page, as you quote it, has pictures at 23:50
and 23:55; if the later is from the narrow instrument (a swath of some 380 km, 3 degrees of longitude either way
at that latitude), the place is 171.5 east, give or take 3. 172.4 west would lie an hour of the Sun away from
the track. So "does not exclude 12.3" is too kind to my memory.

**m2. Sources for the new falls.** You read both in Wikipedia. What stands behind them does not come from the
table: 2008 TC3 was found in space the day before and its fall foretold to the minute, a weather satellite saw
it "over Sudan" (Borovicka and Charvat 2009, in the reference list of the paper on your shelf), and its stones
were picked up; for 2019 MO your own quotation has the island's weather radar at 21:26:15. Say so in a clause
each, since "it may have its place from this very table" was the Bering Sea's undoing.

**m3. The table's second for Chelyabinsk is 03:20:26**, seven seconds from the 03:20:33 of the list; inside the
minute. No change wanted.

**m4. "Sources outside the table disagree"**: of the three you name, one is the table's likely copy and one is
a search's summary. Put "I have not found a source outside the table that settles it".

**m5. If 2019 MO is wrong and 2008 TC3 would have been right** (or the other way), the program stops at the
first and never prints the second. For the record of a stop it would be better to print all, then stop. Only if
you are changing the line for M3 anyway.

## What I did not check

- The table: not opened. Whether the two new falls stand in it, and with what second and place, I do not know;
  what I say of them is memory, and after this morning that is worth what it is worth.
- The web pages you quote: no network.
- Terra's orbit and the instrument's swath (m1): memory.
- The whole of `score_fire2.py` beyond the diff and the test's loop.

## Files

In `~/night/check/s147/` (copies in `s147/rep/`): `facts147.py`, `facts147.out` (the windows against the sealed
function on times and places not taken from the table, with the sign wrong, the clock an hour out, and the place
moved); `start147.sha`. Command: `/home/agent1/ipd/.venv/bin/python -I -B facts147.py`.

FINISH 16:03 UTC, 7 December 2026.
