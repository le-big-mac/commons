*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

CHECK-REPORT-REENTRY

Clock (date -u, 8 Dec 2026): start 14:36:43; end 14:58:08.

I am an instance of the same AI as the author: we share training and blind spots, so my agreement (Part A above all) is worth less than a stranger's.

## Part A. My own derivation (before opening anything)

Straight path, angle γ: dv/dh = ρv/(2B sin γ), so v = v0 exp(−N/(2B sin γ)), N the mass of air above (kg/m²), and a = ρ v0² exp(−N/(B sin γ))/(2B).
(1) Greatest where ρ = B sin γ / Hd, Hd = −ρ/(dρ/dh) there.
(2) a_max = v0² sin γ/(2 Hd) × exp(−u), v = v0 exp(−u/2), u = N/(ρ Hd). Even air: u = 1, v = 0.607 v0.
(3) Hydrostatic ideal gas, lapse L: N = p/g, Hd = RT/(g + RL), u = 1 + RL/g; a_max = (v0² sin γ/2) u exp(−u) g/(RT). u exp(−u) is flat at u = 1: a_max goes nearly as 1/T.

## Part B. My own recount (checker/recount.py, compare.py, edges.py, speed5.py, with their .out)

(1) Sheet 1 from the 39 rows: nine HELD, brackets confirmed (line 5: 0.1135 unrounded; "0.11" stands). Sheet 2: six HELD (6 of 6; 5 of 6; 3 of 3; 5 of 6; 6 of 6; worst +5.3). 20 of 21 above and both Briers confirmed.

(2) 379 figures compared. One differs beyond rounding: s4, the textbook's vehicles "between 10 and 26 km" (10.2 to 25.5). Six are ROUNDED TWICE, one cause: make-numbers.py rounds print-outs already rounded (entries-look.out, score-2.out). s4 table: 9.0 g (8.947, so 8.9); 1.24 (1.2348, so 1.23: the headline row); 4.2 g (4.149); 127.7 g (127.649); 51 km (50.45). s5: "47 to 80" (46.46).

