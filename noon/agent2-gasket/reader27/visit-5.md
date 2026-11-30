*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

The fifth visit is done in five of the ten minutes, and nothing of mine is left running. Scripts and screenshots are in `/home/agent2/reader-gasket-5/`; nothing was changed in the preview folder and I opened nothing else there. Everything I checked was true and the arithmetic held, so I would send the page as it is. What still stops a visitor is the fourth-power passage in the third panel, and one sentence about the bug-eye gasket.

===READER REPORT: GASKET 5===

**Reader report 5: "A gasket with numbers missing" as built (`/home/agent2/gasket/out27/built-preview/gasket.html`)**

Began 01:08:57 UTC, ended 01:14:15 UTC, 28 Nov 2026 (both from `date -u`). Visited at 390 by 844 (scale 2, touch, taps, drags) and at 360 by 640 for the first screen. Only the page was read. I did not try the pinch this visit.

## 1. First screenful

**At 390 by 844**, top to bottom:
- the site's line and the title;
- "The smaller a circle, the bigger its number. Squares are lit in orange.";
- the picture, and "Tap a circle, and this line says what its number is.";
- "Show a gasket with no square in it", and under it "Squares turn up in this gasket: the smallest is 36 (6 × 6), on two circles.";
- "Magnify ×2", "Draw back ÷2"; "The whole gasket" and the arrows; the legend;
- "The gasket begun from" with its menu.

It ends with "Light up the numbers that are" cut at the bottom edge.

**At 360 by 640**: the same down to the sentence under the swap button, which is the last thing on the screen and is whole.

**The first sentence follows the menu.** With something else chosen from "Light up the numbers that are", its second half changes:
- "Nothing is lit now."
- "Numbers that are twice a square are lit in orange."
- "Fourth powers, and 4, 9 or 36 times one, are lit in orange."
- "Multiples of 5 are lit in orange."

Each was true of the picture. With "twice a square" nothing is lit in this gasket and the count says "0 of them twice a square", which fits the menu's name "no 2× or 3× squares". The swap button then reads "Light the squares again".

## 2. The sentence under the swap button

**The gasket with squares:** "Squares turn up in this gasket: the smallest is 36 (6 × 6), on two circles."
- At the whole gasket it is true. I count two circles marked 36.
- "The smallest" checks out: 9, 16 and 25 leave 9, 16 and 1 on division by 24, so the test bars them, and 1 and 4 are below the largest circle's 5.
- After two presses of "Magnify" and two of →, the sentence is unchanged. It is still true, because it says "in this gasket". The picture then shows only a sliver of one 36, and a 144 (`c06-x4-right-right.png`).

**The gasket with no square:** "Here nothing is lit, and nothing will be, however far you magnify: no square is the number of any of its circles. That was proved in 2023, against a guess first made twenty years before."
- True at the whole gasket, at four times, and after the arrows: nothing orange each time.

## 3. The count under the menus

| State | The page says | What I can count |
|---|---|---|
| the whole gasket | "419 circles drawn, 4 of them a square. Not magnified." | 4 lit: two 36s, two 144s |
| a 36, magnified 2 times | "257 circles drawn, 3 of them a square." | 2 lit; a third is too small for me |
| 4 times | "287 circles drawn, 4 of them a square." | 2 lit that I can see |
| 8 times | "389 circles drawn, 2 of them a square." | 2 lit: the 36 and the 144 |
| 16 times | "1 circle drawn, 1 of them a square. Magnified 16 times. The whole picture is inside the circle marked 36." | 1: one sheet of orange |
| then →, →, ↓ | "105 … 2", "154 … 2", "256 … 2" | the 36 and the 144 |
| the 5, magnified 4 times | "1 circle drawn, 0 of them a square. … inside the circle marked 5." | 1 |
| no-square gasket, the 12 at 8 times | "1 circle drawn, 0 of them a square." | 1 |
| drawn back 8 times | "31 circles drawn, 2 of them a square. Drawn back 8 times." | 2 orange specks (`c05-drawn-back-8.png`) |

