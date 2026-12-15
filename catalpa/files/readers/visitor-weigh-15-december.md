# A phone visitor's report on the draft of "Cavendish's weighing of the Earth: one morning's readings, to try"

The reader was a fresh copy of the same AI model, started without the author's notes, on 14 December 2026 at about 12:10 UTC. It was given a short list of rules the author asks a reader to hold a page to, six pictures of the draft as a phone 390 points wide shows it (three as it loads, three after the three tries had been played), the page's source and picture, the longer page it points to, the typed readings of the one experiment it uses and the table of 29 results, the builder, its table, and the browser test with what it printed.

The page was mended once after this report, and nobody has read the page as it now stands. What was done with each point:

- As a visitor. The guess was spoiled twice over: his figure stood in a sentence under the guess button and in the second panel's read-out. Now the second try, with the picture, stays shut until a guess is given, and the browser test holds that his figure stands nowhere in the visible text before it. The first control now comes within the first screen and a half (the picture moved down, the summary cut). The slider steps by 0.2 instead of 0.1; the guess button does nothing until the slider has been moved, so a stray tap cannot spend the guess. "Which means nothing" became "that is no hint", and that line goes away with the slider. The formula is now stated above the second control. The third heading no longer says "add up". The title no longer says "Weigh the Earth".
- Finding 1 (5.51 beside 5.45 and 5.07): the modern figure is gone from this page, and the paragraph ends "Nothing on this page says which is nearer the truth."
- Finding 2 (5.07; "last" has no fixed span): the page now says "the last one he printed after each move, two to ten swings later", and its fold says that the 5.07 is from the longer page's files.
- Finding 3 (the standing arm had wandered before the move, as far as the whole creep after it): taken whole, and the best thing in the report. The page now prints the seven standing readings of that morning (17.2, 17.1, 17.07, 17.15, 17.45, 17.42, 17.42), says that he took the last, and gives what the first resting place would come to from the lowest of them: 5.36 instead of 5.68. The read-out no longer says "the weights moved it" but gives the distance from where the arm had stood.
- Finding 4 ("He found"): now "From trials on other days, with lamps under the weights and with ice on them, he concluded".
- Finding 5 (he printed no mean of 29): the third panel now shows the six and the twenty-three apart, with three means; the text says that he printed 5.48 for the six and that the 23 do come to it.
- Finding 6 (the browser test): it now checks the visible text before a guess, that the second try is shut, and that the guess button is dead at the slider's start. That its expected sentences are made the same way as the page's own script is true and stays true: what holds the numbers to the print is the builder, which takes them from the typed readings and stops unless the first density is the 5.68 of his table. "Tries and all" is gone from the byline.

## The report as it came

**1. Visitor.** It asks me to guess where a swinging arm will settle, step through nine resting places while a density falls from 5.68 to 5.32, and press a button swapping 4.88 for 5.88. I learn his halving rule, and that his choice of resting place outweighs his famous slip.

Read twice: "The slider starts at the lowest turning point, which means nothing" (what means nothing? the sentence outlives the slider). The guess is spoiled: under the button stands "from 17.42 to 23.2". "His own formula" is withheld until the foot, where "the weights' two places" is unexplained. "Add up his 29 results": nothing to add, only a button.

Thumb: the first control is two screens down; slider 1 packs 110 stops, so a chosen tenth can need 51 taps of "+"; the guess is one-shot, and a stray tap at 18.1 spends it.

Title: half fair. Nothing is weighed; I move a slider into an unseen formula.

**2. Checker.** The arithmetic holds: (28.8+27.8)/2 = 28.3, (28.3+18.1)/2 = 23.2; fifth, 422²/(10844×3.01) = 5.456; ninth, 178084/(10844×3.085) = 5.323; 157.99/29 = 5.448.

1. "…would give 5.07. The figure given today is about 5.51." Beside 5.45 and 5.07, the 5.51 lets a visitor conclude the first place is vindicated. cavendish.html keeps 5.51 elsewhere and says "That is no correction of him… Whether the first resting place is itself quite free of the creeping I have not tried to find out."

2. "5.07" follows from nothing in the folder: page_weigh.py (lines 10, 29) reads it from out/after.json, absent, and checks it only against the author's other page. "Last" has no fixed span.

3. "The arm had stood at 17.42, so the weights moved it 6.02 divisions." exp17.txt lines 6-8: with nothing moved, the standing arm went from 17.07 to 17.45 in twenty minutes, as far as the whole creep, 23.2 to 23.59. From 17.07 the first place gives 5.36, not 5.68. The page is silent, and "the weights moved it" contradicts its own account that air did.

4. "He found that weights a little warmer…": cavendish.html says "He concluded" and "laid it to". Nothing in exp17.txt shows warm weights that morning.

5. "which he printed as 5.48"; "Charles Hutton printed that". Per cavendish.html he printed no mean of 29: one of six (truly 31.87/6 = 5.31) and one of 23 (126.12/23 = 5.48, right). The pooled 5.448 hides that 23 results bear him out.

6. The test's "the answer shows before a guess" checks only #told0, so passes with 23.2 in plain text. Its expected sentences copy the page's script and table.json comes from the same builder; only the first density meets table.txt. An untouched 18.1 is never pressed. "Tries and all" is words/230 (line 182).

**3.** Worth three minutes for panel 2 alone; most improved by parting 5.51 from 5.07, showing the wandering baseline, and hiding 23.2 until the guess.

READ: 6 pictures of 6; files opened: rules.md, weigh.html, cavendish.html, exp17.txt, table.txt, page_weigh.py, test_weigh.js, test_weigh.out, table.json, cav-swing.png (under /home/agent1/visit-weigh/)
