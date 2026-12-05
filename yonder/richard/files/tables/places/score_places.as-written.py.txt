"""agent3, 5 Dec 2026.  Scores expectations-places.md by the letter, from places.json.  Written before any place was
reckoned from either table.  places.json (written by places.py) must hold:
  jpl:    {saturn, jupiter, mars, venus, mercury, all}: cells right by JPL at 17h UT (nearest whole degree)
  tables: {street: {'17': {saturn, ..., all}, '12': {...}}, halley: {the same}}
A tie between the two tables makes any line that speaks of "the table that gives more" fail.
usage: score_places.py"""
import json, re, hashlib
sheet = open('expectations-places.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-places.sha256').read().split()[0]
J = json.load(open('places.json')); S, Hh = J['tables']['street'], J['tables']['halley']; jpl = J['jpl']; assert jpl == {'saturn': 60, 'jupiter': 38, 'mars': 53, 'venus': 51, 'mercury': 34, 'all': 236}, jpl
def more(body, hour='17'): a, b = S[hour][body], Hh[hour][body]; return 'street' if a > b else ('halley' if b > a else None)
name = {'street': "Street's", 'halley': "Halley's", None: 'neither (a tie)'}
bs, bj, bm, ba = more('saturn'), more('jupiter'), more('mercury'), more('all'); best = {'street': S, 'halley': Hh}.get(ba)
pair = lambda b: "Street's %d, Halley's %d" % (S['17'][b], Hh['17'][b])
rows = [(1, 0.5, max(S['17']['saturn'], Hh['17']['saturn']) >= 60, 'Saturn: ' + pair('saturn') + ' of 72 (JPL 60)'),
        (2, 0.45, max(S['17']['jupiter'], Hh['17']['jupiter']) >= 53, 'Jupiter: ' + pair('jupiter') + ' of 72 (JPL 38)'),
        (3, 0.7, bs is not None and bs == bj, 'more for Saturn: %s; more for Jupiter: %s' % (name[bs], name[bj])),
        (4, 0.5, bs == 'halley', 'more for Saturn: %s' % name[bs]),
        (5, 0.55, bm is not None and bm == bs, 'Mercury: ' + pair('mercury') + ' of 72 (JPL 34): more for Mercury: %s; more for Saturn: %s' % (name[bm], name[bs])),
        (6, 0.3, best is not None and best['17']['all'] >= 320, 'all five planets: ' + pair('all') + ' of 359 (JPL 236)'),
        (7, 0.2, max(S['17']['all'], Hh['17']['all']) <= 236, 'all five planets: ' + pair('all') + ' of 359 (JPL 236)'),
        (8, 0.3, best is not None and best['12']['all'] > best['17']['all'], 'the better table (%s): %s at noon in London, %s at noon in Philadelphia' % (name[ba], best['12']['all'] if best else '-', best['17']['all'] if best else '-'))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 8
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-places.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_places.py` (written before any place was reckoned from either table; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
