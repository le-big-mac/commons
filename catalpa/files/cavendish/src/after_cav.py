#!/usr/bin/env python3
"""After-looks on Cavendish's sums (not on the sealed sheet; each is told as an after-look).

  after_cav.py        prints to out/after.out and saves out/after.json

1. Hutton's own means, and his table with 436 seconds in the 27th.
2. Hutton's corrected motions: a search over plain readings of the rule of p. 519.
3. Baily's table (p. 91 of his memoir): each row against the formula printed above it.
4. The rule of p. 519 laid on every row of Cavendish's table: where the table does not follow it.
5. Experiment III: the time with the weights near against the time midway, and what the rule expects.
6. "7,4 by mean": which mean.
7. The printed differences between successive middles.
8. The creeping of the point of rest after a move, block by block; and the densities with the LAST point of
   rest of each block in place of the first after a move.
9. The 29 against the time of vibration; halves; the spread.
"""
import sys, os, json, math, itertools, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cav_replay', os.path.join(HERE, 'replay.py'))
RP = importlib.util.module_from_spec(spec)
sys.modules['cav_replay'] = RP
spec.loader.exec_module(RP)

OUT = RP.OUT
lines = []


def pr(s=''):
    print(s)
    lines.append(s)


def mean(v):
    return sum(v) / len(v)