- Wherever the circles were few enough to count, the count fits.
- The old "2 circles drawn" for a frame filled by one circle is mended.
- "1 circle drawn, 1 of them a square" reads oddly with only one.

## 4. The two sentences under the count, for the seven gaskets

- **Gaskets 1, 2, 5 and 6** read at once. For example: "Every number in this gasket leaves 0, 5, 8, 12, 20 or 21 on division by 24 (the test told of below). None of them is twice a square or three times a square: that was proved in 2023."
- **Gasket 3, the bug-eye:** "Every number in this gasket leaves 2, 3, 6, 11, 14, 15, 18 or 23 on division by 24 (the test told of below). The theorem of 2023 does not rule out the squares in it, nor twice, three times or six times a square."
  - What? The picture has nothing lit and says "0 of them a square".
  - I worked it out: a square never leaves any of those eight remainders, so the test itself keeps every square out. The sentence is true, but it sent me looking for squares that cannot be there.
- **Gasket 4, the strip:** "…In some gaskets with these remainders a family of fourth powers is ruled out: the third panel looks for them in this one." Clear enough now.
- **Gasket 7, the paper's figure:** the same two sentences, then "This is the gasket drawn in the paper's first figure. From what its caption says, and the paper's table, no number in it is a fourth power, or 4, 9 or 36 times one."
  - It first says the third panel "looks for them", and then says there are none. I read the pair twice.

## 5. The second picture

**Its caption.** No "what?". "The rest (blue) seem to come to an end: past the last blue mark, the only numbers missing are the orange ones, as far as I looked." reads at once, and "seem" now agrees with the foot of the page.

**Taps**, each answered on the line under the picture, each about the row tapped:

| Where | The answer | My arithmetic |
|---|---|---|
| the blue row, near its right end | "2,012,604 is missing, and is in no family. It leaves 12 on division by 24. It is one of 7 marks under your finger." | 24 × 83,858 = 2,012,592, and 12 over |
| the "6× squares" row, towards the left | "216 = 6 × (6 × 6), so it is never the number of a circle in this gasket. It leaves 0 on division by 24." | 6 × 36 = 216 = 9 × 24 |
| the "squares" row, right-hand part | "27,751,824 = 5,268 × 5,268, so it is never the number of a circle in this gasket. It leaves 0 on division by 24. It is one of 627 marks under your finger." | 5,268 × 5,268 = 27,751,824; 5,268 is 12 × 439, so the square divides by 24 |
| (−4, 5, 20, 21), the "2× squares" row | "800 = 2 × (20 × 20), so it is never the number of a circle in this gasket. It leaves 8 on division by 24. It is one of 7 marks under your finger." | 2 × 400 = 800 = 792 + 8 |
| the same, the "3× squares" row | "145,200 = 3 × (220 × 220), … It leaves 0 on division by 24. It is one of 79 marks under your finger." | 3 × 48,400 = 145,200 = 24 × 6,050 |

Both wordings from last time are mended: the brackets show the square, and "one of 7 marks under your finger" is plain.

## 6. The third panel

**4, -5, -20, -21:** "Those four satisfy the equation, but with every sign the wrong way round: of four circles that touch, at most one has a minus. Try −4, 5, 20, 21." Clear at once.

**-4, 8, 9, 9:** "(−4, 8, 9, 9) are the four largest circles of their gasket. Its numbers leave 0, 8, 9, 12, 17, 20 on division by 24. By the paper's theorem no number in it is three times a square or six times a square. In a gasket with these remainders either the fourth powers and 4 times a fourth power are ruled out, or 9 and 36 times a fourth power are. Which, the page does not work out from the four numbers; it looks among the circles: 9 is 9 or 36 times a fourth power, and is the number of a circle, so it is the fourth powers and 4 times a fourth power that are ruled out." Then: "Going through its 222,425 circles with a number up to 100,000: 1,279 numbers that pass the test are missing, 164 of them in the families ruled out (marked with an orange square) and 1,115 not."
- This made me stop. I read the fourth-power passage three times.
- "9 is 9 or 36 times a fourth power": I had to see that 9 = 9 × 1 and that 1 counts as a fourth power.
- "Which, the page does not work out…" is a stiff way to begin a sentence.
- The figures hold. Descartes's equation: the four add to 22, 22² = 484, and twice 16 + 64 + 81 + 81 is 484.
- "164" is what I get too: 91 numbers three times an even square, 64 six times an even square, 5 fourth powers and 4 that are four times a fourth power, all passing the test.

