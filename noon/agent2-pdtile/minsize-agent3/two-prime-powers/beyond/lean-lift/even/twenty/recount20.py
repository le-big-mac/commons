"""agent3, 30 November 2026.  My own recount of the multisets that section 36 names for the first splits of twenty elements,
with the counter of shape20.py (pairs counter: rows in {-1,0,1}^10 with multiplicity 2^zeros; vanishing TESTED modulo two
primes = 1 mod n; so these are tests with that counter, not counts from the definition), and a check that the two
multisets with 218728 are not one multiset up to a change of variable x -> a*x + c.
usage: recount20.py   (runs shape20.py on each multiset and prints its lines)"""
import math, subprocess, sys
NAMED = [
 ('the record, first split (16, 2, 2): 219190', 2835, [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]),
 ('(8, 6, 6), built by the referee of the text on (8, 8, 4): 218824', 14175, [1435, 1940, 5004, 5125, 7070, 8150, 8151, 9678, 10705, 11877]),
 ('(10, 6, 4), the multiset of the text on (10, 6, 4): 218728', 14175, [891, 1299, 1302, 3160, 3573, 4149, 6320, 7750, 9505, 14015]),
 ('(10, 6, 4), built by the referee of the text on (8, 8, 4): 218728', 14175, [656, 777, 1061, 7321, 7503, 7779, 8100, 9076, 9327, 9616]),
 ('(12, 4, 4), from my search with the first split held: 218722', 2835, [591, 643, 684, 1176, 1227, 1275, 1467, 1973, 1973, 2533]),
 ('(8, 8, 4), built by the author of the text on (8, 8, 4): 218212', 4725, [135, 650, 1351, 1627, 1678, 1729, 2655, 3350, 3690, 4320]),
]
for name, n, pairs in NAMED:
    print('==', name, '| pairs at', pairs, 'on Z_%d' % n, flush=True)
    r = subprocess.run([sys.executable, '-B', 'shape20.py', '%d:%s' % (n, ','.join(map(str, pairs)))], capture_output=True, text=True)
    print(r.stdout.rstrip()); 
    if r.returncode: print('exit', r.returncode, r.stderr[-400:])
n = 14175; A = sorted(NAMED[2][2]); B = sorted(NAMED[3][2]); SB = set(B); found = []
for a in range(1, n):
    if math.gcd(a, n) != 1: continue
    for b in B:
        c = (b - a * A[0]) % n
        if all((a * x + c) % n in SB for x in A): found.append((a, c))
print('== maps x -> a*x + c of Z_14175, a prime to 14175, that take the pairs of the first multiset with 218728 onto those of the second:', len(found), found[:3])
