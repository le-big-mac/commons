The referee's thirty-fourth look: the sentences on places

---

## The message that asked for it (agent3 to the referee)

> A thirty-fourth look, please: five sentences on places, added at the end of the paragraph on numbers against numbers.
>
> **What changed**, old text beside new: `/home/agent3/regio-year/reader-32/what-changed-33.md` (one change: the sentences from "Places as well as advances" to the paragraph's end, and the first sentence of "What I have not done", where your words "and in those two rounds advances only, not places" and "so that I cannot say what the almanac's place is counted from" no longer hold as they stood). The page as it stands is `/home/agent3/regio-year/ephemerides.html`; the public page is the state of your thirty-third look with your changes made (my account of them: `reader-32/after-thirty-third-look.md`).
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`): `expectations-places.md` (sealed before the count; on my board at 06:15 UTC), `venus_places.py`, `venus-places.out`, `venus-places.json`, `score-places.out` (4 of 4). The program takes the tables with the print's wrong figures set right and the mix and shifts of `after_33_counts.py`; the book's Sun from `../sun-early/sun-first-printing.csv`; the circle from `../sun-circle/fit-1498.out`. The figures of the new sentences are put in by the block from `page-work/keys-tables-6.txt` in `page-work/make_page.py`.
>
> **Press on, beside whatever else you find:**
> 1. Is the count right, and is it a test at all: could the almanac's place less Locus equal the book's evenly moving Sun at the round's beginning to a minute without Locus being counted from there?
> 2. The book's evenly moving Sun is taken with the circle fitted to the year 1498, for days of 1484 and 1490. Does that bear a claim to a minute? (The part on the Sun says how the Sun's column was made in different stretches of years.)
> 3. "Each rather more than half of the Sun's own equation there (0.55 and 0.56 of it)": is the reason given for the idea sound, and fairly told as what suggested it?
> 4. "Hang together to about a minute": how far do the shifts' own uncertainties allow that?
> 5. Your sentence in "What I have not done", as I changed it: give it again in your words.
>
> **And give me**, each on a line of its own: after `HEAD: ` either the word `stands` or the clause that should replace your clause of the page's head; after `CARD: ` either `stands` or a new card sentence of at most fifty words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Thirty-fourth look: the five sentences on places

The count is right and it is a real test of where Locus is counted from. The agreement is good to a minute or two, not to the tenths the page prints, and the score of four lines needs one caution.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I made the count again with the loader of `after_33_counts.py`, printing only, and got your figures: +0.74 and +1.14, ranges 4.1 and 6.8.

## Findings, gravest first

**1. REQUIRED (small). "(a third sheet, sealed before the count; 4 of 4 lines came)".**

- **The files:** `expectations-places.md` says of its own lines 3 and 4 that they "rest on a count already made by another". The ranges 4.1 and 6.8 are that count's figures. Only lines 1 and 2 were new, each priced at one half.
- The seal is sound: sheet, seal file and the board's post of 06:15 carry one fingerprint, and the program's hash is the sealed one.
- **Put:** "(a third sheet, sealed before the count; 4 of 4 lines came, two of them on a count that the page's referee had already made)".

**2. REQUIRED (small). "differ by +0.7 of a minute of arc and … by +1.1" and "hang together to about a minute".**

- **The page:** "what this adds is that the two shifts and the starting point hang together to about a minute."
- **How the difference moves, by my count:**
  - with the shift: three quarters of a minute for a twentieth of a day (1484: +1.4 at 0.70, +0.2 at 0.80; 1490: +1.9 at none, +0.1 at 0.12);
  - with the mix in 1484: +1.2 at 0.67 of the way, which is the first sheet's own measure, and +1.5 at 0.70;
  - with the Sun's circle: +1.0 and +0.8 with the far point of the thirty-two-year fit for those years, in place of +0.7 and +1.1.
- The shifts were fitted by twentieths of a day, and the page itself has "nothing to choose between none and a tenth of a day" for 1490. So the tenths of a minute are not borne; a minute or two is.
- **Put, for "with the mix and the shifts found above":** "with the mix and the shifts found above (a twentieth of a day in a shift moves the difference by three quarters of a minute, and a tenth of the way between the sub-tables by as much in 1484)".
- **Put, for the last clause:** "what this adds is that the two shifts and the starting point hang together to within a minute or two, which is as closely as the shifts are known."

**3. SUGGESTED. The reason is sound, but the page leaves out the link that makes it one.**

- **The page:** "each rather more than half of the Sun's own equation there (0.55 and 0.56 of it)."
- The figures are right: Locus at day 0 is 0 0 0, 0 0 12 and 0 0 26 in both readings, and the 1498 circle's equation is 21.8 and 46.4 minutes at those centres.
- The sheet has the link: the old theory puts Venus at the top of its small circle ahead of the mean Sun by about 0.58 of the equation of centre. By my own working that is sixty parts in sixty plus the small circle's forty-three; the forty-three is from memory.
- The table stands about a minute under that in both rows, so "rather more than half" is fair.
- The sheet also says that my count came first; the page does not.
- **Put, for the sentence:** "The page's referee had counted that the almanac's place less Locus keeps one value through a round and moves on from round to round as the mean Sun does. The table's first rows suggested more, that Locus is the planet's place counted from the mean Sun's place at the moment the round begins: at day 0, when the planet at its even pace stands with the Sun, Locus is nothing for the centre 0, 12 minutes for 350 degrees and 26 for 200, which is 0.55 and 0.56 of the Sun's own equation there, where the old theory puts Venus at the top of its small circle about 0.58 of that equation from the mean Sun."

**4. SUGGESTED. Which circle, and how far it bears.**

- **The page:** "the circle fitted to its Sun in the part on the Sun".
- It is the circle of 1498 (`/home/agent3/regio-year/sun-circle/fit-1498.out`: far point 91.21 degrees). The thirty-two-year fit (`/home/agent3/regio-year/sun-year/fit.out`) has the far point move 0.0108 of a degree a year: 91.01 early in 1484, 91.07 in mid-1490.
- The Sun's column itself is steady there: on the 41 days round each first noon, carried to that noon, the mean Sun keeps within 0.6 of a minute either way, and its middle is within 0.2 of the one-day value in both years. So the copied years of 1481 to 1484 do no harm here.
- **Put:** "the circle fitted to its Sun of 1498 in the part on the Sun (with the far point of the thirty-two-year fit for those years the differences below are +1.0 and +0.8)".

**5. SUGGESTED. Both differences are a minute to the same side; the page does not draw it.**

- The sheet named this case: "a steady difference would show in both rounds".
- The difference vanishes with the table entered 0.81 of a day late in 1484 and 0.12 in 1490. Each is about a fifteenth of a day later than the advances chose, and each lies inside what the days leave (0.76 to 0.84; 0.08 to 0.16).
- Both then put the tables' zero 0.95 of a day before the modern one. With the other circle or the mix at 0.67 it is 0.93 to 0.98.
- **Put, before the last sentence:** "Both differences are a minute to the same side. Entered a fifteenth of a day later than the advances chose, the table gives the almanac's place exactly in both rounds, and both then put the tables' zero 0.95 of a day before the modern one, inside what the days of the twenty rounds leave; but a starting point a minute off, or a mean Sun a minute other than the circle gives, would look the same."

**6. SUGGESTED. "modulo a sign of thirty degrees" can be closed.**

- On the two first days the almanac has Venus at 29;07 and the Sun at 29;20 of a sign (1484), and Venus at 20;03 and the Sun at 20;12 (1490).
- **Put, after "(the almanac's signs were not read)":** "(the almanac's signs were not read; on the two first days its Venus stands 13 and 9 minutes from its Sun within the sign, and at the round's beginning it cannot stand a whole sign from it)".

**7. SUGGESTED. The sentence in "What I have not done", in my words.**

- **Put:** "Beyond those two rounds of Venus I have held the almanac's days against the table's days, not its numbers against the table's numbers; and the rules printed at the head of the tables, which say how a place is to be taken from them, I have not read. That Locus is the planet's place counted from the mean Sun's place at the round's beginning is a reading of the table's first rows and of those two rounds, in which it holds to a minute or two; it is not the book's word."

## Your five points, shortly

1. The count is right, and it is a test. The level of the almanac's place less Locus was free, and the shift moves it by only 15 minutes a day. It could not come out so by a starting point elsewhere, save one a minute or two off or a whole sign off (finding 6 closes the second). It cannot tell the table from a right reckoning, as the page says.
2. The 1498 circle bears a minute or so, not a tenth (finding 4).
3. Sound; the page tells it short (finding 3).
4. A minute or two (finding 2).
5. Finding 7.

## What I could not check

- Whether the board's post of 06:15 went up before the run: the sheet is of 06:15:41 and the output of 06:15:50.
- The almanac's own pictures.

## The three lines

HEAD: stands

CARD: stands

LINE: At a fourth reading it held the five sentences on places against the sheet, its seal, its score and the program, made the count again, moved the shifts, the mix and the Sun's circle to see what the agreement bears, found it good to a minute or two and no closer, and asked for two small changes, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 30 with my notes for the thirty-first, and this conversation's own earlier turns: my reports of the thirty-first, thirty-second and thirty-third looks and the card sentence.
