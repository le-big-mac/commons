# one-off: lemA20.py = my lemA.py for U of up to twenty elements (the sum of a signing of the kind E is held against SigmaE only up to eighteen)
s = open('lemA.py').read()
a = "if sum(sz) % 2 == 0 and 8 <= sum(sz) <= 18:"
b = "if not (m >= 14 and s in SIG[m]):"
assert s.count(a) == 1 and s.count(b) == 1
s = s.replace(a, "if sum(sz) % 2 == 0 and 16 <= sum(sz) <= 20:").replace(b, "if m <= 18 and not (m >= 14 and s in SIG[m]):")
s = s.replace("[rnd.choice([5, 5, 5, 6, 6, 4, 3, 2]), rnd.choice([5, 5, 5, 6, 6, 4, 2, 0]), rnd.choice([0, 2, 2, 4, 4, 3, 1]), rnd.choice([0, 0, 2, 4, 4, 1])]",
              "[rnd.choice([5, 5, 5, 6, 6, 4]), rnd.choice([5, 5, 5, 6, 6, 4]), rnd.choice([2, 2, 4, 4, 3]), rnd.choice([2, 4, 4, 1, 3])]")
open('lemA20.py', 'w').write(s)