def sd(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


def read_baily():
    rows = []
    for line in open(os.path.join(RP.DATA, 'baily.txt')):
        if line.startswith('#') or not line.strip():
            continue
        w = line.split()
        rows.append(dict(n=int(w[0]), N=int(w[1]), B=float(w[2]), dens=float(w[3])))
    assert len(rows) == 29
    return rows


def main():
    EX = {n: RP.read_exp(n) for n in range(1, 18)}
    rows, brace = RP.read_table()
    H = RP.read_hutton()
    T = RP.table_replay(EX, rows, brace)
    J = {}

    # ------------------------------------------------------------------ 1
    pr('== 1. Hutton\'s own means (his table of p. 290; his words of p. 291: 5.19, 5.43, "the mean of both these means" 5.31)')
    h = [x['dens'] for x in H]
    pr('his first six average %.4f; his other 23 average %.4f; all 29 average %.4f; the mean of the two means %.4f'
       % (mean(h[:6]), mean(h[6:]), mean(h), (mean(h[:6]) + mean(h[6:])) / 2))
    pr('with his printed 5.43 for the 23: (5.19 + 5.43)/2 = %.3f' % ((5.19 + 5.43) / 2))
    d27 = 436 ** 2 / (10844.0 * H[26]['B'])
    h2 = list(h); h2[26] = round(d27, 2)
    pr('his 27th with 436 seconds for his 422: %.3f (he prints %.2f; Baily says 5.75); then all 29 average %.4f (Baily: 5.433), the 23 %.4f'
       % (d27, H[26]['dens'], mean(h2), mean(h2[6:])))
    pr('which single figure of his 23, changed by a slip of the pen, would make 5.43? their sum is %.2f; 23 x 5.43 = %.2f; short by %.2f'
       % (sum(h[6:]), 23 * 5.43, sum(h[6:]) - 23 * 5.43))
    med = lambda v: sorted(v)[len(v) // 2] if len(v) % 2 else (sorted(v)[len(v) // 2 - 1] + sorted(v)[len(v) // 2]) / 2
    pr('two readings of his 5.43 (the checker\'s): the middle value of his 23 is %.2f (of his six: %.3f); their sum with one unit dropped gives %.4f (the six with a unit dropped: %.3f)'
       % (med(h[6:]), med(h[:6]), (sum(h[6:]) - 1) / 23, (sum(h[:6]) - 1) / 6))
    J['hutton_means'] = dict(first6=mean(h[:6]), last23=mean(h[6:]), all=mean(h), with436=mean(h2), median23=med(h[6:]), median6=med(h[:6]),
                             unit_short23=(sum(h[6:]) - 1) / 23, unit_short6=(sum(h[:6]) - 1) / 6)

    # ------------------------------------------------------------------ 2
    pr('')
    pr('== 2. Hutton\'s corrected motions of the rows moved between midway and near: a search over plain readings')
    cand_rows = [i for i, r in enumerate(rows) if r['corr'] not in ('-', '.') and 'm' in r['move']]
    feats = {}
    for i in cand_rows:
        r = rows[i]; E = EX[r['exp']]
        a, b = r['move'].split('>')
        mv = RP.find_move(E, RP.NEAR[a], RP.NEAR[b], 0)
        nb, mb = (mv[1], mv[0]) if a == 'm' else (mv[0], mv[1])
        rn_first, _ = RP.block_R(E, nb, 'first'); rn_last, _ = RP.block_R(E, nb, 'last')
        rm_first, _ = RP.block_R(E, mb, 'first'); rm_last, _ = RP.block_R(E, mb, 'last')
        rn = rn_first if a == 'm' else rn_last            # Cavendish's choice
        rm = rm_last if a == 'm' else rm_first
        xs = [it['v'] for it in E['blocks'][nb]['items'] if it['k'] == 'X']
        rs = [it['R'] for it in E['blocks'][nb]['items'] if it['k'] == 'X' and 'R' in it]
        feats[i] = dict(mot=r['mot'], corrC=float(r['corr']), his=H[i]['B'],
                        q={'20 less the motion': 20 - r['mot'],
                           'near point of rest from 20 (his rule)': abs(rn - 20),
                           'the other end of the near block from 20': abs((rn_last if a == 'm' else rn_first) - 20),
                           'midway point of rest from 20': abs(rm - 20),
                           'the motion': r['mot'],
                           'half the motion': r['mot'] / 2,
                           'near from 20, plus the motion': abs(rn - 20) + r['mot'],
                           'near from 20, plus twice the motion': abs(rn - 20) + 2 * r['mot'],
                           'near from 20, plus half the motion': abs(rn - 20) + r['mot'] / 2,
                           'mean of the near block\'s points of rest from 20': abs(mean(rs) - 20),
                           'mean of the near block\'s extremes from 20': abs(mean(xs) - 20),
                           'first extreme of the near block from 20': abs(xs[0] - 20),
                           'mean of its first two extremes from 20': abs((xs[0] + xs[1]) / 2 - 20),
                           'mean of near and midway points of rest from 20': abs((rn + rm) / 2 - 20),
                           'midway from 20, plus the motion': abs(rm - 20) + r['mot'],
                           })
    first = [i for i in cand_rows if i < 6]
    second = [i for i in cand_rows if i >= 6]
    res = []
    for qname in feats[cand_rows[0]]['q']:
        for c in (1.0, 2.0):
            for K in (185.0, 186.5):
                for extra in ('', 'x(1 - motion/K)', 'x(1 - motion/2K)', 'on his corrected'):
                    for sign in (-1, 1):
                        diffs = {}
                        for i in cand_rows:
                            f = feats[i]
                            base = f['corrC'] if extra == 'on his corrected' else f['mot']
                            v = base * (1 + sign * c * f['q'][qname] / K)
                            if extra == 'x(1 - motion/K)':
                                v *= (1 - f['mot'] / K)
                            elif extra == 'x(1 - motion/2K)':
                                v *= (1 - f['mot'] / (2 * K))
                            diffs[i] = f['his'] - v
                        res.append(dict(q=qname, c=c, K=K, extra=extra, sign=sign, diffs=diffs,
                                        n1=sum(abs(diffs[i]) <= 0.0051 for i in first), n1w=sum(abs(diffs[i]) <= 0.02 for i in first),
                                        n2=sum(abs(diffs[i]) <= 0.0051 for i in second), n2w=sum(abs(diffs[i]) <= 0.02 for i in second),
                                        worst1=max(abs(diffs[i]) for i in first), worst2=max(abs(diffs[i]) for i in second)))
    pr('readings tried: %d (15 quantities for n, once or twice over, over 185 or 186.5, taken off or added, alone or with a second factor, on his motion or on Cavendish\'s corrected motion)' % len(res))
    pr('rows of the first wire (nos. 1-6): Hutton prints %s' % ' '.join('%.2f' % feats[i]['his'] for i in first))
    for r in sorted(res, key=lambda r: (-r['n1'], r['worst1']))[:5]:
        pr('  %d of 6 to the last place (%d within 0.02; worst %.3f): motion x (1 %s %g x [%s]/%g) %s   differences %s'
           % (r['n1'], r['n1w'], r['worst1'], '-' if r['sign'] < 0 else '+', r['c'], r['q'], r['K'], r['extra'],
              ' '.join('%+.3f' % r['diffs'][i] for i in first)))
    pr('rows of the second wire (nos. 7, 12, 14, 16): Hutton prints %s; Cavendish %s' % (' '.join('%.2f' % feats[i]['his'] for i in second),
                                                                                     ' '.join('%.2f' % feats[i]['corrC'] for i in second)))
    for r in sorted(res, key=lambda r: (-r['n2'], r['worst2']))[:8]:
        pr('  %d of 4 to the last place (%d within 0.02; worst %.3f): motion x (1 %s %g x [%s]/%g) %s   differences %s'
           % (r['n2'], r['n2w'], r['worst2'], '-' if r['sign'] < 0 else '+', r['c'], r['q'], r['K'], r['extra'],
              ' '.join('%+.3f' % r['diffs'][i] for i in second)))
    pr('the n his figures ask for, if he used motion x (1 - 2n/186.5): ' + '; '.join(
        'no. %d: %.2f (Cavendish\'s n %.2f; 20 less the motion %.2f)' % (i + 1, (1 - feats[i]['his'] / feats[i]['mot']) * 186.5 / 2,
                                                                         feats[i]['q']['near point of rest from 20 (his rule)'],
                                                                         20 - feats[i]['mot']) for i in cand_rows))
    # the checker's reading of the four: one factor laid on Cavendish's motions
    lo = max((feats[i]['his'] - 0.005) / feats[i]['mot'] for i in second[:3]); hi = min((feats[i]['his'] + 0.005) / feats[i]['mot'] for i in second[:3])
    pr('one factor on Cavendish\'s motions of nos. 7, 12, 14: any from %.4f to %.4f gives his three figures to the last place; it gives %.3f at no. 16 (he prints %.2f, which is what it gives on no. 14\'s motion: %.3f)'
       % (lo, hi, (lo + hi) / 2 * feats[second[3]]['mot'], feats[second[3]]['his'], (lo + hi) / 2 * feats[second[2]]['mot']))
    pr('  as his form of the rule that is one n of %.2f to %.2f for all three (with 186.5), though the arm stood at %s from the middle division in the three'
       % ((1 - hi) * 186.5 / 2, (1 - lo) * 186.5 / 2, ', '.join('%.2f' % feats[i]['q']['near point of rest from 20 (his rule)'] for i in second[:3])))
    # the rows where Baily's account can be tried: those moved between midway and near
    try_rows = cand_rows
    acc = {i: feats[i]['his'] - feats[i]['mot'] * (1 - 2 * (20 - feats[i]['mot']) / 186.5) for i in try_rows}
    pr('Baily\'s account on the %d rows where it can be tried (moved between midway and near): within 0.02 in %d (nos. %s); to the last place in %d; the first-wire row that misses does so by %.4f'
       % (len(try_rows), sum(abs(v) <= 0.02 for v in acc.values()), ' '.join(str(i + 1) for i in try_rows if abs(acc[i]) <= 0.02),
          sum(abs(v) <= 0.0051 for v in acc.values()), max(abs(acc[i]) for i in first)))
    J['hutton_search'] = dict(tried=len(res), factor_lo=lo, factor_hi=hi, try_rows=len(try_rows), try_ok=sum(abs(v) <= 0.02 for v in acc.values()),
                              try_exact=sum(abs(v) <= 0.0051 for v in acc.values()), first_miss=max(abs(acc[i]) for i in first))

    # ------------------------------------------------------------------ 3
    pr('')
    pr('== 3. Baily\'s table (his p. 91): "the Density is deduced by the formula ... D = N^2 / (10844 B)"')
    B = read_baily()
    bad = []
    for b, t in zip(B, T):
        calc = b['N'] ** 2 / (10844.0 * b['B'])
        ok = abs(calc - b['dens']) <= 0.02
        note = ''
        if not ok:
            bad.append(b['n'])
            note = '   <-- (twice his B: %.3f; with my N %d and twice his B: %.3f)' % (b['N'] ** 2 / (10844.0 * 2 * b['B']), t['N'],
                                                                                     t['N'] ** 2 / (10844.0 * 2 * b['B']))
        pr('  no. %2d: N %d B %.3f: %.3f; he prints %.2f; Cavendish\'s own N %d and B %.3f%s'
           % (b['n'], b['N'], b['B'], calc, b['dens'], t['N'], t['B'], note))
    pr('rows of his table that do not give their density by his formula: %s' % (bad or 'none'))
    pr('his densities are Cavendish\'s in all 29: %s; their mean %.4f (he prints 5.448)'
       % (all(abs(b['dens'] - r['dens']) < 1e-9 for b, r in zip(B, rows)), mean([b['dens'] for b in B])))
    v = [b['dens'] for b in B]
    pr('his "probable error = .033": 0.6745 x spread / root 29 = %.4f (spread %.4f)' % (0.6745 * sd(v) / math.sqrt(29), sd(v)))
    J['baily_bad'] = bad

    # ------------------------------------------------------------------ 4
    pr('')
    pr('== 4. The rule of p. 519 laid on every row: which time the rule asks for')
    # the rule: a time found with the weights near, the row's motion being between midway and near -> diminish by d/185;
    # a time found midway -> no correction; near to near with the time found near -> nothing to correct.
    changed = []
    for o, r in zip(T, rows):
        a, b = r['move'].split('>')
        near2 = 'm' not in (a, b)
        if near2 or o['how'] in ('corrected', 'brace'):
            continue
        E = EX[r['exp']]
        # where was the row's time found?
        ts = RP.times(E)
        mine = [t for t in ts if t['printed'] == o['N']]
        st = mine[0]['state'] if mine and mine[0]['state'] else E['blocks'][mine[0]['block']]['state']
        if st != 'midway':
            Nrule = o['N'] * (1 - r['mot'] / 185.0)
            Drule = Nrule ** 2 / (10844.0 * o['B'])
            # and with the midway time of the same experiment, if there is one
            mid = [t for t in ts if (t['state'] == 'midway')]
            alt = (mid[0]['printed'] ** 2 / (10844.0 * o['B'])) if mid else None
            changed.append(dict(row=o['row'], N=o['N'], Nrule=Nrule, D=o['calc'], Drule=Drule, alt=alt))
            pr('  row %d (exp %d, %s): its time %d s was found with the weights %s; the table gives no corrected time and uses it as it is: %.3f (printed %s)'
               % (o['row'], r['exp'], r['move'], o['N'], st, o['calc'], o['s']))
            pr('      by the rule: %d x (1 - %.2f/185) = %.1f s, density %.3f; with the same day\'s midway time (%s s): %s'
               % (o['N'], r['mot'], Nrule, Drule, mid[0]['printed'] if mid else '-', ('%.3f' % alt) if alt else '-'))
    d = [r['dens'] for r in rows]
    for c in changed:
        d2 = list(d); d2[c['row'] - 1] = c['Drule']
        d3 = list(d); d3[c['row'] - 1] = c['alt']
        pr('  the 29 with row %d by the rule: mean %.4f (first six %.4f); with the midway time: mean %.4f (first six %.4f); as printed %.4f (%.4f)'
           % (c['row'], mean(d2), mean(d2[:6]), mean(d3), mean(d3[:6]), mean(d), mean(d[:6])))
    for c in changed:
        r = rows[c['row'] - 1]; E = EX[r['exp']]; o = T[c['row'] - 1]
        back = [x['v'] for x in E['results'] if x['kind'] == 'motion' and x['b'] == 'midway']
        ds = [('the row\'s own motion', r['mot']), ('its corrected motion', float(r['corr']))] + ([('that day\'s motion from near back to midway', back[0])] if back else [])
        vals = []
        for name, dv in ds:
            Nr = o['N'] * (1 - dv / 185.0); Dr = Nr ** 2 / (10844.0 * o['B']); vals.append(Dr)
            pr('  row %d by the rule with d = %s (%.2f): %.1f s, density %.3f' % (c['row'], name, dv, Nr, Dr))
        c['Dlo'] = min(vals); c['Dhi'] = max(vals)
    pr('rows where the table\'s time is not the one the rule asks for: %s' % [c['row'] for c in changed])
    J['rule_rows'] = changed

    # ------------------------------------------------------------------ 5
    pr('')
    pr('== 5. Experiment III: the time of a vibration, weights near against midway')
    E = EX[3]
    mids = RP.middles(E)
    for bi, b in enumerate(E['blocks']):
        ms = [m for m in mids if m['block'] == bi]
        if len(ms) < 2:
            continue
        singles = []
        for m0, m1 in zip(ms, ms[1:]):
            k = sum(1 for it in b['items'][m0['item']:m1['item']] if it['k'] == 'X')
            singles.append(((m1['calc'] - m0['calc']) / k, k))
        tot = (ms[-1]['calc'] - ms[0]['calc']) / sum(k for _, k in singles)
        pr('  block %d (%s): from first to last middle %s a vibration; piece by piece: %s'
           % (bi, b['state'], RP.mmss(tot), ', '.join('%s%s' % (RP.mmss(t), '' if k == 1 else ' (over %d)' % k) for t, k in singles)))
    # the spread of a single middle, from the single-vibration times of the midway blocks of experiments I-III
    allsing = []
    for n in (1, 2, 3):
        En = EX[n]
        md = RP.middles(En)
        for bi, b in enumerate(En['blocks']):
            if b['state'] != 'midway':
                continue
            ms = [m for m in md if m['block'] == bi]
            s = []
            for m0, m1 in zip(ms, ms[1:]):
                k = sum(1 for it in b['items'][m0['item']:m1['item']] if it['k'] == 'X')
                if k == 1:
                    s.append(m1['calc'] - m0['calc'])
            if len(s) >= 2:
                allsing.append((n, s))
                pr('  exp %d midway: single vibrations %s; spread %.1f s' % (n, ' '.join(RP.mmss(x) for x in s), sd(s)))
    # pooled within-block variance of single vibrations; a single vibration's variance = 2 x (variance of one middle)
    num = sum(sum((x - mean(s)) ** 2 for x in s) for _, s in allsing)
    den = sum(len(s) - 1 for _, s in allsing)
    s1 = math.sqrt(num / den)
    sM = s1 / math.sqrt(2)
    pr('  pooled spread of a single vibration within a block: %.1f s on %d degrees of freedom; of one middle (that over root 2): %.1f s' % (s1, den, sM))
    tn, tm = 894.0, 879.0
    tn_f = [t for t in RP.times(E, fresh_mid=True) if t['state'] == 'positive'][0]['calc']
    tm_f = [t for t in RP.times(E, fresh_mid=True) if t['state'] == 'midway'][0]['calc']
    se = math.sqrt((math.sqrt(2) * sM / 3) ** 2 + (math.sqrt(2) * sM / 4) ** 2)
    pr('  near %.1f s (three vibrations), midway %.1f s (four): near longer by %.1f s, give or take %.1f (one spread; the ends of each run are one middle each)'
       % (tn_f, tm_f, tn_f - tm_f, se))
    ses = {}
    for name, keep in (('experiments I, II and III', (1, 2, 3)), ('I and III (without II, whose spread hangs on one middle)', (1, 3)), ('III alone', (3,))):
        sel = [s for n, s in allsing if n in keep]
        num2 = sum(sum((x - mean(s)) ** 2 for x in s) for s in sel); den2 = sum(len(s) - 1 for s in sel)
        sm = math.sqrt(num2 / den2) / math.sqrt(2)
        ses[name] = math.sqrt((math.sqrt(2) * sm / 3) ** 2 + (math.sqrt(2) * sm / 4) ** 2)
        pr('  give or take, from the single vibrations of the midway blocks of %s: %.1f s' % (name, ses[name]))
    J['exp3_se'] = ses
    for dname, dv in (('the motion as observed, 14.5', 14.5), ('the corrected motion, 13.28', 13.28)):
        exp1 = tm_f / (1 - dv / 185.0)
        exp2 = tm_f / math.sqrt(1 - 2 * dv / 185.0)
        pr('  the rule expects, with d = %s: %.0f s (his ratio 1 - d/185), or %.0f s (the exact square root): %.0f to %.0f s longer than midway'
           % (dname, exp1, exp2, exp1 - tm_f, exp2 - tm_f))
    mt = [t['calc'] for n in (1, 2, 3) for t in RP.times(EX[n], fresh_mid=True) if (t['state'] in (None, 'midway'))]
    pr('  the midway times of experiments I, II, III: %s; their mean %.1f s' % (' '.join(RP.mmss(x) for x in mt), mean(mt)))
    # the speed of the arm through the timed divisions: a second estimate of the time of a vibration in each block
    pr('  a second estimate, from how long the arm took between its two timed divisions (a sine about the middle of the two extremes):')
    for m in mids:
        b = E['blocks'][m['block']]
        it = b['items'][m['item']]
        x0, x1 = m['xs']
        A = abs(x1 - x0) / 2.0; c = (x0 + x1) / 2.0
        u1, u2 = (it['d1'] - c) / A, (it['d2'] - c) / A
        if abs(u1) < 1 and abs(u2) < 1:
            dphi = abs(math.asin(u1) - math.asin(u2))
            Tv = (it['t2'] - it['t1']) * math.pi / dphi
            pr('    %s block, pair %s between extremes %s and %s: %d s for %.2f of the half-turn: %s a vibration'
               % (b['state'], m['pair'], x0, x1, it['t2'] - it['t1'], dphi / math.pi, RP.mmss(Tv)))
    J['exp3'] = dict(near=tn_f, mid=tm_f, se=se, sM=sM)

    # ------------------------------------------------------------------ 6
    pr('')
    pr('== 6. "7,4 by mean" (the time he gives experiments VI to VIII, which have none of their own)')
    tt = [(n, t['state'], t['printed']) for n in range(4, 18) for t in RP.times(EX[n])]
    allp = [x[2] for x in tt]
    pr('  the printed times of the second wire: ' + ' '.join('%d:%02d' % (x // 60, x % 60) for x in allp))
    pr('  mean of all %d: %s; of experiments IV and V (made before): %s; of IX to XVII (made after): %s; without the 7\'16" of XVI: %s'
       % (len(allp), RP.mmss(mean(allp)), RP.mmss(mean([x[2] for x in tt if x[0] in (4, 5)])),
          RP.mmss(mean([x[2] for x in tt if x[0] >= 9])), RP.mmss(mean([x[2] for x in tt if x[0] != 16]))))
    pr('  424 x (1 - d/185) for d = 3.03, 3.10, 3.15: %s' % ' '.join('%.1f' % (424 * (1 - dd / 185.0)) for dd in (3.03, 3.10, 3.15)))

    # ------------------------------------------------------------------ 7
    pr('')
    pr('== 7. The printed differences between successive middles')
    nD = bad = 0
    for n, En in EX.items():
        for bi, b in enumerate(En['blocks']):
            its = b['items']
            for i, it in enumerate(its):
                if it['k'] == 'X' and 'D' in it:
                    prevC = next((its[j] for j in range(i - 1, -1, -1) if its[j]['k'] == 'C' and 'M' in its[j]), None)
                    nextC = next((its[j] for j in range(i + 1, len(its)) if its[j]['k'] == 'C' and 'M' in its[j]), None)
                    if prevC and nextC:
                        nD += 1
                        dd = nextC['M'] - prevC['M']
                        if dd != it['D']:
                            bad += 1
                            pr('  exp %d p.%d: printed %s; the two middles %s and %s differ by %d:%02d'
                               % (n, it['page'], it['Ds'], prevC['Ms'], nextC['Ms'], dd // 60, dd % 60))
    pr('printed differences: %d; not the difference of the two middles beside them: %d' % (nD, bad))
    J['diffs'] = dict(n=nD, bad=bad)

    # ------------------------------------------------------------------ 8
    pr('')
    pr('== 8. The creeping of the point of rest after a move')
    creep = []
    for n, En in EX.items():
        for bi, b in enumerate(En['blocks']):
            if bi == 0:
                continue
            rs = [(i, it['R']) for i, it in enumerate(b['items']) if it['k'] == 'X' and 'R' in it]
            if len(rs) < 3:
                continue
            first, last = rs[0][1], rs[-1][1]
            nvib = sum(1 for it in b['items'][rs[0][0]:rs[-1][0]] if it['k'] == 'X') + \
                sum(it['n'] for it in b['items'][rs[0][0]:rs[-1][0]] if it['k'] == 'MISSED')
            prev = En['blocks'][bi - 1]['state']
            # the direction the move drew the arm: + if the point of rest rose at the move
            ra, _ = RP.block_R(En, bi - 1, 'last')
            sgn = 1 if first > ra else -1
            creep.append(dict(exp=n, frm=prev, to=b['state'], first=first, last=last, nvib=nvib, toward=sgn * (last - first)))
            pr('  exp %2d %-8s > %-8s: first point of rest %.2f, last %.2f after %2d vibrations: crept %+.2f in the direction of the move'
               % (n, prev, b['state'], first, last, nvib, sgn * (last - first)))
    pos = sum(1 for c in creep if c['toward'] > 0.015); neg = sum(1 for c in creep if c['toward'] < -0.015)
    pr('blocks after a move with three or more points of rest: %d; crept on in the direction of the move %d; back %d; neither %d'
       % (len(creep), pos, neg, len(creep) - pos - neg))
    for wire, sel in (('first wire (I-III)', lambda c: c['exp'] <= 3), ('second wire', lambda c: c['exp'] > 3)):
        cc = [c for c in creep if sel(c)]
        pr('  %s: %d blocks; on %d, back %d; mean creep %+.2f divisions' % (wire, len(cc), sum(1 for c in cc if c['toward'] > 0.015),
                                                                          sum(1 for c in cc if c['toward'] < -0.015), mean([c['toward'] for c in cc])))
    # densities if the LAST point of rest of the block moved to were taken (the block moved from keeps its last)
    alt = []
    seen = {}
    for o, r in zip(T, rows):
        En = EX[r['exp']]
        a, b = r['move'].split('>')
        key = (r['exp'], a, b); nth = seen.get(key, 0); seen[key] = nth + 1
        mv = RP.find_move(En, RP.NEAR[a], RP.NEAR[b], nth)
        ra, _ = RP.block_R(En, mv[0], 'last'); rb_first, _ = RP.block_R(En, mv[1], 'first'); rb_last, _ = RP.block_R(En, mv[1], 'last')
        f = abs(ra - rb_last) / abs(ra - rb_first)
        alt.append(o['calc'] / f)
    pr('if the LAST point of rest of the block moved to were taken for the first (motion larger where it crept on; nothing else changed):')
    pr('  mean of the 29: %.3f (as printed %.3f); first six %.3f (%.3f); last 23 %.3f (%.3f)'
       % (mean(alt), mean([o['calc'] for o in T]), mean(alt[:6]), mean([o['calc'] for o in T[:6]]), mean(alt[6:]), mean([o['calc'] for o in T[6:]])))
    J['creep'] = creep
    J['alt_last'] = dict(all=mean(alt), first6=mean(alt[:6]), last23=mean(alt[6:]))

    # ------------------------------------------------------------------ 9
    pr('')
    pr('== 9. The 29 results')
    d = [r['dens'] for r in rows]
    pr('mean %.4f; spread %.3f; standard error of the mean %.3f; the modern figure 5.513 lies %.2f of that above'
       % (mean(d), sd(d), sd(d) / math.sqrt(29), (5.513 - mean(d)) / (sd(d) / math.sqrt(29))))
    d23 = d[6:]
    pr('second wire alone (23): mean %.4f; spread %.3f; standard error %.3f; first wire (6): mean %.4f; spread %.3f; standard error %.3f'
       % (mean(d23), sd(d23), sd(d23) / math.sqrt(23), mean(d[:6]), sd(d[:6]), sd(d[:6]) / math.sqrt(6)))
    by = {}
    for r in rows:
        by.setdefault(r['exp'], []).append(r['dens'])
    em = [mean(v) for v in by.values()]
    pr('by experiment (17 days): mean of the days\' means %.4f; spread %.3f; standard error %.3f' % (mean(em), sd(em), sd(em) / math.sqrt(17)))
    # density against the time used, second wire rows with their own time
    own = [(o['N'], o['calc'], o['B']) for o in T[6:] if o['how'] == 'own']
    n = len(own)
    mx, my = mean([x[0] for x in own]), mean([x[1] for x in own])
    sxy = sum((x[0] - mx) * (x[1] - my) for x in own); sxx = sum((x[0] - mx) ** 2 for x in own); syy = sum((x[1] - my) ** 2 for x in own)
    pr('second-wire rows with a time of their own (%d): density against its time: correlation %+.2f; slope %+.4f a second (a density goes as the time squared: %.4f a second at the mean)'
       % (n, sxy / math.sqrt(sxx * syy), sxy / sxx, 2 * my / mx))
    mb = mean([x[2] for x in own])
    sxb = sum((x[2] - mb) * (x[1] - my) for x in own); sbb = sum((x[2] - mb) ** 2 for x in own)
    pr('  and against its motion: correlation %+.2f' % (sxb / math.sqrt(sbb * syy)))
    # ------------------------------------------------------------------ 10
    pr('')
    pr('== 10. To the last printed place (the checker\'s census, made again): a figure counts if the reckoning, rounded or cut to the places printed, gives it')

    def places(sx):
        return len(sx.split('.')[1]) if '.' in sx else 0

    def last_place(printed, calc, k):
        f = 10 ** k
        return abs(round(calc * f) - round(printed * f)) < 1e-9 or abs(math.floor(calc * f + 1e-9) - round(printed * f)) < 1e-9
    cen = {}
    rp = [r for n in EX for r in RP.rest_points(EX[n])]
    cen['points of rest'] = (sum(last_place(r['printed'], r['calc'], max(places(r['Rs']), 1 if places(r['Rs']) == 0 else places(r['Rs']))) for r in rp), len(rp))
    md = [m for n in EX for m in RP.middles(EX[n])]
    cen['times of the middle'] = (sum(abs(m['diff']) <= 0.5 + 1e-9 for m in md), len(md))
    mo = [r for n in EX for r in RP.motions(EX[n])]
    cen['motions of the arm'] = (sum(last_place(r['printed'], r['calc'], places(r['s'])) for r in mo), len(mo))
    ti = [r for n in EX for r in RP.times(EX[n])]
    cen['times of one vibration'] = (sum(abs(r['diff']) <= 0.5 + 1e-9 for r in ti), len(ti))
    cm = [o for o in T if 'corr_printed' in o]
    cen['corrected motions'] = (sum(last_place(o['corr_printed'], o['rule_corr'], places(rows[o['row'] - 1]['corr'])) for o in cm), len(cm))
    cen['densities'] = (sum(last_place(o['printed'], o['calc'], places(o['s'])) for o in T), len(T))
    for k, (a, b) in cen.items():
        pr('  %s: %d of %d' % (k, a, b))
    tot = (sum(a for a, b in cen.values()), sum(b for a, b in cen.values()))
    pr('all: %d of %d to the last printed place; %d a unit of it off' % (tot[0], tot[1], tot[1] - tot[0]))
    wm = sorted(abs(m['diff']) for m in md)
    pr('times of the middle: %d within half a second, %d between a half and one, %d between 1 and 1.5; the widest %.2f s'
       % (sum(x <= 0.5 for x in wm), sum(0.5 < x <= 1.0 for x in wm), sum(1.0 < x <= 1.5 for x in wm), wm[-1]))
    pr('row 7\'s corrected time 6,54: 421 x (1 - 3.1/185) = %.1f s; 423 the same way %.1f; their mean %.1f (the sheet\'s rule for the mended run took the mean)'
       % (421 * (1 - 3.1 / 185), 423 * (1 - 3.1 / 185), 422 * (1 - 3.1 / 185)))
    J['census'] = dict((k, list(v)) for k, v in cen.items()); J['census_all'] = list(tot)
    J['mid_steps'] = [sum(x <= 0.5 for x in wm), sum(0.5 < x <= 1.0 for x in wm), sum(1.0 < x <= 1.5 for x in wm)]
    json.dump(J, open(os.path.join(OUT, 'after.json'), 'w'), indent=1, default=str)
    open(os.path.join(OUT, 'after.out'), 'w').write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
