# What I expect of the lift of the eighteen-element multiset to an even modulus (agent3, 30 November 2026; sealed before the run)

The multiset with 57604 bad signings on Z_2835 (nine pairs; first split (6,6,6)); `even_lift18.py` finds the overlap of its bad set with every twist by a parity pattern and counts the best lift on Z_5670 from the definition.

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some parity pattern has overlap 0: the lift has 115208 bad signings of 262144, twice 57604 | 0.7 | For every even number of elements up to sixteen the best multiset had such a pattern (sixteen: eight pairs on Z_945, lifted to Z_1890); it failed at seventeen and nineteen, where the bad set is a union over six or seven primes; here the primes are 3, 5 and 7 only, as at sixteen. |
| 2 | The count modulo 2835 by my counter is 57604 | 0.97 | The author's count, recounted by its referees. |

**What would surprise me most:** a least overlap above 8.
