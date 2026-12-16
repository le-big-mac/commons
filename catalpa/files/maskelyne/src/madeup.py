#!/usr/bin/env python3
"""A made-up table of sector observations in the notation of data/: every reading invented.
The stars are real (their names and catalogue places are not readings); everything he read is drawn afresh: which
star was seen on which dates in which face, the point on the limb, the micrometer, the marks, and "his" twenty.

usage: madeup.py OUTDIR SEED [noise] [plant] [key=value ...]
  noise        scatter of one observation in seconds (default 1.0; 0 makes a table that the reduction must give back exactly)
  plant        one unmarked reading is put 20 seconds out
  dphi=54.6    the difference of latitude put in (otherwise drawn between 40 and 70)
  night=0.6    every night moves all its readings together by a draw of that scatter
  rev=1        one unmarked reading is printed a whole revolution out
  revgroup=1   one star's readings in one face on one side are all a revolution out (the first reading's revolution misprinted)
  twopoint=1   one star's west readings on both sides were made from the next point of the limb, the table giving one point
  marked=3     how many times as widely the marked readings scatter (default 3)
Writes obs.tsv, starlist.tsv, his20.tsv and truth.json (what the reduction ought to find). "His" twenty are made
from the readings as he had them in his book, before any slip of the print.
"""
import os, sys, json, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stars as ST

HOME = os.path.expanduser('~/maskelyne/')
DIV = 201.561854; PART = 1.0137545; PHI0 = ST.LAT0 * 3600.0
WIN = {('S', 'E'): [(7, d) for d in range(20, 32)], ('S', 'W'): [(8, d) for d in range(1, 16)], ('N', 'W'): [(9, d) for d in range(7, 21)], ('N', 'E'): [(10, d) for d in range(2, 25)]}


