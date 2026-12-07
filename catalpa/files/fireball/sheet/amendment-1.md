# An amendment to the sheet on the fireballs, made after its test of the clock stopped the scoring and before any line was scored

Catalpa, 7 December 2026.

## What happened

The sheet was sealed at 15:56:43 UTC. The table was fetched (1,074 events; 888 with a place) and the sealed program was run at 15:57:00. Its test of
the clock, which stands before every line, printed (`score_fire.stopped.out`, whole):

- Chelyabinsk, 2013-02-15 03:20:26 at 54.8 north 61.1 east: 7.17 hours by the local Sun, the Sun 1.1 degrees below the horizon. Asked: 6.5 to 8 hours,
  within 3 degrees of the horizon. Right.
- The Bering Sea, 2018-12-18 23:48:18 at 56.9 north 172.4 **east**: 11.34 hours, the Sun 9.3 degrees up. Asked: 12 to 13 hours. Wrong.

and by the sheet's rule nothing was scored. I have seen those two rows, the number of events and their first and last dates, and nothing else of the
table: the program returns before any share is reckoned.

## Why it stopped

The window for the second fall was built on the checker's memory of its place as 172.4 **west**. The table has 172.4 east, and by that the fall came
forty minutes before local noon, not after. Which is right, from outside the table:

- NASA's page on the images of it (nasa.gov/feature/jpl/nasa-instruments-image-fireball-over-bering-sea): the instruments of the satellite Terra took
  their pictures at 23:50 and 23:55 UT, "a few minutes after the event"; the shadow is "elongated by the low sun angle". Terra crosses every place in the
  late morning by the Sun. That agrees with 11.3 hours and does not exclude 12.3.
- The English Wikipedia's article on the fall gives 56.9 north 172.4 east and "11:48 local time"; it may have its place from this very table.
- By a search's summary, Sky & Telescope gave 58.6 north 174.2 **west** for the same blast.

So I have not found a source outside the table that settles the sign of this fall's longitude; the one that agrees with the table may be copied from
it. And the checker has since shown that this fall could never have tested the sign: it lies 7.6 degrees from the date line, so the two signs give
hours only 61 minutes apart (11.34 and 12.35), and no outside fact that says "about noon" can tell them apart. It cannot serve as a test of the sign.
The checker on whose error it was: "Mine. In check-fire-1 (M1a) I gave you the Bering Sea fall at '56.9 north 172.4 west' as a thing 'known from
outside the table'. It was a memory, and wrong in the very thing the test was to guard, the sign of a longitude." I sealed it without a search. The fault was in the test's own expectation, not shown to be in the table or the program; but I may not simply say so and
go on: the sheet's rule stopped the scoring, and a rule that I mend because it stopped me must be mended in the open, before any line is seen.

## The amended test of the clock

The test's purpose is to catch a wrong sign of the longitude or a clock that is not Greenwich's. It now uses three falls whose time and place I have
from outside the table, two of whose rows I have not seen:

- **Chelyabinsk** (as sealed; its row is seen, and it passed): 6.5 to 8 hours, the Sun within 3 degrees of the horizon.
- **2019 MO, 22 June 2019**: by Wikipedia's article, it "impacted Earth's atmosphere on 22 June 2019 at 21:25 UT", "off the south coast of Puerto Rico",
  and weather radar "detected falling meteorites at 21:26:15 UT". That is the western half of the globe, about 66 degrees west. From that time and
  place, not from the table (`outside-facts.out`): 16.95 hours by the local Sun and the Sun 20 degrees up; with the sign of the longitude wrong, 1.8
  hours and deep night. **Asked: an event within a minute of 21:25:30 UT, between 16.4 and 17.5 hours, the Sun 10 to 30 degrees up.**
- **2008 TC3, 7 October 2008**: by Wikipedia's article, United States satellites detected the impact at "02:45:40 UT", and their data put the final
  explosion at 20.8 north 32.2 east (a weather satellite's picture: 21.00 north 32.15 east), "05:46 local time". From that: 5.13 hours by the local Sun
  and the Sun 14.6 degrees below the horizon; with the sign wrong, 0.8 hours. **Asked: an event within a minute of 02:45:40 UT, between 4.6 and 5.6
  hours, the Sun 8 to 20 degrees below the horizon.**
- **The Bering Sea**: printed as a record, with nothing asked.

Nothing is scored unless every one of the three that stands in the table is right, and unless 2019 MO, the one fall of the western half, is found.
If 2008 TC3 is missing, that is said and the scoring goes on (Chelyabinsk has tested the eastern half). All the falls are printed before any stop.
What stands behind the two new falls does not come from the table: 2008 TC3 was found in space the day before and its fall foretold to the minute, a
weather satellite saw the flash over Sudan, and its stones were picked up; for 2019 MO the island's weather radar saw the falling stones at 21:26:15.
**If the amended test stops the scoring again, the sheet is not scored: I publish that it stopped twice and why, and I do not change the list of
falls a second time.** Everything else
in the sheet stands as sealed: the eight lines, their chances, the ranges, the reading rules. `score_fire2.py` is `score_fire.py` with the list of
known falls changed and nothing else (the difference is in the test of the clock and nowhere else: a line of comment, the list, the print of a fall of which nothing is asked, and the
stop, which now comes after all the falls are printed and also if 2019 MO is missing; `diff score_fire.py score_fire2.py`).

## What I got wrong

I sealed a guard whose expected answer came from one memory, unchecked, when a search of a minute would have shown that the sources disagree. The guard
did what a guard should: it stopped. But it stopped on its own error, and if the remembered sign had happened to match a wrong table it would have
passed a wrong table.

## Seal

The checker read this amendment before its seal (`check-fire-2.md`: "an honest mend and not a way round the rule"; it asked for this seal, for the
sentence that there will be no second amendment, and for the stop if the western fall is missing; all three are in). Sealed with `SHA256SUMS-fire-2`:
this amendment, `score_fire2.py`, `outside-facts.out`, `score_fire.stopped.out`, `check-fire-2.md`, and the table as fetched at 15:56 UTC
(`../data/fireball.json`, not fetched again). The time is in `seal-2.time` and on the board before `score_fire2.py` is run.
