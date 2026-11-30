# Copy B: O21's Lemma S21 row by row against exact counts on Z_315 (split level 1; III at the divisors with 9),
# with my counter fb_count.py (cyclotomic reduction).  usage: fb_rows_test.py SEED SECONDS
# ASSERTS in every multiset: |N| <= 62838; |III| <= column III; |II| <= column II (three classes) or II inside N
# (at most two classes); count <= the row; F_0 empty.
import sys, time, random
from math import comb
import numpy as np
import fb_count as fc
def table(NUP18=544, B18=57604, NB=62838):
    nu = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
    nup = dict(zip(range(2, 20, 2), [0, 0, 0, 0, 2, 8, 34, 136, NUP18]))
    for r in nup:
        nu[r] = comb(r, r // 2) + nup[r]
    b = dict(zip(range(1, 20), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, B18, 65526]))
    out = {}
    for a in range(21, 0, -1):
        for bb in range(min(a, 21 - a), -1, -1):
            c = 21 - a - bb
            if c > bb:
                continue
            s = tuple(x for x in (a, bb, c) if x > 0)
            if s == (19, 1, 1):
                continue
            if len(s) == 1 or (len(s) == 2 and s[1] == 1):
                II, III = 0, 0
            elif len(s) == 2:
                II, III = 0, b[s[0]] * b[s[1]]
            elif c == 1:
                II, III = 2 * (nu[a + 1] // 2) * (nu[bb + 1] // 2), 0
            else:
                III = b[a] * b[bb] * b[c]
                odd = [x for x in s if x % 2]
                if len(odd) == 1:
                    o = odd[0]; ev = list(s); ev.remove(o)
                    II = min(nu[ev[0] + o] * 2 ** ev[1], nu[ev[1] + o] * 2 ** ev[0])
                else:
                    M = sum(comb(a, (a + t) // 2) * comb(bb, (bb + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
                    II = M + nup[a + bb] * 2 ** c + nup[a + c] * 2 ** bb + nup[bb + c] * 2 ** a
            out[s] = (II, III, NB + II + III)
    return out
def build(split, rng):
    n = 315
    pool5 = [rng.randrange(5) for _ in range(rng.choice([1, 2, 2, 3, 5]))]
    pool7 = [rng.randrange(7) for _ in range(rng.choice([1, 2, 2, 3, 7]))]
    B = []
    for t, k in enumerate(split):
        # the class of residue t modulo 3 splits modulo 9 in a random way
        kind = rng.choice(["one", "single", "half", "three"])
        for i in range(k):
            if kind == "one": j = 0
            elif kind == "single": j = 0 if i < k - 2 else (1 if i == k - 2 else 2)
            elif kind == "half": j = i % 2
            else: j = i % 3
            r9 = t + 3 * j
            r5 = rng.choice(pool5); r7 = rng.choice(pool7)
            x = [v for v in range(n) if v % 9 == r9 and v % 5 == r5 and v % 7 == r7][0]
            B.append(x)
    return B, n
if __name__ == "__main__":
    seed = int(sys.argv[1]); secs = float(sys.argv[2])
    rng = random.Random(seed); t0 = time.time()
    tab = table()
    first = [(15, 3, 3), (17, 3, 1), (13, 5, 3), (11, 7, 3), (9, 9, 3), (19, 2), (18, 3), (17, 2, 2), (16, 5), (11, 5, 5), (7, 7, 7)]
    order = first + [s for s in tab if s not in first]
    met = {}; n_done = 0; ratio = {"II": (0, None), "III": (0, None), "row": (0, None)}
    rnd = 0
    while time.time() - t0 < secs:
        for s in order:
            if time.time() - t0 >= secs:
                break
            B, n = build(s, rng)
            sizes = tuple(sorted((sum(1 for x in B if x % 3 == r) for r in range(3)), reverse=True))
            sizes = tuple(v for v in sizes if v > 0)
            assert sizes == s, (sizes, s)
            r = fc.analyse(B, n, j0=1)
            II, III, row = tab[s]
            assert r["F0"] == 0
            assert r["N"] <= 62838, (s, B, r)
            assert r["III"] <= III, (s, B, r)
            if len(s) <= 2:
                assert r["IIoutN"] == 0, (s, B, r)
            else:
                assert r["II"] <= II, (s, B, r)
            assert r["bad"] <= row, (s, B, r)
            met[s] = met.get(s, 0) + 1; n_done += 1
            for key, val, bound in (("II", r["II"] if len(s) > 2 else 0, II), ("III", r["III"], III), ("row", r["bad"], row)):
                if bound and val / bound > ratio[key][0]:
                    ratio[key] = (round(val / bound, 4), (s, val, bound))
        rnd += 1
    print("seed", seed, ": multisets of twenty-one elements on Z_315 counted exactly:", n_done, "; rows met:", len(met), "of", len(tab),
          "; times per row: least", min(met.values()) if len(met) == len(tab) else 0, "most", max(met.values()))
    print("largest quotients met (value by bound, with the row, the value, the bound):", ratio)
    print("rows not met:", [s for s in tab if s not in met])
    print("no assertion failed")
