#!/usr/bin/env python3
"""A made-up world for the replay: the seventeen experiments' layout with every reading altered (stretched and
shifted by amounts drawn here and not printed) and EVERY derived figure reckoned exactly by the sheet's rules and
rounded as the print rounds. With 'plant', seven slips of known size are laid in and listed.

  madeup.py OUTDIR [plant]

The replay (rehearse mode) must find nothing in the first world and exactly the seven in the second.
No comparison with the real print is made or printed here.
"""
import sys, os, random, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('cav_replay', os.path.join(HERE, 'replay.py'))
RP = importlib.util.module_from_spec(spec)
sys.modules['cav_replay'] = RP
spec.loader.exec_module(RP)

rng = random.Random(int.from_bytes(os.urandom(8), 'big'))
F = rng.uniform(0.85, 1.20)      # not printed
G = rng.uniform(-1.5, 1.5)


def tr(x):
    return round(F * x + G, 2)


def clock(s):
    s = int(round(s))
    return '%02d:%02d:%02d' % ((s // 3600) % 12, (s // 60) % 60, s % 60)


def ms(s):
    s = int(round(s))
    return '%d:%02d' % (s // 60, s % 60)


def build(n):
    """read the real layout, alter the readings, derive everything afresh; return the experiment (parsed form)"""
    E = RP.read_exp(n)
    for b in E['blocks']:
        for it in b['items']:
            if it['k'] in ('X', 'REST'):
                it['v'] = tr(it['v']); it['s'] = '%.2f' % it['v']
            elif it['k'] == 'C':
                it['d1'] = round(F * it['d1'] + G, 4); it['d2'] = round(F * it['d2'] + G, 4)
                it['s'] = '%.4f %s %.4f %s' % (it['d1'], clock(it['t1']), it['d2'], clock(it['t2']))
    # points of rest
    for bi, b in enumerate(E['blocks']):
        last_rest = None
        for it in b['items']:
            if it['k'] == 'REST':
                last_rest = it['v']
                if 'R' in it:
                    it['R'] = it['v']; it['Rs'] = '%.2f' % it['v']
        for run in RP.extremes(b):
            for j, (i, it) in enumerate(run):
                if 'R' in it:
                    assert 0 < j < len(run) - 1
                    it['R'] = round((run[j - 1][1]['v'] + 2 * it['v'] + run[j + 1][1]['v']) / 4.0, 2)
                    it['Rs'] = '%.2f' % it['R']
    # middles
    for m in RP.middles(E):
        it = E['blocks'][m['block']]['items'][m['item']]
        if 'M' in it:
            it['M'] = int(round(m['calc'])); it['Ms'] = clock(it['M'])
    # results
    mo = RP.motions(E)
    ti = RP.times(E)
    k = j = 0
    for r in E['results']:
        if r['kind'] == 'motion':
            r['v'] = round(mo[k]['calc'], 2); r['s'] = '%.2f' % r['v']; k += 1
        else:
            r['v'] = int(round(ti[j]['calc'])); r['s'] = ms(r['v']); j += 1
    return E


def dump(E, path):
    L = ['EXP %d %s' % (E['n'], E['date']), 'PAGE 0']
    for bi, b in enumerate(E['blocks']):
        L.append('%s %s "%s"' % ('STATE' if bi == 0 else 'MOVE', b['state'], b['words']))
        for it in b['items']:
            if it['k'] == 'MISSED':
                L.append('MISSED %d "made up"' % it['n'])
            elif it['k'] == 'C':
                L.append('C %s%s' % (it['s'], (' M ' + it['Ms']) if 'M' in it else ''))
            else:
                s = '%s %s' % (it['k'], it['s'])
                if it['k'] == 'REST' and 't' in it:
                    s += ' ' + clock(it['t'])
                if 'R' in it:
                    s += ' R ' + it['Rs']
                L.append(s)
    for r in E['results']:
        if r['kind'] == 'motion':
            L.append('RESULT motion %s>%s %s' % (r['a'], r['b'], r['s']))
        else:
            L.append('RESULT time %s%s' % ((r['state'] + ' ') if r['state'] else '', r['s']))
    open(path, 'w').write('\n'.join(L) + '\n')


def table(EX, rows, brace):
    """the made-up table: the real table's layout, every figure derived by the sheet's rules from the made-up
    experiments (the replay's own mended reckoning is NOT used: this is written out separately)"""
    out = []
    seen = {}
    for r in rows:
        E = EX[r['exp']]
        a, b = r['move'].split('>')
        key = (r['exp'], a, b); nth = seen.get(key, 0); seen[key] = nth + 1
        mv = RP.find_move(E, RP.NEAR[a], RP.NEAR[b], nth)
        ra, _ = RP.block_R(E, mv[0], 'last'); rb, _ = RP.block_R(E, mv[1], 'first')
        mot = round(abs(ra - rb), 2)
        near2 = 'm' not in (a, b)
        corr = r['corr']
        if corr not in ('-', '.'):
            if near2:
                c = mot * (1 - mot / 185.0)
            else:
                rn = rb if a == 'm' else ra
                side = b if a == 'm' else a
                nn = (rn - 20.0) if side == '+' else (20.0 - rn)
                c = mot * (1 - 2 * nn / 185.0)
            corr = '%.2f' % c
        ts = [x for x in E['results'] if x['kind'] == 'time']
        time, tcorr = r['time'], r['tcorr']
        if time not in ('-', '.', 'B'):
            want = RP.NEAR[b]
            cand = [x for x in ts if x['state'] == want] or ts
            time = cand[0]['s']
        if tcorr not in ('-', '.', 'B'):
            near = sum(x['v'] for x in ts) / len(ts)
            tcorr = ms(near * (1 - mot / 185.0))
        # density
        B = float(corr) if corr not in ('-', '.') else mot
        if near2:
            B /= 2.0
        if tcorr == 'B':
            N = brace['corr']
        elif tcorr not in ('-', '.'):
            N = RP.dur(tcorr)
        elif time not in ('-', '.'):
            N = RP.dur(time)
        else:
            N = None
        out.append(dict(exp=r['exp'], move=r['move'], mot=mot, corr=corr, time=time, tcorr=tcorr, B=B, N=N))
    for i, o in enumerate(out):
        if o['N'] is None:
            other = [q for q in out if q['exp'] == o['exp'] and q['time'] not in ('-', '.', 'B')]
            o['N'] = RP.dur(other[0]['time'])
        o['dens'] = round(o['N'] ** 2 / (10844.0 * o['B']), 2)
    return out


def main():
    outdir = sys.argv[1]
    plant = len(sys.argv) > 2 and sys.argv[2] == 'plant'
    os.makedirs(outdir, exist_ok=True)
    EX = {n: build(n) for n in range(1, 18)}
    rows, brace = RP.read_table()
    planted = []
    if plant:
        # 1, 2: two points of rest in the middle of a long block (not first or last of it): +0.10 and +0.02
        b = EX[5]['blocks'][1]
        xs = [it for it in b['items'] if it['k'] == 'X' and 'R' in it]
        xs[4]['R'] = round(xs[4]['R'] + 0.10, 2); xs[4]['Rs'] = '%.2f' % xs[4]['R']
        xs[6]['R'] = round(xs[6]['R'] + 0.02, 2); xs[6]['Rs'] = '%.2f' % xs[6]['R']
        planted += ['exp 5 negative block: a point of rest +0.10 (LARGE) and another +0.02']
        # 3: a middle that is neither first nor last of its block: +10 s
        b = EX[17]['blocks'][1]
        cs = [it for it in b['items'] if it['k'] == 'C']
        cs[4]['M'] += 10; cs[4]['Ms'] = clock(cs[4]['M'])
        planted += ['exp 17 positive block: the fifth middle +10 s']
        # 4: a motion at the foot +0.05 ; 5: a time at the foot +3 s
        r = [x for x in EX[9]['results'] if x['kind'] == 'motion'][0]
        r['v'] = round(r['v'] + 0.05, 2); r['s'] = '%.2f' % r['v']
        r = [x for x in EX[12]['results'] if x['kind'] == 'time'][0]
        r['v'] += 3; r['s'] = ms(r['v'])
        planted += ['exp 9: the motion at the foot +0.05', 'exp 12: the time at the foot +3 s']
    T = table(EX, rows, brace)
    if plant:
        # 6: a density +0.05 (row 20) ; 7: a corrected motion +0.05 (row 5), its density left as it was
        T[19]['dens'] = round(T[19]['dens'] + 0.05, 2)
        T[4]['corr'] = '%.2f' % (float(T[4]['corr']) + 0.05)
        planted += ['table row 20: the density +0.05', 'table row 5: the corrected motion +0.05 (its density not changed)']
    for n in EX:
        dump(EX[n], os.path.join(outdir, 'exp%02d.txt' % n))
    L = ['# a made-up table']
    for o in T:
        L.append('%d %s %.2f %s %s %s %.2f' % (o['exp'], o['move'], o['mot'], o['corr'], o['time'], o['tcorr'], o['dens']))
    L.append('BRACE time %s "made up" corrected %s' % (ms(brace['time']), ms(brace['corr'])))
    open(os.path.join(outdir, 'table.txt'), 'w').write('\n'.join(L) + '\n')
    # the replay reads a Hutton file though rehearse does not use it: a copy of the layout with noughts
    open(os.path.join(outdir, 'hutton.txt'), 'w').write('\n'.join('%d 1.00 1:00 60 1.00' % i for i in range(1, 30)) + '\n')
    print('made-up world written to', outdir)
    for p in planted:
        print('  planted:', p)


if __name__ == '__main__':
    main()
