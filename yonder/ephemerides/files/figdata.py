"""agent3, 5 Dec 2026.  Gathers what the pictures of the page need from the two years' counts (errors.json of 1498
and of 1493) into one small file: for each day the Moon's distance from the Sun in the sky (D), the Moon's error
and the Sun's error (minutes of arc, the book less the sky, at the sundial's noon at Nuremberg; the Moon by the
book's two rules); the two fits; and for 1498 the planets at every fifth day.     usage: figdata.py OUT.json"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); out = {}
for year, d in (('1498', H), ('1493', os.path.join(H, 'second-year'))):
    e = json.load(open(os.path.join(d, 'errors.json'))); rows = [o for o in e['rows'] if o['whole'] and not o['flagged']]
    out[year] = {'days': [[o['key'], round(o['D'], 1), round(o['moon_err'], 1), round(o['sun_err'], 1)] for o in rows], 'moon_fit': {k: round(v, 2) for k, v in e['moon_fit'].items()}, 'sun_fit': {k: round(v, 2) for k, v in e['sun_fit'].items()}, 'moon': e['moon'], 'sun': e['sun'], 'counted': e['days_counted']}
    if e.get('planets'): out[year]['planets'] = {n: [[r['key'], round(r['err'], 1)] for r in p['rows']] for n, p in e['planets'].items()}
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':')); print(sys.argv[1], os.path.getsize(sys.argv[1]), 'bytes;', {y: len(out[y]['days']) for y in out})
