# After the checker's fourth report (check-orient-4.md, on the dates sheet): its main figures reckoned again with my own program.  Made after the sealed scoring of the dates sheet; nothing here is sealed.
#   look4.py > look4.out
import sys, os, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates')
import ostat, score_dates as sd
rows = sd.read(D + 'out/axes'); print(f'dated usable outlines: {len(rows)}')
PER = [('to 1299', 0, 1299), ('1300 to 1499', 1300, 1499), ('1500s', 1500, 1599), ('1600s', 1600, 1699), ('1700s', 1700, 1799), ('1800s', 1800, 1899), ('1901 on', 1901, 2026)]
inp = lambda p: (lambda r: p[1] <= r['year'] <= p[2])
print('\n1. EACH PERIOD LESS THE ONE BEFORE, east share, inside countries with 50 rows or more of each; ranges by squares drawn again')
for a, b in zip(PER[:-1], PER[1:]):
    r = sd.within(rows, inp(b), inp(a), sd.east, 50); d, lo, hi, gs, na, nb, per = r; print(f'   {b[0]:13s} less {a[0]:13s} {d:+.3f} ({lo:+.3f} to {hi:+.3f}); {len(gs)} countries: ' + ', '.join(f'{g} {per[g][0] - per[g][1]:+.2f}' for g in gs))
print('\n2. BY PERIOD, all countries together: rows, fitted peak share, s.d.; and the Netherlands\' and France\'s east share')
for lab, a, b in PER:
    az = np.array([r['az'] for r in rows if a <= r['year'] <= b]); m = ostat.mixture(az)
    nl = np.array([r['az'] for r in rows if a <= r['year'] <= b and r['country'] == 'netherlands']); fr = np.array([r['az'] for r in rows if a <= r['year'] <= b and r['country'] == 'france'])
    print(f'   {lab:13s} {len(az):6d}  share {m["w"]:.2f}  s.d. {m["sigma"]:4.1f}   Netherlands {sd.east(nl):.3f} ({len(nl)})   France {sd.east(fr):.3f} ({len(fr)})')
print('\n3. THE CONFESSIONS IN GERMANY, built 1700 to 1899: east share (outlines)')
g = [r for r in rows if r['country'] == 'germany' and 1700 <= r['year'] <= 1899]
def sh(sel): a = np.array([r['az'] for r in g if sel(r)]); return f'{sd.east(a):.3f} ({len(a)})'
print(f'   all Germany: Catholic {sh(lambda r: r["den"] in sd.CATH)}, Protestant {sh(lambda r: r["den"] in sd.PROT)}')
print(f'   north of 51 north: Catholic {sh(lambda r: r["den"] in sd.CATH and r["lat"] >= 51)}, Protestant {sh(lambda r: r["den"] in sd.PROT and r["lat"] >= 51)}')
print(f'   south of 51 north: Catholic {sh(lambda r: r["den"] in sd.CATH and r["lat"] < 51)}, Protestant {sh(lambda r: r["den"] in sd.PROT and r["lat"] < 51)}')
print('   by tag: ' + ', '.join(f'{t} {sh(lambda r, t=t: r["den"] == t)}' for t in ('lutheran', 'protestant', 'roman_catholic', 'catholic')))
for c, (x, y) in (('france', ('catholic', 'protestant')), ('great-britain', ('anglican', 'roman_catholic')), ('netherlands', ('protestant', 'roman_catholic'))):
    q = [r for r in rows if r['country'] == c and 1600 <= r['year'] <= 1899]; f = lambda t: (lambda a: f'{sd.east(a):.3f} ({len(a)})')(np.array([r['az'] for r in q if r['den'] == t])); print(f'   {c}, built 1600 to 1899: {x} {f(x)}, {y} {f(y)}')
print('\n4. AMONG THE OLD ALONE (built to 1499): the offset with no model by country, range by squares drawn again; east share')
rng = np.random.default_rng(4)
for c in ('germany', 'netherlands', 'poland', 'france', 'norway', 'sweden', 'italy'):
    q = [r for r in rows if r['country'] == c and r['year'] <= 1499]
    if len(q) < 150: continue
    sq = collections.defaultdict(list)
    for r in q: sq[(math.floor(r['lat']), math.floor(r['lon']))].append(r['az'])
    S = [np.array(v) for v in sq.values()]; a = np.concatenate(S); ds = [sd.off(np.concatenate([S[i] for i in rng.integers(0, len(S), len(S))])) for _ in range(400)]; ds = [x for x in ds if not math.isnan(x)]
    print(f'   {c:12s} {len(a):5d} outlines: offset {sd.off(a):+.1f} ({np.percentile(ds, 2.5):+.1f} to {np.percentile(ds, 97.5):+.1f}); east share {sd.east(a):.3f}')
print('\n5. THE OLD LESS BUILT 1500 TO 1699, the offset with no model, inside countries with 200 of each:')
r = sd.within(rows, lambda r: r['year'] <= 1499, lambda r: 1500 <= r['year'] <= 1699, sd.off, 200); print(f'   {r[0]:+.2f} ({r[1]:+.2f} to {r[2]:+.2f}); {len(r[3])} countries: ' + ', '.join(f'{g_} {r[6][g_][0] - r[6][g_][1]:+.1f}' for g_ in r[3]))
print('\n6. AFTER 1900: east share in the Netherlands, Germany, Poland; and the saint slope of the Netherlands, built 1800 on and before')
for c in ('netherlands', 'germany', 'poland'): a = np.array([r['az'] for r in rows if r['country'] == c and r['year'] >= 1901]); print(f'   {c}: {sd.east(a):.3f} of {len(a)}')
nl = [r for r in rows if r['country'] == 'netherlands' and r['feast']]
for lab, sel in (('1800 on', lambda r: r['year'] >= 1800), ('to 1799', lambda r: r['year'] <= 1799)): t = ostat.saint_test([r for r in nl if sel(r)], seed=3); print(f'   the Netherlands\' saint slope, built {lab}: {t["slope"]:+.3f} on {t["n"]} outlines (s.d. dealt again {t["slope_sd"]:.3f}; p {t["pslope"]:.3f})')
