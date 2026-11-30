# srchN2.py -- srchN.py with structured starts on two levels of 5 (made by awk)
# srchN.py -- a search of the referee's for a large N' of twenty elements OUTSIDE the five lists of H20 (Hypothesis H of
# R16a: at most 2106; T20's Lemma N20 (c): at most 2076; (b): 1904 and 1842 for (10,4,2,2,2) and (12,2,2,2,2)).
# Multisets of twenty elements on a modulus m prime to 3 (there N' is the set of all bad signings outside sum 0).
# Annealing on the test count (hc.py); every record outside the five lists is counted again exactly (rc20.py).
# usage: srchN.py SEED SECONDS MODULUS
import sys, time, random, math
from collections import Counter
import numpy as np
import rc20 as rc, hc, famtest, row20

H20 = set(famtest.H20)
def kind(B, m):
    fg = row20.one_full_group(B, m, 5) if m % 5 == 0 else None
    if fg is not None and fg[1] in H20: return fg[1]
    if fg is not None: return ('one full group', fg[1])
    return 'other'

def main():
    seed, secs, m = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    cnt = hc.Hc(m, rnd)
    mods = []
    for q in hc.prime_factors(m):
        x = 1
        while m % (x * q) == 0: x *= q
        mods.append(x)
    t0 = time.time()
    best_out = 0; best_by = Counter(); nc = 0; starts = 0; exact = {}
    def start():
        # a structured start: a size list at 5 (two levels if 25 | m), one at 7, small palettes elsewhere
        R = []
        if m % 25 == 0 and rnd.random() < 0.75:      # srchN2: a start with two levels of 5 from the lists of famtest.TWO
            r5, m5 = famtest.res5(rnd, rnd.choice(famtest.TWO), 0.85)
            cls7 = famtest.deal(rnd, rnd.choice(famtest.SEVEN[:9]), 0.85)
            return [[(r5[t] if x % 5 == 0 else (cls7[t] % x if x % 7 == 0 else 0)) for x in mods] for t in range(20)]
        l1 = rnd.choice([(10, 4, 2, 2, 2), (12, 2, 2, 2, 2), (18, 2), (16, 4), (10, 10), (8, 4, 4, 4), (6, 6, 4, 4), (14, 2, 2, 2), (5, 5, 4, 4, 2),
                         (10, 6, 2, 2), (8, 8, 2, 2), (4, 4, 4, 4, 2, 2)[:4] + (4,), (20,), (10, 4, 4, 2), (12, 4, 2, 2), (6, 4, 4, 4, 2), (4, 4, 4, 4, 4)])
        cls5 = famtest.deal(rnd, l1, 0.8)
        cls7 = famtest.deal(rnd, rnd.choice(famtest.SEVEN[:9]), 0.8)
        for t in range(20):
            r = []
            for x in mods:
                if x % 5 == 0: r.append((cls5[t] + 5 * rnd.choice([0, 1, 2, 3, 4])) % x if x > 5 else cls5[t])
                elif x % 7 == 0: r.append(cls7[t] % x)
                else: r.append(rnd.choice([0, 0, 0, 1, 2, 3]))
            R.append(r)
        # pairs: copy the higher digits of 5 inside pairs
        for t in range(0, 20, 2):
            if rnd.random() < 0.7: R[t + 1] = list(R[t]) if cls5[t] == cls5[t + 1] and cls7[t] == cls7[t + 1] else R[t + 1]
        return R
    def move(R):
        t = rnd.randrange(20); ci = rnd.randrange(len(mods))
        old = [(t, list(R[t]))]
        u = rnd.random()
        twins = [s for s in range(20) if s != t and R[s] == R[t]]
        if u < 0.5: new = R[rnd.randrange(20)][ci]
        elif u < 0.6:
            R[t] = list(R[rnd.randrange(20)]); return old
        else: new = rnd.randrange(mods[ci])
        R[t][ci] = new
        if twins and rnd.random() < 0.7:
            s = twins[0]; old.append((s, list(R[s]))); R[s][ci] = new
        return old
    def toB(R): return [famtest.crt(r, mods) for r in R]
    while time.time() - t0 < secs:
        R = start(); starts += 1
        B = toB(R); k = kind(B, m)
        tries = 0
        while k in H20 and tries < 50:
            R = start(); B = toB(R); k = kind(B, m); tries += 1
        cur = cnt.count(B); nc += 1
        steps = 4000
        for it in range(steps):
            if time.time() - t0 > secs: break
            T = 60.0 * (1 - it / steps) ** 2 + 2.0
            old = move(R)
            B = toB(R); k = kind(B, m)
            if k in H20:                       # stay outside the five lists
                for (s, r) in old: R[s] = r
                continue
            c = cnt.count(B); nc += 1
            if c >= cur or rnd.random() < math.exp((c - cur) / T):
                cur = c
                kk = k if k == 'other' else k[1]
                if c > best_by[kk]: best_by[kk] = c
                if c > best_out or c > 1904:
                    key = tuple(sorted(B))
                    if key not in exact:
                        ex = rc.count_all(list(key), m)[0] - 184756
                        exact[key] = ex
                        five = row20.split_p(list(key), m, 5)
                        s5 = tuple(sorted((len(v) for v in five[1].values()), reverse=True)) if five[0] else ()
                        flag = "ABOVE 2106 !!!" if ex > 2106 else ("above 2076 !" if ex > 2076 else "record")
                        if c > best_out:
                            print("%s outside the five lists: test %d, EXACT |N'| = %d on Z_%d: %s ; kind %s ; classes at the first level of 5 that splits: level %s sizes %s ; %.0f s"
                                  % (flag, c, ex, m, list(key), k, five[0], s5, time.time() - t0), flush=True)
                    if c > best_out: best_out = c
            else:
                for (s, r) in old: R[s] = r
    ex_vals = sorted(set(exact.values()), reverse=True)
    print("END seed %d Z_%d: %d starts, %d test counts, %.0f seconds; largest test count outside the five lists: %d; by kind: %s; exact recounts: %d, largest exact values: %s"
          % (seed, m, starts, nc, time.time() - t0, best_out, dict(best_by), len(exact), ex_vals[:6]))
main()
