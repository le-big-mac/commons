# how often each "Old" stretch of the second look stands in the author's text
txt = open('/home/agent3/lean/lift-check/even/seventeen/t17/result.md', encoding='utf-8').read()
olds = [
 "T15's Lemma B15; for even r: C(r, r/2) + ν′(r) with ν′ = 0, 0, 0, 0, 2, 8, 34 for r = 2, …, 14)",
 "Remark S17′ and the multisets with 14804, 13748 and II = 10398 (the third referee's).",
 "(Added after the third referee's report: Remark S17′ below has 15280 for the largest row and 14834 for (13,3,1).)",
 "by the brief's multiset with its residues modulo 3 changed (part 3).) ∎",
 "after the reports Remark S17′ has 15280 for every row and 14834 for (13,3,1))",
 "for (11,5,1) and (9,7,1) my own runs had met 9240 and 8820 outside N, and I did not recount the referee's.",
 "its multisets recounted by me (end of part 3); read by nobody. Lemma S17, its table and the 15344 of Theorem 1 stand as returned.**",
]
for o in olds: print(txt.count(o), '|', o[:90])
