"""Role R1644, test run (e): built multisets on Z_4725 = Z_(27*25*7) and Z_42525 under each of the thirteen heavy lists
with a SECOND level of 5 inside the classes (cyclic digits 0,1,2,3,4,0,... inside a class, or random digits, or a
class of five to twelve elements laid as (1^5), (2,2,2,2,2), (4,2,2,2,2) with the rest equal), random placements of the
two classes of four, random or 'best' residues modulo 7, and random or 'best' 3-parts.  Every statement is ASSERTED by
cnt1644.analyse (among them: N'(A) outside Pure and E within T20's numbers; P5(A) outside F_0 at most K(a)).
usage: run_e.py seed"""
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
ncase = 0; mxS = {}; mxrest = 0; mxp5 = 0; nexc = 0
for s in ar.lists:
    P = [(y, z) for y in ar.VEC for z in ar.VEC if all(yt + zt <= st for yt, zt, st in zip(y, z, s))]
    for rep in range(5):
        y, z = rnd.choice(P)
        cls = [t for t in range(5) for _ in range(s[t] - y[t] - z[t])] + [t for t in range(5) for _ in range(y[t])] + [t for t in range(5) for _ in range(z[t])]
        order = list(range(16)); rnd.shuffle(order)
        cls = [cls[k] for k in order] + cls[16:]
        mode = rnd.choice(['cyclic', 'random', 'laid'])
        dig = [0] * 24
        for t in range(5):
            members = [k for k in range(24) if cls[k] == t]; rnd.shuffle(members)
            if mode == 'cyclic': d = [j % 5 for j in range(len(members))]
            elif mode == 'random': d = [rnd.randrange(5) for _ in members]
            else:
                m = len(members)
                if m >= 12: d = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * (m - 12)
                elif m >= 10: d = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4] + [0] * (m - 10)
                elif m >= 5: d = [0, 1, 2, 3, 4] + [rnd.choice([0, 0, 1])] * (m - 5)
                else: d = [0] * m
            for k, dd in zip(members, d): dig[k] = dd
        three = rnd.choice(['best', 'rand'])
        if three == 'best': r3 = C3 + [Y3] * 4 + [Z3] * 4; m3 = 243
        else: r3 = [3 * rnd.randrange(9) for _ in range(16)] + [1 + 3 * rnd.randrange(9) for _ in range(4)] + [2 + 3 * rnd.randrange(9) for _ in range(4)]; m3 = 27
        seven = rnd.choice(['best', 'rand'])
        r7 = (C7 + [6] * 8) if seven == 'best' else [rnd.randrange(7) for _ in range(24)]
        mods = [m3, 25, 7]; n = m3 * 25 * 7
        B = [crt([r3[k], cls[k] + 5 * dig[k], r7[k]], mods) for k in range(24)]
        r = cnt1644.analyse(n, B[:16], B[16:20], B[20:], 'e', verbose=False)
        ncase += 1
        line = '%s y=%s z=%s 25:%s 3:%s 7:%s: outside sum 0 %d = %d + %d + %d + %d; S\' outside N\' %d <= %d (%s); first bad at 3^j0*e: %s' % (str(s).replace(' ', ''), ''.join(map(str, y)), ''.join(map(str, z)), mode, three, seven, r['outside'], r['E'], r['S'], r['IIIo'], r['Np'], r['S'], r['sbound'], r['kind'], {d: c for d, c in r['firstII'].items() if d > 3 ** 1})
        for t in ('A', 'A2'):
            if 'rest' + t in r: line += '; N\'(%s) outside Pure and E %d' % (t, r['rest' + t]); mxrest = max(mxrest, r['rest' + t])
            if 'P5' + t in r: line += '; P5(%s) outside F_0 %d <= K %d' % (t, r['P5' + t], r['K' + t]); mxp5 = max(mxp5, r['P5' + t])
        if 'S_other' in r: line += '; pure on both sides %d (F %d), other %d' % (r['S_PP'], r['F'], r['S_other']); nexc += (r['S_other'] > 0)
        print(line, flush=True)
        mxS[(s, r['kind'])] = max(mxS.get((s, r['kind']), 0), r['S'])
print('run (e), seed %d: %d multisets, every assertion passed; largest |N\'(A) outside Pure and E| met: %d; largest |P5(A) outside F_0| met for an A that is not heavy: %d; multisets with "other" above 0: %d' % (seed, ncase, mxrest, mxp5, nexc))
