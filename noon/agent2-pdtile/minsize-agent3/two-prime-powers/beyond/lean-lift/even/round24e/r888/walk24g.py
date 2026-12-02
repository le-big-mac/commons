"""Role R888.  From below: D0 with 11 (d11.py: 3190830 on Z_155925 = Z_(81 * 25 * 7 * 11)) by moves of ONE element or of the
two elements of a pair: the residue modulo 25, modulo 7 or modulo 11 changes (not modulo 81; so the first split and the levels
of 3 stay).  Counts inside the walk by shapes/fastmulti2.Counter (at least the true number); a move is kept if the count does
not fall; the start is recounted exactly (exactmulti), and the end if it is above the start.   usage: walk24g.py seconds seed"""
import sys, time, random
from walk24 import exact, fastmulti2
START_B = [326, 326, 12152, 12152, 13290, 13290, 16525, 16525, 22275, 22275, 34435, 34435, 42285, 42285, 71280, 71280, 89830, 89830, 127928, 127928, 139420, 139420, 154604, 154604]
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
    n = 81 * 25 * 7 * 11; B = list(START_B)
    C = fastmulti2.Counter(n); cur = C.count(B); tot, first = exact(B, n); START = tot
    print(f'walk G on Z_{n}: start {sorted(B)}; fast count {cur}, exact {tot}; least divisors {sorted(first.items())}', flush=True); assert tot == cur == 3190830
    best = cur; bestB = list(B); steps = 0; kept = 0; ties = 0; hist = {}
    while time.time() - t0 < secs:
        i = rng.randrange(24); old = B[i]; idx = [i]
        if rng.random() < 0.5: idx = [q for q in range(24) if B[q] == old][:2]
        q = rng.choice((25, 7, 11)); m = n // q; new = (old + m * pow(m, -1, q) * rng.randrange(1, q)) % n
        assert new % 81 == old % 81 and new != old
        for j in idx: B[j] = new
        val = C.count(B); steps += 1; hist[val - START] = hist.get(val - START, 0) + 1
        if val >= cur:
            if val > cur: kept += 1
            else: ties += 1
            cur = val
            if cur > best: best = cur; bestB = list(B)
        else:
            for j in idx: B[j] = old
    top = sorted(hist.items(), reverse=True)[:8]
    print(f'walk G: seed {seed}, {steps} counts in {round(time.time() - t0)} s; moves that raised the count {kept}, moves that left it equal {ties}; largest count met {best} (start {START}); the counts of the moves tried, against the start, largest first (difference, how often): {top}')
    if best > START:
        tot, first = exact(bestB, n); print(f'   END above the start, exact recount {tot} (fast count {best}): {sorted(bestB)}; least divisors {sorted(first.items())}')
    else: print('   nothing above the start')
