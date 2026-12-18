#!/usr/bin/env python3
"""runfixw.py [ALL-NOON|ALL-CIVIL] PROGRAM|RUN1|RUN2: the same mending as runfix.py, for the two studies of Bradley's own printed reduction
(~/wansted and ~/wansted/two), whose programs ask wansted.instants(star, y, m, d) with the date in OLD style and use its second member, the
star's passage in the day FROM NOON of the printed date.  Here that member is replaced by the passage in the CIVIL day for every row whose star
crosses between 2.5 h and noon and which, by the register's order of entry (~/register/out/mane.tsv; its keys are Busch's rows, new style),
begins a civil date or could not be sorted; rows that continue a night keep the day from noon; a morning row of Bradley's reduction that is
no row of Busch's table is taken civil too (the habit of four rows in five) and counted by itself.
  PROGRAM  an after-look that imports wansted (or two): run unchanged, its print to standard output
  RUN1     the sealed first study's report and lines made again (wansted.report, wansted.lines), printed only: NOTHING is written into the study
  RUN2     the sealed second study's report and words made again (two.report, two.words), printed only
The sealed files are not touched."""
import os, sys, runpy, random
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
mode = 'SORTED'
args = sys.argv[1:]
if args and args[0] in ('ALL-NOON', 'ALL-CIVIL'): mode = args.pop(0)
what = args[0]
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
sys.path.insert(0, os.path.expanduser('~/wansted/src'))
import wansted as W
stars = W.stars
names = R.load_names(); cat = R.stars.load_bsc(); HR = {}
for T in names:
    try: HR[R.cat_star(cat, names[T][1])['hr']] = T
    except Exception: pass
CL = {}
for line in open(os.path.expanduser('~/register/out/mane.tsv')):
    if line.startswith('#'): continue
    T, y, m, d, h, c = line.rstrip('\n').split('\t'); CL.setdefault((T, int(y), int(m), int(d)), c)
def greg(jd):
    """the Gregorian calendar date of a Julian date (Meeus)"""
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); dd = int(365.25 * c); e = int((b - dd) / 30.6001)
    day = b - dd - int(30.6001 * e); m = e - 1 if e < 14 else e - 13; y = c - 4716 if m > 2 else c - 4715
    return y, m, day
assert greg(stars.jd_of(1728, 2, 29 + 11)) == (1728, 3, 11) and greg(stars.jd_of(1727, 12, 21 + 11)) == (1728, 1, 1) and greg(stars.jd_of(1730, 1, 1)) == (1730, 1, 1)
_old = W.instants
COUNT = {'civil': 0, 'noon': 0, 'unsorted taken civil': 0, 'not a row of the table, taken civil': 0}
def instants(st, y, m, d):
    ins = _old(st, y, m, d)
    if mode == 'ALL-NOON': return ins
    hour = ((ins[0] + 0.5 + stars.LON / 360.0) % 1.0) * 24.0
    if not (2.5 <= hour < 12.0): return ins
    civ = (ins[0], ins[0]) + tuple(ins[2:])
    if mode == 'ALL-CIVIL': COUNT['civil'] += 1; return civ
    T = HR.get(st.get('hr')); c = CL.get((T,) + greg(stars.jd_of(y, m, d + W.OS))) if T else None
    if c in ('first', 'mane', 'first*', 'first+', 'mane+'): COUNT['civil'] += 1; return civ
    if c in ('night', 'night*', 'night+'): COUNT['noon'] += 1; return ins
    if c is None: COUNT['not a row of the table, taken civil'] += 1; return civ
    COUNT['unsorted taken civil'] += 1; return civ
W.instants = instants
print('[runfixw %s: %s]' % (mode, os.path.basename(what)))
try:
    if what == 'RUN1':
        out = []; D = W.load(); Rr = W.report(out, D, random.Random(302)); out.append('THE LINES OF THE SHEET:'); W.lines(out, Rr); print('\n'.join(out))
    elif what == 'RUN2':
        sys.path.insert(0, os.path.expanduser('~/wansted/two/src')); import two
        def out(s=''): print(s)
        Rr = two.report(out, two.load2(), two.load_first(), random.Random(1747)); out(); two.words(out, Rr)
    else:
        prog = os.path.expanduser(what); sys.argv = [prog] + args[1:]; sys.path.insert(0, os.path.dirname(prog))
        runpy.run_path(prog, run_name='__main__')
finally:
    print('[runfixw: morning rows asked for: %s]' % ', '.join('%s %d' % kv for kv in COUNT.items()))
