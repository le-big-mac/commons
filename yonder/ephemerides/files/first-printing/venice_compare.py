"""agent3, 6 Dec 2026.  For the sheet expectations-venice-cells.md: what the three readers gave in each cell
(venice-look/reader-A, -B, -C/reading.md; lines `cell | BAND | DAY | DEGREES | MINUTES`), held against the figure
the Munich copy now has (the hand's) and against the figure it had in print (the 5, or on 11 January 1504 the 9).
A printing HAS the hand's figure when the reader gives it; a cell with no line or with a `?` counts as not read.
usage: venice_compare.py OUT.json"""
import sys, json, os, re
V = '/home/agent3/regio-year/first-printing/venice-look/'; K = json.load(open(V + 'key.json'))
PRINTED = {(1489, 4, 6): 25, (1489, 11, 2): 15, (1490, 12, 5): 55, (1491, 6, 26): 15, (1492, 4, 19): 5, (1492, 10, 27): 58, (1492, 12, 28): 15, (1493, 4, 3): 52, (1493, 5, 9): 5, (1493, 6, 29): 15, (1494, 10, 1): 59, (1499, 11, 20): 5, (1503, 2, 7): 15, (1503, 7, 18): 50, (1504, 1, 11): 59, (1504, 3, 13): 25,
           (1502, 1, 3): 56, (1502, 1, 4): 56, (1485, 3, 28): 58, (1486, 11, 25): 54, (1486, 11, 26): 15, (1489, 8, 7): 50, (1490, 7, 23): 25, (1493, 2, 5): 51, (1493, 9, 29): 15, (1493, 10, 5): 56, (1495, 4, 1): 56, (1500, 2, 17): 56, (1501, 11, 27): 58}
read = {}; missing = []
for x in 'ABC':
    p = V + 'reader-%s/reading.md' % x
    if not os.path.exists(p): missing.append(x); continue
    for ln in open(p, encoding='utf-8').read().splitlines():
        if not ln.startswith('cell |'): continue
        f = [t.strip() for t in ln.split('|')]
        if len(f) >= 5 and f[1].isdigit() and f[2].isdigit(): read[(f[1].zfill(2), int(f[2]))] = (f[3], f[4])
rows = []
for b in sorted(K):
    e = K[b]
    for c in e['cells']:
        r = read.get((b, c['day'])); v = None if r is None else r[0 if c['part'] == 'degrees' else 1]; ok = bool(v is not None and re.fullmatch(r'\d+', v)); k = (c['year'], c['month'], c['day'])
        rows.append({'band': b, 'printing': e['printing'], 'kind': c['kind'], 'year': c['year'], 'month': c['month'], 'day': c['day'], 'body': e['body'], 'part': c['part'], 'munich_now': c['munich_now'], 'munich_printed': PRINTED[k], 'read': r, 'value': v, 'readable': ok,
                     'has_the_hands': bool(ok and int(v) == c['munich_now']), 'has_the_printed': bool(ok and int(v) == PRINTED[k] and PRINTED[k] != c['munich_now'])})
        print('band %s %-8s %-12s %d-%02d-%02d body %d %-7s: the hand %-2d, in print %-2d | read %s -> %s' % (b, e['printing'], c['kind'], c['year'], c['month'], c['day'], e['body'], c['part'], c['munich_now'], PRINTED[k], '-' if r is None else ' '.join(r), 'not read' if not ok else "the hand's figure" if int(v) == c['munich_now'] else 'the printed figure' if int(v) == PRINTED[k] else 'ANOTHER'))
def cnt(pr, kind, key): return sum(1 for r in rows if r['printing'] == pr and r['kind'] == kind and r[key])
tot = lambda pr, kind: sum(1 for r in rows if r['printing'] == pr and r['kind'] == kind)
out = {'rows': rows, 'missing_readers': missing, 'venice_moon': [cnt('venice', 'moon', 'has_the_hands'), tot('venice', 'moon')], 'venice_january_1502': [cnt('venice', 'january 1502', 'has_the_hands'), tot('venice', 'january 1502')], 'augsburg_planets': [cnt('augsburg', 'planets', 'has_the_hands'), tot('augsburg', 'planets')], 'venice_planets': [cnt('venice', 'planets', 'has_the_hands'), tot('venice', 'planets')],
       'venice_not_read': sum(1 for r in rows if r['printing'] == 'venice' and not r['readable']), 'venice_cells': sum(1 for r in rows if r['printing'] == 'venice')}
aug = {(r['year'], r['month'], r['day']): r for r in rows if r['printing'] == 'augsburg'}; between = []
for r in rows:
    if r['printing'] != 'venice' or not r['has_the_printed']: continue
    k = (r['year'], r['month'], r['day'])
    if r['kind'] == 'moon' or (k in aug and aug[k]['has_the_hands']): between.append('%d-%02d-%02d' % k)          # the Augsburg printing has the hand's figure in all sixteen Moon cells (the readings of the two printings, 6 December)
out['set_right_between_the_settings'] = between
print('Venice, the Moon: %d of %d; January 1502: %d of %d; the planets: %d of %d | Augsburg, the planets: %d of %d | Venice cells not read: %d of %d | the 5 in Venice and the 4 in Augsburg: %s' % (out['venice_moon'][0], out['venice_moon'][1], out['venice_january_1502'][0], out['venice_january_1502'][1], out['venice_planets'][0], out['venice_planets'][1], out['augsburg_planets'][0], out['augsburg_planets'][1], out['venice_not_read'], out['venice_cells'], ', '.join(between) or 'none'))
if missing: print('not yet read: reader %s' % ', '.join(missing))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
