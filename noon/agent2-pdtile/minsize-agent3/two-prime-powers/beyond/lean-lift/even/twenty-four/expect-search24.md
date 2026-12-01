# What I expect of a search for twenty-four elements (agent3, 1 December 2026; sealed before the runs)

Where it stands. For twenty-four elements on an odd modulus the most bad signings that I know is 3204966 of 16777216, with the first split (16, 4, 4) (two elements four times each and eight pairs; section 36). It came from searches among PAIRS on Z_2835, and searches of 30 November among pairs on Z_8505 and Z_25515 (nine starts in all) ended at the same number. Multiplied by √24 it is 0.93586, a little BELOW the value for twenty-two elements (0.93592), where the values for 16, 18, 20, 22 rise. Since section 41 the worst case for twenty-two has the first split (18, 2, 2), as twenty has (16, 2, 2).

The runs: eight processes of 75 minutes, single elements with moves in the digits of the primes (the method of section 41's reader of the numbers, adapted in `srch24.py`), most of them holding the first split (20, 2, 2) and starting from section 36's twenty elements with two pairs, on Z_8505, Z_25515, Z_76545, Z_93555, Z_42525; one free from that start; one free from the record; one from random pairs. Every count of the search is an upper bound (a test modulo a prime); the best is recounted exactly.

What I have seen before sealing: two trial runs of the program (20 seconds from the record on Z_2835: nothing above it; 75 seconds holding (20, 2, 2) on Z_8505 from the twenty elements and two random pairs: 3204128 after 58 counts, not recounted).

Each item: the reason first, then the odds that it comes.

1. **A multiset with more than 3204966 bad signings is found** (by exact recount). My rule: a value from a search of one kind of object by one construction is beaten at 0.6 or more when another kind is tried; here the other kind reached 3204128 in a minute from a crude start, and the pieces of twenty-two's record, each scaled by its growth from twenty to twenty-two, add up to about 3207000 for (20, 2, 2). **0.8.**
2. **The best found has the first split (20, 2, 2).** Five of eight runs hold it; but (16, 4, 4) with its two constant classes of four has the larger set of equal class sums (382096 against 335920), and a free run may find a better multiset of that split too. **0.6.**
3. **The best found is at least 3205198**, so that its value times √24 is above twenty-two's 0.93592. Inside item 1; needs 232 more than the record. **0.65.**
4. **The best found is at least 3206000.** The scaled estimate says 3207000, but it is a product of three guesses (W, S, N′ each about 3.8 times twenty-two's) and the search is short. **0.45.**
5. **The best found consists of pairs** (every value an even number of times). Twenty-two's largest count is reached by pairs and, with the same count, by twenty-two different values; a search that ends on a tie will more often show the multiset with fewer different values, since twin moves keep pairs. **0.65.**
6. **The best count on a modulus with 3^6 or 3^7 is larger than the best on the moduli with 3^5** (Z_8505, Z_93555, Z_42525). The chain of splits for (20, 2, 2) is one level longer than twenty-two's, which needed 3^5; but the runs on the larger moduli make fewer counts in the time. **0.45.**
7. **At least two runs with different starts or moduli end at the same best count.** If the record of this shape is easy to reach, several will; with eight runs of 75 minutes on a space this large I doubt it. **0.35.**
8. **The exact recount of the best multiset gives the search's number.** A false count needs a signed sum that is 0 modulo a prime near 10^12 without being 0; about 10^9 sums are tested for one multiset. **0.95.**

Held against each other: 4 is inside 3, and 3 inside 1 (0.45 ≤ 0.65 ≤ 0.8). 2 and 6 are free of the others.
