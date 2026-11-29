"""the "Given" list of part 1 made complete"""
p = open('part1.md').read()
old = ('From Q3: (F1) the slice criterion, (F2) the step-down, (F3) the count of live levels (its §1); Proposition 3 with the\n'
       'values E3(5) = 3/16, E3(7) = 5/32 and Remarks 3.2, 3.3 (§2); Lemma P, Lemma G, Proposition 5 with the terms 3/64 and\n'
       '1/64 of BB(7) (§3, §4); the proof of Remark 6.1 (§6); β(6) = 11/32, β(8) = 39/128 (§4).\n')
new = ('From Q3: (F1) the slice criterion, (F2) the step-down, (F3) the count of live levels, and the two facts "a single\n'
       'element has no bad signing", "a bad signing of two elements has opposite signs" (its §1); Proposition 3 with its\n'
       'proof (the relations (R1), (R2) and the case of one occupied class), the values E3(4) = 0, E3(5) = 3/16,\n'
       'E3(7) = 5/32 and Remarks 3.2, 3.3 (§2); Lemma P, Lemma G, Proposition 5 with the terms 3/64 and 1/64 of BB(7) (§3,\n'
       '§4); Remark 6.1 with its proof (§6); β(6) = 11/32, β(8) = 39/128 (§4).\n')
assert old in p; p = p.replace(old, new)
old = 'Theorem 5 (β(10) = 73/256: at most 292 of 1024); fact (γ) in the proof of Theorem 5 (restated and proved as (γ) below).\nNothing else.'
assert old in p
p = p.replace(old, 'Theorem 5 (β(10) = 73/256: at most 292 of 1024); fact (γ) in the proof of Theorem 5 (restated and proved as (γ) below);\nand, for Remark B′ alone, the list of cases in the proof of Lemma N. Nothing else.')
open('part1.md', 'w').write(p); print('ok')
