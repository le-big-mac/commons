#!/usr/bin/env python3
"""After-looks at Bradley's two tables (after the seal and the run; nothing here was forecast).
usage: looks.py > after/out/looks.out"""
import os, sys, math, random
sys.path.insert(0, os.path.expanduser('~/bradley/src'))
import bradley as B
D = B.load(); rng = random.Random(406)
rms = B.rms
print('AFTER-LOOKS (not forecasts)')
tot_w = tot_k = fw = fk = 0.0
for T in 'GE':
    tb = B.Table(T, [r[0] for r in D[T]]); y = [B.SIGN[T] * r[1] for r in D[T]]; h = [B.SIGN[T] * r[2] for r in D[T]]; n = len(y)
    print('TABLE %s' % T)
    # 1. his own two columns: nothing fitted; a constant; a constant and a scale
    d = [a - b for a, b in zip(y, h)]; m = sum(d) / n
    co, res, inv = B.lsq([[1.0, v] for v in h], y)
    print('  observation less hypothesis: rms %.3f with nothing fitted; %.3f with a constant (%+.2f) taken out; %.3f with a constant and a scale fitted (scale %.4f +- %.4f)'
          % (rms(d), rms([v - m for v in d]), m, rms(res), co[1], math.sqrt(sum(v * v for v in res) / (n - 2) * inv[1][1])))
    K, ra, _ = tb.fit(y, 'A'); Kn, rn, _ = tb.fit(y, 'N')
    print('  the modern fit: A %.3f, N %.3f (a constant and K fitted in each); so with two unknowns fitted on each side: his own shape %.3f, the modern shape with nothing put in %.3f, with the bend %.3f' % (rms(ra), rms(rn), rms(res), rms(rn), rms(ra)))
    # 2. what constant a column of 20.25 (and of 20.2, 20.15) rounded to halves would ask for, by the zero he counts from and rounding alone
    for K0 in (20.25, 20.2, 20.15):
        ks = []
        for it in range(2000):
            off = rng.uniform(-0.25, 0.25)          # where the true zero falls within his half-second steps
            col = [round((K0 * u + off) / 0.5) * 0.5 for u in tb.u]; ks.append(tb.fit(col, 'N')[0])
        mk = sum(ks) / len(ks); sk = math.sqrt(sum((k - mk) ** 2 for k in ks) / len(ks)); ks.sort()
        print('  a column reckoned with %.2f and rounded to halves asks for %.3f +- %.3f (2.5%% to 97.5%%: %.3f to %.3f); his column asks for %.3f' % (K0, mk, sk, ks[50], ks[1949], tb.fit(h, 'N')[0]))
    # 3. the constant his hypothesis column asks for if its phase is left free (a sine and a cosine of the Sun's longitude)
    se = tb.se(y, 'A'); f, sf, _, _ = tb.factor(y)
    tot_w += 1 / se ** 2; tot_k += K / se ** 2; fw += 1 / sf ** 2; fk += f / sf ** 2
    # 4. the leftovers of observation less his hypothesis beside the bend
    print('  date, observation less his hypothesis (northward), the modern bend, the leftover by A:')
    for r, a, b, c in zip(D[T], d, tb.slow['A'], ra):
        print('    %d-%02d-%02d  %+5.2f  %+5.2f  %+5.2f' % (r[0] + (a - m, b, c)))
    # correlation of (obs - hyp) with the bend
    bm = sum(tb.slow['A']) / n; cv = sum((a - m) * (b - bm) for a, b in zip(d, tb.slow['A'])); va = sum((a - m) ** 2 for a in d); vb = sum((b - bm) ** 2 for b in tb.slow['A'])
    print('  observation less hypothesis and the bend: correlation %+.2f over %d dates' % (cv / math.sqrt(va * vb), n))
print('BOTH TABLES, if their errors are independent: K by A %.3f +- %.3f (today 20.4955: %.1f standard errors above; his 20.25: %.1f); the multiplier of the bend %+.2f +- %.2f'
      % (tot_k / tot_w, 1 / math.sqrt(tot_w), (20.4955 - tot_k / tot_w) * math.sqrt(tot_w), (20.25 - tot_k / tot_w) * math.sqrt(tot_w), fk / fw, 1 / math.sqrt(fw)))
# 5. the maxima his seven figures (and gamma Draconis's) ask for by the modern geometry, beside his
ms = []
for name, con, obs, words, hismax in B.LIST + [('gamma', 'Dra', 39.0, '', 40.4)]:
    st = B.star(name, con); a = B.amplitude(st, B.passage(st, 1728, 1, 1)); ms.append((name, con, obs / a, hismax))
print('THE MAXIMUM EACH FIGURE ASKS FOR (modern geometry) and his own:')
for m in ms: print('  %-5s %s  %.2f  %.1f  %+.2f' % (m + (m[2] - m[3],)))
whole = [m[2] for m in ms if m[0] != 'tau']
print('  mean of the seven whole swings %.2f (constant %.3f); the truth %.3f; he settles on 40.5' % (sum(whole) / len(whole), sum(whole) / len(whole) / 2, 2 * B.KMOD))