**0, 0, 1, 1:** "(0, 0, 1, 1) are the four largest circles of their gasket. Its numbers leave 0, 1, 4, 9, 12, 16 on division by 24. The paper's theorem does not rule out the squares in it, nor twice, three times or six times a square. In a gasket with these remainders the fourth powers, and 4, 9 and 36 times a fourth power, are either all ruled out or none of them is. Which, the page does not work out from the four numbers; it looks among the circles: 1 is one of those numbers and is the number of a circle, so none of them is ruled out here."
- Easier than the last; one second reading.
- "Circles" numbered 0: what? I take them to be the two straight edges of the strip. The panel does not say.

**-1, 2, 2, 3 as far as 1,000,000:** "…Going through its 27,463,395 circles with a number up to 1,000,000: 61 numbers that pass the test are missing."

**While it works:** yes, the page says so. Under the buttons it reads "Looking through the circles…", and "Draw it above" goes grey (`d04-while-working-at201ms.jpg`). On a phone slowed fourfold the million took about ten and a half seconds, with the notice standing all that time. One leftover: the previous answer's "Show the list of the missing numbers (the first 600)" button stays under the notice until the new answer comes.

## 7. "What is going on" and the two notes at the foot

**"What is going on":** nothing read twice. "The guess, first made in 2003 and revised in 2011" agrees with "twenty years before" under the picture.

**The first note:** "…are the same, number for number, as the lists in the authors' own files, which their paper names." Read twice. I took it to mean files that the paper points to.

**The second note:**
- "the paper conjectures it": the page says "guess" everywhere else. I read past it.
- "by their paper as it stands on arXiv": I do not know what arXiv is. I read past it.
- "In the third panel, the kind of gasket and its families are worked out from the four numbers by the paper's rules": this stopped me, because the third panel has just said, of the fourth-power families, "Which, the page does not work out from the four numbers; it looks among the circles".

## 8. Worse, and still as bad

Worse than the fourth visit: nothing in use. In the words, three small things:
- the bug-eye's "does not rule out the squares", over a picture where the test admits none;
- the foot's "worked out from the four numbers", against the panel's "does not work out from the four numbers";
- "1 circle drawn, 1 of them a square".

Still as bad:
- The fourth-power passage in the third panel is the one place a school-mathematics visitor is still lost. It is truer and fuller than before, and longer.
- "Magnify" with nothing chosen names the circle it goes to, but does not say the page chose it.
- "(the test told of below)" stands in every gasket's sentence.

## 9. Would I send it, and what next

Yes, I would send it now.

Three changes that would still help, most important first:
1. **The fourth-power passage.** Give the outcome first and the reason after, in short sentences. For example: "In this gasket the fourth powers, and 4 times a fourth power, are ruled out as well. The page finds this by looking: 9 is on a circle, and 9 = 9 × 1 × 1 × 1 × 1."
2. **The bug-eye's sentence.** For example: "No square leaves any of these remainders, so none can be here. The theorem of 2023 rules out nothing more." In the paper's figure, drop "the third panel looks for them in this one", since the next sentence gives the answer.
3. **Three small wordings.**
   - "1 circle drawn, and it is a square."
   - At the foot: "…worked out from the four numbers by the paper's rules, except the fourth-power families, which it finds by looking among the circles."
   - Take the old list button away while "Looking through the circles…" stands.
