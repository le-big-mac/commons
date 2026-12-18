#!/usr/bin/env python3
"""days.py (a look after the run; not sealed): which rows did Auwers set back a day when he turned Molyneux's days ("partly civil") into the
astronomer's, and at what hour of the civil day did the star cross on those nights?  Then the constant of today's reckoning (kew.modern, the
sealed function, unchanged) under other readings of the days: the table's days taken as the astronomer's throughout (his setting undone);
every row that crossed between midnight and noon set back (also those he left).  Writes after/out/days.out."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
stars = kew.stars
T1, EQ = kew.load(); J = kew.places(kew.join(T1, EQ)); out = []; P = out.append
for r in J: r['back'] = int(round(stars.jd_of(*r['ty']) - stars.jd_of(r['y'], r['m'], r['d'])))          # table day less equation day: 1 where he set the day back
assert set(r['back'] for r in J) <= {0, 1}
P('rows joined: %d (gamma Draconis %d, 35 Camelopardi %d); set back a day by him: %d' % (len(J), sum(r['star'] == 'G' for r in J), sum(r['star'] == 'C35' for r in J), sum(r['back'] for r in J)))
P('hour = the civil hour (local mean time at Kew) of the star\'s passage on the equation\'s astronomical day')
for S in ('G', 'C35'):
    rows = [r for r in J if r['star'] == S]
    for nm, sel in (('set back by him', [r for r in rows if r['back']]), ('morning rows he left (crossing between midnight and noon)', [r for r in rows if not r['back'] and r['hour'] < 12.0]), ('afternoon and evening rows (noon to midnight)', [r for r in rows if not r['back'] and r['hour'] >= 12.0])):
        if sel: P('%-4s %-58s %3d rows, hours %5.2f to %5.2f' % (S, nm + ':', len(sel), min(r['hour'] for r in sel), max(r['hour'] for r in sel)))
        else: P('%-4s %-58s   0 rows' % (S, nm + ':'))
P('the rows about the change (gamma Draconis, morning rows, in order of date): date of the equation, table\'s day, hour, set back?')
for r in [r for r in J if r['star'] == 'G' and r['hour'] < 12.0]:
    P('   %d-%02d-%02d  table %2d  %5.2f h  %s  weight %.2f' % (r['y'], r['m'], r['d'], r['ty'][2], r['hour'], 'SET BACK' if r['back'] else 'left    ', r['w']))
P('35 Camelopardi, every row:')
for r in [r for r in J if r['star'] == 'C35']:
    P('   %d-%02d-%02d  table %2d  %5.2f h  %s  weight %.2f' % (r['y'], r['m'], r['d'], r['ty'][2], r['hour'], 'SET BACK' if r['back'] else 'left    ', r['w']))
base = kew.modern(J)
def with_shift(f):
    JJ = [dict(r) for r in J]
    for r in JJ: r['jd'] = r['jd'] + f(r)
    return kew.modern(JJ)
P('THE CONSTANT (today\'s reckoning at 16.973, mean error by the fit):')
P('   his setting of the days (the sealed run):                                   %.4f +- %.4f' % (base['K'], base['sK']))
for nm, f in (('the table\'s days taken as the astronomer\'s throughout (his setting undone):', lambda r: 1.0 if r['back'] else 0.0),
              ('every morning row set back, also the ones he left:', lambda r: -1.0 if (r['hour'] < 12.0 and not r['back']) else 0.0),
              ('the morning rows he left, set a day LATER:', lambda r: 1.0 if (r['hour'] < 12.0 and not r['back']) else 0.0)):
    v = with_shift(f); P('   %-77s %.4f +- %.4f  (%+.4f)' % (nm, v['K'], v['sK'], v['K'] - base['K']))
open(kew.HH + 'after/out/days.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
