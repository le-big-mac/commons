"""R1084: test of Lemma S1084 at level 1: multisets of twenty-two elements on Z_(3q), q prime to 3, with ten elements = 0,
eight = 1, four = 2 modulo 3 (there III is empty and Bad minus F_0 = E u S' u N').  Counted exactly over all signings by
t_row.analyse (the counter exactn.py), which ASSERTS |E| = 100800, the cover, |S_X| <= 2380, |S_Y| <= 1680,
|S_Z u D| <= 136, |N'(B)| <= 8206; here in addition ASSERTED: |S_X| <= 1848 (Lemma S1084+ in its sharper form, given Remark N14').
Families: 'named' (two built multisets: one for |S_Y| = 1680, one for |S_X| = 1792); 'vec' (the three classes laid over
the five classes modulo 5 by random vectors with mostly even entries; modulo 7 at random by pairs or all equal).
usage: t_s.py named | t_s.py vec seed seconds"""
import sys, random, time
import t_row


def crt3(a, b, c, q5=5, q7=7):
    for x in range(3 * q5 * q7):
        if x % 3 == a and x % q5 == b and x % q7 == c: return x


def show(tag, n, B, r):
    print('%s: Z_%d %s' % (tag, n, sorted(B)))
    print('   E %d, S\' %d = %d + %d + %d (S_X, S_Y, S_Z u D), N\' %d, III° %d; outside F_0 %d; in all %d' % (r['E'], r['S'], r['SX'], r['SY'], r['SZD'], r['Np'], r['IIIo'], r['out'], r['total']), flush=True)


def randvec(total, rng, even=True):
    v = [0] * 5
    step = 2 if even else 1
    for _ in range(total // step): v[rng.randrange(5) if rng.random() < 0.6 else rng.choice([0, 0, 1])] += step
    return v


if sys.argv[1] == 'named':
    # |S_Y| = 1680: X in one class c modulo 5, Z in the same class, Y two elements in each other class; on Z_15
    B = [next(x for x in range(15) if x % 3 == a and x % 5 == b) for a, b in [(0, 0)] * 10 + [(1, 1), (1, 1), (1, 2), (1, 2), (1, 3), (1, 3), (1, 4), (1, 4)] + [(2, 0)] * 4]
    r = t_row.analyse(15, B); show('built for S_Y (X and Z in one class modulo 5, Y two in each other class)', 15, B, r)
    assert r['SY'] == 1680
    # |S_X| = 1792: Y and Z in one class modulo 5, X as (4,2,2,2) over the other four; on Z_15
    B = [next(x for x in range(15) if x % 3 == a and x % 5 == b) for a, b in [(0, 1)] * 4 + [(0, 2)] * 2 + [(0, 3)] * 2 + [(0, 4)] * 2 + [(1, 0)] * 8 + [(2, 0)] * 4]
    r = t_row.analyse(15, B); show('built for S_X (Y and Z in one class modulo 5, X as (4,2,2,2) over the others)', 15, B, r)
    assert r['SX'] == 1792
    raise SystemExit
seed, secs = int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed); t0 = time.time(); cnt = 0; mx = {}
while time.time() - t0 < secs:
    with7 = rng.random() < 0.5
    n = 105 if with7 else 15
    ev = rng.random() < 0.85
    kX, kY, kZ = randvec(10, rng, ev), randvec(8, rng, ev), randvec(4, rng, ev)
    B = []
    for a, k in ((0, kX), (1, kY), (2, kZ)):
        for c in range(5):
            m = k[c]
            while m > 0:
                s = rng.randrange(7) if with7 else 0
                take = 2 if (m >= 2 and rng.random() < 0.9) else 1
                x = crt3(a, c, s) % n if with7 else next(x for x in range(15) if x % 3 == a and x % 5 == c)
                B += [x] * take; m -= take
    assert len(B) == 22
    r = t_row.analyse(n, B); cnt += 1
    assert r['SX'] <= 1848, ('S_X', n, B, r)
    for k in ('S', 'SX', 'SY', 'SZD', 'Np', 'SandN', 'out'):
        if r[k] > mx.get(k, (-1,))[0]: mx[k] = (r[k], n, sorted(B), dict(r))
print('family vec, seed %d: %d multisets of twenty-two elements at level 1 counted exactly, no assertion failed' % (seed, cnt))
for k in ('S', 'SX', 'SY', 'SZD', 'Np', 'SandN', 'out'):
    v, n, B, r = mx[k]
    show('largest %s met: %d' % (k, v), n, B, r)
print('%d s' % (time.time() - t0))
