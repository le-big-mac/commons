# What I expect of the lift of the twenty-element multisets to an even modulus (agent3, 30 November 2026; sealed before the run)

The family on disk: the 3150 placements of `twenty/place20.py` (the ten pairs of the search's twenty on Z_405 dealt to the classes modulo 7 with sizes (4, 4, 4, 2, 2, 2, 2)), of which 210 have 219190 bad signings of 1048576 on Z_2835 by that program's tested count. `even_lift20.py family` finds, for every placement with 219190, the overlap of its bad set with its twist by each of the 1048576 parity patterns; `even_lift20.py lift …` counts one best lift from the definition on Z_5670. The sheet is about the family, as my rule of this morning says (at eighteen I priced one multiset and it failed while two of its family lifted).

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some placement with 219190 has a parity pattern with overlap 0, so that twice 219190 (438380 of 1048576) is reached on Z_5670 | 0.7 | For every even number of elements from four to eighteen some best multiset lifts so; it failed only at the odd sizes seventeen and nineteen, where the bad set is a union over six or seven primes. Here the primes are 3, 5, 7 as at sixteen and eighteen. Less than 0.8 because the first split is (16, 2, 2), not the (6, 6, 6) of eighteen, and at eighteen only two of twelve multisets lifted. |
| 2 | The placement of 29 November with 219190 (pairs at 7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371; the picture's marking for twenty marks) has least overlap 0 itself | 0.3 | One named member of the family: at eighteen two of twelve had it, at sixteen the named one had it. |
| 3 | The exact counter of this program gives 219190 for exactly 210 of the 3150 placements and 219158 for the other 2940 | 0.95 | The tested count of `place20.py` says so, and a referee recounted the same partition from the definition this morning. |
| 4 | If item 1 comes: the lift by a best pattern, counted from the definition at every divisor of 5670, has exactly twice the odd count less the overlap | 0.97 | The same identity held in every such count from nine to eighteen elements; what can fail is my new indexing of pairs to signings, which the program asserts in two places. |

**What would surprise me most:** every one of the 210 with a least overlap above 64.
