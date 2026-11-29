# Second look: Remark N14' (the four lowered numbers of case (C), |N_7x| <= 20, N_7c and N_7x not both, N' <= 22 if N_5 is empty)
# asserted beside all statements of Lemma N14 (rlib.check14, exact counts), on multisets built so that N_7x and N_11 can both occur,
# and followed by an annealing for N' beside an empty N_5.
# usage: second.py SEED SECONDS MODULI(comma)
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import check14, crt

T0 = time.time()
O6 = (1,) * 6
NEW = dict(rlib.BND7)
NEW[((1,) * 7, (7,))] = 12
NEW[((6,) + O6, (2,))] = 12
NEW[((6, 3, 1, 1, 1, 1, 1), ())] = 18
NEW[((8,) + O6, ())] = 20


def check22(B, n):
    tot, fails, info = check14(B, n)
    if info['n7x'] > NEW.get(info['st7x'], 0):
        fails.append(("number of Remark N14'", info['st7x'], info['n7x']))
    if info['n7x'] > 20:
        fails.append(('N7x > 20', info['n7x']))
    if info['n7c'] and info['n7x']:
        fails.append(('N7c and N7x both not empty',))
    if info['n5'] == 0 and tot > 22:
        fails.append(("N' > 22 with N5 empty", tot))
    return tot, fails, info


F7 = [(8,) + O6, (6, 3, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (2,) * 7, (7, 2, 1, 1, 1, 1, 1), (5, 3, 2, 1, 1, 1, 1)]
F5 = [(10, 1, 1, 1, 1), (10, 1, 1, 1, 1), (6, 5, 1, 1, 1), (8, 2, 2, 1, 1), (9, 2, 1, 1, 1), (6, 3, 3, 1, 1), (7, 4, 1, 1, 1), (6, 2, 2, 2, 2), (4, 4, 2, 2, 2)]


def start(rng, n):
    a, b = rlib.vp(n, 5), rlib.vp(n, 7)
    has11, has13 = n % 11 == 0, n % 13 == 0
    f5 = F5[int(rng.integers(0, len(F5)))]
    f7 = F7[int(rng.integers(0, len(F7)))]
    c5 = [t for t, s in enumerate(f5) for _ in range(s)]          # class of 5 of each element; the largest class first
    c7 = [t for t, s in enumerate(f7) for _ in range(s)]
    r = rng.random()
    if r < 0.3:
        c7 = [c7[j] for j in rng.permutation(14)]
    else:
        # aligned: the small classes of 5 (the last elements) go into one larger subclass of 7; the single elements of 7 into the first class of 5
        order = sorted(range(14), key=lambda j: (f7[c7[j]] == 1, -f7[c7[j]] if f7[c7[j]] <= 5 else 0, rng.random()))
        # elements of a subclass of four or five of 7 last
        big = [j for j in range(14) if f7[c7[j]] in (4, 5, 8)]
        rest = [j for j in range(14) if j not in big]
        rng.shuffle(rest)
        big.sort(key=lambda j: (f7[c7[j]] != 4, rng.random()))
        perm = rest + big[::-1]
        c7 = [c7[j] for j in perm]
        if r > 0.8:
            x, y = rng.integers(0, 14, size=2)
            c7[x], c7[y] = c7[y], c7[x]
    # classes of 11: the last four elements (the small classes of 5) in one class, the ten others apart; or random
    if has11:
        if rng.random() < 0.7:
            c11 = list(range(1, 11)) + [0] * 4
        else:
            pool = rng.integers(0, 11, size=int(rng.integers(1, 12)))
            c11 = [int(pool[int(rng.integers(0, len(pool)))]) for _ in range(14)]
    B = []
    for j in range(14):
        res = [c5[j] + 5 * (int(rng.integers(0, 5 ** (a - 1))) if a > 1 and rng.random() < 0.1 else 0),
               c7[j] + 7 * (int(rng.integers(0, 7 ** (b - 1))) if b > 1 and rng.random() < 0.1 else 0)]
        mods = [5 ** a, 7 ** b]
        if has11:
            res.append(c11[j]); mods.append(11)
        if has13:
            res.append(int(rng.integers(0, 13)) if rng.random() < 0.1 else 0); mods.append(13)
        B.append(crt(res, mods))
    return B


def main(seed, seconds, moduli):
    rng = np.random.default_rng(seed)
    count = fail = runs = 0
    best = {}
    hist = {}
    while time.time() - T0 < seconds:
        n = int(moduli[int(rng.integers(0, len(moduli)))])
        B = start(rng, n)
        fac = [q ** rlib.vp(n, q) for q in rlib.primes_of(n)]
        tot, fails, info = check22(sorted(B), n)
        runs += 1
        def score(tot, info):
            return tot if info['n5'] == 0 else tot - 100
        cur = score(tot, info)
        temp = 1.5
        for step in range(120):
            if step:
                C = list(B)
                for _ in range(1 if rng.random() < 0.7 else 2):
                    j = int(rng.integers(0, 14))
                    other = C[int(rng.integers(0, 14))]
                    q = fac[int(rng.integers(0, len(fac)))]
                    if rng.random() < 0.7:
                        C[j] = crt([other % q, C[j] % (n // q)], [q, n // q])        # the residue of another element modulo one prime power
                    else:
                        C[j] = crt([int(rng.integers(0, q)), C[j] % (n // q)], [q, n // q])
                tot, fails, info = check22(sorted(C), n)
                new = score(tot, info)
                if new >= cur or rng.random() < np.exp((new - cur) / temp):
                    B, cur = C, new
                temp = max(0.3, temp * 0.98)
            count += 1
            if fails:
                fail += 1
                print('FAILURE', n, sorted(B if not step else C), fails, flush=True)
            if info['n5'] == 0:
                hist[tot] = hist.get(tot, 0) + 1
                if tot > best.get(n, (-1,))[0]:
                    best[n] = (tot, sorted(B if not step else C), info['n7x'], info['n11'], info['n7c'])
            if time.time() - T0 > seconds:
                break
    print('second seed', seed, 'moduli', list(moduli), ': runs', runs, ', multisets counted exactly', count, ', failures', fail, ', seconds %.0f' % (time.time() - T0))
    print("   N' beside an empty N_5 (value: multisets):", sorted(hist.items()))
    for n in sorted(best):
        print("   Z_%d: largest N' beside an empty N_5: %d (N_7x %d, N_11 %d, N_7c %d) %s" % (n, best[n][0], best[n][2], best[n][3], best[n][4], best[n][1]))


if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')])
