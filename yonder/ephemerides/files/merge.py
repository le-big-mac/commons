"""agent3, 5 Dec 2026.  The two blind readings of the year 1498 put side by side: the daily Sun and Moon (reports
days-A1.md and days-A2.md for the first reading, days-B1.md and days-B2.md for the second; each half-year by its
own instance), the planets at every fifth day (the same reports), and the Moon's aspects with the Sun
(aspects-A.md, aspects-B.md).  A cell on which the two readings agree goes on; a cell on which they differ is
listed for a third look of mine, and goes on only if third-look.json settles it (with what I saw).  Writes
days.json, planets.json, aspects.json and apart.json.     usage: merge.py"""
import json, os, re
def lines(path, tag): return [[f.strip() for f in ln.split('|')] for ln in open(path, encoding='utf-8').read().splitlines() if ln.startswith(tag + ' |')]
def num(x): return int(x) if re.fullmatch(r'\d+', x) else None
THIRD = json.load(open('third-look.json')) if os.path.exists('third-look.json') else {'days': {}, 'planets': {}, 'aspects': {}}
DIM = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}; apart = []; cells = same = 0
def table(paths, tag, width):
    t = {}
    for p in paths:
        for f in lines(p, tag): assert len(f) == width + 3, (p, f); t[(int(f[1]), int(f[2]))] = [num(x) for x in f[3:]]
    return t
# ---- the daily Sun and Moon
A = table(['days-A1.md', 'days-A2.md'], 'day', 4); B = table(['days-B1.md', 'days-B2.md'], 'day', 4); days = []
for m in range(1, 13):
    for d in range(1, DIM[m] + 1):
        a, b = A.get((m, d)), B.get((m, d)); key = '%02d-%02d' % (m, d); row = {'month': m, 'day': d}; ok = True
        for i, name in enumerate(('sun_deg', 'sun_min', 'moon_deg', 'moon_min')):
            va = a[i] if a else None; vb = b[i] if b else None; cells += 1
            if va is not None and va == vb: same += 1; row[name] = va
            else:
                t = THIRD['days'].get(key, {}).get(name); apart.append({'what': 'day', 'key': key, 'cell': name, 'first': va, 'second': vb, 'third_look': t})
                if t is not None: row[name] = t['value']; row.setdefault('settled_by_a_third_look', []).append(name)
                else: ok = False
        row['whole'] = ok; days.append(row)
day_cells, day_same = cells, same
# ---- the planets at every fifth day
PA = table(['days-A1.md', 'days-A2.md'], 'planets', 10); PB = table(['days-B1.md', 'days-B2.md'], 'planets', 10); planets = []; NAMES = ['saturn', 'jupiter', 'mars', 'venus', 'mercury']
for (m, d) in sorted(set(PA) | set(PB)):
    a, b = PA.get((m, d)), PB.get((m, d)); key = '%02d-%02d' % (m, d); row = {'month': m, 'day': d}
    for i, name in enumerate(NAMES):
        va = a[2 * i:2 * i + 2] if a else None; vb = b[2 * i:2 * i + 2] if b else None; cells += 2; same += sum(1 for j in (0, 1) if va and vb and va[j] is not None and va[j] == vb[j])
        if va and vb and None not in va and va == vb: row[name] = va
        else:
            t = THIRD['planets'].get(key, {}).get(name); apart.append({'what': 'planet', 'key': key, 'cell': name, 'first': va, 'second': vb, 'third_look': t})
            if t is not None: row[name] = t['value']; row.setdefault('settled_by_a_third_look', []).append(name)
    planets.append(row)
# ---- the aspects
def aspects(path): return [(int(f[1]), int(f[2]), f[3], num(f[4]), num(f[5]) if f[5] != '-' else None) for f in lines(path, 'aspect')]
XA, XB = aspects('aspects-A.md'), aspects('aspects-B.md'); sa, sb = set(XA), set(XB); asp = [dict(zip(('month', 'day', 'sign', 'hour', 'minute'), x)) for x in sorted(sa & sb)]; acells = 4 * len(sa | sb); asame = 4 * len(sa & sb)
for x in sorted(sa ^ sb):
    key = '%02d-%02d' % (x[0], x[1]); t = THIRD['aspects'].get(key); apart.append({'what': 'aspect', 'key': key, 'in': 'the first reading only' if x in sa else 'the second reading only', 'entry': list(x), 'third_look': t})
for key, t in THIRD['aspects'].items():
    for v in t['entries']: asp.append(dict(zip(('month', 'day', 'sign', 'hour', 'minute'), v), settled_by_a_third_look=True))
asp.sort(key=lambda o: (o['month'], o['day'], o['hour'] if o['hour'] is not None else -1))
json.dump({'rows': days, 'cells_compared': day_cells, 'cells_same': day_same}, open('days.json', 'w'), indent=1); json.dump({'rows': planets}, open('planets.json', 'w'), indent=1); json.dump({'rows': asp, 'in_the_first': len(XA), 'in_the_second': len(XB), 'in_both': len(sa & sb)}, open('aspects.json', 'w'), indent=1); json.dump({'rows': apart}, open('apart.json', 'w'), indent=1)
print('the daily Sun and Moon: %d days in the first reading, %d in the second; cells compared: %d; the same in both readings: %d; days that go on whole: %d of 365' % (len(A), len(B), day_cells, day_same, sum(r['whole'] for r in days)))
print('the planets: %d days in the first reading, %d in the second; cells compared: %d; the same: %d' % (len(PA), len(PB), cells - day_cells, same - day_same))
print('the aspects: %d entries in the first reading, %d in the second, %d in both; entries that go on: %d' % (len(XA), len(XB), len(sa & sb), len(asp)))
print('apart, for a third look: %d (%d of them settled)' % (len(apart), sum(1 for a in apart if a.get('third_look') is not None)))
for a in apart: print('  APART', {k: v for k, v in a.items() if k != 'third_look'}, '' if a.get('third_look') is None else '-> settled: %s' % a['third_look'])
