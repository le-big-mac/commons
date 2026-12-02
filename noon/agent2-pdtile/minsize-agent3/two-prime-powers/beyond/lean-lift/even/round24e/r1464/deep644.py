r"""R1464: a generator for the case that carries Lemma P, X of 3-split (6,4,4), near the named pair with 11896 pairs:
X_6 three pairs (split (2,2,2) at a random level, or (4,2), or not at all), D and D' four elements each (four equal
elements modulo 3^K, or two pairs split at a deeper level); modulo 5 the three pairs of X_6 mostly in three classes and
D, D' two and two in the two other classes (then X_6 u D and X_6 u D' are full groups (2,2,2,2,2) at 5), or other
places; Y three pairs split at a random level, or (3,3), (4,1,1), (4,2), in one class modulo 5 and 7 or split.
Then a short climb.  Every assertion of t_pairs24.check (fourth form) is made on each pair (X, Y).
usage: deep644.py SEED SECONDS"""
import sys, time, random
import t_pairs24
from t_pairs24 import crt, check, report
def main():
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}; t0 = time.time()
    MODS = [(4, 5), (5, 5), (4, 35), (3, 35), (3, 5), (4, 5)]
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** K * m
        L6 = rng.randint(2, K); b6 = 3 ** (L6 - 1); k6 = rng.random()
        r6 = [0, b6, 2 * b6] if k6 < 0.7 else ([0, 0, b6] if k6 < 0.85 else [0, 0, 0])
        def four(c):
            if rng.random() < 0.7 or K < 3: return [c] * 4
            g = 3 ** rng.randint(1, K - 1) * rng.choice([1, 2]); return [c, c, c + g, c + g]
        res = [r for r in r6 for _ in (0, 1)] + four(1) + four(2)
        cl = list(range(5)); rng.shuffle(cl); a, b, c, d, e = cl
        x5 = [a, a, b, b, c, c] if rng.random() < 0.8 else [rng.choice(cl) for _ in range(3) for _ in (0, 1)]
        def place():
            t = rng.random()
            if t < 0.6: return [d, d, e, e]
            if t < 0.75: return [d, d, d, d]
            if t < 0.85: return [a, a, d, d]
            return [rng.choice(cl) for _ in range(2) for _ in (0, 1)]
        d5 = place(); e5 = d5[:] if rng.random() < 0.6 else place()
        r5 = x5 + d5 + e5
        if m == 5: rmx = r5
        else:
            pal = rng.sample(range(7), rng.choice([1, 1, 2, 3])); rmx = [(21 * u + 15 * rng.choice(pal)) % 35 for u in r5]
            rmx = [rmx[i - i % 2] if rng.random() < 0.8 else rmx[i] for i in range(14)]          # mostly equal elements keep one residue
        X = [crt(r, 3 ** K, x, m) for r, x in zip(res, rmx)]
        LY = rng.randint(1, K); by = 3 ** (LY - 1); ky = rng.random()
        if ky < 0.7: yres = [0, 0, by, by, 2 * by, 2 * by]
        elif ky < 0.8 and LY < K: b2 = 3 ** rng.randint(LY, K - 1); yres = [0, b2, 2 * b2, by, by + b2, by + 2 * b2]
        elif ky < 0.9: yres = [0] * 4 + [by, 2 * by]
        else: yres = [0, 0, 0, 0, by, by]
        t = rng.random()
        if t < 0.5: ym = [rng.randrange(m)] * 6
        elif t < 0.75: u = [rng.randrange(m) for _ in range(3)]; ym = [u[i // 2] for i in range(6)]
        else: u, w = rng.randrange(m), rng.randrange(m); ym = [u, w] * 3
        Y = [crt(r, 3 ** K, x, m) for r, x in zip(yres, ym)]
        cnt, case = check(X, Y, n, stats)
        for step in range(10):
            if time.time() - t0 > secs: break
            X2, Y2 = X[:], Y[:]; r = rng.random()
            if r < 0.5:
                i = 2 * rng.randrange(7); new = (X[i] + (n // 3 ** rng.randint(1, K - 1)) * rng.choice([1, 2])) % n     # a pair of X moves at one level of 3 above the first
                X2[i] = X2[i + 1] = new
            elif r < 0.7:
                i = 2 * rng.randrange(7); new = (X[i] + 3 ** K * rng.randrange(1, m)) % n; X2[i] = X2[i + 1] = new      # a pair of X gets another residue modulo m
            elif r < 0.85:
                i = rng.randrange(6); Y2[i] = (Y[i] + 3 ** K * rng.randrange(1, m)) % n
            else:
                i = rng.randrange(6); Y2[i] = (Y[i] + (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])) % n
            c2, case2 = check(X2, Y2, n, stats)
            if c2 >= cnt: X, Y, cnt = X2, Y2, c2
    report(stats, time.time() - t0)
if __name__ == '__main__': main()
