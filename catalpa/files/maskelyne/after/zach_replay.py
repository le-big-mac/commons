#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet): Zach's way of 1814 made again with today's star places, and his table beside.

His way, as his pp. 688-690 show it: every observation used (the marked too); for each star at each station the
mean of the readings with the limb east and the mean with it west, each reading first freed of the star's changes
of place; half their difference is that star's "error of collimation" at that station; the star's zenith distance
at the station is the middle of the two means, or, where a star was seen in one face only, its mean with the
station's mean collimation taken off or put on; the arc is south less north; the result is the plain mean of the
arcs, every star alike.

usage: zach_replay.py VARIANT [DATA]
  as-printed   the readings as typed (data/)
  zach         his corrections of p. 692 laid on: xi Draconis's two south-side west readings three revolutions
               north; 33 Cygni's "3,1" of 31 July read "1,3"; rho Cassiopeiae's west readings read from 8S with the
               letter N (south side "N 2.14,4", north side "N 1.18,7" and so on) in place of my 7S with the letter S
  zach-rho7S   his corrections for xi Draconis and 33 Cygni, my point 7S for rho Cassiopeiae
  made         a made-up table (DATA = its folder): the mean of the arcs is held to the difference put in
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import reduce as R

H = os.path.expanduser('~/maskelyne/'); L = []


def pr(s=''):
    print(s); L.append(s)


def table(p):
    out = []; head = None
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        w = line.rstrip('\n').split('\t')
        if head is None:
            head = w; continue
        out.append(dict(zip(head, w + [''] * (len(head) - len(w)))))
    return out


