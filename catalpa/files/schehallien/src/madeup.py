#!/usr/bin/env python3
"""A made-up print of Hutton's tables in the notation of data/: EVERY figure invented (altitudes, sums, quotients,
differences read off a rule with noise, totals, the collection, its signs), in two prints.

usage: madeup.py OUTDIR SEED [plant | plant2 | none] [noise]
  none       nothing planted
  plant      one slip of every kind in the first print (carried on, and not carried on), three things in the second
             print (an altitude mended, a new misprint, a foot unlike its line) and one starred figure there
  plant2     a ring given a wrong number in a table of sums, and a sign typed wrong in the collection
  noise      the slide rule's error as a fraction (default 0.03)
What was planted, and what the replay ought to say of it, is written to OUTDIR/planted.txt and planted.json.
(v2 after check-self-73, findings 10 and 11.)
"""
import os, sys, math, random, copy, json

NARROW = (9, 10)                                   # tables with one entry a row and no differences at all
AFF = (1, 2, 7, 8, 11, 12, 13, 14)


def radius(k):
    return (2 * k - 1) * 1000.0 / 3.0


def rad_str(k):
    return '333 1/3' if k == 1 else '%d' % round(radius(k))


def tstr(v, first=True):
    """thousandths as he prints them: with the point in the first row and wherever a whole number stands before it,
    else the bare thousandths, sometimes with a nought before them"""
    if v < 0:
        return '-' + tstr(-v)
    if v >= 1000:
        return '%d.%03d' % (v // 1000, v % 1000)
    if first:
        return ('0.%03d' if v % 2 else '.%03d') % v
    return ('%03d' % v) if (v < 100 and v % 3 == 0) else '%d' % v


def ediff(h, r):
    return 1000.0 * (h / r - h / math.hypot(h, r))


def klass(d, a, r):
    if not a or a <= 0:
        return 'off'
    e = ediff(a, r)
    return 'agrees' if abs(d - e) <= 0.5 + 0.10 * e else 'wide' if abs(d - e) <= 0.5 + 0.25 * e else 'off'


def resum(C):
    for o in 'OP':
        C['sums']['SUM %s A' % o] = sum(r['v'] for r in C['rows'].values() if r['obs'] == o and r['sign'] == 'A')
        C['sums']['SUM %s N' % o] = sum(r['v'] for r in C['rows'].values() if r['obs'] == o and r['sign'] == 'N')
        C['sums']['EFF %s' % o] = C['sums']['SUM %s A' % o] - C['sums']['SUM %s N' % o]
    C['sums']['BOTH'] = C['sums']['EFF O'] + C['sums']['EFF P']


def make(seed, noise):
    rnd = random.Random(seed)
    W = {}
    for n in range(1, 17):
        rows = {}
        if n in NARROW:
            first = rnd.choice([1, 4]); last = first + rnd.randint(4, 5)
            for k in range(first, last + 1):
                a = [None] * 11 + [rnd.choice([5, 10, 15, 40, 60])]
                rows[k] = dict(a=a, d=[None] * 12, S=a[11], T=int(round(1000.0 * a[11] / radius(k))), D=None)
        else:
            first = rnd.choice([1, 1, 1, 4, 6]); last = rnd.randint(first + 5, min(20, first + 13))
            peak = rnd.uniform(400, 1300) * (1.0 if n in AFF else 0.45); pk = rnd.uniform(first, last); wid = rnd.uniform(2, 5)
            for k in range(first, last + 1):
                r = radius(k); a = []; d = []
                lone = (n == 3 and k < first + 3)       # a few rows of one entry, as in the real table 3
                for j in range(12):
                    h = peak * math.exp(-((k - pk) / wid) ** 2) * (0.4 + 0.6 * math.sin(math.pi * (j + rnd.uniform(0.3, 0.7)) / 12.0)) * rnd.uniform(0.85, 1.15)
                    h = int(round(h / 5.0)) * 5
                    if lone:
                        h = rnd.choice([5, 10, 15]) if j == 11 else 0
                    if h < 5 or (rnd.random() < 0.08 and (j < 2 or j > 9)):
                        a.append(None); d.append(None); continue
                    a.append(h)
                    e = ediff(h, r) * rnd.gauss(1.0, noise)
                    d.append(int(round(e)) if e >= 0.5 else None)
                if all(c is None for c in a):
                    continue
                S = sum(c for c in a if c is not None); ds = [x for x in d if x is not None]
                rows[k] = dict(a=a, d=d, S=S, T=int(round(1000.0 * S / r)), D=sum(ds) if ds else None)
        tt = sum(rows[k]['T'] for k in rows); td = sum(rows[k]['D'] or 0 for k in rows)
        has = any(rows[k]['D'] is not None for k in rows)
        W[n] = dict(rows=rows, total_tang=tt, total_diff=td if has else None, foot=td if has else None, sines=tt - td, ringname={})
    C = dict(rows={n: dict(v=W[n]['sines'], sign=('A' if n in AFF else 'N'), obs=('O' if n <= 8 else 'P')) for n in W}, sums={})
    resum(C)
    return W, C


def plant(W, C, rnd):
    """slips in the first print; returns the list of words and what the replay ought to find"""
    words = []; exp = dict(failed=[], wrongAE=0, wrongF=0, H=[], supported=[], x1_less_x2=0.0)
    tabs = [n for n in sorted(W) if W[n]['total_diff'] is not None]
    rnd.shuffle(tabs)
    big = lambda n: max([d for r in W[n]['rows'].values() for d in r['d'] if d is not None] or [0])
    tabs.sort(key=big)                              # the tables with the largest differences take the plants in single rows
    tlevel = tabs[:7]; pool = tabs[7:]; rnd.shuffle(tlevel); rnd.shuffle(pool); used = set(); pi = [0]

    def row(cond):
        for _ in range(4000):
            n = pool[pi[0] % len(pool)]; pi[0] += 1
            ks = [k for k in sorted(W[n]['rows']) if (n, k) not in used and cond(W[n]['rows'][k], n, k)]
            if ks:
                k = rnd.choice(ks); used.add((n, k)); return n, k
        raise SystemExit('no place to plant')

    def fail(stage, n, k=None):
        exp['failed'].append([stage, n, k])

    def plain(r, k, j, g):
        d = r['d'][j]
        return d is not None and d >= 40 and klass(d, r['a'][j] + g, radius(k)) == 'off' and klass(d, r['a'][j], radius(k)) == 'agrees'

    # 1 an altitude misprinted, 100 too large, where its difference speaks plainly (the sum and all after it stay)
    n, k = row(lambda r, n, k: any(plain(r, k, j, 100) for j in range(12))); r = W[n]['rows'][k]
    j = [j for j in range(12) if plain(r, k, j, 100)][0]
    old = r['a'][j]; r['a'][j] = old + 100
    words.append('1  A    table %d ring %d: altitude col %d printed %d for %d, the sum unchanged: the row is off by -100 and the change is supported' % (n, k, j + 1, old + 100, old))
    fail('A', n, k); exp['wrongAE'] += 1; exp['H'].append([n, k, j + 1, 'off']); exp['supported'].append([n, k, j + 1, old]); exp['x1_less_x2'] += -100 / radius(k)
    p1 = (n, k, j, old)
    # 2 an adding slip carried on
    n, k = row(lambda r, n, k: sum(1 for c in r['a'] if c is not None) >= 3 and k <= 8)
    r = W[n]['rows'][k]; t0 = r['T']; r['S'] -= 10; r['T'] = int(round(1000.0 * r['S'] / radius(k))); dT = r['T'] - t0
    W[n]['total_tang'] += dT; W[n]['sines'] += dT
    words.append('2  A    table %d ring %d: sum of perpendiculars 10 short, carried on (quotient changed by %d)' % (n, k, dT))
    fail('A', n, k); exp['wrongAE'] += 1; exp['x1_less_x2'] += -10 / radius(k)
    # 3 a division slip carried on
    n, k = row(lambda r, n, k: True)
    W[n]['rows'][k]['T'] += 100; W[n]['total_tang'] += 100; W[n]['sines'] += 100
    words.append('3  B    table %d ring %d: quotient .100 too large, carried on' % (n, k)); fail('B', n, k); exp['wrongAE'] += 1
    # 4 a column of quotients wrongly added, carried on
    n = tlevel[0]; W[n]['total_tang'] -= 20; W[n]['sines'] -= 20
    words.append('4  C    table %d: total of tangents .020 short, carried on' % n); fail('C', n); exp['wrongAE'] += 1
    # 5 a row of differences wrongly added, carried on
    n, k = row(lambda r, n, k: sum(1 for d in r['d'] if d is not None) >= 2)
    W[n]['rows'][k]['D'] += 3; W[n]['total_diff'] += 3; W[n]['foot'] += 3; W[n]['sines'] -= 3
    words.append('5  Drow table %d ring %d: sum of differences 3 too large, carried on' % (n, k)); fail('Drow', n, k); exp['wrongAE'] += 1
    # 6 the column of differences wrongly added (foot and line alike), carried on
    n = tlevel[1]; W[n]['total_diff'] += 10; W[n]['foot'] += 10; W[n]['sines'] -= 10
    words.append('6  Dcol table %d: total of differences .010 too large at the foot and in the line, carried on' % n); fail('Dcol', n); exp['wrongAE'] += 1
    # 7 the subtraction wrong, carried on
    n = tlevel[2]; W[n]['sines'] += 1000
    words.append('7  E    table %d: sum of sines 1.000 too large, carried on' % n); fail('E', n); exp['wrongAE'] += 1
    # 8 a difference left out; 9 a difference half as large again (sums follow)
    n, k = row(lambda r, n, k: sum(1 for d in r['d'] if d is not None) >= 3 and any(d is not None and d >= 6 for d in r['d']))
    r = W[n]['rows'][k]; j = [i for i, d in enumerate(r['d']) if d is not None and d >= 6][0]; d0 = r['d'][j]
    r['d'][j] = None; r['D'] -= d0; W[n]['total_diff'] -= d0; W[n]['foot'] -= d0; W[n]['sines'] += d0
    words.append('8  H    table %d ring %d col %d: difference %d left blank (sums follow)' % (n, k, j + 1, d0)); exp['H'].append([n, k, j + 1, 'left out'])
    n, k = row(lambda r, n, k: any(d is not None and d >= 30 for d in r['d']))
    r = W[n]['rows'][k]; j = [i for i, d in enumerate(r['d']) if d is not None and d >= 30][0]; d0 = r['d'][j]; d1 = int(d0 * 1.5)
    r['d'][j] = d1; r['D'] += d1 - d0; W[n]['total_diff'] += d1 - d0; W[n]['foot'] += d1 - d0; W[n]['sines'] -= d1 - d0
    words.append('9  H    table %d ring %d col %d: difference %d for %d (sums follow)' % (n, k, j + 1, d1, d0)); exp['H'].append([n, k, j + 1, 'off'])
    # 11 a printed SUM misprinted, the quotient made from the right sum (not carried): two checks, one figure
    n, k = row(lambda r, n, k: sum(1 for c in r['a'] if c is not None) >= 3)
    W[n]['rows'][k]['S'] += 100
    words.append('11 A+B  table %d ring %d: the printed sum 100 too large, the quotient from the right sum: A and B fail, ONE wrong figure' % (n, k))
    fail('A', n, k); fail('B', n, k); exp['wrongAE'] += 1; exp['x1_less_x2'] += 100 / radius(k)
    # 12 a QUOTIENT misprinted, the total right: B and C fail, one figure
    n = tlevel[3]; k = rnd.choice(sorted(W[n]['rows'])); W[n]['rows'][k]['T'] += 7
    words.append('12 B+C  table %d ring %d: the quotient .007 too large, the total as it should be: B and C fail, ONE wrong figure' % (n, k))
    fail('B', n, k); fail('C', n); exp['wrongAE'] += 1
    # 13 a row's sum of differences misprinted, the total right: Drow and Dcol fail, one figure
    n = tlevel[4]; k = rnd.choice([k for k in sorted(W[n]['rows']) if sum(1 for d in W[n]['rows'][k]['d'] if d is not None) >= 2]); W[n]['rows'][k]['D'] += 2
    words.append('13 Drow+Dcol table %d ring %d: the row\'s sum of differences 2 too large, the total as it should be: ONE wrong figure' % (n, k))
    fail('Drow', n, k); fail('Dcol', n); exp['wrongAE'] += 1
    # 14 the foot of a column unlike the line below it, in the first print
    n = tlevel[5]; W[n]['foot'] -= 1
    words.append('14 Dfoot table %d: the foot of the column of differences .001 less than the line below' % n); fail('Dfoot', n); exp['wrongAE'] += 1
    # the collection as the tables now stand, then 10: one figure wrongly carried (the sums follow)
    for m in W:
        C['rows'][m]['v'] = W[m]['sines']
    n = rnd.choice(sorted(W)); C['rows'][n]['v'] += 30; resum(C)
    words.append('10 F    table %d: sum of sines carried .030 too large into the collection (its sums follow)' % n); fail('F', n); exp['wrongF'] += 1
    return words, exp, p1, tlevel[6], pool


def plant2(W, C, rnd):
    words = []; exp = dict(failed=[], wrongAE=2, wrongF=2, H=[], supported=[], told=False)
    n = rnd.choice([t for t in sorted(W) if W[t]['total_diff'] is not None]); k = sorted(W[n]['rows'])[1]; k2 = max(W[n]['rows']) + 1
    W[n]['ringname'][k] = k2
    words.append('15 ring table %d: ring %d stands as ring %d in the table of sums (its printed radius is ring %d\'s)' % (n, k, k2, k))
    exp['failed'] += [['A', n, k], ['A', n, k2], ['R', n, k2]]
    m = rnd.choice([t for t in sorted(W) if t != n and C['rows'][t]['v'] != 0]); C['rows'][m]['sign'] = 'N' if C['rows'][m]['sign'] == 'A' else 'A'
    words.append('16 sign table %d: its letter in the collection typed wrong (the printed sums as before)' % m)
    o = C['rows'][m]['obs']; exp['failed'] += [['F', None, 'collection: SUM %s A' % o], ['F', None, 'collection: SUM %s N' % o]]
    return words, exp


def write(folder, W, C, star=None):
    os.makedirs(folder, exist_ok=True)
    for n in W:
        ks = sorted(W[n]['rows'])
        with open('%s/alt-%02d.txt' % (folder, n), 'w') as f:
            f.write('TITLE made-up table %d\nPAGE 0\n' % n)
            for k in ks:
                r = W[n]['rows'][k]; cells = ['-' if c is None else str(c) for c in r['a']]
                if star and star[:2] == (n, k):
                    cells[star[2]] = '%d*%d' % (star[3], star[4])
                f.write('R %d | %s | %s\n' % (k, ' '.join(cells), rad_str(k)))
        with open('%s/sum-%02d.txt' % (folder, n), 'w') as f:
            f.write('TITLE made-up sums %d\nPAGE 0\n' % n)
            seenD = False
            for i, k in enumerate(ks):
                r = W[n]['rows'][k]
                Ds = '-' if r['D'] is None else tstr(r['D'], not seenD); seenD = seenD or r['D'] is not None
                f.write('R %d | %s | %d | %s | %s | %s\n' % (W[n]['ringname'].get(k, k), rad_str(k), r['S'], tstr(r['T'], i == 0), ' '.join('-' if c is None else str(c) for c in r['d']), Ds))
            td = '-' if W[n]['total_diff'] is None else tstr(W[n]['total_diff']); ft = '-' if W[n]['foot'] is None else tstr(W[n]['foot'])
            f.write('TOTAL tang %s\nTOTAL diff %s\nFOOT diff %s\nSINES %s\n' % (tstr(W[n]['total_tang']), td, ft, tstr(W[n]['sines'])))
    with open('%s/collect.txt' % folder, 'w') as f:
        for n in sorted(C['rows']):
            r = C['rows'][n]; f.write('C %d %s %s %s\n' % (n, tstr(r['v']), r['sign'], r['obs']))
        for lab, v in C['sums'].items():
            f.write('%s %s\n' % (lab, tstr(v)))


def main():
    out, seed = sys.argv[1], int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'none'
    noise = float(sys.argv[4]) if len(sys.argv) > 4 else 0.03
    W, C = make(seed, noise); rnd = random.Random(seed + 1)
    words = []; E = dict(a=dict(failed=[], wrongAE=0, wrongF=0, H=[], supported=[], x1_less_x2=0.0), b=None, b_face=None, compare=0, starred=[], noise=noise, mode=mode)
    star = None
    if mode == 'plant':
        words, ea, (n, k, j, old), tfoot, pool = plant(W, C, rnd); E['a'] = ea
    elif mode == 'plant2':
        words, ea = plant2(W, C, rnd); E['a'] = ea
    write(out + '/a1778', W, C)
    W2 = copy.deepcopy(W); C2 = copy.deepcopy(C); eb = copy.deepcopy(E['a'])
    if mode == 'plant':
        # the second print: the misprinted altitude mended; a new misprint; a foot unlike its line; a starred figure
        W2[n]['rows'][k]['a'][j] = old
        eb['failed'].remove(['A', n, k]); eb['wrongAE'] -= 1; eb['H'].remove([n, k, j + 1, 'off']); eb['supported'].remove([n, k, j + 1, old]); eb['x1_less_x2'] -= -100 / radius(k)
        words.append('second print: table %d ring %d col %d: the altitude mended to %d' % (n, k, j + 1, old))
        taken = set((f[1], f[2]) for f in eb['failed'])

        def pick(g):
            for t in pool:
                for kk in sorted(W2[t]['rows']):
                    r = W2[t]['rows'][kk]
                    if (t, kk) in taken or (t, kk) == (n, k) or any(h[0] == t and h[1] == kk for h in eb['H']):
                        continue
                    for jj, d in enumerate(r['d']):
                        if d is not None and d >= 40 and klass(d, r['a'][jj] + g, radius(kk)) == 'off' and klass(d, r['a'][jj], radius(kk)) == 'agrees':
                            taken.add((t, kk)); return t, kk, jj
            raise SystemExit('no place for the second print\'s plants')
        t, kk, jj = pick(50); o2 = W2[t]['rows'][kk]['a'][jj]; W2[t]['rows'][kk]['a'][jj] = o2 + 50
        words.append('second print: table %d ring %d col %d: a new misprint, %d for %d (the row off by -50, the change supported)' % (t, kk, jj + 1, o2 + 50, o2))
        eb['failed'].append(['A', t, kk]); eb['wrongAE'] += 1; eb['H'].append([t, kk, jj + 1, 'off']); eb['supported'].append([t, kk, jj + 1, o2]); eb['x1_less_x2'] += -50 / radius(kk)
        W2[tfoot]['foot'] -= 1
        words.append('second print: Dfoot table %d: the foot of the column of differences .001 less than the line below' % tfoot)
        eb['failed'].append(['Dfoot', tfoot, None]); eb['wrongAE'] += 1
        ts, ks, js = pick(60); right = W2[ts]['rows'][ks]['a'][js]; star = (ts, ks, js, right, right + 60)
        words.append('second print: STAR table %d ring %d col %d: set down %d (as the first print), the other reading %d: not judged; on its face the row is off by -60' % (ts, ks, js + 1, right, right + 60))
        E['starred'] = [['A', ts, ks]]
        ef = copy.deepcopy(eb); ef['failed'].append(['A', ts, ks]); ef['wrongAE'] += 1; ef['H'].append([ts, ks, js + 1, 'off']); ef['supported'].append([ts, ks, js + 1, right])
        ef['x1_less_x2'] += -60 / radius(ks)
        E['b_face'] = ef; E['compare'] = 3
    E['b'] = eb
    write(out + '/b1812', W2, C2, star)
    open(out + '/planted.txt', 'w').write('\n'.join(words) + '\n' if words else 'nothing planted\n')
    json.dump(E, open(out + '/planted.json', 'w'), indent=1)
    print('made-up print in', out, 'seed', seed, 'mode', mode, 'noise', noise, 'planted', len(words))


if __name__ == '__main__':
    main()
