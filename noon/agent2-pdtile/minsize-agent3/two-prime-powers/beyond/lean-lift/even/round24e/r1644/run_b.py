"""Role R1644, test run (b): built multisets of twenty-four elements with first split (16,4,4) under each of the
thirteen heavy lists, for sampled placements of the two classes of four (the placement with the largest F, random
placements with A and A' both heavy, random placements with one of them not heavy); every statement is ASSERTED by
cnt1644.analyse.  The 3-part of the elements is the best multiset's (modulo 243); the residues modulo 7 are the best
multiset's ('best') or random single residues ('rand').
usage: run_b.py seed"""
import sys, random
import cnt1644, arith1644 as ar
seed = int(sys.argv[1]); rnd = random.Random(seed)
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C3 = [x % 243 for x in X for _ in (0, 1)]; C7 = [x % 7 for x in X for _ in (0, 1)]
Y3 = 3646 % 243; Z3 = 8021 % 243
def build(s, y, z, seven, perm=True):
    c = [st - yt - zt for st, yt, zt in zip(s, y, z)]
    c5 = [t for t in range(5) for _ in range(c[t])]
    if perm: rnd.shuffle(c5)
    y5 = [t for t in range(5) for _ in range(y[t])]; z5 = [t for t in range(5) for _ in range(z[t])]
    if seven == 'best': c7, y7, z7 = C7, [6] * 4, [6] * 4
    else: c7 = [rnd.randrange(7) for _ in range(16)]; y7 = [rnd.randrange(7) for _ in range(4)]; z7 = [rnd.randrange(7) for _ in range(4)]
    mods = [243, 5, 7]
    return ([crt([a, b, d], mods) for a, b, d in zip(C3, c5, c7)], [crt([Y3, b, d], mods) for b, d in zip(y5, y7)], [crt([Z3, b, d], mods) for b, d in zip(z5, z7)])
n = 8505; ncase = 0; eqF = 0; bothcases = 0; mx = {}
for s in ar.lists:
    P = [(y, z) for y in ar.VEC for z in ar.VEC if all(yt + zt <= st for yt, zt, st in zip(y, z, s))]
    both = [p for p in P if ar.heavy20(s, p[0]) and ar.heavy20(s, p[1])]
    notb = [p for p in P if not (ar.heavy20(s, p[0]) and ar.heavy20(s, p[1]))]
    top = max(both, key=lambda p: ar.F(s, p[0], p[1]))
    pos = [p for p in both if ar.F(s, p[0], p[1]) > 0]
    cases = [(top, 'best', 'largest F'), (top, 'rand', 'largest F')] + [(rnd.choice(pos), rnd.choice(['best', 'rand']), 'both heavy') for _ in range(3)] + [(rnd.choice(notb), rnd.choice(['best', 'rand']), 'one not heavy') for _ in range(4)]
    for (y, z), seven, kind in cases:
        C, Y, Z = build(s, y, z, seven)
        r = cnt1644.analyse(n, C, Y, Z, '%s y=%s z=%s seven=%s (%s)' % (str(s).replace(' ', ''), y, z, seven, kind), verbose=False)
        ncase += 1
        line = '%s y=%s z=%s 7:%s %s: outside sum 0 %d = %d + %d + %d + %d; S\' outside N\' %d <= %d (%s)' % (str(s).replace(' ', ''), ''.join(map(str, y)), ''.join(map(str, z)), seven, kind, r['outside'], r['E'], r['S'], r['IIIo'], r['Np'], r['S'], r['sbound'], r['kind'])
        if 'F' in r:
            bothcases += 1; eqF += (r['S_PP'] == r['F'])
            line += '; pure on both sides %d, F %d; with eta in E(A) %d; other %d' % (r['S_PP'], r['F'], r['S_E'], r['S_other'])
        else:
            line += '; ' + '; '.join('P5(%s) outside F_0 %d <= K %d' % (t, r['P5' + t], r['K' + t]) for t in ('A', 'A2') if 'P5' + t in r) + '; |N\'(A)| %d, |N\'(A\')| %d' % (r['NpA'], r['NpA2'])
        line += '; |Z(C)| %d <= %d; bound of the placement %d' % (r['ZC'], r['zc'], r['listbound'])
        print(line, flush=True)
        key = (s, r['kind']); mx[key] = max(mx.get(key, 0), r['S'])
print('run (b), seed %d: %d multisets, every assertion passed; of %d with A and A\' both heavy, %d have "pure on both sides" equal to F' % (seed, ncase, bothcases, eqF))
for s in ar.lists:
    print('   %s: largest S\' outside N\' met: both heavy %d, one not heavy %d' % (str(s).replace(' ', ''), mx.get((s, 'both'), -1), mx.get((s, 'one not heavy'), -1)))
