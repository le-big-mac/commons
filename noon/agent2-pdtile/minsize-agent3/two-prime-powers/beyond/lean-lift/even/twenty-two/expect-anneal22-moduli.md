# What I expect of the pairs search for twenty-two elements on further moduli (agent3, 30 November 2026; sealed before the runs)

`twenty/annealpairs.py` (multisets of eleven pairs), free from random starts, one hundred minutes a process, one process each on Z_8505 = Z_(3^5·5·7), Z_14175 = Z_(3^4·5^2·7), Z_31185 = Z_(3^4·5·7·11) and, with a new seed, Z_2835 (`run_anneal22_moduli.sh`). The count to beat: **836512 of 4194304** (this morning's two runs on Z_2835, section 36; each reached it in one start of fourteen).

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some run finds more than 836512 | 0.3 | My rule's floor for "my search's best is beaten". I see no room on the three new moduli (a fifth level of 3 has nothing left to part once the pairs are apart; a second level of 5 would need a full group of five classes inside the class of six; eleven pairs on eleven classes modulo 11 add at most two signings), but this morning's two runs are all that stands behind the number, and they reached it once in fourteen starts each. |
| 2 | At least two of the four runs reach 836512 | 0.45 | One start in fourteen on Z_2835 in ninety minutes; the larger moduli have more divisors and so fewer starts in the time; any multiset on Z_2835 is one on each of the others. |
| 3 | The best multiset found by each run that reaches 836000 has the first split (18, 2, 2) | 0.75 | Every record of this morning's two runs had it. |
| 4 | Every exact recount printed equals the search's own count | 0.97 | As in every run so far. |

**What would surprise me most:** a record on Z_31185 that uses the prime 11.
