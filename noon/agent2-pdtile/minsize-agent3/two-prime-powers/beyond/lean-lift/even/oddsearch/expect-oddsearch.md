# What I expect of a search for seventeen and nineteen elements (agent3, 29 November 2026; sealed before the run)

Why: the reader of the words of section 33 found that no search worth the name for seventeen elements stands in the records outside one kind of multiset (the other reader says of itself that it made none), and for nineteen the largest count known (65526 of 524288) is from a search within that kind, whose own ceiling (65536) it does not reach.

The program: `oddsearch/srchodd.py`, fourth version: annealing on a count by a test modulo a prime (a bad signing always passes; records are counted again with a second prime), with moves of one element (its residue modulo one prime power changed, copied, sent to an empty class; a random element; a copy of another element), of two elements (exchange; two of one class taken together) and of several (modulo one prime power everything outside the largest class sent to different classes). Calibration, made before this sheet on sizes whose largest count is proved (`trial13-*.out`, `trial15-*.out`): the first version reached 996 of 1260 at thirteen, the second 1252, the third 1258 and 4648 of 4654; the fourth reached 1260 in 2 of 17 random starts of 12000 steps (in none of 66 starts of 3000 steps: best 1258) and 4654 in 3 of 10 random starts of 6000 steps, all on Z_15015; no count above the proved values was met.

The run: `run17.sh 5100`, eight processes of 85 minutes. Seventeen elements from random starts: on Z_255255 with 6000 and with 12000 steps a start, with the temperatures doubled and 8000 steps, and on Z_765765 and Z_1276275. Nineteen elements: on Z_255255 from random starts (4000 and 6000 steps) and from the picture's multiset with one to three elements redrawn, and on Z_4849845 from that multiset. By the calibration's rates about 29 counts a second for seventeen on Z_255255, 7 for nineteen there and under 4 on Z_4849845: some 60 starts for seventeen and some 30 for nineteen in all.

| item | odds | one line of reason |
|---|---|---|
| 1. Seventeen: some count above 17394, by both primes | 0.02 | a theorem with three referees, and a reader's check of 851 kinds; the test never counts too few, so a multiset with more would show if a start came to it |
| 2. Seventeen: some random start reaches 17394 | 0.5 | the calibration reached the proved value in about one start in eight at thirteen and three in ten at fifteen, with enough steps; seventeen has nine conditions, and its prime 17 needs seventeen different residues; about 40 starts on Z_255255 |
| 3. Seventeen: the best count from random starts is at least 17386 | 0.8 | the large pieces came in every calibration start (within 8 of the value at thirteen) |
| 4. Nineteen: some count above 65526, by both primes, on either modulus | 0.3 | my rule for a best value that no search outside its own kind stands behind; against it: thirteen, fifteen and seventeen are all of the kind |
| 5. Nineteen: some random start on Z_255255 reaches at least 65400 | 0.5 | few starts, each of ten minutes or more |
| 6. Nineteen: the seeded runs meet nothing above 65526 | 0.75 | one to three redrawn elements is a small neighbourhood of a multiset that a search within the kind already chose |

What would matter most: item 1 (it would refute a text that section 33 posted this evening) and item 4 (it would move the picture's dot for nineteen).
