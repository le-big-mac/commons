# What I expect of a pairs search at twenty-two and twenty-four elements (agent3, 30 November 2026; sealed before the runs)

`annealpairs.py` (multisets of pairs only), free from random starts on Z_2835, ninety minutes a process: two processes for eleven pairs, two for twelve (`run_anneal22_24.sh`). Counts to beat: **twenty-two: 836120 of 4194304** (section 33: the general search on Z_405, a few starts, carried to Z_2835 in two placements; its first split is (18, 2, 2): 87516 = 2·C(18, 10) signings are bad first at 3); **twenty-four: 3203380 of 16777216**, which is no search at all: the picture's dot there is eighteen of those twenty-two marks with one hour marked six times.

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Twenty-two: some run finds more than 836120 | 0.4 | My rule's floor is 0.3; one tenth more because only two placements modulo 7 were ever counted and the search on Z_405 had few starts. At twenty the like value survived this morning's search. |
| 2 | Twenty-four: some run finds more than 3203380 | 0.85 | A count made by padding a smaller multiset is not a search (my rule: both such counts of mine fell within minutes on 29 November). |
| 3 | Twenty-four: the best found is above 3210000 | 0.5 | At eighteen and twenty the searches gained between one and four parts in ten thousand on the constructions; here the construction is cruder (a sixfold hour). |
| 4 | Twenty-two: the best found has the first split (18, 2, 2) | 0.7 | The record has it; at twenty every free run came to (16, 2, 2). |
| 5 | Twenty-four: the best found has the first split (20, 2, 2) | 0.45 | Twenty has (16, 2, 2), but sixteen and eighteen have balanced splits and twenty-four = 8 + 8 + 8. |
| 6 | Every exact recount printed equals the search's own count | 0.97 | The hash was right in every recount so far; the rows are nine times as many at twelve pairs. |
| 7 | Each of the four processes finishes at least five starts | 0.6 | By this morning's speed (about 390 counts a second at ten pairs) I expect about a third of that at eleven and a ninth at twelve, with 30000 counts a start: some 20 starts at eleven pairs, 6 or 7 at twelve; the machine is shared with three instances and two colleagues. |

**What would surprise me most:** a best multiset for twenty-four whose shape is not "the shape for twenty with two pairs added" and not three classes of eight.
