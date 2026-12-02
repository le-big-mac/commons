"""Statement 7+ (a) on multisets A of twenty-two elements on moduli WITH 13 (and 11): at most 2 signings outside F_0
are bad at some e > 1 prime to 105.  Laid for the two forms: (2^11) at 11 (g = 11: twenty-two equal signs) and
(12,1^10) at 11 with ((10,1^12); 0) at 13 (g = 143), mixtures of the two and random ones.  usage: t12.py SEED SECONDS"""
import sys, time
import numpy as np
import refcount as rc

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
cnt = 0
stats = {}
while time.time() - t0 < secs:
    mode = ['k13', 'c11', 'mix', 'mix2', 'two11', 'rand', 'k13p', 'c11p'][cnt % 8]
    extra = [[], [5], [7], [5, 7], [3, 7]][int(rng.integers(5))]
    r11 = [int(x) for x in rng.integers(11, size=22)]
    r13 = [int(x) for x in rng.integers(13, size=22)]
    t = int(rng.integers(13))
    oth = [x for x in range(13) if x != t]
    if mode in ('k13', 'k13p', 'mix'):
        # twelve elements: one class modulo 11, twelve different residues modulo 13 other than t; ten: residue t modulo 13
        c0 = int(rng.integers(11))
        o11 = [x for x in range(11) if x != c0]
        r11 = [c0] * 12 + [int(x) for x in rng.permutation(o11)]
        r13 = [int(x) for x in rng.permutation(oth)] + [t] * 10
        if mode == 'k13p':     # one element moved
            k = int(rng.integers(22)); r11[k] = int(rng.integers(11)); r13[k] = int(rng.integers(13))
        if mode == 'mix':      # the structure of 13 kept, the residues modulo 11 laid as (2^11)
            r11 = [int(x) for x in rng.permutation([q for q in range(11) for _ in range(2)])]
    elif mode in ('c11', 'c11p', 'mix2'):
        r11 = [int(x) for x in rng.permutation([q for q in range(11) for _ in range(2)])]
        if mode == 'c11p':
            k = int(rng.integers(22)); r11[k] = int(rng.integers(11))
        if mode == 'mix2':     # (2^11) at 11 and ((10,1^12); 0) at 13, the ten on ten different classes of 11
            idx = [int(x) for x in rng.permutation(22)]
            ten = []
            seen = set()
            for k in idx:
                if r11[k] not in seen and len(ten) < 10:
                    ten.append(k); seen.add(r11[k])
            rest = [k for k in range(22) if k not in ten]
            for k in ten:
                r13[k] = t
            for k, v in zip(rest, rng.permutation(oth)):
                r13[k] = int(v)
    elif mode == 'two11':      # two groups (1^11), (1^11) at level 2 of 11 is not built (121 too large): (2^11) with equal pairs
        r11 = [q for q in range(11) for _ in range(2)]
        r13 = [int(rng.integers(13))] * 22
    mods = [11, 13] + extra
    res = [r11, r13] + [[int(x) for x in rng.integers(m, size=22)] if rng.integers(2) else [0] * 22 for m in extra]
    n = int(np.prod(mods))
    A = [rc.crt([x[k] for x in res], mods) for k in range(22)]
    F0 = rc.bad_bool(A, 1)
    g = np.zeros(1 << 22, bool)
    forms = {}
    for e in rc.divisors(n):
        if e > 1 and e % 3 and e % 5 and e % 7:
            b = rc.bad_bool(A, e) & ~F0
            if b.any():
                forms[e] = int(b.sum())
            g |= b
    ng = int(g.sum())
    assert ng <= 2, ('7+ (a) fails', ng, A, n)
    cnt += 1
    s = stats.setdefault(mode, dict(n=0, two=0, forms=set()))
    s['n'] += 1; s['two'] += int(ng == 2); s['forms'] |= set(forms)
    print('%s n=%d: signings outside F_0 bad at some e > 1 prime to 105: %d %s | A=%s' % (mode, n, ng, forms, A), flush=True)
for mode, s in sorted(stats.items()):
    print('SUMMARY %s: multisets %d; with 2 such signings: %d; divisors prime to 105 met: %s' % (mode, s['n'], s['two'], sorted(s['forms'])))
print('ALL ASSERTIONS HELD (Statement 7+ (a)) on %d multisets of twenty-two elements on moduli with 11 and 13; %.0f s' % (cnt, time.time() - t0))
