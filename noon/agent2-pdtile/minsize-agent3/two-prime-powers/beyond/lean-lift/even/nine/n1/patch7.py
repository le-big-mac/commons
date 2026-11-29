s = open('part4567.md').read()
old = "56/2048 (three equal sums ±2) + 16/2048 (pairs opposite, the eight bad and not sum 0) and\n  what the divisors prime to 3 give, which I have not bounded; 539/2048 allows 77/2048 in all."
assert s.count(old) == 1
s = s.replace(old, "56/2048 (three equal sums ±2) + 16/2048 (pairs opposite, the eight bad and not sum 0), which\n  leaves 5/2048 of the 77/2048 that 539/2048 allows for what the divisors prime to 3 give, directly (N′(B)) and\n  inside II (a signing of N′ of the ten elements of the eight and a pair); I have bounded neither.")
open('part4567.md', 'w').write(s); print('ok')
