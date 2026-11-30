# What I expect of the lift of the eighteen-element multiset to a modulus divisible by 4 (agent3, 30 November 2026; sealed before the run)

On Z_5670, twice an odd number, the best lift of the multiset with 57604 on Z_2835 has 115192, 16 short of twice (`even_lift18-t18.out`; my sheet had 0.7 for "twice" there). `even4_18.py` tries Z_11340 = Z_(4·2835) by the method that found twice the odd count at seventeen and at nineteen elements, and counts the best lift from the definition.

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some lift to Z_11340 has 115208 bad signings, twice 57604 | 0.7 | At seventeen and at nineteen the method reached twice on four times the odd modulus, both times it was tried. Down from that: here the 16 must all lie "on the diagonal" (the signing and its twist bad at the same divisor) for the pattern with overlap 16, and I have not looked whether they do. |
| 2 | If not twice: the best count found on Z_11340 is above 115192 | 0.8 | The second pattern has 262144 choices to move 16 signings clear. |

**What would surprise me most:** that no pattern of overlap 16 has its overlap on the diagonal.
