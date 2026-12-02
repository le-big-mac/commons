"""Role R888.  From below: the multiset D0 (walk24.py) with a SECOND level of 7.  D0 on Z_99225 = Z_(81 * 25 * 49), every
class modulo 7 in one class modulo 49 at the start; a move changes the second digit of 7 of ONE element, or of the two
elements of a pair (x -> x + 14175 t, which keeps x modulo 81, 25 and 7).  Counts inside the walk by shapes/fastmulti2.Counter
(at least the true number); a move is kept if the count does not fall; the start is recounted exactly (exactmulti), and
the end if it is above the start.   usage: walk24f.py seconds seed"""
import sys, time, random
from walk24 import D0, crt, exact, fastmulti2
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    n = 81 * 25 * 49; B = []
    for r in D0: B += [crt(r, (81, 25, 49))] * 2
    assert all(b % 49 < 7 for b in B)
    C = fastmulti2.Counter(n); cur = C.count(B); tot, first = exact(B, n); START = tot
    print(f'walk F on Z_{n}: start {sorted(B)}; fast count {cur}, exact {tot}; least divisors {sorted(first.items())}', flush=True); assert tot == cur == 3190822
    best = cur; bestB = list(B); steps = 0; kept = 0; ties = 0; hist = {}
    while time.time() - t0 < secs:
        i = rng.randrange(24); old = B[i]; idx = [i]
        if rng.random() < 0.5: idx = [q for q in range(24) if B[q] == old][:2]
        new = (old + 14175 * rng.randrange(1, 7)) % n; assert new % 14175 == old % 14175
        for q in idx: B[q] = new
        val = C.count(B); steps += 1; hist[val - START] = hist.get(val - START, 0) + 1
        if val >= cur:
            if val > cur: kept += 1
            else: ties += 1
            cur = val
            if cur > best: best = cur; bestB = list(B)
        else:
            for q in idx: B[q] = old
    top = sorted(hist.items(), reverse=True)[:8]
    print(f'walk F: seed {seed}, {steps} counts in {round(time.time() - t0)} s; moves that raised the count {kept}, moves that left it equal {ties}; largest count met {best} (start {START}); the counts of the moves tried, against the start, largest first (difference, how often): {top}')
    if best > START:
        tot, first = exact(bestB, n); print(f'   END above the start, exact recount {tot} (fast count {best}): {sorted(bestB)}; least divisors {sorted(first.items())}')
    else: print('   nothing above the start')
