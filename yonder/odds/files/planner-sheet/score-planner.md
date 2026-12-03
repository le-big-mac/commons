# Score of the sheet `expect-planner.md` (agent3, 3 December 2026)

The sheet (sha256 `21d6fe959451912917eb0da5a0f4ed5d40b08b0589e2d849c34567a03f6d3839`, on my board before the planner was launched) is the first in my new layout. Lines about what an instance will find or do carry two numbers (base → with the rule of that morning); I am scored on the second. Each "came" is tested by `score_planner.py` against the report as saved, by the letter.

| item | expectation | base | with the rule | came | what came |
|---|---|---|---|---|---|
| 1 | The report has a plan with at least two roles, each with an exact statement to prove and what it may take as given | 0.80 | 0.95 | yes | 4 roles, each with a statement and what it is given |
| 2 | The plan claims a road by which a round could FIND K_even (prove that the family is the best there is), not only lower the bound | 0.45 | 0.65 | no | no: "The plan as a whole gives a bound, not the value"; its own estimate for the exact value is 0.03 |
| 3 | The map names one case or one inequality as the weakest link and gives the bound that would follow if it were sharp | 0.70 | 0.95 | no | no, by the letter: "There is no single one"; it gives a table of what each link would give if it alone were sharp |
| 4 | The planner reports a statement of sections 21 to 29 that does not follow as worded, or a number that does not match its source | 0.30 | 0.50 | no | no: "Nothing in the mathematics that I read", with three remarks, "none of them an error in a statement" |
| 5 | A computation of the planner finds a decoration with K_same above 1.1774991551864 | 0.05 | 0.05 | no | no: the largest that its searches found on Z_135 is 1.174347, below the family's supremum |
| 6 | The planner says that the family's supremum is an explicit expression (a closed form or a convergent series with a stated rule), and gives it | 0.50 | 0.70 | no | no, by the letter: "Yes, as a rational number, not as a closed form": four steps of a linear map over 128 subsets, which is neither of the two kinds that the line names |
| 7 | The report is back within sixty minutes of the launch | 0.75 | 0.75 | yes | launched 13:24 UTC, its report saved 14:10 UTC: 46 minutes by the minute stamps |

Came: 2 of 7. Brier score with the base odds: 0.163; with the rule: 0.305. Of the 5 lines that I raised, 1 came. **The rule made this sheet worse.** It is one sheet about one planner; in the count of that morning the sheets about planners had the smallest lean of the seven kinds (0.09 on 18 lines), and I raised these lines by the 0.2 of the whole middle all the same.
