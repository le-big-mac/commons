#!/usr/bin/env python3
"""runfixb.py PROGRAM [ARGS...]: the same mending for the study of Bradley's two printed tables of 1728 (~/bradley), whose program takes every
date's passage in the CIVIL day (stars.transit_jd(..., reckoning='civil')).  By the register's order of entry a morning row that continues a
night stands under the evening's date: for such a row (classes night, night*, night+ in ~/register/out/mane.tsv) the passage is here taken
in the day FROM NOON, that is on the morning after; and so is every row whose star crossed after midnight and before 2.5 h (the night that
follows the evening of the date, as runfix.py has it for Busch's rows).  Every other row keeps the civil day (rows that begin a date, unsorted rows, rows that
are not in Busch's table).  The program is run unchanged and its print goes to standard output; nothing else is written by this launcher."""
import os, sys, runpy
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
args = sys.argv[1:]; prog = os.path.expanduser(args[0]); sys.argv = [prog] + args[1:]
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
stars = R.stars
names = R.load_names(); cat = stars.load_bsc(); HR = {}
for T in names:
    try: HR[R.cat_star(cat, names[T][1])['hr']] = T
    except Exception: pass
CL = {}
for line in open(os.path.expanduser('~/register/out/mane.tsv')):
    if line.startswith('#'): continue
    T, y, m, d, h, c = line.rstrip('\n').split('\t'); CL.setdefault((T, int(y), int(m), int(d)), c)
def greg(jd):
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); dd = int(365.25 * c); e = int((b - dd) / 30.6001)
    day = b - dd - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return y, m, day
_old = stars.transit_jd
COUNT = {'rows after midnight and before 2.5 h, taken in the night that follows the date': 0, 'morning rows asked for in the civil day': 0, 'of them continuing a night, taken on the morning after': 0, 'begin a date': 0, 'unsorted': 0, 'not rows of Busch\'s table': 0}
MOVED = []
def transit_jd(star, y, m, d, reckoning='astronomical'):
    jd = _old(star, y, m, d, reckoning)
    if reckoning != 'civil': return jd
    hour = ((jd + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
    if hour < 2.5:          # after midnight and before the dawn: by the register a night that ran on (or began) after midnight stands under the evening's date
        COUNT['rows after midnight and before 2.5 h, taken in the night that follows the date'] += 1; return _old(star, y, m, d, 'astronomical')
    if not (hour < 12.0): return jd
    COUNT['morning rows asked for in the civil day'] += 1
    T = HR.get(star.get('hr')); key = (T,) + greg(stars.jd_of(y, m, d)); c = CL.get(key) if T else None
    if c in ('night', 'night*', 'night+'):
        COUNT['of them continuing a night, taken on the morning after'] += 1
        if key not in MOVED: MOVED.append(key)
        return _old(star, y, m, d, 'astronomical')
    if c is None: COUNT['not rows of Busch\'s table'] += 1
    elif c.rstrip('*+') in ('first', 'mane'): COUNT['begin a date'] += 1
    else: COUNT['unsorted'] += 1
    return jd
stars.transit_jd = transit_jd
print('[runfixb: %s]' % os.path.basename(prog))
sys.path.insert(0, os.path.dirname(prog))
try:
    runpy.run_path(prog, run_name='__main__')
finally:
    print('[runfixb: %s; the rows moved (star, new-style date): %s]' % (', '.join('%s %d' % kv for kv in COUNT.items()), '; '.join('%s %d-%02d-%02d' % k for k in MOVED) or 'none'))
