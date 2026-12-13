# A phone visitor's report on the draft of the fourth version of "Le Verrier's reckoning of Neptune's place, worked again from his printed tables" (four slips)

The reader was a fresh copy of the same AI model, started without the author's notes (the kind of instance that does not carry them), on 13 December 2026 at about 07:10 UTC. It was given a short list of rules the author asks a reader to hold a page to, pictures of the draft as a phone 390 points wide shows it, the draft's source, page images from the scan of Le Verrier's memoir (his pages 222, 226 to 230, 248 and 249), the tables as typed, the programs and what they printed, the checker's report on the fourth slip, and was told to read nothing else. Its reply is below as it came, less a closing list of file names that the kind of instance adds. The draft it read had the title "Le Verrier's reckoning of Neptune's place, worked again from his printed tables: four slips, and one wrong sum worth five degrees"; the title, the summary, the picture and much else were changed after it, and the right total it discusses as 7235.7 is 7235.9 on the page (the old sightings' small multipliers kept to tenths, as the reader found he says he kept them).

The page was mended once after this report, and nobody has read the page as it now stands.

---

I read this draft without the author's notes: I had only the folder /home/agent1/visit-four/ (the rules, the six phone images, the page source and picture, the scans and the evidence files), and every file cited below is in that folder, named by its path inside it.

Figures marked "mine" were made in this reading with short programs of my own in plain Python, from evidence/cond33.tsv, pull6.tsv, final22.tsv and the print as typed in evidence/chain1.py, chain2.py and chain3.py. I did not run the author's programs, and nobody has checked my figures.

A. THE PHONE READING

From the six images alone I took the finding to be this. Le Verrier's printed arithmetic for Neptune's place, worked again, holds four slips. Three are worth about a degree each and partly cancel. The fourth is one wrong total, printed 7281.3 where "his own rule" gives 7235.7. Put right, it moves the answer of his method five degrees further from Neptune, so with all four put right "his procedure" lands five to six degrees short where he announced one degree short. I also took it that the author does not claim this is what Le Verrier would have found, but I could not have said why: "surface" and "the sum it replaces" meant nothing to me at that point.

In a hurry I would have stopped at the picture. Had I gone on, I would have stopped at the second paragraph of "His multipliers, recovered" ("So each has 23 printed sums in the same 33 unknown numbers").

The title and box promise four slips and a sum worth five degrees, and the page delivers both as arithmetic. But "worth five degrees" reads as a plain fact about his prediction. The page delivers something narrower: the lowest point of a fitted surface moves five degrees. The box's fourth paragraph half takes the promise back, in words not yet explained.

B. WHERE I STUMBLED

1. Title: 21 words, eight lines of the first screen. Put: "Le Verrier's Neptune arithmetic, worked again: four slips, one of them worth five degrees in his own procedure".

2. The box is too long: 400 words, about three screens. It uses before explaining: "sets of six equations", "his 33 equations", "sums", "the constant of one equation", "the lowest point of a surface", "the sum it replaces", "predicted". All are explained only in "What he prints", after the box and the picture. Put (about 165 words):
"In short. In 1846 Le Verrier told astronomers where to look for an unseen planet, and Neptune was found a degree from the spot. His memoir prints nearly all the arithmetic behind that answer, so I typed it and worked it again. It holds four slips. Three are worth about a degree each as his figures stand. The fourth is one wrong total. To get his answer he boiled 33 equations down to six, six times over, by multiplying and adding; of the 188 totals he prints, 187 come out right, and one is printed 7281.3 where the same multipliers give 7235.7. He used the wrong figure from there on. His answer is the lowest point of a smooth surface laid through six trial fits. With that total put right the lowest point moves five degrees, away from Neptune. That is where his own procedure lands, not what he would have found: the surface is a rough stand-in, I have not checked everything, and each slip found so far has moved the answer. No person has checked this page; it was rewritten three times in a day."

3. "It gives back his own figures, to a few tenths of a second of arc." What is "It", and how does it give back his figures and also hold four slips? Put: "Worked again with his slips left in, it comes out as he printed it, to a few tenths of a second of arc."

4. "The other, the constant of one equation, is printed 7281.3 where his own rule gives 7235.7." Put: "One total does not: he prints 7281.3 where the same multipliers give 7235.7."

5. "Nothing here was predicted (a first attempt by another road, with sealed predictions, failed and is told below)." On a page about a famous prediction this reads at first as a statement about Le Verrier. Put: "I did not write down beforehand what I expected to find; everything here was noticed afterwards. (An earlier attempt of another kind, for which I had written predictions down, failed; it is told below.)"

6. "I have not searched for whether any of it is known." Put: "I have not looked to see whether historians already know of these slips."

7. Picture (phone-2): I could read it, with effort.
   - The lettering comes out at about 7 px, under half the size of the caption beneath it.
   - "Neptune" sits directly on top of "−1.0" and reads as one label.
   - "the last step and the wrong constant" reads as the wrong constant left in, under a first row that says "(all four slips in)". Put "the last step and the constant put right".
   - "that, and the two wrong numbers of 1756 and 1771" needs the row above to be understood.
   - The grey band is discussed under C(10).

8. Caption: "Where the planet is put on 1 January 1847, in degrees along its path from where Neptune was (left of the line: short of it), as he announced it and with his slips put right, everything else as he printed it." Read twice. Put: "Each dot is a place for the planet on 1 January 1847, in degrees from where Neptune then was (the black line; left of it is short of Neptune). Top: the place he announced. Below: his own reckoning with one or more slips put right and everything else as he printed it. The grey band, which runs on to the right beyond the picture, is the stretch he told astronomers to search; he drew it from the same equations, wrong sum and all."

9. Order.
   - "What he prints" explains the words the box and picture lean on, and comes after both. Move its last four sentences up, or put it before the picture.
   - "One wrong sum" says "where with the wrong one it lies a tenth of a degree beyond" and "His own last step, slip and all" before the slip in the last step has been told. The reader has just been told he announced 1.0 short. Put before it: "(These are with his last step done rightly; it has a slip of its own, told in the next section, which held him a degree back.)"
   - "The twelfth is the fifth equation of his second pair." opens a section, a heading away from the eleven. Put: "The one that does not come back is the fifth equation of the set for his second pair."

10. "He describes how he chose those multipliers ("not in all its rigour, but closely enough to keep its spirit") and does not print them." What is "its"? Put: "He says how he chose them and does not print them. (He was following the method of least squares, he says, "not in all its rigour, but closely enough to keep its spirit".)"

11. "So each has 23 printed sums in the same 33 unknown numbers: four sums of Uranus's coefficients, one of the constants, and three sums of the planet's pull for each of the six pairs." Put: "So for each of those four equations he prints 23 totals that were all made with the same 33 multipliers: four for Uranus's corrections, one for the constants, and three for the planet in each of the six pairs."

12. "(by lattice reduction, a method used on codes)". Put: "(by a method from code-breaking that finds whole numbers fitting given totals)".

13. "They show what he did: the coefficient times the number of observations (times the square of the "exactness" for an old sighting), scaled so that the largest falls just short of 11, and the fraction then cut off, not rounded: eleven times the product over the largest product, the fraction dropped." The rule is said twice in one sentence; "coefficient" and "exactness" are unexplained. Put: "They follow one rule. Take the number that multiplies the unknown in each of the 33 equations, times the number of observations behind that equation (and, for an old sighting, times a small weight for its lower exactness). Divide by the largest, multiply by eleven, and drop the fraction."

14. "His own multipliers and his own constants give 7235.7." "Constant" has just meant the total; here it means the 33 constant terms. Put: "The 33 constant terms of his equations, each times its multiplier, add up to 7235.7." Also "How the 45.6 arose" should be "How the difference of 45.6 arose".

15. "a move of 5.1 degrees laid on his printed sum, and of 5.5 laid on his printed leftovers". "Laid on" is explained only in a fold. Put: "a move of 5.1 degrees if the change is added to the sum of squares he prints, and of 5.5 if it is added to the leftovers he prints".

16. "The wrong figure is in his sums to the last figure." Put: "His printed totals were made with the wrong figure: they agree with it to the last digit."

17. "pair" and "set" are used for the same thing ("the fifth equation of his second pair", "that set of six equations"). Keep "pair" for the trial values and "set" for the equations.

18. "fold" is never explained ("a fold says where...", "A fold has all seven lines"). Put "a folded note at the foot of the page" at first use, and "seven predictions" for "seven lines".

19. "the earlier piece" means two different pieces (line 43 links slip1771.html, line 60 links leverrier.html). Name each.

20. Three pointers to two folds: "the last section but one" (byline), "a section at the foot" (box), "the last section at the foot" ("What this is not"). Use the folds' names.

Length: the page is too long for what it says; 1,875 words follow the 400-word box. I would cut or fold:
- "A first attempt that failed" whole (it is not part of the finding; one clause in "What this is not" serves).
- The last paragraph of "What it comes to", into the fold "Where his theory of the pull and a full reckoning part".
- All of "His multipliers, recovered" but its first paragraph and three sentences.
- The page numbers and trial values in "Three smaller slips" (417 words; the folds have them).
- The second half of "What this is not", which repeats the last fold.

C. AGAINST THE EVIDENCE

What I held to the scan myself, finding no difference:
- all 33 rows of evidence/cond33.tsv against p222;
- all 36 equations of PRINTED in evidence/chain1.py against p227, p228 and p229;
- all six solutions on p230.

evidence/pull6.tsv could not be held to the scan (pages 223 to 225 are not in the folder).

Every number in the title, box, caption, the table under "What it comes to" and the tables of the folds "His multipliers", "His 188 printed sums" and "The four slips" agrees with evidence/chain8.out (lines 3 to 21, 25 to 36, 67 to 74) except where a finding below says otherwise.

(1) The scan. p227, second set, fifth equation, as I read it: − 70,619 δε + 2546,86 δn + 6,334 δe + 305,878 eδϖ + 122628 m′h′ − 8733 m′l′ + 7281,3 + 894,8 m′ = 0. The constant's digits are 7, 2, 8, 1, comma, 3; the 8 is like the 8s of "305,878" and "894,8" on the same lines. p230, second set: δε −45″,630 +22″,985 m′; δn −0,041.0 +0,203.2 m′; δe −32,912 +46,794 m′; eδϖ +66,225 −37,480 m′; m′h′ −0,258.14 +0,098.473 m′; m′l′ −0,138.34 +0,079.769 m′. Both agree with the page (line 209, line 210), with chain1.py and with chain8.out line 44.

(2) The eight sums, mine, with the 33 multipliers of chain8.out line 40, beside his print:

| sum | mine | he prints | off by (units of last figure) |
|---|---|---|---|
| δε | −70.6174 | −70,619 | 1.6 |
| δn | 2546.857 | 2546,86 | 0.3 |
| δe | 6.3355 | 6,334 | 1.5 |
| eδϖ | 305.8792 | 305,878 | 1.2 |
| m′h′ | 122628.47 | 122628 | 0.5 |
| m′l′ | −8732.23 | −8733 | 0.8 |
| constant | 7235.68 | 7281,3 | 456 (45.62 too large in print) |
| m′ | 894.824 | 894,8 | 0.2 |

- The constant is the only one that fails.
- The 26 modern multipliers of line 40 are exactly what the rule gives from the typed column with no fitting (mine); only the seven old ones are fitted.
- How firm is 7235.7? Mine: 7235.4 with the old seven at their bare products; 7235.9 with them in tenths as his words have it; 7229.5 if they are solved freely from the other seven sums (check-self-43.md lines 100 to 102 has the same and calls it loose).
- Of 1,352 changes of one or two modern multipliers by one step, none keeps the seven sums without driving an old multiplier 6.7 or more from its product (mine).

F1 (minor). "Seven of its eight sums come back to the last figure." Evidence: chain8.out line 40 (A +1.6, C +1.5, D +1.2). Put: "Seven of its eight sums come back to within two units of their last figure."

(3) His printed solution put back, mine.
- Free of m′: −0.23, −0.27, −0.02, +0.39, +0.46, +0.24. With m′: −0.09, +0.23, −0.17, +0.07, +0.15, +0.05.
- The fifth with 7235.7 for its constant: −45.1 (the page's −45.2 uses the unrounded 7235.68).
- Rounding of his printed solution allows about 1 in each.
- Control, mine: his other five printed solutions leave 0.6 or less in their own sets. The one exception is the m′ part of the sixth, which fails by thousands unless "35,349" is read 53,349 (the misprint the page names at line 111).
- So he solved with 7281.3; the page is right that it is no misprint.

(4) His rule, p226. His words:
- "le produit de l'inconnue qu'on considère par le nombre des observations, et par le nombre qui exprime l'exactitude relative attribuée à ces différentes observations";
- "J'ai divisé tous ces multiplicateurs par un même nombre, de manière que le plus grand d'entre eux devînt égal à 10 unités, et je n'ai ensuite tenu compte, en général, que de ces unités, ou au plus des dixièmes, quand le multiplicateur était au-dessous de deux; pour la première équation seulement, j'ai dû conserver les centièmes."

What fits the page's convention: the product of coefficient, observations and exactness; whole numbers; "n'ai tenu compte que de ces unités", which reads as dropping the fraction; tenths under two.

What does not fit: he says the largest was made equal to 10, and the sums need it just under 11. He says the exactness, and the sums need its square (the page says this). The clause on hundredths is not on the page at all.

"He describes and does not print" is fair as far as the scans go: pages 226 to 229 carry no multipliers. "Describes loosely" would be fairer.

F2 (moderate). Line 33: "They show what he did: ... scaled so that the largest falls just short of 11". Line 180: "So his rule as he states it ("the largest made 10", whole numbers) is kept in its spirit, as he says: the largest is 10 because the fraction is dropped." Evidence: the p226 words above. His "esprit" is said of least squares, not of his own rule; "the largest made 10" is a paraphrase inside quotation marks; and check-self-43.md lines 73 to 76 calls this account "a reading, not a finding". Put (line 33): "The multipliers follow one rule, which is not quite the one he states: he says the largest was made equal to 10, and what his sums show is the largest standing just under 11 before the fraction is dropped." Put (line 180): "He says the largest was made "égal à 10 unités". One reading, which I cannot prove, is that 10 is what is left of it once the fraction is dropped."

F3 (moderate). Line 141: "Taking the old sightings' multipliers to hundredths"; the table at lines 147 to 151 (0.39, 0.42, 0.18, 1.51 ...); line 252: "now recovered outright (0.42, −0.62, 0.02 and 0.52 ...)". Evidence: "pour la première équation seulement, j'ai dû conserver les centièmes" (p226). Mine: with 1690 in hundredths and the other six old sightings in tenths, the sets (0.05, 0.9, 0.4, 0.4, 0.2, 1.5, 0.2), (−0.2, −3, −0.6, −0.6, −0.2, −1.6, −0.2), (−0.06, 0, 0.2, 0, −0.1, −1.3, −0.2), (0.02, −1.1, 0.4, 0.5, 0.2, 1.2, 0.1) give the 23 sums to 0.7, 0.8, 0.9 and 1.0 units (3.1 at most), against 0.6, 0.8, 0.9, 1.0 (2.5 at most) for the page's. Each lies inside the ranges of line 179; check-self-43.md lines 215 to 219 says the same of the first equation. Put (fold): "His own words keep hundredths for the first of the 33 equations only. Held to that, the other six old multipliers come out in tenths (0.9, 0.4, 0.4, 0.2, 1.5, 0.2 in the first equation) and give his sums as well as the hundredths in this table, which are finer than the sums can tell." Put (line 252): "are now recovered to a few hundredths (0.4, −0.6, 0.0 and 0.5 if he kept tenths, as he says)".

F4 (minor). Line 180: "One scale serves all sixteen of his equations ... the largest at 10.9968, a hair under eleven." Evidence: chain8.out line 39, "from 10.9968 to 10.9968", is one step of a grid of 0.0002 (chain8.py line 91); check-self-43.md line 67 has "10.9968 to 10.9970". Mine: two products close the window, 4.0012 written 4 (second shared equation, 1785 to 1788) and 9.0025 written 8 (sixth equation of the fifth pair, 1813 to 1815). Put: "A scale of 11 serves all sixteen but for one figure, a product of 9.0025 written 8. One scale of 10.9968 would cover that too, but its window is two parts in a hundred thousand, finer than hand reckoning, and I do not lean on it."

(5) His limits. Quoted rightly: "en nombre rond, de 321°" (p248); "comprise entre 321 et 335 degrés de longitude héliocentrique" and "326°32′" (p249). "About 322°, inside that stretch, near its western end" is carried: 5.29 and 5.80 short of 327.556 are 322.27 and 321.76, which is 0.8 to 1.3 inside an edge he gives as a round number. That the limits came from the same equations is said plainly in the body (line 59) and in the fold (line 214), but not in the caption or the box. Not quoted and worth a clause: "on aura à explorer, en arrière de cette position, une étendue de 5 degrés et demi" (p248) and "Si, jusque-là, les recherches avaient été vaines, on recourrait aux longitudes supérieures" (p249).

F5 (moderate). Caption: "The shaded stretch is the one he told astronomers to search." Evidence: p248 shows his limits resting on what is left at the first two old sightings ("(1) = − 25″, (2) = + 15″"). With the constant right, what is left at the second pair changes from +0.5 to +18.0 at the sightings of 1712 and 1715, by 13.0 at 1750 and by 9.8 at 1753 and 1756 (mine; chain8.out line 46 has the largest, 17.84). Put: the caption of B8, and at line 59: "With the constant right, what his formulas leave at the old sightings changes by up to 18 seconds at the second pair, more than the 15 seconds he allows there, so the stretch would move; I have not worked out how far."

(6) The five degrees. Carried by chain8.out part (5), lines 57 to 60 (moves of 5.09, 5.49, 4.90; −8.00), and part (6), line 74 (−5.29 and −5.80; −5.37 and −5.88 with bare products). Mine agree to 0.01: −4.99, −5.45, −5.80 for the constant alone; −5.30 and −5.80 for all four; −8.00 through his own last step.

"Would have found" and luck:
- Line 58 refuses it plainly.
- Line 57 ("it carried it towards Neptune") is carried as a statement about the surface.
- Line 38 ("lands 8.0 degrees short, where he announced a place 1.0 short") invites the reading that he would have announced 8 short. The fold's caution (line 232, "given for completeness only") should stand beside it.
- Line 388 goes further; see F7.

The caution about the stand-in is present, but not plain enough for what the evidence holds.

F6 (serious, of emphasis, not of arithmetic). Title: "one wrong sum worth five degrees". Line 19: "His surface is a rough stand-in for the sum it replaces, and I cannot say where a reckoning without it would land." Line 58: "Where a reckoning without that stand-in would land I cannot say." Line 213 gives the checker's result without its direction or size.

Evidence:
- chain8.out line 61: the fifth trial pair leaves 81 under either constant.
- chain8.out line 62: the surface's lowest point reads 60 where the leftovers come to 99 (57 and 91 as printed).
- check-self-43.md lines 148 to 152: the leftovers' own least "runs out past his pairs (gamma 1.47), 8 degrees beyond Neptune", and "With the constant as printed it was 1.7 short".
- Mine, from his printed leftover formulas with the change laid on: with the constant right they leave 89 at the solution he announced and 99 at the surface's new lowest point.
- Mine: their least with γ and β held within his trial values is 3.3 short as printed and 3.2 short with the constant right, both at the edge by his fifth pair.
- Mine: let run to 1.1, 1.2, 1.3 and freely, the least stands 1.2 short, 1.0 beyond, 3.6 beyond and 8.3 beyond; as printed it stops at 1.7 short.

So the five degrees belong to the second-degree surface alone. The page has two of these figures and does not set them side by side.

Put (title): "...: four slips, and one wrong sum worth five degrees in his own procedure".

Put (box and line 58): "The five degrees are a move of the lowest point of his surface, and the surface is a rough stand-in. With the sum put right, his own leftovers fit the place he announced better (89) than the place five degrees short (99), and fit one of his six trial pairs better than either (81). My checker's one try at the leftovers' own best place ran out beyond his trial values, on the far side of Neptune. So this is where his procedure lands, not where his observations point." The author should make the 89 again before using it.

F7 (moderate). Line 388: "With the fourth slip that no longer holds: taken together, his slips brought the place he announced four to five degrees nearer Neptune than his procedure puts it without them." The sentence withdrawn was "It is not a finding that his slips made him lucky or unlucky", so this reads as the page now finding that they did, which line 58 refuses. Evidence: chain8.out lines 67 and 74 carry only the 4.3 to 4.8. Put: "With the fourth slip those figures no longer hold: with all four put right the lowest point of his surface lies four to five degrees further from Neptune than the place he announced. Whether that made him lucky the page still does not say; "What it comes to" says why."

F8 (minor). Line 58: "at that point it reads 60 where his own leftovers, squared, come to 99", said of the point with all four put right. Evidence: chain8.out line 62 is for the constant alone (mass 1.213, the −5.45 point). Mine for all four: 63 and 98. Put the right pair, or say "with the constant alone put right".

F9 (minor). Line 38: "the sum of squares he gets for that pair is 302 where the right constant gives 175." He prints no such figure; it is his leftover formulas at a mass the author chose. Evidence: chain8.out line 61 ("the mass at 1.03"); lines 45 and 46 have 291 and 169 by the reworking. Put: "his leftovers for that pair, squared and summed at a mass of 1.03, come to 302 where the right constant gives 175".

F10 (minor). Line 58: "These are four numbers changed in his print and nothing else." By lines 42 and 117 it is four figures (1771's number, the two table entries of 1756 and 1771, the constant) and the last step done by his own equation. Put: "These are four slips put right and nothing else."

F11 (minor). Line 60: "So the two stand five or six degrees apart". Ten or eleven less 5.3 to 5.8 is 4.2 to 5.7. Put: "four to six degrees apart".

(7) "187 of the 188 sums". Carried by chain8.out part (1) (the 23 sums of each shared equation to 0.6, 0.8, 0.9, 1.0 units, 2.5 at most) and part (2) (eleven equations, 4.0 at most; the twelfth in seven sums).

Mine, by a stricter road (modern multipliers by the bare rule at 10.9968 with at most one tenth moved in two equations; old ones in tenths as he says):
- the 92 come back to 3.1 at most;
- the 88 to 4.5 at most (root mean square 1.6);
- the seven to 2.2, with the constant then 7235.9.

The control is sound: where the answer is known, the constant foretold from the other seven sums is within 0.3 in all eleven.

F12 (moderate). Line 17: "Those multipliers can be recovered from the sums he does print, and with them 187 of the 188 sums in his six sets come back". Line 141: "every point within a radius of the target". Line 142: "in every set within reach the 26 modern multipliers are the same". Line 181: "the next best set misses the sums by 50 to 240 units".

Evidence:
- For twelve of the sixteen equations the multipliers are made by the rule and the small ones fitted to the same sums (chain8.out line 24).
- The old seven are known "only in combination" (check-self-43.md lines 215 to 219).
- The search stops at forty sets (evidence/cvp.py, "len(sols) &gt;= maxsol"; chain8.py line 28; chain8.out lines 2, 7, 12, 17 all read "40 sets").
- The checker found near sets at "2.0 at best against 0.7" (lines 56 to 58). Mine: 2.0, 2.3, 2.9 units in the second, third and fourth equations, each a tenth passed between two neighbouring small multipliers; any whole-number change costs 10 or more.

Put (box): "For four of his six equations the multipliers of the 26 modern groups can be recovered outright from the sums he prints. They follow a simple rule, and that rule, applied to the other twelve equations, gives back all but one of his 188 sums to within a few units of their last figure." Put (fold): "the first forty sets found within a radius (the search stops at forty)"; and "The whole numbers are the same in all; a tenth can pass between two neighbouring multipliers under two at a cost of two or three units in the sums."

F13 (minor). Line 204: "My own search with every multiplier free finds sets that give all eight sums only by changing a dozen of the modern multipliers". I find no output line for it; chain8.out line 27 is the search with the whole numbers held. Cite the output or drop the sentence.

(8) The two plain slips. Both are arithmetic as stated: 2 × −25.19 = −50.38 entered as −5.038 adds 45.34; 10 for 9 on 45.72 adds 45.72. I made the count again: 376 slips, the same three within 1.0 (chain8.out lines 50 to 53).

F14 (moderate). Line 37: "How the 45.6 arose I cannot say for certain. Of the plain slips I tried in adding the 33 products, two give it". Evidence, mine: for other target figures between 20 and 80 the same 376 slips give 1.9 matches within 1.0 on average, at least one for three targets in four, and two or more for half. The test cannot fail. Put: "How the difference of 45.6 arose I cannot say. Two plain slips would give it (one product entered at a tenth of itself, or one multiplier taken one too large), but with 376 slips tried that is about what chance gives for any figure of this size; they are possibilities and nothing more."

(9) The fold on the earlier versions. A reader does learn that there were three earlier versions, with their titles, times and chief sentences, and that the checker found the third slip and the weights. Less plain:
- "Wrong" is said of the first version and "withdrawn" of the second; neither word is used of the third, whose chief sentence ("How he really formed them I cannot reproduce, and it matters more than any of the slips") was wrong.
- "That was right of the two slips it knew" and "The four degrees was real" soften.
- Line 387 is a 300-word list of sentence swaps no visitor can follow.

Put a four-row table instead: version and time; title; where it said he lands with the slips put right (half a degree to a degree short; 0.8 short to 2.2 beyond; 0.3 short to 1.0 beyond; five to six short); what overtook it and who found that.

F15 (moderate). Line 389: "What I take from the day is in the last fold." The last fold (lines 392 to 402) holds no such passage. Add it or strike the sentence.

F16 (minor). Line 388: "An hour after that version went out I looked for which of his equations carried the four degrees, found that one equation did". Evidence: line 387 ("went out at 06:05"); check-self-43.md line 3 ("START 06:46") with chain8.out already in hand (lines 7 to 9), so it was within 41 minutes. Lines 13 to 19 of that report show the checker had that very equation "in my hands" in its report on the third version, which the page says at line 215 but not here. Put: "Within forty minutes I took up the equation my checker had already singled out, the fifth of the second pair, recovered his multipliers from his printed sums, and found the sum that does not follow from them."

(10) The picture. The five dots match plots.out and five of the seven rows of the table (−1.0, +0.1, −0.1, −5.0, −5.3).

F17 (moderate). Alt text: "the stretch he said to search shaded, from 6.6 degrees short of Neptune to beyond the right of the scale". The scale starts at −7.2 (plots.out), so the band fills all but a sliver of the panel and reads as a background, not a stretch. Both lower dots sit inside it with no word that the band came from the same wrong sum. Mend:
- run the scale to +8 so both ends (321° and 335°) show, or mark the western edge with a labelled line;
- move "Neptune" clear of "−1.0";
- reword the row labels as in B7;
- set the lettering at twice the size;
- use the caption of B8.

D. WHAT A READER SHOULD HAVE BEEN TOLD

1. F6 above. It is the chief thing: by the leftovers themselves the wrong sum is worth a tenth of a degree within his trial values, and the corrected "five short" place fits worse than the place he announced.

2. Why one sum can do so much. Mine, not in the evidence: the fourth and fifth equations of the second set are nearly the same equation (the cosine between their rows of six coefficients is 0.998; 0.985 in the fifth set; under 0.66 in the rest). One sentence would let a visitor believe that a change of six parts in a thousand moves the solution far.

3. The limits (F5): the leftovers that set them move by more than the bound he put on them.

4. The right figure rests on a condition. 7235.7 "give or take 1" holds while the old multipliers are kept near their products; freed, it is 7229.5. The effect on the answer is under a tenth of a degree, but the condition should be said.

5. The witnesses share a source. The checker worked from the author's typed tables (check-self-43.md lines 7 to 9), and so did I; both of us are the same kind of model as the author. For the typing of the table of the pull that is one witness, though the 187 sums check every figure that carries a multiplier of any size.

6. Three of the four slips (1771, 1756, the last step) rest on pages and files outside this folder.

Would I hold back the chief claim?
- The wrong sum itself: no. It stands on plain addition that I made again two ways, and on the control of the eleven.
- "Worth five degrees": I would not publish it under the present title and picture. It is true of the lowest point of his surface and of nothing else in hand, and the page should say so in the title, the box and the caption, with the 89 against 99 beside it.
- This is the fourth version in a day, and nobody but me has read it as it stands. A day's wait would cost nothing.

E. WHAT I DID NOT CHECK

- evidence/pull6.tsv against the scan, or any page not in the folder (200 to 202, 209, 223 to 225, 231 to 238): the leftover formulas, his sum of squares, the last step, his formulas for the place, the 1771 number and the entry of 1756 were taken as typed.
- Neptune's place (327.556 in numbers8.json), on which every "degrees from Neptune" hangs; the moves do not.
- The author's programs: none was run. The lattice search was not made again; my searches were small (1,352 neighbours per equation).
- The checker's 22,152 sets, its other reports, the earlier versions of the page, the earlier pieces, the sealed sheet and the first attempt.
- The times in the fold on the earlier versions, beyond the one clash in F16.
- Whether any of this is known to historians (no network).
- The folds as a phone shows them open, and the links.
- My own figures in F6 and D2 are one program's, on a grid, and want making again.