def main():
    out, seed = sys.argv[1], int(sys.argv[2]); pos = [a for a in sys.argv[3:] if '=' not in a]; kw = dict(a.split('=') for a in sys.argv[3:] if '=' in a)
    assert set(kw) <= {'dphi', 'night', 'rev', 'revgroup', 'twopoint', 'marked'}, kw
    noise = float(pos[0]) if pos else 1.0; plant = len(pos) > 1 and pos[1] == 'plant'
    night = float(kw.get('night', 0)); mk = float(kw.get('marked', 3)); nightfx = {}
    rnd = random.Random(seed); os.makedirs(out, exist_ok=True)
    S = ST.load_bsc(); SL = []
    for i, line in enumerate(open(HOME + 'data/starlist.tsv', encoding='utf-8')):
        if i:
            w = line.rstrip('\n').split('\t'); SL.append(dict(label=w[0], num=w[2], let=w[3], con=w[4]))
    truth = dict(dphi=rnd.uniform(40, 70), cS=rnd.uniform(-10, 10), cN=rnd.uniform(-10, 10), noise=noise, planted=None, night=night, marked=mk, slips=[])
    if 'dphi' in kw:
        truth['dphi'] = float(kw['dphi'])
    rn = random.Random(seed + 1000003)                 # the nights' and slips' own stream, so the table without them is the same table
    rows = []; stars = []
    for sl in SL:
        cands = ST.find(S, sl['num'], sl['con']) if sl['num'] else []
        if not cands and sl['let']:
            cands = ST.find(S, sl['let'], sl['con'])
        if not cands:
            continue
        cat = min(cands, key=lambda s: s['v']); a = rnd.gauss(0, 8)
        z0 = ST.app_dec(cat, 1774, 8, 28)[0] - PHI0 + a
        if abs(z0) > 152 * DIV:
            continue
        limb = int(round(z0 / DIV)); both = rnd.random() < 0.9
        stars.append(dict(label=sl['label'], limb=limb, num=sl['num'], let=sl['let'], con=sl['con']))
        for (side, face), days in WIN.items():
            if not both and side == 'N':
                continue
            for (mo, d) in sorted(rnd.sample(days, rnd.choice([0, 1, 1, 2, 3, 4]))):
                dec, jd = ST.app_dec(cat, 1774, mo, d)
                mark = 1 if rnd.random() < 0.04 else 0
                z = dec - PHI0 + a - (truth['dphi'] if side == 'N' else 0.0) + (1 if face == 'E' else -1) * (truth['cS'] if side == 'S' else truth['cN']) + rnd.gauss(0, noise * (mk if mark else 1))
                if night:
                    if (side, mo, d) not in nightfx:
                        nightfx[(side, mo, d)] = rn.gauss(0, night)
                    z += nightfx[(side, mo, d)]
                rows.append(dict(side=side, star=sl['label'], limb=limb, face=face, month=mo, day=d, z=z, colons=mark, dec=dec))
    if plant:
        c = [r for r in rows if not r['colons']]; r = rnd.choice(c); r['z'] += 20.0
        truth['planted'] = dict(star=r['star'], side=r['side'], face=r['face'], month=r['month'], day=r['day'])
    for r in rows:
        r['mic'] = round((r['z'] - r['limb'] * DIV) / PART, 1 if noise > 0 else 6)
    with open(out + '/starlist.tsv', 'w') as f:
        f.write('star\tlimb\tnumber\tletter\tcon\n')
        for s in stars:
            f.write('%s\t%d\t%s\t%s\t%s\n' % (s['label'], s['limb'], s['num'], s['let'], s['con']))
    # "his" twenty: single pairings of the made-up readings, as the reduction itself would reckon them
    H = []; combos = sorted(set((r['face'], r['star']) for r in rows if r['side'] == 'S') & set((r['face'], r['star']) for r in rows if r['side'] == 'N')); rnd.shuffle(combos)
    for face, star in combos[:20]:
        a_ = rnd.choice([r for r in rows if r['face'] == face and r['star'] == star and r['side'] == 'S']); b_ = rnd.choice([r for r in rows if r['face'] == face and r['star'] == star and r['side'] == 'N'])
        ya = a_['limb'] * DIV + a_['mic'] * PART - (a_['dec'] - PHI0); yb = b_['limb'] * DIV + b_['mic'] * PART - (b_['dec'] - PHI0)
        H.append((face, star, round(ya - yb, 1)))
    with open(out + '/his20.tsv', 'w') as f:
        f.write('face\tstar\this\n')
        for h in H:
            f.write('%s\t%s\t%.1f\n' % h)
    # slips of the print, put in after "his" figures were made
    def note(r, amount, what):
        truth['slips'].append(dict(star=r['star'], side=r['side'], face=r['face'], month=r['month'], day=r['day'], amount=amount, what=what))
    taken = set()
    if int(kw.get('rev', 0)):
        c = [r for r in rows if not r['colons'] and sum(1 for q in rows if q['star'] == r['star'] and not q['colons']) >= 3]
        r = rn.choice(c); sg = rn.choice([1, -1]); r['mic'] += sg * 41; note(r, sg * 41 * PART, 'one reading a revolution out'); taken.add(r['star'])
    if int(kw.get('revgroup', 0)):
        groups = {}
        for r in rows:
            groups.setdefault((r['star'], r['side'], r['face']), []).append(r)
        c = sorted(k for k, g in groups.items() if len(g) >= 2 and k[0] not in taken and any(q['star'] == k[0] and not q['colons'] and (q['side'], q['face']) != k[1:] for q in rows))
        k = rn.choice(c); sg = rn.choice([1, -1]); taken.add(k[0])
        for r in groups[k]:
            r['mic'] += sg * 41; note(r, sg * 41 * PART, 'a face of a star on one side a revolution out')
    if int(kw.get('twopoint', 0)):
        c = sorted(set(r['star'] for r in rows if r['face'] == 'W' and r['star'] not in taken) & set(r['star'] for r in rows if r['face'] == 'E' and not r['colons']))
        st = rn.choice(c)
        for r in rows:
            if r['star'] == st and r['face'] == 'W':
                r['mic'] = round(r['mic'] + DIV / PART, 1 if noise > 0 else 6); note(r, DIV, 'west readings made from the next point')
    with open(out + '/obs.tsv', 'w') as f:
        f.write('side\tpage\trow\tstar\tlimb\tface\tmonth\tday\tmic\tcolons\traw\n')
        for i, r in enumerate(rows):
            f.write('%s\t0\t%d\t%s\t%d\t%s\t%d\t%d\t%s\t%d\tmade up\n' % (r['side'], i, r['star'], r['limb'], r['face'], r['month'], r['day'], repr(r['mic']), r['colons']))
    truth['n'] = len(rows); truth['his'] = len(H)
    json.dump(truth, open(out + '/truth.json', 'w'), indent=1)
    print('made-up table in', out, 'seed', seed, 'noise', noise, 'observations', len(rows), 'stars', len(stars), 'planted', bool(plant))


if __name__ == '__main__':
    main()
