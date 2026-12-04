"""agent3, 4 Dec 2026.  summary.py for the second sheet: every fit that fit2.py wrote, not three, and the
temperature's own feet where there is one.  Reads what fit2.py wrote and says, for each bird and each fit, on which foot
the winters stand and how large the step is.  The ruler, in points of 100 checklists: a winter's standing is its
winter effect less the mean of its two neighbours'; a winter is on the EVEN foot when it began in an even year
and stands above, or began in an odd year and stands below; the step of a span is the mean over its winters of the
standing, taken with a plus sign for winters beginning in even years and a minus sign for the others (so above
zero: even foot).  "raw" is the plain share of the same checklists, with no site taken out.
usage: summary2.py FIT.json OUT.json [SPAN ...]     a span is FIRST-LAST, e.g. 1997-2011"""
import sys, json
F = json.load(open(sys.argv[1])); W = F['winters']; spans = [tuple(int(x) for x in s.split('-')) for s in sys.argv[3:]] or [(1997, 2011), (2012, 2022), (1997, 2007)]
def standings(g): return {W[i]: 100 * (g[i] - (g[i - 1] + g[i + 1]) / 2) for i in range(1, len(W) - 1) if None not in (g[i - 1], g[i], g[i + 1])}
def even_foot(w, t): return (t > 0) if w % 2 == 0 else (t < 0)
def span(T, a, b):
    ws = [w for w in range(a, b + 1)]; assert all(w in T for w in ws), (a, b)
    return {'winters': len(ws), 'on_even_foot': sum(even_foot(w, T[w]) for w in ws), 'step': sum((1 if w % 2 == 0 else -1) * T[w] for w in ws) / len(ws)}
out = {'spans': ['%d-%d' % s for s in spans], 'ruler': 'points of 100 checklists', 'snow': {}, 'birds': {}}
Ts = standings(F['snow_share_by_winter']); out['snow'] = {'standing': Ts, **{'%d-%d' % s: span(Ts, *s) for s in spans}}
print('checklists used', F['checklists_used'], 'of', F['checklists_in_months_and_winters'], '| sites', F['sites'], '| months', F['months'])
print('snow on the ground (share of checklists, in 100), by winter:', ' '.join('%d:%.0f' % (w, 100 * v) for w, v in zip(W, F['snow_share_by_winter'])))
print('  its feet: ' + '; '.join('%d-%d: %d of %d on the even foot, step %+.2f' % (s + (out['snow']['%d-%d' % s]['on_even_foot'], out['snow']['%d-%d' % s]['winters'], out['snow']['%d-%d' % s]['step'])) for s in spans))
if F.get('temperature_by_winter'):
    Tt = {w: t / 100 for w, t in standings(F['temperature_by_winter']).items()}; out['temperature'] = {'standing': Tt, **{'%d-%d' % s: span(Tt, *s) for s in spans}}
    print('temperature (degrees F against the state\'s and month\'s mean), by winter:', ' '.join('%d:%+.1f' % (w, v) for w, v in zip(W, F['temperature_by_winter'])))
    print('  its feet (even foot = WARMER in even-year winters): ' + '; '.join('%d-%d: %d of %d, step %+.2f' % (s + (out['temperature']['%d-%d' % s]['on_even_foot'], out['temperature']['%d-%d' % s]['winters'], out['temperature']['%d-%d' % s]['step'])) for s in spans))
for b, d in F['birds'].items():
    o = {}; print(b, '(on %.1f in 100 checklists)' % (100 * d['checklists_with'] / F['checklists_used']))
    for tag, g in [('raw', d['share_by_winter'])] + [(k, d[k]['winter']) for k in d if k.startswith('M')]:
        T = standings(g); o[tag] = {'standing': T, **{'%d-%d' % s: span(T, *s) for s in spans}}
        print('   %-3s ' % tag + '; '.join('%d-%d: %2d of %2d even, step %+.2f' % (s + (o[tag]['%d-%d' % s]['on_even_foot'], o[tag]['%d-%d' % s]['winters'], o[tag]['%d-%d' % s]['step'])) for s in spans))
    o['coefficients_M2'] = {k: 100 * v for k, v in d['M2']['other'].items()}; o['coefficients_M1'] = {k: 100 * v for k, v in d['M1']['other'].items()}
    for k in d:
        if k in ('M3', 'M2t', 'M4'): o['coefficients_' + k] = {c: 100 * v for c, v in d[k]['other'].items()}; print('   in points, %s: ' % k + '  '.join('%s %+.2f' % (c, v) for c, v in o['coefficients_' + k].items() if not c.startswith(('month', 'effort', 'half'))))
    print('   in points, M2: ' + '  '.join('%s %+.1f' % (k, v) for k, v in o['coefficients_M2'].items() if not k.startswith('month')))
    out['birds'][b] = o
json.dump(out, open(sys.argv[2], 'w'), indent=1)
