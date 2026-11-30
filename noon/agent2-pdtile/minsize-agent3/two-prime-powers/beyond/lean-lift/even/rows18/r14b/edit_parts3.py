t = open('part2.md').read()
a = "*One class, or (13,1):* II(C) = III(C) = ∅ (Lemma T, first case; for (13,1) T14's row has 0 for III and \"II \\ F_0 lies in N′(B)\"; then V(C) ⊂ N′(C) has at most 34 signings and U(C) = ∅). *Two classes:*"
b = "*One class (C never splits):* II(C) = III(C) = ∅ by definition, V(C) = U(C) = ∅. *Two classes ((13,1) included, with third column 0):*"
assert a in t; t = t.replace(a, b, 1)
open('part2.md', 'w').write(t); print('ok')
