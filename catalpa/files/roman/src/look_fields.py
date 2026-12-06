# A look at the fields of one or more countries (roads only): where does the best even spacing fall, and which fields have both arms inside the Roman band?
#   look_fields.py COUNTRY [COUNTRY ...]
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/roman/out/fields/'); BAND = (700.0, 720.0)
def read(c):
    return [r for r in csv.DictReader(open(D + c + '.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
def chance(lo, hi): return (1 / lo - 1 / hi) / (1 / 400.0 - 1 / 1200.0)       # the share of the tried frequencies that lies between two spacings
for c in sys.argv[1:]:
    rows = read(c); S = np.array([[float(r['eS']), float(r['nS'])] for r in rows]); A = np.array([[float(r['eA']), float(r['nA'])] for r in rows]); km = np.array([[float(r['ekm']), float(r['nkm'])] for r in rows])
    inb = (S >= BAND[0]) & (S <= BAND[1]); both = inb.all(1); one = inb.any(1) & ~both
    print(f'{c}: {len(rows)} fields; arms with the best spacing inside {BAND[0]:.0f} to {BAND[1]:.0f} m: {int(inb.sum())} of {inb.size} ({inb.mean():.4f}; by chance {chance(*BAND):.4f}); fields with both arms inside: {int(both.sum())} (by chance {len(rows) * chance(*BAND) ** 2:.1f}); with one: {int(one.sum())}')
    edges = np.arange(400, 1201, 20.0); h = np.histogram(S.ravel(), edges)[0]; ex = np.array([chance(a, a + 20) for a in edges[:-1]]) * S.size
    print('   best spacings in steps of 20 m, count / expected if every tried frequency were as likely:'); print('   ' + ' '.join(f'{int(a)}:{n}/{e:.0f}' for a, n, e in zip(edges[:-1], h, ex)))
    r = h / ex; top = np.argsort(-r)[:5]; print('   the five steps with the largest ratio: ' + ', '.join(f'{int(edges[i])}-{int(edges[i]) + 20} m x{r[i]:.2f}' for i in top))
    if both.any():
        print('   fields with both arms inside (south-west corner; km of road; cross strength; turning; A and spacing of each arm):')
        for r_ in [rows[i] for i in np.flatnonzero(both)]: print(f"      {r_['lat0']} {r_['lon0']} | {float(r_['km']):.0f} | {float(r_['R']):.2f} {float(r_['rho']):+.1f} | {float(r_['eA']):.2f} {float(r_['eS']):.1f} {float(r_['eT']):.1f} | {float(r_['nA']):.2f} {float(r_['nS']):.1f} {float(r_['nT']):.1f}")