def correct(O, variant):
    """lay Zach's corrections on the typed readings; returns what was changed"""
    notes = []
    for o in O:
        if o['star'] == 'xi Dra' and o['side'] == 'S' and o['face'] == 'W':
            notes.append('xi Dra south west %d-%02d: %.1f parts -> %.1f (three revolutions north)' % (o['month'], o['day'], o['mic'], o['mic'] + 123.0)); o['mic'] += 123.0
        if o['star'] == '33 Cyg' and o['side'] == 'S' and o['face'] == 'E' and (o['month'], o['day']) == (7, 31):
            assert abs(o['mic'] - 44.1) < 1e-9, o['mic']
            notes.append('33 Cyg south east 7-31: %.1f parts -> %.1f ("3,1" read "1,3")' % (o['mic'], o['mic'] - 1.8)); o['mic'] -= 1.8
        if variant == 'zach' and o['star'] == '7 rho Cas' and o['face'] == 'W':
            assert o['limb'] == -7 and o['mic'] < 0
            # mine: point 7S, letter S, the printed revolutions and parts. His: point 8S, letter N; on the north side one revolution where the print has three
            parts = -o['mic']; rev = int(parts // 41); p = parts - 41 * rev
            newrev = rev if o['side'] == 'S' else rev - 2
            notes.append('7 rho Cas %s west %d-%02d: 7S, S %d rev %.1f -> 8S, N %d rev %.1f' % (o['side'], o['month'], o['day'], rev, p, newrev, p)); o['limb'] = -8; o['mic'] = newrev * 41 + p
    return notes


def his_way(O):
    """-> per star: dict(S=(z, how, n), N=..., arc), station collimation means, per-star collimations"""
    stars = sorted(set(o['star'] for o in O if o['y'] is not None)); coll = {'S': {}, 'N': {}}; mean = {}
    for st in stars:
        for side in 'SN':
            e = [o['y'] for o in O if o['star'] == st and o['side'] == side and o['face'] == 'E' and o['y'] is not None]
            w = [o['y'] for o in O if o['star'] == st and o['side'] == side and o['face'] == 'W' and o['y'] is not None]
            mean[(st, side)] = (sum(e) / len(e) if e else None, sum(w) / len(w) if w else None, len(e) + len(w))
            if e and w:
                coll[side][st] = 0.5 * (sum(e) / len(e) - sum(w) / len(w))
    cm = {side: sum(coll[side].values()) / len(coll[side]) for side in 'SN'}
    out = {}
    for st in stars:
        z = {}
        for side in 'SN':
            me, mw, n = mean[(st, side)]
            if me is not None and mw is not None:
                z[side] = (0.5 * (me + mw), 'both faces', n)
            elif me is not None:
                z[side] = (me - cm[side], 'east only', n)
            elif mw is not None:
                z[side] = (mw + cm[side], 'west only', n)
        if 'S' in z and 'N' in z:
            out[st] = dict(S=z['S'], N=z['N'], arc=z['S'][0] - z['N'][0])
    return out, cm, coll


def main():
    variant = sys.argv[1]
    if variant == 'made':
        R.DATA = sys.argv[2].rstrip('/') + '/'
    O, SL = R.load(); notes = []
    if variant in ('zach', 'zach-rho7S'):
        notes = correct(O, variant)
    ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
    pr('== variant: %s' % variant)
    for nt in notes:
        pr('   changed: ' + nt)
    A, cm, coll = his_way(O)
    arcs = [v['arc'] for v in A.values()]; m = sum(arcs) / len(arcs); sd = math.sqrt(sum((a - m) ** 2 for a in arcs) / (len(arcs) - 1))
    pr('his way with today\'s star places: %d stars; the plain mean of their arcs %.3f" (scatter of one star\'s arc %.2f", so the mean\'s error %.2f"); the arcs run from %.2f" to %.2f"' % (len(arcs), m, sd, sd / math.sqrt(len(arcs)), min(arcs), max(arcs)))
    pr('mean collimation: south %.2f" (%d stars), north %.2f" (%d stars)' % (cm['S'], len(coll['S']), cm['N'], len(coll['N'])))
    f = R.fit(O); fa = R.fit(O, weight=lambda o: 1.0)
    pr('R1 on these readings (the marked left out): %.2f" (formal error %.2f", scatter %.2f"); with the marked in at full weight: %.2f"' % (f['dphi'], f['se'], f['rms'], fa['dphi']))
    J = dict(variant=variant, mean=m, sd=sd, n=len(arcs), cS=cm['S'], cN=cm['N'], R1=f['dphi'], R1_se=f['se'], R1_rms=f['rms'], R1_all=fa['dphi'], arcs={k: v['arc'] for k, v in A.items()})
    if variant == 'made':
        T = json.load(open(R.DATA + 'truth.json')); pr('put in: %.3f; his way gives %.3f; R1 %.3f' % (T['dphi'], m, f['dphi'])); return
    Z = table(H + 'after/zachdata/zach-690.tsv'); C = table(H + 'after/zachdata/zach-689.tsv')
    pr('star            his arc   mine     mine less his    (how the star stands at each station, mine)')
    d = []
    for z in Z:
        if not z['arc']:
            continue
        a = A.get(z['label'])
        if a is None:
            pr('   %-12s %6.2f%-2s   not in mine' % (z['label'], float(z['arc']), z['mark'])); continue
        d.append((a['arc'] - float(z['arc']), z['label']))
        pr('   %-12s %6.2f%-2s %6.2f   %+6.2f           south %s (%d), north %s (%d)' % (z['label'], float(z['arc']), z['mark'], a['arc'], a['arc'] - float(z['arc']), a['S'][1], a['S'][2], a['N'][1], a['N'][2]))
    dv = [x for x, _ in d]; md = sum(dv) / len(dv); rms = math.sqrt(sum((x - md) ** 2 for x in dv) / (len(dv) - 1))
    pr('mine less his over %d stars: mean %+.3f", scatter %.2f"; the largest: %s' % (len(dv), md, rms, ', '.join('%s %+.2f' % (s, x) for x, s in sorted(d, key=lambda t: -abs(t[0]))[:5])))
    his_mean = sum(float(z['arc']) for z in Z if z['arc']) / sum(1 for z in Z if z['arc'])
    pr('his mean %.3f"; mine by his way %.3f"; the difference %+.3f"' % (his_mean, m, m - his_mean))
    dc = []
    for r in C:
        c = coll[r['side']].get(r['label'])
        if c is not None:
            dc.append((c - float(r['coll']), r['side'], r['label']))
    pr('collimation star by star, mine less his: %d pairs, mean %+.3f", root mean square %.2f"; the largest: %s' % (len(dc), sum(x for x, _, _ in dc) / len(dc), math.sqrt(sum(x * x for x, _, _ in dc) / len(dc)),
       ', '.join('%s %s %+.2f' % (s, l, x) for x, s, l in sorted(dc, key=lambda t: -abs(t[0]))[:5])))
    J['mine_less_his'] = dict(mean=md, sd=rms, each={s: x for x, s in d}); J['coll'] = {'%s %s' % (s, l): x for x, s, l in dc}
    json.dump(J, open(H + 'after/out/zach-%s.json' % variant, 'w'), indent=1, default=float)
    open(H + 'after/out/zach-%s.out' % variant, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
