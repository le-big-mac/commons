"""agent3, 30 November 2026.  Times annealpairs.py's exact recount on the picture's twenty-four marks (one hour marked six times and nine
pairs, on Z_2835; the picture's data has 800845/4194304, that is 3203380 of 16777216)."""
import sys, time
sys.argv = ['annealpairs.py', '12', '1', '0', '0', '0', 'free', '2835']
src = open('annealpairs.py').read().split("t0 = time.time(); best = {}; record = 0")[0]
exec(src)
B = [0] * 6 + [x for x in (11, 87, 342, 873, 1584, 1591, 2178, 2817, 2829) for _ in (0, 1)]; assert len(B) == 24
t = time.time(); c = exact(B, 2835); print('the picture\'s twenty-four marks: %d bad signings of %d by exact() in %.0f s (the picture: 3203380)' % (c, 1 << 24, time.time() - t))
P = [0, 0, 0] + [11, 87, 342, 873, 1584, 1591, 2178, 2817, 2829]; t = time.time(); h = full(P, 2835); print('the search\'s own count: %d in %.1f s' % (cnt(h), time.time() - t))
