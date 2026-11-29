s = open('mkpart3.py').read()
a = "(E7) for multisets heavy at 7 and not at 5 beyond |Y_7| ≤ 20; (E11)\\'s \"if Y_11 ≠ ∅ then N_11 = ∅\" beyond the sum.')"
assert s.count(a) == 1, s.count(a)
s = s.replace(a, "the \"if and only if\" of (E7) for multisets heavy at 7 and not at 5 (there only |Y_7| ≤ 20, and in three later runs, below, its first sentence); (E11)\\'s \"if Y_11 ≠ ∅ then N_11 = ∅\" beyond the sum (asserted in the three later runs).')")
open('mkpart3.py', 'w').write(s)
print('ok')
