"""Role T23: the brief's multiset, counted exactly by lib23 (all 256 divisors), with the count by the least divisor."""
import time, sys
import lib23
B = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
n = 111546435
if len(sys.argv) > 1: n = int(sys.argv[1]); B = [b % n for b in B]
t = time.time()
tot, byd = lib23.count(B, n, detail=True)
print('n =', n, 'elements', len(B), 'bad signings', tot, 'by least divisor', byd)
for p in lib23.factor(n): print('classes modulo', p, lib23.sizes(B, p))
print('seconds %.1f' % (time.time() - t))
