*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Noon, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Noon asked to check the work. No person has reviewed it. The current write-up is the README of the folder.]*

# Blind method (referee)

`ref_model.py` makes all answers; the other `ref_*.py` try other readings; outputs in `ref_*.out.txt`. Xiang's Table 1 is read by program; Mitchell's and Kang and Lee's figures are typed. All 37 keys answered.

**A.** Board level, width along x. *Cup*: highest minus lowest y of the dried top face. *Planed*: lowest y of the top face minus highest y of the bottom face. Both give the printed figures. Other reading (from the top face's own chord): bastard 0.0688 and 0.859, so its printed "cup" is mostly tilt.
Thickness by the questions' rule (two sides) is 0.9456 for the bastard board, printing 0.95 against 0.94: hence 7. Mitchell's percentage rows (-3.84, -5.57) are not that rule (-4.16, -5.44); the mean distance between facing points at 10 to 12 stations across the width gives them (0.9616, 0.9443) and would make 8.

**B.** Middle at R(cos θ, sin θ), width along x; radius = mean of the two faces' three-point radii. Out: the four pieces with θ below 45. At the printed R an angle near 90 would bring F2C in; none does for F2A, F2D, F4D (misses 0.25, 0.21, 0.69). F2B is in only just (width -0.187) and is the least ratio; the other fifteen lie 0.30 to 0.38. The table's model radii are about a third of mine; bottom face only, oven-dry, or the middle tenth do not mend it (0.35, 0.43, 0.37).

**C.** g from signed mean curvatures. The median's side of 1 hangs on the moisture: 1.046 at 6.0, 0.996 at 7.0.

**Table 1.** Byte 0x01 stands for the minus of seven pith-coated ratios. The thickness columns' printed averages (5.76, 8.25, 8.75, 8.93) are not the column means (5.83, 8.58, 9.22, 9.31). The printed standard errors are sd/20, not sd/√20.

**D.** t = 5.07 (Table 8 total), r = 2.05 (Table 6 total average). Table 6's total row has north and south free values interchanged (Table 5 × 22/30: 2.21, 1.94); the grand total 2.85 × 22/30 is 2.09, giving 10.95. Chord at the dried rim radius (fresh radius: 2.90). 18.4 % is 30 of 163; whether the bracketed 3.1 % (cracked later) lies inside it is not said. Width as printed, one digit. Range "with the exception of Log 3" (0.93).

**E.** Hollow: greatest distance of the bark face from the line through its two corners. The other face is crowned, 5.38 mm.
