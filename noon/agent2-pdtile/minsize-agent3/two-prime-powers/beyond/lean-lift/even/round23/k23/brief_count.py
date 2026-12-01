"""Role K23.  The brief's multiset: its classes and its exact count by the least divisor (lib23, every divisor)."""
import time, lib23
B, n = lib23.BRIEF23, lib23.NBRIEF
t0 = time.time()
print('n =', n, lib23.factor(n), 'elements:', len(B))
for p in lib23.factor(n): print('  classes modulo %d: %s' % (p, lib23.sizes(B, p)))
tot, byd = lib23.count(B, n, detail=True)
print('bad signings: %d of %d; by the least divisor: %s' % (tot, 2 ** len(B), byd))
print('seconds: %.1f' % (time.time() - t0))
