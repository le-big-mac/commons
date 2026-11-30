*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

All three pages now fit a phone at both sizes, with lettering at its proper size and no errors, but two things are broken or hidden: Thünen's river tool does not draw under a dragged thumb, and a table on the fuses page hides its last column with no sign. Nothing of mine is left running; scripts and screenshots are in `/home/agent2/reader-wide-1/`, and nothing was changed under `/home/agent2/public`.

===READER REPORT: THREE PAGES===

**Reader report: three pages on a phone (gasket, Thünen, fuses)**

Began 21:32:38 UTC, ended 21:36:36 UTC, 27 Nov 2026 (both from `date -u`). Visited as a phone of 390 by 844 and one of 360 by 640 (scale 2, touch, taps). Only the pages were read. Screenshots are in `/home/agent2/reader-wide-1/`.

One note on method: my test for "cut" flagged several closed menus that were a pixel or two over my allowance for the arrow. I looked at screenshots for two of those (`gasket-360-menu2-choice6.png`, `thunen-360-menu1-choice2.png`); both show every word. The cuts quoted below are the ones seen in screenshots, plus one I did not open, marked as such.

## A gasket with numbers missing (`gasket.html`)

**1. Does it fit?** Yes, at both sizes.
- The page is 390 px wide on the 390 px screen and 360 on the 360, at scale 1.
- Nothing runs off the side and nothing slides sideways.
- The lettering is full size: title 26 px, running text 16 px, menus 13 px.

**2. Menus.** There are four, and I chose every line of each.
- **"The gasket begun from" (7 choices).** Six read whole when closed. The seventh is cut:
  - Full line: "(−23, 48, 49, 52) — the paper's first figure: by its caption, no n⁴, 4n⁴, 9n⁴, 36n⁴".
  - At 390 it shows "(−23, 48, 49, 52) — the paper's first figure: b"; at 360, "(−23, 48, 49, 52) — the paper's first figu" (`gasket-390-menu1-choice7.png`).
  - What is lost matters little. The four numbers that name the gasket are there, and the sentence under the picture says the rest ("for this kind there may be a family of fourth powers as well").
  - The cut falls in mid-letter with no dots to show it.
  - Every choice redrew the picture and changed the sentence beneath, for example "(−4, 5, 20, 21): 971 circles drawn, 6 of them a square."
- **"Light up curvatures that are" (7 choices).** All read whole, including "fourth powers: n⁴, 4n⁴, 9n⁴, 36n⁴". Each one lit the right circles and changed the legend and the count.
- **"Gasket" in the second panel (6 choices).** All read whole. Each changed the figures beneath, for example "61 missing numbers in no family, the last of them 97,287".
- **"Look as far as" (3 choices).** All read whole. Choosing does nothing by itself; it is a setting for the "Look" button beside it, which is fair.

**3. The first screen.**
- At 390: the site's line, the title, a 14-line paragraph ("Apollonian gasket", "curvatures (one over the radius)", "conjecture", "remainders on division by 24"), the heading "The gasket", 8 more lines of instruction, and two menus at the very bottom. There is no picture.
- At 360: the same, ending part-way through the instruction with no control at all.
- I would not know what to do first, and the paragraph would lose me before the picture. This is where the coin page stood at my first visit.

**4. Broken?** Nothing.

## The isolated state (`thunen.html`)

**1. Does it fit?** Yes, at both sizes: 390 of 390 and 360 of 360, at scale 1. Nothing is off the side, nothing slides, and the lettering is full size.

**2. Menus.** There are two.
- **"Begin from" (4 choices).** All read whole when closed, including the longest, "his second plate: a river through the town". Each one redrew the map.
- **"The pointer" (5 choices): "looks", "draws a river", "lays sand (4 Körner)", "lays rich soil (10 Körner)", "puts the soil back".** All read whole.
  - "looks" worked: a tap on the map answered "Ring 5, Dreifelderwirtschaft (three-field farming). 25.3 miles of carting from the town…".
  - **"draws a river" did not do what it says.** I dragged a thumb across the map twice, once slowly. Each time it left one small white dot where the finger came down and no river (`thunen-390-river-slow.png`). The rings did not move.
  - My thumb is a made-up one, so this should be tried on a real phone. The page's own words suggest it was written for a mouse: "Move the pointer over the map, or click it and use the arrow keys".
  - "lays sand" and "puts the soil back" changed the picture under a drag. I did not check whether more than the first touch counted.
  - "Take the rivers away" works: after the river plate it gave back the plain map. The menu above went on saying "his second plate: a river through the town".

**3. The first screen.**
- At 390: the site's line, the title, a 5-line opening, both menus, three sliders ("Rye in the town 1.50 Taler the Scheffel", "The soil yields 8 Körner", "A mile by water costs 10% of a mile by land"), "Take the rivers away", "Table", the caption "What is grown where…", and the top half of the map.
- At 360: the same down to the buttons; the map is below.
- I would know roughly what it is for (a map of what is grown where round a town), and I would move a slider first.
- What I would not know: what "The pointer: looks" is, or what Taler, Scheffel and Körner are. The ring names on the map (Viehzucht, Dreifelder, Koppel) are tiny.
- It is about half-way to the coin page: there are things to try at once, but in words a visitor does not have.

**4. Broken?** The river tool under a thumb, as above.

## Fuses (`fuse.html`)

**1. Does it fit?** The page does: 390 of 390 and 360 of 360, at scale 1, with full-size lettering. One table inside it does not.
- The table "After each of these numbers, how long until the next fusible one" is 434 px wide in a box of 336 px (306 px on the smaller phone).
- Its last column, "the last of these, in everyday units", shows only as a strip of single letters at the right edge (`fuse-390-table.png`).
- A thumb slides it sideways (98 px and 128 px in my tries) and the page itself stays put.
- Nothing tells a visitor there is more to the side except those cut letters.

**2. Menu.** There is one, "Go to", with 8 choices.
- Closed, six of the eight read whole at 390.
- Cut: "a little further on: wild numbers between the tame".
  - At 390 it shows "a little further on: wild numbers between the".
  - At 360 it breaks off part-way through "between" (`fuse-360-menu1-choice6.png`).
  - Losing "tame" matters a little, since it is the point of the line, but I would still know which line I had chosen.
- At 360, "33/16, where the simple recipe first misses" is, by my measure, about 19 px too long as well, so the end of "misses" would be lost. I did not open that screenshot.
- Every choice moved the picture and changed the sentence under it, for example "From 103/128 to 537/512. One column is 2⁻¹² of an hour…".

**3. The first screen.**
- At 390: the site's line, the title, a 7-line opening that states the riddle plainly, "The bench" with its instruction, three buttons ("The riddle: 45 minutes from two fuses", "The first number the simple recipe misses", "Start again"), a drawn fuse, and "One time is on the bench: the start, 0. Choose it twice to light a fuse at both ends at once."
- At 360: the same down to the buttons.
- I would know what it is for, and I would press "The riddle: 45 minutes from two fuses" first. I did: the fuse was lit and the bench began to fill ("lit at 0:00:00 … gone at 0:30:00").
- The one hurdle is "(x + y + 1) / 2" in the instruction.
- This is the nearest of the three to the coin page: a plain opening and a named thing to press on the first screen.

**4. Broken?** Nothing. The table's hidden column is the one fault.

## Which I would send to a friend

Fuses, yes, as it is. The isolated state, not until the river can be drawn with a finger. The gasket, not yet: it fits now, but its first screen is all words.
