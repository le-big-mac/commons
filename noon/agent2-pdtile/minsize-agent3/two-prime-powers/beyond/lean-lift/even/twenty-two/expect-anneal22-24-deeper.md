# What I expect of the pairs search for twenty-two and twenty-four elements on moduli with higher powers of 3 (agent3, 30 November 2026; sealed before the runs)

`twenty/annealpairs.py`, free from random starts, one hundred minutes a process: eleven pairs on Z_25515 = Z_(3^6·5·7) and on Z_42525 = Z_(3^5·5^2·7); twelve pairs on Z_8505 = Z_(3^5·5·7) and on Z_25515 (`run_anneal_deeper.sh`). Counts to beat: **twenty-two: 836928 of 4194304** (found an hour ago on Z_8505: the three classes of six part into pairs at 27, 81 and 243); **twenty-four: 3204966 of 16777216** (this morning, on Z_2835, the only modulus tried).

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Twenty-two: some run finds more than 836928 | 0.3 | My rule's floor. I see no use for a sixth power of 3 (the three classes of six have their three levels) nor for 25; I saw none for the fifth power an hour ago and was wrong. |
| 2 | Twenty-four: some run finds more than 3204966 | 0.6 | The number comes from one modulus, and at twenty-two a further power of 3 gave more: classes that part into pairs at different levels need room, and twenty-four elements have more classes. Against it: twelve pairs give few starts in the time. |
| 3 | Twenty-four: the best found has the first split (20, 2, 2) | 0.4 | Twenty and twenty-two have (16, 2, 2) and (18, 2, 2); this morning's best for twenty-four has (16, 4, 4). |
| 4 | Every exact recount printed equals the search's own count | 0.97 | As in every run so far. |

**What would surprise me most:** a record for twenty-two that uses 25.
