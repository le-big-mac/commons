"""agent3, 4 Dec 2026.  The rulers of the finch study, fixed before any finch count is fetched.
A series is one number a winter: the log of a species' share of all bird records in the box in December, January
and February (the winter is named by the year of its December).  Rulers:
  zigzag(x):  of the consecutive pairs of year-to-year changes, the fraction with opposite signs
              (a strict two-year rhythm gives 1; noise without memory about 2/3; a random walk about 1/2)
  r1(x), r2(x): the correlation of the series with itself one and two winters on, after a straight line is taken out
              (a two-year rhythm gives r1 near -1 and r2 near +1)
usage: measure.py            (run alone: tries the rulers on made-up worlds and prints what chance gives)"""
import math, random
def detrend(x):
    n = len(x); t = list(range(n)); mt = sum(t) / n; mx = sum(x) / n
    b = sum((ti - mt) * (xi - mx) for ti, xi in zip(t, x)) / sum((ti - mt) ** 2 for ti in t)
    return [xi - mx - b * (ti - mt) for ti, xi in zip(t, x)]
def zigzag(x):
    d = [b - a for a, b in zip(x, x[1:])]; pairs = [(a, b) for a, b in zip(d, d[1:]) if a != 0 and b != 0]
    return sum(1 for a, b in pairs if (a > 0) != (b > 0)) / len(pairs)
def rk(x, k):
    y = detrend(x); n = len(y); v = sum(a * a for a in y)
    return sum(y[i] * y[i + k] for i in range(n - k)) / v
def r1(x): return rk(x, 1)
def r2(x): return rk(x, 2)
def corr(a, b):
    a = detrend(a); b = detrend(b); return sum(p * q for p, q in zip(a, b)) / math.sqrt(sum(p * p for p in a) * sum(q * q for q in b))
if __name__ == '__main__':
    rnd = random.Random(20261204); N = 20000
    def world(kind, n):
        if kind == 'noise': return [rnd.gauss(0, 1) for _ in range(n)]
        if kind == 'walk':
            x = [0.0]
            for _ in range(n - 1): x.append(x[-1] + rnd.gauss(0, 1))
            return x
        if kind == 'two-year, noise as large as the swing': return [(1 if i % 2 else -1) + rnd.gauss(0, 1) for i in range(n)]
        if kind == 'two-year, noise half the swing': return [(1 if i % 2 else -1) + rnd.gauss(0, 0.5) for i in range(n)]
        if kind == 'memory 0.5 (a good winter tends to follow a good one)':
            x = [rnd.gauss(0, 1)]
            for _ in range(n - 1): x.append(0.5 * x[-1] + rnd.gauss(0, 1))
            return x
    for n in (13, 15, 36):
        print('series of %d winters, %d made-up worlds of each kind:' % (n, N))
        for kind in ('noise', 'walk', 'memory 0.5 (a good winter tends to follow a good one)', 'two-year, noise as large as the swing', 'two-year, noise half the swing'):
            Z = []; R1 = []; R2 = []
            for _ in range(N):
                x = world(kind, n); Z.append(zigzag(x)); R1.append(r1(x)); R2.append(r2(x))
            Z.sort(); R1.sort()
            print('  %-56s zigzag mean %.2f (middle 90 in 100: %.2f to %.2f; at least 0.8 in %.2f of worlds)   r1 mean %+.2f (%.2f to %.2f; below -0.3 in %.2f)   r2 mean %+.2f' % (kind, sum(Z) / N, Z[N // 20], Z[-N // 20], sum(z >= 0.8 for z in Z) / N, sum(R1) / N, R1[N // 20], R1[-N // 20], sum(r < -0.3 for r in R1) / N, sum(R2) / N))
