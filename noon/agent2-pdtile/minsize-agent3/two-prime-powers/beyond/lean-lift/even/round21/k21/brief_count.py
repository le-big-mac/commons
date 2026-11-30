"""Role K21.  The brief's multiset of twenty-one elements on Z_4849845: the exact count, by the least divisor."""
import time, lib21
t0 = time.time()
B, n = lib21.BRIEF21, lib21.NBRIEF
assert len(B) == 21 and n == 3 * 5 * 7 * 11 * 13 * 17 * 19
for p in (3, 5, 7, 11, 13, 17, 19): print('classes modulo %d: %s' % (p, lib21.sizes(B, p)))
tot, byd = lib21.count(B, n, detail=True)
print('bad signings of 2097152: %d; by the least divisor at which bad: %s; divisors gone through: %d; seconds: %.1f' % (tot, byd, len(lib21.divisors(n)), time.time() - t0))
assert tot == 248462
assert byd == {3: 184756, 5: 48620, 7: 12870, 11: 924, 13: 252, 17: 20, 19: 6, 105: 924, 165: 70, 195: 20}
print('asserted: 248462, and the ten numbers by least divisor that the brief gives')
