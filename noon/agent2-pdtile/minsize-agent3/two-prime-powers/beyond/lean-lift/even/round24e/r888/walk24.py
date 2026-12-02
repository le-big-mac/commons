"""Role R888.  From below: the row (8,8,8) with SINGLE elements and second levels of 5 and of 7.  Walks by moves of ONE element
(so pairs break; in mode D also of the two elements of a pair), the first split (8,8,8) held (an element keeps its residue modulo 3):
  A  from the plan's best of the row (twelve pairs on Z_8505: 3189390), on Z_8505: the element goes to any residue;
  B  the same multiset on Z_297675 = Z_(3^5 * 25 * 49): only the SECOND digits of 5 and of 7 move (x = b + 8505 t, t in Z_35);
     start: every class modulo 5 in one class modulo 25, every class modulo 7 in one class modulo 49;
  C  the same on Z_297675: the element goes to any residue;
  D  from a multiset built here on Z_14175 = Z_(81 * 25 * 7): the 3-tree of the plan's best (classes (4,2,2) at the levels
     2, 3, 4), but (16,2,2,2,2) at 5 with one class of eight the four classes of two, the class of sixteen (4,4,4,2,2)
     modulo 25, and (4,4,4,4,4,2,2) at 7; the moves change the residue modulo 25 or modulo 7 (not modulo 81).
Counts inside the walks by shapes/fastmulti2.Counter (a test modulo one prime: at least the true number); a move is kept if the
count does not fall.  The start and the END (if above the start) are recounted exactly (twenty-four/exactmulti.count_multi).
usage: walk24.py A|B|C|D seconds seed"""
import sys, time, random, os
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shapes'); sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import fastmulti2, exactmulti
P = [729, 1216, 1460, 2673, 2683, 3646, 3647, 4889, 4916, 5352, 5608, 8265]
B0 = sorted(P + P)
def exact(B, n):
    items = {}
    for b in B: items[b % n] = items.get(b % n, 0) + 1
    return exactmulti.count_multi(sorted(items.items()), n)
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
# the start of mode D: twelve pairs (residue modulo 81, modulo 25, modulo 7)
D0 = [(0, 0, 1), (0, 5, 6), (3, 10, 5), (6, 15, 4),          # X_1: digits 0, 1, 2, 3 of 25
      (1, 0, 5), (1, 5, 6), (10, 10, 2), (19, 20, 1),        # X_2: digits 0, 1, 2, 4
      (2, 1, 4), (2, 2, 0), (29, 3, 3), (56, 4, 2)]          # X_3: the four classes of two modulo 5
if __name__ == '__main__':
    mode = sys.argv[1]; secs = float(sys.argv[2]); seed = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    if mode == 'A':
        n = 8505; B = list(B0)
    elif mode in 'BC':
        n = 8505 * 35; B = []
        for b in B0:
            t = [t for t in range(35) if (b + 8505 * t) % 25 == b % 5 and (b + 8505 * t) % 49 == b % 7]; assert len(t) == 1
            B.append(b + 8505 * t[0])
    else:
        n = 81 * 25 * 7; B = []
        for r in D0: B += [crt(r, (81, 25, 7))] * 2
        if len(sys.argv) > 4: B = [int(x) for x in sys.argv[4].split(',')]
    C = fastmulti2.Counter(n); cur = C.count(B); tot, first = exact(B, n); START = tot
    print(f'walk {mode} on Z_{n}: start {sorted(B)}; fast count {cur}, exact {tot}; least divisors {sorted(first.items())}', flush=True); assert tot == cur
    if mode in 'ABC': assert tot == 3189390
    best = cur; bestB = list(B); steps = 0; kept = 0; ties = 0; hist = {}
    while time.time() - t0 < secs:
        i = rng.randrange(24); old = B[i]; idx = [i]
        if mode == 'B': new = (old + 8505 * rng.randrange(1, 35)) % n
        elif mode == 'D':
            if rng.random() < 0.5: idx = [q for q in range(24) if B[q] == old][:2]         # the pair (two equal elements) moves
            if rng.random() < 0.5: new = (old + 81 * 7 * pow(81 * 7, -1, 25) * rng.randrange(1, 25)) % n
            else: new = (old + 81 * 25 * pow(81 * 25, -1, 7) * rng.randrange(1, 7)) % n
            assert new % 81 == old % 81
        else:
            r = rng.random()
            if r < 0.5: new = (old + 3 * rng.randrange(1, n // 3)) % n
            else:                                    # change one prime's part only
                q = rng.choice([q for q in (243, 5, 7, 25, 49) if n % q == 0 and (q != 5 or n % 25) and (q != 7 or n % 49)]); m = n // q
                step = m * rng.randrange(1, q)
                if q == 243: step *= 3
                new = (old + step) % n
        if new == old or new % 3 != old % 3: continue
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
    print(f'walk {mode}: seed {seed}, {steps} counts in {round(time.time() - t0)} s; moves that raised the count {kept}, moves that left it equal {ties}; largest count met {best} (start {START}); the counts of the moves tried, against the start, largest first (difference, how often): {top}')
    if best > START:
        tot, first = exact(bestB, n); print(f'   END above the start, exact recount {tot} (fast count {best}): {sorted(bestB)}; least divisors {sorted(first.items())}')
        print('   END ' + ','.join(str(x) for x in sorted(bestB)))
    else: print('   nothing above the start')
