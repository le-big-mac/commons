# Referee's second row test: small moduli and classes with one main value, single elements, cosets of order 3:
# made to put signings into II of the rows with a single element or of mixed parity ((R5), (R6)) and into III of the rows with odd classes.
import sys, time, random
from cnt import *
import t_rows
from t_rows import check, row, parts, table, FAILS, ppfac, crt, STAT
def gen2(n, sp, rng):
    qs = ppfac(n); q3 = qs[0][1]; k3 = v3(n)
    res = rng.sample(range(3), len(sp)); B = []
    others = [q for p, q in qs if p != 3]
    mode = rng.choice(['main', 'main', 'tree', 'mix'])
    common = {q: rng.randrange(q) for q in others}
    for r, k in zip(res, sp):
        top = q3 // 3
        def val(x3=None, same=None):
            x3 = (r + 3*rng.randrange(top)) % q3 if x3 is None else x3
            return crt([(q3, x3)] + [(q, (same or {}).get(q, rng.randrange(q))) for q in others])
        if mode == 'main' or (mode == 'mix' and rng.random() < 0.5):
            # one main value, the rest single elements that differ from it at ONE prime (so that full groups (k-4,1,1,1,1) and the like occur)
            m3 = (r + 3*rng.randrange(top)) % q3; main = {q: (common[q] if rng.random() < 0.8 else rng.randrange(q)) for q in others}
            nsingle = rng.choice([0, 0, 1, 2, 4, 4, 6]) if k > 1 else 0
            nsingle = min(nsingle, k - 1) if k > 1 else 0
            cl = [crt([(q3, m3)] + [(q, main[q]) for q in others])]*(k - nsingle)
            q = rng.choice(others) if others else None
            vals = [x for x in range(q) if x != main[q]] if q else []
            rng.shuffle(vals)
            for i in range(nsingle):
                if q and rng.random() < 0.85:
                    d = dict(main); d[q] = vals[i % len(vals)]
                    cl.append(crt([(q3, m3)] + [(qq, d[qq]) for qq in others]))
                else:
                    cl.append(crt([(q3, (r + 3*rng.randrange(top)) % q3)] + [(qq, main[qq]) for qq in others]))
        else:
            # a tree: few digits of 3, cosets of order 3 kept whole with probability 1/2
            pal3 = rng.sample(range(top), rng.randint(1, min(top, 3)))
            main = {q: common[q] for q in others}
            cl = []
            while len(cl) < k:
                x3 = (r + 3*rng.choice(pal3)) % q3
                v = crt([(q3, x3)] + [(q, main[q] if rng.random() < 0.85 else rng.randrange(q)) for q in others])
                left = k - len(cl)
                if left >= 3 and k3 >= 2 and rng.random() < 0.4:
                    step = n // 3**rng.randint(1, k3 - 1) if k3 >= 2 else 0
                    cl += [v, (v + step) % n, (v + 2*step) % n]        # a coset of order 3 inside the class modulo 3 (step divisible by 3)
                elif left >= 2 and rng.random() < 0.6: cl += [v, v]
                else: cl.append(v)
        B += cl[:k]
    return B
if __name__ == '__main__':
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); mods = [int(x) for x in sys.argv[3:]]
    rng = random.Random(seed); t0 = time.time(); nwrong = 0
    while time.time() - t0 < secs:
        for sp in parts:
            n = rng.choice(mods)
            B = gen2(n, sp, rng)
            assert len(B) == 22
            r = check(B, n)
            if r['split'] != sp: nwrong += 1
            if time.time() - t0 > secs: break
    print('rows2: seed', seed, 'moduli', mods, 'seconds %.0f' % (time.time() - t0), '; multisets whose first split is not the one aimed at (counted under their own):', nwrong)
    table()
    print('FAILURES:', len(FAILS))