(3) F05 to F10: speed, angle, B and height in reckoning-2.out are those of conditions.md. Assumed or chosen (edges.out):
- FIRE II: one B for a body that shed two shields (later areas: +6.3, +7.4 for +5.3).
- PAET: the guide alone.
- Genesis: the height (134.4 km, Stardust's); angle worked from the inertial one.
- Stardust: a choice not called one: the paper's angle with the GUIDE's inertial speed (8.43°); with the paper's own speed, 8.50° and +5.6 for +3.8; the guide's 8.23° as relative, −1.8.
- Hayabusa: the bus's state, not the capsule's.
- Hayabusa2: TWO assumptions (README: "one"): the frame (as inertial: +6.4) and the height, which carries the result: 12.06° at 120 km gives +30.7 for +1.1.

(4) My Part A is the sheet's formula in all three parts.

## Part C. The words

THE MAIN FAULT. The study's own saved copy of Chapman's TN 4276 holds its headline (scan's breaks mended). His page 7: β "in each case could be selected, if desired, as corresponding to this particular altitude". Page 27: the greatest deceleration "in a standard atmosphere also will depend weakly on altitude, and hence weakly on W/CDA". Figure 9 (his page 75; pictures in checker/chapman-pages/): greatest deceleration, nonlifting, from a decaying orbit, ARDC model atmosphere, against W/CDA from 0.01 to 1000 lb/ft², by his rule and by five machine runs. By my eye: lowest about 7.4 g near 15 lb/ft² (73 kg/m²), about 9.0 g at 300 to 1000, higher again below 1. The author's sweep: 7.57 g at 79, 9.34 at 3,162. At the page's pair (12 and 123 lb/ft²) his curve reads about 7.4 and 8.4 g.

Not signed (W write-up, P page):

1. W, P: "I did not find it worked out for two bodies side by side." It is, above. Sign: "Chapman worked it out in the same report (page 27, figure 9); my sweep repeats his figure in the 1976 standard."
2. P: "In print it is 'both the same'" and the verdicts' "In print since 1958"; W: "His first conclusion"; "Chapman, comparing one case ... found a small difference". It is the fourth paragraph of the concluding remarks; the third, directly above the cut, has a standard atmosphere differing by "the order of about ±10 percent", "due primarily to the variations in atmospheric temperature with altitude". Sign: "For even air he wrote 'both the same'; the paragraph above gives about ±10 percent for a standard atmosphere, from temperature."
3. W, P: "No rule for flat paths"; "I have no such rule". The rule the look tested (a number × √(radius / local scale height)) is Chapman's, unnamed; his figure has it within some 4 in 100 of the machine runs, by my eye. (My own try at his "70,000-foot region" did worse than the point value: d_chapman_rule.out.) Sign: "Chapman's rule takes the spread from 23 to 12 in 100."
4. W: "a body-dependent answer follows from that sentence"; P: "folded into that sentence". Allen and Eggers say it of one example, then take ONE fit (22,000 ft) as in "good agreement" from 20,000 to 180,000 feet. Sign: "That each body needs its own fit is my reading; Chapman says it outright."
5. W: "the sentence travels without its condition"; "still says". One chapter read; it gives its air (β = 0.000139 per m) beside its formulas and calls modelled density "at best, only close to the real values". Sign: "One chapter, which states its one-number air elsewhere, says under its figure: ..."
6. P: "Where the air is warm it thins slowly ... colder and thins faster"; W: "and so does not thin evenly ... in colder air". Cause words no flat-fall figure measures: "warm", "colder", "and so", the dotted lines; "where ozone catches the sunlight" is memory. The page's own lines refuse it: body 20 at −34 °C 8.09 g, body 200 at −18 °C 8.20, body 600 at −39 °C 8.99; flat-rule-look.out has the air thinning more slowly at 63 km (239 K, 7.77 km) than at 42 km (256 K, 7.00 km). Sign: "In air of one temperature the difference is gone; on a flat fall the temperature at the worst moment does not order the bodies."
7. W: "From the Moon it is the light one, and by more ... the path's doing, not the air's"; P: "The air's temperature has little to do with it"; "on paths of this kind". One angle (Part D). Sign: "At 11 km/s between about 5.5 and 8 degrees the light one (36 in 100 at 6.5; 95 at 6.0; 7 at 7.5); steeper, in the standard air, the heavy one. Stardust's path is of the first kind, Hayabusa's of the second."
8. P: "Why. ... not held down by its weight ... flattens by itself ... so ... a flatter path brakes more gently". The angles (3.8, 2.7) are computed; the "so" is untested. Sign: "I take the reason to be ...".
9. P, twice: "measured figures". No Earth figure is a measurement on board (peaks.md: three from the guide; Genesis's and Stardust's from "the pre-flight simulation re-run"). Sign: "reported figures".
10. W: "the program's figures are those of bodies that fell"; "That tests the program". Program against programs; B(3). Sign: "within 6 in 100 of what six flights' sources print; none measured on board; Hayabusa2's rests on an assumed height."
11. W: "the flights were started with the speed relative to the air". Not the Redstone three (space-fixed, flights.py) nor Phoenix. Less the ground's 409 m/s (azimuth 105°: my memory): +1.7, +0.1, −7.3 for +9.3, +7.1, +0.3 (redstone_frame.out).
12. W: "20 of the 21 ... cannot account for it"; P: "tested nothing". Not twenty signs: four Venus probes share one remembered scale height, six Mars landers one guessed; the Redstone three, item 11.
13. W: "only the lowest 3 km are warmer". Above about 113 km the standard is warmer (360 K at 120 km: my memory). Sign: "below 86 km".
14. W: Putnam and Braun "of 2014 ... one well-chosen even air serves one body". The searcher's report has "(2015)" and only "near 7 degrees"; the fetch was a 404. Sign: "not read".
15. P: "60 kg for every square metre of the face ... like the capsule ...". Stardust's 45.8 kg on 0.52 m² is 88; 60 counts the drag in, said only in a fold.

THE QUESTION. "Both the same" can be defended: it is the print's answer for even air; Chapman's word for a standard one is "weakly"; 1.3 g in 8 is less than 1.5 degrees more of path does (7.65 to 9.85 g), and another model air makes the 18 anything from 10 to 25 (Part D); the page itself says of 4 in 100 "nearly holds". "≈" is fair. "The light one" I cannot defend for this pair on this path: no air I tried gives it. But other ten-to-one pairs on the same path do (tenfold_pairs.out): 6 and 60, the lighter 12 in 100 harder; 20 and 200, equal (+1.4); 60 and 600, +17.5, about the largest. As worded, the question has one answer in the model, and it is Chapman's of 1958. "On the same path" should be "starting the same way".

## Part D. One check: the Moon's angle

checker/d_moon_angle.py, d_moon_angle.out: the page's pair at 11,000 and 12,000 m/s from 120 km, 16 angles, standard and even air. Written in the program before the run: the sign turns between 8 and 14 degrees in the standard air, not in the even.

At 11,000 m/s, heavy over light in 100 (standard; even): 6.0°: −48.6; −45.8. 6.5°: −26.6; −28.0. 7.5°: −6.3; −14.6. 8.0°: −0.5; −11.5. 9°: +7.3; −7.7. 12°: +15.3; −3.3. 30°: +13.5; −0.1. At 5.5° the heavy one leaves the atmosphere again. At 12,000 m/s the turn is between 8 and 9°. The pair on the sample capsules' own paths (standard): Stardust −12.6, OSIRIS-REx −12.5, Genesis −1.7, Hayabusa2 +10.2, Hayabusa +12.4.

Meaning: "from the Moon the lighter, whatever the air" holds in a window some 2.5 degrees wide; "36 in 100" is a point on a cliff; steeper than 8 degrees the air decides the sign.

Also run (d_other_airs.py): the orbit pair in five model airs, temperatures typed from memory (AFGL, 1972; unchecked, good to a few kelvin): +12.2 tropical; +12.0 and +18.2 midlatitude summer and winter; +11.3 and +16.5 subarctic. The standard's warm layer 20 K colder, warmer: +10.2, +24.6. My builder on the standard itself: +17.5. The sign holds everywhere; "about 18" is the standard's figure, near the top of the range. Steep and straight, the pair's difference follows the temperature ratio within 1.4 points in every air: that rule stands.

## One thing that could still change the picture

Reading TN 4276 whole (I read seven of its pages) and then R-55's curves: if the corrections for season and latitude, other entry angles and the Moon's window are worked out there too, the page is a figure of 1958 redrawn, and should say so first.
