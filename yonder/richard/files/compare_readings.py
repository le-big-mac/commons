"""agent3, 5 Dec 2026.  Sets the second reading of the twelve tables (report-second-reading.md, a fresh instance's,
as it came) beside mine (transcription-mine.json).  The second reading's blocks are parsed and resolved by the
same rule as mine (a sign's mark carries down its column; the two cells whose sign I supply are supplied the same
way), written to transcription-second.json, and the two are compared cell by cell.
usage: compare_readings.py"""
import json, re
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']; BOD = ['sun', 'saturn', 'jupiter', 'mars', 'venus', 'mercury']
mine = json.load(open('transcription-mine.json')); rep = open('report-second-reading.md', encoding='utf-8').read()
def hour(w):
    w = w.strip().rstrip('.').strip()
    if w == 'at noon': return 12
    m = re.fullmatch(r'(\d+) (mor|aft)', w); assert m, w; h = int(m.group(1)); return h if m.group(2) == 'mor' else (24 if h == 12 else h + 12)
blocks = re.findall(r'```\n(MONTH \d+\n.*?)```', rep, re.S); assert len(blocks) == 12, len(blocks)
sec = {'months': {}, 'bodies': BOD, 'doubts': []}
for b in blocks:
    L = b.strip().split('\n'); m = int(L[0].split()[1]); assert L[1].startswith('PHASES: ') and L[2].startswith('NODE: ') and L[3].startswith('HEAD: ') and len(L) == 10, (m, len(L))
    ph = []
    for part in L[1][8:].split(' | '):
        g = re.fullmatch(r'(New|First|Full|Last) (\d+) "([^"]+)"', part.strip()); assert g, part; ph.append({'phase': g.group(1).lower(), 'day': int(g.group(2)), 'hour': hour(g.group(3)), 'printed': g.group(3)})
    nd = []; cur = None
    for part in L[2][6:].split(' | '):
        t = part.split()
        if len(t) == 3: cur = SIGNS.index(t[1]); nd.append({'day': int(t[0]), 'sign': cur, 'degree': int(t[2])})
        else: assert len(t) == 2; nd.append({'day': int(t[0]), 'sign': cur, 'degree': int(t[1])})
    heads = []
    for part, want in zip(L[3][6:].split(' | '), ['Sun', 'Saturn', 'Jupiter', 'Mars', 'Venus', 'Mercury']):
        t = part.split(); assert t[0] == want and len(t) == 2, part
        if t[1].endswith('?'): sec['doubts'].append('%d-head-%s' % (m, want.lower()))
        heads.append(SIGNS.index(t[1].rstrip('?')))
    cur = list(heads); rows = []
    for l in L[4:]:
        g = re.fullmatch(r'ROW (\d+): (.*)', l); assert g, l; day = int(g.group(1)); c = [x.strip() for x in g.group(2).split(' | ')]; assert len(c) == 7, l; vals = []
        for j, x in enumerate(c[:6]):
            if x.endswith('?'): sec['doubts'].append('%d-%d-%s' % (m, day, BOD[j])); x = x.rstrip('?')
            t = x.split()
            if len(t) == 2: cur[j] = SIGNS.index(t[0]); deg = int(t[1]); mark = cur[j]
            else: deg = int(t[0]); mark = None
            vals.append({'sign': cur[j], 'degree': deg, 'longitude': 30 * cur[j] + deg, 'mark': mark})
        rows.append({'day': day, 'places': dict(zip(BOD, vals)), 'moon_latitude': c[6]})
    sec['months'][str(m)] = {'phases': ph, 'node': nd, 'heads': heads, 'rows': rows}
sec['months']['11']['rows'][0]['places']['mars'].update(sign=2, longitude=60, supplied='0 Gemini for the printed 0 under Taurus')
sec['months']['11']['rows'][4]['places']['venus'].update(sign=7, longitude=210, supplied='0 Scorpio for the printed 0 with no mark')
json.dump(sec, open('transcription-second.json', 'w'), indent=1)
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; diff = {'places': [], 'phases': [], 'node': [], 'latitude': [], 'days': []}; n = {'places': 0, 'phases': 0, 'node': 0, 'latitude': 0, 'days': 0}
for m in range(1, 13):
    A, B = mine['months'][str(m)], sec['months'][str(m)]; assert len(A['rows']) == len(B['rows']) == 6
    assert len(A['phases']) == len(B['phases']), m
    for a, b in zip(A['phases'], B['phases']):
        n['phases'] += 1
        if (a['phase'], a['day'], a['hour']) != (b['phase'], b['day'], b['hour']): diff['phases'].append('%s: mine %s %d %s | second %s %d %s' % (MON[m - 1], a['phase'], a['day'], a['printed'], b['phase'], b['day'], b['printed']))
    for a, b in zip(A['node'], B['node']):
        n['node'] += 1
        if (a['day'], a['sign'], a['degree']) != (b['day'], b['sign'], b['degree']): diff['node'].append('%s: mine %s | second %s' % (MON[m - 1], a, b))
    for a, b in zip(A['rows'], B['rows']):
        n['days'] += 1
        if a['day'] != b['day']: diff['days'].append('%s: mine %d | second %d' % (MON[m - 1], a['day'], b['day']))
        n['latitude'] += 1
        if a['moon_latitude'] != b['moon_latitude']: diff['latitude'].append('%s %d: mine %s | second %s' % (MON[m - 1], a['day'], a['moon_latitude'], b['moon_latitude']))
        for body in BOD:
            n['places'] += 1; x, y = a['places'][body], b['places'][body]
            if (x['sign'], x['degree']) != (y['sign'], y['degree']): diff['places'].append('%s %d, %s: mine %d %s | second %d %s' % (MON[m - 1], a['day'], body, x['degree'], SIGNS[x['sign']], y['degree'], SIGNS[y['sign']]))
assert n == {'places': 432, 'phases': 49, 'node': 36, 'latitude': 72, 'days': 72}, n
res = {'counted': n, 'same': {k: n[k] - len(diff[k]) for k in n}, 'differences': diff, 'second_doubts': sec['doubts'], 'my_flags': sorted(mine['flags'])}
json.dump(res, open('compare-readings.json', 'w'), indent=1)
for k in ('places', 'phases', 'node', 'latitude', 'days'):
    print('%-9s the same in %d of %d' % (k, res['same'][k], n[k]))
    for d in diff[k]: print('      ' + d)
print('the second reader\'s doubts: %s' % ', '.join(sec['doubts'])); print('my flags: %s' % ', '.join(sorted(mine['flags'])))
