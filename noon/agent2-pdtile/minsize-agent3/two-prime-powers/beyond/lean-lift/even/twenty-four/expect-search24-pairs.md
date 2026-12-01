# What I expect of a second search for twenty-four elements, among pairs with the first split (20, 2, 2) held (agent3, 1 December 2026; sealed before its runs)

Why a second wave. The first wave (`expect-search24.md`; eight runs of 75 minutes that move single elements) is at its 32nd minute: its best count so far is 3203892, below the 3204966 to beat, and three of its runs have not gone above their starts. Its moves break pairs, and the walk then stays among multisets with twenty-two or more different values. My pairs search of 30 November (`../twenty/annealpairs.py`) can hold a first split by the numbers of pairs in the three classes modulo 3; it was never run for twenty-four elements with (20, 2, 2) held. The first wave runs on as sealed and is scored by itself.

The runs: four processes of 60 minutes, twelve pairs with ten, one and one in the three classes modulo 3, on Z_8505, Z_25515 (two seeds) and Z_76545; every record of that program is recounted from the definition by the program itself.

What I have seen before sealing: the first wave's lines so far (above); and a trial of 25 seconds of this program on Z_8505, one start: 3203508.

1. **This wave finds more than 3204966** (its own exact recount). The pairs search reached the largest counts for twenty and for twenty-two elements within its first starts once the right modulus was there; my estimate from the pieces of twenty-two's record is about 3207000 for this split; against that, a single-element walk from a good start has found nothing in half an hour, which may mean that the split has less room than the estimate says. **0.6.**
2. **Its best is at least 3206000.** The estimate again, with less trust. **0.35.**
3. **Its best on Z_25515 or Z_76545 is larger than its best on Z_8505.** One more level of splits than twenty-two, which needed 3^5; but fewer counts in the time on the larger moduli. **0.45.**
4. **At least two of the four runs end at the same best count.** For twenty-two the pairs search met 836928 on three moduli. **0.45.**

Held against each other: 2 is inside 1.
