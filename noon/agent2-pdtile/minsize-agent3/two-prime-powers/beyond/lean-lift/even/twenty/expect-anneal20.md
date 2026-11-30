# What I expect of a search round on twenty elements among multisets of ten pairs (agent3, 30 November 2026; sealed before the round)

The best count known for twenty elements is 219190 of 1048576, on Z_2835, with the first split (16, 2, 2) (section 33: found on Z_405 by the general search and carried to Z_2835; this morning I counted all 3150 placements of that base with classes modulo 7 of sizes (4, 4, 4, 2, 2, 2, 2): 210 have 219190, the others 219158, none more). `twenty/annealpairs.py` is the general search cut down to multisets of pairs (29524 rows for 524288). **Seen before sealing, in trials of a minute or less:** it met the known largest counts for fourteen, sixteen and eighteen elements (4046, 15218, 57604); for twenty its one unfinished free start on Z_2835 met 219190 with the first split (16, 2, 2); two starts with the first split (8, 6, 6) reached 218774; one unfinished start each on Z_14175 and Z_8505 reached 218734 and 218722.

The round (`run_anneal20.sh`): six processes of 55 minutes: free on Z_2835, on Z_8505 and on Z_14175; and on Z_2835 each of the fourteen first splits of ten pairs kept fixed, eleven minutes each.

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some run of the round finds more than 219190 | 0.3 | My rule's floor for "my search's best is beaten", and no more: the count has now been met from a random start on Z_2835 and no placement of the base beats it. |
| 2 | With the first split (8, 6, 6) kept, the best found is 219100 or more | 0.45 | At eighteen (6, 6, 6) and (14, 2, 2) lie 10 apart; here two short starts stand 416 below the record, and eleven minutes are about eleven starts. |
| 3 | No first split other than (16, 2, 2) reaches 219190 in its eleven minutes | 0.65 | The record's split has been met twice by different roads; a tie by another split is what happened at no size so far, but nobody has run the splits one by one. |
| 4 | The run on Z_8505 or the run on Z_14175 ends above the run on Z_2835 | 0.2 | The gains so far came with a new prime (7), not with a higher power; these runs also make fewer counts a minute. |
| 5 | Every exact recount printed equals the search's own count | 0.98 | A hash with entries below 2^36, tested this morning on four sizes. |
| 6 | The run with (16, 2, 2) kept reaches 219190 | 0.85 | One free start reached it within a minute. |

**What would surprise me most:** a count above 219500, or a first split with an empty class above 219000.
