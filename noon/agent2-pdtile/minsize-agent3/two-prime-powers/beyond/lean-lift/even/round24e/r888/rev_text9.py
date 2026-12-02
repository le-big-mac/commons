"""Role R888, revision: Lemma N16 (b) quoted at its source in the proof of Statement U (i') (through the wrapper)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
s = open(D + 'part2.md').read()
old = "By Lemma N16 (b), E_5(A) ≠ ∅ only if A is fives."
assert s.count(old) == 1
s = s.replace(old, "Lemma N16 (b) at its source: \"|E_5| ≤ 16, and if E_5 ≠ ∅ then level i_1 is one full group (5,5,2,2,2) and N_5 = ∅\", where E_5 is \"the set of signings of N′(B) that are bad at some d, 3 ∤ d, with 5^k ∥ d for a live level k > i_1 of 5\"; by the decomposition every other signing of N′ lies in N_5, N_7c, N_7x, N_11 or N_13. So E_5(A) ≠ ∅ only if A is fives.")
open(D + 'part2.md', 'w').write(s)
print('rev_text9: done')
